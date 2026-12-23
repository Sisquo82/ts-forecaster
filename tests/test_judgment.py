"""
"Where does your judgment help?" (FPP 6.7, decision 79): value added by the model over the planner, split into
ordinary and event periods. Checked against answers worked out by hand.
"""
import numpy as np
import pandas as pd
import pytest

import core


def test_split_by_hand():
    # 5 ordinary days: planner misses by 10 each time, model by 5  -> model halves the error: +50%
    # 5 event days:    planner misses by 2,  model by 4            -> planner is better:     -100%
    actual = [100] * 10
    plan = [110] * 5 + [102] * 5
    model = [105] * 5 + [104] * 5
    events = [0] * 5 + [1] * 5
    out = core.judgment_split(actual, plan, model, events)
    # score = MAE + |bias|: ordinary planner 10+10=20, model 5+5=10 -> 1 - 10/20 = +50%
    # events planner 2+2=4, model 4+4=8 -> 1 - 8/4 = -100%
    assert out["ordinary"] == {"n": 5, "fva": pytest.approx(50)}
    assert out["events"] == {"n": 5, "fva": pytest.approx(-100)}


def test_split_needs_enough_of_both_kinds():
    assert core.judgment_split([1] * 10, [1] * 10, [1] * 10, [1] * 4 + [0] * 6) is None


def test_event_days_ignores_numeric_factors():
    dates = pd.date_range("2024-01-01", periods=4)
    X = pd.DataFrame({"promo": [0, 1, 0, 0], "holiday": [0, 0, 0.14, 0], "temperature": [3, 9, 12, 5]}, index=dates)
    assert list(core.event_days(X, dates)) == [False, True, True, False]
    assert not core.event_days(X[["temperature"]], dates).any()
    assert not core.event_days(None, dates).any()
