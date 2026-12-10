"""SOVEREIGN-AEGIS (the owner's handoff of 2026-12-10, research/external/aegis/), on markets built so the answer is
known: the module is the handoff's own code block and the file is as received; it has no look-ahead; equities and
metals are never sold short, oil and TLT may be, and bitcoin only while its 20- and 60-day returns are both below -8%
(within the five-day tranche average); and its caps, its per-market daily risk cap and its 3-sigma guard hold as
written, in both modes."""

import hashlib
import math
import re
from pathlib import Path

import numpy as np
import pytest

from scripts import sovereign_redteam as rt

D = Path(__file__).resolve().parents[2] / "research" / "external" / "aegis"
A = rt.load_package(str(D / "strategies" / "sovereign_aegis.py"))
ASSETS = ["QQQ", "SPY", "IWM", "GLD", "SLV", "USO", "TLT", "IBIT"]
NEVER_SHORT = ["QQQ", "SPY", "IWM", "GLD", "SLV"]
MODES = {"safe": (0.0075, 0.055, {"QQQ": .45, "SPY": .55, "IWM": .45, "GLD": .28, "SLV": .06, "USO": .24, "TLT": .35,
                                  "IBIT": .12}),
         "pro": (0.0090, 0.065, {"QQQ": .52, "SPY": .62, "IWM": .52, "GLD": .32, "SLV": .07, "USO": .28, "TLT": .40,
                                 "IBIT": .14})}


def _market(n=420, seed=11):
    """A rise, then a crash in which bitcoin falls far enough for the crisis short, then a rebound."""
    rng = np.random.default_rng(seed)
    out = {}
    for j, a in enumerate(ASSETS):
        drift = np.r_[np.full(200, 0.0010), np.full(120, -0.0035 if a == "IBIT" else -0.0020), np.full(n - 320, 0.0008)]
        if a in ("USO", "TLT"):
            drift = -drift
        out[a] = list(100 * np.cumprod(1 + drift + rng.normal(0, 0.009 + 0.002 * j, n)))
    return out


def _run(mode, ph, upto=None):
    n = len(ph["SPY"]) if upto is None else upto
    ds = {a: ph[a][:n] for a in ASSETS}
    rets = {a: [0.0] + [ds[a][i] / ds[a][i - 1] - 1.0 for i in range(1, n)] for a in ASSETS}
    eng, st, rows = A.make_sovereign_aegis(mode), {}, []
    for t in range(n):
        w = eng(ds, rets, ASSETS, t, 1.0, st)
        rows.append([w[a] for a in ASSETS])
    return np.array(rows), ds, rets


def _vol(rets, a, t):  # the module's max(5-day, 20-day) estimator, written out again
    def rv(days):
        w = max(2, min(days, t))
        xs = rets[a][t - w + 1: t + 1]
        if len(xs) < 2:
            return 0.015
        mu = sum(xs) / len(xs)
        return math.sqrt(sum((x - mu) ** 2 for x in xs) / max(len(xs) - 1, 1))
    return max(rv(5), rv(20), 0.004)


@pytest.fixture(scope="module")
def runs():
    ph = _market()
    return ph, {m: _run(m, ph) for m in MODES}


def test_the_module_is_the_handoff_s_code_block_and_the_file_is_as_received():
    got = {p.relative_to(D).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
           for p in (D / "AEGIS_HANDOFF.md", D / "strategies" / "sovereign_aegis.py")}
    assert got == {"AEGIS_HANDOFF.md": "335119f3a3229be399e7d779871b81b1d799a1db3764aa70441330d796372214",
                   "strategies/sovereign_aegis.py": "43e243f3d6e8e4404e6667c846104d97c6c342fd6143a63294195b2cc6cb0495"}
    code = re.findall(r"```python\n(.*?)```", (D / "AEGIS_HANDOFF.md").read_text(), re.S)
    assert code == [(D / "strategies" / "sovereign_aegis.py").read_text()]
    assert A.SHORTABLE_SECTORS == {"ENERGY", "BONDS"} and A.SECTORS["IBIT"] == "CRYPTO"


def test_it_has_no_look_ahead(runs):
    ph, full = runs
    for mode in MODES:
        for cut in (70, 260, 380):
            part, _, _ = _run(mode, ph, upto=cut + 1)
            assert np.allclose(part[cut], full[mode][0][cut], atol=1e-12), (mode, cut)


def test_equities_and_metals_are_never_short_and_bitcoin_only_in_a_confirmed_crisis(runs):
    _, full = runs
    for mode, (W, ds, _) in full.items():
        j = ASSETS.index("IBIT")
        for a in NEVER_SHORT:
            assert W[:, ASSETS.index(a)].min() >= 0.0, (mode, a)
        crisis = [t >= 60 and ds["IBIT"][t] / ds["IBIT"][t - 20] - 1 < -0.08 and ds["IBIT"][t] / ds["IBIT"][t - 60] - 1
                  < -0.08 for t in range(len(W))]
        shorts = [t for t in range(len(W)) if W[t, j] < 0]
        assert shorts, f"{mode}: the built crash never set off the crisis short"
        assert all(any(crisis[max(0, t - 4): t + 1]) for t in shorts), mode


def test_the_caps_the_per_market_risk_cap_and_the_3_sigma_guard_hold(runs):
    _, full = runs
    for mode, (risk, guard, caps) in MODES.items():
        W, _, rets = full[mode]
        for t in range(20, len(W)):
            vols = [_vol(rets, a, t) for a in ASSETS]
            for j, a in enumerate(ASSETS):
                assert abs(W[t, j]) <= min(caps[a], risk / vols[j]) + 1e-12, (mode, a, t)
            assert sum(abs(W[t, j]) * vols[j] * 3.0 for j in range(len(ASSETS))) <= guard + 1e-9, (mode, t)
