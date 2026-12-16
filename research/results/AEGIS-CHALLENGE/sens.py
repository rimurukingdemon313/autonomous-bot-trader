"""Sensitivity of frontier points A-D to execution delay and cost (bootstrap). Usage: python3 sens.py [series.npz]"""
import sys
import numpy as np
SER = sys.argv[1] if len(sys.argv) > 1 else "series.npz"
HEAD = open("sim.py").read().split('if __name__ == "__main__":')[0]
CONF = (("A 2.0/2.0", "T1", 2.0, 2.0), ("B 1.6/1.35 (now)", "T1", 1.6, 1.35), ("C 1.6/1.0", "T1", 1.6, 1.0), ("D 1.0/1.0", "T1", 1.0, 1.0))
for delay, bp in ((1, 8), (2, 8), (1, 16), (1, 4)):
    g = {}
    sys.argv = ["sim.py", SER, "x", str(delay), str(bp)]
    exec(HEAD, g)
    rng = np.random.default_rng(20261216)
    ok = ~np.isnan(g["RC"])
    for per, lo, hi in (("2008-2019", "2008", "2019"), ("2020-2026", "2020", "2026")):
        pool = np.flatnonzero(ok & (g["year"] >= lo) & (g["year"] <= hi))
        idx = g["boot"](pool, 4000, g["HORIZON"], 63, rng)
        val = np.ones_like(idx, bool)
        res = {}
        line = f"delay {delay} {bp:>2}bp {per}:"
        for lab, t, m1, m2 in CONF:
            a = g["summary"](*g["phase"](idx, val, m1, t, 0.08))
            b = g["summary"](*g["phase"](idx, val, m2, t, 0.05))
            c = g["combine"](a, b)
            line += f" | {lab} P={100*c['p_both']:.0f}% {c['months_to_funded']:.1f}mo"
        print(line, flush=True)
