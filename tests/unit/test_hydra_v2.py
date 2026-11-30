"""HYDRA-V2 (the owner's handoff of 2026-11-30, research/external/hydra-v2/), on markets built so the answer is known:
the module is the handoff's own code block; it has no look-ahead; equities, metals and bitcoin are never sold short,
while oil and TLT may be; and its caps and its 3-sigma guard hold in both modes."""

import hashlib
import re
from pathlib import Path

import numpy as np

from scripts import sovereign_redteam as rt

D = Path(__file__).resolve().parents[2] / "research" / "external" / "hydra-v2"
H = rt.load_package(str(D / "hydra_v2.py"))
ASSETS = ["QQQ", "SPY", "IWM", "GLD", "SLV", "USO", "TLT", "IBIT"]
LONG_ONLY = ["QQQ", "SPY", "IWM", "GLD", "SLV", "IBIT"]
CAPS = {"safe": {"QQQ": .45, "SPY": .55, "IWM": .45, "GLD": .28, "SLV": .06, "USO": .24, "TLT": .35, "IBIT": .12},
        "pro": {"QQQ": .50, "SPY": .60, "IWM": .50, "GLD": .30, "SLV": .07, "USO": .28, "TLT": .40, "IBIT": .14}}
GUARD = {"safe": 0.055, "pro": 0.065}


def _weights(mode, ph):
    n = len(ph["SPY"])
    rets = {a: [0.0] + [ph[a][i] / ph[a][i - 1] - 1.0 for i in range(1, n)] for a in ASSETS}
    eng, st, rows = H.make_hydra_v2(mode), {}, []
    for t in range(n):  # one call a day: the engine keeps its tranches and holds in `st`
        w = eng(ph, rets, ASSETS, t, 1.0, st)
        rows.append([w[a] for a in ASSETS])
    return np.array(rows), rets


def _market(n=320, seed=4, vol=0.015, drift=0.0003):
    rng = np.random.default_rng(seed)
    return {a: list(100 * np.cumprod(1 + rng.normal(drift, vol, n))) for a in ASSETS}


def test_the_module_is_the_handoff_s_code_block_and_the_files_are_as_received():
    digest = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in D.iterdir()
              if p.name != "README.md" and p.suffix in (".md", ".py")}
    assert digest == {"HYDRA_V2_HANDOFF.md": "3745a0f601fa138353e32b3a553c7185d9106a1df49c2978d9c0b50c7b2a768a",
                      "hydra_v2.py": "3ba8f0511db998b486a6144adfa02e21aea57244a414cabbe55fffb8702a7e7f"}
    code = re.findall(r"```python\n(.*?)```", (D / "HYDRA_V2_HANDOFF.md").read_text(), re.S)
    assert code == [(D / "hydra_v2.py").read_text()]
    assert H.SECTORS["TLT"] == "BONDS" and H.SHORTABLE_SECTORS == {"ENERGY", "BONDS"}


def test_no_look_ahead_in_either_mode():
    ph = _market(seed=6)
    k = 230
    moved = {a: v[:k] + [v[k] * 1.5] + v[k + 1:] for a, v in ph.items()}
    for mode in ("safe", "pro"):
        w0, _ = _weights(mode, ph)
        w1, _ = _weights(mode, moved)
        assert np.array_equal(w0[:k], w1[:k]), mode
        assert not np.array_equal(w0[k:k + 5], w1[k:k + 5]), mode


def test_only_oil_and_tlt_are_ever_sold_short():
    falling = _market(seed=8, drift=-0.003)  # every market falls: a short is wanted everywhere
    for mode in ("safe", "pro"):
        W, _ = _weights(mode, falling)
        for a in LONG_ONLY:
            assert W[:, ASSETS.index(a)].min() >= 0.0, (mode, a)
        assert W[:, ASSETS.index("USO")].min() < 0.0 and W[:, ASSETS.index("TLT")].min() < 0.0, mode


def test_the_caps_and_the_three_sigma_guard_hold_in_both_modes():
    for seed, vol in ((4, 0.015), (9, 0.035)):
        ph = _market(seed=seed, vol=vol)
        for mode in ("safe", "pro"):
            W, rets = _weights(mode, ph)
            for j, a in enumerate(ASSETS):
                assert np.all(np.abs(W[:, j]) <= CAPS[mode][a] + 1e-12), (mode, a)
            vols = np.array([[H._rvol(rets, a, t, 20, 1.0) for a in ASSETS] for t in range(20, len(W))])
            shock = (np.abs(W[20:]) * vols * 3.0).sum(axis=1)
            assert np.all(shock <= GUARD[mode] + 1e-12), (mode, seed)
            if vol > 0.03:
                assert np.isclose(shock.max(), GUARD[mode]), (mode, seed)  # the guard binds in a wild market
