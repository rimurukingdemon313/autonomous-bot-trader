"""TightGuard (0.70x at -2.5%, 0.45x at -4.2%, 0.20x at -5.8%) against the first throttle, owner's multipliers."""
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
        a = g["summary"](*g["phase"](idx, val, 1.6, t, 0.08))
        b = g["summary"](*g["phase"](idx, val, 1.35, t, 0.05))
        c = g["combine"](a, b)
        print(per, t, "| P1 %.0f%% (firm %.0f, own stop %.0f, stall %.0f, median %.1f mo)" % (100*a["pass"], 100*a["firm_fail"], 100*a["own_stop"], 100*a["open"], a["median_days_pass"]/21),
              "| P2 %.0f%% (firm %.0f, own stop %.0f, stall %.0f, median %.1f mo)" % (100*b["pass"], 100*b["firm_fail"], 100*b["own_stop"], 100*b["open"], b["median_days_pass"]/21),
              "| both %.0f%%, %.1f months to funded with restarts" % (100*c["p_both"], c["months_to_funded"]), flush=True)
