"""
"Numbers identical before and after": today's numbers on screen are stored in golden_sample.json.
Every push must show the same ones. If a number changes ON PURPOSE (a better model, a fixed bug), update the
file in the same commit with:   python tests/make_golden.py   and say why in the commit message.

One exception, found on 23 Dec 2026: ARIMA picks its own settings by trying many combinations, and on some
GitHub machines a tiny rounding difference tips it to a neighbouring choice (Roma: error 8.4% -> 8.0%). Same code,
different processor. So the rows that depend on that search (ARIMA, and the "Combination of top 3" that may
include it) are compared with a tolerance and without their settings text. Everything else stays exact,
including which model wins (the 🏆). And when ARIMA itself wins (Roma, since decision 90), that screen's
forecast numbers follow its search too, so they get the same tolerance; their labels stay exact.
"""
import json
from pathlib import Path

from conftest import SAMPLE_SERIES, screen
from i18n import TEXTS

GOLDEN = Path(__file__).with_name("golden_sample.json")
WOBBLY = {TEXTS["m_arima"]["en"], TEXTS["m_combo"]["en"]}  # rows that follow ARIMA's automatic search
BEST = " 🏆"
SKIP_COLUMNS = {"Settings"}  # e.g. "ARIMA(1,0,1)(1,1,1)[7]" vs "ARIMA(2,0,2)(2,1,1)[7]"


def close(a, b):
    """Two numbers shown on screen are 'the same' within 1 point, or 5% of the value for big numbers
    (the band coverage moves by about 1.2 points per test day)."""
    try:
        x, y = float(a), float(b)
    except ValueError:
        return a == b
    return abs(x - y) <= max(1.0, 0.05 * abs(y))


def same_table(now, expected):
    """Exact, except WOBBLY rows: matched by model name (their order may change), numbers within tolerance."""
    if now["columns"] != expected["columns"] or len(now["data"]) != len(expected["data"]):
        return False
    name = lambda row: row[0].replace(BEST, "")
    if not any(name(r) in WOBBLY for r in expected["data"]):
        return now == expected
    best = lambda rows: [name(r) for r in rows if r[0].endswith(BEST)]
    if best(now["data"]) != best(expected["data"]):  # the winner must not change
        return False
    rows_now = {name(r): r for r in now["data"]}
    for row in expected["data"]:
        got = rows_now.get(name(row))
        if got is None:
            return False
        if name(row) not in WOBBLY:
            if got != row:
                return False
            continue
        for col, a, b in zip(expected["columns"], got, row):
            if col not in SKIP_COLUMNS and not close(a, b):
                return False
    return True


def as_number(text):
    """'17,171' / '+29.7%' / '238.96' -> a number; anything else stays text."""
    cleaned = str(text).replace(",", "").replace("%", "").replace("+", "").strip()
    try:
        return float(cleaned)
    except ValueError:
        return text


def winner_is_wobbly(shown):
    """When ARIMA (or the Combination containing it) wins, every forecast number on screen follows ARIMA's
    machine-dependent search (decision 90 made ARIMA Roma's winner), so those screens get the tolerance."""
    return any(r[0].endswith(BEST) and r[0].replace(BEST, "") in WOBBLY for t in shown["tables"] for r in t["data"])


def same_loosely(now, expected):
    """Same labels and texts; numbers within the tolerance of close()."""
    if len(now) != len(expected):
        return False
    for a, b in zip(now, expected):
        x, y = as_number(a), as_number(b)
        if isinstance(x, float) and isinstance(y, float):
            if not close(x, y):
                return False
        elif a != b:
            return False
    return True


def test_numbers_match_golden(sample_runs, all_series_run):
    expected = json.loads(GOLDEN.read_text(encoding="utf-8"))
    now = {name: screen(sample_runs[name]) for name in SAMPLE_SERIES}
    now["All series"] = screen(all_series_run)
    for name, shown in now.items():
        loose = winner_is_wobbly(expected[name])
        assert shown["lasting_changes"] == expected[name]["lasting_changes"], f"{name}: lasting changes changed"
        if loose:  # labels exact, numbers within tolerance
            assert [m[0] for m in shown["metrics"]] == [m[0] for m in expected[name]["metrics"]], name
            for (label, a), (_, b) in zip(shown["metrics"], expected[name]["metrics"]):
                assert same_loosely([a], [b]), f"{name}: '{label}' changed beyond tolerance ({a} vs {b})"
        else:
            assert shown["metrics"] == expected[name]["metrics"], f"{name}: metrics changed (see make_golden.py)"
        assert len(shown["tables"]) == len(expected[name]["tables"]), f"{name}: number of tables changed"
        for i, (a, b) in enumerate(zip(shown["tables"], expected[name]["tables"])):
            # tables with a Settings column (the model tables) always go through same_table's model rules
            ok = same_table(a, b) or (loose and "Settings" not in a["columns"] and a["columns"] == b["columns"]
                                      and len(a["data"]) == len(b["data"])
                                      and all(same_loosely(ra, rb) for ra, rb in zip(a["data"], b["data"])))
            assert ok, f"{name}: table {i} changed (see make_golden.py)"


# Roma's model table as it was on 23 Dec 2026 (before decision 90), when GitHub produced the ARIMA wobble below.
# Kept here as a fixed example, so these two tests check the tolerance rule itself, not today's numbers.
ROMA_23_DEC = {"columns": ["Model", "Settings", "Error %", "Bias %", "In 95% band"], "data": [["LightGBM (machine learning) 🏆", "leans most on: day of the week, time of year, same day last year", "9.3", "-1.3", "89.3"], ["Combination of top 3", "average of LightGBM (machine learning), ARIMA, Theta", "8.9", "-3.0", "96.4"], ["ARIMA", "ARIMA(2,0,2)(2,1,1)[7] + 2 factor(s)", "8.4", "-6.9", "92.9"], ["Theta", "with weekly season", "15.2", "-0.7", "97.6"], ["Exponential Smoothing", "ETS(M,N,M): no trend, season grows with the level · with weekly season", "13.9", "-3.2", "98.8"], ["Moving average · benchmark", "average of the same position in the last 4 seasons (weekly)", "16.6", "0.5", "97.6"], ["Complex Exp. Smoothing", "with weekly season", "14.0", "-6.9", "98.8"], ["Regression", "trend + seasonality + yearly shape + 2 factor(s)", "11.1", "-9.8", "78.6"], ["Seasonal Naive", "repeats the last season (7 steps)", "19.9", "-4.6", "96.4"]]}


def test_tolerance_accepts_the_real_github_wobble():
    """The exact difference GitHub produced on 23 Dec 2026 (run 51391709303) must pass..."""
    table = ROMA_23_DEC
    wobble = json.loads(json.dumps(table))
    for row in wobble["data"]:
        if row[0] == "ARIMA":
            row[1:] = ["ARIMA(1,0,1)(1,1,1)[7] + 2 factor(s)", "8.0", "-6.4", "89.3"]
        if row[0] == TEXTS["m_combo"]["en"]:
            row[3] = "-2.8"
    assert same_table(wobble, table)


def test_tolerance_still_catches_real_changes():
    """...while a real change still fails: a non-ARIMA model moving, ARIMA moving a lot, or a new winner."""
    table = ROMA_23_DEC
    col = table["columns"].index("Error %")
    for change in ("other model", "arima far", "new winner"):
        t = json.loads(json.dumps(table))
        for row in t["data"]:
            if change == "other model" and row[0] == "Theta":
                row[col] = str(float(row[col]) + 0.1)
            if change == "arima far" and row[0] == "ARIMA":
                row[col] = str(float(row[col]) + 3)
            if change == "new winner":
                row[0] = row[0].replace(BEST, "") + (BEST if row[0] == "ARIMA" else "")
        assert not same_table(t, table), change
