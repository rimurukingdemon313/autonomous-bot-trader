"""Red team of the owner's SOVEREIGN package, second edition (2026-11-28, research/external/sovereign/v2/,
docs/SOVEREIGN.md). Research only: nothing here trades, sizes an order or reaches a broker.

    python3 -B scripts/sovereign_v2_redteam.py <v2 package.py> <v1 package.py> <history_dir> <out.json>

The accounting is scripts/sovereign_redteam.py's, imported and unchanged: one row a trading day on adjusted closes;
the weights decided at day t's close earn day t+1; 8 bps (and 16) for each unit of weight traded; no financing; IBIT
admitted from 2024-11-01 (the first edition's own date; the second names none); the package's own shield with the
drawdown known at the close; a prop firm's two rules (5% of the day's starting equity, 10% of the starting balance)
counted on the day's adverse extremes. Every weight is the package's own engine, imported from the file the owner
sent. What this file adds:

V0  the handoff's checklist (its section 5, item 2) on built markets and on the real path: window invariance (120
    against 252 bars), zero look-ahead, the caps, the short guards on the weights the rules hold, the shield;
V1  the weights each rule holds after 2026-11-27 against the ones the handoff prints for 2026-11-30;
V2  the five regimes of its table, each from $200,000, at 8 and 16 bps and with a day's delay;
V3  one account from 2008-01-04 to 2026-11-20, continuous, with and without the live layer; every year;
V4  the handoff's 187 challenge starts on the last 252 days: +8% before a breach, on closes and on adverse extremes;
V5  a challenge (two years at most) and a funded year from every 21st day since 2008;
V6  what the edition changed: its tranche "fix" against the first edition's ring, and PanicTrim on and off;
V7  the week after the handoff's last bar (2026-11-23 to 2026-11-27) against the losses it reports.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sovereign_redteam as rt  # noqa: E402

LABEL = "RED TEAM, RESEARCH ONLY: a replay of the owner's own code (second edition) on real daily bars; it validates nothing"
LAST = "2026-11-20"          # the last bar of the handoff's tables
WEEK_END = "2026-11-27"      # the last close of its "live week"
MODES = ("eval", "funded")
TARGET, CH_DAILY, CH_TOTAL = 0.08, 0.05, 0.10   # a challenge's phase 1, as the handoff states it
STRICT_DAILY, STRICT_TOTAL = 0.04, 0.085          # its "strict intraday-wick buffer"

# The handoff's own figures, base 8 bps, $200,000 a period (its sections 3.1 and 3.2 in both files)
SPEC_REGIMES = {
    ("SOVEREIGN-TITAN-MAX", "funded"): {"2008-2013": 75369, "2014-2019": 31271, "2020-2024": 117417,
                                        "2024-2025": 7996, "2025-2026": 82238},
    ("TITAN-ULTRA", "funded"): {"2008-2013": 77982, "2014-2019": 31503, "2020-2024": 105229, "2024-2025": 6425,
                                "2025-2026": 97384},
    ("SEC-TSMOM-4", "funded"): {"2008-2013": 34544, "2014-2019": -13702, "2020-2024": 96900, "2024-2025": 12836,
                                "2025-2026": 46590},
}
SPEC_2025_26 = {("SOVEREIGN-TITAN-MAX", "eval"): 65504, ("SOVEREIGN-TITAN-MAX", "funded"): 82238,
                ("TITAN-ULTRA", "eval"): 76664, ("TITAN-ULTRA", "funded"): 97384, ("SEC-TSMOM-4", "funded"): 46590,
                ("SOVEREIGN-TITAN-MAX", "funded, with PanicTrim"): 79310}
SPEC_19Y_SUM = {("SOVEREIGN-TITAN-MAX", "funded"): 314291, ("SOVEREIGN-TITAN-MAX", "funded, with PanicTrim"): 298896,
                ("TITAN-ULTRA", "funded"): 318525, ("SEC-TSMOM-4", "funded"): 177168,
                ("SOVEREIGN-TITAN-MAX", "eval"): 268354, ("TITAN-ULTRA", "eval"): 250696}
SPEC_187 = {("SOVEREIGN-TITAN-MAX", "eval"): {"close": 0, "strict": 1, "median_days": 26},
            ("SOVEREIGN-TITAN-MAX", "funded"): {"close": 0, "strict": 24, "median_days": 22},
            ("TITAN-ULTRA", "eval"): {"close": 0, "strict": 13, "median_days": 29},
            ("TITAN-ULTRA", "funded"): {"close": 0, "strict": 23, "median_days": 26},
            ("SEC-TSMOM-4", "funded"): {"close": 0, "strict": 2, "median_days": 40}}
SPEC_WEEK = {("SOVEREIGN-TITAN-MAX", "eval"): -5861, ("SEC-TSMOM-4", "funded"): -6497,
             ("SOVEREIGN-TITAN-MAX", "funded"): -7265, ("TITAN-ULTRA", "funded"): -8325}
SPEC_WEIGHTS = {  # "Updated Target Weights Entering Monday 2026-11-30 (Post-Friday 2026-11-27 Closes)"
    ("SOVEREIGN-TITAN-MAX", "eval"): {"QQQ": -0.1683, "SLV": -0.108, "USO": -0.2013, "IBIT": -0.225},
    ("SOVEREIGN-TITAN-MAX", "funded"): {"QQQ": -0.2104, "SLV": -0.132, "USO": -0.2516, "IBIT": -0.275},
    ("TITAN-ULTRA", "funded"): {"QQQ": -0.1577, "SPY": -0.0964, "IWM": -0.0809, "SLV": -0.132, "USO": -0.2582,
                                "IBIT": -0.275},
    ("SEC-TSMOM-4", "funded"): {"QQQ": -0.1952, "SPY": -0.0686, "SLV": -0.114, "USO": -0.2266, "IBIT": -0.2371},
}


def cap_mult(name: str, mode: str) -> float:
    """The cap multiplier each rule's registry entry passes (the handoff's section 4)."""
    if name == "SEC-TSMOM-4":
        return 0.90 if mode == "eval" else 0.95
    return 0.90 if mode == "eval" else 1.10


def key(name: str, mode: str) -> str:
    return f"{name} ({mode})"


class _NoPanic:
    """Within the block, the module's PanicTrim returns the weights it is given (the engines look the name up in
    the module at each call, so this switches it off without touching any other line)."""

    def __init__(self, M, on: bool):
        self.M, self.on = M, on

    def __enter__(self):
        self.saved = self.M._apply_panic_trim
        if not self.on:
            self.M._apply_panic_trim = lambda weights, *a, **k: weights
        return self

    def __exit__(self, *exc):
        self.M._apply_panic_trim = self.saved
        return False


def weights(M, name: str, px: dict, assets: list[str], mode: str, panic: bool = True) -> np.ndarray:
    """The package's engine for `name` in `mode`, day by day: row t is what it returns at day t's close."""
    with _NoPanic(M, panic):
        return rt.raw_weights(M, name, px, assets, risk_mode=mode)


# ── V0: the checklist ───────────────────────────────────────────────

def built_market(assets: list[str], n: int = 320, seed: int = 7) -> dict:
    rng = np.random.default_rng(seed)
    return {"days": [str(i) for i in range(n)],
            "c": {a: list(100 * np.cumprod(1 + rng.normal(0.0002, 0.015, n))) for a in assets}}


def window_invariance(M, px: dict, assets: list[str], ends: list[int]) -> dict:
    """get_live_target_weights on the last 120 bars against the last 252, at each end day, as the handoff asks."""
    out = {}
    for name in M.STRATEGY_REGISTRY:
        for mode in MODES:
            worst, unequal = 0.0, 0
            for t in ends:
                h120 = {a: list(px["c"][a][t - 119:t + 1]) for a in assets}
                h252 = {a: list(px["c"][a][t - 251:t + 1]) for a in assets}
                a1 = M.get_live_target_weights(name, h120, risk_mode=mode)
                a2 = M.get_live_target_weights(name, h252, risk_mode=mode)
                d = max(abs(a1[a] - a2[a]) for a in assets)
                worst = max(worst, d)
                unequal += d > 0.0
            out[key(name, mode)] = {"end_days": len(ends), "unequal": unequal, "largest_difference": worst}
    return out


def guards_on_held_weights(M, W: np.ndarray, px: dict, assets: list[str], i_start: int) -> dict:
    """Days on which a rule HOLDS a short in an equity fund while its 90-day return is at or above -5%, or in a metal
    while it is at or above 0%: the handoff's checklist says the guard blocks these."""
    C = px["c"]
    out = {}
    for j, a in enumerate(assets):
        sec = M.SECTORS[a]
        if sec not in ("EQUITY", "METALS"):
            continue
        bar = -0.05 if sec == "EQUITY" else 0.0
        held = [t for t in range(max(90, i_start), len(W)) if W[t, j] < -1e-9]
        bad = [t for t in held if C[a][t] / C[a][t - 90] - 1.0 >= bar]
        out[a] = {"short_days": len(held), "short_while_guard_says_no": len(bad),
                  "first": px["days"][bad[0]] if bad else None}
    return out


def v0_checklist(M, W_by: dict, px: dict, assets: list[str], i_start: int) -> dict:
    out = {}
    mk = built_market(assets)
    n, k = len(mk["days"]), 220
    moved = {"days": mk["days"], "c": {a: v[:k] + [v[k] * 1.5] + v[k + 1:] for a, v in mk["c"].items()}}
    leaks = {}
    for name in M.STRATEGY_REGISTRY:
        for mode in MODES:
            w0, w1 = weights(M, name, mk, assets, mode), weights(M, name, moved, assets, mode)
            leaks[key(name, mode)] = {"days_before_k_changed": int(np.any(w0[:k] != w1[:k], axis=1).sum()),
                                      "day_k_changed": bool(np.any(w0[k] != w1[k]))}
    out["look_ahead_built"] = leaks
    out["window_invariance_built"] = window_invariance(M, mk, assets, list(range(260, n, 10)))
    real_ends = [t for t in range(max(i_start, 260), len(px["days"]), 63)]
    out["window_invariance_real"] = window_invariance(M, px, assets, real_ends)
    rows = {}
    for (name, mode), W in W_by.items():
        cm = cap_mult(name, mode)
        over = int(sum(abs(W[t, j]) > M.TAIL_CAPS[a] * cm + 1e-9 for t in range(len(W)) for j, a in enumerate(assets)))
        rows[key(name, mode)] = {"weights_over_their_cap": over,
                                 "guards_on_held_weights": guards_on_held_weights(M, W, px, assets, i_start)}
    out["real_path"] = rows
    s = (M.apply_prop_shield({"X": 1.0}, -0.05)["X"], M.apply_prop_shield({"X": 1.0}, -0.075)["X"],
         M.apply_prop_shield({"X": 1.0}, 0.0, -0.04)["X"], M.apply_prop_shield({"X": 1.0}, -0.085)["X"])
    out["shield_steps"] = {"at -5%": s[0], "at -7.5%": s[1], "intraday -4%": s[2], "at -8.5%": s[3]}
    return out


# ── V4/V5: a challenge ──────────────────────────────────────────────

def challenge(book: dict, target: float = TARGET, daily: float = CH_DAILY, total: float = CH_TOTAL,
              extremes: bool = True) -> dict:
    """Phase 1 of a challenge on one account's daily book: PASS on the first close at or above +target, FAIL on the
    first day that breaks a rule before it, OPEN if neither happens. On extremes, a day's rule is read on its adverse
    extremes (the day's worst equity), else on its close. A breach and a pass on the same day count as a breach: the
    worst of the day comes before its close."""
    cap = book["capital"]
    for n, r in enumerate(book["rows"], start=1):
        low = r["worst_eq"] if extremes else r["equity"]
        if low - r["start"] <= -daily * r["start"] or low <= (1.0 - total) * cap:
            return {"outcome": "FAIL", "day": r["day"], "days": n}
        if r["equity"] >= (1.0 + target) * cap:
            return {"outcome": "PASS", "day": r["day"], "days": n}
    return {"outcome": "OPEN", "day": None, "days": len(book["rows"])}


def tally(results: list[dict]) -> dict:
    pas = [r["days"] for r in results if r["outcome"] == "PASS"]
    return {"starts": len(results), "PASS": len(pas), "FAIL": sum(r["outcome"] == "FAIL" for r in results),
            "OPEN": sum(r["outcome"] == "OPEN" for r in results),
            "median_days_to_pass": float(np.median(pas)) if pas else None}


def v4_last_year(M, W_by: dict, px: dict, assets: list[str], i0: int, i1: int, n_starts: int = 187) -> dict:
    """The handoff's test as it describes it: 187 start dates on the last 252 bars, each run to the end of those bars.
    Three readings: its own (the firm's -5%/-10% on closes), its strict buffer (-4%/-8.5% on closes), and the firm's
    rules on the day's adverse extremes."""
    out = {}
    for (name, mode), W in W_by.items():
        res = {"close": [], "strict_on_closes": [], "firm_on_extremes": []}
        for s in range(i0, i0 + n_starts):
            book = rt.replay(M, W, px, assets, s, i1, rt.COSTS_BP[0])
            res["close"].append(challenge(book, extremes=False))
            res["strict_on_closes"].append(challenge(book, daily=STRICT_DAILY, total=STRICT_TOTAL, extremes=False))
            res["firm_on_extremes"].append(challenge(book, extremes=True))
        out[key(name, mode)] = {k: tally(v) for k, v in res.items()}
        out[key(name, mode)]["spec"] = SPEC_187.get((name, mode))
    return out


def v5_every_start(M, W_by: dict, px: dict, assets: list[str], i0: int, i1: int, step: int = 21,
                   horizon: int = 504) -> dict:
    """From every 21st day since 2008: phase 1 with up to two years to pass (a challenge still open after 504 days is
    OPEN), and a funded year (the firm's rules within 252 days, as rt.prop counts them)."""
    out = {}
    for (name, mode), W in W_by.items():
        starts = list(range(i0, i1 - 252, step))
        ch = [challenge(rt.replay(M, W, px, assets, s, min(s + horizon, i1), rt.COSTS_BP[0])) for s in starts]
        fy = [bool(rt.prop(rt.replay(M, W, px, assets, s, s + 252, rt.COSTS_BP[0]))["first_failure"]) for s in starts]
        out[key(name, mode)] = {"challenge_on_extremes": tally(ch),
                                "funded_year": {"starts": len(starts), "failed_within_a_year": int(sum(fy)),
                                                "share": float(np.mean(fy))}}
    return out


# ── V6: what the edition changed ────────────────────────────────────

def v6_changes(M2, M1, px: dict, assets: list[str], i0: int, i1: int) -> dict:
    out = {}
    # the tranche: v2's engine with v1's parameters and PanicTrim off, against v1's own rule, every day
    pairs = {"SOVEREIGN-TITAN-MAX (funded)": (lambda: M2.make_titan_fusion(vol_core=0.0175, cap_mult=1.10,
                                                                            eq_short_mode="bear05",
                                                                            metal_short_mode="guard90",
                                                                            fast_d=15, slow_d=35),
                                              lambda: M1.STRATEGY_REGISTRY["SOVEREIGN-TITAN-MAX"](risk_mode="funded")),
             "SEC-TSMOM-4 (funded)": (lambda: M2.STRATEGY_REGISTRY["SEC-TSMOM-4"](risk_mode="funded"),
                                      lambda: M1.STRATEGY_REGISTRY["SEC-TSMOM-4"](risk_mode="funded"))}
    ds = {a: px["c"][a] for a in assets}
    n = len(px["days"])
    rets = {a: [0.0] + [ds[a][i] / ds[a][i - 1] - 1.0 for i in range(1, n)] for a in assets}
    tranche = {}
    for label, (mk2, mk1) in pairs.items():
        with _NoPanic(M2, False):
            e2, e1, s2, s1 = mk2(), mk1(), {}, {}
            worst = 0.0
            for t in range(n):
                w2, w1 = e2(ds, rets, assets, t, 1.0, s2), e1(ds, rets, assets, t, 1.0, s1)
                worst = max(worst, max(abs(w2[a] - w1[a]) for a in assets))
        tranche[label] = {"days": n, "largest_weight_difference": worst}
    out["tranche_fix_against_v1"] = tranche
    pt = {}
    for name in ("SOVEREIGN-TITAN-MAX", "TITAN-ULTRA"):
        for mode in MODES:
            Won, Woff = weights(M2, name, px, assets, mode, True), weights(M2, name, px, assets, mode, False)
            trimmed = int(np.any(np.abs(Won - Woff) > 1e-12, axis=1)[i0:i1].sum())
            pt[key(name, mode)] = {"days_it_changed_a_weight": trimmed,
                                   **{lab: {k: v for k, v in rt.summary(rt.replay(M2, W, px, assets, i0, i1,
                                                                               rt.COSTS_BP[0])).items()
                                            if k in ("profit", "t", "max_dd_intraday", "worst_day",
                                                     "daily_loss_5pct_days", "first_failure")}
                                      for lab, W in (("with PanicTrim", Won), ("without", Woff))}}
    out["panic_trim_2008_to_2026_11_20"] = pt
    return out


# ── the run ─────────────────────────────────────────────────────────

def run(pkg2: str, pkg1: str, hist: Path) -> dict:
    M2, M1 = rt.load_package(pkg2), rt.load_package(pkg1)
    assets = list(M2.SECTORS)
    raw = rt.load_history(hist, assets)
    px = rt.panel(raw, assets, last=LAST)
    days = px["days"]
    man = json.loads((hist / "manifest.json").read_text())
    R = {"label": LABEL, "package": pkg2, "first_edition": pkg1,
         "data": {s: {k: man["series"][s][k] for k in ("rows", "first", "last", "sha256")} for s in assets},
         "days": len(days), "first": days[0], "last": days[-1], "ibit_admitted": rt.IBIT_FROM, "tests": {}}
    i_start = next(i for i, d in enumerate(days) if d >= rt.START)
    rules = [(n, m) for n in M2.STRATEGY_REGISTRY for m in MODES]
    W_by = {(n, m): weights(M2, n, px, assets, m) for n, m in rules}
    R["tests"]["V0"] = v0_checklist(M2, W_by, px, assets, i_start)
    reg = rt.regimes(days)
    v2 = {}
    for (name, mode), W in W_by.items():
        v2[key(name, mode)] = {}
        for p, (a, b) in reg.items():
            v2[key(name, mode)][p] = {"spec_profit_8bp": SPEC_REGIMES.get((name, mode), {}).get(p),
                                      **{f"{int(c)}bp": rt.summary(rt.replay(M2, W, px, assets, a, b, c))
                                         for c in rt.COSTS_BP},
                                      "delay_1_day_8bp": rt.summary(rt.replay(M2, W, px, assets, a, b,
                                                                              rt.COSTS_BP[0], delay=1))}
        v2[key(name, mode)]["sum_of_the_five_8bp"] = sum(v2[key(name, mode)][p]["8bp"]["profit"] for p in reg)
        v2[key(name, mode)]["spec_sum_of_the_five"] = SPEC_19Y_SUM.get((name, mode))
        v2[key(name, mode)]["spec_2025_2026"] = SPEC_2025_26.get((name, mode))
    R["tests"]["V2"] = v2
    i0, i1 = reg["2008-2013"][0], reg["2025-2026"][1]
    v3 = {}
    for (name, mode), W in W_by.items():
        base = rt.replay(M2, W, px, assets, i0, i1, rt.COSTS_BP[0])
        eq = np.array([base["capital"]] + [r["equity"] for r in base["rows"]])
        dd = (eq / np.maximum.accumulate(eq) - 1.0)[:-1]
        v3[key(name, mode)] = {"8bp": rt.summary(base),
                               "16bp": rt.summary(rt.replay(M2, W, px, assets, i0, i1, rt.COSTS_BP[1])),
                               "8bp_with_live_layer": rt.summary(rt.replay(M2, W, px, assets, i0, i1, rt.COSTS_BP[0],
                                                                           live_layer=True)),
                               "days_at_half_size_or_less": float(np.mean(dd <= -0.05)),
                               "years_8bp": rt.by_year(base)}
    R["tests"]["V3"] = v3
    R["tests"]["V4"] = v4_last_year(M2, W_by, px, assets, reg["2025-2026"][0], reg["2025-2026"][1])
    R["tests"]["V5"] = v5_every_start(M2, W_by, px, assets, i0, i1)
    R["tests"]["V6"] = v6_changes(M2, M1, px, assets, i0, i1)
    # V1 and V7 need the closes to 2026-11-27
    pxw = rt.panel(raw, assets, last=WEEK_END)
    if pxw["days"][-1] == WEEK_END:
        dw = pxw["days"]
        j0 = dw.index(LAST)
        v1, v7 = {}, {}
        for name, mode in rules:
            W = weights(M2, name, pxw, assets, mode)
            v1[key(name, mode)] = {"replay": {a: round(float(W[-1, j]), 4) for j, a in enumerate(assets)},
                                   "spec": SPEC_WEIGHTS.get((name, mode)), "last_day": dw[-1]}
            book = rt.replay(M2, W, pxw, assets, j0, len(dw) - 1, rt.COSTS_BP[0])
            # held from before: the account already holds day j0's target, so it pays only the week's changes
            v7[key(name, mode)] = {"profit_fresh": book["rows"][-1]["equity"] - rt.CAPITAL,
                                   "profit_already_holding": _replay_held(M2, W, pxw, assets, j0, len(dw) - 1),
                                   "days": [r["day"] for r in book["rows"]],
                                   "daily_returns_fresh": [round(r["ret"], 6) for r in book["rows"]],
                                   "spec_profit": SPEC_WEEK.get((name, mode))}
        R["tests"]["V1"] = v1
        R["tests"]["V7"] = v7
    else:
        R["tests"]["V1"] = R["tests"]["V7"] = f"not run: the data end on {pxw['days'][-1]}, before {WEEK_END}"
    return R


def _replay_held(M, W: np.ndarray, px: dict, assets: list[str], i0: int, i1: int) -> float:
    """The week's profit for an account that already holds the target set at day i0's close (no entry cost)."""
    C = np.array([px["c"][a] for a in assets], dtype=float).T
    eq = rt.CAPITAL
    w_prev = np.array([M.apply_prop_shield({a: float(W[i0, j]) for j, a in enumerate(assets)}, 0.0)[a]
                       for a in assets])
    peak = eq
    for t in range(i0, i1):
        dd = eq / peak - 1.0
        tgt = M.apply_prop_shield({a: float(W[t, j]) for j, a in enumerate(assets)}, current_drawdown=max(dd, -0.08))
        w = np.array([tgt[a] for a in assets])
        cost = float(np.abs(w - w_prev).sum()) * rt.COSTS_BP[0] / 1e4
        eq *= 1.0 + float(w @ (C[t + 1] / C[t] - 1.0)) - cost
        peak = max(peak, eq)
        w_prev = w
    return eq - rt.CAPITAL


def main(argv: list[str]) -> int:
    pkg2, pkg1, hist, out = argv[0], argv[1], Path(argv[2]), Path(argv[3])
    R = run(pkg2, pkg1, hist)
    out.write_text(json.dumps(R, indent=1, sort_keys=True, default=str) + "\n")
    print(json.dumps({k: {p: (round(v[p]["8bp"]["profit"]), v[p]["spec_profit_8bp"]) for p in v
                          if isinstance(v[p], dict) and "8bp" in v[p]} for k, v in R["tests"]["V2"].items()}, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
