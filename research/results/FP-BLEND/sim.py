"""The FundingPips blend profiles replayed on history (in-sample: both strategies were designed after seeing these
years). Every trading day from 2008 is a challenge start; each path runs until it passes, fails or the data ends.
Daily: k = min(mult or the PLock mult, 1.45% / pvol) x guard(equity); the day's return k x the 1x book's; its worst
point k x the adverse return. Loss limits are in units of the initial balance below the day's starting equity."""
import json
import sys
import numpy as np

Z = np.load(sys.argv[1])
days, W, RC, RA, PV = Z["days"], Z["W"], Z["rc"], Z["ra"], Z["pv"]
BP, SLIP = 8e-4, 0.0015
CEIL = 0.0145
GUARD = ((-0.072, 0.35), (-0.052, 0.55), (-0.032, 0.75))
first = int(np.argmax(~np.isnan(PV) & (np.array([d[:4] for d in days]) >= "2008")))
n = len(days)


def guard(E):
    out = np.ones_like(E)
    for lv, sc in sorted(GUARD, reverse=True):  # deepest last, so it wins
        out = np.where(E - 1 <= lv + 1e-12, sc, out)
    return out


def phase(mult, plock, target, daily=-0.043, total=-0.094, firm_day=-0.05, firm_total=-0.10, ceiling=True):
    starts = np.arange(first, n - 1)
    P = len(starts)
    E = np.ones(P)
    kprev = np.zeros(P)
    latched = np.zeros(P, bool)
    status = np.zeros(P, int)  # 0 running, 1 passed, 2 firm breach, 3 own total stop
    ended = np.full(P, -1)
    stops = np.zeros(P, int)
    for step in range(n):
        t = starts + step
        run = (status == 0) & (t < n)
        if not run.any():
            break
        tt = np.where(run, t, n - 1)
        m = np.where(latched & (plock is not None), plock[1] if plock else mult, mult)
        pv = PV[tt]
        if ceiling:
            m = np.where((pv > 0) & (m * pv > CEIL), CEIL / np.where(pv > 0, pv, 1), m)
        k = m * guard(E)
        rc, ra = np.nan_to_num(RC[tt]), np.nan_to_num(RA[tt])
        wnow, wprev = W[tt - 1], W[tt - 2]
        turn = np.abs(k[:, None] * wnow - kprev[:, None] * wprev).sum(1)
        worst = E * k * ra  # the day's worst point, in units of the initial balance
        firm = (worst <= firm_day) | (E + worst <= 1 + firm_total)
        own_day = ~firm & (worst <= daily)
        newE = np.where(own_day, E + daily - SLIP * E * k, E * (1 + k * rc) - E * BP * turn)
        for cond, code in ((run & firm, 2),):
            status[cond], ended[cond] = code, step + 1
        ok = run & ~firm
        stops += ok & own_day
        E = np.where(ok, newE, E)
        kprev = np.where(ok, np.where(own_day, 0.0, k), kprev)
        if plock is not None:
            latched |= ok & (E >= 1 + plock[0])
        own_total = ok & (E <= 1 + total)
        status[own_total], ended[own_total] = 3, step + 1
        if target is not None:
            done = ok & ~own_total & (E >= 1 + target + 0.002)
            status[done], ended[done] = 1, step + 1
    y = np.array([d[:4] for d in days[starts]])
    out = {}
    for lo, hi in (("2008", "2019"), ("2020", "2026")):
        sel = (y >= lo) & (y <= hi)
        fin = sel & (status > 0)
        out[f"{lo}-{hi}"] = {
            "starts": int(sel.sum()), "finished": int(fin.sum()),
            "passed": round(float((status[fin] == 1).mean()), 3) if fin.any() else None,
            "firm_breach": round(float((status[fin] == 2).mean()), 3) if fin.any() else None,
            "own_total_stop": round(float((status[fin] == 3).mean()), 3) if fin.any() else None,
            "sessions_to_pass_median": int(np.median(ended[fin & (status == 1)])) if (fin & (status == 1)).any() else None,
            "sessions_to_pass_p75": int(np.percentile(ended[fin & (status == 1)], 75)) if (fin & (status == 1)).any() else None,
            "sessions_to_fail_median": int(np.median(ended[fin & (status >= 2)])) if (fin & (status >= 2)).any() else None,
            "daily_stops_per_path_mean": round(float(stops[fin].mean()), 2) if fin.any() else None,
        }
    return out


res = {}
for name, mult, plock, target in (("fp_phase1 3.00x", 3.0, (0.06, 1.5), 0.08), ("2.50x", 2.5, (0.06, 1.5), 0.08),
                                  ("2.00x", 2.0, (0.06, 1.5), 0.08), ("1.60x", 1.6, (0.06, 1.5), 0.08),
                                  ("1.00x", 1.0, None, 0.08),
                                  ("fp_phase2 2.50x", 2.5, (0.035, 1.3), 0.05), ("phase2 at 1.30x", 1.3, None, 0.05),
                                  ("fp_phase1_balanced 1.80x", 1.8, (0.06, 1.5), 0.08),
                                  ("1.80x without PLock", 1.8, None, 0.08),
                                  ("fp_phase2_balanced 1.30x", 1.3, (0.035, 1.0), 0.05)):
    res[name] = phase(mult, plock, target)
    print(name, json.dumps(res[name]), flush=True)
# How often a single day would have gone past -4.3% / -5% at the start of a challenge (equity = initial)
y = np.array([d[:4] for d in days])
for mult in (1.0, 1.3, 1.8, 2.0, 3.0):
    m = np.where((PV > 0) & (mult * PV > CEIL), CEIL / np.where(PV > 0, PV, 1), mult)
    worst = m * RA
    for lo, hi in (("2008", "2019"), ("2020", "2026")):
        sel = (y >= lo) & (y <= hi) & ~np.isnan(RA) & ~np.isnan(PV)
        yrs = sel.sum() / 252
        res[f"days {mult}x {lo}-{hi}"] = {"beyond_4.3%_per_year": round(float((worst[sel] <= -0.043).sum() / yrs), 2),
                                          "beyond_5%_per_year": round(float((worst[sel] <= -0.05).sum() / yrs), 2),
                                          "worst_day": round(float(100 * worst[sel].min()), 2),
                                          "mean_mult": round(float(m[sel].mean()), 2)}
        print(mult, lo, hi, res[f"days {mult}x {lo}-{hi}"], flush=True)
json.dump(res, open(sys.argv[2], "w"), indent=1)
