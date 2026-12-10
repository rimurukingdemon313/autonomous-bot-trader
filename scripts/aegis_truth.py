"""SOVEREIGN-AEGIS (research/external/aegis/, the owner's handoff of 2026-12-10) through the audit its handoff asks for,
beside HYDRA-V2, the rule it is built on, and HYDRA-V3, which it names, all recomputed on the same bars and days.

- one $200,000 account from 2008-01-02 to 2026-11-27 (the days of every earlier audit), the seven SOVEREIGN markets and
  TLT, bitcoin itself from 2014: the battery of scripts/hydra_v2_truth.py (costs at 8, 16 and 24 bps, Sharpe ratio and
  its deflated value, worst fall, days past 5% on the extremes, a day's delay, the account without bitcoin and without
  TLT, attribution, placebo, the always-long control, the next open);
- a fresh $200,000 account each January from 2020, read for a firm's rules on the closes and on the extremes;
- what the owner's plan needs: a challenge from every 21st session (8% target), FTMO's two steps (10%, then 5%), and a
  funded $100,000 account paid out monthly at 80%, with and without a 10% cushion, from every month start;
- the handoff's own table, as it was made: 2008-01-02 to 2026-12-09, its columns recomputed.

DESCRIPTIVE, on read data: AEGIS was written after its author had seen every one of these years. It can find the rule
false, never true. The owner asked on 2026-12-10 for it to join the paper record; this audit decides nothing about that.

    python3 -B scripts/aegis_truth.py <history> <history_extra> <history_tlt> <out.json> [--placebo N]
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
from scripts import new_rules_truth as nt  # noqa: E402
from scripts import sov3_truth as tr  # noqa: E402
from scripts import sovereign_everything as ev  # noqa: E402
from scripts import sovereign_redteam as rt  # noqa: E402
from scripts import sovereign_v2_book as book  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
AEGIS = ROOT / "research" / "external" / "aegis" / "strategies" / "sovereign_aegis.py"
V3 = ROOT / "research" / "derived" / "hydra-v3" / "hydra_v3.py"
LAST = "2026-11-27"     # every earlier audit's last day
CLAIM_LAST = "2026-12-09"  # the handoff's own last day
TRIALS = (27, 100)  # the 25 settings seen before and AEGIS's two modes; and a hundred
MODES = (("SOVEREIGN-AEGIS-SAFE", "safe"), ("SOVEREIGN-AEGIS-PRO", "pro"))
LABEL = ("DESCRIPTIVE, RESEARCH ONLY: read data, years AEGIS's design has seen; it can find the rule false, never "
         "true")


def factories() -> dict:
    a, h, v3 = rt.load_package(str(AEGIS)), rt.load_package(str(hv.HV2)), rt.load_package(str(V3))
    return {"SOVEREIGN-AEGIS-SAFE": lambda: a.make_sovereign_aegis("safe"),
            "SOVEREIGN-AEGIS-PRO": lambda: a.make_sovereign_aegis("pro"),
            "HYDRA-V2-SAFE": lambda: h.make_hydra_v2("safe"), "HYDRA-V2-PRO": lambda: h.make_hydra_v2("pro"),
            "HYDRA-V3-SAFE": lambda: v3.make_hydra_v3("safe"), "HYDRA-V3-PRO": lambda: v3.make_hydra_v3("pro")}


# ── what the owner's plan needs ─────────────────────────────────────────

def _phase(ret, worst, s: int, target: float, horizon: int = 504) -> tuple[str, int | None]:
    """A fresh account from session s: PASS at the first close at or above 1 + target (after 4 sessions), FAIL at the
    first session whose adverse extreme breaks 5% of the day's start or 10% of the initial balance."""
    eq = 1.0
    for t in range(s, min(s + horizon, len(ret))):
        if worst[t] <= -0.05 or eq * (1.0 + worst[t]) <= 0.90:
            return "FAIL", t
        eq *= 1.0 + ret[t]
        if eq >= 1.0 + target and t - s + 1 >= 4:
            return "PASS", t
    return "OPEN", None


def ftmo_two_step(ret, worst, step: int = 21) -> dict:
    """FTMO's two steps from every `step`-th session: +10%, then +5% on a fresh account, the same two rules."""
    out = []
    for s in range(0, len(ret) - 600, step):
        r1, t1 = _phase(ret, worst, s, 0.10)
        if r1 != "PASS":
            out.append((False, None))
            continue
        r2, t2 = _phase(ret, worst, t1 + 1, 0.05)
        out.append((r2 == "PASS", t2 - s + 1 if r2 == "PASS" else None))
    ok = [n for p, n in out if p]
    return {"starts": len(out), "pass_share": len(ok) / len(out) if out else None,
            "median_sessions_to_pass": float(np.median(ok)) if ok else None}


def funded(days, ret, worst, cushion: float, months: int, size: float = 100_000.0, split: float = 0.8) -> dict:
    """A funded account from every month start: profit above size x (1 + cushion) is paid out at each month end at
    `split` and the account set back to that level; it is lost at the first session breaking 5% of the day's start
    or 10% of the initial size on the extremes. Runs with fewer than `months` months of data left are not counted."""
    month = [d[:7] for d in days]
    end = [i == len(days) - 1 or month[i + 1] != month[i] for i in range(len(days))]
    starts = [i for i in range(len(days)) if i == 0 or month[i] != month[i - 1]]
    lost, paid = [], []
    for s in starts:
        eq, pay, m, gone = size, 0.0, 0, False
        for t in range(s, len(days)):
            if worst[t] <= -0.05 or eq * (1.0 + worst[t]) <= 0.90 * size:
                gone = True
                break
            eq *= 1.0 + ret[t]
            if end[t]:
                m += 1
                top = size * (1.0 + cushion)
                if eq > top:
                    pay += split * (eq - top)
                    eq = top
                if m == months:
                    break
        if m < months and not gone:
            continue
        lost.append(gone)
        paid.append(pay)
    return {"starts": len(lost), "lost_share": float(np.mean(lost)) if lost else None,
            "mean_paid_per_month": float(np.mean(paid)) / months if paid else None}


def plan_reads(b: dict) -> dict:
    rows = b["rows"]
    days, ret = [r["day"] for r in rows], np.array([r["ret"] for r in rows])
    worst = np.array([r["worst_eq"] / r["start"] - 1.0 for r in rows])
    return {"ftmo_two_step": ftmo_two_step(ret, worst),
            "funded_100k": {f"{c}_{m}m": funded(days, ret, worst, cushion, m)
                            for c, cushion in (("no_cushion", 0.0), ("cushion_10pct", 0.10)) for m in (12, 36)},
            "days_past_5pct_extremes": [d for d, w in zip(days, worst) if w <= -0.05]}


# ── the audit ───────────────────────────────────────────────────────────

def one_account(W, px, assets, i0, i1, n_placebo: int) -> dict:
    o = hv.one_account(W, px, assets, i0, i1, n_placebo)
    b = rt.replay(book._no_shield(), W, px, assets, i0, i1, tr.COST)
    o["deflated_sharpe"] = [tr.deflated_sharpe(tr.returns(b), n) for n in TRIALS]
    short = np.array([x["short"] for x in b["rows"]])
    gross = np.array([x["gross"] for x in b["rows"]])
    o["days_with_a_short"], o["max_gross"] = float((short > 1e-12).mean()), float(gross.max())
    return o


def claim_check(make: dict, hist: Path, hist_x: Path, hist_tlt: Path) -> dict:
    """The handoff's table as it was made: 2008-01-02 to 2026-12-09, from $200,000 (the last two weeks from $100,000)."""
    px, assets = hv.panel(hist, hist_x, hist_tlt, CLAIM_LAST)
    days = px["days"]
    i0, i1 = max(i for i, d in enumerate(days) if d < tr.FROM), len(days) - 1
    if days[i1] != CLAIM_LAST:
        raise SystemExit(f"the data end on {days[i1]}, not on the handoff's {CLAIM_LAST}")
    plain = book._no_shield()
    years = {str(y): (max(i for i, d in enumerate(days) if d < f"{y}-01-01"),
                      max(i for i, d in enumerate(days) if d <= f"{y}-12-31")) for y in range(2008, 2027)}
    out = {}
    for k, f in make.items():
        W = ev.weights_of(f, px, assets)
        b = rt.replay(plain, W, px, assets, i0, i1, 8.0)
        r, s = tr.returns(b), rt.summary(b)
        half = days.index(max(d for d in days if d < "2017-01-01")) - i0
        rows = hy.year_rows(plain, W, px, assets, years)
        clean = {y: v["breaches_8bp"]["closes"]["clean"] and v["breaches_8bp"]["extremes"]["clean"]
                 for y, v in rows.items()}
        two = rt.replay(plain, W, px, assets, i1 - 10, i1, 8.0)
        out[k] = {"profit_8bp": s["profit"],
                  "profit_16bp": rt.replay(plain, W, px, assets, i0, i1, 16.0)["rows"][-1]["equity"] - rt.CAPITAL,
                  "profit_24bp": rt.replay(plain, W, px, assets, i0, i1, 24.0)["rows"][-1]["equity"] - rt.CAPITAL,
                  "sharpe": tr.stats(r)["sharpe"], "sharpe_2008_2016": tr.stats(r[:half])["sharpe"],
                  "sharpe_2017_2026": tr.stats(r[half:])["sharpe"], "max_dd_intraday": s["max_dd_intraday"],
                  "days_past_5pct_extremes": s["daily_loss_5pct_days"],
                  "clean_years_19": sum(clean.values()), "clean_years_2020_2026": sum(v for y, v in clean.items()
                                                                                     if y >= "2020"),
                  "without_bitcoin": rt.replay(plain, hv.without(W, assets, "IBIT"), px, assets, i0, i1,
                                               8.0)["rows"][-1]["equity"] - rt.CAPITAL,
                  "last_two_weeks_on_100k": (two["rows"][-1]["equity"] / rt.CAPITAL - 1.0) * 100_000.0,
                  "weights_at_the_last_close": {book.SYMBOL.get(a, a): float(W[i1, j]) for j, a in enumerate(assets)
                                                if W[i1, j]}}
    return out


def run(hist: Path, hist_x: Path, hist_tlt: Path, n_placebo: int) -> dict:
    px, assets = hv.panel(hist, hist_x, hist_tlt, LAST)
    days = px["days"]
    i0, i1 = max(i for i, d in enumerate(days) if d < tr.FROM), len(days) - 1
    years = hv.calendar_years(days)
    plain = book._no_shield()
    make = factories()
    R = {"label": LABEL, "from": days[i0 + 1], "to": days[i1], "assets": assets, "capital": rt.CAPITAL, "rules": {},
         "bases": {}}
    for k, f in make.items():
        W = ev.weights_of(f, px, assets)
        b = rt.replay(plain, W, px, assets, i0, i1, tr.COST)
        if k.startswith("SOVEREIGN-AEGIS"):
            rows = hy.year_rows(plain, W, px, assets, years)
            R["rules"][k] = {"one_account": one_account(W, px, assets, i0, i1, n_placebo),
                             "yearly": {"years": rows, **hy.totals(rows)}, "plan": plan_reads(b),
                             "weights_at_the_last_close": {book.SYMBOL.get(a, a): float(W[i1, j])
                                                           for j, a in enumerate(assets) if W[i1, j]}}
        else:
            R["bases"][k] = {**nt.base_account(plain, W, px, assets, i0, i1, years), "plan": plan_reads(b)}
    for k, mode in MODES:
        r, base = R["rules"][k], R["bases"][f"HYDRA-V2-{mode.upper()}"]
        R["rules"][k]["against_hydra_v2_by_the_rule_of_2026_12_08"] = nt.gates(
            {"costs": r["one_account"]["costs"], "sharpe": r["one_account"]["sharpe"],
             "clean_years_on_both": r["yearly"]["clean_years_on_both"]}, {f"HYDRA-V2-{mode.upper()}": base})
    R["claim_check"] = claim_check(make, hist, hist_x, hist_tlt)
    return R


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    for x in ("history", "history_extra", "history_tlt", "out"):
        ap.add_argument(x)
    ap.add_argument("--placebo", type=int, default=1000)
    a = ap.parse_args(argv)
    R = run(Path(a.history), Path(a.history_extra), Path(a.history_tlt), a.placebo)
    Path(a.out).write_text(json.dumps(R, indent=1, sort_keys=True) + "\n")
    for k, r in {**R["rules"], **R["bases"]}.items():
        o = r.get("one_account", r)
        clean = r["yearly"]["clean_years_on_both"]
        p = r["plan"]
        print(f"{k:22s} net {o['profit']:+,.0f} sharpe {o['sharpe']:.3f} dd {100 * o['max_dd_intraday']:.1f}% "
              f"clean {clean} | 5% days {p['days_past_5pct_extremes']} | ftmo {p['ftmo_two_step']['pass_share']:.0%} "
              f"in {p['ftmo_two_step']['median_sessions_to_pass']} | funded lost 12/36m (cushion) "
              f"{p['funded_100k']['cushion_10pct_12m']['lost_share']:.0%}/{p['funded_100k']['cushion_10pct_36m']['lost_share']:.0%}"
              f" paid/m ${p['funded_100k']['cushion_10pct_36m']['mean_paid_per_month']:,.0f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
