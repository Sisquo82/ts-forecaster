"""
"Numbers identical before and after": today's numbers on screen are stored in golden_sample.json.
Every push must show the same ones. If a number changes ON PURPOSE (a better model, a fixed bug), update the
file in the same commit with:   python tests/make_golden.py   and say why in the commit message.

One exception, found on 23 Dec 2026: ARIMA picks its own settings by trying many combinations, and on some
GitHub machines a tiny rounding difference tips it to a neighbouring choice (Roma: error 8.4% -> 8.0%). Same code,
different processor. So the rows that depend on that search (ARIMA, and the "Combination of top 3" that may
include it) are compared with a tolerance and without their settings text. Everything else stays exact,
including which model wins (the 🏆).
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


def test_numbers_match_golden(sample_runs, all_series_run):
    expected = json.loads(GOLDEN.read_text(encoding="utf-8"))
    now = {name: screen(sample_runs[name]) for name in SAMPLE_SERIES}
    now["All series"] = screen(all_series_run)
    for name, shown in now.items():
        for part in ("metrics", "lasting_changes"):
            assert shown[part] == expected[name][part], f"{name}: {part} changed (see make_golden.py)"
        assert len(shown["tables"]) == len(expected[name]["tables"]), f"{name}: number of tables changed"
        for i, (a, b) in enumerate(zip(shown["tables"], expected[name]["tables"])):
            assert same_table(a, b), f"{name}: table {i} changed (see make_golden.py)"


def test_tolerance_accepts_the_real_github_wobble():
    """The exact difference GitHub produced on 23 Dec 2026 (run 51391709303) must pass..."""
    expected = json.loads(GOLDEN.read_text(encoding="utf-8"))["Roma"]["tables"]
    table = next(t for t in expected if "ARIMA" in [r[0] for r in t["data"]])
    wobble = json.loads(json.dumps(table))
    for row in wobble["data"]:
        if row[0] == "ARIMA":
            row[1:] = ["ARIMA(1,0,1)(1,1,1)[7] + 2 factor(s)", "8.0", "-6.4", "89.3"]
        if row[0] == TEXTS["m_combo"]["en"]:
            row[3] = "-2.8"
    assert same_table(wobble, table)


def test_tolerance_still_catches_real_changes():
    """...while a real change still fails: a non-ARIMA model moving, ARIMA moving a lot, or a new winner."""
    expected = json.loads(GOLDEN.read_text(encoding="utf-8"))["Roma"]["tables"]
    table = next(t for t in expected if "ARIMA" in [r[0] for r in t["data"]])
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
