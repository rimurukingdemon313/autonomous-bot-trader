"""Account #4's profile family replayed from chosen start dates: phase 1 -> phase 2 -> funded, each a new account.

Same daily model as research/results/FP-BLEND/sim.py (the cloud session's), generalised to any set of starts and
any profile, and keeping each path's daily equity. In-sample, daily bars, ETF closes for the CFDs, no swap.
    python paths.py series.npz [check]
"""
import json
import sys
import numpy as np

Z = np.load(sys.argv[1])
days, W, RC, RA, PV = Z["days"], Z["W"], Z["rc"], Z["ra"], Z["pv"]
n = len(days)
BP, SLIP, CEIL, BUF = 8e-4, 0.0015, 0.0145, 0.002
FP_GUARD = ((-0.072, 0.35), (-0.052, 0.55), (-0.032, 0.75))
FUNDED_SHIELD = ((-0.070, 0.45), (-0.050, 0.65))
PROF = {  # the executor's FP_PROFILES (1.9.0)
    "fp_phase1_balanced": dict(mult=1.80, plock=(0.060, 1.50), shield=FP_GUARD, target=0.08),
    "fp_phase2_balanced": dict(mult=1.30, plock=(0.035, 1.00), shield=FP_GUARD, target=0.05),
    "fp_funded_fast": dict(mult=1.20, plock=None, shield=FUNDED_SHIELD, target=None),
    "fp_funded_safe": dict(mult=1.00, plock=None, shield=FUNDED_SHIELD, target=None),
    "fp_phase1": dict(mult=3.00, plock=(0.060, 1.50), shield=FP_GUARD, target=0.08),
}


def guard(E, levels):
    out = np.ones_like(E)
    for lv, sc in sorted(levels, reverse=True):  # deepest last, so it wins
        out = np.where(E - 1 <= lv + 1e-12, sc, out)
    return out


def run(starts, p, daily=-0.043, total=-0.094, firm_day=-0.05, firm_total=-0.10, last=None, keep=False):
    """status: 0 running at the data's end, 1 passed, 2 firm breach, 3 own total stop. ended: index of the last day."""
    last = n - 1 if last is None else last
    starts = np.asarray(starts)
    P = len(starts)
    mult, plock, target = p["mult"], p["plock"], p["target"]
    E, kprev = np.ones(P), np.zeros(P)
    latched, status, ended = np.zeros(P, bool), np.zeros(P, int), np.full(P, -1)
    stops, worst_day, low, latch_at = np.zeros(P, int), np.zeros(P), np.ones(P), np.full(P, -1)
    peak, mdd, intra = np.ones(P), np.zeros(P), np.zeros(P)
    path = [dict() for _ in range(P)] if keep else None
    for step in range(n):
        t = starts + step
        go = (status == 0) & (t <= last)
        if not go.any():
            break
        tt = np.where(go, t, last)
        m = np.where(latched, plock[1], mult) if plock else np.full(P, mult)
        pv = PV[tt]
        m = np.where((pv > 0) & (m * pv > CEIL), CEIL / np.where(pv > 0, pv, 1), m)
        k = m * guard(E, p["shield"])
        rc, ra = np.nan_to_num(RC[tt]), np.nan_to_num(RA[tt])
        turn = np.abs(k[:, None] * W[tt - 1] - kprev[:, None] * W[tt - 2]).sum(1)
        worst = E * k * ra
        firm = (worst <= firm_day) | (E + worst <= 1 + firm_total)
        own_day = ~firm & (worst <= daily)
        newE = np.where(own_day, E + daily - SLIP * E * k, E * (1 + k * rc) - E * BP * turn)
        status[go & firm], ended[go & firm] = 2, tt[go & firm]
        ok = go & ~firm
        stops += ok & own_day
        worst_day = np.where(go, np.minimum(worst_day, np.where(firm, worst, newE - E)), worst_day)
        intra = np.where(go, np.minimum(intra, worst), intra)
        day_low = np.where(firm, E + worst, np.minimum(newE, E + worst))
        low = np.where(go, np.minimum(low, day_low), low)
        mdd = np.where(go, np.minimum(mdd, day_low - peak), mdd)  # from the highest close before today
        E = np.where(ok, newE, E)
        peak = np.where(ok, np.maximum(peak, E), peak)
        kprev = np.where(ok, np.where(own_day, 0.0, k), kprev)
        if plock:
            newly = ok & ~latched & (E >= 1 + plock[0])
            latch_at[newly] = tt[newly]
            latched |= newly
        own_total = ok & (E <= 1 + total)
        status[own_total], ended[own_total] = 3, tt[own_total]
        if target is not None:
            done = ok & ~own_total & (E >= 1 + target + BUF)
            status[done], ended[done] = 1, tt[done]
        if keep:
            for i in np.nonzero(go)[0]:
                path[i][str(days[tt[i]])] = round(float(E[i]), 5)
    ended = np.where(status == 0, np.minimum(starts + step, last), ended)
    return dict(status=status, ended=ended, E=E, stops=stops, worst_day=worst_day, low=low, latch_at=latch_at,
                mdd=mdd, intra=intra, path=path)


def idx_after(date):
    """The account trades at this date's session: its first day of profit or loss is the next trading day."""
    return int(np.searchsorted(days, date, side="right"))


if __name__ == "__main__" and "check" in sys.argv:
    y = np.array([d[:4] for d in days])
    first = int(np.argmax(~np.isnan(PV) & (y >= "2008")))
    starts = np.arange(first, n - 1)
    starts = starts[y[starts] <= "2019"]
    for name in ("fp_phase1_balanced", "fp_phase2_balanced", "fp_phase1"):
        r = run(starts, PROF[name])
        fin = r["status"] > 0
        s = r["status"][fin]
        med = int(np.median((r["ended"] - starts + 1)[fin & (r["status"] == 1)]))
        print(name, "2008-2019 starts", len(starts), "passed %.3f firm %.3f own %.3f median sessions %d"
              % ((s == 1).mean(), (s == 2).mean(), (s == 3).mean(), med))
