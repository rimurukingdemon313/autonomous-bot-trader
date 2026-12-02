"""HYDRA-V3 (research/derived/hydra-v3/hydra_v3.py): HYDRA-V2 unchanged plus one cap on each market's daily risk. On
markets built so the answer is known: it imports the owner's HYDRA-V2 file as received and restates its budgets
truly; it has no look-ahead; no market ever takes more than a third of the daily 3-sigma budget, and the cap binds
when one market turns wild; and it only ever shrinks HYDRA-V2's weights, never flips or grows one."""

import hashlib
from pathlib import Path

import numpy as np

from scripts import sovereign_redteam as rt

ROOT = Path(__file__).resolve().parents[2]
V3 = rt.load_package(str(ROOT / "research" / "derived" / "hydra-v3" / "hydra_v3.py"))
ASSETS = ["QQQ", "SPY", "IWM", "GLD", "SLV", "USO", "TLT", "IBIT"]


def _run(factory, ph):
    n = len(ph["SPY"])
    rets = {a: [0.0] + [ph[a][i] / ph[a][i - 1] - 1.0 for i in range(1, n)] for a in ASSETS}
    eng, st, rows = factory(), {}, []
    for t in range(n):
        w = eng(ph, rets, ASSETS, t, 1.0, st)
        rows.append([w[a] for a in ASSETS])
    return np.array(rows), rets


def _market(n=320, seed=4, vol=0.015, drift=0.0004, wild=None):
    rng = np.random.default_rng(seed)
    out = {}
    for a in ASSETS:
        v = 0.06 if a == wild else vol
        out[a] = list(100 * np.cumprod(1 + rng.normal(drift, v, n)))
    return out


def test_it_imports_hydra_v2_as_received_and_restates_its_budgets_truly():
    assert hashlib.sha256(V3.V2_PATH.read_bytes()).hexdigest() == \
        "3ba8f0511db998b486a6144adfa02e21aea57244a414cabbe55fffb8702a7e7f"
    assert "max_corr_3sig = 0.055 if is_safe else 0.065" in V3.V2_PATH.read_text()
    assert V3.BUDGET == {"safe": 0.055, "pro": 0.065} and V3.SHARE == 1.0 / 3.0


def test_no_look_ahead_in_either_mode():
    ph = _market(seed=6)
    k = 230
    moved = {a: v[:k] + [v[k] * 1.5] + v[k + 1:] for a, v in ph.items()}
    for mode in ("safe", "pro"):
        w0, _ = _run(lambda mode=mode: V3.make_hydra_v3(mode), ph)
        w1, _ = _run(lambda mode=mode: V3.make_hydra_v3(mode), moved)
        assert np.array_equal(w0[:k], w1[:k]), mode
        assert not np.array_equal(w0[k:k + 5], w1[k:k + 5]), mode


def test_no_market_takes_more_than_a_third_of_the_budget_and_the_cap_binds_on_a_wild_one():
    for wild in (None, "USO", "IBIT"):
        ph = _market(seed=9, wild=wild)
        for mode in ("safe", "pro"):
            W, rets = _run(lambda mode=mode: V3.make_hydra_v3(mode), ph)
            vols = np.array([[V3.V2._rvol(rets, a, t, 20, 1.0) for a in ASSETS] for t in range(20, len(W))])
            each = np.abs(W[20:]) * vols * 3.0
            assert np.all(each <= V3.BUDGET[mode] / 3.0 + 1e-12), (mode, wild)
            if wild:
                j = ASSETS.index(wild)
                assert np.isclose(each[:, j].max(), V3.BUDGET[mode] / 3.0), (mode, wild)  # it binds


def test_it_only_ever_shrinks_hydra_v2_s_weights():
    for seed, wild in ((4, None), (11, "USO")):
        ph = _market(seed=seed, wild=wild)
        for mode in ("safe", "pro"):
            W3, _ = _run(lambda mode=mode: V3.make_hydra_v3(mode), ph)
            W2, _ = _run(lambda mode=mode: V3.V2.make_hydra_v2(mode), ph)
            assert np.all(np.abs(W3) <= np.abs(W2) + 1e-15) and np.all(W3 * W2 >= 0.0), (mode, seed)
            assert np.array_equal(W3[:20], W2[:20])  # before its volatility window, nothing differs
            if wild:
                assert not np.array_equal(W3, W2)


def test_its_audit_quotes_hydra_v2_s_committed_figures_as_the_reference():
    from scripts import hydra_v3_truth as h3
    ref = h3.reference()
    assert round(ref["HYDRA-V2-SAFE"]["profit"]) == 1_996_927 and ref["HYDRA-V2-SAFE"]["clean_years_on_both"] == 7
    assert round(ref["HYDRA-V2-PRO"]["profit"]) == 3_028_408 and ref["HYDRA-V2-PRO"]["challenges"]["PASS"] == 187
