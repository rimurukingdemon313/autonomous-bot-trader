"""The forward paper record of the owner's new rules: SOVEREIGN's second edition (research/external/sovereign/v2/,
2026-11-28), SOVEREIGN-TITAN-MAX, TITAN-ULTRA and SEC-TSMOM-4, each in its eval and its funded setting, and from
2026-11-30 HYDRA-3-ENGINE (research/external/hydra/) in its two modes, as given, all at their own weights, from the
close of 2026-11-27 on. The owner asked on 2026-11-29 to leave the old strategies and watch only
these.

    python3 -B scripts/sovereign_v2_book.py <history_dir> <history_extra_dir> <out_dir> [--today YYYY-MM-DD]
        [--start YYYY-MM-DD]

MEASURED, NEVER TRADED: no order, no broker, no account and no money. Nothing here is sized by the risk engine,
because nothing is traded: each setting's book is what the package's own weights would have earned, on the seven
markets its handoff maps (bitcoin itself in IBIT's place, as BTCUSD), with the red team's accounting
(scripts/sovereign_redteam.py) imported unchanged: the weights decided at a close earn the next session, 8 bps for
each unit of weight traded (the entry included), the package's own shield with the drawdown known at the close, and
a prop firm's two rules (5% of the day's starting equity, 10% of the starting balance) counted on the day's adverse
extremes, every market at its worst at once: a bound, not a path.

The record is recomputed whole on every run from the same start, so a missed run loses nothing and no state can
drift. A session enters it only when its bars are final: a US session's day is booked only after the UTC day is
over (bitcoin's bar for it is that UTC day's close), and only when bitcoin has its own bar for it.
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
from scripts.sovereign_data import EXTRA, file_name  # noqa: E402

VERSION = "sovereign-v2-book-1.1.0"  # 1.1.0, 2026-11-30: HYDRA-3-ENGINE added, as given
PKG = Path(__file__).resolve().parents[1] / "research" / "external" / "sovereign" / "v2" / "sovereign_top3_suite.py"
START = "2026-11-27"  # the last close the handoff's own figures used
NAMES = ("SOVEREIGN-TITAN-MAX", "TITAN-ULTRA", "SEC-TSMOM-4")
RULES = tuple((n, m) for n in NAMES for m in ("eval", "funded"))
#: HYDRA-3-ENGINE (the owner's handoff of 2026-11-30, research/external/hydra/): its two modes, as given. Its code has no
#: shield of its own, so its weights pass to the book unchanged.
HYDRA_PKG = Path(__file__).resolve().parents[1] / "research" / "external" / "hydra" / "hydra_3_engine.py"
HYDRA_RULES = (("HYDRA-3-PRO", "pro"), ("HYDRA-3-STRICT", "strict"))
AS_GIVEN = "as given, no shield"
COST_BP = 8.0
LABEL = "PAPER RECORD · MEASURED · NEVER TRADED · NOT REAL MONEY"
#: the package's own DEFAULT_MT5_SYMBOL_MAP (its master handoff), so the report names what the owner's account trades;
#: tests/unit/test_sovereign_v2_book.py checks that the two never differ
SYMBOL = {"QQQ": "NAS100", "SPY": "US500", "IWM": "US2000", "GLD": "XAUUSD", "SLV": "XAGUSD", "USO": "USOIL",
          "IBIT": "BTCUSD"}


def key(name: str, mode: str) -> str:
    return f"{name} ({mode})"


def keys() -> list[str]:
    """Every setting the record keeps, in its order: the second edition's six, then HYDRA's two."""
    return [key(n, m) for n, m in RULES] + [key(n, AS_GIVEN) for n, _ in HYDRA_RULES]


def _no_shield():
    import types
    return types.SimpleNamespace(apply_prop_shield=lambda weights, current_drawdown=0.0, intraday_pnl_pct=0.0:
                                 dict(weights))


def last_complete_day(days: list[str], today: str) -> str | None:
    """The last session strictly before `today` (UTC): a session's bitcoin bar is final only once its UTC day is
    over, and a session still trading has no final close."""
    done = [d for d in days if d < today]
    return done[-1] if done else None


def build(raw_core: dict, raw_extra: dict, today: str, pkg: Path = PKG, start: str = START) -> dict:
    """Every setting's book from `start`'s close to the last final session before `today`."""
    M = ev.extended_module(str(pkg), ())
    days_all = rt.panel({a: raw_core[a] for a in ev.CORE}, list(ev.CORE), last="9999-12-31")["days"]
    if start not in days_all:
        raise SystemExit(f"the start {start} is not a session of the data")
    last = last_complete_day(days_all, today)
    if last is None or last < start:
        raise SystemExit(f"no final session on or after the start {start} before {today}")
    waiting = []
    while True:
        px, assets = ev.wide_panel(raw_core, raw_extra, (), last=last)
        if px["live"]["IBIT"][-1] or last == start:
            break
        waiting.append(last)  # bitcoin has no bar of its own for that session yet: it waits for the next run
        last = px["days"][-2]
    days = px["days"]
    i0, i1 = days.index(start), len(days) - 1
    out = {"version": VERSION, "label": LABEL, "start": start, "last": days[i1], "today": today,
           "sessions": i1 - i0, "capital": rt.CAPITAL, "cost_bp": COST_BP, "assets": assets,
           "bitcoin_waiting": waiting, "rules": {}}
    H = rt.load_package(str(HYDRA_PKG))
    plain = _no_shield()
    settings = [(key(n, m), M, lambda n=n, m=m: M.STRATEGY_REGISTRY[n](risk_mode=m)) for n, m in RULES]
    settings += [(key(n, AS_GIVEN), plain, lambda m=m: H.make_hydra_3_engine(m)) for n, m in HYDRA_RULES]
    for k, A, factory in settings:
        W = ev.weights_of(factory, px, assets)
        book = rt.replay(A, W, px, assets, i0, i1, COST_BP)
        rows = [{k: r[k] for k in ("day", "equity", "start", "worst_eq", "ret", "cost", "gross", "net", "short")}
                for r in book["rows"]]
        eq = book["rows"][-1]["equity"] if rows else rt.CAPITAL
        peak = max([rt.CAPITAL] + [r["equity"] for r in rows])
        target = A.apply_prop_shield({a: float(W[i1, j]) for j, a in enumerate(assets)},
                                     current_drawdown=max(eq / peak - 1.0, -0.08))
        s = rt.summary(book) if rows else None
        out["rules"][k] = {
            "rows": rows,
            "equity": eq,
            "net_since_start": eq - rt.CAPITAL,
            "last_session": ({"day": rows[-1]["day"], "net": rows[-1]["equity"] - rows[-1]["start"],
                              "return": rows[-1]["equity"] / rows[-1]["start"] - 1.0} if rows else None),
            "worst_fall_intraday": s["max_dd_intraday"] if s else None,
            "firm": rt.prop(book) if rows else None,
            "next_weights": {a: w for a, w in target.items() if w},
        }
    return out


def report(B: dict, generated: str) -> str:
    money = lambda x: f"${x:,.2f}" if x >= 0 else f"-${-x:,.2f}"  # noqa: E731
    lines = [f"# The owner's new rules on paper · {B['label']}", "",
             "**بالعربي:** هذا سجل ورقي للاستراتيجيات الجديدة بس: SOVEREIGN-TITAN-MAX وTITAN-ULTRA وSEC-TSMOM-4، "
             "كل وحدة بوضع eval وfunded، ووياها HYDRA-3-PRO وHYDRA-3-STRICT مثل ما وصلت (بلا فرامل)، بأوزانها "
             "نفسها: يُقاس ولا يُتداول، بلا أوامر ولا فلوس حقيقية. "
             f"يبدأ من إغلاق {B['start']}، وكل حساب يبدأ بـ$200,000.", "",
             f"Updated {generated} · {B['version']} · start {B['start']} · last final session {B['last']} · "
             f"sessions booked: {B['sessions']}", ""]
    if B["sessions"] == 0:
        lines += ["**No session after the start yet.** Each setting stands at its starting $200,000; the first "
                  "session enters the record once its bars are final.", ""]
    if B["bitcoin_waiting"]:
        lines += [f"Bitcoin has no final bar of its own for {', '.join(sorted(B['bitcoin_waiting']))} yet: "
                  "those sessions wait for the next run.", ""]
    lines += ["| Setting | Equity | Net since the start | Last session | Worst fall (adverse extremes) | "
              "A firm's rules (5% a day, 10% in all) | Weights for the next session |",
              "|---|---|---|---|---|---|---|"]
    for k, r in B["rules"].items():
        last = (f"{r['last_session']['day']}: {money(r['last_session']['net'])} "
                f"({100 * r['last_session']['return']:+.2f}%)") if r["last_session"] else "none yet"
        fall = f"{100 * r['worst_fall_intraday']:.2f}%" if r["worst_fall_intraday"] is not None else "none yet"
        firm = r["firm"]
        broke = ("none yet" if firm is None else
                 f"broken on {firm['first_failure']}" if firm["first_failure"] else "not broken")
        w = ", ".join(f"{SYMBOL.get(a, a)} {v:+.4f}" for a, v in sorted(r["next_weights"].items())) or "flat"
        lines.append(f"| {k} | {money(r['equity'])} | {money(r['net_since_start'])} | {last} | {fall} | {broke} | {w} |")
    lines += ["", "Each setting is its own $200,000 paper book: they are never added together. The weights are the "
              "package's own, as the owner sent it; nothing here is a trade, a validation or a promise, and no "
              "backtest figure is added to it. A negative weight is a short sale (bitcoin included), and the weights "
              "can sum to more than the equity: the owner's Islamic condition asks for both to be said.", ""]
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


def load(hist: Path, hist_x: Path) -> tuple[dict, dict]:
    raw = rt.load_history(hist, list(ev.CORE))
    raw_x = {"BTC-USD": json.loads((hist_x / f"{file_name('BTC-USD')}.json").read_text())}
    assert "BTC-USD" in EXTRA
    return raw, raw_x


def main(argv: list[str], now: dt.datetime | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("history")
    ap.add_argument("history_extra")
    ap.add_argument("out")
    ap.add_argument("--today", default=None, help="the UTC date the run stands on (default: the clock's)")
    ap.add_argument("--start", default=START, help="the close the record starts from (default: the handoff's last)")
    a = ap.parse_args(argv)
    now = now or dt.datetime.now(dt.timezone.utc)
    today = a.today or now.strftime("%Y-%m-%d")
    raw, raw_x = load(Path(a.history), Path(a.history_extra))
    B = build(raw, raw_x, today, start=a.start)
    write(B, Path(a.out), now.strftime("%Y-%m-%d %H:%M UTC"))
    print(json.dumps({k: round(r["equity"], 2) for k, r in B["rules"].items()}, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
