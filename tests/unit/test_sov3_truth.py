"""The truth battery of the owner's three best new rules (scripts/sov3_truth.py), on markets built so the answer is
known: its attribution adds up to the replay's own account, shield included; the textbook momentum reads no future
bar; the placebo is reproducible and tells a rule that knows tomorrow from random directions; trading at the next
open is trading at the close when nothing happens overnight; and the deflated Sharpe ratio falls as trials grow."""

import numpy as np

from scripts import sov3_truth as tr
from scripts import sovereign_everything as ev
from scripts import sovereign_redteam as rt
from scripts import sovereign_v2_book as book

ASSETS = ["QQQ", "SPY", "IBIT"]


def _px(n=400, seed=3, gap=True):
    rng = np.random.default_rng(seed)
    c = {a: list(100 * np.cumprod(1 + rng.normal(0.0004, 0.02, n))) for a in ASSETS}
    o = {a: [v[0]] + [v[i - 1] * (1 + (rng.normal(0, 0.01) if gap else 0.0)) for i in range(1, n)] for a, v in c.items()}
    h = {a: [max(x, y) * 1.01 for x, y in zip(o[a], c[a])] for a in ASSETS}
    lo = {a: [min(x, y) * 0.99 for x, y in zip(o[a], c[a])] for a in ASSETS}
    return {"days": [f"2010-{1 + i // 28:02d}-{1 + i % 28:02d}" if i < 336 else f"2011-{1 + (i - 336) // 28:02d}-"
                     f"{1 + (i - 336) % 28:02d}" for i in range(n)], "c": c, "o": o, "h": h, "l": lo,
            "live": {a: [True] * n for a in ASSETS}}


def _foresight(px, size=0.5):
    C = np.array([px["c"][a] for a in ASSETS]).T
    W = np.zeros_like(C)
    W[:-1] = np.sign(C[1:] / C[:-1] - 1.0) * size
    return W


def test_the_attribution_adds_up_to_the_replay_s_own_account_with_and_without_the_shield():
    px = _px()
    W = np.random.default_rng(1).uniform(-0.6, 0.6, (400, 3))
    for A in (book._no_shield(), ev.extended_module(str(book.PKG), ())):
        att = tr.attribution(A, W, px, ASSETS, 0, 399)
        eq = rt.replay(A, W, px, ASSETS, 0, 399, tr.COST)["rows"][-1]["equity"]
        assert abs(att["final_equity"] / eq - 1.0) < 1e-12
        assert set(att["long_points"]) == set(ASSETS)


def test_the_textbook_momentum_reads_no_future_bar():
    px = _px(seed=5)
    W0 = tr.tsmom_weights(px, ASSETS)
    k = 330
    moved = {**px, "c": {a: v[:k] + [v[k] * 1.4] + v[k + 1:] for a, v in px["c"].items()}}
    W1 = tr.tsmom_weights(moved, ASSETS)
    assert np.array_equal(W0[:k], W1[:k]) and not np.array_equal(W0[k:], W1[k:])
    assert np.all(W0[:252] == 0.0)  # a year of its own data before it holds anything


def test_the_placebo_is_reproducible_and_tells_foresight_from_random_directions():
    px = _px(seed=7)
    W, A = _foresight(px), book._no_shield()
    a, b = tr.placebo(A, W, px, ASSETS, 0, 399, 40), tr.placebo(A, W, px, ASSETS, 0, 399, 40)
    assert a["profits"] == b["profits"]
    profit = rt.replay(A, W, px, ASSETS, 0, 399, tr.COST)["rows"][-1]["equity"] - rt.CAPITAL
    assert profit > max(a["profits"])
    # its first draw is the rule's own sizes with one sign per market for each block of 21 sessions, nothing else
    rng = np.random.default_rng(a["seed"])
    s = np.repeat(rng.choice([-1.0, 1.0], size=(len(W) // tr.BLOCK + 1, W.shape[1])), tr.BLOCK, axis=0)[:len(W)]
    assert a["profits"][0] == rt.replay(A, W * s, px, ASSETS, 0, 399, tr.COST)["rows"][-1]["equity"] - rt.CAPITAL
    assert len(set(a["profits"])) > 1
    assert tr.placebo(A, np.zeros_like(W), px, ASSETS, 0, 399, 5)["profits"] == [0.0] * 5


def test_the_next_open_is_the_close_when_nothing_happens_overnight():
    px = _px(seed=9, gap=False)
    W = np.random.default_rng(2).uniform(-0.5, 0.5, (400, 3))
    r = tr.open_vs_close(W, px, ASSETS, 1, 399)
    assert abs(r["at_the_next_open"] - r["at_the_close"]) < 1e-6
    r_gap = tr.open_vs_close(W, _px(seed=9), ASSETS, 1, 399)
    assert abs(r_gap["at_the_next_open"] - r_gap["at_the_close"]) > 1.0


def test_the_deflated_sharpe_falls_as_trials_grow_and_doubts_a_zero_edge():
    rng = np.random.default_rng(11)
    r = rng.normal(0.0008, 0.01, 3000)
    d = [tr.deflated_sharpe(r, n)["deflated"] for n in (2, 13, 100, 1000)]
    assert d == sorted(d, reverse=True)
    assert tr.deflated_sharpe(rng.normal(0.0, 0.01, 3000), 13)["deflated"] < 0.5


def test_concentration_on_a_known_book():
    rows, eq = [], rt.CAPITAL
    rets = [0.10] + [0.001] * 30 + [-0.02]
    for i, x in enumerate(rets):
        rows.append({"day": f"2019-01-{1 + i:02d}" if i < 28 else f"2020-02-{i - 27:02d}", "start": eq,
                     "equity": eq * (1 + x)})
        eq *= 1 + x
    c = tr.concentration({"rows": rows, "capital": rt.CAPITAL})
    assert c["best_10_days"][0] == "2019-01-01" and len(c["best_10_days"]) == 10
    assert abs(c["profit"] - (eq - rt.CAPITAL)) < 1e-6
    assert c["profit_without_best_10_days"] < c["profit"] and c["profit_without_2020_and_2026"] > c["profit"]
