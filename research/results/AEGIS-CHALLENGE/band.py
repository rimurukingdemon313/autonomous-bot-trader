import sys
from pathlib import Path
import numpy as np
Z = dict(np.load("series.npz"))
days, W = Z["days"], Z["W"]
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from scripts import hydra_v2_truth as hv
D = Path(sys.argv[1]); px, at = hv.panel(D / "history", D / "history_extra", D / "history_tlt", "2026-12-09")
C, O, H, L = (np.array([px[k][a] for a in at], float).T for k in ("c", "o", "h", "l"))
B = 0.02
Hd = np.zeros_like(W)
for t in range(1, len(W)):
    ch = np.abs(W[t] - Hd[t - 1]) >= B
    Hd[t] = np.where(ch | (W[t] == 0), W[t], Hd[t - 1])   # a market the strategy leaves is always closed
n = len(days); d = 1
for k in ("ro", "rc", "ra", "gr", "tu"):
    Z[f"{k}1"] = np.full(n, np.nan)
for t in range(d + 1, n - 1):
    w, wp = Hd[t - d], Hd[t - d - 1]
    r_o = np.nan_to_num(O[t + 1] / C[t] - 1); r_c = np.nan_to_num(C[t + 1] / C[t] - 1)
    adv = np.nan_to_num(np.where(w >= 0, L[t + 1] / C[t] - 1, H[t + 1] / C[t] - 1))
    Z["ro1"][t + 1], Z["rc1"][t + 1], Z["ra1"][t + 1] = w @ r_o, w @ r_c, min(w @ adv, w @ r_o, w @ r_c)
    Z["gr1"][t + 1], Z["tu1"][t + 1] = np.abs(w).sum(), np.abs(w - wp).sum()
np.savez("series_band.npz", **Z)
y = np.array([s[:4] for s in days])
for lo, hi in (("2008", "2019"), ("2020", "2026")):
    m = ~np.isnan(Z["rc1"]) & (y >= lo) & (y <= hi)
    x = Z["rc1"][m] - 8e-4 * Z["tu1"][m]
    print(lo, hi, "banded: turnover x%.1f/yr sharpe %.2f ann %.1f%%" % (252 * Z["tu1"][m].mean(), np.sqrt(252) * x.mean() / x.std(), 100 * 252 * x.mean()))
