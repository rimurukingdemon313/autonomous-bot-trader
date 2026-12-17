"""The FundingPips blend at 1x: 0.5 AEGIS_SAFE + 0.5 HYDRA_V2_SAFE record weights, TLT and IWM zero (the owner's
spec, 2026-12-17). Per day, for execution delay 1 (decided at close t-1, held from close t to close t+1): the
book's open / close / adverse return, its turnover, and the ex-ante 20-day volatility the executor would compute
at the trade (the held weights on the last 20 completed daily close-to-close returns). Saved once; the profile is
then simulated on it."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from scripts import hydra_v2_truth as hv, sovereign_everything as ev, sovereign_redteam as rt, aegis_book as ab, \
    hydra_v2_book as hb

D = Path(sys.argv[1])
px, at = hv.panel(D / "history", D / "history_extra", D / "history_tlt", sys.argv[3])
days = px["days"]
AE = rt.load_package(str(ab.PKG))
HV = rt.load_package(str(hb.PKG))
WA = ev.weights_of(lambda: AE.make_sovereign_aegis("safe"), px, at)
WH = ev.weights_of(lambda: HV.make_hydra_v2("safe"), px, at)
j = {a: k for k, a in enumerate(at)}
W = 0.5 * WA + 0.5 * WH
W[:, j["TLT"]] = 0.0
W[:, j["IWM"]] = 0.0
C, O, H, L = (np.array([px[k][a] for a in at], float).T for k in ("c", "o", "h", "l"))
R = np.nan_to_num(C[1:] / C[:-1] - 1)  # R[i-1] = close-to-close return of day i
n = len(days)
ro, rc, ra, tu, pv = (np.full(n, np.nan) for _ in range(5))
for t in range(22, n - 1):
    w, wp = W[t - 1], W[t - 2]
    r_o = np.nan_to_num(O[t + 1] / C[t] - 1)
    r_c = np.nan_to_num(C[t + 1] / C[t] - 1)
    adv = np.nan_to_num(np.where(w >= 0, L[t + 1] / C[t] - 1, H[t + 1] / C[t] - 1))
    ro[t + 1], rc[t + 1], ra[t + 1] = w @ r_o, w @ r_c, min(w @ adv, w @ r_o, w @ r_c)
    tu[t + 1] = np.abs(w - wp).sum()
    past = R[t - 1 - 20:t - 1]  # the 20 daily returns of days t-20..t-1: complete before the trade on day t
    pv[t + 1] = np.std(past @ w, ddof=1)
print("assets", at, "days", days[0], days[-1], n, "nan C", int(np.isnan(C).sum()))
np.savez(Path(sys.argv[2]), days=np.array(days), assets=np.array(at), W=W, WA=WA, WH=WH, ro=ro, rc=rc, ra=ra, tu=tu,
         pv=pv)
y = np.array([s[:4] for s in days])
ok = ~np.isnan(rc)
for lo, hi in (("2008", "2019"), ("2020", "2026")):
    m = ok & (y >= lo) & (y <= hi)
    x = rc[m] - 8e-4 * tu[m]
    print(lo, hi, "days", int(m.sum()), "ann ret %.1f%%" % (100 * 252 * x.mean()),
          "ann vol %.1f%%" % (100 * np.sqrt(252) * x.std()), "sharpe %.2f" % (np.sqrt(252) * x.mean() / x.std()),
          "median pvol %.2f%%" % (100 * np.nanmedian(pv[m])), "worst adverse %.2f%%" % (100 * ra[m].min()),
          "gross %.2f" % np.abs(W[m.nonzero()[0] - 1]).sum(1).mean())
