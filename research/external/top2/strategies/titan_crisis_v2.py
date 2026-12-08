import math
from typing import Dict, List
from strategies.hydra_max_alpha import SECTORS, _mom, _rvol


def _allow_short(ds: Dict[str, List[float]], a: str, t: int, dpb: float, mode: str) -> bool:
    if mode == "guard90":
        return _mom(ds, a, t, min(t, max(3, round(90 / dpb)))) < 0.0
    if mode == "bear05":
        return _mom(ds, a, t, min(t, max(3, round(90 / dpb)))) < -0.05
    return True


def make_titan_crisis_v2(mode: str = "pro"):
    """
    STRATEGY #2: TITAN-CRISIS-V2 (Crisis & High-Volatility Harvester)
    - mode='pro' : 12D/28D, vol_core=0.0195, max_asset_risk=0.0105, max_corr_3sig=0.080
    - mode='safe': 15D/35D, vol_core=0.0175, max_asset_risk=0.0090, max_corr_3sig=0.068
    """
    is_safe = (mode == "safe")
    fast_d, slow_d = (15, 35) if is_safe else (12, 28)
    vol_core = 0.0175 if is_safe else 0.0195
    max_asset_risk = 0.0090 if is_safe else 0.0105
    max_corr_3sig = 0.068 if is_safe else 0.080
    caps = {
        "QQQ": 0.605, "SPY": 0.715, "IWM": 0.605,
        "GLD": 0.330, "SLV": 0.132,
        "USO": 0.374, "IBIT": 0.275, "BTCUSD": 0.275,
    }

    def engine(ds: Dict[str, List[float]], rets: Dict[str, List[float]], assets: List[str], t: int, dpb: float, st: dict):
        rebal = max(1, round(5 / dpb))
        vwin = max(4, round(20 / dpb))
        ws, wl = max(1, round(fast_d / dpb)), max(2, round(slow_d / dpb))
        zero = {a: 0.0 for a in assets}
        if "ts_h" not in st:
            st["ts_h"] = []; st["sp_h"] = []
        if t < wl:
            st["ts_h"].append(zero); st["sp_h"].append(zero)
            return zero

        # Engine 1 (75%): Sector-Best Dual-Horizon TSMOM with Secular Drift Short Guard
        sec_map = {}
        for a in assets: sec_map.setdefault(SECTORS[a], []).append(a)
        active = []
        for sec, mem in sec_map.items():
            best = None
            for a in mem:
                m1, m2, v = _mom(ds, a, t, ws), _mom(ds, a, t, wl), _rvol(rets, a, t, vwin, dpb)
                d = 0.0
                if m1 > 0 and m2 > 0: d = +1.0
                elif m1 < 0 and m2 < 0:
                    ok = True
                    if sec == "EQUITY": ok = _allow_short(ds, a, t, dpb, "bear05")
                    elif sec == "METALS": ok = _allow_short(ds, a, t, dpb, "guard90")
                    if ok: d = -1.0
                if d != 0.0:
                    cand = (abs((m1 + m2) / v), a, d, v)
                    if best is None or cand[0] > best[0]: best = cand
            if best: active.append(best)
        tw_ts = dict(zero)
        if active:
            per_v = vol_core / math.sqrt(len(active))
            for _, a, d, v in active: tw_ts[a] = d * min(per_v / v, caps[a])
        st["ts_h"].append(tw_ts)
        w1 = {a: sum(tr[a] for tr in st["ts_h"][-rebal:]) / rebal for a in assets}

        # Engine 2 (25%): Signed Cross-Sector Dispersion
        ws_sp, wl_sp = max(1, round(20 / dpb)), max(2, round(30 / dpb))
        scored = []
        for a in assets:
            mv = 0.5 * _mom(ds, a, t, ws_sp) + 0.5 * _mom(ds, a, t, wl_sp)
            v = _rvol(rets, a, t, vwin, dpb)
            scored.append((mv / v, a, mv, v))
        scored.sort(reverse=True)
        longs, ul = [], set()
        for _, a, mv, v in scored:
            if len(longs) >= 2: break
            if SECTORS[a] in ul or mv <= 0: continue
            longs.append((a, v)); ul.add(SECTORS[a])
        ls = {a for a, _ in longs}
        shorts, us = [], set()
        for _, a, mv, v in reversed(scored):
            if len(shorts) >= 2: break
            if a in ls or SECTORS[a] in us or mv >= 0: continue
            if SECTORS[a] == "EQUITY" and not _allow_short(ds, a, t, dpb, "bear05"): continue
            if SECTORS[a] == "METALS" and not _allow_short(ds, a, t, dpb, "guard90"): continue
            shorts.append((a, v)); us.add(SECTORS[a])
        tw_sp = dict(zero)
        n_legs = len(longs) + len(shorts)
        if n_legs > 0:
            per_v = vol_core / math.sqrt(n_legs)
            for a, v in longs: tw_sp[a] = min(per_v / v, caps[a])
            for a, v in shorts: tw_sp[a] = -min(per_v / v, caps[a])
        st["sp_h"].append(tw_sp)
        w2 = {a: sum(tr[a] for tr in st["sp_h"][-rebal:]) / rebal for a in assets}

        # Combine + Per-Asset Daily Risk Cap + Portfolio 3-Sigma Daily Guard
        comb = {}
        for a in assets:
            raw = (0.75 * w1[a] + 0.25 * w2[a]) * 1.15
            cap = min(caps[a], max_asset_risk / _rvol(rets, a, t, vwin, dpb))
            comb[a] = max(-cap, min(cap, raw))
        est = sum(abs(comb[a]) * _rvol(rets, a, t, vwin, dpb) * 3.0 for a in assets)
        if est > max_corr_3sig:
            s = max_corr_3sig / est
            comb = {a: comb[a] * s for a in assets}
        return comb
    return engine
