"""
The sample data has a few surprises planted on purpose. The app must find exactly those, no more, no less
(see CLAUDE.md: anomaly detection was tuned to give no false alarms on clean data).
"""
import re

import pandas as pd

from conftest import SAMPLE_SERIES, screen, table

# What the sample hides, and what the app must flag (with the sample's default out-of-stock column in use)
EXPECTED_ANOMALIES = {"Milano": ["2024-03-15"], "Roma": ["2023-10-10"], "Torino": []}
TORINO_CHANGE = pd.Timestamp("2024-05-08")


def anomaly_dates(at):
    for d in at.dataframe:
        df = table(d)
        if "Date" in df.columns and "Expected" in df.columns:  # the anomaly table
            return sorted(pd.to_datetime(df["Date"]).dt.strftime("%Y-%m-%d"))
    return []  # no table on screen = no anomaly found


def test_exact_anomalies(sample_runs):
    for name in SAMPLE_SERIES:
        assert anomaly_dates(sample_runs[name]) == EXPECTED_ANOMALIES[name], name


def test_lasting_change_only_in_torino(sample_runs):
    assert screen(sample_runs["Milano"])["lasting_changes"] == []
    assert screen(sample_runs["Roma"])["lasting_changes"] == []
    lines = screen(sample_runs["Torino"])["lasting_changes"]
    assert len(lines) == 1, lines
    found = pd.Timestamp(re.search(r"\d{2} \w{3} \d{4}", lines[0]).group(0))
    assert abs(found - TORINO_CHANGE) <= pd.Timedelta(days=14), found
