"""
The engine of the app: reading data, building clean series, forecasting models
and anomaly detection. There's no Streamlit (screen) code in here, which keeps it testable.
"""

import io
import re
import warnings
from dataclasses import dataclass, replace

import holidays as hol
import numpy as np
import pandas as pd
from statsmodels.regression.linear_model import OLS
from statsmodels.tools.tools import add_constant
from statsmodels.tsa.seasonal import STL
from statsmodels.tsa.stattools import acf
# The forecasting models (except Regression) come from statsforecast, imported inside each model
# function so the app starts fast.

warnings.filterwarnings("ignore")  # statsmodels is chatty

# label -> (pandas frequency code, typical length of one "season")
FREQUENCIES = {
    "hourly": ("h", 24),
    "daily": ("D", 7),
    "weekly": ("W", 52),
    "monthly": ("MS", 12),
    "quarterly": ("QS", 4),
    "yearly": ("YS", 1),
}
AGGREGATIONS = ["sum", "mean", "last", "max", "min"]


# ---------------------------------------------------------------------------
# The forecast CSV is a data contract (decision 108, handoff section 11.2): other tools may read it, so its columns
# are never renamed, reordered or removed, and they are the same whatever the screen language. New columns go at
# the end. The first five are the original ones.
# ---------------------------------------------------------------------------
CONTRACT_COLUMNS = ["series", "date", "forecast", "lower", "upper",
                    "item", "site", "granularity", "unit", "interval_level", "model", "forecast_version"]
GRANULARITY = {"h": "hour", "D": "day", "W": "week", "MS": "month", "QS": "quarter", "YS": "year"}


def forecast_version(when, *inputs):
    """'2026-12-30 11:05 · a1b2c3': when the file was made, plus a short id of the inputs (data and settings),
    so two files from the same data and settings share the id even if made at different times."""
    import hashlib
    return f"{when:%Y-%m-%d %H:%M} · " + hashlib.md5(repr(inputs).encode()).hexdigest()[:6]


def forecast_contract(series, dates, forecast, lower, upper, *, series_are, freq, unit, level, model, version):
    """One series' forecast as rows of the contract. series_are: "item" or "site" (which field the series name
    fills; the other stays empty), or None for the Total row (both empty)."""
    name = str(series)
    out = pd.DataFrame({"series": name, "date": pd.DatetimeIndex(dates), "forecast": np.asarray(forecast, float),
                        "lower": np.asarray(lower, float), "upper": np.asarray(upper, float)})
    out["item"] = name if series_are == "item" else ""
    out["site"] = name if series_are == "site" else ""
    out["granularity"] = GRANULARITY.get(freq, str(freq))
    out["unit"] = (unit or "").strip()
    out["interval_level"] = int(level)
    out["model"] = str(model)
    out["forecast_version"] = version
    return out[CONTRACT_COLUMNS]
FILL_METHODS = ["interpolate", "ffill", "zero"]
HOLIDAY_COUNTRIES = {
    "IT": "Italia", "US": "United States", "GB": "United Kingdom", "DE": "Deutschland",
    "FR": "France", "ES": "España", "CH": "Schweiz/Suisse", "AT": "Österreich",
    "NL": "Nederland", "BE": "Belgique", "PT": "Portugal", "IE": "Ireland",
    "CA": "Canada", "AU": "Australia",
}


# ---------------------------------------------------------------------------
# Reading files
# ---------------------------------------------------------------------------
def load_file(name: str, data: bytes) -> pd.DataFrame:
    if name.lower().endswith(".xlsx"):
        return pd.read_excel(io.BytesIO(data))
    # sep=None lets pandas guess the separator (comma, semicolon, tab...)
    return pd.read_csv(io.BytesIO(data), sep=None, engine="python")


# A whole number written with thousand separators: 1.200 · 12.800 · 10.000.000 (or 1,200 · 48,339).
# The first group has no leading zero, so 0.125 can never be mistaken for thousands.
_THOUSANDS = {".": re.compile(r"^-?[1-9]\d{0,2}(\.\d{3})+$"), ",": re.compile(r"^-?[1-9]\d{0,2}(,\d{3})+$")}


def _decimal_mark(texts: pd.Series):
    """Which character is the decimal mark in this column: ',' (Italian), '.' (English) or None (no separators).
    Decided on the WHOLE column, because one value alone can be ambiguous: '1.200' is 1200 in Italy and 1.2 in
    the US, but a column that also holds '10.000.000' or '9,5' settles it. Found by the brute-force tests."""
    both = texts[texts.str.contains(",", regex=False) & texts.str.contains(".", regex=False)]
    if len(both):  # '1.234,5' or '1,234.5': whichever comes last is the decimal mark
        v = both.iloc[0]
        return "," if v.rfind(",") > v.rfind(".") else "."
    for sep, other in ((".", ","), (",", ".")):
        has = texts[texts.str.contains(sep, regex=False)]
        if not len(has):
            continue
        if not has.map(lambda v: bool(_THOUSANDS[sep].match(v))).all():
            return sep    # e.g. '9.5' or '1234.56': this separator is a decimal mark
        return other      # every value looks like 1.200 / 10.000.000: thousands (decision 72: business volumes)
    return None


def _clean_number_text(v: str, decimal) -> str:
    """'1.234,5' -> '1234.5', knowing the column's decimal mark (',' or '.'; None = no separators at all)."""
    v = v.replace(" ", "").replace("\u00a0", "")
    if decimal == ",":
        return v.replace(".", "").replace(",", ".")
    return v.replace(",", "")


def to_number(col: pd.Series) -> pd.Series:
    if pd.api.types.is_numeric_dtype(col):
        return col.astype(float)
    texts = col.astype(str).str.replace(" ", "").str.replace("\u00a0", "")
    decimal = _decimal_mark(texts[col.notna()])
    out = pd.to_numeric(texts.map(lambda v: _clean_number_text(v, decimal)), errors="coerce")
    return out.where(col.notna())


def date_readings(col: pd.Series):
    """Short files can fit two readings equally well: 01/03/2024 ... 10/03/2024 is ten days in March (day first)
    or January to October (month first); nothing in the file tells them apart (decision 112). Returns
    {True: day-first dates, False: month-first dates} in that case, so the user can choose; otherwise None.
    Longer files never get here: the wrong reading jumps (e.g. 12 Jan, then 1 Jan of the next year)."""
    if pd.api.types.is_datetime64_any_dtype(col) or pd.api.types.is_numeric_dtype(col):
        return None
    text = col.dropna().astype(str).str.strip()
    if not len(text) or text.str.match(r"^\d{4}[-/.]").mean() > 0.8:  # year first: only one reading
        return None
    out = {}
    for dayfirst in (True, False):
        try:
            out[dayfirst] = pd.to_datetime(col, errors="coerce", dayfirst=dayfirst)
        except (ValueError, TypeError):
            return None
    both_full = all(r.notna().sum() == len(text) for r in out.values())
    both_regular = all(_irregularity(r) < 0.15 for r in out.values())  # monthly gaps (28-31 days) still pass
    differ = not out[True].dropna().equals(out[False].dropna())
    return out if both_full and both_regular and differ else None


def _irregularity(dates):
    """How uneven the gaps between dates are (0 = perfectly even). Real data is regular; a wrong reading jumps."""
    gaps = dates.dropna().drop_duplicates().sort_values().diff().dropna().dt.total_seconds()
    return gaps.std() / gaps.mean() if len(gaps) > 1 and gaps.mean() > 0 else np.inf


def to_dates(col: pd.Series, dayfirst: bool | None = None) -> pd.Series:
    """Read a date column. dayfirst=None guesses; True / False forces the reading (the user's choice when
    date_readings() finds two)."""
    if pd.api.types.is_datetime64_any_dtype(col):
        return col
    if pd.api.types.is_numeric_dtype(col):
        # Plain years like 1999, 2000...
        vals = col.dropna()
        if len(vals) and vals.between(1000, 3000).all() and (vals % 1 == 0).all():
            return pd.to_datetime(col.astype("Int64").astype(str), format="%Y", errors="coerce")
        return pd.Series(pd.NaT, index=col.index)
    # Try month-first (12/31/2024) and day-first (31/12/2024). Keep whichever reads more rows;
    # if both read everything (e.g. 01/02/2021 is valid either way), keep the one whose dates
    # are more evenly spaced: real data is regular, a wrong reading makes it jumpy.
    text = col.dropna().astype(str).str.strip()
    if len(text) and text.str.match(r"^\d{4}[-/.]\d{1,2}[-/.]\d{1,2}").mean() > 0.8:
        return pd.to_datetime(col, errors="coerce", format="mixed")  # year first: never day-first
    if dayfirst is not None:
        return pd.to_datetime(col, errors="coerce", dayfirst=dayfirst)
    if date_readings(col):  # both fit equally well: day first, the Italian and European order (decision 112)
        return pd.to_datetime(col, errors="coerce", dayfirst=True)

    best, best_key = pd.Series(pd.NaT, index=col.index), (0, False, -np.inf)
    for dayfirst in (False, True):
        try:
            parsed = pd.to_datetime(col, errors="coerce", dayfirst=dayfirst)
        except (ValueError, TypeError):
            continue
        same_day = parsed.dropna().dt.day.nunique() == 1  # e.g. always the 1st: monthly data
        key = (parsed.notna().sum(), same_day, -_irregularity(parsed))
        if key > best_key:
            best, best_key = parsed, key
    if best.notna().mean() < 0.8:  # dates written in several different styles
        best = pd.to_datetime(col, errors="coerce", format="mixed", dayfirst=True)
    return best


def detect_columns(df: pd.DataFrame):
    """Guess which columns hold dates, numbers, and categories (e.g. product or store)."""
    def looks_numeric_text(c):  # '9,5' or '1200' stored as text is a number, not a date
        vals = df[c].dropna()
        return (not pd.api.types.is_numeric_dtype(df[c]) and len(vals) > 0
                and to_number(vals).notna().mean() > 0.8)

    date_cols = [c for c in df.columns if not looks_numeric_text(c) and to_dates(df[c]).notna().mean() > 0.8]
    date_cols.sort(key=lambda c: pd.api.types.is_numeric_dtype(df[c]))  # real dates first
    main_date = date_cols[:1]
    num_cols, cat_cols = [], []
    for c in df.columns:
        if c in main_date:
            continue
        vals = df[c].dropna()
        if len(vals) and to_number(vals).notna().mean() > 0.8:
            num_cols.append(c)
        elif len(vals) and 2 <= vals.astype(str).nunique() <= 500:
            cat_cols.append(c)
    return date_cols, num_cols, cat_cols


def guess_frequency(dates: pd.Series) -> str:
    gaps = dates.dropna().drop_duplicates().sort_values().diff().dropna()
    if gaps.empty:
        return "daily"
    days = gaps.median() / pd.Timedelta(days=1)
    for label, limit in [("hourly", 0.5), ("daily", 1.5), ("weekly", 8), ("monthly", 32), ("quarterly", 95)]:
        if days <= limit:
            return label
    return "yearly"


# ---------------------------------------------------------------------------
# Holidays
# ---------------------------------------------------------------------------
def holiday_calendar(country: str, years, lang: str = "en"):
    language = "it" if lang == "it" else "en_US"
    try:
        return hol.country_holidays(country, years=years, language=language)
    except Exception:  # not every country is translated into every language
        return hol.country_holidays(country, years=years)


def holiday_feature(index: pd.DatetimeIndex, freq: str, country: str) -> pd.Series:
    """How many public holidays fall in each time step (0/1 for daily data)."""
    start = index[0] - pd.Timedelta(days=7)
    end = index[-1] + pd.tseries.frequencies.to_offset(freq)
    cal = holiday_calendar(country, range(start.year, end.year + 1))
    days = pd.date_range(start.normalize(), end.normalize(), freq="D")
    flags = pd.Series(np.isin(days.date, list(cal.keys())).astype(float), index=days)
    if freq == "h":
        out = pd.Series(np.isin(index.date, list(cal.keys())).astype(float), index=index)
    else:
        out = flags.resample(freq).sum().reindex(index, fill_value=0.0)
    return out.rename("holiday")


# ---------------------------------------------------------------------------
# Building one clean series
# ---------------------------------------------------------------------------
@dataclass
class Prepared:
    y: pd.Series                 # history: one value per time step, no gaps
    X: pd.DataFrame              # outside factors over the history (may have 0 columns)
    X_future: pd.DataFrame       # user factor values for FUTURE dates found in the file
    n_missing: int               # how many gaps were filled
    freq: str
    stockout: pd.Series | None = None  # share of each period that was out of stock (0 to 1)
    n_stockout: int = 0                # periods fully out of stock (their demand was estimated)
    planner: pd.Series | None = None   # the user's own forecast ("my forecast"), past and future dates
    price: pd.Series | None = None     # average price per period, past and future dates


def prepare_series(df, date_col, value_col, series_col, series_name, factor_cols, freq, agg, fill,
                   stockout_col=None, planner_col=None, price_col=None):
    factor_cols = list(factor_cols)
    d = df if series_col is None else df[df[series_col].astype(str) == str(series_name)]
    frame = pd.DataFrame({"y": to_number(d[value_col]).to_numpy()}, index=pd.DatetimeIndex(to_dates(d[date_col])))
    for c in factor_cols:
        frame[c] = to_number(d[c]).to_numpy()
    if stockout_col:
        # Out-of-stock periods: what we sold isn't what customers wanted (lost sales). Treat those
        # values as missing so they get estimated, instead of teaching the models a fake dip [DFBP ch.3].
        out = (to_number(d[stockout_col]).fillna(0) > 0).to_numpy()
        frame["_so"] = out.astype(float)
        frame["_rows"] = 1.0
        frame.loc[out, "y"] = np.nan
    if planner_col:
        frame["_pl"] = to_number(d[planner_col]).to_numpy()
    if price_col:
        frame["_pr"] = to_number(d[price_col]).to_numpy()
    frame = frame[frame.index.notna()].sort_index()

    r = frame.resample(freq)
    y = r["y"].sum(min_count=1) if agg == "sum" else getattr(r["y"], agg)()
    stockout = n_stockout = None
    if stockout_col:
        share = r["_so"].mean()
        if agg == "sum":  # a week with 2 days out of stock: scale the 5 good days up to a full week
            in_stock = r["_rows"].sum() - r["_so"].sum()
            y = y * (r["_rows"].sum() / in_stock.where(in_stock > 0))
        # (a fully out-of-stock period is NaN here: it gets filled below like any gap)
    if agg == "sum":
        # Adding up days into weeks/months: a first or last period with only a few days in it would
        # look like a slump (e.g. a "week" holding just 1 day). Leave such edge periods out.
        cnt = r["y"].count()  # days with a known value...
        if stockout_col:
            cnt = cnt + r["_so"].sum()  # ...plus out-of-stock days (their value was blanked above)
        typical = cnt[cnt > 0].median() if (cnt > 0).any() else 0
        if typical > 1:
            full = (cnt >= 0.6 * typical) & y.notna()
            if full.any():
                y = y.loc[full.idxmax():full[::-1].idxmax()]
    first, last = y.first_valid_index(), y.last_valid_index()
    if first is None:
        return Prepared(pd.Series(dtype=float), pd.DataFrame(), pd.DataFrame(), 0, freq)
    y = y.loc[first:last].rename(value_col)
    if stockout_col:
        stockout = share.reindex(y.index).fillna(0)
        n_stockout = int(((stockout >= 1) & y.isna()).sum())
    n_missing = int(y.isna().sum()) - (n_stockout or 0)
    if fill == "interpolate":
        y = y.interpolate()
    elif fill == "ffill":
        y = y.ffill()
    else:
        y = y.fillna(0)

    if factor_cols:
        X_all = r[factor_cols].mean().loc[first:].ffill().fillna(0)
        X, X_future = X_all.loc[:last], X_all.loc[X_all.index > last]
    else:
        X, X_future = pd.DataFrame(index=y.index), pd.DataFrame()
    planner = price = None
    if planner_col:  # the planner's numbers, combined the same way as the sales
        planner = (r["_pl"].sum(min_count=1) if agg == "sum" else r["_pl"].mean()).loc[first:].dropna()
    if price_col:
        price = r["_pr"].mean().loc[first:].ffill()
    return Prepared(y, X, X_future, n_missing, freq, stockout, n_stockout or 0, planner, price)


# Very long, detailed histories (e.g. 14 years of hourly data = 120,000+ points) make the app slow,
# and old patterns matter less than recent ones. Models, anomalies and the trend/season breakdown
# then use only a recent window [MMTSF ch.6: a rolling training window keeps models current].
# Years kept by default, per frequency; coarser data (weekly, monthly...) is small enough to keep whole.
WINDOW_YEARS = {"h": 2, "D": 5}


def window_steps(freq, years):
    """How many time steps `years` years make (0 = no window: use everything)."""
    return int(round(years * YEAR_STEPS.get(freq, 0))) if years else 0


def recent(P: Prepared, freq: str, years) -> Prepared:
    """The same prepared series, cut to its last `years` years (unchanged if it's shorter than that).
    Future values of the optional columns (factors, planner, price) are kept."""
    steps = window_steps(freq, years)
    if not steps or len(P.y) <= steps:
        return P
    start = P.y.index[-steps]
    cut = lambda s: None if s is None else s.loc[start:]  # noqa: E731
    return replace(P, y=P.y.loc[start:], X=P.X.loc[start:], stockout=cut(P.stockout),
                   planner=cut(P.planner), price=cut(P.price))


def future_index(y: pd.Series, h: int, freq: str) -> pd.DatetimeIndex:
    return pd.date_range(y.index[-1], periods=h + 1, freq=freq)[1:]


def build_exog(index, freq, user_X: pd.DataFrame | None, country: str | None):
    """Outside factors for the given dates: the user's own columns + public holidays."""
    parts = []
    if user_X is not None and user_X.shape[1]:
        parts.append(user_X.reindex(index))
    if country:
        parts.append(holiday_feature(index, freq, country).to_frame())
    if not parts:
        return None
    return pd.concat(parts, axis=1).fillna(0.0).astype(float)


# ---------------------------------------------------------------------------
# Forecasting models
# Every model is a small function: (y, h, m, ctx) -> (forecast values, note).
#   y   = history (pandas Series), h = steps to forecast, m = season length
#   ctx = extras: outside factors (X, Xf), frequency, detected cycles
# The uncertainty band is NOT made by each model: it's built the same way for all of them,
# from the errors each model made in the rolling tests ("conformal" bands) [MMTSF ch.4-5].
# The heavy lifting is done by the statsforecast library (fast, tested implementations).
# ---------------------------------------------------------------------------
# Display order. "ma" is also the benchmark every model must beat [DFBP ch.10].
MODEL_KEYS = ["ma", "naive", "ets", "theta", "ces", "arima", "mstl", "croston", "regression", "lgbm", "combo"]
BENCHMARK = "ma"
USES_FACTORS = {"arima", "regression", "lgbm"}
SLOW_MODELS = {"arima"}  # left out by default in "All series" (many series to run)
# The classic models get very slow on long hourly series (minutes each on the free hosting with 17,500
# points). They learn from the most recent weeks only: still several daily and weekly cycles, and
# exponential smoothing gives old data almost no weight anyway [MMTSF ch.5]. LightGBM and Regression
# are fast and keep the whole window.
SHORT_HISTORY_MODELS = {"ets", "theta", "ces", "arima", "mstl"}
SHORT_HISTORY = {"h": 8 * 168}  # 8 weeks of hourly data (1,344 points)


def _usable(X, Xf):
    """Drop factor columns that never change in the training data (they'd break the maths)."""
    if X is None or X.shape[1] == 0:
        return None, None
    keep = [c for c in X.columns if X[c].std() > 0]
    if not keep:
        return None, None
    return X[keep], (Xf[keep] if Xf is not None else None)


def _season_for(n, m, limit=60, cycles=2):
    """Use the season only when it's sensible for the model and there are enough full cycles."""
    return m if 1 < m <= limit and n >= cycles * m + 2 else 1


def m_moving_average(y, h, m, ctx):
    """Average of recent values; the seasonal version averages the same weekday/month of the last
    few cycles. The window is picked by testing on the past, so the benchmark isn't weak [DFBP ch.10]."""
    best = benchmark_check(y, m) or {"kind": "seasonal" if m > 1 and len(y) >= 2 * m else "plain", "k": 2 if m > 1 else 3}
    k = min(best["k"], max(1, len(y) // max(m, 1))) if best["kind"] == "seasonal" else min(best["k"], len(y))
    return moving_average_forecast(y, h, m, k, seasonal=best["kind"] == "seasonal"), \
        ("ma", {"kind": best["kind"], "k": k})


def m_seasonal_naive(y, h, m, ctx):
    """'The next cycle looks exactly like the last one.'"""
    s = m if 1 < m <= len(y) else 1
    last = y.to_numpy(float)[-s:]
    return np.array([last[i % s] for i in range(h)]), ("naive", {"m": s})


def m_ets(y, h, m, ctx):
    """Exponential smoothing: a weighted average where recent data counts more, tracking level,
    trend and season. The best variant is chosen automatically [MMTSF ch.5]."""
    from statsforecast.models import AutoETS
    s = _season_for(len(y), m, limit=24)  # seasonal ETS gets unstable with very long seasons
    fit = AutoETS(season_length=s).fit(y.to_numpy(float))
    return fit.predict(h)["mean"], ("ets", {"method": str(fit.model_.get("method", "ETS")), "season": s})


def m_theta(y, h, m, ctx):
    """Theta: the long-term trend line combined with a smoothed recent level. Simple and often very
    accurate on business data."""
    from statsforecast.models import AutoTheta
    s = _season_for(len(y), m)
    return AutoTheta(season_length=s).fit(y.to_numpy(float)).predict(h)["mean"], ("theta", {"season": s})


def m_ces(y, h, m, ctx):
    """Complex exponential smoothing: a smoothing method that doesn't need to decide up front
    whether there is a trend."""
    from statsforecast.models import AutoCES
    s = _season_for(len(y), m)
    return AutoCES(season_length=s).fit(y.to_numpy(float)).predict(h)["mean"], ("ces", {"season": s})


def yearly_waves(index, k_max=4):
    """The shape of the year as 4 pairs of smooth sine/cosine waves (Fourier terms) [FPP 7.4, 10.5]."""
    doy = index.dayofyear.to_numpy() / 365.25
    return pd.DataFrame({f"{fn.__name__}_year_{k}": fn(2 * np.pi * k * doy) for k in range(1, k_max + 1)
                         for fn in (np.sin, np.cos)}, index=index)


def m_arima(y, h, m, ctx):
    """ARIMA learns from its own past values and past errors, plus outside factors. The settings are
    searched automatically [MMTSF ch.4.9]. The search is slow, so it runs once (on the first test
    window) and the settings it found are reused for the other windows and the final forecast."""
    from statsforecast.arima import arima_string
    from statsforecast.models import ARIMA, AutoARIMA
    X, Xf = _usable(ctx.get("X"), ctx.get("Xf"))
    n_factors = 0 if X is None else X.shape[1]
    # Daily data: ARIMA can't hold a 365-day season, so the yearly shape goes in as smooth sine/cosine waves
    # ("dynamic harmonic regression") [FPP 10.5]. From one year of history, so the rolling tests include them.
    # Tested on the sample (24 Dec 2026, decision 90): error down on 2 of 3 shops, bias nearly gone, faster.
    yearly = ctx["freq"] == "D" and len(y) >= 365
    if yearly:
        W, Wf = yearly_waves(y.index), yearly_waves(future_index(y, h, ctx["freq"]))
        X = W if X is None else X.join(W)
        Xf = Wf if Xf is None else Xf.iloc[:h].set_axis(Wf.index).join(Wf)
    Xa = None if X is None else X.to_numpy(float)
    spec = ctx.get("arima_spec")
    if spec:
        fit = ARIMA(**spec).fit(y.to_numpy(float), X=Xa)
    else:
        s = _season_for(len(y), m, limit=24, cycles=3)
        fit = AutoARIMA(season_length=s).fit(y.to_numpy(float), X=Xa)
        p, q, P, Q, s, d, D = fit.model_["arma"]
        coef = fit.model_["coef"]
        spec = {"order": (p, d, q), "seasonal_order": (P, D, Q), "season_length": s,
                "include_mean": "intercept" in coef, "include_drift": "drift" in coef}
    mean = fit.predict(h, X=None if Xf is None else Xf.to_numpy(float)[:h])["mean"]
    label = arima_string(fit.model_).replace("Regression with ", "").replace(" errors", "").strip()
    return mean, ("arima", {"label": label, "factors": n_factors, "yearly": yearly, "spec": spec})


def _mstl_cycles(n, m, cycles):
    """MSTL needs several cycles (e.g. weekly + yearly), or one long one that the other methods can't
    handle well; each with at least 1.5 cycles of history."""
    found = sorted({p for p in (list(cycles or []) + [m]) if p > 1 and n >= 1.5 * p})
    return found if len(found) >= 2 or (found and found[-1] > 24) else []


def m_mstl(y, h, m, ctx):
    """Splits the series into several repeating cycles (e.g. weekly AND yearly) plus a trend,
    forecasts each part and adds them back up."""
    from statsforecast.models import MSTL
    cyc = _mstl_cycles(len(y), m, ctx.get("cycles"))
    return MSTL(season_length=cyc).fit(y.to_numpy(float)).predict(h)["mean"], ("mstl", {"cycles": cyc})


def m_croston(y, h, m, ctx):
    """For series with many zero periods: forecasts the average rate of demand (how big an order is
    and how often one comes), not each single period [MMTSF ch.2]."""
    from statsforecast.models import CrostonOptimized
    return CrostonOptimized().fit(y.to_numpy(float)).predict(h)["mean"], ("croston", {})


def _design(index, t, m, yearly, X):
    cols = {"trend": t.astype(float)}
    if 1 < m <= 24:  # one on/off column per position in the season
        pos = t % m
        for k in range(1, m):
            cols[f"season_{k}"] = (pos == k).astype(float)
    elif m > 24:  # smooth waves for long seasons
        for k in range(1, min(6, m // 2) + 1):
            cols[f"sin_{k}"] = np.sin(2 * np.pi * k * t / m)
            cols[f"cos_{k}"] = np.cos(2 * np.pi * k * t / m)
    if yearly:  # daily data: also learn the shape of the year
        doy = index.dayofyear.to_numpy() / 365.25
        for k in range(1, 5):
            cols[f"year_sin_{k}"] = np.sin(2 * np.pi * k * doy)
            cols[f"year_cos_{k}"] = np.cos(2 * np.pi * k * doy)
    D = pd.DataFrame(cols, index=index)
    if X is not None:
        D = D.join(X)
    return add_constant(D, has_constant="add")


def m_regression(y, h, m, ctx):
    """Linear regression on trend + season + outside factors. Its strength: it says how much each
    factor (a promotion, a holiday) adds or removes, which is easy to explain to clients."""
    X, Xf = _usable(ctx.get("X"), ctx.get("Xf"))
    freq = ctx["freq"]
    # From one year of history (was two): with exactly 2 years the rolling tests ran WITHOUT the yearly shape
    # but the final forecast WITH it, so the model shown wasn't the one tested. Fixed 24 Dec 2026 (decision 93):
    # Regression error on the sample fell from 11-12% to 7-10.5%.
    yearly = freq == "D" and len(y) >= 365
    n = len(y)
    f_idx = future_index(y, h, freq)
    D = _design(y.index, np.arange(n), m, yearly, X)
    Df = _design(f_idx, np.arange(n, n + h), m, yearly, None if Xf is None else Xf.iloc[:h].set_axis(f_idx))
    fit = OLS(y.to_numpy(float), D).fit()
    effects = {c: float(fit.params[c]) for c in X.columns} if X is not None else {}
    return fit.predict(Df).to_numpy(), ("regression", {"factors": len(effects), "yearly": yearly, "effects": effects})


# ---------------------------------------------------------------------------
# LightGBM: machine learning with decision trees [MMTSF ch.7-8, DFBP ch.15]
# How it learns: for many past days it pretends "this is the last day I know" (the origin) and
# learns to predict 1, 2, ... h steps later from what was known then. Everything is divided by the
# recent average level, so the trees learn shapes (weekly pattern, promo lift), not sizes; that's
# also what lets one model learn from several series at once (the "global" model).
# ---------------------------------------------------------------------------
LGB_PARAMS = {"objective": "l1",          # minimise absolute error, like the app's main score [DFBP ch.8]
              "learning_rate": 0.05, "num_leaves": 15, "min_data_in_leaf": 20,
              "feature_fraction": 0.9, "bagging_fraction": 0.8, "bagging_freq": 1,
              "verbose": -1, "seed": 7, "deterministic": True, "num_threads": 2}
LGB_ROUNDS = 300
LGB_MAX_ROWS = 40_000  # keeps it quick and light on memory (free Streamlit Cloud)


def _lgb_min_history(m):
    return max(40, 3 * m) if m <= 60 else m + 40


def _lgb_rows(y, X, freq, m, h, origins, targets=True):
    """One row per (origin, step ahead). Returns (features, target ratio, level, target positions)."""
    v = y.to_numpy(float)
    n = len(v)
    w = max(m, 4) if m <= 60 else 7                       # "recent level" = average of the last w values
    csum = np.r_[0, np.cumsum(v)]
    eps = max(1e-9, 1e-3 * np.nanmean(np.abs(v)))
    n_recent = min(m, 14) if m > 1 else 7

    def avg(end, length):  # average of `length` values ending just before position `end`
        start = max(0, end - length)
        return (csum[end] - csum[start]) / (end - start) if end > start else np.nan

    rows, ratio, level, tpos = [], [], [], []
    for T in origins:                                     # T = position of the last known value
        L = avg(T + 1, w) + eps
        before = avg(T + 1 - w, w)                        # the level one window earlier: is it rising?
        recent = [v[T - j] / L if T - j >= 0 else np.nan for j in range(n_recent)]
        for k in range(1, h + 1):
            t = T + k
            if targets and t >= n:
                break
            f = {"step": k, "level_change": (L - eps) / (before + eps) if np.isfinite(before) else np.nan}
            for j, r in enumerate(recent):
                f[f"recent_{j}"] = r
            if m > 1:                                     # same position in the season, last known cycle
                back = t - m * int(np.ceil(k / m))
                f["same_season"] = v[back] / L if back >= 0 else np.nan
            if freq == "D" and t - 364 >= 0 and t - 364 <= T:  # same weekday last year (daily data)
                f["last_year"] = v[t - 364] / L
            rows.append(f)
            ratio.append(v[t] / L if targets else np.nan)
            level.append(L)
            tpos.append(t)
    F = pd.DataFrame(rows)
    return F, np.array(ratio), np.array(level), np.array(tpos)


def _lgb_calendar(dates, freq):
    """Calendar facts about the TARGET date (known in advance, so no peeking at the future)."""
    d = pd.DatetimeIndex(dates)
    cal = {"month": d.month}
    if freq in ("D", "h"):
        cal.update(weekday=d.dayofweek, day=d.day, yearday=d.dayofyear)
    if freq == "h":
        cal["hour"] = d.hour
    if freq == "W":
        cal["week"] = d.isocalendar().week.to_numpy().astype(int)
    if freq == "QS":
        cal = {"quarter": d.quarter}
    return pd.DataFrame(cal)


def _lgb_frame(y, X, Xf, freq, m, h, origins, targets=True):
    F, ratio, level, tpos = _lgb_rows(y, X, freq, m, h, origins, targets)
    if F.empty:
        return F, ratio, level
    fut = future_index(y, h, freq)
    dates = y.index[tpos] if targets else fut[tpos - len(y)]
    F = pd.concat([F, _lgb_calendar(dates, freq)], axis=1)
    if X is not None:                                     # promos, holidays... on the target date
        if targets:
            Xall = X
        else:  # future factor values (0 if the file doesn't have them)
            Xfut = Xf.iloc[:h] if Xf is not None else pd.DataFrame(index=fut[:0], columns=X.columns)
            Xall = pd.concat([X, Xfut.set_axis(fut[:len(Xfut)])])
        vals = Xall.reindex(dates).fillna(0.0).to_numpy(float)
        for i, c in enumerate(X.columns):
            F[f"x_{c}"] = vals[:, i]
    return F, ratio, level


def _lgb_origins(n, h, min_origin, max_rows, n_series=1):
    """Which past days to use as pretend 'last known day' (thinned out on long series)."""
    last = n - 2                                          # need at least one step after the origin
    if last < min_origin:
        return np.array([], int)
    stride = max(1, int(np.ceil((last - min_origin + 1) * h * n_series / max_rows)))
    return np.arange(last, min_origin - 1, -stride)[::-1]


def _lgb_fit(F, target):
    import lightgbm as lgb
    ok = np.isfinite(target)
    data = lgb.Dataset(F[ok], target[ok], free_raw_data=True)
    return lgb.train(LGB_PARAMS, data, num_boost_round=LGB_ROUNDS)


def m_lightgbm(y, h, m, ctx):
    """LightGBM (machine learning) on this series alone: recent values, season, calendar, and
    outside factors on the target date."""
    X, Xf = _usable(ctx.get("X"), ctx.get("Xf"))
    freq = ctx["freq"]
    n = len(y)
    min_origin = max(m, 7) if m <= 60 else 14
    origins = _lgb_origins(n, h, min_origin, LGB_MAX_ROWS)
    F, ratio, _ = _lgb_frame(y, X, None, freq, m, h, origins)
    model = _lgb_fit(F, ratio)
    Fp, _, level = _lgb_frame(y, X, Xf, freq, m, h, [n - 1], targets=False)
    Fp = Fp.reindex(columns=F.columns)
    pred = model.predict(Fp) * level
    gain = model.feature_importance("gain")
    top = [c for _, c in sorted(zip(gain, F.columns), reverse=True)[:3]]
    return pred, ("lgbm", {"factors": 0 if X is None else X.shape[1], "top": top})


def run_global(series, horizon, m, freq, plans):
    """ONE LightGBM model trained on ALL series together (a 'global' model) [MMTSF ch.8]. Series
    with similar patterns help each other, which often beats one model per series.
    series: {name: (y, X, X_future)}; plans: {name: (size, starts)} from each series' own test plan.
    Returns {name: {"mean", "tests"}} for the series it could handle."""
    names = [k for k in series if plans.get(k) and plans[k][1]]
    if len(names) < 2:
        return {}
    cols = set()
    for k in names:
        X = series[k][1]
        if X is not None:
            cols |= set(X.columns)
    cols = sorted(cols)
    min_origin = max(m, 7) if m <= 60 else 14
    folds = min(len(plans[k][1]) for k in names)

    def frames(cut_of, pred_mode):
        train, pred = [], {}
        for code, k in enumerate(names):
            y, X, Xf = series[k]
            X = None if not cols else (X if X is not None else pd.DataFrame(index=y.index)).reindex(columns=cols, fill_value=0.0)
            Xf = None if not cols else (Xf if Xf is not None and len(Xf) else
                                        pd.DataFrame(0.0, index=future_index(y, horizon, freq), columns=cols)
                                        ).reindex(columns=cols, fill_value=0.0)
            cut, h = cut_of(k)                       # use data before position `cut`, forecast h steps
            yk, Xk = y.iloc[:cut], None if X is None else X.iloc[:cut]
            org = _lgb_origins(cut, h, min_origin, LGB_MAX_ROWS, len(names))
            F, ratio, _ = _lgb_frame(yk, Xk, None, freq, m, h, org)
            F["series"] = code
            train.append((F, ratio))
            Xfk = (X.iloc[cut:cut + h] if cut < len(y) else Xf) if X is not None else None
            Fp, _, level = _lgb_frame(yk, Xk, Xfk, freq, m, h, [cut - 1], targets=False)
            Fp["series"] = code
            pred[k] = (Fp, level)
        F = pd.concat([f for f, _ in train], ignore_index=True)
        target = np.concatenate([r for _, r in train])
        F["series"] = F["series"].astype("category")
        model = _lgb_fit(F, target)
        out = {}
        for k, (Fp, level) in pred.items():
            Fp = Fp.reindex(columns=F.columns)
            Fp["series"] = pd.Categorical(Fp["series"], categories=F["series"].cat.categories)
            out[k] = model.predict(Fp) * level
        return out

    try:
        tests = {k: [] for k in names}
        for i in range(folds):
            got = frames(lambda k: (plans[k][1][-folds:][i], plans[k][0]), False)
            for k in names:
                tests[k].append(got[k])
        final = frames(lambda k: (len(series[k][0]), horizon), True)
        return {k: {"mean": np.asarray(final[k], float), "tests": np.array(tests[k]),
                    "note": ("lgbm_global", {"series": len(names)})} for k in names}
    except Exception:
        return {}


MODEL_FUNCS = {"ma": m_moving_average, "naive": m_seasonal_naive, "ets": m_ets, "theta": m_theta, "ces": m_ces,
               "arima": m_arima, "mstl": m_mstl, "croston": m_croston, "regression": m_regression,
               "lgbm": m_lightgbm}


def applicable(key, n_train, m, cycles, demand_cls):
    """Which models make sense for this series (the rest are skipped and the user is told why)."""
    if key == "mstl":
        return bool(_mstl_cycles(n_train, m, cycles))
    if key == "croston":
        return demand_cls in ("intermittent", "lumpy")  # only useful with many zero periods
    if key == "naive":
        return m > 1  # without a season it's just "repeat the last value", which the MA covers
    if key == "lgbm":
        return n_train >= _lgb_min_history(m)  # machine learning needs a fair amount of history
    return True


# ---------------------------------------------------------------------------
# Measuring accuracy [DFBP ch.8-9, MMTSF ch.3]
# error = forecast - actual, so a positive bias means "forecasts ran too high".
# ---------------------------------------------------------------------------
def error_scores(actual, pred) -> dict:
    a, f = np.asarray(actual, float).ravel(), np.asarray(pred, float).ravel()
    e = f - a
    total = np.abs(a).sum()
    nz = a != 0
    mae, bias = np.abs(e).mean(), e.mean()
    return {
        "MAE%": np.abs(e).sum() / total * 100 if total else np.nan,  # main score (also called WAPE)
        "Bias%": e.sum() / total * 100 if total else np.nan,
        "MAE": mae,
        "Bias": bias,
        "RMSE": np.sqrt(np.mean(e ** 2)),
        "MAPE%": np.mean(np.abs(e[nz] / a[nz])) * 100 if nz.any() else np.nan,  # expert column; skips zeros
        "score": mae + abs(bias),  # how the best model is picked: MAE + |Bias| [DFBP ch.9]
    }


def error_by_step(actual, pred):
    """MAE% at 1, 2, 3... steps ahead, across all test windows [DFBP ch.6, MMTSF ch.3.7]."""
    a, f = np.asarray(actual, float), np.asarray(pred, float)
    total = np.abs(a).sum(axis=0)
    return np.where(total > 0, np.abs(f - a).sum(axis=0) / np.where(total > 0, total, 1) * 100, np.nan)


def band_width(abs_errors, level, h):
    """Half-width of the uncertainty band for each future step, from the test errors ("conformal"):
    the typical error size at the chosen level (e.g. 95%), shaped so it widens with the steps ahead
    the way the test errors did [MMTSF ch.4-5]."""
    E = np.asarray(abs_errors, float)
    q = np.quantile(E, level)
    per_step = E.mean(axis=0)
    w = max(1, E.shape[1] // 4)
    smooth = pd.Series(per_step).rolling(w, center=True, min_periods=1).mean().to_numpy()
    shape = np.maximum.accumulate(smooth / max(E.mean(), 1e-12))
    shape = np.clip(shape, 0.3, None)
    if h > len(shape):  # forecasting further than we tested: keep widening, gently
        extra = shape[-1] * np.sqrt(np.arange(len(shape) + 1, h + 1) / len(shape))
        shape = np.r_[shape, extra]
    return q * shape[:h]


def band_coverage(actuals, tests, level):
    """Share of real values that fell inside the band in the tests. Each test window is checked with
    a band built only from the OTHER windows, so the check is honest [MMTSF ch.3.8]."""
    A, F = np.asarray(actuals, float), np.asarray(tests, float)
    if len(A) < 2:
        return np.nan
    inside = []
    for i in range(len(A)):
        others = np.abs(np.delete(F, i, 0) - np.delete(A, i, 0))
        half = band_width(others, level, A.shape[1])
        inside.append(np.abs(F[i] - A[i]) <= half)
    return float(np.mean(inside) * 100)


def winkler_score(actuals, tests, level):
    """Winkler score of the uncertainty band [FPP 5.9]: the band's width, plus a penalty of 2/(1-level) times the
    miss whenever reality falls outside it. Lower = better: narrow bands that still catch reality. Uses the same
    honest bands as band_coverage (each test window judged with a band built from the other windows)."""
    A, F = np.asarray(actuals, float), np.asarray(tests, float)
    if len(A) < 2:
        return np.nan
    penalty = 2 / (1 - level)
    scores = []
    for i in range(len(A)):
        half = band_width(np.abs(np.delete(F, i, 0) - np.delete(A, i, 0)), level, A.shape[1])
        lower, upper = F[i] - half, F[i] + half
        scores.append((upper - lower) + penalty * np.maximum(lower - A[i], 0) + penalty * np.maximum(A[i] - upper, 0))
    return float(np.mean(scores))


def mase_scale(y, m, first_test_start):
    """The yardstick for MASE [FPP 5.8]: how much the series typically changes from one season to the next
    (or from one step to the next if there's no season), measured only on the history BEFORE the tests.
    MASE = the model's MAE / this number: below 1 means better than simply repeating the last season."""
    history = np.asarray(y, float)[:first_test_start]
    k = m if m > 1 and len(history) > m else 1
    changes = np.abs(history[k:] - history[:-k])
    return float(changes.mean()) if len(changes) and changes.mean() > 0 else np.nan


# ---------------------------------------------------------------------------
# Running the models: rolling tests, then the real forecast
# ---------------------------------------------------------------------------
def test_plan(n, horizon, m, folds=3):
    """How to test on the past [MMTSF ch.6.5]: hide the last 3 blocks of `size` points one at a
    time, and forecast each block using only the data before it."""
    min_train = max(2 * m, 8) if m <= 60 else m + 8
    if n - min_train < 3:
        min_train = max(m + 2, 8)
    size = int(min(horizon, max(1, (n - min_train) // folds)))
    starts = rolling_origins(n, size, folds, min_train)
    return size, starts


def run_one(key, y, X, X_future, horizon, m, freq, cycles, size, starts):
    """One model: forecast each of the test blocks using only the data before it, then fit on ALL the
    data and forecast `horizon` steps ahead. Returns {"mean", "tests", "note"} or {"error"}."""
    # Classic models on long hourly data: learn from the last few weeks only (see SHORT_HISTORY)
    cap = SHORT_HISTORY.get(freq, 0) if key in SHORT_HISTORY_MODELS else 0

    def train(end):  # the training data: everything before `end`, or only its most recent part
        first = max(0, end - cap) if cap else 0
        return y.iloc[first:end], None if X is None else X.iloc[first:end]

    try:
        tests, found = [], {}  # found: settings a model searched once and reuses (ARIMA)
        for s in starts:
            y_tr, X_tr = train(s)
            ctx = {"freq": freq, "cycles": cycles, **found,
                   "X": X_tr, "Xf": None if X is None else X.iloc[s:s + size]}
            fc, note = MODEL_FUNCS[key](y_tr, size, m, ctx)
            tests.append(np.asarray(fc, float))
            if "spec" in note[1]:
                found = {"arima_spec": note[1]["spec"]}
        y_tr, X_tr = train(len(y))
        ctx = {"freq": freq, "cycles": cycles, "X": X_tr, "Xf": X_future, **found}
        mean, note = MODEL_FUNCS[key](y_tr, horizon, m, ctx)
        tests, mean = np.array(tests), np.asarray(mean, float)
        if not (np.isfinite(tests).all() and np.isfinite(mean).all()):
            raise ValueError("the model produced invalid numbers")
        return {"mean": mean, "tests": tests, "note": note}
    except Exception as e:  # keep the app alive if one model fails
        return {"error": str(e)[:200]}


def finish(results, y, actual, models, level, horizon):
    """After all models ran: score them on the tests, add the 'Combination of top 3', build each
    uncertainty band from the test errors, and pick the best on MAE + |Bias| [DFBP ch.9]."""
    ok = {k: v for k, v in results.items() if "error" not in v}
    for v in ok.values():
        v["scores"] = error_scores(actual, v["tests"])
    # Combination of the top 3: the average of the 3 best models' forecasts [MMTSF ch.1]
    if "combo" in models and len(ok) >= 3:
        top = sorted(ok, key=lambda k: ok[k]["scores"]["score"])[:3]
        combo = {"mean": np.mean([ok[k]["mean"] for k in top], axis=0),
                 "tests": np.mean([ok[k]["tests"] for k in top], axis=0), "note": ("combo", {"members": top})}
        combo["scores"] = error_scores(actual, combo["tests"])
        results["combo"] = ok["combo"] = combo

    clip = bool((y >= 0).all())  # sales can't go below zero
    for v in ok.values():
        v["by_step"] = error_by_step(actual, v["tests"])
        half = band_width(np.abs(v["tests"] - actual), level, horizon)
        v["lower"], v["upper"] = v["mean"] - half, v["mean"] + half
        if clip:
            v["lower"], v["mean"] = np.maximum(v["lower"], 0), np.maximum(v["mean"], 0)
        v["coverage"] = band_coverage(actual, v["tests"], level)
        v["winkler"] = winkler_score(actual, v["tests"], level)
    return min(ok, key=lambda k: ok[k]["scores"]["score"]) if ok else None


def run_models(y, X, X_future, horizon, m, models, level, freq, cycles=(), progress=None, runner=None):
    """For every model:
      1. Rolling tests: 3 times, hide a block of recent data, forecast it, compare with reality.
      2. Score it on all 3 blocks together (MAE%, Bias%...).
      3. Fit it on ALL the data and forecast `horizon` steps ahead, with a band built from its test errors.
    Then add the 'Combination of top 3' and pick the best model on MAE + |Bias| [DFBP ch.9].
    `progress(share_done, model_key)` is called along the way (for a progress bar).
    `runner` can replace run_one (the app passes a remembered/cached version of it)."""
    runner = runner or run_one
    n = len(y)
    size, starts = test_plan(n, horizon, m)
    if not starts:
        return {"error": "short", "results": {}}
    demand = demand_class(y, m)["cls"]
    actual = np.array([y.to_numpy(float)[s:s + size] for s in starts])
    keys = [BENCHMARK] + [k for k in models if k not in (BENCHMARK, "combo")]  # the benchmark always runs
    results, skipped = {}, []
    for i, key in enumerate(keys):
        if progress:
            progress(i / len(keys), key)
        if not applicable(key, starts[0], m, cycles, demand):
            skipped.append(key)
            continue
        results[key] = runner(key, y, X, X_future, horizon, m, freq, cycles, size, starts)
    if progress:
        progress(1.0, None)
    best = finish(results, y, actual, models, level, horizon)
    return {"results": results, "best": best, "skipped": skipped, "size": size, "starts": starts,
            "actual": actual, "demand": demand, "mase_scale": mase_scale(y, m, starts[0])}


def value_added(results, best):
    """Forecast Value Added: how much smaller the best model's error is than the benchmark's,
    in % [DFBP ch.12, MMTSF ch.3.2]. Positive = the model adds value. Measured on the same score
    used to pick the best model (MAE + |Bias|), so the two never disagree."""
    b = results.get(BENCHMARK, {}).get("scores")
    if not b or best not in results or not b["score"]:
        return np.nan
    return (1 - results[best]["scores"]["score"] / b["score"]) * 100


def event_days(X, dates):
    """True on dates with an event: any factor column that stays between 0 and 1 (promo flags, holidays, or the
    share of holiday days in a week) is above 0. Numeric factors such as temperature don't count."""
    if X is None or not len(X.columns):
        return np.zeros(len(dates), bool)
    flags = [c for c in X.columns if X[c].min() >= 0 and X[c].max() <= 1 and X[c].max() > 0]
    if not flags:
        return np.zeros(len(dates), bool)
    return (X[flags].reindex(dates).fillna(0) > 0).any(axis=1).to_numpy()


def judgment_split(actual, plan, model, is_event, min_points=5):
    """Where does the planner's judgment help? [FPP 6.7: adjustments help for events the model can't know,
    not for patterns it already sees.] Value added by the model over the planner (same rule as the main FVA:
    error + |bias|), separately on ordinary and on event periods. None if either group is too small."""
    a, p, f, ev = (np.asarray(v, float) for v in (actual, plan, model, is_event))
    ev = ev.astype(bool)
    if ev.sum() < min_points or (~ev).sum() < min_points:
        return None
    out = {}
    for name, mask in (("ordinary", ~ev), ("events", ev)):
        sp, sm = error_scores(a[mask], p[mask]), error_scores(a[mask], f[mask])
        out[name] = {"n": int(mask.sum()), "fva": (1 - sm["score"] / sp["score"]) * 100 if sp["score"] else np.nan}
    return out


def bottom_up(parts, actual, y_total, level, horizon):
    """The Total as the sum of its series' own forecasts ("bottom-up") [FPP 11.2], so the numbers always add up
    (one consistent set, as DFBP ch.7 asks). `parts` are the series' chosen results (same test blocks and horizon
    as the Total). Scored exactly like any other model, on the sum of their test forecasts. Tested on the sample
    (24 Dec 2026, decision 95): shops unchanged, Total error 6.13% -> 5.52%; the book's OLS reconciliation made
    the shops worse, so it wasn't used."""
    res = {"mean": np.sum([p["mean"] for p in parts], axis=0), "tests": np.sum([p["tests"] for p in parts], axis=0),
           "note": ("bottom_up", {"n": len(parts)})}
    return score_extra(res, actual, y_total, level, horizon)


def score_extra(res, actual, y, level, horizon):
    """Score a result made outside run_models (the global LightGBM) exactly like the others:
    test scores, uncertainty band from its test errors, and the band check."""
    res = dict(res)
    res["scores"] = error_scores(actual, res["tests"])
    res["by_step"] = error_by_step(actual, res["tests"])
    half = band_width(np.abs(res["tests"] - actual), level, horizon)
    res["lower"], res["upper"] = res["mean"] - half, res["mean"] + half
    if bool((y >= 0).all()):
        res["lower"], res["mean"] = np.maximum(res["lower"], 0), np.maximum(res["mean"], 0)
    res["coverage"] = band_coverage(actual, res["tests"], level)
    res["winkler"] = winkler_score(actual, res["tests"], level)
    return res


# ---------------------------------------------------------------------------
# Portfolio view: many series at once [DFBP ch.5, 11, 13]
# ---------------------------------------------------------------------------
ABC_LIMITS = (60, 80)  # A = series making up the first 60% of forecast value, B = next 20%, C = the rest [DFBP 13.1]
XYZ_LIMITS = (15, 30)  # benchmark error %: X easy (<15%), Y moderate, Z hard (>30%); same cut-offs as Data analysis


def abc_xyz(values: dict, bench_errors: dict) -> dict:
    """ABC-XYZ classes [DFBP ch.13]. ABC = importance, from the FORECAST value (forward-looking, and by
    value when a price is known). XYZ = forecastability, from how wrong a simple benchmark was (not from
    variability: a seasonal series varies a lot but can be easy to forecast). Returns {name: "AX"...}."""
    total = sum(v for v in values.values() if np.isfinite(v) and v > 0)
    out, cum = {}, 0.0
    for name in sorted(values, key=lambda k: -values[k] if np.isfinite(values[k]) else 0):
        share_before = cum / total * 100 if total else 100
        cum += max(values[name], 0) if np.isfinite(values[name]) else 0
        abc = "A" if share_before < ABC_LIMITS[0] else "B" if share_before < ABC_LIMITS[1] else "C"
        e = bench_errors.get(name, np.nan)
        xyz = "X" if e < XYZ_LIMITS[0] else "Y" if e < XYZ_LIMITS[1] else "Z"
        out[name] = abc + xyz
    return out


def portfolio_kpis(items):
    """Accuracy of the whole portfolio, from every series' test results pooled together [DFBP ch.11].
    Adding up absolute errors across series weighs each series by its volume; multiplying by price first
    weighs by value (a big error on a cheap item matters less than on an expensive one).
    items: list of {"actual", "best", "bench" (test arrays, same shape), "price" (same shape or None)}."""
    def pooled(key, weighted):
        a = np.concatenate([np.ravel(i["actual"]) for i in items])
        f = np.concatenate([np.ravel(i[key]) for i in items])
        w = np.concatenate([np.ravel(i["price"]) if weighted and i.get("price") is not None
                            else np.ones(np.size(i["actual"])) for i in items])
        e = (f - a) * w
        total = np.abs(a * w).sum()
        return {"error": np.abs(e).sum() / total * 100 if total else np.nan,
                "bias": e.sum() / total * 100 if total else np.nan,
                "score": np.abs(e).mean() + abs(e.mean())}  # same rule as picking the best model [DFBP ch.9]
    weighted = bool(items) and all(i.get("price") is not None for i in items)
    best, bench = pooled("best", weighted), pooled("bench", weighted)
    fva = (1 - best["score"] / bench["score"]) * 100 if bench["score"] else np.nan
    return {"weighted_by": "value" if weighted else "volume", "error": best["error"], "bias": best["bias"],
            "bench_error": bench["error"], "fva": fva}


def total_series(prepared: list):
    """The 'Total' series: every series added up period by period (a series that hasn't started yet
    counts as 0). Outside factors are averaged across series (e.g. the share of shops on promotion)."""
    ys = [p.y for p in prepared if len(p.y)]
    if len(ys) < 2:
        return None
    y = pd.concat(ys, axis=1).fillna(0.0).sum(axis=1).rename("total")
    cols = sorted(set().union(*[set(p.X.columns) for p in prepared if p.X is not None]))
    if cols:
        X = pd.concat([p.X.reindex(columns=cols) for p in prepared if len(p.y)]).groupby(level=0).mean()
        X = X.reindex(y.index).ffill().fillna(0.0)
        futures = [p.X_future.reindex(columns=cols) for p in prepared if len(p.X_future)]
        X_future = pd.concat(futures).groupby(level=0).mean() if futures else pd.DataFrame()
    else:
        X, X_future = pd.DataFrame(index=y.index), pd.DataFrame()
    return Prepared(y, X, X_future, 0, prepared[0].freq)


def default_horizon(freq, n):
    """A sensible starting horizon per frequency [DFBP ch.6]: what planners typically need,
    capped at half the history."""
    h = {"h": 48, "D": 28, "W": 13, "MS": 12, "QS": 4, "YS": 3}.get(freq, 12)
    return int(max(1, min(h, n // 2)))


# ---------------------------------------------------------------------------
# Patterns and anomalies
# ---------------------------------------------------------------------------
def decompose(y, m, smooth=False, robust=True):
    """Split into trend + seasonal + residual. smooth=True uses steadier trend and
    seasonality, so that one-off surprises end up in the residual (for anomalies)."""
    if m < 2 or len(y) < 2 * m + 1:
        return None
    kw = {}
    if smooth and len(y) >= 10 * m:  # steadier settings need plenty of seasons to learn from
        trend = 3 * int(m) + (1 - (3 * int(m)) % 2)  # odd number ≈ 3 seasons
        kw = {"seasonal": 31, "trend": trend}
    if len(y) > 5000:
        # Long series (e.g. hourly): smooth every few points and fill in between, instead of at every
        # point. Several times faster, with near-identical results (R's stl() does this by default).
        s_win = kw.get("seasonal", 7)
        t_win = kw.get("trend") or int(np.ceil(1.5 * m / (1 - 1.5 / s_win))) | 1
        kw.update(seasonal_jump=max(1, s_win // 10), trend_jump=max(1, t_win // 10), low_pass_jump=max(1, m // 10))
    return STL(y, period=int(m), robust=robust, **kw).fit()


# ---------------------------------------------------------------------------
# Data analysis (EDA): data quality, cycles, demand type, forecastability, drivers
# ---------------------------------------------------------------------------
YEAR_STEPS = {"h": 8766, "D": 365, "W": 52, "MS": 12, "QS": 4, "YS": 1}  # time steps in one year
# Cycles worth looking for, per frequency. The first one is the "main" season the models use;
# the others are extra cycles (e.g. a yearly pattern in daily data). [MMTSF ch.8.5]
SEASON_CANDIDATES = {"h": [24, 168], "D": [7, 365], "W": [52], "MS": [12], "QS": [4], "YS": []}


def strengths(stl):
    """Trend and seasonality strength, from 0 (none) to 1 (perfectly clean)."""
    r = stl.resid.var()
    trend = max(0.0, 1 - r / (stl.trend + stl.resid).var())
    season = max(0.0, 1 - r / (stl.seasonal + stl.resid).var())
    return trend, season


def detect_seasons(y: pd.Series, freq: str):
    """Which repeating cycles are really in the data? [MMTSF ch.8.5: autocorrelation test]
    A cycle of length p shows up as a high autocorrelation at lag p and a low one half-way (p/2).
    Returns a list of (cycle length, strength)."""
    v = y.to_numpy(float)
    n = len(v)
    steps = np.arange(n)
    v = v - np.polyval(np.polyfit(steps, v, 1), steps)  # remove a straight-line trend first
    found, short = [], None
    for p in SEASON_CANDIDATES.get(freq, []):
        if n < p + max(p // 2, 10) + 2:
            continue  # not enough history to see this cycle
        w = v
        if short:  # looking for a long cycle: smooth out the short one first (e.g. the week)
            w = pd.Series(v).rolling(short, center=True, min_periods=1).mean().to_numpy()
        r = acf(w, nlags=p + 1, fft=True)
        peak = r[p - 1:p + 2].max() if p > 2 else r[p]
        dip = r[max(1, p // 2)]
        # must stand out from chance: short series need a stronger signal
        if peak > max(0.25, 2.5 / np.sqrt(n - p)) and peak - dip > 0.15:
            found.append((p, float(peak)))
        short = short or p
    return found


def _longest_run(mask) -> int:
    best = run = 0
    for flag in mask:
        run = run + 1 if flag else 0
        best = max(best, run)
    return best


def quality_checks(df, date_col, value_col, series_col, series_name, freq, prepared, m):
    """Traffic-light data checks before any modelling [MMTSF ch.6.2; DFBP ch.3 for zeros/stock-outs].
    Returns a list of dicts: {"check", "level" ("ok"/"warn"/"bad"), ...numbers for the message}."""
    d = df if series_col is None else df[df[series_col].astype(str) == str(series_name)]
    dates = to_dates(d[date_col])
    raw = d[value_col]
    has_value = raw.notna() & (raw.astype(str).str.strip() != "")
    vals = to_number(raw)
    y, n = prepared.y, len(prepared.y)
    out = []

    # 1. Missing periods (gaps between the first and last date)
    share = prepared.n_missing / n * 100 if n else 0
    out.append({"check": "gaps", "n": prepared.n_missing, "share": share,
                "level": "ok" if prepared.n_missing == 0 else "warn" if share < 10 else "bad"})
    # 2. Dates that couldn't be read
    bad_dates = int((dates.isna() & has_value).sum())
    out.append({"check": "dates", "n": bad_dates, "level": "ok" if bad_dates == 0 else "warn"})
    # 3. The same date appearing more than once (they get combined)
    dups = int(dates[has_value & dates.notna()].duplicated().sum())
    out.append({"check": "dups", "n": dups, "level": "ok" if dups == 0 else "warn"})
    # 4. Values that aren't numbers, or are negative (returns? errors?)
    text_vals, neg = int((has_value & vals.isna()).sum()), int((vals < 0).sum())
    out.append({"check": "values", "text": text_vals, "neg": neg,
                "level": "ok" if text_vals + neg == 0 else "warn"})
    # 5. Zero periods: long runs of zeros often mean stock-outs or closures, not "no demand" [DFBP ch.3]
    zeros = (y == 0).to_numpy()
    run = _longest_run(zeros)
    out.append({"check": "zeros", "share": zeros.mean() * 100 if n else 0, "run": run,
                "level": "ok" if run < 3 and zeros.mean() < 0.3 else "warn"})
    # 5b. Out-of-stock periods the user marked: their demand was estimated (shown only when used)
    if prepared.stockout is not None:
        hit = int((prepared.stockout > 0).sum())
        out.append({"check": "stockout", "n": hit, "level": "ok"})
    # 6. Enough history for the patterns?
    years = n / YEAR_STEPS.get(freq, 1)
    if m > 1 and n < 2 * m:
        level = "bad"
    elif freq not in ("YS", "QS") and years < 2:
        level = "warn"
    elif freq == "YS" and n < 10:
        level = "warn"
    else:
        level = "ok"
    out.append({"check": "history", "n": n, "years": years, "m": m, "level": level})
    return out


def demand_class(y: pd.Series, m: int):
    """Demand type from the ADI-CV² grid [MMTSF ch.2.4.1, Syntetos & Boylan]:
    smooth / erratic / intermittent / lumpy.
    ADI = average gap between non-zero periods. CV² = how much non-zero values vary.
    Variation is measured around the local level and the seasonal pattern, because plain CV
    wrongly flags trending or seasonal series as erratic [DFBP ch.10]."""
    v = y.to_numpy(float)
    nonzero = v > 0
    if nonzero.sum() < 2:
        return {"cls": "lumpy", "adi": np.inf, "cv2": np.nan}
    adi = len(v) / nonzero.sum()
    level = pd.Series(v).rolling(2 * max(m, 2) + 1, center=True, min_periods=1).mean().to_numpy()
    ratio = np.where(level > 0, v / np.where(level > 0, level, 1), np.nan)
    if m > 1:
        pos = np.arange(len(v)) % m
        ratio = ratio / pd.Series(ratio).groupby(pos).transform("mean").to_numpy()
    r = ratio[nonzero & np.isfinite(ratio)]
    cv2 = float((r.std() / r.mean()) ** 2) if len(r) > 1 and r.mean() > 0 else np.nan
    high_adi, high_cv = adi >= 1.32, (cv2 >= 0.49) if np.isfinite(cv2) else True
    cls = {(False, False): "smooth", (False, True): "erratic",
           (True, False): "intermittent", (True, True): "lumpy"}[(bool(high_adi), bool(high_cv))]
    return {"cls": cls, "adi": float(adi), "cv2": cv2}


def moving_average_forecast(y, h, m, k, seasonal=True):
    """The benchmark [DFBP ch.10]. Seasonal: each future step = average of the same position
    in the last k seasons (e.g. the last 4 Mondays). Plain: average of the last k points."""
    v = y.to_numpy(float) if hasattr(y, "to_numpy") else np.asarray(y, float)
    n = len(v)
    if not seasonal or m <= 1:
        return np.full(h, v[-k:].mean())
    out = np.empty(h)
    for i in range(h):
        idx = [n + (i % m) - m * j for j in range(1, k + 1)]
        out[i] = v[[j for j in idx if j >= 0]].mean()
    return out


def rolling_origins(n, h, folds=3, min_train=8):
    """Start points for rolling-origin testing [MMTSF ch.6.5]: the last `folds` blocks of h points,
    each forecast using only the data before it."""
    starts = [n - h * f for f in range(folds, 0, -1)]
    return [s for s in starts if s >= min_train]


def benchmark_check(y: pd.Series, m: int):
    """How predictable is the series? The error of the best simple moving average [DFBP ch.10],
    measured with rolling-origin tests [MMTSF ch.6.5]. Several windows are tried so the benchmark
    isn't artificially weak. Returns MAE% (total error / total actual) and bias% (+ = too high)."""
    n = len(y)
    h = int(min(m if m > 1 else 4, 13, max(1, n // 5)))
    origins = rolling_origins(n, h, 3, max(2 * m, 8))
    if not origins:
        return None
    candidates = [("seasonal", k) for k in (2, 3, 4) if m > 1 and n >= (k + 1) * m] + \
                 [("plain", k) for k in (3, 6)]
    v = y.to_numpy(float)
    best = None
    for kind, k in candidates:
        err, act = [], []
        for s in origins:
            f = moving_average_forecast(v[:s], h, m, k, seasonal=(kind == "seasonal"))
            err.append(f - v[s:s + h])
            act.append(v[s:s + h])
        err, act = np.concatenate(err), np.concatenate(act)
        total = np.abs(act).sum()
        if total == 0:
            continue
        mae_pct = np.abs(err).sum() / total * 100
        bias_pct = err.sum() / total * 100
        if best is None or mae_pct < best["mae_pct"]:
            best = {"kind": kind, "k": k, "h": h, "folds": len(origins), "mae_pct": mae_pct, "bias_pct": bias_pct}
    return best


def yearly_growth(y: pd.Series, freq: str):
    """Last 12 months vs the 12 before (needs 2 years). Falls back to the straight-line trend,
    expressed as % of the average level per year."""
    s = YEAR_STEPS.get(freq, 0)
    if s and len(y) >= 2 * s:
        last, prev = y.iloc[-s:].sum(), y.iloc[-2 * s:-s].sum()
        return {"kind": "yoy", "pct": (last / prev - 1) * 100 if prev else np.nan}
    if s and len(y) >= 8 and y.mean():
        slope = np.polyfit(np.arange(len(y)), y.to_numpy(float), 1)[0]
        return {"kind": "trend", "pct": slope * s / y.mean() * 100}
    return None


def rolling_yoy(y: pd.Series, freq: str):
    """Rolling 12-month total vs the same 12 months a year earlier, in %."""
    s = YEAR_STEPS.get(freq, 0)
    if not s or s < 2 or len(y) < 2 * s + max(4, s // 6):  # a line needs a few months of points
        return None
    roll = y.rolling(s).sum()
    return ((roll / roll.shift(s) - 1) * 100).replace([np.inf, -np.inf], np.nan).dropna()


def analyze(y: pd.Series, freq: str, m: int, X: pd.DataFrame | None = None):
    """Everything the Data analysis tab needs about one series, in one go."""
    stl = decompose(y, m)
    return {"strengths": strengths(stl) if stl is not None else None,
            "demand": demand_class(y, m), "benchmark": benchmark_check(y, m),
            "growth": yearly_growth(y, freq), "drivers": driver_effects(y, X, m)}


def driver_effects(y: pd.Series, X: pd.DataFrame | None, m: int):
    """How outside factors relate to the numbers, before any model [MMTSF ch.7, DFBP ch.15].
    Event-type factors (promo yes/no, holidays): average uplift vs similar ordinary periods, i.e. the
    same position in the neighbouring seasons (for daily data: the same weekday 1-2 weeks before/after).
    Number factors (price...): correlation with the values."""
    if X is None or X.shape[1] == 0:
        return []
    X = X.reindex(y.index).fillna(0)
    v = y.to_numpy(float)
    n, step = len(v), max(m, 1)
    events = {c for c in X.columns if X[c].nunique() > 1 and set(np.unique(X[c])) <= {0, 1, 2, 3}}
    any_event = X[list(events)].gt(0).any(axis=1).to_numpy() if events else np.zeros(n, bool)
    out = []
    for c in X.columns:
        x = X[c].to_numpy(float)
        if np.nanstd(x) == 0:
            continue
        if c in events:
            others = X[[e for e in events if e != c]].gt(0).any(axis=1).to_numpy() if len(events) > 1 \
                else np.zeros(n, bool)
            ev_vals, base_vals = [], []
            for t_ in np.flatnonzero((x > 0) & ~others):
                near = [t_ + d * step for d in (-2, -1, 1, 2) if 0 <= t_ + d * step < n]
                near = [j for j in near if not any_event[j]]
                if near:
                    ev_vals.append(v[t_])
                    base_vals.append(v[near].mean())
            if ev_vals and sum(base_vals):
                out.append({"name": c, "kind": "event", "n": len(ev_vals),
                            "uplift": (sum(ev_vals) / sum(base_vals) - 1) * 100})
        else:
            out.append({"name": c, "kind": "number", "corr": float(np.corrcoef(x, v)[0, 1])})
    return out


def detect_anomalies(y: pd.Series, m: int, threshold: float, X: pd.DataFrame | None = None) -> pd.DataFrame:
    """Compare each point with what trend + seasonality (+ known factors like promotions
    and holidays) predict, and flag the big surprises.
    Uses a 'robust z-score': how many typical deviations away from normal a point is."""
    # Business data usually moves in percentages (a promo = +25%), so work on a log scale
    # when every value is positive: there, percentage effects become constant shifts.
    use_log = bool((y > 0).all())
    z = np.log(y) if use_log else y

    def baseline(series, robust=True):  # what trend + seasonality alone predict
        stl = decompose(series, m, smooth=True, robust=robust)
        if stl is not None:
            return series - stl.resid
        win = max(3, min(7, len(series) // 5))
        return series.rolling(win, center=True, min_periods=1).median()

    effect = pd.Series(0.0, index=z.index)
    Xu, _ = _usable(X, None)
    if Xu is not None:
        # A promo day being high isn't a surprise. Estimate the effect of each factor,
        # remove it, and re-estimate on the cleaner data (two passes is plenty).
        for _ in range(2):
            resid = z - effect - baseline(z - effect) + effect
            fit = OLS(resid.to_numpy(), add_constant(Xu, has_constant="add")).fit()
            effect = pd.Series(fit.fittedvalues, index=z.index) - fit.params["const"]
    expected = baseline(z - effect) + effect
    resid = z - expected
    center = np.median(resid)
    # How big is "normal" noise? The robust fit hugs ordinary points too tightly (worst on
    # short series), so measure noise on a plain fit and use whichever estimate is larger.
    plain = z - effect - baseline(z - effect, robust=False)
    mads = [np.median(np.abs(r - np.median(r))) for r in (resid, plain)]
    if 2 <= m and len(z) < 10 * m:
        # Short history: the decomposition can explain almost every wiggle, so also measure
        # noise with a simple model (trend + one level per season position) that can't.
        D = _design(z.index, np.arange(len(z)), m, False, None)
        r = OLS((z - effect).to_numpy(), D).fit().resid
        dof = np.sqrt(len(z) / max(1, len(z) - D.shape[1]))
        mads.append(np.median(np.abs(r - np.median(r))) * dof)
    mad = max(mads)
    scale = mad / 0.6745 if mad > 0 else (resid.std() or 1.0)
    score = (resid - center) / scale
    out = pd.DataFrame({"actual": y, "expected": np.exp(expected) if use_log else expected, "score": score})
    out["anomaly"] = out["score"].abs() > threshold
    return out


def anomaly_period(freq: str, m: int, n: int) -> int:
    """The season the anomaly check uses. Hourly data with the default 24-hour season switches to the
    weekly one (168 hours, which holds the daily rhythm too): with only the daily rhythm, every quiet
    weekend morning looked like a "drop" (on the PJM energy file, 165 of 191 flagged drop hours fell on
    weekends). Needs 4 weeks of history; a season length set by hand by the user is kept."""
    return 168 if freq == "h" and m == 24 and n >= 4 * 168 else m


EVENT_GAP = 3  # hourly: flagged hours at most 3 hours apart belong to the same event


def group_events(an: pd.DataFrame, max_gap: int = EVENT_GAP) -> pd.DataFrame:
    """Hourly data: turn flagged hours into events. A heatwave afternoon flags 6-10 hours in a
    row; a planner thinks of it as one event ("Tuesday's heatwave"), not 10 separate surprises.
    Flagged hours close together (at most `max_gap` steps apart) and going the same way (all
    spikes or all drops) form one event. Detection itself is unchanged: only the grouping is new.
    Returns one row per event: start, end, hours flagged, and the peak (the most unusual hour)."""
    cols = ["start", "end", "hours", "peak", "actual", "expected", "spike"]
    pos = np.flatnonzero(an["anomaly"].to_numpy())
    if not len(pos):
        return pd.DataFrame(columns=cols)
    spike = (an["actual"] > an["expected"]).to_numpy()
    groups, current = [], [pos[0]]
    for p in pos[1:]:
        if p - current[-1] <= max_gap and spike[p] == spike[current[0]]:
            current.append(p)
        else:
            groups.append(current)
            current = [p]
    groups.append(current)
    rows = []
    for g in groups:
        peak = g[int(np.argmax(an["score"].abs().to_numpy()[g]))]
        rows.append({"start": an.index[g[0]], "end": an.index[g[-1]], "hours": len(g), "peak": an.index[peak],
                     "actual": float(an["actual"].iloc[peak]), "expected": float(an["expected"].iloc[peak]),
                     "spike": bool(spike[g[0]])})
    return pd.DataFrame(rows, columns=cols)


SHIFT_WINDOW = {"h": 336, "D": 63, "W": 9, "MS": 4, "QS": 2, "YS": 2}  # shortest stretch a change must hold for
SHIFT_MIN = 0.10  # a lasting change smaller than 10% isn't worth flagging to a business user
SHIFT_F_MIN = 30  # how strongly a step must stand out from the normal ups and downs (an F-statistic)
SHIFT_BLOCK = {"D": 7}  # daily values within a week move together: count weeks, not days, as independent points


def _shift_design(index, m, freq, X):
    """What the series does WITHOUT any lasting change: a level and a straight trend, the weekly pattern, a smooth
    yearly wave (sine/cosine pairs on the calendar date, as in decision 90) and the known factors."""
    n = len(index)
    cols = [np.ones(n), np.arange(n) / n]
    if 1 < m <= 24:  # one on/off column per position in the season (e.g. weekday), like the Regression model
        pos = np.arange(n) % m
        cols += [(pos == k).astype(float) for k in range(1, m)]
    year = {"D": 365.25, "W": 52.18, "MS": 12, "QS": 4}.get(freq)
    if year and n >= 1.5 * year and not (1 < m <= 24 and abs(m - year) < 1):  # monthly/quarterly columns = the year
        phase = index.dayofyear.to_numpy() / 365.25
        waves = {"D": 8, "W": 12}.get(freq, max(1, int(year // 2) - 1))  # 8 pairs can follow a 3-week Christmas rush
        for k in range(1, waves + 1):
            cols += [np.sin(2 * np.pi * k * phase), np.cos(2 * np.pi * k * phase)]
    if X is not None and freq != "D" and "holiday" in X.columns:
        # Weekly/monthly: a holiday is only a share of the period, and the busiest weeks (Christmas) are holiday
        # weeks too, so the two pull against each other; the yearly wave already carries fixed-date holidays.
        X = X.drop(columns="holiday")
    Xu, _ = _usable(X, None)
    if Xu is not None:
        cols += [Xu[c].to_numpy(float) for c in Xu.columns]
    return np.column_stack(cols)


def _best_step(z, B, L, taken):
    """Which date, if the level jumped there and stayed, would explain most of what B leaves unexplained?
    Tries every date in one pass (cumulative sums), instead of refitting a regression per date.
    Returns (position, share of the unexplained part it explains), or None."""
    n = len(z)
    Q, _ = np.linalg.qr(B)
    rest = z - Q @ (Q.T @ z)                                 # what the base model can't explain
    tail_rest = np.cumsum(rest[::-1])[::-1]                  # sum from each date to the end
    tail_Q = np.cumsum(Q[::-1], axis=0)[::-1]
    size = (n - np.arange(n)) - np.sum(tail_Q ** 2, axis=1)  # how much of the step the base model can't mimic
    gain = np.where(size > 1e-9, tail_rest ** 2 / np.where(size > 1e-9, size, 1), 0)
    allowed = np.zeros(n, bool)
    allowed[L:n - L + 1] = True                              # a change needs a full window before and after
    for t in taken:
        allowed[max(0, t - L):t + L] = False                 # and must be a window away from another change
    if not allowed.any():
        return None
    c = int(np.argmax(np.where(allowed, gain, -1)))
    return c, gain[c] / max(float(rest @ rest), 1e-12)


def detect_shifts(y: pd.Series, m: int, freq: str, X: pd.DataFrame | None = None, max_shifts=3):
    """Lasting changes in level (a competitor opens, a price change, a new contract) [MMTSF 6.4.2].
    Unlike an anomaly (one odd day), the series moves to a new level and stays there.
    How: describe the series without any change (trend + weekly pattern + smooth yearly wave + promotions and
    holidays), then look for the date where "the level jumped and stayed" explains the most of what is left, add
    it, and look again (up to 3 times). A change counts if it is 10% or more and stands out strongly (F >= 30).
    Rebuilt 31 Dec 2026 (decision 111): the old method compared each date's jump with the same date in another
    year, which let hot and mild summers look like changes and echoed real changes a year earlier or later.
    Returns a list of {"date", "change" (in %, season removed), "before", "after"} (levels in the data's units)."""
    L = SHIFT_WINDOW.get(freq, 4)
    n = len(y)
    if n < 2 * L + 2:
        return []
    use_log = bool((y > 0).all())  # on a log scale a +10% change is the same size at any level
    z = (np.log(y) if use_log else y / max(np.abs(y).mean(), 1e-9)).to_numpy(float)
    base = _shift_design(y.index, m, freq, X)
    pct = lambda b: (np.exp(b) - 1) if use_log else b  # a step's size as a plain share (0.10 = 10%), up or down
    step = lambda t: (np.arange(n) >= t).astype(float)  # 0 before the change, 1 from the change on
    steps = []
    for _ in range(max_shifts):
        B = np.column_stack([base] + [step(t) for t in steps])
        found = _best_step(z, B, L, steps)
        if found is None:
            break
        c, share = found
        coef = np.linalg.lstsq(np.column_stack([B, step(c)]), z, rcond=None)[0]
        f_stat = share / max(1 - share, 1e-9) * max((n - B.shape[1]) / SHIFT_BLOCK.get(freq, 1), 1)
        if f_stat < SHIFT_F_MIN or abs(pct(coef[-1])) < SHIFT_MIN:
            break  # nothing (more) that stands out enough
        steps.append(c)
    steps.sort()
    if not steps:
        return []
    coef = np.linalg.lstsq(np.column_stack([base] + [step(t) for t in steps]), z, rcond=None)[0]
    out = []
    for j, i in enumerate(steps):
        b = coef[base.shape[1] + j]  # the size of this change, with season, trend and factors taken out
        before, after = float(y.iloc[i - L:i].median()), float(y.iloc[i:i + L].median())
        out.append({"date": y.index[i], "change": float(pct(b) * 100),
                    "before": before, "after": after})
    return out


# ---------------------------------------------------------------------------
# Sample data
# ---------------------------------------------------------------------------
def make_sample() -> pd.DataFrame:
    """Invented daily sales for 3 shops, with promotions, Italian holidays, a few
    surprises (anomalies), and 90 future days where promotions are already planned.
    Also: an average price, a few out-of-stock days, the planner's own forecast (a bit
    optimistic) and one lasting change (a competitor opens near Torino in May 2024)."""
    rng = np.random.default_rng(7)
    extra = np.random.default_rng(11)  # separate dice for the extra columns: the sales above stay the same
    hist = pd.date_range("2023-01-01", "2024-12-31", freq="D")
    fut = pd.date_range("2025-01-01", periods=90, freq="D")
    idx = hist.append(fut)
    t = np.arange(len(idx)) / 365.25
    it = hol.country_holidays("IT", years=range(2023, 2026))
    is_hol = np.isin(idx.date, list(it.keys()))
    dow_effect = np.array([0.90, 0.92, 0.95, 1.00, 1.10, 1.35, 1.05])[idx.dayofweek]
    doy = idx.dayofyear.to_numpy()
    december = 1 + 0.30 * np.exp(-(((doy - 350) / 18) ** 2))  # smooth Christmas rush
    rows = []
    shops = {"Milano": (520, 0.18, 0.30), "Roma": (430, 0.10, 0.10), "Torino": (300, -0.03, 0.35)}
    for shop, (base, growth, august_dip) in shops.items():
        promo = np.zeros(len(idx))
        for start in rng.choice(np.arange(0, len(hist) - 10), 9, replace=False):
            promo[start:start + 7] = 1
        promo[len(hist) + 20: len(hist) + 27] = 1  # planned promotions in the future
        promo[len(hist) + 60: len(hist) + 67] = 1
        august = 1 - august_dip * np.exp(-(((doy - 225) / 14) ** 2))  # smooth summer holidays
        expected = (base * (1 + growth) ** t * dow_effect * december * august
                    * (1 + 0.25 * promo) * np.where(is_hol, 0.4, 1.0))
        sales = pd.Series(expected * (1 + rng.normal(0, 0.05, len(idx))), index=idx)
        if shop == "Milano":
            sales[pd.Timestamp("2024-03-15")] *= 1.9   # special event
        if shop == "Roma":
            sales[pd.Timestamp("2023-10-10")] *= 0.25  # power cut
        if shop == "Torino":  # a competitor opens nearby: a lasting drop, not a one-off
            sales[idx >= pd.Timestamp("2024-05-06")] *= 0.78
        # Out-of-stock days: nothing to sell, so sales are 0 (but customers did want to buy)
        stockout = np.zeros(len(idx), dtype=int)
        gaps = {"Milano": "2023-11-20", "Roma": "2024-02-12", "Torino": "2024-09-09"}
        days = pd.date_range(gaps[shop], periods=3, freq="D")
        stockout[idx.isin(days)] = 1
        sales[idx.isin(days)] = 0.0
        # Average price: slowly rising, 15% off during promotions
        price = 12.0 * {"Milano": 1.08, "Roma": 1.0, "Torino": 0.94}[shop] * (1 + 0.03 * t) * (1 - 0.15 * promo)
        # The planner's own forecast, from July 2024: knows promotions and holidays, but is ~5% optimistic
        # and didn't notice Torino's drop
        planner = expected * 1.05 * (1 + extra.normal(0, 0.08, len(idx)))
        planner[idx < pd.Timestamp("2024-07-01")] = np.nan
        sales[idx > hist[-1]] = np.nan
        rows.append(pd.DataFrame({"date": idx.strftime("%Y-%m-%d"), "shop": shop,
                                  "sales": sales.round(2).to_numpy(), "promo": promo.astype(int),
                                  "price": price.round(2), "stockout": stockout,
                                  "planner_forecast": np.round(planner, 1)}))
    return pd.concat(rows, ignore_index=True)
