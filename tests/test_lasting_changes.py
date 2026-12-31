"""
Lasting changes (decision 111, to-do C1). The old method compared each date's jump with the same date in another
year: on energy-like data with a strong yearly cycle, hot and mild summers looked like lasting changes, and a real
change was echoed as a fake opposite one a year earlier or later. These made-up series reproduce that case.
"""
import numpy as np
import pandas as pd

import core


def energy_like(seed, years=3):
    """Daily series with a weekly rhythm and a strong yearly cycle whose summer peak differs every year."""
    rng = np.random.default_rng(seed)
    idx = pd.date_range("2021-01-01", periods=int(365.25 * years), freq="D")
    doy, yr = idx.dayofyear.to_numpy(), idx.year.to_numpy() - idx.year[0]
    summer = np.array([0.35, 0.22, 0.45, 0.30])[yr] * np.exp(-(((doy - 200) / 35) ** 2))  # hot / mild summers
    winter = 0.25 * np.exp(-(((np.minimum(doy, 366 - doy)) / 40) ** 2))
    week = np.where(idx.dayofweek >= 5, 0.9, 1.0)
    y = 1000 * (1 + summer + winter) * week * np.exp(rng.normal(0, 0.03, len(idx)))
    return pd.Series(y, index=idx)


def test_no_change_found_in_clean_seasonal_data():
    for seed in range(5):
        assert core.detect_shifts(energy_like(seed), 7, "D") == [], seed


def test_planted_change_found_once_at_its_true_size_without_echoes():
    for seed in range(5):
        y = energy_like(seed)
        plant = pd.Timestamp("2022-09-01")
        y[plant:] *= 1.25
        found = core.detect_shifts(y, 7, "D")
        assert len(found) == 1, (seed, found)  # no echo a year before or after
        s = found[0]
        assert abs((s["date"] - plant).days) <= 21, (seed, s["date"])
        assert 18 <= s["change"] <= 32, (seed, s["change"])  # the true size (+25%), not the raw seasonal jump


def test_weekly_and_monthly_too():
    y = energy_like(1)
    y[pd.Timestamp("2022-09-01"):] *= 1.25
    for rule, freq, m in (("W", "W", 52), ("MS", "MS", 12)):
        found = core.detect_shifts(y.resample(rule).sum().iloc[1:-1], m, freq)
        assert len(found) == 1 and 15 <= found[0]["change"] <= 35, (freq, found)
