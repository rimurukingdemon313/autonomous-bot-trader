"""Health check for the Exness demo bot. Read-only. Prints OK, or one line per problem. Never prints the login."""

import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
LOGS = REPO / "logs"
TERMINAL = r"C:\Program Files\MetaTrader 5 EXNESS\terminal64.exe"


def main() -> int:
    now = datetime.now(timezone.utc)
    probs, info = [], []
    lr = LOGS / "ftmo_last_run.txt"
    if not lr.exists():
        probs.append("bot has never run (no ftmo_last_run.txt)")
    else:
        age = (now.timestamp() - lr.stat().st_mtime) / 60
        txt = lr.read_text(encoding="utf-8").strip()
        if age > 40:
            probs.append(f"bot last ran {age:.0f} min ago (should be every 15)")
        if any(w in txt for w in ("NO TRADE", "KILL", "halted", "UNKNOWN")):
            probs.append(f"last run: {txt.split('|')[-1].strip()[:150]}")
        info.append(f"last run {age:.0f} min ago: {txt.split('|')[-1].strip()[:80]}")
    halt = LOGS / "ftmo_halt.json"
    if halt.exists():
        probs.append(f"HALT file present: {halt.read_text(encoding='utf-8')[:150]}")
    ps = "Get-Process terminal64 -ErrorAction SilentlyContinue | ForEach-Object { $_.Path }"
    out = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", ps],
                         capture_output=True, text=True).stdout
    if TERMINAL.lower() not in [p.strip().lower() for p in out.splitlines()]:  # by path: account #2 has the same name
        probs.append("MT5 terminal is not running")
    try:
        import MetaTrader5 as m
        if not m.initialize(TERMINAL):
            probs.append(f"MT5 initialize failed: {m.last_error()}")
        else:
            t, a = m.terminal_info(), m.account_info()
            if not t or not t.connected:
                probs.append("MT5 not connected to the broker")
            if not t or not t.trade_allowed:
                probs.append("Algo Trading button is OFF")
            if not a or not a.login:
                probs.append("MT5 not logged in")
            else:
                s = json.loads((LOGS / "ftmo_state.json").read_text(encoding="utf-8"))
                init, ref = s["initial_balance"], (s.get("day") or {}).get("reference", s["initial_balance"])
                tot, day = a.equity / init - 1, (a.equity - ref) / init
                info.append(f"equity {a.equity:,.2f} ({tot:+.2%} total, {day:+.2%} today), "
                            f"{len(m.positions_get() or [])} positions")
                if day <= -0.025:
                    probs.append(f"daily loss {day:+.2%} (kill switch at -3.8%)")
                if tot <= -0.05:
                    probs.append(f"total drawdown {tot:+.2%} (kill switch at -8%)")
            m.shutdown()
    except Exception as exc:  # noqa: BLE001
        probs.append(f"check failed: {exc}")
    print("PROBLEMS: " + " | ".join(probs) if probs else "OK")
    print("INFO: " + " | ".join(info))
    return 1 if probs else 0


if __name__ == "__main__":
    raise SystemExit(main())
