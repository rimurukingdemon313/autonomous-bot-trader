"""Checks the fast scalar simulator against the earlier exact vector one (starts every 21 days, owner's profiles)."""
import sys
import numpy as np
sys.argv = ["sim.py", "series.npz", "x", "1", "8"]
g = {}
exec(open("sim.py").read().split('if __name__ == "__main__":')[0], g)
days, phase = g["days"], g["phase"]
i_start = int(np.flatnonzero(days >= "2008-01-02")[0])
for (m, tn, tgt, lab) in ((1.6, "T1", 0.08, "phase1"), (1.35, "T1", 0.05, "phase2")):
    for lo, hi in (("2008", "2019"), ("2020", "2026")):
        st = np.array([i for i in range(i_start, len(days) - 260, 21) if lo <= days[i][:4] <= hi])
        idx = st[:, None] + 1 + np.arange(4000)[None, :]  # the exact run's first held day is i0+1
        val = idx <= len(days) - 1
        idx = np.minimum(idx, len(days) - 1)
        s, T = phase(idx, val, m, tn, tgt)
        print(lab, lo, hi, "starts", len(st), "pass %.0f%%" % (100 * (s == 1).mean()), "fail", (s == 2).sum(),
              "stopped", (s == 3).sum(), "open", (s == 4).sum(), "median months %.1f" % (np.median(T[s == 1]) / 21))
