"""
The app must run without errors for a client: every shop, both languages, the "All series" button, and an
uploaded file written the Italian way. All tabs are drawn on every run, so one run checks every tab.
"""
import pandas as pd
import pytest

from conftest import SAMPLE_SERIES, run_app


def problems(at):
    """Crashes (red boxes with a traceback) and error messages shown to the user."""
    return [str(e.value)[:300] for e in at.exception] + [e.value[:300] for e in at.error]


def test_every_shop_runs_in_english(sample_runs):
    for name in SAMPLE_SERIES:
        assert problems(sample_runs[name]) == [], name


@pytest.mark.parametrize("name", SAMPLE_SERIES)
def test_every_shop_runs_in_italian(name):
    at = run_app("it", series=name)
    assert problems(at) == []


def test_all_series_runs(all_series_run):
    assert problems(all_series_run) == []
    assert len(all_series_run.dataframe) > 0  # the portfolio table is on screen


def test_all_series_runs_in_italian():
    assert problems(run_app("it", all_series=True)) == []


def italian_csv():
    """The sample, written the way an Italian spreadsheet exports it: dates 31/12/2024, decimal commas,
    semicolons between columns. Then read back through the app's own file reader."""
    import core
    df = core.make_sample()
    out = df.copy()
    out["date"] = pd.to_datetime(df["date"]).dt.strftime("%d/%m/%Y")
    for c in df.columns:
        if df[c].dtype.kind == "f":
            out[c] = df[c].map(lambda v: "" if pd.isna(v) else f"{v:.2f}".replace(".", ","))
    return core.load_file("vendite.csv", out.to_csv(index=False, sep=";").encode("utf-8"))


def test_italian_csv_gives_the_same_numbers(sample_runs):
    """Same data, Italian spelling: the app must read it and show the same numbers as the sample."""
    at = run_app("en", series="Milano", data=italian_csv())
    assert problems(at) == []
    shown = {m.label: m.value for m in at.metric}
    reference = {m.label: m.value for m in sample_runs["Milano"].metric}
    for label in ["Data points", "Average", "Lowest", "Highest", "Error of a simple average", "Anomalies found"]:
        assert shown[label] == reference[label], label
