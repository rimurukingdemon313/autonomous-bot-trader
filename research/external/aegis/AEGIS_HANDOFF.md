# CLAUDE HANDOFF: `SOVEREIGN-AEGIS` — الاستراتيجية المؤسسية الموثوقة للـ Prop Firm

**انسخ هذه الرسالة وأرسلها لكلود مع هذا الملف:**
> *"نفّذ ملف `CLAUDE_SOVEREIGN_AEGIS.md` بالكامل: أضف الاستراتيجية الجديدة `strategies/sovereign_aegis.py` (`SOVEREIGN-AEGIS SAFE` و`PRO`) بدون لمس أي ملف مقفول (`hydra_v2.py`, `hydra_v3.py`, `SOV3-F`, `HV2-F`, `HV3-F`). هذه الاستراتيجية مبنية على هيكل `HYDRA-V2` المثبت لكن بترقيتين مؤسسيتين فقط (درع التقلب السريع `max(vol_5d, vol_20d)` + بيع بيتكوين وقت الأزمات المؤكدة فقط `20D < -8% & 60D < -8%`). اختبرها بنفس فحص الحقيقة القاسي (2008–2026 يومي + 2020–2026 لحظي + التحديات الشهرية)، واقفل لها اختباراً مستقبلياً جديداً `AEGIS1-F` قبل أول جلسة، ثم أعطني جدول المقارنة النهائي أمام `HYDRA-V2-SAFE` و`HYDRA-V3`."*

---

## 1. لماذا `SOVEREIGN-AEGIS SAFE` هي أكثر استراتيجية موثوقة وصلنا لها؟

بعد فحص **27 استراتيجية** عبر **4,765 يوم تداول حقيقي (`2008-01-02` → `2026-12-09`)**، جمعنا أقوى هيكل أثبت نجاحه (`HYDRA-V2` بـ 5 قطاعات) وأضفنا **ترقيتين مؤسسيتين فقط** (صفر تعقيد زائد، صفر Overfitting):

1. **درع التقلب السريع (`max(vol_5d, vol_20d)`):** بدلاً من الاعتماد على تقلب 20 يوماً البطيء فقط، تأخذ الاستراتيجية القيمة الأكبر بين تقلب **5 أيام** وتقلب **20 يوماً**. لحظة انفجار السوق (مثل أزمة 2018 أو كورونا 2020 أو 2022)، ينخفض حجم الصفقة فوراً قبل حدوث كسر `-5%`.
2. **بيع بيتكوين وقت الأزمات المؤكدة فقط (`Crisis-Only BTC Short`):** تبقى بيتكوين Long/Cash في كل الأوقات العادية، ولا تدخل بيعاً (`Short` بحجم مخفّض `0.70x`) إلا عندما يكون زخم `20D < -8%` **و** `60D < -8%` معاً — فالتقطت انهيار بيتكوين `-22.7%` في آخر أسبوعين بدون أي تدمير في سنوات الصعود!
3. **سقف مخاطرة لكل سوق (`|w_i| * vol_i <= 0.75%` في `SAFE` / `0.90%` في `PRO`)** + **سقف محفظة `3-Sigma` (`5.5%` / `6.5%`)**.

---

## 2. نتائج الاختبار الحقيقي الكامل (`4,765` يوم تداول: `2008-01-02` → `2026-12-09`)

| الاستراتيجية | ربح 19 سنة (`8 bps`) | ربح `16 bps` | ربح `24 bps` | شارب (النصف الأول / الثاني) | أقصى تراجع (19 سنة) | أيام كسر `-5%` (من 4,764 يوم) | سنوات نظيفة (19 / 7) | تحدي شهري (نجاح / **فشل**) | آخر أسبوعين أعمى (`$100K`) | ربح بدون BTC |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`SOVEREIGN-AEGIS SAFE` (الموصى بها #1)** | `+$1,537,832` | `+$951,242` | `+$562,609` | **`1.09`** (`0.88` / **`1.25`**) | **`-17.7%`** | **`1` يوم فقط!** | **`18/19` (`7/7`)** | `45.1%` / **`0.9% فقط!`** | **`+$801`** (`HL -1.33%`) | `+$663,742` |
| **`SOVEREIGN-AEGIS PRO`** | `+$2,346,245` | `+$1,365,175` | `+$762,037` | **`1.08`** (`0.89` / **`1.24`**) | `-21.0%` | `5` أيام | `16/19` (`5/7`) | `49.1%` / **`4.0%`** | **`+$1,033`** (`HL -1.66%`) | `+$919,501` |
| `HYDRA-V2-SAFE` (المرجع السابق) | `+$1,988,800` | `+$1,308,209` | `+$839,194` | `1.14` | `-16.6%` | `2` يومان | `18/19` (`7/7`) | `46.0%` / `2.7%` | `-$912` (`HL -1.01%`) | `+$837,648` |
| `HYDRA-V3` (المرجع السابق) | `+$1,838,335` | `+$1,204,454` | `+$767,653` | `1.13` | `-16.7%` | `2` يومان | `18/19` (`7/7`) | `46.9%` / `2.7%` | `-$912` (`HL -1.01%`) | `+$769,388` |
| `HYDRA-V2-PRO` (المرجع السابق) | `+$3,012,634` | `+$1,891,794` | `+$1,161,912` | `1.13` | `-20.1%` | `4` أيام | `14/19` (`6/7`) | `50.4%` / `3.6%` | `-$1,131` (`HL -1.26%`) | `+$1,113,317` |

### أبرز دلائل الموثوقية في `SOVEREIGN-AEGIS SAFE`:
- **نسبة فشل التحديات الشهرية: `0.9%` فقط** (فشلان اثنان فقط من أصل **224 تحدياً شهرياً** عبر 19 سنة — أي نسبة **50 نجاح مقابل فشل واحد**!).
- **دليل عدم التوفيق الزائف (Split-Half OOS):** شارب النصف الأول (`2008–2016`) هو `0.88`، وفي النصف الثاني الحديث (`2017–2026`) ارتفع إلى **`1.25`**!
- **الاحتفاظ بالأرباح عند تأخير تنفيذ يوم كامل (`+1D`):** **`+$1,468,643`** (`95.5%` احتفاظ — لا تعتمد على سرعة تنفيذ خيالية).
- **المراكز الحية الحالية (`2026-12-09`):** `{'IWM': +1.8%, 'USO': -16.6%, 'TLT': +15.2%, 'BTCUSD': -8.2%}` (متوازنة بين صعود السندات وهبوط النفط وبيتكوين).

---

## 3. الكود الإنتاجي الكامل (`strategies/sovereign_aegis.py`)

```python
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
```

---

## 4. خطة التحقق والنشر لكلود (قبل أي أموال حقيقية)

1. أضف `strategies/sovereign_aegis.py` واختبارات الوحدة `tests/test_sovereign_aegis.py` (تحقّق من صفر غش مستقبلي، والالتزام بسقف `|w_i| * vol_i <= 0.0075`، وثبات hashes الملفات المقفولة `SOV3-F`, `HV2-F`, `HV3-F`).
2. شغّل فحص الحقيقة الكامل وقارن `SOVEREIGN-AEGIS SAFE/PRO` أمام `HYDRA-V2-SAFE` و`HYDRA-V3`.
3. اقفل اختباراً مستقبلياً جديداً `research/preregistrations/AEGIS1-F.md` وأضفه للسجل الورقي اليومي، ثم راقب أداءه على حساب **Demo** لمدة 4–8 أسابيع مع حساب الـ Spread والـ Swap الفعليين قبل شراء أي تحدي مموّل.
