"""SOVEREIGN_APEX_6: the owner's specification of 2026-12-16, written as given. Research only: no record follows it
and no account trades it.

Six markets: SPY (US500), QQQ (USTEC), GLD (XAUUSD), SLV (XAGUSD), USO (USOIL), IBIT (BTCUSD). TLT and IWM are always
0.0. The weight decided at close t reads closes up to t only.

    W_final[a] = 0.80 * W_hydra_pro[a] + 0.25 * W_allweather[a] + 0.25 * W_rsi2[a]

- W_hydra_pro: make_hydra_v2("pro") from research/external/hydra-v2/hydra_v2.py, unchanged, with TLT and IWM zeroed.
- W_allweather: SPY, GLD, USO from t >= 60, rebalanced only on the first session of each calendar month,
  w = min(0.004 / vol(a, t), 0.35), held in between.
- W_rsi2: SPY, QQQ, GLD from t >= 200. Enter long when C > SMA200 and RSI(2) < 10; leave when C > SMA5 or
  C < SMA200. For the N assets held, w = min((0.010 / sqrt(N)) / vol(a, t), 0.30).
- vol(a, t) = max(std(r[t-4..t], ddof=1), std(r[t-19..t], ddof=1), 0.004).

The drawdown throttle (x0.25 / x0.50 / x0.75 at -7.5% / -5.5% / -4.0%) and the daily stop at -3.4% act on an account,
not on prices, so they live in the account that follows the weights: apply_drawdown_throttle() below, and the stop
in research/results' replay of this rule.
"""

from __future__ import annotations

import importlib.util
import math
from pathlib import Path

MARKETS = ("SPY", "QQQ", "GLD", "SLV", "USO", "IBIT")
ZEROED = ("TLT", "IWM")
MIX = (0.80, 0.25, 0.25)  # hydra-pro, all-weather, rsi2: as specified (they add to 1.30)
THROTTLE = ((-0.075, 0.25), (-0.055, 0.50), (-0.040, 0.75))
DAILY_STOP = -0.034
_HV2 = Path(__file__).resolve().parents[1] / "external" / "hydra-v2" / "hydra_v2.py"


def _load_hydra_v2():
    spec = importlib.util.spec_from_file_location("hydra_v2_for_apex6", _HV2)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _std(xs: list[float]) -> float:
    n = len(xs)
    if n < 2:
        return 0.0
    m = sum(xs) / n
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1))


def vol(rets: dict, a: str, t: int) -> float:
    """max(std(r[t-4..t]), std(r[t-19..t]), 0.004), sample deviations, from returns up to t."""
    r = rets[a]
    return max(_std(r[max(0, t - 4):t + 1]), _std(r[max(0, t - 19):t + 1]), 0.004)


def rsi2(c: list[float], t: int) -> float:
    d1, d2 = c[t] - c[t - 1], c[t - 1] - c[t - 2]
    g = (max(d1, 0.0) + max(d2, 0.0)) / 2.0
    lo = (max(-d1, 0.0) + max(-d2, 0.0)) / 2.0
    return 100.0 if lo == 0 else 100.0 - 100.0 / (1.0 + g / lo)


def apply_drawdown_throttle(weights: dict, drawdown: float) -> dict:
    """At a close: x0.25 at or below -7.5%, x0.50 at or below -5.5%, x0.75 at or below -4.0%; it only scales down."""
    scale = next((s for level, s in THROTTLE if drawdown <= level), 1.0)
    return {a: w * scale for a, w in weights.items()}


def make_sovereign_apex_6(days: list[str]):
    """The engine, called as engine(ds, rets, assets, t, dpb, st) like every rule here. `days` are the panel's dates,
    needed only to see a new calendar month."""
    hv = _load_hydra_v2()
    hydra = hv.make_hydra_v2("pro")

    def engine(ds, rets, assets, t, dpb, st):
        hs = st.setdefault("hydra", {})
        wh = hydra(ds, rets, assets, t, dpb, hs)
        out = {a: 0.0 for a in assets}

        aw = st.setdefault("aw", {})
        month = days[t][:7]
        if t >= 60 and st.get("aw_month") != month:
            st["aw_month"] = month
            aw.clear()
            for a in ("SPY", "GLD", "USO"):
                if a in assets:
                    aw[a] = min(0.004 / vol(rets, a, t), 0.35)

        hold = st.setdefault("hold", {})
        if t >= 200:
            for a in ("SPY", "QQQ", "GLD"):
                if a not in assets:
                    continue
                c = ds[a]
                sma200 = sum(c[t - 199:t + 1]) / 200.0
                sma5 = sum(c[t - 4:t + 1]) / 5.0
                if hold.get(a):
                    if c[t] > sma5 or c[t] < sma200:
                        hold[a] = False
                elif c[t] > sma200 and rsi2(c, t) < 10.0:
                    hold[a] = True
        active = [a for a, h in hold.items() if h]
        rs = {}
        if active:
            per_v = 0.010 / math.sqrt(len(active))
            rs = {a: min(per_v / vol(rets, a, t), 0.30) for a in active}

        for a in assets:
            if a in ZEROED or a not in MARKETS:
                continue
            out[a] = MIX[0] * float(wh.get(a, 0.0)) + MIX[1] * aw.get(a, 0.0) + MIX[2] * rs.get(a, 0.0)
        return out

    return engine
