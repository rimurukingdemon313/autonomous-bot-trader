"""The forward paper record of HYDRA-V2 (research/external/hydra-v2/, the owner's handoff of 2026-11-30): its two
modes as given, at their own weights, on the seven SOVEREIGN markets and TLT, from the close of 2026-11-27 on. It is
built as the second edition's record is (scripts/sovereign_v2_book.py), apart from it because that record's code is
frozen by SOV3-F.

    python3 -B scripts/hydra_v2_book.py <history> <history_extra> <history_tlt> <out_dir> [--today YYYY-MM-DD]
        [--start YYYY-MM-DD]

MEASURED, NEVER TRADED: no order, no broker, no account and no money; nothing is sized by the risk engine, because
nothing is traded. The red team's accounting (scripts/sovereign_redteam.py) is imported unchanged:
- the weights decided at a close earn the next session, at 8 bps for each unit of weight traded, the entry included;
- HYDRA-V2 has no shield of its own, so its weights pass unchanged;
- a firm's two rules (5% of the day's starting equity, 10% of the starting balance) are counted on the day's adverse
  extremes, every market at its worst at once: a bound, not a path.

The record is recomputed whole on every run from the same start. A session enters only once its bars are final: its
UTC day is over, and bitcoin and TLT have their own bars for it.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts import sovereign_everything as ev  # noqa: E402
from scripts import sovereign_redteam as rt  # noqa: E402
from scripts import sovereign_v2_book as book  # noqa: E402

VERSION = "hydra-v2-book-1.0.0"
PKG = Path(__file__).resolve().parents[1] / "research" / "external" / "hydra-v2" / "hydra_v2.py"
START = "2026-11-27"
MODES = (("HYDRA-V2-SAFE", "safe"), ("HYDRA-V2-PRO", "pro"))
COST_BP = 8.0
LABEL = book.LABEL
SYMBOL = {**book.SYMBOL, "TLT": "TLT"}  # the package's map names no MT5 symbol for TLT


def panel(raw: dict, raw_x: dict, tlt: dict, last: str) -> tuple[dict, list[str]]:
    """The seven markets as the second edition's record builds them, and TLT's own bars on the same days."""
    px, assets = ev.wide_panel(raw, raw_x, (), last=last)
    px["c"]["TLT"], px["o"]["TLT"], px["h"]["TLT"], px["l"]["TLT"], px["live"]["TLT"] = ev.aligned(tlt, px["days"])
    return px, assets + ["TLT"]


def build(raw: dict, raw_x: dict, tlt: dict, today: str, start: str = START) -> dict:
    """Both modes' books from `start`'s close to the last final session before `today`."""
    days_all = rt.panel({a: raw[a] for a in ev.CORE}, list(ev.CORE), last="9999-12-31")["days"]
    if start not in days_all:
        raise SystemExit(f"the start {start} is not a session of the data")
    last = book.last_complete_day(days_all, today)
    if last is None or last < start:
        raise SystemExit(f"no final session on or after the start {start} before {today}")
    waiting = []
    while True:
        px, assets = panel(raw, raw_x, tlt, last)
        if (px["live"]["IBIT"][-1] and px["live"]["TLT"][-1]) or last == start:
            break
        waiting.append(last)  # bitcoin or TLT has no bar of its own for that session yet: it waits for the next run
        last = px["days"][-2]
    days = px["days"]
    i0, i1 = days.index(start), len(days) - 1
    H = rt.load_package(str(PKG))
    plain = book._no_shield()
    out = {"version": VERSION, "label": LABEL, "start": start, "last": days[i1], "today": today,
           "sessions": i1 - i0, "capital": rt.CAPITAL, "cost_bp": COST_BP, "assets": assets, "waiting": waiting,
           "rules": {}}
    for name, mode in MODES:
        W = ev.weights_of(lambda mode=mode: H.make_hydra_v2(mode), px, assets)
        b = rt.replay(plain, W, px, assets, i0, i1, COST_BP)
        rows = [{k: r[k] for k in ("day", "equity", "start", "worst_eq", "ret", "cost", "gross", "net", "short")}
                for r in b["rows"]]
        eq = rows[-1]["equity"] if rows else rt.CAPITAL
        s = rt.summary(b) if rows else None
        out["rules"][name] = {
            "rows": rows, "equity": eq, "net_since_start": eq - rt.CAPITAL,
            "last_session": ({"day": rows[-1]["day"], "net": rows[-1]["equity"] - rows[-1]["start"],
                              "return": rows[-1]["equity"] / rows[-1]["start"] - 1.0} if rows else None),
            "worst_fall_intraday": s["max_dd_intraday"] if s else None,
            "firm": rt.prop(b) if rows else None,
            "next_weights": {a: float(W[i1, j]) for j, a in enumerate(assets) if W[i1, j]},
        }
    return out


def report(B: dict, generated: str) -> str:
    money = lambda x: f"${x:,.2f}" if x >= 0 else f"-${-x:,.2f}"  # noqa: E731
    lines = [f"# HYDRA-V2 on paper · {B['label']}", "",
             "**بالعربي:** سجل ورقي لـ HYDRA-V2 بالوضعين SAFE وPRO، مثل ما وصل، بأوزانه نفسها: يُقاس ولا يُتداول، "
             f"بلا أوامر ولا فلوس حقيقية. يبدأ من إغلاق {B['start']}، وكل حساب يبدأ بـ$200,000.", "",
             f"Updated {generated} · {B['version']} · start {B['start']} · last final session {B['last']} · "
             f"sessions booked: {B['sessions']}", ""]
    if B["sessions"] == 0:
        lines += ["**No session after the start yet.** Each mode stands at its starting $200,000.", ""]
    if B["waiting"]:
        lines += [f"Bitcoin or TLT has no final bar of its own for {', '.join(sorted(B['waiting']))} yet: those "
                  "sessions wait for the next run.", ""]
    lines += ["| Mode | Equity | Net since the start | Last session | Worst fall (adverse extremes) | "
              "A firm's rules (5% a day, 10% in all) | Weights for the next session |",
              "|---|---|---|---|---|---|---|"]
    for k, r in B["rules"].items():
        last = (f"{r['last_session']['day']}: {money(r['last_session']['net'])} "
                f"({100 * r['last_session']['return']:+.2f}%)") if r["last_session"] else "none yet"
        fall = f"{100 * r['worst_fall_intraday']:.2f}%" if r["worst_fall_intraday"] is not None else "none yet"
        firm = r["firm"]
        broke = ("none yet" if firm is None else
                 f"broken on {firm['first_failure']}" if firm["first_failure"] else "not broken")
        w = ", ".join(f"{SYMBOL.get(a, a)} {v:+.4f}" for a, v in sorted(r["next_weights"].items())) or "cash"
        lines.append(f"| {k} | {money(r['equity'])} | {money(r['net_since_start'])} | {last} | {fall} | {broke} | {w} |")
    lines += ["", "Each mode is its own $200,000 paper book: they are never added together. A negative weight is a "
              "short sale. Nothing here is a trade, a validation or a promise, and no backtest figure is added to it.",
              ""]
    return "\n".join(lines) + "\n"


def write(B: dict, out: Path, generated: str) -> None:
    out.mkdir(parents=True, exist_ok=True)
    (out / "book.json").write_text(json.dumps({**B, "generated": generated}, indent=1, sort_keys=True) + "\n")
    (out / "REPORT.md").write_text(report(B, generated))
    keys = list(B["rules"])
    days = [r["day"] for r in B["rules"][keys[0]]["rows"]]
    with (out / "equity.csv").open("w", newline="") as f:
        wr = csv.writer(f)
        wr.writerow(["day"] + keys)
        wr.writerow([B["start"]] + [f"{rt.CAPITAL:.2f}"] * len(keys))
        for i, d in enumerate(days):
            wr.writerow([d] + [f"{B['rules'][k]['rows'][i]['equity']:.2f}" for k in keys])


def load(hist: Path, hist_x: Path, hist_tlt: Path) -> tuple[dict, dict, dict]:
    raw, raw_x = book.load(hist, hist_x)
    return raw, raw_x, json.loads((hist_tlt / "TLT.json").read_text())


def main(argv: list[str], now: dt.datetime | None = None) -> int:
    ap = argparse.ArgumentParser()
    for x in ("history", "history_extra", "history_tlt", "out"):
        ap.add_argument(x)
    ap.add_argument("--today", default=None, help="the UTC date the run stands on (default: the clock's)")
    ap.add_argument("--start", default=START)
    a = ap.parse_args(argv)
    now = now or dt.datetime.now(dt.timezone.utc)
    today = a.today or now.strftime("%Y-%m-%d")
    B = build(*load(Path(a.history), Path(a.history_extra), Path(a.history_tlt)), today, start=a.start)
    write(B, Path(a.out), now.strftime("%Y-%m-%d %H:%M UTC"))
    print(json.dumps({k: round(r["equity"], 2) for k, r in B["rules"].items()}, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
