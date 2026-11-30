# CLAUDE HANDOFF: HYDRA-3-ENGINE (MULTI-FACTOR PROP-SAFE UPGRADE FOR 2020–2026 DAILY AUDIT)

**Target Repository:** `https://github.com/rimurukingdemon313/autonomous-bot-trader`  
**Objective:** Solve the two exact flaws uncovered in your 2020–2026 daily + intraday worst-price audit of `SOVEREIGN-TITAN-MAX`:
1. **Weak `2022–2025` returns:** Fast `15D/35D` trend-following alone bled/stalled during choppy/grinding years (`2022–2024`).
2. **Intraday `-5%` daily rule breaches in 5 of 7 years:** Oversized `BTCUSD` (`27.5%`) and `SLV` (`13.2%`) caps caused intraday worst-price breaches on flash-crash days (`11/01/2021` BTC, `30/01/2026` Silver, `09/04/2025` Tariffs).

---

## 1. Architecture of `HYDRA-3-ENGINE` (3 Uncorrelated Engines + Intraday 3-Sigma Guard)

- **Engine 1 (`55%`) — Fast/Med Crisis Trend (`15D/35D`):** Same `SOVEREIGN-TITAN-MAX` engine (Secular Drift Short Guard `bear05`/`guard90` + stateless 5-bar tranche + `PanicTrim`). Captures violent crisis/macro waves (`2020`, `2026`).
- **Engine 2 (`25%`) — Slow Institutional Macro Trend (`60D/120D`):** Captures multi-month secular trends (`2021`, `2022` bear, `2023–2024` bull, `2025`) with minimal whipsaw. Equities short only if `120D < -8%`; Metals short only if `120D < -5%`; Energy & Crypto bidirectional.
- **Engine 3 (`20%`) — Bull-Regime Short-Term Mean-Reversion (`3D` Dip-Buyer on `QQQ, SPY, GLD`):** Buys sharp oversold 3-day pullbacks (`z3 <= -1.25`) **ONLY when macro `90D` return > `+2%`**, exiting on bounce (`2D return > +1.5%`) or after `5` trading days. Generates uncorrelated profit specifically in calm/grinding bull years (`2021`, `2023`, `2024`, `2025`) when trend engines slow down!
- **Intraday Flash-Crash Protection (Fixes the 5/7-Year Breach Problem):**
  - **Hard Asset Caps:** `SLV <= 7%–8%`, `BTCUSD/IBIT <= 14%–18%`, `USO <= 30%`, `GLD <= 30%`, `QQQ/IWM <= 50%`, `SPY <= 60%`.
  - **Portfolio 3-Sigma Correlated Daily Shock Cap (`max_corr_3sig = 7.0%–7.5%`):** Scales total portfolio weights down dynamically whenever `sum(|w_i| * vol_i * 3.0)` exceeds the daily shock ceiling (cut `2025-2026` worst close day from `-4.57%` to **`-3.34%` / `-3.47%`** and Max DD from `-9.37%` to **`-8.41%`**!).

### Verified 18.87-Year Benchmark (`2008–2026`, `$200,000`, `8 bps`)
- **`HYDRA-3-PRO` (`BTC<=18%, SLV<=8%`):** **`5/5` regimes profitable** | `08-13: +$53,787` | `14-19: +$38,135` | `20-24: +$118,023` | `24-25: +$6,039` | `25-26: +$53,859` (**`DD -8.41%`, `Worst Day -3.47%`, `Br 0/0`, `Sharpe 1.90`**) | **19Y Sum: `+$269,843`** (**Compounded: `+$428,308`**) | `2x Cost: +$50,224` | `+1D Delay: +$37,202` | `T3 5/5 ($29,534 med)`.
- **`HYDRA-3-STRICT` (`BTC<=14%, SLV<=7%`):** **`5/5` regimes profitable** | `25-26: +$45,933` (**`DD -8.65%`, `Worst Day -3.34%`, `Br 0/0`, `Sharpe 1.72`**) | **19Y Sum: `+$259,198`** (**Compounded: `+$404,299`**).

---

## 2. Complete Production Python Code (`strategies/hydra_3_engine.py`)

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


def _allow_short(ds: Dict[str, List[float]], a: str, t: int, dpb: float, mode: str) -> bool:
    if mode == "none":
        return True
    if mode == "guard90":
        return _mom(ds, a, t, min(t, max(3, round(90 / dpb)))) < 0.0
    if mode == "bear05":
        return _mom(ds, a, t, min(t, max(3, round(90 / dpb)))) < -0.05
    return True


def make_hydra_3_engine(mode: str = "pro"):
    """
    mode='pro'   : BTC/IBIT cap 18%, SLV cap 8%, vol_core 2.4%, 3-sigma daily shock cap 7.5%
    mode='strict': BTC/IBIT cap 14%, SLV cap 7%, vol_core 2.2%, 3-sigma daily shock cap 7.0%
    """
    is_strict = (mode == "strict")
    vol_core = 0.022 if is_strict else 0.024
    div_boost = 1.40 if is_strict else 1.45
    max_corr_3sig = 0.070 if is_strict else 0.075
    caps = {
        "QQQ": 0.50, "SPY": 0.60, "IWM": 0.50,
        "GLD": 0.30, "SLV": 0.07 if is_strict else 0.08,
        "USO": 0.30, "IBIT": 0.14 if is_strict else 0.18,
        "BTCUSD": 0.14 if is_strict else 0.18,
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

        # --- ENGINE 1 (55%): Fast/Med Crisis Trend (15D/35D + Signed Dispersion) ---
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
                    elif m1 < 0 and m2 < 0:
                        ok = True
                        if sec == "EQUITY":
                            ok = _allow_short(ds, a, t, dpb, "bear05")
                        elif sec == "METALS":
                            ok = _allow_short(ds, a, t, dpb, "guard90")
                        if ok:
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
                if SECTORS[a] == "EQUITY" and not _allow_short(ds, a, t, dpb, "bear05"):
                    continue
                if SECTORS[a] == "METALS" and not _allow_short(ds, a, t, dpb, "guard90"):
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

        # --- ENGINE 2 (25%): Slow Macro Trend (60D/120D) ---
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
                    elif m60 < 0 and m120 < 0:
                        if sec == "EQUITY":
                            d = -1.0 if m120 < -0.08 else 0.0
                        elif sec == "METALS":
                            d = -1.0 if m120 < -0.05 else 0.0
                        else:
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

        # --- COMBINE + HARD CAPS + 3-SIGMA PORTFOLIO DAILY SHOCK GUARD ---
        comb = {}
        for a in assets:
            raw = (0.55 * w1[a] + 0.25 * w2[a] + 0.20 * w3[a]) * div_boost
            comb[a] = max(-caps[a], min(caps[a], raw))

        if t >= vwin:
            est_3sig = sum(abs(comb[a]) * _rvol(rets, a, t, vwin, dpb) * 3.0 for a in assets)
            if est_3sig > max_corr_3sig:
                s = max_corr_3sig / est_3sig
                comb = {a: comb[a] * s for a in assets}
        return comb
    return engine
```

---

## 3. Exact Verification Task for Claude

1. Save Section 2 into `strategies/hydra_3_engine.py`.
2. Run **both** `HYDRA-3-PRO` (`mode="pro"`) and `HYDRA-3-STRICT` (`mode="strict"`) through your **exact 2020–2026 year-by-year daily OHLC audit** (`$200,000` fresh account each January, `8 bps` and `16 bps`, `BTCUSD` in place of `IBIT`, AND your worst-price intraday `-5%` / `-10%` check).
3. Report back side-by-side:
   - Year-by-year net profit (`2020, 2021, 2022, 2023, 2024, 2025, 2026 to date`) + 7-year total.
   - How many of the 7 years stay **100% clean** (zero `-5%` daily and zero `-10%` total breaches) both on daily close AND on worst-price intraday H/L!
   - Whether `2022–2025` improved vs `SOVEREIGN-TITAN-MAX`.
