"""The second edition of the owner's SOVEREIGN package (research/external/sovereign/v2/, 2026-11-28) against the
checklist its handoff gives (section 5, item 2), and the red team's harness for it (scripts/sovereign_v2_redteam.py),
on markets built so the answer is known. Each test states what the package's code does, including the two places
where its handoff says otherwise: the short guards are read on each day's tranche, so a held short outlives them by
up to four days, and SEC-TSMOM-4 has no guard at all."""

from pathlib import Path

import numpy as np

from scripts import sovereign_redteam as rt
from scripts import sovereign_v2_redteam as v2rt

ROOT = Path(__file__).resolve().parents[2] / "research" / "external" / "sovereign"
M2 = rt.load_package(str(ROOT / "v2" / "sovereign_top3_suite.py"))
M1 = rt.load_package(str(ROOT / "sovereign_top3_suite.py"))
ASSETS = list(M2.SECTORS)
MODES = ("eval", "funded")
RULES = [(n, m) for n in M2.STRATEGY_REGISTRY for m in MODES]
EQUITY = [a for a in ASSETS if M2.SECTORS[a] == "EQUITY"]


def _random(n=320, seed=5, drift=0.0003, vol=0.015):
    rng = np.random.default_rng(seed)
    return {a: list(100 * np.cumprod(1 + rng.normal(drift, vol, n))) for a in ASSETS}


def _px(closes: dict) -> dict:
    n = len(next(iter(closes.values())))
    return {"days": [f"d{i:04d}" for i in range(n)], "c": closes, "o": closes, "h": closes, "l": closes,
            "live": {a: [True] * n for a in closes}}


def _falling_equity(n=260):
    """Equity funds fall 0.5% a day in a fixed zig-zag (+1%, -2%); every other fund is flat, so only equity can be
    traded, and only short."""
    steps = [0.01 if i % 2 else -0.02 for i in range(n - 1)]
    fall = list(100 * np.cumprod([1.0] + [1 + s for s in steps]))
    return {a: (fall if a in EQUITY else [100.0] * n) for a in ASSETS}


def test_window_invariance_holds_in_both_editions():
    ph = _random()
    for t in (260, 287, 319):
        h120 = {a: v[t - 119:t + 1] for a, v in ph.items()}
        h252 = {a: v[t - 251:t + 1] for a, v in ph.items()}
        for name, mode in RULES:
            assert M2.get_live_target_weights(name, h120, risk_mode=mode) == \
                M2.get_live_target_weights(name, h252, risk_mode=mode), (name, mode, t)
        for name in M1.STRATEGY_REGISTRY:  # the "fix" was not needed: the first edition's ring is invariant too
            assert M1.get_live_target_weights(name, h120) == M1.get_live_target_weights(name, h252), (name, t)


def test_the_tranche_fix_returns_the_first_edition_s_weights_every_day():
    ph = _random(seed=9)
    n = len(ph["SPY"])
    rets = {a: [0.0] + [ph[a][i] / ph[a][i - 1] - 1.0 for i in range(1, n)] for a in ASSETS}
    pairs = [(lambda: M2.make_titan_fusion(vol_core=0.0175, cap_mult=1.10, eq_short_mode="bear05",
                                           metal_short_mode="guard90", fast_d=15, slow_d=35),
              lambda: M1.STRATEGY_REGISTRY["SOVEREIGN-TITAN-MAX"](risk_mode="funded")),
             (lambda: M2.STRATEGY_REGISTRY["SEC-TSMOM-4"](risk_mode="funded"),
              lambda: M1.STRATEGY_REGISTRY["SEC-TSMOM-4"](risk_mode="funded"))]
    for mk2, mk1 in pairs:
        with v2rt._NoPanic(M2, False):
            e2, e1, s2, s1 = mk2(), mk1(), {}, {}
            for t in range(n):
                w2, w1 = e2(ph, rets, ASSETS, t, 1.0, s2), e1(ph, rets, ASSETS, t, 1.0, s1)
                assert max(abs(w2[a] - w1[a]) for a in ASSETS) < 1e-15, t


def test_no_look_ahead_in_any_rule():
    ph = _random(seed=3)
    k = 220
    moved = {a: v[:k] + [v[k] * 1.5] + v[k + 1:] for a, v in ph.items()}
    for name, mode in RULES:
        w0 = v2rt.weights(M2, name, _px(ph), ASSETS, mode)
        w1 = v2rt.weights(M2, name, _px(moved), ASSETS, mode)
        assert np.array_equal(w0[:k], w1[:k]), (name, mode)
        assert not np.array_equal(w0[k:k + 5], w1[k:k + 5]), (name, mode)  # the check can see a change


def test_every_weight_stays_inside_its_cap_under_steep_trends():
    n = 260
    ph = {a: list(100 * np.cumprod([1.0] + [1.012 if j % 2 else 0.988] * (n - 1))) for j, a in enumerate(ASSETS)}
    for name, mode in RULES:
        W = v2rt.weights(M2, name, _px(ph), ASSETS, mode)
        cm = v2rt.cap_mult(name, mode)
        for j, a in enumerate(ASSETS):
            assert np.all(np.abs(W[:, j]) <= M2.TAIL_CAPS[a] * cm + 1e-12), (name, mode, a)
        caps = np.array([M2.TAIL_CAPS[a] for a in ASSETS])
        assert np.isclose((np.abs(W) / caps).max(), cm), (name, mode)  # the caps bind, at this rule's own multiplier


def test_a_held_short_outlives_the_guard_by_four_days(monkeypatch):
    """The checklist says an equity short is blocked when the 90-day return is at or above -5%. The engines read the
    guard on each day's tranche, and the weight held is the mean of the last five tranches, so a short taken while
    the guard allowed it is still held, smaller, on the four days after the guard closes."""
    K = 200
    monkeypatch.setattr(M2, "_allow_short", lambda ds, a, t, dpb, mode: mode == "none" or t < K)
    px = _px(_falling_equity())
    with v2rt._NoPanic(M2, False):
        for name in ("SOVEREIGN-TITAN-MAX", "TITAN-ULTRA"):
            for mode in MODES:
                W = v2rt.weights(M2, name, px, ASSETS, mode)
                eq = W[:, [ASSETS.index(a) for a in EQUITY]].sum(axis=1)
                # day K is the first the guard refuses; the tranche of day K-1 is still in the mean through K+3
                assert eq[K - 1] < 0 and eq[K] < 0 and eq[K + 3] < 0, (name, mode)
                assert abs(eq[K + 3]) < abs(eq[K]) < abs(eq[K - 1]), (name, mode)
                assert np.all(W[K + 4:] == 0.0), (name, mode)


def test_sec_tsmom_4_has_no_short_guard(monkeypatch):
    monkeypatch.setattr(M2, "_allow_short", lambda ds, a, t, dpb, mode: mode == "none")
    px = _px(_falling_equity())
    with v2rt._NoPanic(M2, False):
        for mode in MODES:
            titan = v2rt.weights(M2, "SOVEREIGN-TITAN-MAX", px, ASSETS, mode)
            sec = v2rt.weights(M2, "SEC-TSMOM-4", px, ASSETS, mode)
            assert np.all(titan[60:] == 0.0), mode            # blocked every day: no short is ever held
            assert (sec[60:] < 0).any(axis=1).all(), mode     # SEC-TSMOM-4 shorts the falling fund regardless


def test_the_guards_read_the_90_day_return():
    ph = {"X": [100.0] * 9 + [100.0 + i for i in range(100)]}
    t = len(ph["X"]) - 1
    up = ph["X"][t] / ph["X"][t - 90] - 1.0
    assert up > 0 and not M2._allow_short(ph, "X", t, 1.0, "guard90") and not M2._allow_short(ph, "X", t, 1.0, "bear05")
    down = {"X": [100.0 - 0.06 * i for i in range(120)]}  # -5.5% over 90 days
    t = 119
    assert M2._allow_short(down, "X", t, 1.0, "guard90") and M2._allow_short(down, "X", t, 1.0, "bear05")
    mild = {"X": [100.0 - 0.03 * i for i in range(120)]}  # -2.7% over 90 days: metals may short, equity may not
    assert M2._allow_short(mild, "X", t, 1.0, "guard90") and not M2._allow_short(mild, "X", t, 1.0, "bear05")


def test_panic_trim_halves_a_short_in_a_fund_that_has_just_crashed_and_nothing_else():
    n = 40
    calm = [100.0 * (1.01 if i % 2 else 0.99) ** (i % 2) for i in range(n)]       # +/-1% a day, flat
    crash = calm[:35] + [calm[34] * (0.97 ** k) for k in range(1, 6)]            # -14% over the last five days
    ds = {"A": crash, "B": calm}
    rets = {a: [0.0] + [v[i] / v[i - 1] - 1.0 for i in range(1, n)] for a, v in ds.items()}
    t = n - 1
    out = M2._apply_panic_trim({"A": -0.2, "B": -0.2}, ds, rets, t)
    assert out == {"A": -0.1, "B": -0.2}
    assert M2._apply_panic_trim({"A": 0.2, "B": 0.0}, ds, rets, t) == {"A": 0.2, "B": 0.0}  # a long is never trimmed
    assert M2._apply_panic_trim({"A": -0.2}, ds, rets, 10) == {"A": -0.2}                # before 20 bars: untouched


def _crash():
    n = 40
    calm = [100.0 * (1.01 if i % 2 else 0.99) ** (i % 2) for i in range(n)]
    crash = calm[:35] + [calm[34] * (0.97 ** k) for k in range(1, 6)]
    ds = {"A": crash}
    return ds, {"A": [0.0] + [crash[i] / crash[i - 1] - 1.0 for i in range(1, n)]}, n - 1


def test_no_panic_switch_turns_it_off_and_restores_it():
    original = M2._apply_panic_trim
    ds, rets, t = _crash()
    assert M2._apply_panic_trim({"A": -0.2}, ds, rets, t) == {"A": -0.1}
    with v2rt._NoPanic(M2, False):
        assert M2._apply_panic_trim({"A": -0.2}, ds, rets, t) == {"A": -0.2}
    assert M2._apply_panic_trim is original
    with v2rt._NoPanic(M2, True):
        assert M2._apply_panic_trim is original
        assert M2._apply_panic_trim({"A": -0.2}, ds, rets, t) == {"A": -0.1}


def test_the_shield_steps():
    s = M2.apply_prop_shield
    assert s({"X": 1.0}, -0.0499)["X"] == 1.0 and s({"X": 1.0}, -0.05)["X"] == 0.5
    assert s({"X": 1.0}, -0.075)["X"] == 0.25 and s({"X": 1.0}, -0.085)["X"] == 0.0
    assert s({"X": 1.0}, 0.0, -0.04)["X"] == 0.0 and s({"X": 1.0}, 0.0, -0.0399)["X"] == 1.0


def _book(rows, cap=200_000.0):
    out, eq = [], cap
    for i, (close, worst) in enumerate(rows):
        start, eq = eq, cap * close
        out.append({"day": f"d{i}", "start": start, "equity": eq, "worst_eq": cap * worst})
    return {"rows": out, "capital": cap}


def test_a_challenge_is_failed_by_a_breach_on_the_way_and_passed_only_on_a_close():
    rising = _book([(1.03, 1.02), (1.06, 1.05), (1.081, 1.07)])
    assert v2rt.challenge(rising) == {"outcome": "PASS", "day": "d2", "days": 3}
    wick = _book([(1.03, 1.02), (1.09, 0.97)])  # the second day reached -5.8% of its start before closing +5.8%
    assert v2rt.challenge(wick)["outcome"] == "FAIL"
    assert v2rt.challenge(wick, extremes=False)["outcome"] == "PASS"
    slow = _book([(0.97, 0.97), (0.94, 0.94), (0.905, 0.905), (0.95, 0.89)])
    assert v2rt.challenge(slow, extremes=False) == {"outcome": "OPEN", "day": None, "days": 4}
    assert v2rt.challenge(slow) == {"outcome": "FAIL", "day": "d3", "days": 4}  # 89% of the start on the extremes
    assert v2rt.challenge(slow, daily=0.04, total=0.085, extremes=False)["outcome"] == "FAIL"
    assert v2rt.tally([v2rt.challenge(rising), v2rt.challenge(wick), v2rt.challenge(slow, extremes=False)]) == \
        {"starts": 3, "PASS": 1, "FAIL": 1, "OPEN": 1, "median_days_to_pass": 3.0}


def test_the_last_year_count_runs_each_start_to_the_end_of_the_window():
    n = 40
    up = list(100 * 1.01 ** np.arange(n))
    ph = {a: (up if a == "SPY" else [100.0] * n) for a in ASSETS}
    px = _px(ph)
    W = np.zeros((n, len(ASSETS)))
    W[:, ASSETS.index("SPY")] = 0.5
    out = v2rt.v4_last_year(M2, {("R", "funded"): W}, px, ASSETS, 0, n - 1, n_starts=10)["R (funded)"]
    # half the account in a fund that rises 1% a day: +0.5% a day, less the entry cost on the first day only
    eq, d = 1.0 + 0.005 - 0.5 * 8e-4, 1
    while eq < 1.08:
        eq, d = eq * 1.005, d + 1
    assert d == 16
    assert out["close"] == {"starts": 10, "PASS": 10, "FAIL": 0, "OPEN": 0, "median_days_to_pass": float(d)}
    assert out["firm_on_extremes"]["PASS"] == 10


def test_the_module_is_the_master_handoff_s_code_block_and_the_files_are_as_received():
    import hashlib
    import re
    d = ROOT / "v2"
    digest = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in d.iterdir() if p.suffix in (".md", ".py")
              and p.name != "README.md"}
    assert digest == {"MASTER_HANDOFF.md": "55ccafacd2d11c59d25dd353fe6c10ed7cc614e3aa11e2a75be64ae610f612ff",
                      "HANDOFF_SPEC.md": "f2fc4117396a6067052ce83dc407b93d7ab3c1d2a428bc686d7b9c58e08b2f25",
                      "sovereign_top3_suite.py": "ad73433e6e210b769f6394eda1110a3b3df945b24fb17d8241e4255c3194ca63"}
    code = re.findall(r"```python\n(.*?)```", (d / "MASTER_HANDOFF.md").read_text(), re.S)
    assert code == [(d / "sovereign_top3_suite.py").read_text()]


def test_the_two_handoff_files_code_behaves_the_same(tmp_path):
    import re
    other = re.findall(r"```python\n(.*?)```", (ROOT / "v2" / "HANDOFF_SPEC.md").read_text(), re.S)
    assert len(other) == 1
    (tmp_path / "spec_code.py").write_text(other[0])
    MS = rt.load_package(str(tmp_path / "spec_code.py"))
    assert not hasattr(MS, "DEFAULT_MT5_SYMBOL_MAP") and hasattr(M2, "DEFAULT_MT5_SYMBOL_MAP")
    ph = _random(seed=13)
    for t in (150, 319):
        h = {a: v[:t + 1] for a, v in ph.items()}
        for name, mode in RULES:
            assert MS.get_live_target_weights(name, h, risk_mode=mode) == \
                M2.get_live_target_weights(name, h, risk_mode=mode), (name, mode, t)


def test_the_guard_count_reads_each_sector_s_own_bar():
    n = 120
    mild = list(100.0 - 0.03 * np.arange(n))  # -2.7% over 90 days: below metals' bar of 0%, above equity's of -5%
    ph = {a: (mild if a in ("SPY", "GLD") else [100.0] * n) for a in ASSETS}
    W = np.zeros((n, len(ASSETS)))
    W[100:, ASSETS.index("SPY")] = -0.1
    W[100:, ASSETS.index("GLD")] = -0.1
    out = v2rt.guards_on_held_weights(M2, W, _px(ph), ASSETS, 0)
    assert out["SPY"] == {"short_days": 20, "short_while_guard_says_no": 20, "first": "d0100"}
    assert out["GLD"] == {"short_days": 20, "short_while_guard_says_no": 0, "first": None}
    assert "USO" not in out and "IBIT" not in out
