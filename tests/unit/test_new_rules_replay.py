"""The replay of the forward record's sessions for the owner's rules of 2026-12-08 (scripts/new_rules_replay.py), on
data built so the answer is known: each setting's book is the record's accounting of the received code's own
weights from the start, a last day without bitcoin's own bar is refused, and the result says it is never counted."""

import numpy as np
import pytest

from scripts import new_rules as nr
from scripts import new_rules_replay as rp
from scripts import sovereign_everything as ev
from scripts import sovereign_redteam as rt
from scripts import sovereign_v2_book as book

DAYS = []
_d = np.datetime64("2026-03-02")
while len(DAYS) < 200:
    if np.is_busday(_d):
        DAYS.append(str(_d))
    _d += 1


def _bars(days, base, seed):
    rng = np.random.default_rng(seed)
    px = base * np.cumprod(1 + rng.normal(0.0005, 0.012, len(days)))
    return {d: {"o": p, "h": p * 1.01, "l": p * 0.99, "c": p, "v": 1.0, "adj": p} for d, p in zip(days, px)}


def _data(btc_days=DAYS):
    return ({a: _bars(DAYS, 100 + 10 * k, k) for k, a in enumerate(ev.CORE)},
            {"BTC-USD": _bars(btc_days, 50_000, 11)})


def test_each_book_is_the_record_s_accounting_of_the_received_code_s_weights():
    raw, raw_x = _data()
    R = rp.replay(raw, raw_x, start=DAYS[180], last=DAYS[189])
    px, assets = ev.wide_panel(raw, raw_x, (), last=DAYS[189])
    assert list(R["rules"]) == list(nr.SETTINGS) and "never counted" in R["label"]
    for k, make in nr.factories().items():
        W = ev.weights_of(make, px, assets)
        b = rt.replay(book._no_shield(), W, px, assets, 180, 189, 8.0)
        assert [r["day"] for r in R["rules"][k]["rows"]] == DAYS[181:190], k
        assert abs(R["rules"][k]["equity"] - b["rows"][-1]["equity"]) < 1e-6, k


def test_a_last_day_without_bitcoin_s_own_bar_is_refused():
    with pytest.raises(SystemExit, match="bitcoin"):
        rp.replay(*_data(btc_days=DAYS[:189]), start=DAYS[180], last=DAYS[189])
