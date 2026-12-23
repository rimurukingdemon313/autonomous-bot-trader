"""Health check for account #2 (portable terminal C:\\MT5_ACCOUNT2). Read-only: prints OK or the problems.

It logs in with the local credentials only to read the account; it never trades and never prints the login.
"""

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mt5_watchdog import running  # noqa: E402
from run_exness_demo_acc2 import ENV, LOGS, load_env  # noqa: E402


def main() -> int:
    now = datetime.now(timezone.utc)
    probs, info = [], []
    e = load_env(ENV)
    lr = LOGS / "ftmo_last_run.txt"
    if not lr.exists():
        probs.append("acc2 bot has never run")
    else:
        age = (now.timestamp() - lr.stat().st_mtime) / 60
        txt = lr.read_text(encoding="utf-8").strip()
        if age > 40:
            probs.append(f"acc2 bot last ran {age:.0f} min ago (should be every 15)")
        if any(w in txt for w in ("NO TRADE", "KILL", "halted", "UNKNOWN")):
            probs.append(f"acc2 last run: {txt.split('|')[-1].strip()[:150]}")
        info.append(f"last run {age:.0f} min ago: {txt.split('|')[-1].strip()[:80]}")
    if (LOGS / "ftmo_halt.json").exists():
        probs.append("acc2 HALT file present")
    if not running(e["ACC2_TERMINAL"]):
        probs.append("acc2 MT5 terminal is not running")
    else:
        try:
            import MetaTrader5 as m
            if not m.initialize(path=e["ACC2_TERMINAL"], login=int(e["ACC2_LOGIN"]), password=e["ACC2_PASSWORD"],
                                server=e["ACC2_SERVER"], portable=True, timeout=60000):
                probs.append(f"acc2 MT5 initialize failed: {m.last_error()}")
            else:
                t, a = m.terminal_info(), m.account_info()
                if not t or not t.connected:
                    probs.append("acc2 MT5 not connected")
                if not t or not t.trade_allowed:
                    probs.append("acc2 Algo Trading is OFF")
                if a and a.login:
                    sp = LOGS / "ftmo_state.json"
                    if sp.exists():
                        s = json.loads(sp.read_text(encoding="utf-8"))
                        init = s["initial_balance"]
                        ref = (s.get("day") or {}).get("reference", init)
                        tot, day = a.equity / init - 1, (a.equity - ref) / init
                        if day <= -0.025:
                            probs.append(f"acc2 daily loss {day:+.2%} (kill switch at -3.4%)")
                        if tot <= -0.05:
                            probs.append(f"acc2 total drawdown {tot:+.2%} (kill switch at -7.5%)")
                        info.append(f"equity {a.equity:,.2f} ({tot:+.2%} total, {day:+.2%} today)")
                    else:
                        info.append(f"equity {a.equity:,.2f} (no state yet)")
                    info.append(f"{len(m.positions_get() or [])} positions")
                m.shutdown()
        except Exception as exc:  # noqa: BLE001
            probs.append(f"acc2 check failed: {type(exc).__name__}")
    print("PROBLEMS: " + " | ".join(probs) if probs else "OK")
    print("INFO: " + " | ".join(info))
    return 1 if probs else 0


if __name__ == "__main__":
    raise SystemExit(main())
