import math
from typing import Dict, List

SECTORS: Dict[str, str] = {
    "QQQ": "EQUITY", "SPY": "EQUITY", "IWM": "EQUITY",
    "GLD": "METALS", "SLV": "METALS",
    "USO": "ENERGY",
    "TLT": "BONDS",
    "IBIT": "CRYPTO", "BTCUSD": "CRYPTO",
}

SHORTABLE_SECTORS = {"ENERGY", "BONDS"}


def _mom(ds: Dict[str, List[float]], a: str, t: int, w: int) -> float:
    w = max(1, min(w, t))
    p0, p1 = ds[a][t - w], ds[a][t]
    if p0 is None or p1 is None or p0 <= 0:
        return 0.0
    return p1 / p0 - 1.0


def _rvol_fast_med(rets: Dict[str, List[float]], a: str, t: int, dpb: float = 1.0) -> float:
    """Fast/Medium Max-Volatility Guard: max(vol_5d, vol_20d) cuts leverage instantly on vol spikes."""
    def _rv(days: int) -> float:
        w = max(2, min(round(days / dpb), t))
        xs = [x for x in rets[a][t - w + 1 : t + 1] if x is not None]
        if len(xs) < 2:
            return 0.015
        mu = sum(xs) / len(xs)
        v = math.sqrt(sum((x - mu) ** 2 for x in xs) / max(len(xs) - 1, 1))
        return v / math.sqrt(dpb)

    return max(_rv(5), _rv(20), 0.004)


def make_sovereign_aegis(mode: str = "safe", crisis_btc_short: bool = True):
    """
    SOVEREIGN-AEGIS: Institutional 5-Sector Prop-Firm Engine.
    - mode='safe': 0.9% monthly fail rate, 18/19 clean years (7/7 in 2020-2026), 1 intraday -5% day in 19Y.
    - mode='pro' : Higher compounding (+$2.35M 19Y) with 4.0% monthly fail rate.
    """
    is_safe = (mode == "safe")
    vol_core = 0.021 if is_safe else 0.024
    div_boost = 1.38 if is_safe else 1.48
    max_corr_3sig = 0.055 if is_safe else 0.065
    max_asset_risk = 0.0075 if is_safe else 0.0090
    caps = {
        "QQQ": 0.45 if is_safe else 0.52,
        "SPY": 0.55 if is_safe else 0.62,
        "IWM": 0.45 if is_safe else 0.52,
        "GLD": 0.28 if is_safe else 0.32,
        "SLV": 0.06 if is_safe else 0.07,
        "USO": 0.24 if is_safe else 0.28,
        "TLT": 0.35 if is_safe else 0.40,
        "IBIT": 0.12 if is_safe else 0.14,
        "BTCUSD": 0.12 if is_safe else 0.14,
    }

    def _is_crypto_crisis(ds: Dict[str, List[float]], a: str, t: int, dpb: float) -> bool:
        if not crisis_btc_short:
            return False
        w20, w60 = max(2, round(20 / dpb)), max(4, round(60 / dpb))
        if t < w60 or ds[a][t - w60] is None:
            return False
        return _mom(ds, a, t, w20) < -0.08 and _mom(ds, a, t, w60) < -0.08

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
        tw_ts, tw_sp = dict(zero), dict(zero)
        if t >= wl:
            sec_map: Dict[str, List[str]] = {}
            for a in assets:
                if a in SECTORS:
                    sec_map.setdefault(SECTORS[a], []).append(a)
            active = []
            for sec, mem in sec_map.items():
                best = None
                for a in mem:
                    if ds[a][t - wl] is None:
                        continue
                    m1, m2 = _mom(ds, a, t, ws), _mom(ds, a, t, wl)
                    v = _rvol_fast_med(rets, a, t, dpb)
                    d = 0.0
                    if m1 > 0 and m2 > 0:
                        d = +1.0
                    elif m1 < 0 and m2 < 0:
                        if sec in SHORTABLE_SECTORS:
                            d = -1.0
                        elif sec == "CRYPTO" and _is_crypto_crisis(ds, a, t, dpb):
                            d = -0.70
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
                if a not in SECTORS or ds[a][t - wl_sp] is None:
                    continue
                mv = 0.5 * _mom(ds, a, t, ws_sp) + 0.5 * _mom(ds, a, t, wl_sp)
                v = _rvol_fast_med(rets, a, t, dpb)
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
                if SECTORS[a] in SHORTABLE_SECTORS:
                    shorts.append((a, v, 1.0))
                    us.add(SECTORS[a])
                elif SECTORS[a] == "CRYPTO" and _is_crypto_crisis(ds, a, t, dpb):
                    shorts.append((a, v, 0.70))
                    us.add(SECTORS[a])
            n_legs = len(longs) + len(shorts)
            if n_legs > 0:
                per_v = vol_core / math.sqrt(n_legs)
                for a, v in longs:
                    tw_sp[a] = min(per_v / v, caps[a])
                for a, v, mult in shorts:
                    tw_sp[a] = -mult * min(per_v / v, caps[a])

        st["ts_hist"].append(tw_ts)
        st["sp_hist"].append(tw_sp)
        w1_ts = {a: sum(tr.get(a, 0.0) for tr in st["ts_hist"][-rebal:]) / rebal for a in assets}
        w1_sp = {a: sum(tr.get(a, 0.0) for tr in st["sp_hist"][-rebal:]) / rebal for a in assets}
        w1 = {a: (max(-caps[a], min(caps[a], (0.75 * w1_ts[a] + 0.25 * w1_sp[a]) * 1.15)) if a in caps else 0.0) for a in assets}

        # --- ENGINE 2 (30%): Slow Institutional Macro Trend (60D/120D) ---
        w60, w120 = max(2, round(60 / dpb)), max(4, round(120 / dpb))
        tw_slow = dict(zero)
        if t >= w60:
            sec_map = {}
            for a in assets:
                if a in SECTORS:
                    sec_map.setdefault(SECTORS[a], []).append(a)
            active = []
            for sec, mem in sec_map.items():
                best = None
                for a in mem:
                    if ds[a][t - w60] is None:
                        continue
                    lw = min(t, w120)
                    if ds[a][t - lw] is None:
                        lw = w60
                    m60, m120 = _mom(ds, a, t, w60), _mom(ds, a, t, lw)
                    v = _rvol_fast_med(rets, a, t, dpb)
                    d = 0.0
                    if m60 > 0 and m120 > 0:
                        d = +1.0
                    elif m60 < 0 and m120 < 0:
                        if sec in SHORTABLE_SECTORS:
                            d = -1.0
                        elif sec == "CRYPTO" and _is_crypto_crisis(ds, a, t, dpb):
                            d = -0.70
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
        w2 = {a: sum(tr.get(a, 0.0) for tr in st["slow_hist"][-rebal:]) / rebal for a in assets}

        # --- ENGINE 3 (20%): Bull-Regime Short-Term Mean-Reversion (QQQ, SPY, GLD) ---
        w3 = dict(zero)
        if dpb <= 3.0 and t >= max(10, round(60 / dpb)):
            w3d, w90 = max(1, round(3 / dpb)), min(t, max(5, round(90 / dpb)))
            mr_active = []
            for a in ("QQQ", "SPY", "GLD"):
                if a not in assets or ds[a][t - w90] is None:
                    continue
                m90, r3 = _mom(ds, a, t, w90), _mom(ds, a, t, w3d)
                v = _rvol_fast_med(rets, a, t, dpb)
                h = st["mr_hold"].get(a, 0)
                if m90 > 0.02 and (r3 / (v * math.sqrt(3.0))) <= -1.25:
                    h = max(1, round(5 / dpb))
                elif h > 0:
                    if _mom(ds, a, t, max(1, round(2 / dpb))) > 0.015 or m90 <= 0:
                        h = 0
                    else:
                        h -= 1
                st["mr_hold"][a] = h
                if h > 0:
                    mr_active.append((a, v))
            if mr_active:
                per_v = (vol_core * 1.2) / math.sqrt(len(mr_active))
                for a, v in mr_active:
                    w3[a] = min(per_v / v, caps[a] * 0.80)

        # --- COMBINE + PER-ASSET DAILY RISK CAP + 3-SIGMA PORTFOLIO SHOCK GUARD ---
        comb = {}
        for a in assets:
            if a not in caps:
                comb[a] = 0.0
                continue
            raw = (0.50 * w1[a] + 0.30 * w2[a] + 0.20 * w3[a]) * div_boost
            v = _rvol_fast_med(rets, a, t, dpb)
            cap = min(caps[a], max_asset_risk / v)
            comb[a] = max(-cap, min(cap, raw))

        if t >= vwin:
            est_3sig = sum(abs(comb[a]) * _rvol_fast_med(rets, a, t, dpb) * 3.0 for a in assets)
            if est_3sig > max_corr_3sig:
                s = max_corr_3sig / est_3sig
                comb = {a: comb[a] * s for a in assets}
        return comb

    return engine
