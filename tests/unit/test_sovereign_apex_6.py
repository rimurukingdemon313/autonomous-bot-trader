"""research/strategies/sovereign_apex_6.py on markets built so the answers are known: TLT and IWM stay at zero, a
weight at day t reads nothing after t, and each formula of the owner's specification gives its hand-worked value."""

import importlib.util
import math
from pathlib import Path

import numpy as np

from scripts import sovereign_everything as ev

ROOT = Path(__file__).resolve().parents[2]
_spec = importlib.util.spec_from_file_location("apex6", ROOT / "research" / "strategies" / "sovereign_apex_6.py")
AX = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(AX)
ASSETS = ["QQQ", "SPY", "IWM", "GLD", "SLV", "USO", "IBIT", "TLT"]


def _market(n=420):
    t = np.arange(n)
    days = [f"{2020 + i // 252}-{1 + (i % 252) // 21:02d}-{1 + i % 21:02d}" for i in range(n)]
    c = {a: list(100 * np.cumprod(1 + 0.0004 + 0.012 * np.sin(2 * np.pi * t / (13 + 5 * k) + k)))
         for k, a in enumerate(ASSETS)}
    return {"days": days, "c": c}


def test_tlt_and_iwm_stay_at_zero_and_a_day_reads_nothing_after_it():
    px = _market()
    full = ev.weights_of(lambda: AX.make_sovereign_apex_6(px["days"]), px, ASSETS)
    assert np.all(full[:, ASSETS.index("TLT")] == 0.0) and np.all(full[:, ASSETS.index("IWM")] == 0.0)
    assert np.abs(full).sum() > 0
    for T in (250, 330):
        cut = {"days": px["days"][:T + 1], "c": {a: v[:T + 1] for a, v in px["c"].items()}}
        assert np.array_equal(ev.weights_of(lambda: AX.make_sovereign_apex_6(cut["days"]), cut, ASSETS), full[:T + 1])


def test_the_formulas_give_their_hand_worked_values():
    assert AX.rsi2([10.0, 11.0, 12.0], 2) == 100.0  # no loss
    assert math.isclose(AX.rsi2([10.0, 9.0, 9.5], 2), 100 - 100 / (1 + 0.25 / 0.5))
    flat = {"X": [0.0] * 30}
    assert AX.vol(flat, "X", 25) == 0.004  # the floor
    r = {"X": [0.0] * 15 + [0.01, -0.01, 0.01, -0.01, 0.01]}
    assert math.isclose(AX.vol(r, "X", 19), float(np.std(r["X"][15:20], ddof=1)))
    w = {"SPY": 0.4}
    assert [AX.apply_drawdown_throttle(w, d)["SPY"] for d in (-0.03, -0.04, -0.055, -0.075)] == \
        [0.4, 0.4 * 0.75, 0.4 * 0.5, 0.4 * 0.25]
