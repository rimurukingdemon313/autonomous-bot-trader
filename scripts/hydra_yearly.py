"""HYDRA-3-ENGINE (the owner's handoff of 2026-11-30, research/external/hydra/) through the same year-by-year audit as
the second edition's (scripts/sovereign_v2_yearly.py), as its handoff asks: one fresh $200,000 account per calendar
year from 2020 to the last day, on the seven markets with bitcoin itself in IBIT's place, at 8 and 16 bps, with the
red team's accounting (scripts/sovereign_redteam.py) unchanged, and a prop firm's two rules (5% of the day's starting
equity, 10% of the starting balance) counted twice: on the day's closes, and on its adverse extremes (every market at
its worst at once: a bound, not a path).

DESCRIPTIVE, on read data, and HYDRA was designed after its author saw this audit's 2020-2026 results, to mend the
two faults it found: those years cannot judge it, whatever they show.

HYDRA's code has no shield and no entry point of its own. It is run twice: with the second edition's shield (its
apply_prop_shield, which SOVEREIGN-TITAN-MAX runs under in the same audit: like for like), and with none (the code as
given). SOVEREIGN-TITAN-MAX is recomputed beside it with the same counter.

    python3 -B scripts/hydra_yearly.py <history_dir> <history_extra_dir> <last day> <out.json>
"""

from __future__ import annotations

import json
import sys
import types
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts import sovereign_everything as ev  # noqa: E402
from scripts import sovereign_redteam as rt  # noqa: E402
from scripts.sovereign_data import file_name  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
HYDRA = ROOT / "research" / "external" / "hydra" / "hydra_3_engine.py"
V2 = ROOT / "research" / "external" / "sovereign" / "v2" / "sovereign_top3_suite.py"
COSTS = (8.0, 16.0)
#: the handoff's own figures for HYDRA-3-PRO's five periods (its section 1), base 8 bps, $200,000 a period
SPEC_REGIMES_PRO = {"2008-2013": 53787, "2014-2019": 38135, "2020-2024": 118023, "2024-2025": 6039, "2025-2026": 53859}
LABEL = "DESCRIPTIVE, RESEARCH ONLY: a replay of the owner's own code on real daily bars, on years its design has seen"


def shield_of(v2, on: bool):
    """The account the audit replays HYDRA in: the second edition's shield, or none (weights pass unchanged)."""
    if on:
        return types.SimpleNamespace(apply_prop_shield=v2.apply_prop_shield)
    return types.SimpleNamespace(apply_prop_shield=lambda weights, current_drawdown=0.0, intraday_pnl_pct=0.0:
                                 dict(weights))


def breaches(book: dict) -> dict:
    """A prop firm's two rules on one account's daily book, read on the closes and on the day's adverse extremes."""
    cap = book["capital"]
    out = {}
    for basis, low in (("closes", "equity"), ("extremes", "worst_eq")):
        daily = [r["day"] for r in book["rows"] if r[low] - r["start"] <= -0.05 * r["start"]]
        total = [r["day"] for r in book["rows"] if r[low] <= 0.9 * cap]
        out[basis] = {"daily_5pct_days": len(daily), "total_10pct_days": len(total),
                      "first": min(daily + total) if daily or total else None, "clean": not daily and not total}
    return out


def year_rows(M, W, px, assets, years) -> dict:
    out = {}
    for y, (i0, i1) in years.items():
        r = {}
        for c in COSTS:
            book = rt.replay(M, W, px, assets, i0, i1, c)
            s = rt.summary(book)
            r[f"{int(c)}bp"] = {"profit": s["profit"], "worst_fall_intraday": s["max_dd_intraday"],
                                "worst_day_close": s["worst_day"]}
            if c == COSTS[0]:
                r["breaches_8bp"] = breaches(book)
        out[y] = r
    return out


def totals(rows: dict) -> dict:
    ys = sorted(rows)
    return {"sum_8bp": sum(rows[y]["8bp"]["profit"] for y in ys),
            "sum_16bp": sum(rows[y]["16bp"]["profit"] for y in ys),
            "sum_2022_2025_8bp": sum(rows[y]["8bp"]["profit"] for y in ys if "2022" <= y <= "2025"),
            "clean_years_on_closes": sum(rows[y]["breaches_8bp"]["closes"]["clean"] for y in ys),
            "clean_years_on_extremes": sum(rows[y]["breaches_8bp"]["extremes"]["clean"] for y in ys),
            "clean_years_on_both": sum(rows[y]["breaches_8bp"]["closes"]["clean"]
                                       and rows[y]["breaches_8bp"]["extremes"]["clean"] for y in ys),
            "n_years": len(ys)}


def claim_check(H, v2, hist: Path) -> dict:
    """The handoff's own periods, as its figures were made: IBIT itself (from 2024-11-01, as the first red team admits
    it), the five periods of scripts/sovereign_redteam.py to 2026-11-20, each from $200,000, at 8 bps."""
    assets = list(ev.CORE) + ["IBIT"]
    px = rt.panel(rt.load_history(hist, assets), assets, last=rt.LAST)
    out = {}
    for mode in ("pro", "strict"):
        W = ev.weights_of(lambda mode=mode: H.make_hydra_3_engine(mode), px, assets)
        for on in (True, False):
            rows = {}
            for p, (a, b) in rt.regimes(px["days"]).items():
                s = rt.summary(rt.replay(shield_of(v2, on), W, px, assets, a, b, COSTS[0]))
                rows[p] = {"profit": s["profit"], "max_dd_close": s["max_dd_close"], "worst_day": s["worst_day"],
                           "daily_5pct_days_extremes": s["daily_loss_5pct_days"], "sharpe": s["sharpe"],
                           "spec_profit": SPEC_REGIMES_PRO.get(p) if mode == "pro" else None}
            out[f"HYDRA-3-{mode.upper()} ({'with the second edition shield' if on else 'no shield, as given'})"] = rows
    return out


def run(hist: Path, hist_x: Path, last: str) -> dict:
    H = rt.load_package(str(HYDRA))
    v2 = ev.extended_module(str(V2), ())
    raw = rt.load_history(hist, list(ev.CORE))
    raw_x = {"BTC-USD": json.loads((hist_x / f"{file_name('BTC-USD')}.json").read_text())}
    px, assets = ev.wide_panel(raw, raw_x, (), last=last)
    days = px["days"]
    years = {}
    for y in range(2020, int(days[-1][:4]) + 1):
        i0 = max(i for i, d in enumerate(days) if d < f"{y}-01-01")
        i1 = max(i for i, d in enumerate(days) if d <= f"{y}-12-31")
        years[str(y)] = (i0, i1)
    R = {"label": LABEL, "first_day": days[0], "last_day": days[-1], "assets": assets, "capital": rt.CAPITAL,
         "years": {y: {"from": days[a + 1], "to": days[b]} for y, (a, b) in years.items()}, "rules": {}}
    for mode in ("pro", "strict"):
        W = ev.weights_of(lambda mode=mode: H.make_hydra_3_engine(mode), px, assets)
        for on in (True, False):
            k = f"HYDRA-3-{mode.upper()} ({'with the second edition shield' if on else 'no shield, as given'})"
            rows = year_rows(shield_of(v2, on), W, px, assets, years)
            R["rules"][k] = {"years": rows, **totals(rows)}
    for mode in ("eval", "funded"):
        W = ev.weights_of(lambda mode=mode: v2.STRATEGY_REGISTRY["SOVEREIGN-TITAN-MAX"](risk_mode=mode), px, assets)
        rows = year_rows(v2, W, px, assets, years)
        R["rules"][f"SOVEREIGN-TITAN-MAX ({mode})"] = {"years": rows, **totals(rows)}
    R["claim_check_regimes"] = claim_check(H, v2, hist)
    return R


def main(argv: list[str]) -> int:
    hist, hist_x, last, out = Path(argv[0]), Path(argv[1]), argv[2], Path(argv[3])
    R = run(hist, hist_x, last)
    out.write_text(json.dumps(R, indent=1, sort_keys=True) + "\n")
    for k, r in R["rules"].items():
        print(k, {y: round(v["8bp"]["profit"]) for y, v in r["years"].items()}, "sum", round(r["sum_8bp"]),
              "clean closes/extremes/both", r["clean_years_on_closes"], r["clean_years_on_extremes"],
              r["clean_years_on_both"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
