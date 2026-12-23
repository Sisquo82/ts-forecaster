"""
Writes tests/golden_sample.json: the numbers the app shows today on the sample data.
Run it ONLY when a number changes on purpose, and say why in the commit:   python tests/make_golden.py
"""
import json
from pathlib import Path

from conftest import SAMPLE_SERIES, run_app, screen

if __name__ == "__main__":
    golden = {name: screen(run_app("en", series=name)) for name in SAMPLE_SERIES}
    golden["All series"] = screen(run_app("en", all_series=True))
    path = Path(__file__).with_name("golden_sample.json")
    path.write_text(json.dumps(golden, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("written", path)
