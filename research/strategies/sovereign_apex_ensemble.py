"""SOVEREIGN_APEX_ENSEMBLE (65% SOVEREIGN_APEX_6 + 35% HYDRA_V2_SAFE on 6 native MT5 markets).

Strictly causal, zero-lookahead 6-market strategy designed for BrightFunded, CTI, and Exness:
    MARKETS = ("SPY", "QQQ", "GLD", "SLV", "USO", "IBIT")
    ZEROED  = ("TLT", "IWM")  # Always 0.0 (not available on BrightFunded / Exness)

Formula at close t (reads closes up to t only):
    W_final[a] = 0.65 * W_apex_6[a] + 0.35 * W_hydra_safe_6[a]

Account-level protections (applied in execution / replay layer):
    - Drawdown throttle at close t:
        dd <= -7.5% -> 0.25x
        dd <= -5.5% -> 0.50x
        dd <= -4.0% -> 0.75x
    - Intraday emergency daily stop:
        DAILY_STOP = -0.034 (-3.4% floating daily loss -> flatten all positions for the rest of the day)
    - Always enforce demo_only=True until explicitly approved by the owner.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

MARKETS = ("SPY", "QQQ", "GLD", "SLV", "USO", "IBIT")
ZEROED = ("TLT", "IWM")
ENSEMBLE_MIX = (0.65, 0.35)  # 65% SOVEREIGN_APEX_6, 35% HYDRA_V2_SAFE (6-market)
THROTTLE = ((-0.075, 0.25), (-0.055, 0.50), (-0.040, 0.75))
DAILY_STOP = -0.034

_HERE = Path(__file__).resolve().parent
_APEX6_PATH = _HERE / "sovereign_apex_6.py"
_HV2_PATH = _HERE.parent / "external" / "hydra-v2" / "hydra_v2.py"


def _load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, str(path))
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not load module {name} from {path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def apply_drawdown_throttle(weights: dict, drawdown: float) -> dict:
    """Scale weights down smoothly at close t based on current equity drawdown."""
    scale = next((s for level, s in THROTTLE if drawdown <= level), 1.0)
    return {a: float(w) * scale for a, w in weights.items()}


def make_sovereign_apex_ensemble(days: list[str]):
    """Build the 65/35 ensemble engine with standard signature engine(ds, rets, assets, t, dpb, st)."""
    apex_mod = _load_module(_APEX6_PATH, "sovereign_apex_6_for_ensemble")
    hv2_mod = _load_module(_HV2_PATH, "hydra_v2_for_ensemble")

    apex_engine = apex_mod.make_sovereign_apex_6(days)
    hydra_safe = hv2_mod.make_hydra_v2("safe")

    def engine(ds, rets, assets, t, dpb, st):
        st_apex = st.setdefault("apex6", {})
        st_hyd = st.setdefault("hydra_safe", {})

        w_apex = apex_engine(ds, rets, assets, t, dpb, st_apex)
        w_hyd = hydra_safe(ds, rets, assets, t, dpb, st_hyd)

        out = {a: 0.0 for a in assets}
        for a in assets:
            if a in ZEROED or a not in MARKETS:
                continue
            out[a] = ENSEMBLE_MIX[0] * float(w_apex.get(a, 0.0)) + ENSEMBLE_MIX[1] * float(w_hyd.get(a, 0.0))
        return out

    return engine