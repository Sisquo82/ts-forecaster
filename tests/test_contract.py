"""
The forecast CSV is a data contract (decision 108, handoff section 11.2): other tools may read it, so its columns
must never be renamed, reordered or removed, and must not change with the screen language.
"""
import io

import pandas as pd

import core
from conftest import run_app

ORIGINAL = ["series", "date", "forecast", "lower", "upper"]  # the CSV's columns before decision 108


def test_columns_keep_the_original_five_first():
    assert core.CONTRACT_COLUMNS[:5] == ORIGINAL
    assert core.CONTRACT_COLUMNS == ORIGINAL + ["item", "site", "granularity", "unit", "interval_level", "model",
                                                 "forecast_version"]


def test_one_series_by_hand():
    dates = pd.date_range("2025-01-01", periods=2, freq="D")
    out = core.forecast_contract("Milano", dates, [10, 12], [8, 9], [12, 15], series_are="site", freq="D",
                                 unit=" pieces ", level=95, model="lgbm", version="v1")
    assert list(out.columns) == core.CONTRACT_COLUMNS
    row = out.iloc[0]
    assert (row["series"], row["item"], row["site"], row["granularity"], row["unit"], row["interval_level"],
            row["model"], row["forecast_version"]) == ("Milano", "", "Milano", "day", "pieces", 95, "lgbm", "v1")
    assert list(out["forecast"]) == [10, 12]


def test_item_and_total():
    dates = pd.date_range("2025-01-01", periods=1, freq="MS")
    item = core.forecast_contract("SKU-1", dates, [1], [0], [2], series_are="item", freq="MS", unit="", level=80,
                                  model="ets", version="v")
    total = core.forecast_contract("Total", dates, [1], [0], [2], series_are=None, freq="MS", unit="", level=80,
                                   model="bottom_up", version="v")
    assert (item.loc[0, "item"], item.loc[0, "site"], item.loc[0, "granularity"]) == ("SKU-1", "", "month")
    assert (total.loc[0, "item"], total.loc[0, "site"]) == ("", "")


def test_version_id_depends_on_inputs_not_time():
    a = core.forecast_version(pd.Timestamp("2026-12-30 11:05"), ("data", 1))
    b = core.forecast_version(pd.Timestamp("2026-12-31 09:00"), ("data", 1))
    c = core.forecast_version(pd.Timestamp("2026-12-30 11:05"), ("data", 2))
    assert a.startswith("2026-12-30 11:05 · ") and a[-6:] == b[-6:] != c[-6:]


def downloads(lang, **kw):
    """Run the app and catch every file it offers for download: {file name: bytes}. (The test runner keeps
    download files only while the app runs, so they are recorded as they are made.)"""
    from streamlit.runtime.memory_media_file_storage import MemoryMediaFileStorage
    real, files = MemoryMediaFileStorage.load_and_get_id, {}

    def record(self, data, mimetype, kind, filename=None):
        files[filename] = data if isinstance(data, bytes) else str(data).encode()
        return real(self, data, mimetype, kind, filename)

    MemoryMediaFileStorage.load_and_get_id = record
    try:
        run_app(lang, **kw)
    finally:
        MemoryMediaFileStorage.load_and_get_id = real
    return {name: pd.read_csv(io.BytesIO(data), keep_default_na=False) for name, data in files.items()
            if name and name.endswith(".csv") and name != "cleaned_series.csv"}


def test_both_tabs_give_the_contract_in_both_languages():
    """Same 12 columns, same order and the same values in English and Italian; Total last in All series."""
    for kw in ({"series": "Milano"}, {"all_series": True}):
        en, it = downloads("en", **kw), downloads("it", **kw)
        name = "forecast_Milano.csv" if "series" in kw else "all_forecasts.csv"
        assert name in en and name in it, (sorted(en), sorted(it))
        a, b = en[name], it[name]
        assert list(a.columns) == core.CONTRACT_COLUMNS
        assert a.drop(columns="forecast_version").equals(b.drop(columns="forecast_version"))
        assert set(a["granularity"]) == {"day"} and set(a["site"]) <= {"Milano", "Roma", "Torino", ""}
        assert set(a["item"]) == {""}  # the sample's series are shops: sites
        if "all_series" in kw:
            assert a["series"].iloc[-1] == "Total" and a["site"].iloc[-1] == ""
            assert set(a["interval_level"]) == {95}
