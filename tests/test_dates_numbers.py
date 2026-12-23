"""
Reading dates and numbers from a client's file: fixed examples, then "brute force" with Hypothesis, which
invents hundreds of dates and numbers, writes them the Italian / ISO / English way, and checks the app reads
them back exactly. If this breaks, every chart and forecast after it is wrong.

Three things Hypothesis found on 23 Dec 2026 are kept as "known issue" tests (xfail): they are reported to
Francesco and wait for his decision. They show in the report without turning the build red; if someone fixes
one, its test starts passing and pytest says so (strict), so this list gets updated.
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
    assert read_numbers("1.234,5", "1,234.5", "1234.5", "9,5", "-2.000,25", "1 234,5") == \
        [1234.5, 1234.5, 1234.5, 9.5, -2000.25, 1234.5]


# ---- Brute force (Hypothesis) -----------------------------------------------------------------------------
amounts = st.integers(-10**9, 10**9).map(lambda cents: cents / 100)  # money-like: 2 decimals, up to ±10 million


def italian(v):  # 1.234.567,89
    s = f"{abs(v):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return ("-" if v < 0 else "") + s


@given(amounts)
def test_any_number_with_decimals_any_style(v):
    """With decimals, every style must read back exactly: Italian, English, plain, Italian without dots."""
    styles = [italian(v), f"{v:,.2f}", f"{v:.2f}", f"{v:.2f}".replace(".", ",")]
    assert read_numbers(*styles) == pytest.approx([v] * 4)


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
    assert (read_dates(real.strftime(style)).values == real.values).all()


# ---- Known issues found by Hypothesis (23 Dec 2026), waiting for a decision -------------------------------

@pytest.mark.xfail(strict=True, reason="KNOWN ISSUE 1: Italian numbers with several thousand dots and no "
                   "decimals (10.000.000) are not read at all. Reported, waiting for a decision.")
def test_known_issue_italian_millions_without_decimals():
    assert read_numbers("10.000.000") == [10_000_000]


@pytest.mark.xfail(strict=True, reason="KNOWN ISSUE 2: a whole number with one thousand separator (Italian "
                   "1.200, English 48,339) is read as a decimal (1.2, 48.339). Ambiguous one value at a time; "
                   "the whole column would tell. Reported, waiting for a decision.")
def test_known_issue_whole_numbers_with_one_separator():
    assert read_numbers("1.200", "3.450", "12.800") == [1200, 3450, 12800]


@pytest.mark.xfail(strict=True, reason="KNOWN ISSUE 3: daily dates covering only days 1-12 of one month "
                   "(01/03/2024 ... 10/03/2024) are read as monthly. Truly ambiguous on such short files. "
                   "Reported, waiting for a decision.")
def test_known_issue_very_short_daily_file():
    real = pd.date_range("2024-03-01", periods=10, freq="D")
    assert (read_dates(real.strftime("%d/%m/%Y")).values == real.values).all()
