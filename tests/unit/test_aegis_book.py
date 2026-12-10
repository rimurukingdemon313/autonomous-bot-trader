"""SOVEREIGN-AEGIS's forward record (scripts/aegis_book.py), on data built so the answer is known: a session is booked
only once its UTC day is over and bitcoin and TLT have their own bars for it, each mode's book is the red team's
replay of the package's own weights with no shield, and the report names both modes and says when one holds cash."""

import json

import numpy as np

from scripts import aegis_book as ab
from scripts import hydra_v2_book as hb
from scripts import sovereign_everything as ev
from scripts import sovereign_redteam as rt
from scripts import sovereign_v2_book as book

DAYS = []
_d = np.datetime64("2026-03-02")
while len(DAYS) < 200:
    if np.is_busday(_d):
        DAYS.append(str(_d))
    _d += 1
START = DAYS[180]


def _bars(days, base, seed):
    rng = np.random.default_rng(seed)
    px = base * np.cumprod(1 + rng.normal(0.0005, 0.012, len(days)))
    return {d: {"o": p, "h": p * 1.01, "l": p * 0.99, "c": p, "v": 1.0, "adj": p} for d, p in zip(days, px)}


def _data(btc_days=DAYS, tlt_days=DAYS):
    raw = {a: _bars(DAYS, 100 + 10 * k, k) for k, a in enumerate(ev.CORE)}
    raw_x = {"BTC-USD": _bars(btc_days, 50_000, 11)}
    return raw, raw_x, _bars(tlt_days, 90, 12)


def test_a_session_is_booked_only_once_its_utc_day_is_over():
    B = ab.build(*_data(), DAYS[190], start=START)
    assert B["last"] == DAYS[189] and B["sessions"] == 9 and not B["waiting"]
    assert [r["day"] for r in B["rules"]["SOVEREIGN-AEGIS-SAFE"]["rows"]] == DAYS[181:190]


def test_a_session_waits_for_bitcoin_s_and_tlt_s_own_bars():
    for kw in ({"btc_days": DAYS[:189]}, {"tlt_days": DAYS[:189]}):
        B = ab.build(*_data(**kw), DAYS[190], start=START)
        assert B["last"] == DAYS[188] and B["waiting"] == [DAYS[189]], kw


def test_each_book_is_the_red_team_replay_of_the_package_s_weights_with_no_shield():
    raw, raw_x, tlt = _data()
    B = ab.build(raw, raw_x, tlt, DAYS[190], start=START)
    px, assets = hb.panel(raw, raw_x, tlt, B["last"])
    A = rt.load_package(str(ab.PKG))
    for name, mode in ab.MODES:
        W = ev.weights_of(lambda mode=mode: A.make_sovereign_aegis(mode), px, assets)
        b = rt.replay(book._no_shield(), W, px, assets, px["days"].index(START), len(px["days"]) - 1, ab.COST_BP)
        assert abs(B["rules"][name]["equity"] - b["rows"][-1]["equity"]) < 1e-6, name
        assert B["rules"][name]["next_weights"] == {a: float(W[-1, j]) for j, a in enumerate(assets) if W[-1, j]}


def test_the_report_names_both_modes_and_cash_when_a_mode_is_flat(tmp_path):
    B = ab.build(*_data(), DAYS[190], start=START)
    B["rules"]["SOVEREIGN-AEGIS-PRO"]["next_weights"] = {}
    ab.write(B, tmp_path, "2026-12-01 01:00 UTC")
    text = (tmp_path / "REPORT.md").read_text()
    assert "| SOVEREIGN-AEGIS-SAFE |" in text and "| SOVEREIGN-AEGIS-PRO |" in text and "| cash |" in text
    assert json.loads((tmp_path / "book.json").read_text())["version"] == ab.VERSION
    assert len((tmp_path / "equity.csv").read_text().splitlines()) == 2 + B["sessions"]


def test_nothing_before_the_rule_arrived_is_booked():
    assert ab.START == "2026-12-10" and ab.VERSION == "aegis-book-1.0.0"
