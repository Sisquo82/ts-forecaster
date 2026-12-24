"""
The two expert scores added with FPP chapter 5 (decision 77), checked against answers worked out by hand.
"""
import numpy as np
import pytest

import core


def test_mase_scale_without_season():
    # history before the tests: 10, 12, 11, 13 -> step changes 2, 1, 2 -> average 5/3
    assert core.mase_scale([10, 12, 11, 13, 99, 99], m=1, first_test_start=4) == pytest.approx(5 / 3)


def test_mase_scale_with_season():
    # season of 2: 10 -> 12, 20 -> 22, 12 -> 14: every season-to-season change is 2
    assert core.mase_scale([10, 20, 12, 22, 14, 99], m=2, first_test_start=5) == pytest.approx(2)


def test_mase_scale_flat_history_gives_no_score():
    assert np.isnan(core.mase_scale([5, 5, 5, 5, 9], m=1, first_test_start=4))  # dividing by 0 would mislead


def test_winkler_by_hand():
    """Two test windows of one point each, reality = 10 both times, forecasts 12 and 11, 95% band.
    Window 1 is judged with a band built from window 2's miss (1): band 12 ± 1 = [11, 13]. Reality 10 is below
    it by 1, so the score is width 2 + penalty 2/0.05 × 1 = 42.
    Window 2 is judged with window 1's miss (2): band 11 ± 2 = [9, 13], reality inside, score = width 4.
    Average: (42 + 4) / 2 = 23."""
    assert core.winkler_score([[10], [10]], [[12], [11]], 0.95) == pytest.approx(23)


def test_winkler_needs_two_windows():
    assert np.isnan(core.winkler_score([[10]], [[12]], 0.95))


def test_yearly_waves_shape():
    """Decision 90: 4 sine/cosine pairs over the day of the year, the same on the same date every year."""
    import pandas as pd
    idx = pd.date_range("2023-01-01", "2024-12-31")
    w = core.yearly_waves(idx)
    assert w.shape == (len(idx), 8)
    assert (w.abs().max() <= 1).all()
    # 1 March 2023 vs 1 March 2024 (leap year shifts day-of-year by one): nearly the same values
    assert (w.loc["2023-03-01"] - w.loc["2024-03-01"]).abs().max() < 0.1


def test_bottom_up_adds_up():
    """Decision 95: the Total's forecast and test forecasts are the sums of its series' own."""
    a = {"mean": np.array([10.0, 20.0]), "tests": np.array([[1.0, 2.0], [3.0, 4.0]])}
    b = {"mean": np.array([5.0, 5.0]), "tests": np.array([[2.0, 2.0], [1.0, 1.0]])}
    actual = np.array([[3.0, 4.0], [4.0, 5.0]])
    import pandas as pd
    res = core.bottom_up([a, b], actual, pd.Series([1.0] * 10), 0.95, 2)
    assert list(res["mean"]) == [15, 25]
    assert res["tests"].tolist() == [[3, 4], [4, 5]]
    assert res["scores"]["MAE%"] == 0  # the sum matches the actual Total exactly in this example
    assert res["note"] == ("bottom_up", {"n": 2})
