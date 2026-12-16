"""AEGIS_SAFE at 1x on the six markets (TLT, IWM zero): per day, the open / close / adverse return of the book held
that day, its gross and its turnover, for execution delays 1 and 2. Saved once; the overlays are then scalar."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from scripts import hydra_v2_truth as hv, sovereign_everything as ev, sovereign_redteam as rt, aegis_book as ab

D = Path(sys.argv[1])
px, at = hv.panel(D / "history", D / "history_extra", D / "history_tlt", "2026-12-09")
days = px["days"]
AE = rt.load_package(str(ab.PKG))
W = ev.weights_of(lambda: AE.make_sovereign_aegis("safe"), px, at)
j = {a: k for k, a in enumerate(at)}
W[:, j["TLT"]] = 0.0
W[:, j["IWM"]] = 0.0
C, O, H, L = (np.array([px[k][a] for a in at], float).T for k in ("c", "o", "h", "l"))
print("assets", at, "nan in C", int(np.isnan(C).sum()), "days", days[0], days[-1], len(days))
out = {"days": np.array(days), "assets": np.array(at), "W": W}
for d in (1, 2):
    n = len(days)
    ro, rc, ra, gr, tu = (np.full(n, np.nan) for _ in range(5))
    for t in range(d + 1, n - 1):
        w, wp = W[t - d], W[t - d - 1]
        r_o = np.nan_to_num(O[t + 1] / C[t] - 1)
        r_c = np.nan_to_num(C[t + 1] / C[t] - 1)
        adv = np.nan_to_num(np.where(w >= 0, L[t + 1] / C[t] - 1, H[t + 1] / C[t] - 1))
        ro[t + 1], rc[t + 1], ra[t + 1] = w @ r_o, w @ r_c, min(w @ adv, w @ r_o, w @ r_c)
        gr[t + 1], tu[t + 1] = np.abs(w).sum(), np.abs(w - wp).sum()
    out.update({f"ro{d}": ro, "rc%d" % d: rc, f"ra{d}": ra, f"gr{d}": gr, f"tu{d}": tu})
np.savez(Path(sys.argv[2]), **out)
r = out["rc1"]; ok = ~np.isnan(r)
y = np.array([s[:4] for s in days])
for lo, hi in (("2008", "2019"), ("2020", "2026")):
    m = ok & (y >= lo) & (y <= hi)
    x = r[m] - 8e-4 * out["tu1"][m]
    print(lo, hi, "days", m.sum(), "ann ret %.1f%%" % (100 * 252 * x.mean()), "ann vol %.1f%%" % (100 * np.sqrt(252) * x.std()),
          "sharpe %.2f" % (np.sqrt(252) * x.mean() / x.std()), "mean gross %.2f" % out["gr1"][m].mean(),
          "worst day %.2f%%" % (100 * out["ra1"][m].min()))
