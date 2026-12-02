"""HYDRA-V3: HYDRA-V2 (research/external/hydra-v2/hydra_v2.py, the owner's handoff of 2026-11-30, imported unchanged)
with one change, a cap on each market's daily risk.

The change, decided on 2026-12-02 before any backtest of it was run: after HYDRA-V2's engine has made its weights
(its caps and its portfolio 3-sigma guard included), no single market may take more than a third of the portfolio's
daily 3-sigma budget:

    |w_a| * sigma_a * 3  <=  max_corr_3sig / 3

where sigma_a is HYDRA-V2's own 20-session volatility estimate (its _rvol) and max_corr_3sig is HYDRA-V2's own budget
for the mode (5.5% safe, 6.5% pro). A weight above it is cut to it; nothing is moved elsewhere, so the book's risk
can only fall, and HYDRA-V2's guard still holds. It applies from the session the guard does (20 sessions in).

Why this change, and why one: the owner asked on 2026-12-02 for the weaknesses to be fixed. The audits found that
every setting held one market (the oil short) at 14% to 28% of the account, so a single market's move could carry
the day. A per-market risk cap is a general rule of risk control, not fitted to that day: with a third of the budget
each, at least three markets are needed to use all of it. Nothing else of HYDRA-V2 changes.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

V2_PATH = Path(__file__).resolve().parents[2] / "external" / "hydra-v2" / "hydra_v2.py"
_spec = importlib.util.spec_from_file_location("hydra_v2_for_v3", V2_PATH)
V2 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(V2)

#: HYDRA-V2's own portfolio 3-sigma budgets (its make_hydra_v2: 0.055 safe, 0.065 pro), restated here because they
#: are local to its factory; tests/unit/test_hydra_v3.py checks that they still match its code
BUDGET = {"safe": 0.055, "pro": 0.065}
SHARE = 1.0 / 3.0  # the most of the daily budget any one market may take


def make_hydra_v3(mode: str = "safe"):
    v2 = V2.make_hydra_v2(mode)
    cap3 = BUDGET["safe" if mode == "safe" else "pro"] * SHARE

    def engine(ds, rets, assets, t, dpb, st):
        w = v2(ds, rets, assets, t, dpb, st)
        vwin = max(4, round(20 / dpb))
        if t < vwin:
            return w
        out = {}
        for a in assets:
            limit = cap3 / (V2._rvol(rets, a, t, vwin, dpb) * 3.0)
            out[a] = max(-limit, min(limit, w[a]))
        return out

    return engine
