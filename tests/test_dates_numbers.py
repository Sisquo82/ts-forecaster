"""
Reading dates and numbers from a client's file: fixed examples, then "brute force" with Hypothesis, which
invents hundreds of dates and numbers, writes them the Italian / ISO / English way, and checks the app reads
them back exactly. If this breaks, every chart and forecast after it is wrong.

Hypothesis found three problems on 23 Dec 2026. Issues 1 and 2 (Italian whole numbers such as 1.200 and
10.000.000) were fixed the same day by reading the whole column (decision 72); their tests now pass. Issue 3 is
kept as a "known issue" test (xfail): it shows in the report without turning the build red, and if someone fixes
it, the test starts passing and pytest says so (strict), so this list gets updated.

Note: a column is read as a whole, as in a real file. Each test column uses ONE writing style.
"""
import pandas as pd
import pytest
from hypothesis import given, strategies as st

import core


def read_numbers(*texts):
    return list(core.to_number(pd.Series(list(texts))))


def read_dates(texts):
    return core.to_dates(pd.Series(list(texts)))


# ---- Fixed examples (from CLAUDE.md: always test Italian and ISO dates) ---------------------------------

def test_italian_dates():
    got = read_dates(["30/12/2024", "31/12/2024", "01/01/2025", "02/01/2025"])
    assert list(got.dt.strftime("%Y-%m-%d")) == ["2024-12-30", "2024-12-31", "2025-01-01", "2025-01-02"]


def test_italian_date_that_could_be_read_both_ways():
    """01/02/2021 is 1 February in Italy; the neighbours (31/01, 02/02...) give it away."""
    got = read_dates(["30/01/2021", "31/01/2021", "01/02/2021", "02/02/2021"])
    assert got[2] == pd.Timestamp("2021-02-01")


def test_iso_dates():
    got = read_dates(["2024-12-30", "2024-12-31", "2025-01-01"])
    assert list(got.dt.strftime("%Y-%m-%d")) == ["2024-12-30", "2024-12-31", "2025-01-01"]


def test_numbers_fixed_examples():
    """Each example is its own column (one file = one writing style)."""
    examples = {"1.234,5": 1234.5, "1,234.5": 1234.5, "1234.5": 1234.5, "9,5": 9.5, "-2.000,25": -2000.25,
                "1 234,5": 1234.5, "10.000.000": 10_000_000, "1.200": 1200, "48,339": 48339, "0.125": 0.125}
    for text, value in examples.items():
        assert read_numbers(text) == [value], text


def test_italian_column_mixing_whole_and_decimal_numbers():
    assert read_numbers("1.200", "950", "1.234,5", "9,5") == [1200, 950, 1234.5, 9.5]


def test_decision_72_three_decimal_column_is_read_as_thousands():
    """Decision 72 (23 Dec 2026): a column where EVERY value has one separator followed by exactly 3 digits is
    read as whole numbers with thousand separators (business volumes). A leading 0 or a 4th digit before the
    separator still means decimals."""
    assert read_numbers("1.085", "1.092") == [1085, 1092]          # the accepted trade-off
    assert read_numbers("1.085", "0.997") == [1.085, 0.997]        # '0.' gives it away: decimals
    assert read_numbers("1.085", "1234.567") == [1.085, 1234.567]  # 4 digits before the dot: decimals


# ---- Brute force (Hypothesis) -----------------------------------------------------------------------------
amounts = st.integers(-10**9, 10**9).map(lambda cents: cents / 100)  # money-like: 2 decimals, up to ±10 million


def italian(v):  # 1.234.567,89
    s = f"{abs(v):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return ("-" if v < 0 else "") + s


@given(st.lists(amounts, min_size=1, max_size=30))
def test_any_column_with_decimals_any_style(values):
    """With decimals, every style must read back exactly: Italian, English, plain, Italian without dots."""
    for write in (italian, lambda v: f"{v:,.2f}", lambda v: f"{v:.2f}", lambda v: f"{v:.2f}".replace(".", ",")):
        assert read_numbers(*map(write, values)) == pytest.approx(values)


whole = st.integers(-10**9, 10**9)


@given(st.lists(whole, min_size=1, max_size=30))
def test_any_column_of_whole_numbers_with_thousand_separators(values):
    """Whole numbers (sales, orders, visits) written 1.200 / 10.000.000 (Italian) or 1,200 (English)."""
    for sep in (".", ","):
        texts = [("-" if v < 0 else "") + f"{abs(v):,}".replace(",", sep) for v in values]
        assert read_numbers(*texts) == values


DATE_STYLES = ["%d/%m/%Y", "%d.%m.%Y", "%d-%m-%Y", "%d/%m/%y", "%m/%d/%Y", "%Y-%m-%d", "%Y/%m/%d"]
days = st.dates(pd.Timestamp("2000-01-01").date(), pd.Timestamp("2035-01-01").date())


@given(days, st.integers(32, 120), st.sampled_from(DATE_STYLES))
def test_any_daily_series_any_style(start, n, style):
    """A month or more of daily data, in any common style, must be read exactly."""
    real = pd.date_range(start, periods=n, freq="D")
    assert (read_dates(real.strftime(style)).values == real.values).all()


@given(days, st.integers(3, 60), st.sampled_from(DATE_STYLES), st.sampled_from(["W-MON", "MS", "QS"]))
def test_any_weekly_monthly_quarterly_series_any_style(start, n, style, freq):
    real = pd.date_range(start, periods=n, freq=freq)
    texts = pd.Series(list(real.strftime(style)))
    readings = core.date_readings(texts)
    if readings:  # short file that fits both orders: the app asks, and the right reading must be offered
        assert any((r.values == real.values).all() for r in readings.values())
    else:
        assert (read_dates(texts).values == real.values).all()


@given(days, st.integers(3, 12), st.sampled_from(["%d/%m/%Y", "%m/%d/%Y"]), st.sampled_from(["D", "MS"]))
def test_short_ambiguous_files_offer_the_right_reading(start, n, style, freq):
    """Decision 112: when a short file fits both orders, the right reading is one of the two choices, and day
    first (the Italian order) is the default."""
    real = pd.date_range(start, periods=n, freq=freq)
    texts = pd.Series(list(real.strftime(style)))
    readings = core.date_readings(texts)
    if readings:
        assert (read_dates(texts).values == readings[True].values).all()  # default = day first
        assert any((r.values == real.values).all() for r in readings.values())
        if style == "%d/%m/%Y":
            assert (read_dates(texts).values == real.values).all()  # Italian files: right without a click


# ---- Formerly known issues 1 and 2 (fixed 23 Dec 2026, decision 72) --------------------------------------

def test_fixed_issue_1_italian_millions_without_decimals():
    assert read_numbers("10.000.000", "2.500.000") == [10_000_000, 2_500_000]


def test_fixed_issue_2_whole_numbers_with_one_separator():
    assert read_numbers("1.200", "3.450", "12.800") == [1200, 3450, 12800]


# ---- Known issue found by Hypothesis (23 Dec 2026), waiting for a decision --------------------------------


def test_fixed_issue_3_very_short_daily_file():
    """Formerly known issue 3 (fixed 1 Jan 2027, decision 112): an Italian file with days 1-10 of one month was
    read as January to October. Now read day first, and the app offers the other reading too."""
    real = pd.date_range("2024-03-01", periods=10, freq="D")
    assert (read_dates(real.strftime("%d/%m/%Y")).values == real.values).all()
