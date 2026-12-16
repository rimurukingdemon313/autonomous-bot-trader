# SOVEREIGN_APEX_6: the owner's specification of 2026-12-16, tested and not followed

The rule is research/strategies/sovereign_apex_6.py, written from the specification as given. Each period is a fresh $100,000 account; weights decided at a close are traded one session later; costs on every unit traded; the throttle and the -3.4% daily stop (out at the open on a gap, else at the stop, 15 bps worse) apply to APEX_6 and to the '+protections' rows; the rules are 4% of the day's start and 8% of the start balance, on the day's adverse extremes (every market at its worst at once: a pessimistic bound, so stops are counted generously).

**Neither period is blind.** HYDRA-V2, 80% of APEX_6, was written after its author had seen 2020-2026, and so was the specification. These are in-sample descriptions; only a forward record can judge.

## 2008-2019

| Rule | Net 4 bps | Net 8 bps | Net 16 bps | CAGR (8) | Sharpe (8) | Worst fall | Days past 4% | Clean years | Stops |
|---|---|---|---|---|---|---|---|---|---|
| SOVEREIGN_APEX_6 | +99.3% | +82.1% | +56.9% | 5.1% | 0.74 | -11.1% | 0 | 12/12 | 4 |
| HYDRA_V2_SAFE | +307.3% | +262.4% | +186.9% | 11.3% | 1.00 | -17.3% | 4 | 8/12 | 0 |
| AEGIS_SAFE | +289.0% | +242.5% | +165.4% | 10.8% | 1.00 | -17.0% | 2 | 10/12 | 0 |
| HYDRA_V2_SAFE +protections | +112.1% | +95.8% | +49.4% | 5.8% | 0.80 | -10.7% | 0 | 12/12 | 3 |
| AEGIS_SAFE +protections | +104.4% | +91.4% | +51.0% | 5.6% | 0.81 | -10.4% | 0 | 12/12 | 3 |

## 2020-2026

| Rule | Net 4 bps | Net 8 bps | Net 16 bps | CAGR (8) | Sharpe (8) | Worst fall | Days past 4% | Clean years | Stops |
|---|---|---|---|---|---|---|---|---|---|
| SOVEREIGN_APEX_6 | +129.4% | +91.5% | +55.5% | 9.8% | 1.00 | -10.5% | 0 | 7/7 | 11 |
| HYDRA_V2_SAFE | +221.8% | +199.6% | +159.7% | 17.2% | 1.32 | -18.1% | 5 | 3/7 | 0 |
| AEGIS_SAFE | +167.1% | +146.4% | +109.7% | 13.9% | 1.16 | -18.7% | 5 | 4/7 | 0 |
| HYDRA_V2_SAFE +protections | +91.7% | +87.6% | +62.1% | 9.5% | 0.99 | -11.1% | 0 | 7/7 | 8 |
| AEGIS_SAFE +protections | +77.8% | +57.8% | +43.6% | 6.8% | 0.81 | -11.2% | 0 | 7/7 | 6 |

## The code that produced this

```python
"""SOVEREIGN_APEX_6 truth run (scratch): 2008-2019 and 2020-2026 as separate fresh $100k accounts, 4/8/16 bps,
one-day delay, BrightFunded-style rules (4% of the day's start, 8% of the start balance) on the day's adverse extremes."""
import json, math, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, "/home/user/autonomous-bot-trader")
from scripts import hydra_v2_truth as hv, sovereign_everything as ev, sovereign_redteam as rt, aegis_book as ab
import importlib.util
spec = importlib.util.spec_from_file_location("apex6", "/home/user/autonomous-bot-trader/research/strategies/sovereign_apex_6.py")
AX = importlib.util.module_from_spec(spec); spec.loader.exec_module(AX)

D = Path(sys.argv[1])
px, at = hv.panel(D / "history", D / "history_extra", D / "history_tlt", "2026-12-09")
days = px["days"]
HV = rt.load_package(str(hv.HV2)); AE = rt.load_package(str(ab.PKG))
W = {"SOVEREIGN_APEX_6": ev.weights_of(lambda: AX.make_sovereign_apex_6(days), px, at),
     "HYDRA_V2_SAFE": ev.weights_of(lambda: HV.make_hydra_v2("safe"), px, at),
     "AEGIS_SAFE": ev.weights_of(lambda: AE.make_sovereign_aegis("safe"), px, at)}
j = {a: k for k, a in enumerate(at)}
assert np.all(W["SOVEREIGN_APEX_6"][:, j["TLT"]] == 0) and np.all(W["SOVEREIGN_APEX_6"][:, j["IWM"]] == 0)
C = np.array([px["c"][a] for a in at], float).T; O = np.array([px["o"][a] for a in at], float).T
H = np.array([px["h"][a] for a in at], float).T; L = np.array([px["l"][a] for a in at], float).T

def replay(Wm, i0, i1, bp, delay, protect, cap=100000.0):
    eq, peak, wp = cap, cap, np.zeros(len(at)); rows = []
    for t in range(i0, i1):
        src = Wm[t - delay]
        dd = eq / peak - 1.0
        scale = next((s for lv, s in AX.THROTTLE if dd <= lv), 1.0) if protect else 1.0
        w = src * scale
        cost = np.abs(w - wp).sum() * bp / 1e4
        ro, rc = O[t + 1] / C[t] - 1, C[t + 1] / C[t] - 1
        adv = np.where(w >= 0, L[t + 1] / C[t] - 1, H[t + 1] / C[t] - 1)
        po, pc = float(w @ ro), float(w @ rc); worst = min(float(w @ adv), po, pc)
        pnl, stopped, wend = pc, False, w
        if protect and po <= AX.DAILY_STOP:          # the gap at the open: out at the open, 15 bps worse
            pnl, stopped = po - np.abs(w).sum() * 0.0015, True
        elif protect and worst <= AX.DAILY_STOP:     # during the day: out at the stop, 15 bps worse
            pnl, stopped = AX.DAILY_STOP - np.abs(w).sum() * 0.0015, True
        if stopped:
            cost += np.abs(w).sum() * bp / 1e4; worst = pnl; wend = np.zeros(len(at))
        start = eq; eq = eq * (1 + pnl - cost); peak = max(peak, eq)
        rows.append((days[t + 1], start, eq, start * (1 + worst - cost), stopped))
        wp = wend
    return rows

def stats(rows, cap=100000.0):
    eqs = np.array([r[2] for r in rows]); starts = np.array([r[1] for r in rows]); worst = np.array([r[3] for r in rows])
    ret = eqs / starts - 1; yrs = len(rows) / 252
    pk = np.maximum.accumulate(np.concatenate([[cap], eqs]))[:-1]
    mdd = float((worst / pk - 1).min())
    d4 = [r[0] for r in rows if r[3] <= r[1] * 0.96]
    t8 = next((r[0] for r in rows if r[3] <= cap * 0.92), None)
    years = sorted({r[0][:4] for r in rows}); clean = 0
    for y in years:
        ys = [r for r in rows if r[0][:4] == y]; y0 = ys[0][1]
        if not any(r[3] <= r[1] * 0.96 for r in ys) and not any(r[3] <= y0 * 0.92 for r in ys): clean += 1
    return {"net_pct": 100 * (eqs[-1] / cap - 1), "cagr": 100 * ((eqs[-1] / cap) ** (1 / yrs) - 1),
            "sharpe": float(ret.mean() / ret.std() * math.sqrt(252)) if ret.std() > 0 else 0.0, "maxdd": 100 * mdd,
            "days4": len(d4), "first8": t8, "clean": f"{clean}/{len(years)}", "stops": sum(r[4] for r in rows)}

def span(a, b):
    i0 = max(i for i, d in enumerate(days) if d < a); i1 = max(i for i, d in enumerate(days) if d <= b); return i0, i1
P = {"2008-2019": span("2008-01-01", "2019-12-31"), "2020-2026": span("2020-01-01", "2026-12-31")}
out = {}
cases = [("SOVEREIGN_APEX_6", True), ("HYDRA_V2_SAFE", False), ("AEGIS_SAFE", False), ("HYDRA_V2_SAFE", True), ("AEGIS_SAFE", True)]
for name, prot in cases:
    lab = name + (" +protections" if prot and name != "SOVEREIGN_APEX_6" else "")
    for p, (i0, i1) in P.items():
        for bp in (4.0, 8.0, 16.0):
            out[f"{lab}|{p}|{int(bp)}bp|d1"] = stats(replay(W[name], i0, i1, bp, 1, prot))
        out[f"{lab}|{p}|8bp|d0"] = stats(replay(W[name], i0, i1, 8.0, 0, prot))
        g = np.abs(W[name][i0:i1]).sum(1); out[f"{lab}|{p}|gross"] = {"mean": float(g.mean()), "max": float(g.max())}
json.dump(out, open(sys.argv[2], "w"), indent=1, default=str)
for k, v in out.items():
    print(k, {x: (round(y, 2) if isinstance(y, float) else y) for x, y in v.items()})
```
