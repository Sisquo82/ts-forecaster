"""
Shared set-up for the tests (pytest reads this file first).

The tests drive the REAL app with Streamlit's own test runner (AppTest) and read what a client would see
on screen: the same path, the same numbers. Nothing here changes the app.

Run them with:   pytest            (from the project folder, after: pip install -r requirements-test.txt)
"""
import sys
from pathlib import Path

import pytest
import streamlit as st
from hypothesis import HealthCheck, settings
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))  # so "import core", "import i18n"... work from the tests

import core  # noqa: E402  (needs the line above first)

# Brute-force tests: the same examples on every run (fixed seed), so a red ✗ always means the code changed,
# never "unlucky dice" (decision of 23 Dec 2026).
settings.register_profile("fixed", derandomize=True, max_examples=300, deadline=None, database=None,
                          suppress_health_check=[HealthCheck.too_slow])
settings.load_profile("fixed")

SAMPLE_SERIES = ["Milano", "Roma", "Torino"]


def run_app(lang="en", series=None, all_series=False, data=None):
    """Run the app once, like a visitor would, and return it so the test can read the screen.
    lang: "en" or "it". series: which shop to look at. all_series: also press "Forecast all series".
    data: a table to use instead of the built-in sample (e.g. the Italian-style CSV)."""
    original = core.make_sample
    if data is not None:
        st.cache_data.clear()  # the app remembers the sample: forget it, so our data is used
        core.make_sample = lambda: data.copy()
    try:
        at = AppTest.from_file(str(ROOT / "app.py"), default_timeout=900)
        at.run()
        if lang != "en":
            at.radio(key="lang").set_value(lang)
            at.run()
        if series:
            pick = [s for s in at.selectbox if s.key and s.key.startswith("series_")][0]
            pick.select(series)
            at.run()
        if all_series:
            run_label = core_text("all_run", lang)
            [b for b in at.button if b.label == run_label][0].click()
            at.run()
        return at
    finally:
        if data is not None:
            core.make_sample = original
            st.cache_data.clear()


def core_text(key, lang="en"):
    from i18n import TEXTS
    return TEXTS[key][lang]


def table(element):
    """A table on screen as a plain pandas table (styled tables keep their numbers in .data)."""
    return getattr(element.value, "data", element.value)


def screen(at):
    """Everything a client reads as a number on screen, rounded the way it's shown (1 decimal for tables),
    so tiny differences between computers don't count as changes."""
    tables = []
    for d in at.dataframe:
        df = table(d).copy()
        for c in df.columns:
            if df[c].dtype.kind == "f":
                df[c] = df[c].round(1)
        tables.append(df.astype(str).to_dict("split"))
    return {"metrics": [[m.label, str(m.value)] for m in at.metric],
            "tables": [{"columns": [str(c) for c in t["columns"]], "data": t["data"]} for t in tables],
            "lasting_changes": [m.value for m in at.markdown if m.value.startswith("🔶")]}


@pytest.fixture(scope="session")
def sample_runs():
    """The app run once per shop on the sample data (English). Shared by several test files."""
    return {name: run_app("en", series=name) for name in SAMPLE_SERIES}


@pytest.fixture(scope="session")
def all_series_run():
    """The app with "Forecast all series" pressed (English)."""
    return run_app("en", all_series=True)
