"""SOVEREIGN_APEX_6's forward record (scripts/apex6_book.py), on data built so the answer is known: a session is booked
only once its UTC day is over and bitcoin and TLT have their own bars, the throttle and the daily stop act as the
specification says, and TLT and IWM are never held."""

import numpy as np

from scripts import apex6_book as xb
from scripts import sovereign_everything as ev

DAYS = []
_d = np.datetime64("2025-03-03")
while len(DAYS) < 300:
    if np.is_busday(_d):
        DAYS.append(str(_d))
    _d += np.timedelta64(1, "D")
START = DAYS[280]


def _bars(days, base, seed):
    rng = np.random.default_rng(seed)
    px = base * np.cumprod(1 + rng.normal(0.0005, 0.012, len(days)))
    return {d: {"o": p, "h": p * 1.01, "l": p * 0.99, "c": p, "v": 1.0, "adj": p} for d, p in zip(days, px)}


def _data(btc_days=DAYS, tlt_days=DAYS):
    raw = {a: _bars(DAYS, 100 + 10 * k, k) for k, a in enumerate(ev.CORE)}
    return raw, {"BTC-USD": _bars(btc_days, 50_000, 11)}, _bars(tlt_days, 90, 12)


def test_a_session_is_booked_only_once_its_utc_day_is_over_and_its_own_bars_exist():
    B = xb.build(*_data(), DAYS[290], start=START)
    assert B["last"] == DAYS[289] and B["sessions"] == 9 and not B["waiting"]
    assert [r["day"] for r in B["rules"][xb.NAME]["rows"]] == DAYS[281:290]
    B = xb.build(*_data(btc_days=DAYS[:289]), DAYS[290], start=START)
    assert B["last"] == DAYS[288] and B["waiting"] == [DAYS[289]]


def test_both_rules_are_booked_and_neither_holds_tlt_or_iwm():
    B = xb.build(*_data(), DAYS[290], start=START)
    assert list(B["rules"]) == [xb.NAME, xb.ENSEMBLE]
    for r in B["rules"].values():
        assert len(r["rows"]) == 9 and "TLT" not in r["next_weights"] and "IWM" not in r["next_weights"]


def test_the_ensemble_file_is_stored_as_received():
    import hashlib
    assert hashlib.sha256(xb.ENS_PKG.read_bytes()).hexdigest().startswith("7f9fec2665f1e6a1")


def test_the_daily_stop_leaves_at_the_stop_and_the_throttle_scales_down():
    AX = xb.load_rule()
    days = ["d0", "d1", "d2"]
    px = {"days": days, "c": {"SPY": [100.0, 100.0, 100.0]}, "o": {"SPY": [100.0, 99.0, 100.0]},
          "h": {"SPY": [100.0, 100.0, 100.0]}, "l": {"SPY": [100.0, 90.0, 100.0]}}
    W = np.array([[1.0], [1.0], [1.0]])
    rows = xb.replay(AX, W, px, ["SPY"], 0, 1, cost_bp=0.0)
    assert rows[0]["stop"] == "intraday" and abs(rows[0]["ret"] - (AX.DAILY_STOP - xb.SLIP)) < 1e-12
    px["o"]["SPY"][1] = 95.0  # a 5% gap: out at the open, 15 bps worse
    rows = xb.replay(AX, W, px, ["SPY"], 0, 1, cost_bp=0.0)
    assert rows[0]["stop"] == "open" and abs(rows[0]["ret"] - (-0.05 - xb.SLIP)) < 1e-12
    px = {"days": days, "c": {"SPY": [100.0, 98.0, 98.0]}, "o": {"SPY": [100.0, 98.0, 98.0]},
          "h": {"SPY": [100.0, 98.0, 98.0]}, "l": {"SPY": [100.0, 98.0, 98.0]}}
    rows = xb.replay(AX, W * 3.0, px, ["SPY"], 0, 2, cost_bp=0.0)  # a 6% gap: out at the open, -6.45% in all
    assert rows[0]["stop"] == "open" and rows[1]["scale"] == 0.5  # so the next day holds half
