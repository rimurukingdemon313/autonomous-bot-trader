"""How long passed and failed attempts last, first throttle against TightGuard."""
import sys
import numpy as np
g = {}
sys.argv = ["sim.py", "series.npz", "x", "1", "8"]
exec(open("sim.py").read().split('if __name__ == "__main__":')[0], g)
rng = np.random.default_rng(20261216)
ok = ~np.isnan(g["RC"])
for per, lo, hi in (("2008-2019", "2008", "2019"), ("2020-2026", "2020", "2026")):
    pool = np.flatnonzero(ok & (g["year"] >= lo) & (g["year"] <= hi))
    idx = g["boot"](pool, 4000, g["HORIZON"], 63, rng)
    val = np.ones_like(idx, bool)
    for t in ("T1", "TG"):
        for m, tgt, ph in ((1.6, 0.08, "P1"), (1.35, 0.05, "P2")):
            st, T = g["phase"](idx, val, m, t, tgt)
            Tm = np.where(st == 4, g["HORIZON"], T) / 21
            print(per, t, ph, "pass %.0f%% mean %.1f mo | failed %.0f%% mean %.1f mo (p75 %.1f) | stalled %.1f%%" % (
                100 * (st == 1).mean(), Tm[st == 1].mean(), 100 * np.isin(st, (2, 3)).mean(), Tm[np.isin(st, (2, 3))].mean(),
                np.percentile(Tm[np.isin(st, (2, 3))], 75), 100 * (st == 4).mean()), flush=True)
