"""HYDRA-V2 (research/external/hydra-v2/, the owner's handoff of 2026-11-30) through the audit its handoff asks for,
on the seven SOVEREIGN markets and TLT, beside HYDRA-3-STRICT's figures on the same days:

- one $200,000 account from 2008 to the last day, with bitcoin itself from 2014: net at 8, 16 and 24 bps, Sharpe
  ratio and its deflated value, the worst fall, the days that break 5% at the extremes, a day's delay, and the
  account without bitcoin and without TLT, with the battery of scripts/sov3_truth.py (attribution, placebo, the
  always-long control, the next open);
- a fresh $200,000 account each January from 2020, read for a firm's rules on the closes and on the extremes, as
  scripts/hydra_yearly.py reads them;
- a challenge started on every 21st session since 2008 (8% target, 5% daily, 10% total, on the extremes);
- the weights for the next session.

DESCRIPTIVE, on read data, and HYDRA-V2 was designed after its author read this audit's 2008-2026 results, to remove
what lost money in them: those years can find it false, never true.

    python3 -B scripts/hydra_v2_truth.py <history> <history_extra> <history_tlt> <last day> <out.json> [--placebo N]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts import hydra_yearly as hy  # noqa: E402
from scripts import sov3_truth as tr  # noqa: E402
from scripts import sovereign_everything as ev  # noqa: E402
from scripts import sovereign_redteam as rt  # noqa: E402
from scripts import sovereign_v2_book as book  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
HV2 = ROOT / "research" / "external" / "hydra-v2" / "hydra_v2.py"
MODES = (("HYDRA-V2-SAFE", "safe"), ("HYDRA-V2-PRO", "pro"))
TRIALS = (15, 100)  # the 13 settings seen from the rules' source before, HYDRA-V2's two modes; and a hundred
REFERENCE = {"rule": "HYDRA-3-STRICT (as given, no shield)", "truth": "research/results/SOV3-truth.json",
             "yearly": "research/results/HYDRA-yearly.json", "yearly_key": "HYDRA-3-STRICT (no shield, as given)"}
LABEL = ("DESCRIPTIVE, RESEARCH ONLY: read data, years HYDRA-V2's design has seen; it can find the rule false, "
         "never true")


def panel(hist: Path, hist_x: Path, hist_tlt: Path, last: str) -> tuple[dict, list[str]]:
    """The seven markets as the forward record builds them, and TLT's own bars on the same days."""
    raw, raw_x = book.load(hist, hist_x)
    px, assets = ev.wide_panel(raw, raw_x, (), last=last)
    tlt = json.loads((hist_tlt / "TLT.json").read_text())
    px["c"]["TLT"], px["o"]["TLT"], px["h"]["TLT"], px["l"]["TLT"], px["live"]["TLT"] = ev.aligned(tlt, px["days"])
    return px, assets + ["TLT"]


def calendar_years(days: list[str], first: int = 2020) -> dict:
    out = {}
    for y in range(first, int(days[-1][:4]) + 1):
        out[str(y)] = (max(i for i, d in enumerate(days) if d < f"{y}-01-01"),
                       max(i for i, d in enumerate(days) if d <= f"{y}-12-31"))
    return out


def without(W: np.ndarray, assets: list[str], a: str) -> np.ndarray:
    return np.where(np.arange(W.shape[1]) == assets.index(a), 0.0, W)


def one_account(W, px, assets, i0, i1, n_placebo: int) -> dict:
    plain = book._no_shield()
    b = rt.replay(plain, W, px, assets, i0, i1, tr.COST)
    s, r = rt.summary(b), tr.returns(b)
    pl = tr.placebo(plain, W, px, assets, i0, i1, n_placebo)
    profit = b["rows"][-1]["equity"] - rt.CAPITAL
    late = rt.replay(plain, W, px, assets, i0, i1, tr.COST, delay=1)["rows"][-1]["equity"] - rt.CAPITAL
    years = {}
    for x in b["rows"]:
        years[x["day"][:4]] = years.get(x["day"][:4], 1.0) * (x["equity"] / x["start"])
    return {
        "profit": profit, **tr.stats(r), "max_dd_close": s["max_dd_close"], "max_dd_intraday": s["max_dd_intraday"],
        "worst_day": s["worst_day"], "firm_5pct_days_extremes": s["daily_loss_5pct_days"],
        "costs": {f"{int(c)}bp": rt.replay(plain, W, px, assets, i0, i1, c)["rows"][-1]["equity"] - rt.CAPITAL
                  for c in (8.0, 16.0, 24.0)},
        "one_day_late": late, "one_day_late_kept": late / profit if profit else None,
        "controls": {name: tr._brief(rt.replay(plain, Wc, px, assets, i0, i1, tr.COST)) for name, Wc in (
            ("always_long_same_sizes", np.abs(W)), ("without_bitcoin", without(W, assets, "IBIT")),
            ("without_tlt", without(W, assets, "TLT")))},
        "attribution": tr.attribution(plain, W, px, assets, i0, i1),
        "concentration": tr.concentration(b),
        "placebo": {**{x: pl[x] for x in ("n", "seed", "median", "p95")},
                    "p_value": (1 + sum(p >= profit for p in pl["profits"])) / (1 + pl["n"])},
        "open_vs_close": tr.open_vs_close(W, px, assets, i0, i1),
        "challenges_every_21st_start": tr.every_start(plain, W, px, assets, i0, i1),
        "deflated_sharpe": [tr.deflated_sharpe(r, n) for n in TRIALS],
        "years_return": {y: v - 1.0 for y, v in years.items()},
    }


def reference() -> dict:
    t = json.loads((ROOT / REFERENCE["truth"]).read_text())["rules"][REFERENCE["rule"]]
    y = json.loads((ROOT / REFERENCE["yearly"]).read_text())["rules"][REFERENCE["yearly_key"]]
    return {"source": REFERENCE, "profit": t["profit"], "sharpe": t["sharpe"], "max_dd_intraday": t["max_dd_intraday"],
            "firm_5pct_days_extremes": t["firm_5pct_days_extremes"], "costs": t["costs"],
            "one_day_late": t["one_day_late"], "without_bitcoin": t["controls"]["without_bitcoin"]["profit"],
            "challenges": t["challenges_every_21st_start"], "deflated_sharpe": t["deflated_sharpe"],
            "years_8bp": {k: v["8bp"]["profit"] for k, v in y["years"].items()},
            "clean_years_on_both": y["clean_years_on_both"], "sum_8bp": y["sum_8bp"]}


def run(hist: Path, hist_x: Path, hist_tlt: Path, last: str, n_placebo: int) -> dict:
    px, assets = panel(hist, hist_x, hist_tlt, last)
    days = px["days"]
    i0, i1 = max(i for i, d in enumerate(days) if d < tr.FROM), len(days) - 1
    H = rt.load_package(str(HV2))
    plain = book._no_shield()
    R = {"label": LABEL, "from": days[i0 + 1], "to": days[i1], "assets": assets, "capital": rt.CAPITAL,
         "tlt_first_own_bar": days[px["live"]["TLT"].index(True)], "rules": {}, "reference": reference()}
    years = calendar_years(days)
    for name, mode in MODES:
        W = ev.weights_of(lambda mode=mode: H.make_hydra_v2(mode), px, assets)
        rows = hy.year_rows(plain, W, px, assets, years)
        R["rules"][name] = {
            "one_account": one_account(W, px, assets, i0, i1, n_placebo),
            "yearly": {"years": rows, **hy.totals(rows)},
            "next_weights": {book.SYMBOL.get(a, a): float(W[i1, j]) for j, a in enumerate(assets) if W[i1, j]},
            "next_weights_for": days[i1],
        }
    return R


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    for x in ("history", "history_extra", "history_tlt", "last", "out"):
        ap.add_argument(x)
    ap.add_argument("--placebo", type=int, default=1000)
    a = ap.parse_args(argv)
    R = run(Path(a.history), Path(a.history_extra), Path(a.history_tlt), a.last, a.placebo)
    Path(a.out).write_text(json.dumps(R, indent=1, sort_keys=True) + "\n")
    for k, r in R["rules"].items():
        o, y = r["one_account"], r["yearly"]
        print(k, round(o["profit"]), "sharpe", round(o["sharpe"], 2), "clean", y["clean_years_on_both"], "of",
              y["n_years"], "pass", o["challenges_every_21st_start"]["pass_share"], r["next_weights"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
