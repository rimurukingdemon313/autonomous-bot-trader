"""Challenge overlays on AEGIS_SAFE (TLT, IWM zero), as pre-declared in STATE.md. Scalar overlay on the 1x book."""
import json
import sys
import numpy as np

Z = np.load(sys.argv[1])
DELAY = int(sys.argv[3]) if len(sys.argv) > 3 else 1
BP = float(sys.argv[4]) * 1e-4 if len(sys.argv) > 4 else 8e-4
days = Z["days"]
RO, RC, RA, GR, TU = (Z[f"{k}{DELAY}"] for k in ("ro", "rc", "ra", "gr", "tu"))
NET = np.nan_to_num(RC - BP * TU)
F63 = np.array([NET[max(0, i - 63):i].sum() for i in range(len(NET))])  # known at the trade before day i
year = np.array([d[:4] for d in days])
SLIP, DSTOP, OWN_FLOOR, FIRM_DAY, FIRM_FLOOR, HORIZON = 0.0015, -0.034, 0.925, -0.04, 0.92, 756
MULTS = (1.0, 1.2, 1.35, 1.6, 1.8, 2.0, 2.4)
TNAMES = tuple(sys.argv[5].split(",")) if len(sys.argv) > 5 else ("T0", "T1", "T2")


def thr(name, E):
    if name == "T0":
        return np.ones_like(E)
    if name == "T1":
        return np.where(E - 1 <= -0.068, 0.35, np.where(E - 1 <= -0.05, 0.65, 1.0))
    if name == "TG":  # the owner's TightGuard (2026-12-16): 0.70 at -2.5%, 0.45 at -4.2%, 0.20 at -5.8%
        return np.where(E - 1 <= -0.058, 0.20, np.where(E - 1 <= -0.042, 0.45, np.where(E - 1 <= -0.025, 0.70, 1.0)))
    if name == "F63":
        return np.ones_like(E)
    if name == "T2":
        return np.clip((E - FIRM_FLOOR) / (1 - FIRM_FLOOR), 0.0, 1.0)
    raise ValueError(name)


def phase(idx, valid, m, tname, target):
    """idx: (P, K) day indices of each path; valid: (P, K) False where a path has run out of data (censored)."""
    P, K = idx.shape
    E = np.ones(P)
    s_prev = np.zeros(P)
    g_prev = np.zeros(P)
    flat = np.ones(P, bool)  # starts flat: the first day pays the full entry
    status = np.zeros(P, int)  # 0 running, 1 pass, 2 firm fail, 3 own stop, 4 open/censored
    T = np.full(P, HORIZON)
    for k in range(K):
        run = status == 0
        cens = run & ~valid[:, k]
        status[cens], T[cens] = 4, k
        run &= valid[:, k]
        if not run.any():
            break
        i = idx[run, k]
        e = E[run]
        s = m * thr(tname, e) * (np.where(F63[idx[run, k]] > 0, 1.0, 0.5) if tname == "F63" else 1.0)
        g, tu = GR[i], TU[i]
        tc = np.where(flat[run], BP * s * g, BP * (s * tu + np.abs(s - s_prev[run]) * g_prev[run]))
        po, pc, pw = e * s * RO[i], e * s * RC[i], e * s * RA[i]
        lim = np.maximum(DSTOP, OWN_FLOOR - e)
        gap = po <= lim
        intr = ~gap & (pw <= lim)
        stop = gap | intr
        pnl = np.where(gap, po - SLIP * e * s * g, np.where(intr, lim - SLIP * e * s * g, pc))
        worst = np.where(stop, pnl, pw)
        cost = e * tc + np.where(stop, BP * e * s * g, 0.0)
        ne = e + pnl - cost
        fail = (worst - cost <= FIRM_DAY) | (e + worst - cost <= FIRM_FLOOR)
        own = ~fail & (ne <= OWN_FLOOR)
        ok = ~fail & ~own & (ne >= 1 + target)
        st = np.where(fail, 2, np.where(own, 3, np.where(ok, 1, 0)))
        rid = np.flatnonzero(run)
        E[rid], s_prev[rid], g_prev[rid], flat[rid] = ne, np.where(stop, 0.0, s), g, stop
        done = st > 0
        status[rid[done]], T[rid[done]] = st[done], k + 1
    status[status == 0] = 4
    return status, T


def boot(pool, P, K, block, rng):
    idx = np.empty((P, K), int)
    cur = rng.integers(0, len(pool), P)
    for k in range(K):
        jump = rng.random(P) < 1.0 / block
        cur = np.where(jump | (cur >= len(pool) - 1), rng.integers(0, len(pool), P), cur + 1)
        idx[:, k] = pool[cur]
    return idx


def summary(status, T):
    n = len(status)
    p = (status == 1).mean()
    t_all = np.where(status == 4, HORIZON, T)
    return {"pass": p, "firm_fail": (status == 2).mean(), "own_stop": (status == 3).mean(), "open": (status == 4).mean(),
            "mean_days_pass": float(T[status == 1].mean()) if p > 0 else None,
            "median_days_pass": float(np.median(T[status == 1])) if p > 0 else None,
            "mean_days_all": float(t_all.mean()), "n": n}


def combine(a, b):
    p = a["pass"] * b["pass"]
    att = a["mean_days_all"] + a["pass"] * b["mean_days_all"]
    return {"p_both": p, "months_to_funded": att / p / 21 if p > 0 else None, "purchases": 1 / p if p > 0 else None}


if __name__ == "__main__":
    rng = np.random.default_rng(20261216)
    out = {"delay": DELAY, "bp": BP * 1e4, "boot": {}, "hist": {}}
    ok = ~np.isnan(RC)
    for per, lo, hi in (("2008-2019", "2008", "2019"), ("2020-2026", "2020", "2026")):
        pool = np.flatnonzero(ok & (year >= lo) & (year <= hi))
        idx = boot(pool, 4000, HORIZON, 63, rng)
        valid = np.ones_like(idx, bool)
        # historical: every start day in the period, consecutive days, censored at the period's end
        starts = pool
        hidx = starts[:, None] + np.arange(HORIZON)[None, :]
        hval = hidx <= pool[-1]
        hidx = np.minimum(hidx, len(days) - 1)
        for tname in TNAMES:
            for m in MULTS:
                for ph, tgt in (("p1", 0.08), ("p2", 0.05)):
                    key = f"{tname}|{m}|{ph}"
                    out["boot"].setdefault(per, {})[key] = summary(*phase(idx, valid, m, tname, tgt))
                    out["hist"].setdefault(per, {})[key] = summary(*phase(hidx, hval, m, tname, tgt))
        print(per, "done", flush=True)
    json.dump(out, open(sys.argv[2], "w"), indent=1)
