"""The forward paper record of SOVEREIGN_APEX_6 (research/strategies/sovereign_apex_6.py, the owner's specification of
2026-12-16), from the close of 2026-12-15 on: the first session it could not have seen. The owner asked that day for
it to join the strategies followed on paper.

    python3 -B scripts/apex6_book.py <history> <history_extra> <history_tlt> <out_dir> [--today YYYY-MM-DD]
        [--start YYYY-MM-DD]

MEASURED, NEVER TRADED: no order, no broker, no account and no money. As the specification says, the account that
follows the weights applies its own two protections, so this record does too:
- the drawdown throttle at each close (x0.25 / x0.50 / x0.75 at -7.5% / -5.5% / -4.0% from the peak);
- the daily stop at -3.4%: on a gap at the open the book leaves at the open, else at the stop, 15 bps worse in both
  cases, and stays flat until the next close.
The weights decided at a close earn the next session, at 8 bps for each unit traded (the entry and every stop exit
included). The day's worst is counted with every market at its worst at once: a bound, not a path, so stops and rule
counts are pessimistic. Two sets of firm rules are counted: BrightFunded's (4% of the day's start, 8% of the start
balance) and the usual (5%, 10%). A session enters only once its UTC day is over and bitcoin and TLT have their own
bars for it (TLT is read by the HYDRA-V2 engine inside APEX_6, though APEX_6 never holds it).
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts import hydra_v2_book as hb  # noqa: E402
from scripts import sovereign_everything as ev  # noqa: E402
from scripts import sovereign_redteam as rt  # noqa: E402
from scripts import sovereign_v2_book as book  # noqa: E402

VERSION = "apex6-book-1.1.0"  # 1.1.0: SOVEREIGN_APEX_ENSEMBLE joins on the same day
PKG = Path(__file__).resolve().parents[1] / "research" / "strategies" / "sovereign_apex_6.py"
START = "2026-12-15"
NAME = "SOVEREIGN_APEX_6"
ENSEMBLE = "SOVEREIGN_APEX_ENSEMBLE"
ENS_PKG = PKG.parent / "sovereign_apex_ensemble.py"
COST_BP = 8.0
SLIP = 0.0015
LABEL = book.LABEL
SYMBOL = hb.SYMBOL
RULES = {"brightfunded": (0.04, 0.08), "usual": (0.05, 0.10)}


def load_rule(path: Path = PKG, name: str = "sovereign_apex_6"):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def replay(AX, W: np.ndarray, px: dict, assets: list[str], i0: int, i1: int, cost_bp: float = COST_BP,
           capital: float = rt.CAPITAL) -> list[dict]:
    """The account that follows APEX_6's weights, with its throttle and its daily stop."""
    C = np.array([px["c"][a] for a in assets], dtype=float).T
    O = np.array([px["o"][a] for a in assets], dtype=float).T
    H = np.array([px["h"][a] for a in assets], dtype=float).T
    L = np.array([px["l"][a] for a in assets], dtype=float).T
    eq, peak, w_prev, rows = capital, capital, np.zeros(len(assets)), []
    for t in range(i0, i1):
        dd = eq / peak - 1.0
        w = np.array([v for v in AX.apply_drawdown_throttle(
            {a: float(W[t, j]) for j, a in enumerate(assets)}, dd).values()])
        cost = float(np.abs(w - w_prev).sum()) * cost_bp / 1e4
        r_open, r_close = O[t + 1] / C[t] - 1.0, C[t + 1] / C[t] - 1.0
        adverse = np.where(w >= 0, L[t + 1] / C[t] - 1.0, H[t + 1] / C[t] - 1.0)
        p_open, p_close = float(w @ r_open), float(w @ r_close)
        worst = min(float(w @ adverse), p_open, p_close)
        pnl, stop, w_end = p_close, None, w
        if p_open <= AX.DAILY_STOP:
            pnl, stop = p_open - float(np.abs(w).sum()) * SLIP, "open"
        elif worst <= AX.DAILY_STOP:
            pnl, stop = AX.DAILY_STOP - float(np.abs(w).sum()) * SLIP, "intraday"
        if stop:
            cost += float(np.abs(w).sum()) * cost_bp / 1e4
            worst, w_end = pnl, np.zeros(len(assets))
        start = eq
        eq = start * (1.0 + pnl - cost)
        peak = max(peak, eq)
        rows.append({"day": px["days"][t + 1], "equity": eq, "start": start, "worst_eq": start * (1.0 + worst - cost),
                     "ret": pnl - cost, "cost": cost, "gross": float(np.abs(w).sum()), "net": float(w.sum()),
                     "short": float(-w[w < 0].sum()), "scale": 1.0 if not np.abs(W[t]).sum() else
                     float(np.abs(w).sum() / np.abs(W[t]).sum()), "stop": stop})
        w_prev = w_end
    return rows


def firm(rows: list[dict], capital: float = rt.CAPITAL) -> dict:
    out = {}
    for name, (daily, total) in RULES.items():
        d = [r["day"] for r in rows if r["worst_eq"] <= r["start"] * (1.0 - daily)]
        t = [r["day"] for r in rows if r["worst_eq"] <= capital * (1.0 - total)]
        out[name] = {"daily_days": len(d), "total_days": len(t), "first_failure": min(d + t) if d or t else None}
    return out


def worst_fall(rows: list[dict], capital: float = rt.CAPITAL) -> float | None:
    if not rows:
        return None
    peak, worst = capital, 0.0
    for r in rows:
        worst = min(worst, r["worst_eq"] / peak - 1.0)
        peak = max(peak, r["equity"])
    return worst


def build(raw: dict, raw_x: dict, tlt: dict, today: str, start: str = START) -> dict:
    days_all = rt.panel({a: raw[a] for a in ev.CORE}, list(ev.CORE), last="9999-12-31")["days"]
    if start not in days_all:
        raise SystemExit(f"the start {start} is not a session of the data")
    last = book.last_complete_day(days_all, today)
    if last is None or last < start:
        raise SystemExit(f"no final session on or after the start {start} before {today}")
    waiting = []
    while True:
        px, assets = hb.panel(raw, raw_x, tlt, last)
        if (px["live"]["IBIT"][-1] and px["live"]["TLT"][-1]) or last == start:
            break
        waiting.append(last)
        last = px["days"][-2]
    days = px["days"]
    i0, i1 = days.index(start), len(days) - 1
    AX = load_rule()
    EN = load_rule(ENS_PKG, "sovereign_apex_ensemble")
    makers = {NAME: lambda: AX.make_sovereign_apex_6(days), ENSEMBLE: lambda: EN.make_sovereign_apex_ensemble(days)}
    rules = {}
    for name, make in makers.items():
        W = ev.weights_of(make, px, assets)
        rows = replay(AX, W, px, assets, i0, i1)  # both carry the same throttle and daily stop
        eq = rows[-1]["equity"] if rows else rt.CAPITAL
        peak = max([rt.CAPITAL] + [r["equity"] for r in rows])
        held = AX.apply_drawdown_throttle({a: float(W[i1, j]) for j, a in enumerate(assets)}, eq / peak - 1.0)
        rules[name] = {"rows": rows, "equity": eq, "net_since_start": eq - rt.CAPITAL,
                       "last_session": ({"day": rows[-1]["day"], "net": rows[-1]["equity"] - rows[-1]["start"],
                                         "return": rows[-1]["equity"] / rows[-1]["start"] - 1.0} if rows else None),
                       "worst_fall_intraday": worst_fall(rows), "firm": firm(rows) if rows else None,
                       "stops": sum(1 for r in rows if r["stop"]),
                       "next_weights": {a: v for a, v in held.items() if v}}
    return {"version": VERSION, "label": LABEL, "start": start, "last": days[i1], "today": today,
            "sessions": i1 - i0, "capital": rt.CAPITAL, "cost_bp": COST_BP, "assets": assets, "waiting": waiting,
            "rules": rules}


def report(B: dict, generated: str) -> str:
    money = lambda x: f"${x:,.2f}" if x >= 0 else f"-${-x:,.2f}"  # noqa: E731
    lines = [f"# SOVEREIGN_APEX_6 and SOVEREIGN_APEX_ENSEMBLE on paper · {B['label']}", "",
             "**بالعربي:** سجل ورقي لـ SOVEREIGN_APEX_6 وSOVEREIGN_APEX_ENSEMBLE بمعادلاتهم وحمايتهم: يُقاس ولا "
             f"يُتداول، بلا أوامر ولا فلوس حقيقية. يبدأ من إغلاق {B['start']}، وكل حساب بـ$200,000.", "",
             f"Updated {generated} · {B['version']} · start {B['start']} · last final session {B['last']} · "
             f"sessions booked: {B['sessions']}", ""]
    if B["sessions"] == 0:
        lines += ["**No session after the start yet.** Each book stands at its starting $200,000.", ""]
    if B["waiting"]:
        lines += [f"Bitcoin or TLT has no final bar for {', '.join(sorted(B['waiting']))} yet: those sessions wait.", ""]
    lines += ["| Rule | Equity | Net since the start | Last session | Worst fall (adverse extremes) | Daily stops "
              "| Firm rules | Weights for the next session |", "|---|---|---|---|---|---|---|---|"]
    for k, r in B["rules"].items():
        last = (f"{r['last_session']['day']}: {money(r['last_session']['net'])} "
                f"({100 * r['last_session']['return']:+.2f}%)") if r["last_session"] else "none yet"
        fall = f"{100 * r['worst_fall_intraday']:.2f}%" if r["worst_fall_intraday"] is not None else "none yet"
        f = r["firm"]
        rules = "none yet" if f is None else "; ".join(
            f"{n}: {'broken on ' + v['first_failure'] if v['first_failure'] else 'not broken'}" for n, v in f.items())
        w = ", ".join(f"{SYMBOL.get(a, a)} {v:+.4f}" for a, v in sorted(r["next_weights"].items())) or "cash"
        lines.append(f"| {k} | {money(r['equity'])} | {money(r['net_since_start'])} | {last} | {fall} | {r['stops']} "
                     f"| {rules} | {w} |")
    lines += ["", "Each rule is its own $200,000 book: never added together. A negative weight is a short sale. Nothing here is a trade, a validation or a promise, and no "
              "backtest figure is added to it.", ""]
    return "\n".join(lines) + "\n"


def write(B: dict, out: Path, generated: str) -> None:
    out.mkdir(parents=True, exist_ok=True)
    (out / "book.json").write_text(json.dumps({**B, "generated": generated}, indent=1, sort_keys=True) + "\n")
    (out / "REPORT.md").write_text(report(B, generated))
    with (out / "equity.csv").open("w", newline="") as f:
        wr = csv.writer(f)
        keys = list(B["rules"])
        wr.writerow(["day"] + keys)
        wr.writerow([B["start"]] + [f"{rt.CAPITAL:.2f}"] * len(keys))
        for i, r in enumerate(B["rules"][NAME]["rows"]):
            wr.writerow([r["day"]] + [f"{B['rules'][k]['rows'][i]['equity']:.2f}" for k in keys])


def main(argv: list[str], now: dt.datetime | None = None) -> int:
    ap = argparse.ArgumentParser()
    for x in ("history", "history_extra", "history_tlt", "out"):
        ap.add_argument(x)
    ap.add_argument("--today", default=None, help="the UTC date the run stands on (default: the clock's)")
    ap.add_argument("--start", default=START)
    a = ap.parse_args(argv)
    now = now or dt.datetime.now(dt.timezone.utc)
    today = a.today or now.strftime("%Y-%m-%d")
    B = build(*hb.load(Path(a.history), Path(a.history_extra), Path(a.history_tlt)), today, start=a.start)
    write(B, Path(a.out), now.strftime("%Y-%m-%d %H:%M UTC"))
    print(json.dumps({k: round(r["equity"], 2) for k, r in B["rules"].items()}, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
