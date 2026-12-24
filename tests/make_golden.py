"""
Writes tests/golden_sample.json: the numbers the app shows today on the sample data.
Run it ONLY when a number changes on purpose, and say why in the commit:   python tests/make_golden.py
"""
import json
from pathlib import Path

from conftest import golden_runs, screen

if __name__ == "__main__":
    # First pass: run the real ARIMA search and store its settings in arima_specs.json (decision 94).
    # Second pass: make the golden numbers by REPLAYING those settings, exactly as the test will.
    golden_runs(record=True)
    golden = {name: screen(at) for name, at in golden_runs().items()}
    path = Path(__file__).with_name("golden_sample.json")
    path.write_text(json.dumps(golden, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("written", path)
