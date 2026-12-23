"""Keeps account #2's portable Exness terminal (C:\\MT5_ACCOUNT2) running and logged in. Run by Task Scheduler.

It starts the portable copy with /portable if that exact path is not running, then logs it in with the local
credentials (C:\\MT5_ACCOUNT2\\account2.env, outside every repository). It never trades and never prints the login.
Account #1's terminal is never touched.
"""

import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mt5_watchdog import running  # noqa: E402  (matches by full path)
from run_exness_demo_acc2 import ENV, LOGS, load_env  # noqa: E402


def note(msg: str) -> None:
    LOGS.mkdir(exist_ok=True)
    with open(LOGS / "watchdog.log", "a", encoding="utf-8") as f:
        f.write(f"{datetime.now(timezone.utc):%Y-%m-%d %H:%M:%S} UTC | {msg}\n")


if __name__ == "__main__":
    e = load_env(ENV)
    term = e["ACC2_TERMINAL"]
    if not running(term) and Path(term).exists():
        subprocess.Popen([term, "/portable"], cwd=str(Path(term).parent))
        note("MT5 #2 was not running: started with /portable")
        time.sleep(30)
        try:
            import MetaTrader5 as m
            ok = m.initialize(path=term, login=int(e["ACC2_LOGIN"]), password=e["ACC2_PASSWORD"],
                              server=e["ACC2_SERVER"], portable=True, timeout=90000)
            note("MT5 #2 logged in" if ok else f"MT5 #2 login failed: {m.last_error()}")
            m.shutdown()
        except Exception as exc:  # noqa: BLE001
            note(f"MT5 #2 login error: {type(exc).__name__}")
