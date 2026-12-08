"""The owner's handoffs of 2026-12-08 (research/external/top2/ and research/external/apex-one/) through the audit their
own checklists ask for, and through the carry rule fixed before any of their figures was computed
(research/external/top2/README.md, committed in a761ed6):

- one $200,000 account from 2008-01-02 to 2026-11-27, the days of the HYDRA-V2 and SOV3 audits, with bitcoin itself
  from 2014: net at 8, 16 and 24 bps, Sharpe ratio and its deflated value, the worst fall, the days that break 5% at
  the extremes, a day's delay, the account without bitcoin, attribution, placebo, the always-long control and the next
  open (the battery of scripts/sov3_truth.py and scripts/hydra_v2_truth.py);
- a fresh $200,000 account each January from 2020, read for a firm's rules on the closes and on the extremes
  (scripts/hydra_yearly.py);
- a challenge started on every 21st session since 2008 (8% target, 5% daily, 10% total, on the extremes);
- the handoffs' own five periods, as their figures were made (IBIT itself from 2024-11-01, to 2026-11-20);
- the bases, recomputed on the same bars as they are followed: HYDRA-V2 (safe, pro) with TLT and no shield,
  TITAN-ULTRA (eval) and SOVEREIGN-TITAN-MAX (eval) in their package's shield;
- the gates and the carry decision.

DESCRIPTIVE, on read data their designs have seen: it can find a rule false, never true.

    python3 -B scripts/new_rules_truth.py <history> <history_extra> <history_tlt> <out.json> [--placebo N]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts import hydra_v2_truth as hv  # noqa: E402
from scripts import hydra_yearly as hy  # noqa: E402
from scripts import new_rules as nr  # noqa: E402
from scripts import sov3_truth as tr  # noqa: E402
from scripts import sov3f  # noqa: E402
from scripts import sovereign_everything as ev  # noqa: E402
from scripts import sovereign_redteam as rt  # noqa: E402
from scripts import sovereign_v2_book as book  # noqa: E402

LAST = "2026-11-27"  # the last day of the HYDRA-V2 and SOV3 audits: the same days, the same bars
TRIALS = (25, 100)  # the 17 settings seen before, these 8; and a hundred
MAX, ULTRA = sov3f.THREE[1], sov3f.THREE[2]
BASES = {"HYDRA-MAX-ALPHA-SAFE": ("HYDRA-V2-SAFE",), "HYDRA-MAX-ALPHA-PRO": ("HYDRA-V2-PRO",),
         "TITAN-CRISIS-V2-SAFE": (ULTRA, MAX), "TITAN-CRISIS-V2-PRO": (ULTRA, MAX),
         "COMBO-50/50-SAFE": ("HYDRA-V2-SAFE", ULTRA, MAX), "COMBO-50/50-PRO": ("HYDRA-V2-PRO", ULTRA, MAX),
         "SOVEREIGN-APEX-ONE-SAFE": ("HYDRA-V2-SAFE", ULTRA, MAX),
         "SOVEREIGN-APEX-ONE-PRO": ("HYDRA-V2-PRO", ULTRA, MAX)}
# the five periods each handoff prints, at 8 bps from $200,000 (their tables; "verified" in their words, not here)
PRINTED = {
    "HYDRA-MAX-ALPHA-PRO": {"2008-2013": 13089, "2014-2019": 55042, "2020-2024": 140595, "2024-2025": 4835,
                            "2025-2026": 27550},
    "TITAN-CRISIS-V2-PRO": {"2008-2013": 65876, "2024-2025": 9722, "2025-2026": 80302},
    "COMBO-50/50-PRO": {"2008-2013": 43134, "2014-2019": 47031, "2020-2024": 127713, "2024-2025": 11738,
                        "2025-2026": 56906},
    "SOVEREIGN-APEX-ONE-PRO": {"2008-2013": 65700, "2014-2019": 34880, "2020-2024": 174057, "2024-2025": 15643,
                               "2025-2026": 51416},
    "SOVEREIGN-APEX-ONE-SAFE": {"2008-2013": 50697, "2014-2019": 30269, "2020-2024": 150247, "2024-2025": 13303,
                                "2025-2026": 43674},
}
LABEL = ("DESCRIPTIVE, RESEARCH ONLY: read data, years these rules' designs have seen; it can find a rule false, "
         "never true")


def gates(new: dict, bases: dict) -> dict:
    """The carry rule, fixed before any figure was computed. Every gate is required."""
    g1 = all(new["costs"][c] > 0 for c in ("8bp", "16bp", "24bp"))
    g2 = all(new["sharpe"] > b["sharpe"] for b in bases.values())
    g3 = all(new["clean_years_on_both"] >= b["clean_years_on_both"] for b in bases.values())
    return {"G1_net_positive_at_8_16_24bp": g1, "G2_sharpe_above_every_base": g2,
            "G3_clean_years_at_least_every_base": g3, "carried_forward": g1 and g2 and g3}


def one_account(W, px, assets, i0, i1, n_placebo: int) -> dict:
    """hydra_v2_truth's battery for markets without TLT."""
    plain = book._no_shield()
    b = rt.replay(plain, W, px, assets, i0, i1, tr.COST)
    s, r = rt.summary(b), tr.returns(b)
    pl = tr.placebo(plain, W, px, assets, i0, i1, n_placebo)
    profit = b["rows"][-1]["equity"] - rt.CAPITAL
    late = rt.replay(plain, W, px, assets, i0, i1, tr.COST, delay=1)["rows"][-1]["equity"] - rt.CAPITAL
    years = {}
    for x in b["rows"]:
        years[x["day"][:4]] = years.get(x["day"][:4], 1.0) * (x["equity"] / x["start"])
    short = np.array([x["short"] for x in b["rows"]])
    gross = np.array([x["gross"] for x in b["rows"]])
    return {
        "profit": profit, **tr.stats(r), "max_dd_close": s["max_dd_close"], "max_dd_intraday": s["max_dd_intraday"],
        "worst_day": s["worst_day"], "firm_5pct_days_extremes": s["daily_loss_5pct_days"],
        "costs": {f"{int(c)}bp": rt.replay(plain, W, px, assets, i0, i1, c)["rows"][-1]["equity"] - rt.CAPITAL
                  for c in (8.0, 16.0, 24.0)},
        "one_day_late": late, "one_day_late_kept": late / profit if profit else None,
        "controls": {name: tr._brief(rt.replay(plain, Wc, px, assets, i0, i1, tr.COST)) for name, Wc in (
            ("always_long_same_sizes", np.abs(W)), ("without_bitcoin", hv.without(W, assets, "IBIT")))},
        "attribution": tr.attribution(plain, W, px, assets, i0, i1),
        "concentration": tr.concentration(b),
        "placebo": {**{x: pl[x] for x in ("n", "seed", "median", "p95")},
                    "p_value": (1 + sum(p >= profit for p in pl["profits"])) / (1 + pl["n"])},
        "open_vs_close": tr.open_vs_close(W, px, assets, i0, i1),
        "challenges_every_21st_start": tr.every_start(plain, W, px, assets, i0, i1),
        "deflated_sharpe": [tr.deflated_sharpe(r, n) for n in TRIALS],
        "years_return": {y: v - 1.0 for y, v in years.items()},
        "days_with_a_short": float((short > 1e-12).mean()), "days_over_the_equity": float((gross > 1.0 + 1e-9).mean()),
        "max_gross": float(gross.max()),
    }


def base_account(A, W, px, assets, i0, i1, years) -> dict:
    """What the gates read of a base, recomputed on the same bars as it is followed."""
    b = rt.replay(A, W, px, assets, i0, i1, tr.COST)
    s = rt.summary(b)
    rows = hy.year_rows(A, W, px, assets, years)
    return {"profit": b["rows"][-1]["equity"] - rt.CAPITAL, **tr.stats(tr.returns(b)),
            "max_dd_intraday": s["max_dd_intraday"], "firm_5pct_days_extremes": s["daily_loss_5pct_days"],
            "costs": {f"{int(c)}bp": rt.replay(A, W, px, assets, i0, i1, c)["rows"][-1]["equity"] - rt.CAPITAL
                      for c in (8.0, 16.0, 24.0)},
            "challenges_every_21st_start": tr.every_start(A, W, px, assets, i0, i1),
            "yearly": {"years": rows, **hy.totals(rows)}, "clean_years_on_both": hy.totals(rows)["clean_years_on_both"]}


def claim_check(factories: dict, hist: Path) -> dict:
    """The handoffs' own periods, as their figures were made: IBIT itself (from 2024-11-01), the first red team's five
    periods to 2026-11-20, each from $200,000, at 8 bps, as given."""
    assets = list(ev.CORE) + ["IBIT"]
    px = rt.panel(rt.load_history(hist, assets), assets, last=rt.LAST)
    plain = book._no_shield()
    out = {}
    for k, make in factories.items():
        W = ev.weights_of(make, px, assets)
        rows = {}
        for p, (a, b) in rt.regimes(px["days"]).items():
            s = rt.summary(rt.replay(plain, W, px, assets, a, b, 8.0))
            rows[p] = {"profit": s["profit"], "max_dd_close": s["max_dd_close"], "worst_day": s["worst_day"],
                       "daily_5pct_days_extremes": s["daily_loss_5pct_days"],
                       "printed": PRINTED.get(k, {}).get(p)}
        out[k] = rows
    return out


def run(hist: Path, hist_x: Path, hist_tlt: Path, n_placebo: int) -> dict:
    raw, raw_x = book.load(hist, hist_x)
    px, assets = ev.wide_panel(raw, raw_x, (), last=LAST)
    pxt, assets_t = hv.panel(hist, hist_x, hist_tlt, LAST)
    days = px["days"]
    assert pxt["days"] == days
    i0, i1 = max(i for i, d in enumerate(days) if d < tr.FROM), len(days) - 1
    years = hv.calendar_years(days)
    R = {"label": LABEL, "from": days[i0 + 1], "to": days[i1], "assets": assets, "capital": rt.CAPITAL,
         "rule": "research/external/top2/README.md (fixed 2026-12-08 18:29 UTC, committed a761ed6)",
         "bases": {}, "rules": {}}
    H = rt.load_package(str(hv.HV2))
    for name, mode in hv.MODES:
        W = ev.weights_of(lambda mode=mode: H.make_hydra_v2(mode), pxt, assets_t)
        R["bases"][name] = base_account(book._no_shield(), W, pxt, assets_t, i0, i1, years)
    for k, (A, W) in tr.settings(px, assets).items():
        if k in (MAX, ULTRA):
            R["bases"][k] = base_account(A, W, px, assets, i0, i1, years)
    plain = book._no_shield()
    for k, make in nr.factories().items():
        W = ev.weights_of(make, px, assets)
        rows = hy.year_rows(plain, W, px, assets, years)
        o = one_account(W, px, assets, i0, i1, n_placebo)
        y = {"years": rows, **hy.totals(rows)}
        g = gates({"costs": o["costs"], "sharpe": o["sharpe"], "clean_years_on_both": y["clean_years_on_both"]},
                  {b: R["bases"][b] for b in BASES[k]})
        R["rules"][k] = {"one_account": o, "yearly": y, "bases": list(BASES[k]), "gates": g,
                         "weights_at_the_last_close": {book.SYMBOL.get(a, a): float(W[i1, j])
                                                       for j, a in enumerate(assets) if W[i1, j]}}
    R["claim_check"] = claim_check(nr.factories(), hist)
    R["carried_forward"] = [k for k, r in R["rules"].items() if r["gates"]["carried_forward"]]
    return R


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    for x in ("history", "history_extra", "history_tlt", "out"):
        ap.add_argument(x)
    ap.add_argument("--placebo", type=int, default=1000)
    a = ap.parse_args(argv)
    R = run(Path(a.history), Path(a.history_extra), Path(a.history_tlt), a.placebo)
    Path(a.out).write_text(json.dumps(R, indent=1, sort_keys=True) + "\n")
    for k, b in R["bases"].items():
        print("BASE", k, round(b["profit"]), "sharpe", round(b["sharpe"], 3), "clean", b["clean_years_on_both"])
    for k, r in R["rules"].items():
        o, y = r["one_account"], r["yearly"]
        print(k, round(o["profit"]), "sharpe", round(o["sharpe"], 3), "clean", y["clean_years_on_both"], "of",
              y["n_years"], {c: round(v) for c, v in o["costs"].items()}, r["gates"])
    print("carried forward:", R["carried_forward"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
