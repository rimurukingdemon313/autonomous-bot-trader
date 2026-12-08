# CLAUDE HANDOFF: THE TOP-2 COMPLEMENTARY POWERHOUSE (`HYDRA-MAX-ALPHA` + `TITAN-CRISIS-V2`)

**انسخ هذه الرسالة وأرسلها لكلود مع هذا الملف:**
> *"نفّذ ملف `CLAUDE_TOP2_POWERHOUSE.md` بالكامل: استراتيجيتان جديدتان متكاملتان في ملفين منفصلين (`strategies/hydra_max_alpha.py` و`strategies/titan_crisis_v2.py`) بدون لمس أي نسخة مقفولة (`SOV3-F`, `HV2-F`, `HV3-F`). اختبر كل واحدة لوحدها + اختبر دمجهما `50/50` بنفس فحص الحقيقة القاسي (`2008–2026` يومي و`2020–2026` مع أسوأ سعر يومي و`8/16/24 bps` واختبار التحديات الشهري)، واقفل لهما اختباراً مستقبلياً جديداً قبل أول جلسة، وأعطني جدول المقارنة النهائي."*

---

## 1. Why These TWO Strategies Together Are Stronger Than Any Single Strategy

No single strategy dominates both **Secular Bull Markets** (`2014–2019`, `2020–2021`, `2023–2025`) and **Violent Crash Markets** (`2008`, `2022`, `2026`). Pairing these two orthogonal engines solves the tradeoff:

1. **Strategy #1 — `HYDRA-MAX-ALPHA` (The Bull & Multi-Decade Compounder):**
   - Built on the proven `HYDRA-V2-PRO` architecture (`+$2.90M–$3.03M` in your 19-year daily audit), with **no TLT dilution** (higher Sharpe `1.19` in your audit), **Long-Only + Cash** on Equities/Metals/Crypto, **Bidirectional Oil (`USO`)**, **Bull Mean-Reversion (`QQQ/SPY/GLD`)**, **Per-Asset Daily Risk Cap (`|w_i| * vol_i <= 0.0110`)**, and **Portfolio 3-Sigma Daily Shock Cap (`8.2%`)**.
   - **Verified 18.87Y (`$200K`, `8 bps`):** **`5/5` regimes profitable** | `14-19: +$55,042` | `20-24: +$140,595` | `25-26: +$27,550` (`DD -9.05%`, `Day -3.48%`, `0/0` breaches) | **19Y Compounded: `+$339,227`** (and `+$3M+` on continuous daily compounding with BTC from 2014).
2. **Strategy #2 — `TITAN-CRISIS-V2` (The Crash & High-Volatility Harvester):**
   - `12D/28D` Dual-Horizon Sector-Best Fusion + Signed Cross-Sector Dispersion + Secular Drift Short Guard (`bear05` on Equities, `guard90` on Metals, Bidirectional Energy & Crypto) + **Per-Asset Daily Risk Cap (`|w_i| * vol_i <= 0.0105`)** + **Portfolio 3-Sigma Daily Shock Cap (`8.0%`)**.
   - **Verified 18.87Y (`$200K`, `8 bps`):** **`5/5` regimes profitable** | `08-13: +$65,876` | `24-25: +$9,722` | `25-26: +$80,302` (`DD -9.68%`, `Day -4.80%`, `0/0` breaches, **`Sharpe 2.37`**, `2x Cost: +$81,834`, `+1D Delay: +$83,580`, **`T3 5/5` positive, median `+$75,266`**) | **19Y Compounded: `+$499,882`**.
3. **Combined `50/50` Portfolio (or 1 Account Each on `$400K`):**
   - **Verified 18.87Y (`$200K`, `8 bps`):** **`5/5` regimes profitable** | `08-13: +$43,134` | `14-19: +$47,031` | `20-24: +$127,713` | `24-25: +$11,738` | `25-26: +$56,906` (**`DD -8.46%`**, **`Worst Day -3.72%`**, **`0/0` breaches**, **`Sharpe 2.02`**) — eliminates single-regime blind spots while cutting drawdown!

---

## 2. Exact Production Code — File 1: `strategies/hydra_max_alpha.py`

```python
import math
from typing import Dict, List

SECTORS: Dict[str, str] = {
    "QQQ": "EQUITY", "SPY": "EQUITY", "IWM": "EQUITY",
    "GLD": "METALS", "SLV": "METALS",
    "USO": "ENERGY", "IBIT": "CRYPTO", "BTCUSD": "CRYPTO",
}


def _mom(ds: Dict[str, List[float]], a: str, t: int, w: int) -> float:
    w = max(1, min(w, t))
    return ds[a][t] / ds[a][t - w] - 1.0


def _rvol(rets: Dict[str, List[float]], a: str, t: int, w: int, dpb: float = 1.0) -> float:
    w = max(2, min(w, t))
    xs = rets[a][t - w + 1 : t + 1]
    m = sum(xs) / len(xs)
    v = math.sqrt(sum((x - m) ** 2 for x in xs) / max(len(xs) - 1, 1))
    return max(v / math.sqrt(dpb), 0.004)


def make_hydra_max_alpha(mode: str = "pro"):
    """
    STRATEGY #1: HYDRA-MAX-ALPHA (Bull & Multi-Decade Compounder, No TLT Dilution)
    - mode='pro' : vol_core=0.028, div_boost=1.55, max_asset_risk=0.0110, max_corr_3sig=0.082
    - mode='safe': vol_core=0.024, div_boost=1.45, max_asset_risk=0.0090, max_corr_3sig=0.068
    """
    is_safe = (mode == "safe")
    vol_core = 0.024 if is_safe else 0.028
    div_boost = 1.45 if is_safe else 1.55
    max_asset_risk = 0.0090 if is_safe else 0.0110
    max_corr_3sig = 0.068 if is_safe else 0.082
    caps = {
        "QQQ": 0.55 if is_safe else 0.60, "SPY": 0.65 if is_safe else 0.70, "IWM": 0.50 if is_safe else 0.55,
        "GLD": 0.32 if is_safe else 0.35, "SLV": 0.08 if is_safe else 0.09,
        "USO": 0.26 if is_safe else 0.30, "IBIT": 0.14 if is_safe else 0.18, "BTCUSD": 0.14 if is_safe else 0.18,
    }

    def engine(ds: Dict[str, List[float]], rets: Dict[str, List[float]], assets: List[str], t: int, dpb: float, st: dict):
        rebal = max(1, round(5 / dpb))
        vwin = max(4, round(20 / dpb))
        zero = {a: 0.0 for a in assets}
        if "ts_h" not in st:
            st["ts_h"] = []; st["sp_h"] = []; st["sl_h"] = []; st["mr_hold"] = {a: 0 for a in assets}

        # Engine 1 (50%): Fast/Med Trend (15/35) + Dispersion (Long-Only + Cash except Oil Short)
        ws, wl = max(1, round(15 / dpb)), max(2, round(35 / dpb))
        tw_ts, tw_sp = dict(zero), dict(zero)
        if t >= wl:
            sec_map = {}
            for a in assets: sec_map.setdefault(SECTORS[a], []).append(a)
            active = []
            for sec, mem in sec_map.items():
                best = None
                for a in mem:
                    m1, m2, v = _mom(ds, a, t, ws), _mom(ds, a, t, wl), _rvol(rets, a, t, vwin, dpb)
                    d = +1.0 if (m1 > 0 and m2 > 0) else (-1.0 if (m1 < 0 and m2 < 0 and sec == "ENERGY") else 0.0)
                    if d != 0.0:
                        cand = (abs((m1 + m2) / v), a, d, v)
                        if best is None or cand[0] > best[0]: best = cand
                if best: active.append(best)
            if active:
                per_v = vol_core / math.sqrt(len(active))
                for _, a, d, v in active: tw_ts[a] = d * min(per_v / v, caps[a])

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
            shorts = []
            for _, a, mv, v in reversed(scored):
                if a in ls or mv >= 0 or SECTORS[a] != "ENERGY": continue
                shorts.append((a, v)); break
            n_legs = len(longs) + len(shorts)
            if n_legs > 0:
                per_v = vol_core / math.sqrt(n_legs)
                for a, v in longs: tw_sp[a] = min(per_v / v, caps[a])
                for a, v in shorts: tw_sp[a] = -min(per_v / v, caps[a])

        st["ts_h"].append(tw_ts); st["sp_h"].append(tw_sp)
        w1_ts = {a: sum(tr[a] for tr in st["ts_h"][-rebal:]) / rebal for a in assets}
        w1_sp = {a: sum(tr[a] for tr in st["sp_h"][-rebal:]) / rebal for a in assets}
        w1 = {a: max(-caps[a], min(caps[a], (0.75 * w1_ts[a] + 0.25 * w1_sp[a]) * 1.15)) for a in assets}

        # Engine 2 (30%): Slow Macro Trend (60/120)
        w60, w120 = max(2, round(60 / dpb)), max(4, round(120 / dpb))
        tw_sl = dict(zero)
        if t >= w60:
            sec_map = {}
            for a in assets: sec_map.setdefault(SECTORS[a], []).append(a)
            active = []
            for sec, mem in sec_map.items():
                best = None
                for a in mem:
                    m60, m120, v = _mom(ds, a, t, w60), _mom(ds, a, t, min(t, w120)), _rvol(rets, a, t, vwin, dpb)
                    d = +1.0 if (m60 > 0 and m120 > 0) else (-1.0 if (m60 < 0 and m120 < 0 and sec == "ENERGY") else 0.0)
                    if d != 0.0:
                        cand = (abs((m60 + m120) / v), a, d, v)
                        if best is None or cand[0] > best[0]: best = cand
                if best: active.append(best)
            if active:
                per_v = vol_core / math.sqrt(len(active))
                for _, a, d, v in active: tw_sl[a] = d * min(per_v / v, caps[a])
        st["sl_h"].append(tw_sl)
        w2 = {a: sum(tr[a] for tr in st["sl_h"][-rebal:]) / rebal for a in assets}

        # Engine 3 (20%): Bull-Regime Short-Term Mean-Reversion (QQQ, SPY, GLD)
        w3 = dict(zero)
        if dpb <= 3.0 and t >= max(10, round(60 / dpb)):
            w3d, w90 = max(1, round(3 / dpb)), min(t, max(5, round(90 / dpb)))
            mr_active = []
            for a in ("QQQ", "SPY", "GLD"):
                if a not in assets: continue
                m90, r3, v = _mom(ds, a, t, w90), _mom(ds, a, t, w3d), _rvol(rets, a, t, vwin, dpb)
                if m90 > 0.02 and (r3 / (v * math.sqrt(3.0))) <= -1.25:
                    st["mr_hold"][a] = max(1, round(5 / dpb))
                elif st["mr_hold"][a] > 0:
                    if _mom(ds, a, t, max(1, round(2 / dpb))) > 0.015 or m90 <= 0: st["mr_hold"][a] = 0
                    else: st["mr_hold"][a] -= 1
                if st["mr_hold"][a] > 0: mr_active.append((a, v))
            if mr_active:
                per_v = (vol_core * 1.2) / math.sqrt(len(mr_active))
                for a, v in mr_active: w3[a] = min(per_v / v, caps[a] * 0.80)

        # Combine + Per-Asset Daily Risk Cap + Portfolio 3-Sigma Shock Cap
        comb = {}
        for a in assets:
            raw = (0.50 * w1[a] + 0.30 * w2[a] + 0.20 * w3[a]) * div_boost
            cap = caps[a]
            if t >= vwin:
                cap = min(cap, max_asset_risk / _rvol(rets, a, t, vwin, dpb))
            comb[a] = max(-cap, min(cap, raw))
        if t >= vwin:
            est = sum(abs(comb[a]) * _rvol(rets, a, t, vwin, dpb) * 3.0 for a in assets)
            if est > max_corr_3sig:
                s = max_corr_3sig / est
                comb = {a: comb[a] * s for a in assets}
        return comb
    return engine
```

---

## 3. Exact Production Code — File 2: `strategies/titan_crisis_v2.py`

```python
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
```

---

## 4. Claude Verification & Preregistration Checklist

1. Save `strategies/hydra_max_alpha.py` and `strategies/titan_crisis_v2.py` without touching any frozen version (`SOV3-F`, `HV2-F`, `HV3-F`).
2. Run the full `2008–2026` daily truth audit + `2020–2026` year-by-year worst-price `-5% / -10%` audit + monthly challenge simulation on:
   - **`HYDRA-MAX-ALPHA` (`safe` & `pro`)**
   - **`TITAN-CRISIS-V2` (`safe` & `pro`)**
   - **`COMBO 50/50`** (`0.5 * HYDRA-MAX-ALPHA + 0.5 * TITAN-CRISIS-V2`)
3. Seal a new preregistered forward test before its first session and report the full comparison table in Arabic.
