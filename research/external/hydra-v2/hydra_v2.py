import math
from typing import Dict, List

SECTORS: Dict[str, str] = {
    "QQQ": "EQUITY", "SPY": "EQUITY", "IWM": "EQUITY",
    "GLD": "METALS", "SLV": "METALS",
    "USO": "ENERGY",
    "TLT": "BONDS",
    "IBIT": "CRYPTO", "BTCUSD": "CRYPTO",
}

# Only ENERGY (USO) and BONDS (TLT) allow short selling; all other sectors exit to Cash (0%) on downtrends.
SHORTABLE_SECTORS = {"ENERGY", "BONDS"}


def _mom(ds: Dict[str, List[float]], a: str, t: int, w: int) -> float:
    w = max(1, min(w, t))
    return ds[a][t] / ds[a][t - w] - 1.0


def _rvol(rets: Dict[str, List[float]], a: str, t: int, w: int, dpb: float = 1.0) -> float:
    w = max(2, min(w, t))
    xs = rets[a][t - w + 1 : t + 1]
    m = sum(xs) / len(xs)
    v = math.sqrt(sum((x - m) ** 2 for x in xs) / max(len(xs) - 1, 1))
    return max(v / math.sqrt(dpb), 0.004)


def make_hydra_v2(mode: str = "safe"):
    """
    HYDRA-V2 (5-Sector Multi-Engine: Fast Trend + Slow Macro Trend + Bull Mean-Reversion)
    - mode='safe': max_corr_3sig=0.055, BTC<=12%, SLV<=6%, vol_core=0.020 (target: 6-7/7 clean prop years)
    - mode='pro' : max_corr_3sig=0.065, BTC<=14%, SLV<=7%, vol_core=0.023 (higher total return)
    """
    is_safe = (mode == "safe")
    vol_core = 0.020 if is_safe else 0.023
    div_boost = 1.35 if is_safe else 1.45
    max_corr_3sig = 0.055 if is_safe else 0.065
    caps = {
        "QQQ": 0.45 if is_safe else 0.50,
        "SPY": 0.55 if is_safe else 0.60,
        "IWM": 0.45 if is_safe else 0.50,
        "GLD": 0.28 if is_safe else 0.30,
        "SLV": 0.06 if is_safe else 0.07,
        "USO": 0.24 if is_safe else 0.28,
        "TLT": 0.35 if is_safe else 0.40,
        "IBIT": 0.12 if is_safe else 0.14,
        "BTCUSD": 0.12 if is_safe else 0.14,
    }

    def engine(ds: Dict[str, List[float]], rets: Dict[str, List[float]], assets: List[str], t: int, dpb: float, st: dict):
        rebal = max(1, round(5 / dpb))
        vwin = max(4, round(20 / dpb))
        zero = {a: 0.0 for a in assets}
        if "ts_hist" not in st:
            st["ts_hist"] = []
            st["sp_hist"] = []
            st["slow_hist"] = []
            st["mr_hold"] = {a: 0 for a in assets}

        # --- ENGINE 1 (50%): Fast/Med Trend (15D/35D) + Signed Cross-Sector Dispersion ---
        ws, wl = max(1, round(15 / dpb)), max(2, round(35 / dpb))
        tw_ts = dict(zero)
        tw_sp = dict(zero)
        if t >= wl:
            sec_map = {}
            for a in assets:
                sec_map.setdefault(SECTORS[a], []).append(a)
            active = []
            for sec, mem in sec_map.items():
                best = None
                for a in mem:
                    m1, m2, v = _mom(ds, a, t, ws), _mom(ds, a, t, wl), _rvol(rets, a, t, vwin, dpb)
                    d = 0.0
                    if m1 > 0 and m2 > 0:
                        d = +1.0
                    elif m1 < 0 and m2 < 0 and sec in SHORTABLE_SECTORS:
                        d = -1.0
                    if d != 0.0:
                        cand = (abs((m1 + m2) / v), a, d, v)
                        if best is None or cand[0] > best[0]:
                            best = cand
                if best:
                    active.append(best)
            if active:
                per_v = vol_core / math.sqrt(len(active))
                for _, a, d, v in active:
                    tw_ts[a] = d * min(per_v / v, caps[a])

            ws_sp, wl_sp = max(1, round(20 / dpb)), max(2, round(30 / dpb))
            scores = []
            for a in assets:
                mv = 0.5 * _mom(ds, a, t, ws_sp) + 0.5 * _mom(ds, a, t, wl_sp)
                v = _rvol(rets, a, t, vwin, dpb)
                scores.append((mv / v, a, mv, v))
            scores.sort(reverse=True)

            longs, ul = [], set()
            for _, a, mv, v in scores:
                if len(longs) >= 2:
                    break
                if SECTORS[a] in ul or mv <= 0:
                    continue
                longs.append((a, v))
                ul.add(SECTORS[a])

            ls = {a for a, _ in longs}
            shorts, us = [], set()
            for _, a, mv, v in reversed(scores):
                if len(shorts) >= 2:
                    break
                if a in ls or SECTORS[a] in us or mv >= 0:
                    continue
                if SECTORS[a] not in SHORTABLE_SECTORS:
                    continue
                shorts.append((a, v))
                us.add(SECTORS[a])

            n_legs = len(longs) + len(shorts)
            if n_legs > 0:
                per_v = vol_core / math.sqrt(n_legs)
                for a, v in longs:
                    tw_sp[a] = min(per_v / v, caps[a])
                for a, v in shorts:
                    tw_sp[a] = -min(per_v / v, caps[a])

        st["ts_hist"].append(tw_ts)
        st["sp_hist"].append(tw_sp)
        w1_ts = {a: sum(tr[a] for tr in st["ts_hist"][-rebal:]) / rebal for a in assets}
        w1_sp = {a: sum(tr[a] for tr in st["sp_hist"][-rebal:]) / rebal for a in assets}
        w1 = {a: max(-caps[a], min(caps[a], (0.75 * w1_ts[a] + 0.25 * w1_sp[a]) * 1.15)) for a in assets}

        # --- ENGINE 2 (30%): Slow Institutional Macro Trend (60D/120D) ---
        w60, w120 = max(2, round(60 / dpb)), max(4, round(120 / dpb))
        tw_slow = dict(zero)
        if t >= w60:
            sec_map = {}
            for a in assets:
                sec_map.setdefault(SECTORS[a], []).append(a)
            active = []
            for sec, mem in sec_map.items():
                best = None
                for a in mem:
                    m60 = _mom(ds, a, t, w60)
                    m120 = _mom(ds, a, t, min(t, w120))
                    v = _rvol(rets, a, t, vwin, dpb)
                    d = 0.0
                    if m60 > 0 and m120 > 0:
                        d = +1.0
                    elif m60 < 0 and m120 < 0 and sec in SHORTABLE_SECTORS:
                        d = -1.0
                    if d != 0.0:
                        cand = (abs((m60 + m120) / v), a, d, v)
                        if best is None or cand[0] > best[0]:
                            best = cand
                if best:
                    active.append(best)
            if active:
                per_v = vol_core / math.sqrt(len(active))
                for _, a, d, v in active:
                    tw_slow[a] = d * min(per_v / v, caps[a])
        st["slow_hist"].append(tw_slow)
        w2 = {a: sum(tr[a] for tr in st["slow_hist"][-rebal:]) / rebal for a in assets}

        # --- ENGINE 3 (20%): Bull-Regime Short-Term Mean-Reversion (3D Dip-Buyer on QQQ, SPY, GLD) ---
        w3 = dict(zero)
        if dpb <= 3.0 and t >= max(10, round(60 / dpb)):
            w3d = max(1, round(3 / dpb))
            w90 = min(t, max(5, round(90 / dpb)))
            mr_active = []
            for a in ("QQQ", "SPY", "GLD"):
                if a not in assets:
                    continue
                m90 = _mom(ds, a, t, w90)
                r3 = _mom(ds, a, t, w3d)
                v = _rvol(rets, a, t, vwin, dpb)
                z3 = r3 / (v * math.sqrt(3.0))
                if m90 > 0.02 and z3 <= -1.25:
                    st["mr_hold"][a] = max(1, round(5 / dpb))
                elif st["mr_hold"][a] > 0:
                    if _mom(ds, a, t, max(1, round(2 / dpb))) > 0.015 or m90 <= 0:
                        st["mr_hold"][a] = 0
                    else:
                        st["mr_hold"][a] -= 1
                if st["mr_hold"][a] > 0:
                    mr_active.append((a, v))
            if mr_active:
                per_v = (vol_core * 1.2) / math.sqrt(len(mr_active))
                for a, v in mr_active:
                    w3[a] = min(per_v / v, caps[a] * 0.80)

        # --- COMBINE + HARD CAPS + TIGHT 3-SIGMA PORTFOLIO DAILY SHOCK GUARD ---
        comb = {}
        for a in assets:
            raw = (0.50 * w1[a] + 0.30 * w2[a] + 0.20 * w3[a]) * div_boost
            comb[a] = max(-caps[a], min(caps[a], raw))

        if t >= vwin:
            est_3sig = sum(abs(comb[a]) * _rvol(rets, a, t, vwin, dpb) * 3.0 for a in assets)
            if est_3sig > max_corr_3sig:
                s = max_corr_3sig / est_3sig
                comb = {a: comb[a] * s for a in assets}
        return comb
    return engine
