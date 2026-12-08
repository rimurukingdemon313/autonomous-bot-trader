"""The owner's two handoffs of 2026-12-08, as received, made runnable without editing them.

- research/external/top2/: HYDRA-MAX-ALPHA and TITAN-CRISIS-V2, each in a safe and a pro mode, and their 50/50 blend;
- research/external/apex-one/: SOVEREIGN-APEX-ONE, in a safe and a pro mode.

The modules are the handoffs' own code blocks. TITAN-CRISIS-V2's file imports `strategies.hydra_max_alpha`, so that
name is bound to the received file before it runs. The 50/50 blend is the handoff's own definition
(0.5 x HYDRA-MAX-ALPHA + 0.5 x TITAN-CRISIS-V2, in the same mode), each half keeping its own state. Nothing here
sizes, shields or trades anything: an engine returns weights, as the handoffs wrote it.
"""

from __future__ import annotations

import importlib.util
import sys
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOP2 = ROOT / "research" / "external" / "top2"
APEX = ROOT / "research" / "external" / "apex-one"
FILES = {"hydra_max_alpha": TOP2 / "strategies" / "hydra_max_alpha.py",
         "titan_crisis_v2": TOP2 / "strategies" / "titan_crisis_v2.py",
         "sovereign_apex_one": APEX / "strategies" / "sovereign_apex_one.py"}
SETTINGS = ("HYDRA-MAX-ALPHA-SAFE", "HYDRA-MAX-ALPHA-PRO", "TITAN-CRISIS-V2-SAFE", "TITAN-CRISIS-V2-PRO",
            "COMBO-50/50-SAFE", "COMBO-50/50-PRO", "SOVEREIGN-APEX-ONE-SAFE", "SOVEREIGN-APEX-ONE-PRO")


def _load(name: str, path: Path) -> types.ModuleType:
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def modules() -> dict[str, types.ModuleType]:
    """The three received files, loaded fresh, under the package name their own imports use."""
    pkg = types.ModuleType("strategies")
    pkg.__path__ = [str(TOP2 / "strategies")]
    sys.modules["strategies"] = pkg
    return {k: _load(f"strategies.{k}", p) for k, p in FILES.items()}


def blend(make_a, make_b, share: float = 0.5):
    """share x A + (1 - share) x B, each engine with its own state."""
    def make():
        ea, eb = make_a(), make_b()

        def engine(ds, rets, assets, t, dpb, st):
            st.setdefault("a", {})
            st.setdefault("b", {})
            wa, wb = ea(ds, rets, assets, t, dpb, st["a"]), eb(ds, rets, assets, t, dpb, st["b"])
            return {a: share * wa[a] + (1.0 - share) * wb[a] for a in assets}
        return engine
    return make


def factories() -> dict:
    """Each setting's engine factory, keyed by the names the audit and any record use."""
    m = modules()
    hma, tcv, apex = m["hydra_max_alpha"], m["titan_crisis_v2"], m["sovereign_apex_one"]
    out = {}
    for mode in ("safe", "pro"):
        up = mode.upper()
        out[f"HYDRA-MAX-ALPHA-{up}"] = lambda mode=mode: hma.make_hydra_max_alpha(mode)
        out[f"TITAN-CRISIS-V2-{up}"] = lambda mode=mode: tcv.make_titan_crisis_v2(mode)
        out[f"COMBO-50/50-{up}"] = blend(lambda mode=mode: hma.make_hydra_max_alpha(mode),
                                         lambda mode=mode: tcv.make_titan_crisis_v2(mode))
        out[f"SOVEREIGN-APEX-ONE-{up}"] = lambda mode=mode: apex.make_sovereign_apex_one(mode)
    assert tuple(sorted(out)) == tuple(sorted(SETTINGS))
    return {k: out[k] for k in SETTINGS}
