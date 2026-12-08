"""The owner's handoffs of 2026-12-08 (research/external/top2/ and research/external/apex-one/), on markets built so
the answer is known: the modules are the handoffs' own code blocks and the files are as received; no setting looks
ahead; HYDRA-MAX-ALPHA never sells equities, metals or bitcoin short; the caps and the 3-sigma guards hold as written;
and the 50/50 blend is exactly half of each."""

import hashlib
import math
import re

import numpy as np
import pytest

from scripts import new_rules as nr

ASSETS = ["QQQ", "SPY", "IWM", "GLD", "SLV", "USO", "IBIT"]
RECEIVED = {
    "top2/TOP2_POWERHOUSE_HANDOFF.md": "39c47409b470ace614867c759688dedb55a136302eb7a64c30c41ff392b66947",
    "top2/strategies/hydra_max_alpha.py": "644c3c9d752b2e8b916819696364a491fa839f2e89be71fb60ab2d38de406ce0",
    "top2/strategies/titan_crisis_v2.py": "4474f5ffa22413ead8db4fff74f39925ca1ec9dda6c7ba3e778f3f8fb290cf61",
    "apex-one/APEX_ONE_HANDOFF.md": "ab9a523920bd9bf2904223731c3c7664210359af7feaaf5b19bca672b296c2a4",
    "apex-one/strategies/sovereign_apex_one.py": "f35e48298ff17a4e8b67210add96080fce59b2a9966d42ddb1f64ffab4ecdc6c",
}
# the caps and guards as each module's docstring and body write them
HMA = {"safe": (0.0090, 0.068, {"QQQ": .55, "SPY": .65, "IWM": .50, "GLD": .32, "SLV": .08, "USO": .26, "IBIT": .14}),
       "pro": (0.0110, 0.082, {"QQQ": .60, "SPY": .70, "IWM": .55, "GLD": .35, "SLV": .09, "USO": .30, "IBIT": .18})}
TCV = {"safe": (0.0090, 0.068), "pro": (0.0105, 0.080)}
TCV_CAPS = {"QQQ": .605, "SPY": .715, "IWM": .605, "GLD": .330, "SLV": .132, "USO": .374, "IBIT": .275}
APEX = {"safe": (0.0085, 0.068), "pro": (0.0110, 0.085)}
TAIL = {"QQQ": .55, "SPY": .65, "IWM": .55, "GLD": .30, "SLV": .12, "USO": .34, "IBIT": .25}


def _market(n=420, seed=7):
    """A long rise, then a crash with its own rebound: both regimes, and shorts with the guards' consent."""
    rng = np.random.default_rng(seed)
    drift = np.r_[np.full(n // 2, 0.0012), np.full(n // 4, -0.0030), np.full(n - n // 2 - n // 4, 0.0008)]
    out = {}
    for j, a in enumerate(ASSETS):
        vol = 0.010 + 0.004 * j
        out[a] = list(100 * np.cumprod(1 + drift * (1 if a != "USO" else -1) + rng.normal(0, vol, n)))
    return out


def _run(make, ph, upto=None):
    n = len(ph["SPY"]) if upto is None else upto
    ds = {a: ph[a][:n] for a in ASSETS}
    rets = {a: [0.0] + [ds[a][i] / ds[a][i - 1] - 1.0 for i in range(1, n)] for a in ASSETS}
    eng, st, rows = make(), {}, []
    for t in range(n):
        w = eng(ds, rets, ASSETS, t, 1.0, st)
        rows.append([w[a] for a in ASSETS])
    return np.array(rows), rets


def _rvol(rets, a, t, w=20):
    w = max(2, min(w, t))
    xs = rets[a][t - w + 1: t + 1]
    m = sum(xs) / len(xs)
    return max(math.sqrt(sum((x - m) ** 2 for x in xs) / max(len(xs) - 1, 1)), 0.004)


@pytest.fixture(scope="module")
def runs():
    ph = _market()
    return ph, {k: _run(make, ph) for k, make in nr.factories().items()}


def test_the_modules_are_the_handoffs_code_blocks_and_the_files_are_as_received():
    root = nr.TOP2.parent
    got = {k: hashlib.sha256((root / k).read_bytes()).hexdigest() for k in RECEIVED}
    assert got == RECEIVED
    top = re.findall(r"```python\n(.*?)```", (nr.TOP2 / "TOP2_POWERHOUSE_HANDOFF.md").read_text(), re.S)
    apex = re.findall(r"```python\n(.*?)```", (nr.APEX / "APEX_ONE_HANDOFF.md").read_text(), re.S)
    assert top == [nr.FILES["hydra_max_alpha"].read_text(), nr.FILES["titan_crisis_v2"].read_text()]
    assert apex == [nr.FILES["sovereign_apex_one"].read_text()]
    assert tuple(nr.factories()) == nr.SETTINGS and len(nr.SETTINGS) == 8


def test_no_setting_looks_ahead(runs):
    ph, full = runs
    for k, make in nr.factories().items():
        for cut in (60, 215, 330):
            part, _ = _run(make, ph, upto=cut + 1)
            assert np.allclose(part[cut], full[k][0][cut], atol=1e-12), (k, cut)


def test_every_setting_trades_in_both_regimes(runs):
    _, full = runs
    for k, (W, _) in full.items():
        assert np.abs(W[150:210]).sum() > 0 and np.abs(W[230:310]).sum() > 0, k


def test_hydra_max_alpha_sells_only_oil_short_and_its_caps_and_guard_hold(runs):
    _, full = runs
    for mode, (risk, guard, caps) in HMA.items():
        W, rets = full[f"HYDRA-MAX-ALPHA-{mode.upper()}"]
        for j, a in enumerate(ASSETS):
            if a != "USO":
                assert W[:, j].min() >= 0.0, (mode, a)
            assert np.abs(W[:, j]).max() <= caps[a] + 1e-12, (mode, a)
        for t in range(20, len(W)):
            vols = [_rvol(rets, a, t) for a in ASSETS]
            assert all(abs(W[t, j]) * vols[j] <= risk + 1e-12 for j in range(len(ASSETS))), (mode, t)
            assert sum(abs(W[t, j]) * vols[j] * 3.0 for j in range(len(ASSETS))) <= guard + 1e-9, (mode, t)
        assert W[:, ASSETS.index("USO")].min() < 0.0  # oil was sold short in the crash


def test_titan_crisis_v2_sells_short_in_the_crash_and_its_caps_and_guard_hold(runs):
    _, full = runs
    for mode, (risk, guard) in TCV.items():
        W, rets = full[f"TITAN-CRISIS-V2-{mode.upper()}"]
        assert W[230:310].min() < 0.0, mode
        for t in range(20, len(W)):
            vols = [_rvol(rets, a, t) for a in ASSETS]
            for j, a in enumerate(ASSETS):
                assert abs(W[t, j]) <= min(TCV_CAPS[a], risk / vols[j]) + 1e-12, (mode, a, t)
            assert sum(abs(W[t, j]) * vols[j] * 3.0 for j in range(len(ASSETS))) <= guard + 1e-9, (mode, t)


def test_apex_one_caps_and_guard_hold(runs):
    _, full = runs
    for mode, (risk, guard) in APEX.items():
        W, rets = full[f"SOVEREIGN-APEX-ONE-{mode.upper()}"]
        for t in range(20, len(W)):
            vols = [_rvol(rets, a, t) for a in ASSETS]
            for j, a in enumerate(ASSETS):
                assert abs(W[t, j]) <= min(TAIL[a] * 1.15, risk / vols[j]) + 1e-12, (mode, a, t)
            assert sum(abs(W[t, j]) * vols[j] * 3.0 for j in range(len(ASSETS))) <= guard + 1e-9, (mode, t)


def test_the_blend_is_exactly_half_of_each(runs):
    _, full = runs
    for mode in ("SAFE", "PRO"):
        blend = full[f"COMBO-50/50-{mode}"][0]
        half = 0.5 * full[f"HYDRA-MAX-ALPHA-{mode}"][0] + 0.5 * full[f"TITAN-CRISIS-V2-{mode}"][0]
        assert np.allclose(blend, half, atol=1e-15), mode
