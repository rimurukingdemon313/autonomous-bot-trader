"""Read-only numbers for the owner's daily report (12:00 Baghdad). Never trades, never prints a login.

    python daily_report.py          prints the report data and saves today's equity for tomorrow's comparison
    python daily_report.py --test   the same, without saving
"""
import csv
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import MetaTrader5 as m

sys.path.insert(0, r"C:\trading_bot\vps")
from run_exness_demo_acc2 import ENV, load_env  # noqa: E402

SNAP = Path(__file__).with_name("daily_equity.json")
PROP = Path(r"C:\prop\accounts.json")
PROP_SNAP = PROP.with_name("daily_equity.json")
BAGHDAD = timezone(timedelta(hours=3))
NOW = datetime.now(timezone.utc)
SINCE = NOW - timedelta(hours=24)


def bag(t: datetime) -> str:
    return t.astimezone(BAGHDAD).strftime("%m-%d %H:%M")


SIGNALS = Path(__file__).with_name("signal_watch.log")  # one line each time what signal_watch.py finds changes


def signals() -> None:
    """When the newest session's prices came, and when the books held it. A day whose prices came after 19:30 UTC had no rebalance."""
    print("\n== SIGNALS, last 24 hours (no rebalance on a day when the books got the session of the day before after 22:30 Baghdad, or not at all)")
    try:
        for line in SIGNALS.read_text(encoding="utf-8").splitlines():
            at, said = line.split("Z ", 1)
            if (t := datetime.fromisoformat(at + "+00:00")) >= SINCE:
                print(f"  {bag(t)} {said}")
    except (OSError, ValueError) as exc:
        print(f"  signal_watch.log cannot be read ({type(exc).__name__})")


def main() -> int:
    e = load_env(ENV)
    accounts = [  # account #4 leads (the owner's priority since 2026-12-19), then #2, then #1; #3 was removed
        ("ACC4 BLEND", Path(r"C:\trading_bot_fp1\live\accounts\fp1"), "ftmo_demo_log.csv",
         dict(path=r"C:\MT5_fp1\terminal64.exe", portable=True)),
        ("ACC2 AEGIS_SAFE", Path(r"C:\MT5_ACCOUNT2\bot_logs"), "exness_demo_execution.csv",
         dict(path=e["ACC2_TERMINAL"], login=int(e["ACC2_LOGIN"]), password=e["ACC2_PASSWORD"],
              server=e["ACC2_SERVER"], portable=True)),
        ("ACC1 HYDRA_V2_SAFE", Path(r"C:\trading_bot\logs"), "exness_demo_execution.csv",
         dict(path=r"C:\Program Files\MetaTrader 5 EXNESS\terminal64.exe")),
    ]
    # accounts that prop.py runs lead the report once started; their amounts are kept in their own folder, which no backup publishes
    book = json.loads(PROP.read_text(encoding="utf-8")) if PROP.exists() else {}
    prop = {n.upper(): a for n, a in book.items() if a.get("live")}
    accounts = [(k, Path(a["bot"]) / "live" / "accounts" / k.lower(), "ftmo_demo_log.csv", dict(path=a["terminal"], portable=True))
                for k, a in prop.items()] + accounts
    limits = {"ACC4 BLEND": "-3.4%"}
    snaps = json.loads(SNAP.read_text(encoding="utf-8")) if SNAP.exists() else []
    prev = snaps[-1] if snaps else None
    prop_snaps = json.loads(PROP_SNAP.read_text(encoding="utf-8")) if PROP_SNAP.exists() else []
    before = {**((prev or {}).get("equity") or {}), **(prop_snaps[-1]["equity"] if prop_snaps else {})}
    print(f"now {bag(NOW)} Baghdad | previous report: {prev['time'] if prev else 'none (this is the first)'}")
    equity = {}
    for name, root, log, kw in accounts:
        print(f"\n== {name}")
        if not m.initialize(timeout=90000, **kw):
            print("  MT5 FAILED:", m.last_error())
            continue
        try:
            a = m.account_info()
            sp = root / "ftmo_state.json"
            st = json.loads(sp.read_text(encoding="utf-8")) if sp.exists() else {"initial_balance": a.balance}
            init, ref = st["initial_balance"], (st.get("day") or {}).get("reference")
            equity[name] = a.equity
            old = before.get(name)
            print(f"  equity {a.equity:,.2f} | total {a.equity - init:+,.2f} ({a.equity / init - 1:+.2%}) | since previous "
                  f"report {f'{a.equity - old:+,.2f}' if old else 'n/a'} | kill-switch day "
                  f"{f'{(a.equity - ref) / init:+.2%}' if ref else 'n/a'} (limit {limits.get(name) or ('-3.4%' if st.get('profile') else '-3.8%')}) | floating {a.profit:+,.2f}")
            groups = {}
            for p in m.positions_get() or []:
                g = groups.setdefault((p.symbol, "BUY" if p.type == 0 else "SELL"), [0.0, 0.0, 0.0, 0.0, p.price_current])
                g[0] += p.volume
                g[1] += p.volume * p.price_open
                g[2] += p.profit
                g[3] += p.swap
            for (sym, side), (vol, pv, pnl, swap, cur) in groups.items():
                print(f"  open: {sym} {side} {vol:.2f} avg {pv / vol:.3f} now {cur} pnl {pnl:+,.2f} swap {swap:+,.2f}")
            rows = []
            if (root / log).exists():
                with open(root / log, encoding="utf-8") as f:
                    rows = list(csv.DictReader(f))
            for r in rows:
                t = datetime.strptime(r["utc_time"], "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
                if t < SINCE:
                    continue
                print(f"  event {bag(t)} {r['event']} session {r['record_session']} orders {r['orders_done']}/{r['orders_sent']}"
                      f" swap_total {r['swap_total_usd']} notes: {r['notes'] or '-'}")
                for o in json.loads(r["orders"] or "[]") if r["event"] == "REBALANCE" else []:
                    print(f"    {o['symbol']} {o['side']} {o['lots']} fill {o.get('fill')} spread {o.get('spread_bps')} bps "
                          f"slip {o.get('slippage_bps')} bps {o['result']}")
            closed = [d for d in m.history_deals_get(SINCE, NOW + timedelta(days=1)) or [] if d.symbol and d.entry != 0]
            print(f"  realized in 24 h: {sum(d.profit + d.swap + d.commission for d in closed):+,.2f} ({len(closed)} closing deals)")
            print("  HALT FILE PRESENT" if (root / "ftmo_halt.json").exists() else "  kill switch not fired")
        finally:
            m.shutdown()
    print(f"\nSUM equity {sum(equity.values()):,.2f} over {len(equity)} accounts")
    signals()
    if "--test" not in sys.argv and len(equity) == len(accounts):
        if prop:
            prop_snaps.append({"time": bag(NOW) + " Baghdad", "equity": {k: v for k, v in equity.items() if k in prop}})
            PROP_SNAP.write_text(json.dumps(prop_snaps[-400:], indent=1), encoding="utf-8")
        snaps.append({"time": bag(NOW) + " Baghdad", "equity": {k: v for k, v in equity.items() if k not in prop}})
        SNAP.write_text(json.dumps(snaps[-400:], indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
