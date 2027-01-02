"""
Time Series Analysis & Forecasting: the screens.

  core.py    the engine (data cleaning, models, anomalies)
  i18n.py    every piece of text, in English and Italian
  report.py  the Excel report
  app.py     this file: what you see on screen

Run it on your computer with:   streamlit run app.py
"""

import json

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from plotly.subplots import make_subplots
from statsmodels.tsa.stattools import acf, adfuller, pacf

import core
import report
from guide import BOOKS, GUIDE, WALK
from i18n import HELP, METHOD, TEXTS

# ✏️ Your details: shown in the footer and in the Excel report
AUTHOR_NAME = "Francesco Calore"
AUTHOR_LINKS = {
    "LinkedIn": "https://www.linkedin.com/in/francescocalore/",
    "GitHub": "https://github.com/Sisquo82/",
}

st.set_page_config(page_title="Time Series Analysis & Forecasting", page_icon="📈", layout="wide")

# Few colors, each with one meaning [handoff section 6.4]: dark blue = history, teal = the chosen forecast and
# good news, greys = everything secondary, red = alerts and drops. Same values as .streamlit/config.toml.
# BLUE is a mid blue so history lines stay readable on the dark (navy) theme too.
BLUE, TEAL, GREY, LIGHT_GREY, RED = "#3b6ea5", "#2a9d8f", "#8d99ae", "#c0c7d0", "#d62828"
AMBER = "#d97706"  # warning text (e.g. bias above 5%), readable on both themes
OTHER_GREYS = ["#8d99ae", "#adb5bd", "#6c757d", "#b8c1cc", "#495057"]  # other models: told apart by shade


def model_color(key, highlight):
    """Teal for the model in focus (best or chosen), a shade of grey for the others."""
    if highlight:
        return TEAL
    keys = core.MODEL_KEYS + ["lgbm_global"]
    return OTHER_GREYS[keys.index(key) % len(OTHER_GREYS)] if key in keys else GREY
SENSITIVITY = {"low": 6.0, "medium": 4.5, "high": 3.5}
STEPS_PER_YEAR = {"h": 8736, "D": 364, "W": 52, "MS": 12, "QS": 4, "YS": 1}  # 364 days keeps weekdays aligned
MONTHS = {"en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
          "it": ["Gen", "Feb", "Mar", "Apr", "Mag", "Giu", "Lug", "Ago", "Set", "Ott", "Nov", "Dic"]}
DAYS = {"en": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
        "it": ["Lun", "Mar", "Mer", "Gio", "Ven", "Sab", "Dom"]}

# ---------------------------------------------------------------------------
# Language and formatting helpers
# ---------------------------------------------------------------------------
with st.sidebar:
    LANG = st.radio("Language", ["en", "it"], horizontal=True, key="lang", label_visibility="collapsed",
                    format_func=lambda c: "English" if c == "en" else "Italiano")


def t(key, **kw):
    text = TEXTS[key][LANG]
    return text.format(**kw) if kw else text


def fmt(x, signed=False):
    """1234.5 -> '1,234.5' in English, '1.234,5' in Italian."""
    if x is None or not np.isfinite(x):
        return "–"
    s = f"{x:{'+' if signed else ''},.{2 if abs(x) < 1000 else 0}f}"
    return s.translate(str.maketrans(",.", ".,")) if LANG == "it" else s


def count(n):
    s = f"{int(n):,}"
    return s.replace(",", ".") if LANG == "it" else s


def pct(x, signed=True):
    if x is None or not np.isfinite(x):
        return "–"
    s = f"{x:{'+' if signed else ''}.1f}%"
    return s.replace(".", ",") if LANG == "it" else s


def fdate(d):
    pattern = "%d/%m/%Y" if LANG == "it" else "%d %b %Y"
    return d.strftime(pattern + (" %H:%M" if d.hour or d.minute else ""))


def stable(kind, place, label, options, key, default=None, **kw):
    """A selectbox / radio / multiselect / select_slider that keeps its choice when the language
    changes. (Streamlit remembers choices by their displayed text, which changes with language,
    so we store the underlying value ourselves.)"""
    options = list(options)
    store, wkey = f"_keep_{key}", f"{key}__{LANG}"
    current = st.session_state.get(store, default)

    def sync():
        st.session_state[store] = st.session_state[wkey]

    if kind == "multiselect":
        return place.multiselect(label, options, default=[v for v in (current or []) if v in options],
                                 key=wkey, on_change=sync, **kw)
    if kind == "select_slider":
        return place.select_slider(label, options, value=current if current in options else options[0],
                                   key=wkey, on_change=sync, **kw)
    index = options.index(current) if current in options else 0
    return getattr(place, kind)(label, options, index=index, key=wkey, on_change=sync, **kw)


def stable_toggle(label, key, default=False, place=st, **kw):
    """An on/off switch that keeps its position when the language changes (same idea as stable())."""
    store, wkey = f"_keep_{key}", f"{key}__{LANG}"

    def sync():
        st.session_state[store] = st.session_state[wkey]

    return place.toggle(label, st.session_state.get(store, default), key=wkey, on_change=sync, **kw)


def years_label(v):
    """Choices of the 'History used' setting: 0 = all, 1 = last year, n = last n years."""
    return t("win_all") if v == 0 else t("win_last1") if v == 1 else t("win_years", n=v)


def model_name(k):
    return t(f"m_{k}")


def cycle_name(p):
    """7 -> 'weekly', 12 -> 'yearly'... (for a known cycle length), else 'every p steps'."""
    return t(f"cyc_{p}") if f"cyc_{p}" in TEXTS else t("cyc_n", n=p)


def feature_label(f):
    """Plain name for what LightGBM leaned on most ('weekday', 'promo'...)."""
    if f.startswith("x_"):
        return t("f_holiday_factor") if f == "x_holiday" else f[2:]
    if f.startswith("recent_"):
        return t("feat_recent")
    return t(f"feat_{f}") if f"feat_{f}" in TEXTS else f


def describe(note):
    """A short, plain description of the settings each model ended up using."""
    kind, d = note
    season = lambda s: t("note_season", cycle=cycle_name(s)) if s > 1 else t("note_no_season")
    if kind == "ma":
        return t("bm_seasonal", k=d["k"], cycle=cycle_name(m)) if d["kind"] == "seasonal" else t("bm_plain", k=d["k"])
    if kind == "naive":
        return t("note_naive", m=d["m"])
    if kind == "ets":
        words = ets_words(d["method"])
        return f"{d['method']}{': ' + words if words else ''} · {season(d['season'])}"
    if kind in ("theta", "ces"):
        return season(d["season"])
    if kind == "arima":
        return (d["label"] + (t("note_reg_yearly") if d.get("yearly") else "")
                + (t("note_with_factors", n=d["factors"]) if d["factors"] else ""))
    if kind == "bottom_up":
        return t("note_bottom_up", n=d["n"])
    if kind == "mstl":
        return t("note_mstl", cycles=" + ".join(cycle_name(p) for p in d["cycles"]))
    if kind == "croston":
        return t("note_croston")
    if kind == "combo":
        return t("note_combo", models=", ".join(model_name(x) for x in d["members"]))
    if kind == "lgbm":
        return t("note_lgbm", top=", ".join(feature_label(f) for f in d["top"]))
    if kind == "lgbm_global":
        return t("note_lgbm_global", n=d["series"])
    text = t("note_reg") + (t("note_reg_yearly") if d["yearly"] else "")
    return text + (t("note_with_factors", n=d["factors"]) if d["factors"] else "")


def footer():
    links = " · ".join(f'<a href="{u}" target="_blank">{n}</a>' for n, u in AUTHOR_LINKS.items() if u)
    st.divider()
    st.markdown(
        f"<div style='text-align:center;color:#6b7280;font-size:0.9rem;padding-bottom:0.5rem'>"
        f"{t('footer_credit', name=f'<b>{AUTHOR_NAME}</b>')}{' · ' + links if links else ''}</div>",
        unsafe_allow_html=True,
    )
    theme_toggle()


def guide_button(key, place=st, name=None, compact=False):
    """The "📖 Guide" button next to a chart or number: opens the guide entry right there (handoff 4.3).
    Texts come from guide.py; the popover has a fixed key because its label is translated.
    name: shown on the button when several sit side by side (e.g. "📖 Guide · ARIMA").
    compact: just "📖" (with "Guide" on hover), for narrow places like the sidebar."""
    entry = GUIDE[key]
    label = "📖" if compact else t("g_button") + (f" · {name}" if name else "")
    with place.popover(label, key=f"guide_{key}", help=t("g_button") if compact else None):
        render_entry(entry)


def render_entry(entry):
    """One guide entry: title, "In short", what / how / why, and the deeper layer with sources.
    Shared by the 📖 pop-ups and the walk-through in the Guide tab."""
    i = 0 if LANG == "en" else 1
    st.markdown(f"#### {entry['title'][i]}")
    st.info(f"**{t('g_tldr')}** {entry['tldr'][i]}", icon="💡")  # the point first, for skimmers
    if entry["kind"] == "theory_only":
        st.info(t("g_theory_only", why=entry["why_not"][i]))
    for part in ("what", "how", "why"):
        if part in entry:
            st.markdown(f"**{t('g_' + part)}**\n\n{entry[part][i]}")
    with st.expander(t("g_deeper")):
        st.markdown(entry["deep"][i])
        st.markdown(f"**{t('g_sources')}**")
        icons = {"green": "🟢", "yellow": "🟡", "red": "🔴"}
        for book in dict.fromkeys(src["book"] for src in entry["sources"]):  # each book once, in order
            lines = [f"*{BOOKS[book]}*"]
            for src in (x for x in entry["sources"] if x["book"] == book):
                where = f"[{src['where'][i]}]({src['url']})" if src.get("url") else src["where"][i]
                when = f" · {t('g_checked', date=fdate(pd.Timestamp(src['checked'])))}" if src.get("checked") else ""
                lines.append(f"- {icons[src['status']]} {where} <small>({t('g_status_' + src['status'])}{when})</small>")
            st.markdown("\n".join(lines), unsafe_allow_html=True)


def ets_words(method):
    """'ETS(M,N,M)' -> 'no trend, season grows with the level' [FPP 8.4]. The letters are Error, Trend, Season;
    the error letter is left to the guide (it changes the uncertainty, not the shape of the forecast)."""
    try:
        _, trend, season_type = method[method.index("(") + 1:method.index(")")].split(",")
    except ValueError:
        return ""
    words = [TEXTS.get(f"ets_t_{trend}", {}).get(LANG), TEXTS.get(f"ets_s_{season_type}", {}).get(LANG)]
    return ", ".join(w for w in words if w)


def theme_toggle():
    """A light/dark button in the top bar, visible on every tab and while scrolling.
    Streamlit has no command to change the theme from Python, so this small script presses Streamlit's own
    theme buttons (menu ⋮ → Light / Dark) for the visitor: nothing reloads, nothing is lost.
    It only reads and clicks Streamlit's menu; it sends nothing anywhere. Texts come from i18n.py."""
    labels = json.dumps({"to_dark": t("theme_to_dark"), "to_light": t("theme_to_light"),
                         "tip": t("theme_tip")})
    st.html(f"""<script>
(() => {{
  window.__tsThemeLabels = {labels};            // refreshed on every run, so the language follows the switch
  if (window.__tsThemeTimer) return;           // the rest is set up once per page
  const dark = () => {{                         // is the page dark right now? (from its background color)
    const app = document.querySelector('.stApp'); if (!app) return false;
    const [r, g, b] = getComputedStyle(app).backgroundColor.match(/\\d+/g).map(Number);
    return (0.299 * r + 0.587 * g + 0.114 * b) < 128;
  }};
  const wait = (sel, tries = 40) => new Promise(ok => {{
    const look = () => {{ const el = document.querySelector(sel);
      if (el || !tries--) ok(el); else setTimeout(look, 50); }};
    look();
  }});
  async function flip() {{
    const target = dark() ? 'Light' : 'Dark';
    const menu = document.querySelector('[data-testid="stMainMenu"] button'); if (!menu) return;
    menu.click();
    const item = await wait('[data-testid="stMainMenuItem-theme-' + target + '"]');
    if (item) item.click();
    if (document.querySelector('[data-testid="stMainMenuPopover"]'))
      document.dispatchEvent(new KeyboardEvent('keydown', {{key: 'Escape', bubbles: true}}));
  }}
  function draw() {{                            // (re)place the button and keep its text up to date
    const L = window.__tsThemeLabels;
    let btn = document.getElementById('ts-theme-toggle');
    if (!btn) {{
      btn = document.createElement('button'); btn.id = 'ts-theme-toggle'; btn.type = 'button';
      btn.style.cssText = 'margin-right:8px;padding:4px 12px;border-radius:999px;cursor:pointer;' +
        'font:inherit;font-size:0.85rem;background:transparent;color:inherit;' +
        'border:1px solid rgba(141,153,174,0.6);white-space:nowrap';
      btn.addEventListener('click', flip);
      const menu = document.querySelector('[data-testid="stMainMenu"]');
      if (menu && menu.parentElement) menu.parentElement.insertBefore(btn, menu);
      else {{ btn.style.cssText += ';position:fixed;top:12px;right:64px;z-index:999990'; document.body.appendChild(btn); }}
    }}
    const text = dark() ? L.to_light : L.to_dark;
    if (btn.textContent !== text) btn.textContent = text;
    btn.title = L.tip; btn.setAttribute('aria-label', text);
  }}
  window.__tsThemeTimer = setInterval(draw, 400);
  draw();
}})();
</script>""", unsafe_allow_javascript=True)


# ---------------------------------------------------------------------------
# Cached wrappers: work done once is remembered, so the app stays fast
# ---------------------------------------------------------------------------
@st.cache_data(show_spinner=False)
def c_sample():
    return core.make_sample()


@st.cache_data(show_spinner=False)
def c_load(name, data):
    return core.load_file(name, data)


@st.cache_data(show_spinner=False)
def c_detect(df):
    return core.detect_columns(df)


@st.cache_data(show_spinner=False)
def c_prepare(df, date_col, value_col, series_col, series_name, factors, freq, agg, fill, opt=(None, None, None)):
    """opt = the optional columns: (out of stock, my forecast, price)."""
    return core.prepare_series(df, date_col, value_col, series_col, series_name, factors, freq, agg, fill, *opt)


@st.cache_data(show_spinner=False)
def _c_exog(start, periods, freq, user_X, country):
    index = pd.date_range(start, periods=periods, freq=freq)
    return core.build_exog(index, freq, None if user_X is None else user_X.set_axis(index), country)


def c_exog(index, freq, user_X, country):
    """Dates are passed as (start, length) because the cache can't store date indexes."""
    return _c_exog(index[0], len(index), freq, user_X, country)


@st.cache_data(show_spinner=False, max_entries=500)  # limit memory on the free hosting
def c_run_one(key, y, X, Xf, horizon, m, freq, cycles, size, starts):
    """One model's tests + forecast, remembered. Each model is remembered separately, so unticking
    one model (or changing the band level) doesn't re-run the others."""
    return core.run_one(key, y, X, Xf, horizon, m, freq, cycles, size, starts)


def c_run(y, X, Xf, horizon, m, models, level, freq, cycles, progress=None):
    """Runs and tests all models (the slow part is remembered per model, see c_run_one)."""
    return core.run_models(y, X, Xf, horizon, m, list(models), level, freq, cycles,
                           progress=progress, runner=c_run_one)


@st.cache_data(show_spinner=False)
def c_anomalies(y, m, threshold, X):
    return core.detect_anomalies(y, m, threshold, X)


@st.cache_data(show_spinner=False, max_entries=20)
def c_global(series, horizon, m, freq, plans):
    return core.run_global(series, horizon, m, freq, plans)


@st.cache_data(show_spinner=False)
def c_shifts(y, m, freq, X):
    return core.detect_shifts(y, m, freq, X)


@st.cache_data(show_spinner=False)
def c_seasons(y, freq):
    return core.detect_seasons(y, freq)


@st.cache_data(show_spinner=False)
def c_analyze(y, freq, m, X):
    return core.analyze(y, freq, m, X)


@st.cache_data(show_spinner=False)
def c_decompose(y, m):
    """Trend + season + noise for the Patterns charts, remembered (slow on long series)."""
    return core.decompose(y, m)


@st.cache_data(show_spinner=False)
def c_quality(df, date_col, value_col, series_col, series_name, factors, freq, agg, fill, m, opt=(None, None, None)):
    prepared = c_prepare(df, date_col, value_col, series_col, series_name, factors, freq, agg, fill, opt)
    return core.quality_checks(df, date_col, value_col, series_col, series_name, freq, prepared, m)


# ---------------------------------------------------------------------------
# Sidebar: data and settings
# ---------------------------------------------------------------------------
with st.sidebar:
    c1, c2 = st.columns([3, 1], vertical_alignment="center")
    c1.header(t("sb_data"))
    guide_button("g_sb_data", place=c2, compact=True)  # one guide entry per sidebar section (decision 101)
    source = stable("radio", st, t("data_source"), ["sample", "upload"], "source", format_func=lambda s: t(f"src_{s}"))
    raw, data_id = None, None
    if source == "upload":
        # A fixed key keeps the uploaded file when the language (and so the label) changes
        up = st.file_uploader(t("upload_label"), type=["csv", "txt", "xlsx"], help=t("upload_help"), key="upload_file")
        if up is not None:
            try:
                raw, data_id = c_load(up.name, up.getvalue()), f"{up.name}:{up.size}"
            except Exception as e:
                st.error(t("read_error", err=e))
    else:
        raw, data_id = c_sample(), "sample"
        st.caption(t("sample_caption"))

st.title(t("title"))
st.caption(t("subtitle"))

if raw is None or raw.empty:
    st.info(t("welcome"))
    st.markdown(t("welcome_format"))
    footer()
    st.stop()

date_cols, num_cols, cat_cols = c_detect(raw)
if not date_cols or not num_cols:
    st.error(t("no_columns"))
    st.dataframe(raw.head(20))
    footer()
    st.stop()

k = data_id  # widget keys include the dataset, so switching files starts fresh
with st.sidebar:
    c1, c2 = st.columns([3, 1], vertical_alignment="center")
    c1.header(t("sb_columns"))
    guide_button("g_sb_columns", place=c2, compact=True)  # one guide entry per sidebar section (decision 101)
    date_col = st.selectbox(t("date_col"), date_cols, key=f"date_{k}")
    # Short files whose dates fit two readings (01/03 ... 10/03: ten days in March, or January to October):
    # ask which one is meant, day first preselected (decision 112). Longer files never show this.
    readings = core.date_readings(raw[date_col])
    if readings:
        span = lambda d: (f"{d.min().day} {MONTHS[LANG][d.min().month - 1]} {d.min().year} … "
                          f"{d.max().day} {MONTHS[LANG][d.max().month - 1]} {d.max().year}")
        dayfirst = stable("radio", st, t("dates_two_ways"), [True, False], f"dfirst_{k}_{date_col}", default=True,
                          format_func=lambda v: t("dates_day_first" if v else "dates_month_first",
                                                  span=span(readings[v].dropna())),
                          help=t("dates_two_ways_help"))
        raw = raw.copy()  # the loaded file is cached: change a copy, not the original
        raw[date_col] = readings[dayfirst]
    series_col = stable("selectbox", st, t("series_col"), [None] + cat_cols, f"scol_{k}",
                         default=cat_cols[0] if cat_cols else None,
                         format_func=lambda c: t("none_single") if c is None else c, help=t("series_col_help"))
    value_opts = [c for c in num_cols if c != date_col]
    value_col = st.selectbox(t("value_col"), value_opts, key=f"val_{k}")
    # Optional columns [DFBP ch.3, 11, 12]: each is used only if the user picks it
    with st.expander(t("sb_optional"), expanded=k == "sample"):
        others = [None] + [c for c in value_opts if c != value_col]
        none_label = lambda c: t("opt_none") if c is None else c
        pick_default = lambda name: name if k == "sample" and name in others else None
        stockout_col = stable("selectbox", st, t("opt_stockout"), others, f"so_{k}", default=pick_default("stockout"),
                              format_func=none_label, help=t("opt_stockout_help"))
        planner_col = stable("selectbox", st, t("opt_planner"), others, f"pl_{k}",
                             default=pick_default("planner_forecast"), format_func=none_label,
                             help=t("opt_planner_help"))
        price_col = stable("selectbox", st, t("opt_price"), others, f"pr_{k}", default=pick_default("price"),
                           format_func=none_label, help=t("opt_price_help"))
        # For the forecast CSV only (the data contract, decision 108): what the series are, and their unit
        series_are = stable("radio", st, t("opt_series_are"), ["item", "site"], "series_are", default="site"
                            if k == "sample" else "item", format_func=lambda v: t(f"opt_series_{v}"),
                            horizontal=True, help=t("opt_series_are_help"))
        unit = st.text_input(t("opt_unit"), key="unit", placeholder=t("opt_unit_ph"), help=t("opt_unit_help"))
    opt = (stockout_col, planner_col, price_col)
    special = {stockout_col, planner_col}  # these aren't outside factors (price can be both)
    factor_opts = [c for c in value_opts if c != value_col and c not in special]
    factors = st.multiselect(t("factors"), factor_opts,
                             default=[f for f in (["promo"] if k == "sample" else []) if f in factor_opts],
                             help=t("factors_help"), key=f"fac_{k}")
    country = stable("selectbox", st, t("holidays"), [None] + list(core.HOLIDAY_COUNTRIES), f"hol_{k}",
                     default="IT" if k == "sample" else None, help=t("holidays_help"),
                     format_func=lambda c: t("no_holidays") if c is None else core.HOLIDAY_COUNTRIES[c])

    c1, c2 = st.columns([3, 1], vertical_alignment="center")
    c1.header(t("sb_time"))
    guide_button("g_sb_time", place=c2, compact=True)  # one guide entry per sidebar section (decision 101)
    guessed = core.guess_frequency(core.to_dates(raw[date_col]))
    freq_key = f"freq_{k}_{date_col}" + (f"_{dayfirst}" if readings else "")  # new reading = fresh guess
    freq_label = stable("selectbox", st, t("freq"), core.FREQUENCIES, freq_key, default=guessed,
                        format_func=lambda f: t(f"freq_{f}"), help=t("freq_help"))
    agg = stable("selectbox", st, t("agg"), core.AGGREGATIONS, f"agg_{k}", format_func=lambda a: t(f"agg_{a}"),
                 help=t("agg_help"))
    fill = stable("selectbox", st, t("fill"), core.FILL_METHODS, f"fill_{k}", format_func=lambda f: t(f"fill_{f}"))
    freq, default_m = core.FREQUENCIES[freq_label]

# Which series exist? "Long" files have a category column (shop, product...);
# "wide" files have one number column per series.
if series_col:
    targets = sorted(raw[series_col].dropna().astype(str).unique())
else:
    targets = [c for c in value_opts if c not in factors and c not in opt]


def prep_target(target, with_factors=True):
    if series_col:
        return c_prepare(raw, date_col, value_col, series_col, target,
                         tuple(factors) if with_factors else (), freq, agg, fill, opt)
    # Wide files (one column per series): the optional columns, if any, apply to every series
    return c_prepare(raw, date_col, target, None, None,
                     tuple(f for f in factors if f != target) if with_factors else (), freq, agg, fill, opt)


if series_col:
    target = st.selectbox(t("series_pick", col=series_col), targets, key=f"series_{k}_{series_col}")
else:
    target = value_col
P_all = prep_target(target)  # the full history: overview charts, data checks, lasting changes
y_all = P_all.y
y = y_all
if len(y) < 8:
    st.error(t("too_few", n=len(y), freq=t(f"freq_{freq_label}").lower()))
    footer()
    st.stop()

# Season length: pre-filled with the main cycle found in the data, if any [MMTSF ch.8.5].
# (Shown at the bottom of "Time settings" in the sidebar; each series keeps its own value.)
seasons = c_seasons(y, freq)
main_cycle = core.SEASON_CANDIDATES.get(freq, [None])[0] if freq != "YS" else None
detected_m = main_cycle if any(p == main_cycle for p, _ in seasons) else None
with st.sidebar:
    m = int(st.number_input(t("season_len"), 1, 400, detected_m or default_m, help=t("season_help"),
                            key=f"m_{k}_{freq_label}_{target}"))
    if seasons:
        st.caption(t("season_detected", cycles=", ".join(f"{cycle_name(p)} ({p})" for p, _ in seasons)))
    else:
        st.caption(t("season_none"))
    # Long, detailed histories: analysis and models use a recent window, which keeps the app fast
    # and the models focused on today's patterns [MMTSF ch.6]. Shown only when it makes a difference.
    win_years = 0
    default_years = core.WINDOW_YEARS.get(freq, 0)
    if default_years and len(y_all) > core.window_steps(freq, default_years):
        full_years = len(y_all) / core.YEAR_STEPS[freq]
        choices = [v for v in (1, 2, 3, 5, 10) if v < full_years] + [0]  # 0 = all the history
        win_years = stable("selectbox", st, t("win_label"), choices, f"win_{k}_{freq_label}", default=default_years,
                           format_func=years_label, help=t("win_help"))


def windowed(Pi):
    """A prepared series cut to the recent window chosen in the sidebar (unchanged if shorter)."""
    return core.recent(Pi, freq, win_years)


P = windowed(P_all)  # what the analysis, anomalies and models work on
y = P.y
factor_ok = bool(factors) and len(P.X_future) > 0      # can user factors be used for the future?
X_known = c_exog(y.index, freq, P.X if factors else None, country)      # for anomalies & drivers
X_fc = X_known if (factor_ok or not factors) else c_exog(y.index, freq, None, country)
# Lasting changes look at the full history (it's fast, and an old change of level is still useful context)
X_all = X_known if len(y_all) == len(y) else c_exog(y_all.index, freq, P_all.X if factors else None, country)
# Lasting changes in level [MMTSF ch.6.4]. Not on hourly data: tested on the public PJM energy file, every
# region showed ~3 "changes" that were long weather spells (cold snaps, heatwaves), not a new normal.
shifts_off = freq == "h"
shifts = [] if shifts_off else c_shifts(y_all, m, freq, X_all)

label = f"{value_col} · {target}" if series_col else value_col
st.caption(t("series_caption", name=label, freq=t(f"freq_{freq_label}").lower(), n=count(len(y_all)),
             start=fdate(y_all.index[0]), end=fdate(y_all.index[-1])))
if len(y) < len(y_all):  # say plainly that only the recent part is analysed and modelled
    st.caption(t("win_caption", n=count(len(y)), total=count(len(y_all)), start=fdate(y.index[0]),
                 years=years_label(win_years).lower()))
# Tip: very detailed data over many years is often more useful (and much faster) one level up [DFBP ch.5]
coarser = {"h": "daily", "D": "weekly"}.get(freq)
if coarser and len(y_all) > core.window_steps(freq, core.WINDOW_YEARS[freq]):
    st.info(t("tip_coarser", freq=t(f"freq_{freq_label}").lower(), years=round(len(y_all) / core.YEAR_STEPS[freq]),
              coarser=t(f"freq_{coarser}").lower()), icon="💡")

# What the results depend on: used for the All series cache and the forecast CSV's version id
base_sig = (data_id, date_col, value_col, series_col, tuple(factors), freq, agg, fill, m, country, win_years)
# The Guide comes first on screen (on trial, 2 Jan 2027); tabs[0] is still Data analysis, and Method stays last
guide_tab, *tabs = st.tabs([t("tab_help"), t("tab_analysis"), t("tab_anom"), t("tab_forecast"), t("tab_all"),
                            t("tab_method")])

# ---------------------------------------------------------------------------
# Tab: Guide. Filled before the others: it is the first thing visitors see, and the forecasts take a while
# ---------------------------------------------------------------------------
with guide_tab:
    st.markdown(HELP[LANG])
    # "Walk me through": every guide entry in the order a visitor meets it (decision 107)
    st.divider()
    st.subheader(t("w_title"))
    st.caption(t("w_caption", n=len(WALK)))
    st.session_state.setdefault("walk_step", 0)

    def walk_to(step):
        st.session_state.walk_step = step % len(WALK)
        st.session_state[f"walk_jump__{LANG}"] = st.session_state.walk_step

    def walk_label(j):
        place, key = WALK[j]
        return f"{j + 1}. {t(place).split('· ')[-1]} · {GUIDE[key]['title'][0 if LANG == 'en' else 1]}"

    jump_key = f"walk_jump__{LANG}"
    st.selectbox(t("w_jump"), range(len(WALK)), index=st.session_state.walk_step, key=jump_key,
                 format_func=walk_label, on_change=lambda: walk_to(st.session_state[jump_key]))
    c1, c2, c3 = st.columns([1, 2, 1])
    c1.button(t("w_prev"), key="walk_prev", on_click=walk_to, args=(st.session_state.walk_step - 1,),
              disabled=st.session_state.walk_step == 0)
    c2.caption(t("w_where", n=st.session_state.walk_step + 1, total=len(WALK),
                 place=t(WALK[st.session_state.walk_step][0])))
    c3.button(t("w_next"), key="walk_next", on_click=walk_to, args=(st.session_state.walk_step + 1,),
              disabled=st.session_state.walk_step == len(WALK) - 1)
    with st.container(border=True):
        render_entry(GUIDE[WALK[st.session_state.walk_step][1]])


def add_stockout_marks(fig, Pi=None):
    """Grey markers on periods that were out of stock: their values are estimates, not real sales.
    Pi = which prepared series the chart shows (default: the recent window)."""
    Pi = Pi or P
    if Pi.stockout is not None and (Pi.stockout > 0).any():
        hit = Pi.stockout[Pi.stockout > 0].index
        fig.add_scatter(x=hit, y=Pi.y.reindex(hit), mode="markers", name=t("so_marker"),
                        marker=dict(color=GREY, size=9, symbol="x"))
    return fig


LONG_LINE = 5000  # lines with more points than this are drawn with the browser's fast (WebGL) graphics


def line_layout(fig, height=420, slider=False):
    """Common look for line charts. slider=True adds the zoom strip under the chart."""
    # Plotly adds dots to short lines by default; keep plain lines (anomaly markers stay)
    fig.update_traces(mode="lines", selector=lambda tr: tr.type == "scatter" and tr.mode is None)
    fig.update_layout(height=height, margin=dict(t=30, b=10), hovermode="x unified",
                      legend=dict(orientation="h", y=1.1))
    long = [tr.type == "scatter" and tr.x is not None and len(tr.x) > LONG_LINE for tr in fig.data]
    if any(long):
        # Big files (e.g. 120,000 hourly points): ordinary drawing makes the page lag, the fast mode
        # doesn't. Same look; the zoom strip is left out because it can't show fast-mode lines.
        traces = [go.Scattergl({k: v for k, v in tr.to_plotly_json().items() if k != "type"}) if is_long else tr
                  for tr, is_long in zip(fig.data, long)]
        fig = go.Figure(data=traces, layout=fig.layout)
    elif slider:
        fig.update_xaxes(rangeslider_visible=True)
    return fig


# ---------------------------------------------------------------------------
# Tab: Data analysis (EDA). Look at the data before modelling [DFBP ch.14-15].
# Sections: Findings -> Quality -> Overview -> Patterns -> Forecastability -> Drivers -> All series
# ---------------------------------------------------------------------------
LIGHT = {"ok": "🟢", "warn": "🟡", "bad": "🔴"}


def season_labels(idx):
    if freq_label == "monthly" and m == 12:
        names = MONTHS[LANG]
        return [names[i - 1] for i in idx.month], names
    if freq_label == "daily" and m == 7:
        names = DAYS[LANG]
        return [names[i] for i in idx.dayofweek], names
    if freq_label == "hourly" and m == 24:
        return [f"{h:02d}:00" for h in idx.hour], [f"{h:02d}:00" for h in range(24)]  # "19:00", not "19"
    if freq_label == "quarterly" and m == 4:
        return [f"Q{q}" for q in idx.quarter], ["Q1", "Q2", "Q3", "Q4"]
    return [str(i % m + 1) for i in range(len(idx))], [str(i) for i in range(1, m + 1)]


def hourly_day():
    """True when the season is the 24-hour day, so its positions are clock times ("19:00")."""
    return freq_label == "hourly" and m == 24


def strength_words(v):
    return t("s_very_strong") if v > 0.8 else t("s_strong") if v > 0.6 else t("s_moderate") if v > 0.3 else t("s_weak")


def num(v, digits=2):
    s = f"{v:.{digits}f}"
    return s.replace(".", ",") if LANG == "it" else s


def quality_text(c):
    """One plain sentence per data check."""
    key = c["check"]
    if key == "gaps":
        return t("q_gaps_ok") if c["n"] == 0 else t("q_gaps", n=count(c["n"]), share=pct(c["share"], False),
                                                      how=t(f"fill_{fill}").lower())
    if key == "dates":
        return t("q_dates_ok") if c["n"] == 0 else t("q_dates", n=count(c["n"]))
    if key == "dups":
        return t("q_dups_ok") if c["n"] == 0 else t("q_dups", n=count(c["n"]), how=t(f"agg_{agg}").lower())
    if key == "values":
        return t("q_values_ok") if c["level"] == "ok" else t("q_values", text=count(c["text"]), neg=count(c["neg"]))
    if key == "zeros":
        if c["share"] == 0:
            return t("q_zeros_ok")
        return t("q_zeros_warn" if c["level"] != "ok" else "q_zeros_some", share=pct(c["share"], False),
                 run=count(c["run"]))
    if key == "stockout":
        return t("q_stockout_none") if c["n"] == 0 else t("q_stockout", n=count(c["n"]))
    years = num(c["years"], 1)
    if c["level"] == "bad":
        return t("q_history_bad", n=count(c["n"]), m=c["m"])
    return t("q_history_ok" if c["level"] == "ok" else "q_history_warn", years=years, n=count(c["n"]))


def forecastability_label(e):
    return t("fc_easy") if e < 15 else t("fc_moderate") if e < 30 else t("fc_hard")


def benchmark_desc(bm):
    if bm["kind"] == "seasonal":
        return t("bm_seasonal", k=bm["k"], cycle=cycle_name(m))
    return t("bm_plain", k=bm["k"])


def seasonal_profile(stl):
    """Average % above/below the trend at each position of the season (e.g. each weekday)."""
    labels, order = season_labels(y.index)
    level = y.mean() or 1
    return ((y - stl.trend) / level * 100).groupby(np.asarray(labels)).mean().reindex(order)


def build_findings(A, stl, quality):
    """3-6 plain-language findings for the top of the tab (and the Excel report)."""
    out = []
    g = A["growth"]
    if g and np.isfinite(g["pct"]):
        out.append(t("fi_growth_yoy" if g["kind"] == "yoy" else "fi_growth_trend", p=pct(g["pct"]),
                     word=t("fi_up") if g["pct"] >= 0 else t("fi_down")))
    if stl is not None and A["strengths"][1] > 0.3:
        prof = seasonal_profile(stl)
        # Hours read "at 19:00" ("alle 19:00"); weekdays and months keep "on Monday"
        out.append(t("fi_season_h" if hourly_day() else "fi_season", cycle=cycle_name(m),
                     w=strength_words(A["strengths"][1]), top=prof.idxmax(), top_v=pct(prof.max()), low=prof.idxmin(), low_v=pct(prof.min())))
    extra = [p for p, _ in seasons if p != m]
    if extra:
        out.append(t("fi_extra_cycle", cycle=cycle_name(extra[0])))
    bm, dc = A["benchmark"], A["demand"]
    if bm:
        out.append(t("fi_forecastability", label=forecastability_label(bm["mae_pct"]).lower(),
                     e=pct(bm["mae_pct"], False), cls=t(f"dc_{dc['cls']}").lower()))
    events = [d for d in A["drivers"] if d["kind"] == "event"]
    for d in sorted(events, key=lambda d: -abs(d["uplift"]))[:2]:
        out.append(t("fi_event", name=factor_label(d["name"]), v=pct(d["uplift"])))
    numbers = [d for d in A["drivers"] if d["kind"] == "number" and abs(d["corr"]) >= 0.3]
    for d in numbers[:1]:
        out.append(t("fi_corr", name=d["name"], r=num(d["corr"]),
                     word=t("fi_together") if d["corr"] > 0 else t("fi_opposite")))
    for s in shifts[:2]:  # lasting changes matter more for forecasting than one-off surprises
        out.append(shift_text(s))
    issues = [c for c in quality if c["level"] != "ok"]
    out.append(t("fi_quality_issues", n=len(issues)) if issues else t("fi_quality_ok"))
    return out


def shift_text(s):
    return t("fi_shift", date=fdate(s["date"]), p=pct(abs(s["change"]), False),
             word=t("fi_shift_up") if s["change"] > 0 else t("fi_shift_down"),
             before=fmt(s["before"]), after=fmt(s["after"]))


def factor_label(name):
    return t("f_holiday_factor") if name == "holiday" else name


def heatmap_fig(z, x, y_labels, height=320):
    fig = go.Figure(go.Heatmap(z=z, x=x, y=y_labels, colorscale="Blues", hoverongaps=False))
    fig.update_layout(height=height, margin=dict(t=10, b=10))
    return fig


def calendar_heatmap():
    """A grid coloured by value: spots weekly rhythms, holidays and seasons at a glance."""
    s = y_all
    if freq == "D":
        s = y_all.iloc[-728:]  # last 2 years at most
        weeks = s.index.to_period("W").start_time
        z = pd.DataFrame({"w": weeks, "d": s.index.dayofweek, "v": s.values}).pivot_table("v", "d", "w")
        return heatmap_fig(z.values, list(z.columns), [DAYS[LANG][i] for i in z.index])  # real dates: tidy axis
    if freq == "h":
        z = pd.DataFrame({"h": s.index.hour, "d": s.index.dayofweek, "v": s.values}).pivot_table("v", "h", "d")
        return heatmap_fig(z.values, [DAYS[LANG][i] for i in z.columns], [str(h) for h in z.index], 480)
    if freq in ("W", "MS", "QS"):
        pos = {"W": s.index.isocalendar().week.to_numpy(), "MS": s.index.month, "QS": s.index.quarter}[freq]
        z = pd.DataFrame({"p": pos, "yr": s.index.year, "v": s.values}).pivot_table("v", "yr", "p")
        xs = [MONTHS[LANG][p - 1] for p in z.columns] if freq == "MS" else \
             [f"Q{p}" for p in z.columns] if freq == "QS" else [str(p) for p in z.columns]
        return heatmap_fig(z.values, xs, [str(v) for v in z.index], max(220, 40 * len(z)))
    return None


def year_overlay():
    """Each year as its own line on a Jan-Dec axis: growth and seasonal shape in one picture."""
    s = y_all
    if freq == "h":
        s = y_all.resample("D").mean()
    if freq in ("h", "D"):
        s = s.rolling(7, min_periods=1).mean()  # weekly average, so the lines are readable
    years = sorted(set(s.index.year))
    if len(years) < 2 or freq == "YS":
        return None
    fig = go.Figure()
    for yr in years:
        part = s[s.index.year == yr]
        x = [d.replace(year=2000) for d in part.index]
        fig.add_scatter(x=x, y=part.values, name=str(yr), line=dict(width=2.5 if yr == years[-1] else 1.5))
    ticks = pd.date_range("2000-01-01", periods=12, freq="MS")
    fig.update_xaxes(tickvals=ticks, ticktext=MONTHS[LANG])
    return line_layout(fig, 400)


with tabs[0]:
    A = c_analyze(y, freq, m, X_known)
    quality = c_quality(raw, date_col, target if not series_col else value_col, series_col,
                        target if series_col else None, (), freq, agg, fill, m, opt)
    stl = c_decompose(y, m)

    # --- Findings ---
    c1, c2 = st.columns([5, 1], vertical_alignment="center")
    c1.subheader(t("an_findings"))
    guide_button("g_an_findings", place=c2)
    findings = build_findings(A, stl, quality)
    st.markdown("\n".join(f"- {f}" for f in findings))

    # --- 1. Data quality ---
    worst = "bad" if any(c["level"] == "bad" for c in quality) else \
        "warn" if any(c["level"] == "warn" for c in quality) else "ok"
    with st.expander(f"{LIGHT[worst]} {t('an_quality')}", expanded=worst != "ok"):
        guide_button("g_an_quality")  # one guide entry per section (decision 102)
        for c in quality:
            st.markdown(f"{LIGHT[c['level']]} **{t('qc_' + c['check'])}**: {quality_text(c)}")
        st.caption(t("an_quality_caption"))
        table = y_all.rename_axis(t("col_date")).reset_index()
        if st.toggle(t("see_data"), False, key="see_data"):
            st.dataframe(table, width="stretch", height=300)
        st.download_button(t("dl_csv"), table.to_csv(index=False), "cleaned_series.csv", "text/csv")

    # --- 2. Overview ---
    with st.expander(f"📊 {t('an_overview')}", expanded=True):
        guide_button("g_an_overview")  # one guide entry per section (decision 102)
        # The overview always shows the FULL history, even when a recent window is used for analysis
        c = st.columns(5)
        c[0].metric(t("k_points"), count(len(y_all)))
        c[1].metric(t("k_avg"), fmt(y_all.mean()))
        c[2].metric(t("k_min"), fmt(y_all.min()))
        c[3].metric(t("k_max"), fmt(y_all.max()))
        g = A["growth"]
        if g and np.isfinite(g["pct"]):
            c[4].metric(t("k_growth_yoy") if g["kind"] == "yoy" else t("k_growth_trend"), pct(g["pct"]),
                        help=t("k_growth_help"))

        v_line, v_year, v_cal, v_dist, v_growth = st.tabs(
            [t("ov_line"), t("ov_year"), t("ov_calendar"), t("ov_dist"), t("ov_growth")])
        with v_line:
            col1, col2 = st.columns([1, 3])
            show_roll = col1.toggle(t("show_ma"), True)
            top = max(3, min(len(y_all) // 3, 400))
            window = col2.slider(t("ma_window"), 2, top, min(max(m, 3), top), disabled=not show_roll)
            fig = go.Figure()
            fig.add_scatter(x=y_all.index, y=y_all, name=label, line=dict(color=BLUE, width=1.5))
            if show_roll:
                roll = y_all.rolling(window, center=True)
                mid, sd = roll.mean(), roll.std()
                fig.add_scatter(x=y_all.index, y=mid + sd, line=dict(width=0), showlegend=False, hoverinfo="skip")
                fig.add_scatter(x=y_all.index, y=mid - sd, fill="tonexty", fillcolor="rgba(42,157,143,0.12)",
                                line=dict(width=0), name=t("std_band"), hoverinfo="skip")
                fig.add_scatter(x=y_all.index, y=mid, name=t("ma_name", w=window), line=dict(color=TEAL, width=2.5))
            add_stockout_marks(fig, P_all)
            st.plotly_chart(line_layout(fig, 430, slider=True), width="stretch")
        with v_year:
            fig = year_overlay()
            if fig is None:
                st.info(t("ov_year_need"))
            else:
                st.plotly_chart(fig, width="stretch")
                st.caption(t("ov_year_caption") + (" " + t("ov_year_smoothed") if freq in ("h", "D") else ""))
        with v_cal:
            fig = calendar_heatmap()
            if fig is None:
                st.info(t("ov_calendar_need"))
            else:
                st.plotly_chart(fig, width="stretch")
                st.caption(t("ov_calendar_caption"))
        with v_dist:
            labels, order = season_labels(y_all.index)
            fig = make_subplots(rows=1, cols=2, column_widths=[0.4, 0.6],
                                subplot_titles=[t("ov_hist"), t("ov_box", cycle=cycle_name(m))])
            fig.add_histogram(x=y_all, marker_color=BLUE, row=1, col=1, nbinsx=30)
            fig.add_box(x=labels, y=y_all.values, marker_color=TEAL, row=1, col=2, boxpoints="outliers")
            fig.update_xaxes(categoryorder="array", categoryarray=order, row=1, col=2)
            fig.update_layout(height=360, showlegend=False, margin=dict(t=30, b=10))
            st.plotly_chart(fig, width="stretch")
            st.caption(t("ov_dist_caption"))
        with v_growth:
            yoy = core.rolling_yoy(y_all, freq)
            if yoy is None or yoy.empty:
                st.info(t("ov_growth_need"))
            else:
                fig = go.Figure(go.Scatter(x=yoy.index, y=yoy.values, line=dict(color=BLUE, width=2),
                                           fill="tozeroy", fillcolor="rgba(59,110,165,0.12)", name=t("ov_growth")))
                fig.add_hline(y=0, line_color=GREY)
                st.plotly_chart(line_layout(fig, 360).update_yaxes(ticksuffix="%"), width="stretch")
                st.caption(t("ov_growth_caption"))

    # --- 3. Patterns ---
    with st.expander(f"🔍 {t('an_patterns')}", expanded=False):
        guide_button("g_an_patterns")  # one guide entry per section (decision 102)
        if stl is None:
            st.info(t("p_need_seasons", n=2 * m + 1, m=m))
        else:
            trend_s, season_s = A["strengths"]
            c1, c2, c3 = st.columns(3)
            c1.metric(t("p_trend_strength"), num(trend_s), strength_words(trend_s), delta_color="off")
            c2.metric(t("p_season_strength"), num(season_s), strength_words(season_s), delta_color="off")
            c3.metric(t("p_cycles"), ", ".join(cycle_name(p) for p, _ in seasons) if seasons else t("p_no_cycle"))
            st.caption(t("p_strength_caption"))

            st.markdown(f"**{t('p_profile')}**")
            prof = seasonal_profile(stl)
            fig = go.Figure(go.Bar(x=prof.index, y=prof.values, marker_color=np.where(prof.values >= 0, TEAL, GREY)))
            fig.update_layout(height=300, margin=dict(t=10, b=10), yaxis_title=t("p_vs_trend"), yaxis_ticksuffix="%")
            st.plotly_chart(fig, width="stretch")
            st.markdown(t("p_profile_text_h" if hourly_day() else "p_profile_text", top=prof.idxmax(),
                          top_v=pct(prof.max()), low=prof.idxmin(), low_v=pct(prof.min())))

            st.markdown(f"**{t('p_decomp')}**")
            parts = [(t("p_observed"), y), (t("p_trend"), stl.trend), (t("p_seasonal"), stl.seasonal),
                     (t("p_noise"), stl.resid)]
            fig = make_subplots(rows=4, cols=1, shared_xaxes=True, vertical_spacing=0.05,
                                subplot_titles=[p[0] for p in parts])
            long = len(y) > LONG_LINE  # big files: fast drawing, and the noise as a line instead of bars
            for i, (name, s) in enumerate(parts, start=1):
                if i == 4 and not long:
                    fig.add_bar(x=s.index, y=s, marker_color=GREY, row=i, col=1, name=name)
                else:
                    Line = go.Scattergl if long else go.Scatter
                    fig.add_trace(Line(x=s.index, y=s, name=name, mode="lines",
                                       line=dict(color=GREY if i == 4 else BLUE if i == 1 else TEAL)), row=i, col=1)
            fig.update_layout(height=600, showlegend=False, margin=dict(t=30, b=10))
            st.plotly_chart(fig, width="stretch")

        # Technical tests stay available, but out of the way
        if st.toggle(t("p_expert"), False, key="expert_patterns"):
            st.markdown(f"**{t('p_stationarity')}**")
            try:
                p_value = adfuller(y, autolag="AIC")[1]
                (st.success if p_value < 0.05 else st.warning)(
                    t("p_stationary" if p_value < 0.05 else "p_not_stationary", p=num(p_value, 3)))
            except Exception as e:
                st.info(t("p_adf_failed", err=e))
            c1, c2 = st.columns([5, 1], vertical_alignment="center")
            c1.markdown(f"**{t('p_autocorr')}**")
            guide_button("g_an_acf", place=c2)
            nlags = int(min(max(2 * m, 24), len(y) // 2 - 1))
            if nlags >= 2:
                bound = 1.96 / np.sqrt(len(y))
                fig = make_subplots(rows=1, cols=2, subplot_titles=[t("p_acf"), t("p_pacf")])
                for i, vals in enumerate([acf(y, nlags=nlags)[1:], pacf(y, nlags=nlags)[1:]], start=1):
                    fig.add_bar(x=np.arange(1, nlags + 1), y=vals, row=1, col=i,
                                marker_color=np.where(np.abs(vals) > bound, BLUE, LIGHT_GREY))
                    for b in (bound, -bound):
                        fig.add_hline(y=b, line_dash="dot", line_color=GREY, row=1, col=i)
                fig.update_layout(height=330, showlegend=False, margin=dict(t=30, b=10))
                fig.update_xaxes(title_text=t("p_lag"))
                st.plotly_chart(fig, width="stretch")
                st.caption(t("p_autocorr_caption", m=m))

    # --- 4. Forecastability [DFBP ch.10, MMTSF ch.2] ---
    with st.expander(f"🎯 {t('an_forecastability')}", expanded=False):
        guide_button("g_an_forecastability")  # one guide entry per section (decision 102)
        bm, dc = A["benchmark"], A["demand"]
        c1, c2, c3 = st.columns(3)
        c1.metric(t("dc_title"), t(f"dc_{dc['cls']}"), help=t("dc_help"))
        if bm:
            c2.metric(t("bm_error"), pct(bm["mae_pct"], False), forecastability_label(bm["mae_pct"]),
                      delta_color="off", help=t("bm_error_help"))
            c3.metric(t("bm_bias"), pct(bm["bias_pct"]), help=t("bm_bias_help"))
            st.caption(t("bm_caption", desc=benchmark_desc(bm), folds=bm["folds"], h=bm["h"]))
        else:
            c2.info(t("bm_need"))
        st.markdown(t(f"dc_text_{dc['cls']}"))
        st.caption(t("dc_caption", adi=num(dc["adi"]), cv2=num(dc["cv2"]) if np.isfinite(dc["cv2"]) else "–"))

    # --- 5. Drivers [MMTSF ch.7, DFBP ch.15] ---
    with st.expander(f"🧲 {t('an_drivers')}", expanded=False):
        guide_button("g_an_drivers")  # one guide entry per section (decision 102)
        if not A["drivers"]:
            st.info(t("dr_none"))
        else:
            events = [d for d in A["drivers"] if d["kind"] == "event"]
            numbers = [d for d in A["drivers"] if d["kind"] == "number"]
            if events:
                cols = st.columns(min(4, len(events)))
                for i, d in enumerate(events):
                    cols[i % len(cols)].metric(t("dr_uplift", name=factor_label(d["name"])), pct(d["uplift"]),
                                               help=t("dr_uplift_help", n=count(d["n"])))
                st.caption(t("dr_events_caption", cycle=cycle_name(m)))
            for d in numbers:
                st.markdown(t("dr_corr", name=d["name"], r=num(d["corr"]),
                              w=t("dr_strong") if abs(d["corr"]) >= 0.6 else t("dr_moderate")
                              if abs(d["corr"]) >= 0.3 else t("dr_weak")))
                x = X_known[d["name"]].reindex(y.index)
                fig = go.Figure(go.Scatter(x=x, y=y, mode="markers", marker=dict(color=BLUE, opacity=0.6, size=7)))
                fig.update_layout(height=320, margin=dict(t=10, b=10), xaxis_title=d["name"], yaxis_title=value_col)
                st.plotly_chart(fig, width="stretch")
            st.caption(t("dr_caption"))

    # --- 6. All series ---
    if len(targets) > 1:
        with st.expander(f"🗂️ {t('an_all', n=len(targets))}", expanded=False):
            guide_button("g_an_all")  # one guide entry per section (decision 102)
            run_all = len(targets) <= 15 or st.toggle(t("an_all_toggle", n=len(targets)), False)
            if run_all:
                rows, series = [], {}
                for name in targets:
                    Pi = windowed(prep_target(name, with_factors=False))
                    if len(Pi.y) < 8:
                        continue
                    series[name] = Pi.y
                    Ai = c_analyze(Pi.y, freq, m, None)
                    qi = c_quality(raw, date_col, name if not series_col else value_col, series_col,
                                   name if series_col else None, (), freq, agg, fill, m, opt)
                    lvl = "bad" if any(c["level"] == "bad" for c in qi) else \
                        "warn" if any(c["level"] == "warn" for c in qi) else "ok"
                    gi = Ai["growth"]
                    rows.append({t("all_series"): str(name),
                                 t("k_points"): len(Pi.y),
                                 t("ser_total") if agg == "sum" else t("k_avg"):
                                     Pi.y.sum() if agg == "sum" else Pi.y.mean(),
                                 t("ser_growth"): gi["pct"] if gi else np.nan,
                                 t("p_season_strength"): Ai["strengths"][1] if Ai["strengths"] else np.nan,
                                 t("dc_title"): t(f"dc_{Ai['demand']['cls']}"),
                                 t("bm_error"): Ai["benchmark"]["mae_pct"] if Ai["benchmark"] else np.nan,
                                 t("an_quality"): LIGHT[lvl],
                                 "_trend": Ai["strengths"][0] if Ai["strengths"] else np.nan})  # for the map
                ov = pd.DataFrame(rows)
                size_col = ov.columns[2]
                ov["_share"] = ov[size_col] / ov[size_col].sum() * 100
                st.markdown(f"**{t('ser_overview')}**")
                st.dataframe(ov.drop(columns=["_share", "_trend"]).style.format(
                    {size_col: fmt, t("ser_growth"): pct, t("p_season_strength"): lambda v: num(v) if pd.notna(v) else "–",
                     t("bm_error"): lambda v: pct(v, False)}), width="stretch", hide_index=True)

                # Series map: each series placed by its trend and seasonality strength [FPP 4.3, 4.5]
                mapped = ov.dropna(subset=["_trend", t("p_season_strength")])
                if len(mapped) > 1:
                    c1, c2 = st.columns([5, 1], vertical_alignment="center")
                    c1.markdown(f"**{t('ser_map')}**")
                    guide_button("g_an_series_map", place=c2)
                    names = mapped[t("all_series")]
                    fig = go.Figure(go.Scatter(
                        x=mapped["_trend"], y=mapped[t("p_season_strength")], customdata=names,
                        mode="markers+text" if len(mapped) <= 25 else "markers",  # names on the dots, unless crowded
                        text=names, textposition="top center", marker=dict(color=BLUE, size=11, opacity=0.8),
                        hovertemplate="<b>%{customdata}</b><br>" + t("p_trend_strength") + ": %{x:.2f}<br>"
                                      + t("p_season_strength") + ": %{y:.2f}<extra></extra>"))
                    fig.update_xaxes(title_text=t("p_trend_strength"), range=[-0.05, 1.05])
                    fig.update_yaxes(title_text=t("p_season_strength"), range=[-0.05, 1.12])
                    fig.update_layout(height=420, margin=dict(t=10, b=10), showlegend=False)
                    st.plotly_chart(fig, width="stretch")
                    st.caption(t("ser_map_caption"))

                if agg == "sum":  # shares only make sense for totals
                    st.markdown(f"**{t('ser_pareto')}**")
                    p = ov.sort_values(size_col, ascending=False)
                    fig = make_subplots(specs=[[{"secondary_y": True}]])
                    fig.add_bar(x=p.iloc[:, 0], y=p["_share"], marker_color=BLUE, name=t("ser_share"))
                    fig.add_scatter(x=p.iloc[:, 0], y=p["_share"].cumsum(), mode="lines+markers", name=t("ser_cum"),
                                    line=dict(color=TEAL), secondary_y=True)
                    fig.update_yaxes(ticksuffix="%", secondary_y=False)
                    fig.update_yaxes(ticksuffix="%", range=[0, 105], secondary_y=True)
                    fig.update_layout(height=340, margin=dict(t=10, b=10), legend=dict(orientation="h", y=1.1))
                    st.plotly_chart(fig, width="stretch")
                    st.caption(t("ser_pareto_caption"))

                st.markdown(f"**{t('compare_all')}**")
                normalise = st.toggle(t("normalise"), False, help=t("normalise_help"))
                fig = go.Figure()
                for name, s in series.items():
                    fig.add_scatter(x=s.index, y=s / s.mean() * 100 if normalise else s, name=str(name),
                                    line=dict(width=1.3))
                st.plotly_chart(line_layout(fig, 400), width="stretch")

                st.markdown(f"**{t('ser_similarity')}**")
                corr = pd.DataFrame(series).corr()
                fig = go.Figure(go.Heatmap(z=corr.values, x=[str(c) for c in corr.columns],
                                           y=[str(c) for c in corr.index], zmin=-1, zmax=1, colorscale="RdBu",
                                           text=np.vectorize(lambda v: num(v))(corr.values), texttemplate="%{text}"))
                fig.update_layout(height=max(300, 40 * len(corr)), margin=dict(t=10, b=10))
                st.plotly_chart(fig, width="stretch")
                st.caption(t("ser_similarity_caption"))


# ---------------------------------------------------------------------------
# Tab: Anomalies
# ---------------------------------------------------------------------------
def anomaly_table(an):
    f = an[an.anomaly]
    expected = f["expected"].replace(0, np.nan)
    tbl = pd.DataFrame({
        t("col_date"): f.index,
        t("col_actual"): f["actual"].to_numpy(),
        t("col_expected"): f["expected"].to_numpy(),
        t("col_diff"): ((f["actual"] / expected - 1) * 100).to_numpy(),
        t("col_type"): np.where(f["actual"] > f["expected"], t("a_spike"), t("a_drop")),
    })
    if country and freq in ("D", "h") and len(f):
        cal = core.holiday_calendar(country, range(f.index.min().year, f.index.max().year + 1), LANG)
        tbl[t("col_holiday")] = [cal.get(d.date(), "") for d in f.index]
    return tbl


def event_table(ev):
    """Hourly data: one row per event (back-to-back unusual hours), not one per hour.
    Column order matters: the Excel report formats columns by position (report.EVENT_COLS)."""
    expected = ev["expected"].replace(0, np.nan)
    tbl = pd.DataFrame({
        t("col_start"): ev["start"].to_numpy(),
        t("col_end"): ev["end"].to_numpy(),
        t("col_hours"): ev["hours"].to_numpy(),
        t("col_peak"): ev["peak"].to_numpy(),
        t("col_actual_peak"): ev["actual"].to_numpy(),
        t("col_expected_peak"): ev["expected"].to_numpy(),
        t("col_diff"): ((ev["actual"] / expected - 1) * 100).to_numpy(),
        t("col_type"): np.where(ev["spike"], t("a_spike"), t("a_drop")),
    })
    if country and len(ev):
        cal = core.holiday_calendar(country, range(ev["start"].min().year, ev["end"].max().year + 1), LANG)
        tbl[t("col_holiday")] = [cal.get(d.date(), "") for d in ev["start"]]
    return tbl


def fdatetime(d):
    """Date and time, always with the time (an event starting at 00:00 must still show it)."""
    return pd.Timestamp(d).strftime(("%d/%m/%Y" if LANG == "it" else "%d %b %Y") + " %H:%M")


with tabs[1]:
    c1, c2 = st.columns([5, 1], vertical_alignment="center")
    c1.subheader(t("a_title"))
    guide_button("g_anom_spikes", place=c2)  # decision 103
    st.caption(t("a_intro"))
    sens = stable("select_slider", st, t("a_sensitivity"), ["low", "medium", "high"], "sensitivity",
                  default="medium", format_func=lambda s: t(f"sens_{s}"))
    if X_known is None:
        st.info(t("a_tip"))
    m_an = core.anomaly_period(freq, m, len(y))  # hourly: the weekly rhythm, so weekends aren't "drops"
    if m_an != m:
        st.caption(t("a_weekly_note"))
    an = c_anomalies(y, m_an, SENSITIVITY[sens], X_known)
    flagged = an[an.anomaly]
    # Hourly data: back-to-back unusual hours are one event (a heatwave afternoon, an outage),
    # so a planner sees "12 events" instead of "47 anomalies". Other frequencies: one row per date.
    events = core.group_events(an) if freq == "h" else None
    if events is not None:
        c1, c2, c3 = st.columns(3)
        c1.metric(t("a_events"), len(events), help=t("a_events_help", gap=core.EVENT_GAP))
        c2.metric(t("a_hours"), len(flagged))
        c3.metric(t("a_share_hours"), pct(len(flagged) / len(an) * 100, signed=False))
    else:
        c1, c2 = st.columns(2)
        c1.metric(t("a_count"), len(flagged))
        c2.metric(t("a_share"), pct(len(flagged) / len(an) * 100, signed=False))

    fig = go.Figure()
    fig.add_scatter(x=an.index, y=an["actual"], name=t("col_actual"), line=dict(color=BLUE, width=1.3))
    fig.add_scatter(x=an.index, y=an["expected"], name=t("col_expected"), line=dict(color=GREY, width=1, dash="dot"))
    if len(flagged):
        fig.add_scatter(x=flagged.index, y=flagged["actual"], mode="markers", name=t("a_marker"),
                        marker=dict(color=RED, size=np.clip(6 + flagged["score"].abs(), 8, 20),
                                    line=dict(color="white", width=1)))
    add_stockout_marks(fig)
    for s in shifts:  # lasting changes: a dashed vertical line where the level moved
        if s["date"] >= y.index[0]:  # (changes before the recent window aren't on this chart)
            fig.add_vline(x=s["date"], line=dict(color=RED, dash="dash", width=1.5))
    st.plotly_chart(line_layout(fig, 430, slider=True), width="stretch")
    if len(y) < len(y_all):
        st.caption(t("a_window_note", start=fdate(y.index[0])))

    if flagged.empty:
        st.success(t("a_none"))
    elif events is not None:
        tbl = event_table(events)
        st.dataframe(tbl.style.format({t("col_start"): fdatetime, t("col_end"): fdatetime,
                                       t("col_peak"): fdatetime, t("col_actual_peak"): fmt,
                                       t("col_expected_peak"): fmt, t("col_diff"): lambda v: pct(v)}),
                     width="stretch", hide_index=True)
        st.caption(t("a_events_caption") + " " + t("a_table_caption"))
    else:
        tbl = anomaly_table(an)
        st.dataframe(tbl.style.format({t("col_actual"): fmt, t("col_expected"): fmt,
                                       t("col_diff"): lambda v: pct(v), t("col_date"): fdate}),
                     width="stretch", hide_index=True)
        st.caption(t("a_table_caption"))

    # --- Lasting changes (a new normal, not a one-off) [MMTSF ch.6.4] ---
    c1, c2 = st.columns([5, 1], vertical_alignment="center")
    c1.subheader(t("sh_title"))
    guide_button("g_anom_lasting", place=c2)  # decision 103
    if shifts:
        for s in shifts:
            st.markdown(f"🔶 {shift_text(s)}")
        st.caption(t("sh_caption"))
    elif shifts_off:
        st.info(t("sh_hourly_off"))  # hourly data: not checked (weather spells look like changes)
    else:
        st.success(t("sh_none", w=t(f"sh_window_{freq}")))


# ---------------------------------------------------------------------------
# Tab: Forecast
# Step 1: every applicable model is tested 3 times on the recent past (rolling tests) [MMTSF ch.6.5]
#         and compared with a simple moving average, the benchmark [DFBP ch.10, 12].
# Step 2: the forecast itself, with an uncertainty band built from the test errors.
# ---------------------------------------------------------------------------
forecast_ctx = None
with tabs[2]:
    # What the Data analysis found, and how it's used here (the user can still change the settings)
    issues = [c for c in quality if c["level"] != "ok"]
    if any(c["level"] == "bad" for c in issues):
        st.warning(t("f_quality_note", n=len(issues)))
    st.caption(t("f_analysis_note", cycle=cycle_name(m), m=m,
                 src=t("f_src_detected") if detected_m == m else t("f_src_manual")))
    if factors and not factor_ok:
        st.warning(t("f_no_future_factors", cols=", ".join(factors)))
    max_h = len(y)
    if factor_ok:
        max_h = min(max_h, len(P.X_future))
        st.caption(t("f_future_rows", n=len(P.X_future), cols=", ".join(factors)))
    guide_button("g_fc_settings")  # decision 104
    c1, c2 = st.columns(2)
    horizon = int(c1.number_input(t("f_horizon"), 1, max(1, max_h), max(1, min(core.default_horizon(freq, len(y)), max_h)),
                                  help=t("f_horizon_help"), key=f"h_{k}_{target}_{freq}_{factor_ok}"))
    level = c2.select_slider(t("f_level"), [80, 90, 95], 95, format_func=lambda v: f"{v}%",
                             help=t("f_level_help"), key="level")
    with st.expander(t("f_advanced")):
        c1, c2, c3 = st.columns(3)  # one guide button per model family (decision 106)
        guide_button("g_model_ets", place=c1, name="ETS")
        guide_button("g_model_arima", place=c2, name="ARIMA")
        guide_button("g_models", place=c3, name=t("g_other_models"))
        c1, c2, c3 = st.columns(3)  # methods the app explains but doesn't run (handoff 4.5)
        guide_button("g_theory_nn", place=c1, name=t("g_nn"))
        guide_button("g_theory_foundation", place=c2, name=t("g_foundation"))
        guide_button("g_theory_other", place=c3, name=t("g_not_used"))
        options = [key for key in core.MODEL_KEYS if key != core.BENCHMARK]  # the benchmark always runs
        # Hourly data: ARIMA's seasonal search takes minutes on the free hosting (3 min on a test file)
        # and rarely wins, so it starts unticked there. Hourly files remember their own choice.
        hourly = freq == "h"
        chosen = stable("multiselect", st, t("f_models"), options, "models_h" if hourly else "models",
                        default=[o for o in options if not (hourly and o in core.SLOW_MODELS)],
                        format_func=model_name, help=t("f_models_help"))
        # Off by default: the user decides whether a surprise was a one-off [decision 22]
        clean = stable_toggle(t("f_clean"), "clean_anomalies", help=t("f_clean_help"))
    if shifts:
        st.caption(t("f_shift_note", date=fdate(shifts[-1]["date"])))
    cap = core.SHORT_HISTORY.get(freq, 0)
    if cap and len(y) > cap and core.SHORT_HISTORY_MODELS & set(chosen):  # long hourly data
        st.caption(t("f_short_history", weeks=cap // 168))
    if hourly and not core.SLOW_MODELS & set(chosen):
        st.caption(t("f_arima_off"))

    # The history the models learn from: optionally with flagged anomalies replaced by "expected"
    y_model = y
    if clean and len(flagged):
        y_model = y.copy()
        y_model[flagged.index] = flagged["expected"]
        st.caption(t("f_clean_on", n=len(flagged)))

    fidx = core.future_index(y, horizon, freq)
    Xf = c_exog(fidx, freq, P.X_future.reindex(fidx) if factor_ok else None, country)
    status = st.status(t("f_training"), expanded=False)
    bar = status.progress(0.0)

    def show_progress(share, key):
        bar.progress(share, text=t("f_running", model=model_name(key)) if key else t("f_done"))

    out = c_run(y_model, X_fc, Xf, horizon, m, tuple(chosen), level / 100, freq,
                tuple(p for p, _ in seasons), progress=show_progress)
    ok = {key: v for key, v in out["results"].items() if "error" not in v}
    status.update(label=t("f_trained", n=len(ok)), state="complete")

    if not ok:
        st.warning(t("f_too_short") if out.get("error") == "short" else t("all_failed"))
    else:
        best, bench = out["best"], core.BENCHMARK
        size, starts = out["size"], out["starts"]
        fva = core.value_added(ok, best)
        bs = ok[best]["scores"]
        for key, v in out["results"].items():
            if "error" in v:
                st.error(t("f_model_failed", model=model_name(key), err=v["error"]))
        if len(y) - len(starts) * size < max(2 * m, 8):
            st.warning(t("f_little_history"))

        # --- Step 1: test on the past ---
        c1, c2 = st.columns([5, 1], vertical_alignment="center")
        c1.subheader(t("f_step1"))
        guide_button("g_fc_step1", place=c2)  # decision 104
        st.caption(t("f_step1_caption", folds=len(starts), n=size))
        # The verdict: does the best model beat a simple average? (Forecast Value Added) [DFBP ch.12]
        if best == bench:
            st.warning(t("f_verdict_bench"))
        else:
            st.success(t("f_verdict", model=model_name(best), fva=pct(fva, False)))
        # Accuracy and bias in plain words [DFBP ch.8-9]
        bias = bs["Bias%"]
        bias_text = t("f_bias_ok") if abs(bias) < 0.5 else \
            t("f_bias_high" if bias > 0 else "f_bias_low", p=pct(abs(bias), False))
        st.markdown(t("f_accuracy", e=pct(bs["MAE%"], False), bias=bias_text))
        if abs(bias) > 5:
            st.warning(t("f_bias_warn"))

        # Score table, best first
        order = sorted(ok, key=lambda key: ok[key]["scores"]["score"])
        rows = []
        for key in order:
            s, v = ok[key]["scores"], ok[key]
            rows.append({t("r_model"): model_name(key) + (" 🏆" if key == best else "")
                         + (f" · {t('f_bench_tag')}" if key == bench else ""),
                         t("f_settings"): describe(v["note"]),
                         t("f_col_error"): s["MAE%"], t("f_col_bias"): s["Bias%"],
                         t("f_col_cover", level=level): v["coverage"],
                         "MAE": s["MAE"], "RMSE": s["RMSE"], "MAPE %": s["MAPE%"],
                         "MASE": s["MAE"] / out["mase_scale"], "Winkler": v.get("winkler", np.nan),  # [FPP 5.8, 5.9]
                         t("f_col_score"): s["score"]})
        table = pd.DataFrame(rows)
        main_cols = list(table.columns[:5])
        amber = lambda v: f"color: {AMBER}; font-weight: 600" if pd.notna(v) and abs(v) > 5 else ""
        st.dataframe(table[main_cols].style.format({t("f_col_error"): lambda v: pct(v, False), t("f_col_bias"): pct,
                                                    main_cols[4]: lambda v: pct(v, False)})
                     .map(amber, subset=[t("f_col_bias")]),
                     width="stretch", hide_index=True,
                     column_config={t("f_col_error"): st.column_config.Column(help=t("f_col_error_help")),
                                    t("f_col_bias"): st.column_config.Column(help=t("f_col_bias_help")),
                                    main_cols[4]: st.column_config.Column(help=t("f_col_cover_help"))})
        with st.expander(t("f_more_scores")):
            guide_button("g_fc_more_scores")
            more = table[[t("r_model"), "MAE", "RMSE", "MAPE %", "MASE", "Winkler", t("f_col_score")]]
            st.dataframe(more.style.format({"MAE": fmt, "RMSE": fmt, "MAPE %": lambda v: pct(v, False),
                                            "MASE": lambda v: num(v) if pd.notna(v) else "–", "Winkler": fmt,
                                            t("f_col_score"): fmt}), width="stretch", hide_index=True)
            st.caption(t("f_more_scores_caption"))
        if out["skipped"]:
            st.caption(t("f_skipped", models="; ".join(f"{model_name(key)}: {t('skip_' + key)}"
                                                         for key in out["skipped"])))

        # Chart: what each model would have predicted in the 3 test windows
        test_idx = np.concatenate([np.arange(s, s + size) for s in starts])
        show_from = max(0, starts[0] - 2 * size)
        fig = go.Figure()
        fig.add_scatter(x=y.index[show_from:], y=y.iloc[show_from:], name=t("col_actual"), line=dict(color=BLUE, width=2))
        # Legend kept short: actual, best model, benchmark, and ONE entry for all the other models (hidden at
        # first; clicking "Other models" shows them all). Hovering a line still names each model.
        others = [k for k in order if k not in (best, bench)]
        for key in order:
            mine = key in (best, bench)
            fig.add_scatter(x=y.index[test_idx], y=ok[key]["tests"].ravel(), name=model_name(key), mode="lines",
                            line=dict(color=model_color(key, key == best), dash="dash", width=2 if key == best else 1.5),
                            visible=True if mine else "legendonly", showlegend=mine,
                            legendgroup=None if mine else "others")
        if others:  # an empty line that only carries the legend entry for the group (last in the legend)
            fig.add_scatter(x=[None], y=[None], name=t("f_other_models", n=len(others)), mode="lines",
                            legendgroup="others", visible="legendonly", line=dict(color=GREY, dash="dash", width=1.5))
        for s in starts:
            fig.add_vline(x=y.index[s], line_dash="dot", line_color="gray")
        # Legend pinned to the bottom edge of the chart, under the dates, with room for up to 3 lines (phones):
        # placed relative to the plot it collided with the dates, and on top it collided with the zoom toolbar.
        st.plotly_chart(line_layout(fig, 440).update_layout(
            legend=dict(orientation="h", yref="container", y=0, yanchor="bottom", x=0),
            margin=dict(t=30, b=110)), width="stretch")
        st.caption(t("f_tests_caption"))

        # Error by steps ahead [DFBP ch.6, MMTSF ch.3.7] and band check [MMTSF ch.3.8]
        c1, c2 = st.columns([3, 2])
        with c1:
            st.markdown(f"**{t('f_by_step')}**")
            steps = np.arange(1, size + 1)
            fig = go.Figure()
            fig.add_bar(x=steps, y=ok[best]["by_step"], name=model_name(best), marker_color=TEAL)
            if best != bench:
                fig.add_scatter(x=steps, y=ok[bench]["by_step"], name=model_name(bench), mode="lines+markers",
                                line=dict(color=GREY))
            fig.update_layout(height=280, margin=dict(t=10, b=10), yaxis_ticksuffix="%", xaxis_title=t("f_steps_ahead"),
                              legend=dict(orientation="h", y=1.15))
            st.plotly_chart(fig, width="stretch")
            st.caption(t("f_by_step_caption"))
        with c2:
            cov = ok[best]["coverage"]
            st.markdown(f"**{t('f_band_check')}**")
            if np.isfinite(cov):
                st.metric(t("f_band_inside", level=level), pct(cov, False))
                (st.warning if cov < level - 10 else st.caption)(
                    t("f_band_low" if cov < level - 10 else "f_band_ok", level=level))
            st.caption(t("f_band_how"))

        # --- The planner's own forecast vs the best model, on the same test days [DFBP ch.12, 16] ---
        planner_cmp = None
        if P.planner is not None:
            c1, c2 = st.columns([5, 1], vertical_alignment="center")
            c1.subheader(t("pl_title"))
            guide_button("g_fc_planner", place=c2)
            plan_vals = P.planner.reindex(y.index[test_idx]).to_numpy(float)
            has = np.isfinite(plan_vals)
            if has.sum() < 5:
                st.info(t("pl_no_overlap"))
            else:
                act = out["actual"].ravel()[has]
                s_plan = core.error_scores(act, plan_vals[has])
                s_mod = core.error_scores(act, ok[best]["tests"].ravel()[has])
                fva_pl = (1 - s_mod["score"] / s_plan["score"]) * 100 if s_plan["score"] else np.nan
                planner_cmp = {"n": int(has.sum()), "plan": s_plan, "model": s_mod, "fva": fva_pl}
                c1, c2, c3 = st.columns(3)
                c1.metric(t("pl_yours"), pct(s_plan["MAE%"], False), t("pl_bias", b=pct(s_plan["Bias%"])),
                          delta_color="off")
                c2.metric(t("pl_model", model=model_name(best)), pct(s_mod["MAE%"], False),
                          t("pl_bias", b=pct(s_mod["Bias%"])), delta_color="off")
                c3.metric(t("pl_fva"), pct(fva_pl), help=t("pl_fva_help"))
                (st.success if fva_pl > 0 else st.info)(
                    t("pl_model_better" if fva_pl > 0 else "pl_you_better", p=pct(abs(fva_pl), False)))
                st.caption(t("pl_caption", n=count(has.sum())))
                # Where does your judgment help: event days vs ordinary days [FPP 6.7]
                split = core.judgment_split(act, plan_vals[has], ok[best]["tests"].ravel()[has],
                                            core.event_days(X_known, y.index[test_idx])[has])
                if split:
                    c1, c2 = st.columns(2)
                    for col, part in ((c1, "ordinary"), (c2, "events")):
                        col.metric(t(f"pl_fva_{part}", n=count(split[part]["n"])), pct(split[part]["fva"]),
                                   help=t("pl_fva_help"))
                    st.caption(t("pl_split_caption"))

        # --- What drives the numbers (from the regression model) ---
        effects = ok.get("regression", {}).get("note", (None, {}))[1].get("effects") or {}
        if effects:
            st.subheader(t("f_drivers"))
            cols = st.columns(min(4, len(effects)))
            for i, (name, val) in enumerate(effects.items()):
                cols[i % len(cols)].metric(factor_label(name), fmt(val, True))
            st.caption(t("f_drivers_caption"))

        # --- Step 2: the forecast ---
        c1, c2 = st.columns([5, 1], vertical_alignment="center")
        c1.subheader(t("f_step2"))
        guide_button("g_fc_step2", place=c2)  # decision 104
        pick = stable("selectbox", st, t("f_show_model"), order, f"pick_{k}_{target}", default=best,
                      format_func=lambda key: model_name(key) + (f"  {t('f_best_tag')}" if key == best else ""))
        r = ok[pick]
        history = y.iloc[-max(4 * horizon, 3 * m, 24):]
        fig = go.Figure()
        fig.add_scatter(x=history.index, y=history, name=t("f_history"), line=dict(color=BLUE, width=2))
        fig.add_scatter(x=fidx, y=r["upper"], line=dict(width=0), showlegend=False, hoverinfo="skip")
        fig.add_scatter(x=fidx, y=r["lower"], fill="tonexty", line=dict(width=0),
                        fillcolor="rgba(42,157,143,0.2)", name=t("f_range", level=level))
        fig.add_scatter(x=np.r_[history.index[-1:], fidx], y=np.r_[history.iloc[-1:], r["mean"]],
                        name=t("f_forecast"), line=dict(color=TEAL, width=3))
        if P.planner is not None:  # the planner's own numbers, for comparison
            plan_future = P.planner.reindex(fidx)
            if plan_future.notna().any():
                fig.add_scatter(x=fidx, y=plan_future, name=t("pl_yours_line"),
                                line=dict(color=GREY, width=2, dash="dot"))
        st.plotly_chart(line_layout(fig, 450), width="stretch")

        c1, c2, c3 = st.columns(3)
        c1.metric(t("f_next", d=fdate(fidx[0])), fmt(r["mean"][0]))
        c2.metric(t("f_last", d=fdate(fidx[-1])), fmt(r["mean"][-1]),
                  t("f_vs_today", p=pct((r["mean"][-1] / y.iloc[-1] - 1) * 100)) if y.iloc[-1] else None)
        if agg == "sum":
            c3.metric(t("f_total", n=horizon), fmt(r["mean"].sum()))
        else:
            c3.metric(t("f_average", n=horizon), fmt(r["mean"].mean()))

        fc_table = pd.DataFrame({t("col_date"): fidx, t("f_forecast"): r["mean"],
                                 t("col_lower", level=level): r["lower"], t("col_upper", level=level): r["upper"]})
        with st.expander(t("f_see_numbers")):
            st.dataframe(fc_table, width="stretch", hide_index=True)
        report_slot = st.container()  # filled in at the very end, once "All series" has run
        contract = core.forecast_contract(target, fidx, r["mean"], r["lower"], r["upper"], series_are=series_are,
                                          freq=freq, unit=unit, level=level, model=pick,
                                          version=core.forecast_version(pd.Timestamp.now(), base_sig, horizon, level, pick))
        st.download_button(t("dl_forecast_csv"), contract.to_csv(index=False),
                           f"forecast_{str(target).replace(' ', '_')}.csv", "text/csv", key="dl_forecast_csv")
        forecast_ctx = dict(results=ok, best=best, pick=pick, fidx=fidx, horizon=horizon, level=level, fva=fva,
                            size=size, folds=len(starts), order=order, slot=report_slot, planner=planner_cmp)


# ---------------------------------------------------------------------------
# Tab: All series
# ---------------------------------------------------------------------------

def abc_grid(df):
    """3x3 ABC-XYZ grid with the series names in each cell [DFBP ch.13]: Z (hard) on top, A on the left,
    so the top-left corner holds what to review first."""
    grid = pd.DataFrame("", index=["Z", "Y", "X"], columns=["A", "B", "C"])
    for _, row in df.iterrows():
        a, x = row["class"][0], row["class"][1]
        grid.loc[x, a] = (grid.loc[x, a] + ", " if grid.loc[x, a] else "") + str(row["series"])
    grid.index = [t(f"abc_row_{r}") for r in grid.index]
    grid.columns = [t(f"abc_col_{c}") for c in grid.columns]
    return grid


def abc_caption(by_value):
    return t("abc_caption", base=t("abc_by_value") if by_value else t("abc_by_volume"),
             a=core.ABC_LIMITS[0], b=core.ABC_LIMITS[1], x=core.XYZ_LIMITS[0], z=core.XYZ_LIMITS[1])


with tabs[3]:
    if len(targets) < 2:
        st.info(t("all_need_multiple"))
    else:
        c1, c2 = st.columns([5, 1], vertical_alignment="center")
        c1.caption(t("all_intro", n=len(targets)))
        guide_button("g_all_run", place=c2)  # decision 105
        c1, c2 = st.columns([1, 2])
        h_all = int(c1.number_input(t("f_horizon"), 1, 400, core.default_horizon(freq, len(y)),
                                    help=t("f_horizon_help"), key=f"hall_{k}_{freq}"))
        all_options = [key for key in core.MODEL_KEYS if key != core.BENCHMARK]  # the benchmark always runs
        models_all = stable("multiselect", c2, t("f_models"), all_options, "models_all",
                            default=[key for key in all_options if key not in core.SLOW_MODELS],
                            format_func=model_name, help=t("all_models_help"))
        c1, c2 = st.columns(2)
        use_global = stable_toggle(t("all_global"), "all_global", default=True, place=c1, help=t("all_global_help"))
        add_total = agg == "sum" and stable_toggle(t("all_total_toggle"), "all_total", default=True, place=c2,
                                                    help=t("all_total_help"))
        if agg == "sum":
            guide_button("g_all_total", place=c2, name=t("all_total_name"))
        sig = base_sig + (h_all, tuple(models_all), use_global, add_total, opt)

        if st.button(t("all_run"), type="primary"):
            runs, errors = {}, []
            names = list(targets) + (["__total__"] if add_total else [])
            bar = st.progress(0.0)
            prepared = {}
            for i, name in enumerate(names):
                shown = t("all_total_name") if name == "__total__" else name
                bar.progress(i / (len(names) + use_global), text=t("all_running", name=shown))
                if name == "__total__":
                    Pi = core.total_series([prepared[n] for n in targets if n in prepared])
                    if Pi is None:
                        continue
                else:
                    Pi = prepared[name] = windowed(prep_target(name))
                if len(Pi.y) < 8:
                    errors.append((shown, t("all_too_short")))
                    continue
                fok = bool(factors) and len(Pi.X_future) > 0
                h_i = min(h_all, len(Pi.X_future)) if fok else h_all
                Xi = c_exog(Pi.y.index, freq, Pi.X if fok else None, country)
                fidx_i = core.future_index(Pi.y, h_i, freq)
                Xfi = c_exog(fidx_i, freq, Pi.X_future.reindex(fidx_i) if fok else None, country)
                out_i = c_run(Pi.y, Xi, Xfi, h_i, m, tuple(models_all), 0.95, freq,
                              tuple(p for p, _ in c_seasons(Pi.y, freq)))
                if out_i.get("best") is None:
                    errors.append((shown, t("all_failed")))
                    continue
                runs[name] = {"P": Pi, "X": Xi, "Xf": Xfi, "h": h_i, "fidx": fidx_i, "out": out_i}

            # One LightGBM model learned from all series together [MMTSF ch.8]. Kept for a series only
            # when it beats that series' own best model on the same tests.
            singles = [n for n in runs if n != "__total__"]
            if use_global and len(singles) >= 2 and len({runs[n]["h"] for n in singles}) == 1:
                bar.progress(len(names) / (len(names) + 1), text=t("all_running_global"))
                g = c_global({n: (runs[n]["P"].y, runs[n]["X"], runs[n]["Xf"]) for n in singles},
                             runs[singles[0]]["h"], m, freq,
                             {n: (runs[n]["out"]["size"], tuple(runs[n]["out"]["starts"])) for n in singles})
                for n, res in g.items():
                    o = runs[n]["out"]
                    if res["tests"].shape != o["actual"].shape:
                        continue
                    scored = core.score_extra(res, o["actual"], runs[n]["P"].y, 0.95, runs[n]["h"])
                    o = runs[n]["out"] = {**o, "results": {**o["results"], "lgbm_global": scored}}
                    if scored["scores"]["score"] < o["results"][o["best"]]["scores"]["score"]:
                        runs[n]["out"] = {**o, "best": "lgbm_global"}
            # The Total = the sum of the series' chosen forecasts, so the numbers always add up [FPP 11.2,
            # DFBP ch.7]. Only when every series ran on the same test blocks and horizon as the Total.
            tot = runs.get("__total__")
            if tot and all(n in runs for n in targets):
                parts = [runs[n]["out"]["results"][runs[n]["out"]["best"]] for n in targets]
                same = all(runs[n]["h"] == tot["h"] and runs[n]["out"]["actual"].shape == tot["out"]["actual"].shape
                           for n in targets)
                if same:
                    bu = core.bottom_up(parts, tot["out"]["actual"], tot["P"].y, 0.95, tot["h"])
                    o = tot["out"]
                    tot["out"] = {**o, "results": {**o["results"], "bottom_up": bu}, "best": "bottom_up"}
            bar.empty()

            rows, fcs, kpi_items = [], [], []
            run_version = core.forecast_version(pd.Timestamp.now(), sig)
            for name, r in runs.items():
                Pi, o, h_i, fidx_i = r["P"], r["out"], r["h"], r["fidx"]
                b = o["best"]
                best_i = o["results"][b]
                fc = best_i["mean"]
                # Compare with the same period last year when there's enough history (fairer for
                # seasonal business data); otherwise with the most recent steps.
                year = STEPS_PER_YEAR.get(freq, 0)
                n_y = len(Pi.y)
                if year and n_y >= year + 1 and h_i <= year:
                    ref, basis = Pi.y.iloc[n_y - year: n_y - year + h_i], "yoy"
                else:
                    ref, basis = Pi.y.iloc[-h_i:], "recent"
                ahead = fc.sum() if agg == "sum" else fc.mean()
                before = ref.sum() if agg == "sum" else ref.mean()
                # Value = units x price, when a price column is chosen [DFBP ch.11]
                price_f = Pi.price.reindex(fidx_i).ffill().fillna(Pi.price.iloc[-1]).to_numpy() \
                    if Pi.price is not None and len(Pi.price) else None
                value = float(np.sum(fc * price_f)) if price_f is not None else np.nan
                rows.append({"series": t("all_total_name") if name == "__total__" else name, "total": name == "__total__",
                             "best": b, "error_pct": best_i["scores"]["MAE%"], "bias_pct": best_i["scores"]["Bias%"],
                             "bench_pct": o["results"][core.BENCHMARK]["scores"]["MAE%"],
                             "fva": core.value_added(o["results"], b), "steps": h_i, "before": before,
                             "ahead": ahead, "value": value, "basis": basis,
                             "change": (ahead / before - 1) * 100 if before else np.nan})
                fcs.append(core.forecast_contract(  # the Total too, last, with item and site empty (decision 108)
                    "Total" if name == "__total__" else name, fidx_i, fc, best_i["lower"], best_i["upper"],
                    series_are=None if name == "__total__" else series_are, freq=freq, unit=unit, level=95,
                    model=b, version=run_version).assign(_total=name == "__total__"))
                if name != "__total__":
                    test_dates = np.concatenate([Pi.y.index[s:s + o["size"]] for s in o["starts"]])
                    price_t = Pi.price.reindex(test_dates).ffill().bfill().to_numpy().reshape(o["actual"].shape) \
                        if Pi.price is not None else None
                    kpi_items.append({"actual": o["actual"], "best": best_i["tests"],
                                      "bench": o["results"][core.BENCHMARK]["tests"], "price": price_t})
            summary = pd.DataFrame(rows)
            singles_df = summary[~summary["total"]] if len(summary) else summary
            if len(singles_df):
                importance = singles_df.set_index("series")["value" if singles_df["value"].notna().all() else "ahead"]
                classes = core.abc_xyz(importance.to_dict(), singles_df.set_index("series")["bench_pct"].to_dict())
                summary["class"] = summary["series"].map(classes)
            st.session_state.all_results = {
                "sig": sig, "summary": summary, "errors": errors,
                "kpis": core.portfolio_kpis(kpi_items) if kpi_items else None,
                "forecasts": pd.concat(fcs) if fcs else pd.DataFrame()}

        res_all = st.session_state.get("all_results")
        if not res_all or res_all["sig"] != sig:
            st.info(t("all_press_run"))
        elif not len(res_all["summary"]):
            st.warning(", ".join(f"{s}: {e}" for s, e in res_all["errors"]) or t("all_failed"))
        else:
            summ = res_all["summary"]
            singles_df = summ[~summ["total"]]
            word = t("all_total") if agg == "sum" else t("all_avg")
            has_value = singles_df["value"].notna().all()

            # --- Portfolio KPIs [DFBP ch.11] ---
            kp = res_all["kpis"]
            if kp:
                c1, c2 = st.columns([5, 1], vertical_alignment="center")
                c1.markdown(f"**{t('pf_title')}**")
                guide_button("g_all_portfolio", place=c2)  # decision 105
                c1, c2, c3, c4 = st.columns(4)
                c1.metric(t("pf_error", w=t(f"pf_by_{kp['weighted_by']}")), pct(kp["error"], False),
                          help=t("pf_error_help"))
                c2.metric(t("f_col_bias"), pct(kp["bias"]), help=t("f_col_bias_help"))
                c3.metric(t("all_fva"), pct(kp["fva"], False), help=t("all_fva_help"))
                if has_value:
                    c4.metric(t("pf_value", n=h_all), fmt(singles_df["value"].sum()), help=t("pf_value_help"))
                else:
                    c4.metric(t("all_next", w=word, n=h_all), fmt(singles_df["ahead"].sum()))
                st.caption(t("pf_caption_value" if kp["weighted_by"] == "value" else "pf_caption_volume"))

            # --- The table, one row per series (+ Total at the bottom) ---
            yoy = (summ["basis"] == "yoy").all()
            show = pd.DataFrame({
                t("all_series"): summ["series"],
                t("all_class"): summ["class"].fillna("–") if "class" in summ else "–",
                t("all_best"): summ["best"].map(model_name),
                t("f_col_error"): summ["error_pct"],
                t("f_col_bias"): summ["bias_pct"],
                t("all_fva"): summ["fva"],
                (t("all_last_year", w=word) if yoy else t("all_last", w=word, n=h_all)): summ["before"],
                t("all_next", w=word, n=h_all): summ["ahead"],
                t("all_change"): summ["change"],
            })
            if has_value:
                show[t("pf_value_col", n=h_all)] = summ["value"]
            money = [show.columns[6], show.columns[7]] + ([t("pf_value_col", n=h_all)] if has_value else [])
            total_rows = summ["total"].to_numpy()
            st.dataframe(show.style.format({t("f_col_error"): lambda v: pct(v, False), t("f_col_bias"): pct,
                                            t("all_fva"): lambda v: pct(v, False), t("all_change"): pct,
                                            **{c: fmt for c in money}})
                         .map(lambda v: f"color: {TEAL if v >= 0 else RED}; font-weight: 600" if pd.notna(v) else "",
                              subset=[t("all_change")])
                         .map(lambda v: f"color: {AMBER}; font-weight: 600" if pd.notna(v) and abs(v) > 5 else "",
                              subset=[t("f_col_bias")])
                         .apply(lambda row: ["font-weight: 700; background-color: rgba(141,153,174,0.18)"
                                             if total_rows[row.name] else "" for _ in row], axis=1),
                         width="stretch", hide_index=True,
                         column_config={t("all_fva"): st.column_config.Column(help=t("all_fva_help")),
                                        t("all_class"): st.column_config.Column(help=t("all_class_help"))})
            if res_all["errors"]:
                st.warning(", ".join(f"{s}: {e}" for s, e in res_all["errors"]))
            if (summ["best"] == "lgbm_global").any():
                st.caption(t("all_global_won", n=int((summ["best"] == "lgbm_global").sum())))

            # --- ABC-XYZ grid: what deserves a planner's attention first [DFBP ch.13] ---
            if "class" in summ:
                st.markdown(f"**{t('abc_title')}**")
                grid = abc_grid(singles_df)
                # solid mid-tone colors (red -> green) with dark text: they look the same and stay readable on
                # both themes (see-through tints went muddy on the dark one)
                red, orange, yellow, lime, green = "#f28b82", "#f6ad6b", "#f5d76e", "#c5e384", "#8fd6a4"
                priority = [[red, orange, yellow], [orange, yellow, lime],
                            [yellow, lime, green]]  # top-left (important + hard) = review first
                st.dataframe(grid.style.apply(lambda col: [f"background-color: {priority[i][grid.columns.get_loc(col.name)]}; color: #1a1a2e"
                                                           for i in range(3)], axis=0),
                             width="stretch")
                st.caption(abc_caption(has_value))

            fig = go.Figure(go.Bar(x=singles_df["change"], y=singles_df["series"].astype(str), orientation="h",
                                   marker_color=np.where(singles_df["change"] >= 0, TEAL, RED)))
            fig.update_layout(height=max(250, 32 * len(singles_df)), margin=dict(t=10, b=10), xaxis_ticksuffix="%")
            st.markdown(f"**{t('all_change')}** · " + (t("all_vs_last_year") if yoy else t("all_vs_recent")))
            st.plotly_chart(fig, width="stretch")

            fc_all = res_all["forecasts"]
            if len(fc_all):
                fig = go.Figure()
                for name, g in fc_all[~fc_all["_total"]].groupby("series"):  # the chart shows the series only
                    fig.add_scatter(x=g["date"], y=g["forecast"], name=str(name))
                st.markdown(f"**{t('all_forecasts')}**")
                st.plotly_chart(line_layout(fig, 380), width="stretch")
                # item / site / unit follow the sidebar as it is now, even if changed after the run
                own = ~fc_all["_total"]
                csv_all = fc_all.assign(item=np.where(own & (series_are == "item"), fc_all["series"], ""),
                                        site=np.where(own & (series_are == "site"), fc_all["series"], ""),
                                        unit=unit.strip())[core.CONTRACT_COLUMNS]
                st.download_button(t("dl_csv"), csv_all.to_csv(index=False), "all_forecasts.csv", "text/csv")


# ---------------------------------------------------------------------------
# Tab: Method
# ---------------------------------------------------------------------------
with tabs[4]:  # how everything is calculated, with the book credit [decisions 24, 26]
    st.markdown(METHOD[LANG])


# ---------------------------------------------------------------------------
# Excel report (built last, so it can include the "All series" results)
# ---------------------------------------------------------------------------
if forecast_ctx:
    ctx = forecast_ctx
    r = ctx["results"][ctx["pick"]]
    forecast_df = pd.DataFrame({"forecast": r["mean"], "lower": r["lower"], "upper": r["upper"]}, index=ctx["fidx"])
    # Models sheet: same columns as the score table on screen, best first
    scores_df = pd.DataFrame([{
        t("r_model"): model_name(key) + (f" · {t('f_bench_tag')}" if key == core.BENCHMARK else ""),
        t("f_settings"): describe(ctx["results"][key]["note"]),
        t("f_col_error"): ctx["results"][key]["scores"]["MAE%"],
        t("f_col_bias"): ctx["results"][key]["scores"]["Bias%"],
        t("f_col_cover", level=ctx["level"]): ctx["results"][key]["coverage"],
        "MAE": ctx["results"][key]["scores"]["MAE"], "RMSE": ctx["results"][key]["scores"]["RMSE"],
        "MAPE %": ctx["results"][key]["scores"]["MAPE%"],
    } for key in ctx["order"]])
    best_scores = ctx["results"][ctx["best"]]["scores"]
    # Data analysis sheet [decision 43]: findings, quality lights, forecastability
    analysis_part = {
        "findings": [f.replace("**", "") for f in findings],
        "quality": [(LIGHT[c["level"]], t("qc_" + c["check"]), quality_text(c).replace("**", "")) for c in quality],
        "facts": [(t("dc_title"), t(f"dc_{A['demand']['cls']}")),
                  (t("bm_error"), pct(A["benchmark"]["mae_pct"], False) if A["benchmark"] else "–"),
                  (t("p_cycles"), ", ".join(f"{cycle_name(p)} ({p})" for p, _ in seasons) or t("p_no_cycle")),
                  (t("p_trend_strength"), num(A["strengths"][0]) if A["strengths"] else "–"),
                  (t("p_season_strength"), num(A["strengths"][1]) if A["strengths"] else "–")],
    }
    an_report = c_anomalies(y, core.anomaly_period(freq, m, len(y)),
                            SENSITIVITY[st.session_state.get("_keep_sensitivity", "medium")], X_known)
    ev_report = core.group_events(an_report) if freq == "h" else None  # hourly: events, as on screen
    res_all = st.session_state.get("all_results")
    all_part = portfolio_part = None
    if res_all and res_all["sig"][:len(base_sig)] == base_sig and "best" in res_all["summary"]:
        summ_r = res_all["summary"]
        all_part = (summ_r.assign(best=lambda d: d["best"].map(model_name, na_action="ignore")),
                    res_all["forecasts"])
        kp = res_all["kpis"]
        if kp:  # Portfolio sheet [DFBP ch.11, 13]
            singles_r = summ_r[~summ_r["total"]]
            by_value = singles_r["value"].notna().all()
            kpi_rows = [(t("pf_error", w=t(f"pf_by_{kp['weighted_by']}")), pct(kp["error"], False)),
                        (t("f_col_bias"), pct(kp["bias"])),
                        (t("all_fva"), pct(kp["fva"], False)),
                        (t("bm_error"), pct(kp["bench_error"], False))]
            if by_value:
                kpi_rows.append((t("pf_value", n=int(singles_r["steps"].max())), fmt(singles_r["value"].sum())))
            portfolio_part = (kpi_rows, abc_grid(singles_r) if "class" in singles_r else None,
                              abc_caption(by_value))
    # Lasting changes sheet
    shifts_df = pd.DataFrame([{t("col_date"): s["date"], t("sh_col_change"): s["change"],
                               t("sh_col_before"): s["before"], t("sh_col_after"): s["after"]} for s in shifts]) \
        if shifts else pd.DataFrame({t("sh_title"): [t("sh_hourly_off") if shifts_off
                                                     else t("sh_none", w=t(f"sh_window_{freq}"))]})
    # The planner's own forecast vs the app [DFBP ch.12]
    pl = ctx.get("planner")
    planner_rows = [(t("pl_yours"), pct(pl["plan"]["MAE%"], False)),
                    (t("pl_fva"), pct(pl["fva"]))] if pl else []
    meta = [
        (t("r_dataset"), t("src_sample") if data_id == "sample" else data_id.rsplit(":", 1)[0]),
        (t("r_series"), label),
        (t("freq"), t(f"freq_{freq_label}")),
        (t("holidays"), core.HOLIDAY_COUNTRIES[country] if country else t("no_holidays")),
        (t("factors"), ", ".join(factors) if factor_ok else "–"),
        (t("f_horizon"), ctx["horizon"]),
        (t("r_model_shown"), model_name(ctx["pick"])),
        (t("r_best_model"), model_name(ctx["best"])),
        (t("f_col_error"), pct(best_scores["MAE%"], False)),
        (t("f_col_bias"), pct(best_scores["Bias%"])),
        (t("r_fva"), pct(ctx["fva"], False)),
        (t("r_tests"), t("r_tests_value", folds=ctx["folds"], n=ctx["size"])),
        (t("f_band_inside", level=ctx["level"]), pct(ctx["results"][ctx["best"]]["coverage"], False)),
        *planner_rows,
        (t("r_anomalies"), int(an_report["anomaly"].sum()) if ev_report is None else
         t("r_events_value", events=len(ev_report), hours=int(an_report["anomaly"].sum()))),
        (t("r_shifts"), "; ".join(f"{fdate(s['date'])}: {pct(s['change'])}" for s in shifts) or "–"),
        (t("r_generated"), pd.Timestamp.now().strftime("%Y-%m-%d %H:%M")),
        (t("built_by"), AUTHOR_NAME),
    ]
    an_sheet = anomaly_table(an_report) if ev_report is None else event_table(ev_report)
    xlsx = report.build_report(t, meta, y, forecast_df, scores_df, an_sheet, all_part,
                               ctx["level"], agg, analysis_part, shifts_df, portfolio_part,
                               hourly=freq == "h")
    with ctx["slot"]:
        st.download_button(t("dl_report"), xlsx, file_name=f"forecast_report_{str(target).replace(' ', '_')}.xlsx",
                           mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                           type="primary", icon="📥")
        st.caption(t("dl_report_caption"))

footer()
