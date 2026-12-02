"""HYDRA-V3 (research/derived/hydra-v3/: HYDRA-V2 with a cap on each market's daily risk) through the same audit as
HYDRA-V2 (scripts/hydra_v2_truth.py), on the same days and the same bars, beside HYDRA-V2's figures from
research/results/HYDRA-V2-truth.json.

DESCRIPTIVE, on read data: the years were seen in HYDRA-V2's design, so this can find the change harmful, never prove
it useful. Its test is forward.

    python3 -B scripts/hydra_v3_truth.py <history> <history_extra> <history_tlt> <last day> <out.json> [--placebo N]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts import hydra_v2_truth as hv  # noqa: E402
from scripts import hydra_yearly as hy  # noqa: E402
from scripts import sovereign_everything as ev  # noqa: E402
from scripts import sovereign_redteam as rt  # noqa: E402
from scripts import sovereign_v2_book as book  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
V3 = ROOT / "research" / "derived" / "hydra-v3" / "hydra_v3.py"
MODES = (("HYDRA-V3-SAFE", "safe"), ("HYDRA-V3-PRO", "pro"))
TRIALS = (17, 100)  # the 15 before and HYDRA-V3's two modes; and a hundred
REFERENCE = ROOT / "research" / "results" / "HYDRA-V2-truth.json"
LABEL = ("DESCRIPTIVE, RESEARCH ONLY: read data, years HYDRA-V2's design has seen; it can find the change harmful, "
         "never prove it useful")


def reference() -> dict:
    R = json.loads(REFERENCE.read_text())
    out = {}
    for k, r in R["rules"].items():
        o, y = r["one_account"], r["yearly"]
        out[k] = {"profit": o["profit"], "sharpe": o["sharpe"], "max_dd_intraday": o["max_dd_intraday"],
                  "firm_5pct_days_extremes": o["firm_5pct_days_extremes"], "costs": o["costs"],
                  "challenges": o["challenges_every_21st_start"], "sum_8bp": y["sum_8bp"],
                  "clean_years_on_both": y["clean_years_on_both"],
                  "years_8bp": {x: v["8bp"]["profit"] for x, v in y["years"].items()},
                  "largest_market_share": None}
    return out


def largest_share(W, px, assets, i0, i1) -> float:
    """The mean, over the days held, of the largest single market's share of the book's summed 3-sigma risk."""
    rets = {a: [0.0] + [px["c"][a][i] / px["c"][a][i - 1] - 1.0 for i in range(1, len(px["days"]))] for a in assets}
    H = rt.load_package(str(V3))
    shares = []
    for t in range(max(i0, 20), i1):
        risk = [abs(W[t, j]) * H.V2._rvol(rets, a, t, 20, 1.0) for j, a in enumerate(assets)]
        if sum(risk) > 0:
            shares.append(max(risk) / sum(risk))
    return sum(shares) / len(shares) if shares else 0.0


def run(hist: Path, hist_x: Path, hist_tlt: Path, last: str, n_placebo: int) -> dict:
    px, assets = hv.panel(hist, hist_x, hist_tlt, last)
    days = px["days"]
    i0, i1 = max(i for i, d in enumerate(days) if d < "2008-01-01"), len(days) - 1
    M = rt.load_package(str(V3))
    plain = book._no_shield()
    hv.TRIALS = TRIALS  # HYDRA-V3's deflated Sharpe ratio counts its own two modes too
    R = {"label": LABEL, "from": days[i0 + 1], "to": days[i1], "assets": assets, "capital": rt.CAPITAL,
         "rules": {}, "reference": reference()}
    years = hv.calendar_years(days)
    for name, mode in MODES:
        W = ev.weights_of(lambda mode=mode: M.make_hydra_v3(mode), px, assets)
        rows = hy.year_rows(plain, W, px, assets, years)
        W2 = ev.weights_of(lambda mode=mode: M.V2.make_hydra_v2(mode), px, assets)
        R["rules"][name] = {
            "one_account": hv.one_account(W, px, assets, i0, i1, n_placebo),
            "yearly": {"years": rows, **hy.totals(rows)},
            "largest_market_share": largest_share(W, px, assets, i0, i1),
            "largest_market_share_v2": largest_share(W2, px, assets, i0, i1),
            "days_the_cap_cut": int(((abs(W2[i0:i1]) - abs(W[i0:i1])) > 1e-12).any(axis=1).sum()),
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
        print(k, round(o["profit"]), "sharpe", round(o["sharpe"], 2), "clean", y["clean_years_on_both"], "pass",
              o["challenges_every_21st_start"]["pass_share"], "largest share", round(r["largest_market_share"], 3),
              "v2", round(r["largest_market_share_v2"], 3), "days cut", r["days_the_cap_cut"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
