"""HYDRA-3-ENGINE (the owner's handoff of 2026-11-30, research/external/hydra/) and the audit that replays it
(scripts/hydra_yearly.py), on markets built so the answer is known: the module is the handoff's own code block, it
has no look-ahead, its caps and its 3-sigma guard hold in both modes, it carries no PanicTrim and no shield although
its text names the first, and the audit counts a prop firm's two rules on the closes and on the day's extremes apart."""

import hashlib
import re
from pathlib import Path

import numpy as np

from scripts import hydra_yearly as hy
from scripts import sovereign_redteam as rt

D = Path(__file__).resolve().parents[2] / "research" / "external" / "hydra"
H = rt.load_package(str(D / "hydra_3_engine.py"))
V2 = rt.load_package(str(hy.V2))
ASSETS = ["QQQ", "SPY", "IWM", "GLD", "SLV", "USO", "IBIT"]
CAPS = {"pro": {"SLV": 0.08, "IBIT": 0.18}, "strict": {"SLV": 0.07, "IBIT": 0.14}}
BASE = {"QQQ": 0.50, "SPY": 0.60, "IWM": 0.50, "GLD": 0.30, "USO": 0.30}


def _px(closes: dict) -> dict:
    n = len(next(iter(closes.values())))
    return {"days": [f"d{i:04d}" for i in range(n)], "c": closes, "o": closes, "h": closes, "l": closes,
            "live": {a: [True] * n for a in closes}}


def _weights(mode, ph):
    n = len(ph["SPY"])
    rets = {a: [0.0] + [ph[a][i] / ph[a][i - 1] - 1.0 for i in range(1, n)] for a in ASSETS}
    eng, st = H.make_hydra_3_engine(mode), {}
    rows = []
    for t in range(n):  # one call a day: the engine keeps its tranches and holds in `st`
        w = eng(ph, rets, ASSETS, t, 1.0, st)
        rows.append([w[a] for a in ASSETS])
    return np.array(rows), rets


def _random(n=320, seed=4, vol=0.015):
    rng = np.random.default_rng(seed)
    return {a: list(100 * np.cumprod(1 + rng.normal(0.0003, vol, n))) for a in ASSETS}


def test_the_module_is_the_handoff_s_code_block_and_the_files_are_as_received():
    digest = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in D.iterdir() if p.name != "README.md"
              and p.suffix in (".md", ".py")}
    assert digest == {"HYDRA_3_ENGINE_SPEC.md": "a080403ff7b8bb4af342b19fcbd4ed5561cf1995654a3a83e2dc8438c67d2c0c",
                      "hydra_3_engine.py": "2022033ebbc387ec4cdf0e4612c8e05b5565586f9c9d6e08c264604e8fe402ce"}
    code = re.findall(r"```python\n(.*?)```", (D / "HYDRA_3_ENGINE_SPEC.md").read_text(), re.S)
    assert code == [(D / "hydra_3_engine.py").read_text()]


def test_its_text_names_panictrim_but_its_code_has_none_and_no_shield():
    assert "PanicTrim" in (D / "HYDRA_3_ENGINE_SPEC.md").read_text()
    for name in ("_apply_panic_trim", "apply_prop_shield", "STRATEGY_REGISTRY", "get_live_target_weights"):
        assert not hasattr(H, name), name


def test_no_look_ahead_in_either_mode():
    ph = _random(seed=6)
    k = 230
    moved = {a: v[:k] + [v[k] * 1.5] + v[k + 1:] for a, v in ph.items()}
    for mode in ("pro", "strict"):
        w0, _ = _weights(mode, ph)
        w1, _ = _weights(mode, moved)
        assert np.array_equal(w0[:k], w1[:k]), mode
        assert not np.array_equal(w0[k:k + 5], w1[k:k + 5]), mode


def test_the_caps_and_the_three_sigma_guard_hold_in_both_modes():
    for seed, vol in ((4, 0.015), (9, 0.035)):
        ph = _random(seed=seed, vol=vol)
        for mode in ("pro", "strict"):
            W, rets = _weights(mode, ph)
            caps = {**BASE, **CAPS[mode]}
            for j, a in enumerate(ASSETS):
                assert np.all(np.abs(W[:, j]) <= caps[a] + 1e-12), (mode, a)
            ceiling = 0.070 if mode == "strict" else 0.075
            # the guard reads 20 days of returns: from day 20 on, as the engine does
            vols = np.array([[H._rvol(rets, a, t, 20, 1.0) for a in ASSETS] for t in range(20, len(W))])
            shock = (np.abs(W[20:]) * vols * 3.0).sum(axis=1)
            assert np.all(shock <= ceiling + 1e-12), (mode, seed)
            if vol > 0.03:
                assert np.isclose(shock.max(), ceiling), (mode, seed)  # the guard binds in a wild market


def test_the_audit_reads_the_firm_s_rules_on_the_closes_and_on_the_extremes_apart():
    cap = 200_000.0
    rows = [{"day": "d1", "start": cap, "equity": cap * 0.99, "worst_eq": cap * 0.94},     # -6% at the worst only
            {"day": "d2", "start": cap * 0.99, "equity": cap * 0.98, "worst_eq": cap * 0.975},
            {"day": "d3", "start": cap * 0.98, "equity": cap * 0.92, "worst_eq": cap * 0.89}]  # -6.1% at the close
    b = hy.breaches({"rows": rows, "capital": cap})
    assert b["closes"] == {"daily_5pct_days": 1, "total_10pct_days": 0, "first": "d3", "clean": False}
    assert b["extremes"] == {"daily_5pct_days": 2, "total_10pct_days": 1, "first": "d1", "clean": False}
    calm = [{"day": "d1", "start": cap, "equity": cap * 1.01, "worst_eq": cap * 0.97}]
    assert hy.breaches({"rows": calm, "capital": cap})["extremes"]["clean"]


def test_the_two_accounts_hydra_is_replayed_in():
    w = {"QQQ": 0.4, "USO": -0.2}
    assert hy.shield_of(V2, False).apply_prop_shield(w, current_drawdown=-0.07) == w
    assert hy.shield_of(V2, True).apply_prop_shield(w, current_drawdown=-0.06) == {"QQQ": 0.2, "USO": -0.1}


def test_totals_count_a_year_clean_only_when_both_readings_are():
    def year(cl, ex, p=1.0):
        return {"8bp": {"profit": p}, "16bp": {"profit": p / 2},
                "breaches_8bp": {"closes": {"clean": cl}, "extremes": {"clean": ex}}}
    rows = {"2021": year(True, True), "2022": year(True, False, -3.0), "2023": year(False, False), "2026": year(True, True)}
    t = hy.totals(rows)
    assert (t["clean_years_on_closes"], t["clean_years_on_extremes"], t["clean_years_on_both"]) == (3, 2, 2)
    assert t["sum_8bp"] == 0.0 and t["sum_2022_2025_8bp"] == -2.0 and t["n_years"] == 4


def test_the_claim_check_reads_the_handoff_s_own_five_periods_and_figures():
    import datetime as dt
    day, days = dt.date(2007, 6, 1), []
    while day <= dt.date(2026, 11, 20):
        if day.weekday() < 5:
            days.append(day.isoformat())
        day += dt.timedelta(days=1)
    assert set(hy.SPEC_REGIMES_PRO) == set(rt.regimes(days))
    spec = (D / "HYDRA_3_ENGINE_SPEC.md").read_text()
    for p, v in hy.SPEC_REGIMES_PRO.items():
        assert f"`{p[2:4]}-{p[7:9]}: +${v:,}`" in spec, p  # as printed in its section 1, e.g. `08-13: +$53,787`
