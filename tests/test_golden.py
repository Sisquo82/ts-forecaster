"""
"Numbers identical before and after": today's numbers on screen are stored in golden_sample.json.
Every push must show the same ones. If a number changes ON PURPOSE (a better model, a fixed bug), update the
file in the same commit with:   python tests/make_golden.py   and say why in the commit message.
"""
import json
from pathlib import Path

from conftest import SAMPLE_SERIES, screen

GOLDEN = Path(__file__).with_name("golden_sample.json")


def test_numbers_match_golden(sample_runs, all_series_run):
    expected = json.loads(GOLDEN.read_text(encoding="utf-8"))
    now = {name: screen(sample_runs[name]) for name in SAMPLE_SERIES}
    now["All series"] = screen(all_series_run)
    for name, shown in now.items():
        for part in ("metrics", "lasting_changes", "tables"):
            assert shown[part] == expected[name][part], f"{name}: {part} changed (see make_golden.py)"
