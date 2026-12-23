"""Read-only health check for the fourth demo account (executor 1.12.0, --account fp1, AEGIS_HYDRA_BLEND <profile>,
--broker-sl on: every position must carry a stop loss on the broker's server; --day-start prague). Prints OK or PROBLEMS.

Lives outside every repository. Never trades, never prints the login.
"""
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ACC = Path(r"C:\trading_bot_fp1\live\accounts\fp1")
TERMINAL = r"C:\MT5_fp1\terminal64.exe"


def main() -> int:
    now = datetime.now(timezone.utc)
    probs, info = [], []
    lr = ACC / "ftmo_last_run.txt"
    if not lr.exists():
        probs.append("fp1 bot has never run")
    else:
        age = (now.timestamp() - lr.stat().st_mtime) / 60
        txt = lr.read_text(encoding="utf-8").strip()
        if age > 40:
            probs.append(f"fp1 bot last ran {age:.0f} min ago (should be every 15)")
        if any(w in txt for w in ("NO TRADE", "KILL", "halted", "UNKNOWN", "UNPROTECTED", "NO STOP", "ON DEFAULTS", "LIVE ACCOUNT", "NOT TRADED")):
            probs.append(f"fp1 last run: {txt.split('|')[-1].strip()[:150]}")
        info.append(f"last run {age:.0f} min ago: {txt.split('|')[-1].strip()[:80]}")
    lk = ACC / "ftmo_run.lock"  # 1.12.0: its time is when the last run began; a run ends itself after 13 minutes
    if lk.exists() and lr.exists() and lk.stat().st_mtime > lr.stat().st_mtime and now.timestamp() - lk.stat().st_mtime > 840:
        probs.append(f"fp1 a run has been working for {(now.timestamp() - lk.stat().st_mtime) / 60:.0f} min")
    hg = ACC / "ftmo_hang.txt"
    if hg.exists() and hg.stat().st_size and now.timestamp() - hg.stat().st_mtime < 7200:
        probs.append("fp1 a run hung inside MT5 in the last two hours and was ended (ftmo_hang.txt)")
    if (ACC / "ftmo_state.json").exists() and not (ACC / "ftmo_account.json").exists():
        probs.append("fp1 the account's fingerprint (ftmo_account.json) is missing")
    if (ACC / "ftmo_halt.json").exists():
        try:
            kind = json.loads((ACC / "ftmo_halt.json").read_text(encoding="utf-8")).get("kind")
        except Exception:  # noqa: BLE001
            kind = None
        probs.append("fp1 TARGET reached: closed and stopped by design" if kind == "target" else "fp1 HALT file present")
    ps = "Get-Process terminal64 -ErrorAction SilentlyContinue | ForEach-Object { $_.Path }"
    out = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", ps],
                         capture_output=True, text=True).stdout
    if TERMINAL.lower() not in [p.strip().lower() for p in out.splitlines()]:
        probs.append("fp1 MT5 terminal is not running")
    else:
        try:
            import MetaTrader5 as m
            if not m.initialize(path=TERMINAL, portable=True, timeout=60000):
                probs.append(f"fp1 MT5 initialize failed: {m.last_error()}")
            else:
                t, a = m.terminal_info(), m.account_info()
                if not t or not t.connected:
                    probs.append("fp1 MT5 not connected")
                if not t or not t.trade_allowed:
                    probs.append("fp1 Algo Trading is OFF")
                if not a or not a.login:
                    probs.append("fp1 MT5 not logged in")
                else:
                    sp = ACC / "ftmo_state.json"
                    s = json.loads(sp.read_text(encoding="utf-8")) if sp.exists() else None
                    if s is not None:
                        init = s["initial_balance"]
                        ref = (s.get("day") or {}).get("reference", init)
                        tot, day = a.equity / init - 1, (a.equity - ref) / init
                        if day <= -0.025:
                            probs.append(f"fp1 daily loss {day:+.2%} (kill switch at -3.4%)")
                        if tot <= -0.05:
                            probs.append(f"fp1 total drawdown {tot:+.2%} (kill switch at -7.5%)")
                        info.append(f"equity {a.equity:,.2f} ({tot:+.2%} total, {day:+.2%} today)")
                    else:
                        info.append(f"equity {a.equity:,.2f} (no state yet)")
                    pos = m.positions_get()
                    if pos is None:
                        probs.append("fp1 positions could not be read")
                        pos = []
                    bare = [p for p in pos if not p.sl]
                    if s is not None and s.get("broker_sl") and bare:
                        probs.append(f"fp1 {len(bare)} of {len(pos)} positions have no broker stop loss ("
                                     + ", ".join(p.symbol for p in bare) + ")")
                    info.append(f"{len(pos)} positions, {len(pos) - len(bare)} with a broker stop")
                m.shutdown()
        except Exception as exc:  # noqa: BLE001
            probs.append(f"fp1 check failed: {type(exc).__name__}")
    print("PROBLEMS: " + " | ".join(probs) if probs else "OK")
    print("INFO: " + " | ".join(info))
    return 1 if probs else 0


if __name__ == "__main__":
    raise SystemExit(main())
