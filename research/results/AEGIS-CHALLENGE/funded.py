"""The funded profile over twelve months (bootstrap): how often the account is lost, and the 12-month return."""
import sys
import numpy as np
sys.argv = ["sim.py", "series.npz", "x", "1", "8"]
g = {}
exec(open("sim.py").read().split('if __name__ == "__main__":')[0], g)
y = g["year"]
TF = ((-0.075, 0.25), (-0.055, 0.50), (-0.040, 0.75))


def funded(idx, m, steps):
    P, K = idx.shape
    E = np.ones(P); alive = np.ones(P, bool); flat = np.ones(P, bool); sp = np.zeros(P); gp = np.zeros(P)
    for k in range(K):
        i = idx[:, k]
        s = m * np.select([E - 1 <= lv for lv, _ in sorted(steps)], [sc for _, sc in sorted(steps)], 1.0) * alive
        G, T_ = g["GR"][i], g["TU"][i]
        tc = np.where(flat, 8e-4 * s * G, 8e-4 * (s * T_ + np.abs(s - sp) * gp))
        po, pc, pw = E * s * g["RO"][i], E * s * g["RC"][i], E * s * g["RA"][i]
        lim = np.maximum(-0.034, 0.925 - E); gap = po <= lim; intr = ~gap & (pw <= lim); stop = gap | intr
        pnl = np.where(gap, po - 0.0015 * E * s * G, np.where(intr, lim - 0.0015 * E * s * G, pc))
        worst = np.where(stop, pnl, pw)
        cost = E * tc + np.where(stop, 8e-4 * E * s * G, 0)
        fail = alive & ((worst - cost <= -0.04) | (E + worst - cost <= 0.92))
        ne = E + pnl - cost
        own = alive & ~fail & (ne <= 0.925)
        E = np.where(alive, ne, E); alive &= ~(fail | own); sp, gp, flat = np.where(stop, 0, s), G, stop | ~alive
    return alive, E


rng = np.random.default_rng(20261216)
ok = ~np.isnan(g["RC"])
for per, lo, hi in (("2008-2019", "2008", "2019"), ("2020-2026", "2020", "2026")):
    pool = np.flatnonzero(ok & (y >= lo) & (y <= hi))
    idx = g["boot"](pool, 4000, 252, 63, rng)
    for m in (0.8, 1.0, 1.2):
        al, E = funded(idx, m, TF)
        print(per, "funded m=%.1f: lost within 12 months %.0f%% | 12-month return median %+.1f%% mean %+.1f%%"
              % (m, 100 * (~al).mean(), 100 * np.median(E - 1), 100 * (E - 1).mean()))
