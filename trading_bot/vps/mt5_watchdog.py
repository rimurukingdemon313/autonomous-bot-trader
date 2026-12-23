"""Keeps the Exness MT5 terminal running: starts it if it is not. Run by Task Scheduler (pythonw, no window)."""

import os
import subprocess
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
try:
    from dotenv import load_dotenv
    load_dotenv(REPO / ".env")
except ImportError:
    pass

TERMINAL = os.environ.get("MT5_TERMINAL") or r"C:\Program Files\MetaTrader 5 EXNESS\terminal64.exe"


def running(terminal: str = TERMINAL) -> bool:
    """True if THIS terminal (by its full path) runs. Matching the image name alone is wrong since account #2's
    portable copy (C:\\MT5_ACCOUNT2\\terminal64.exe) has the same name."""
    ps = "Get-Process terminal64 -ErrorAction SilentlyContinue | ForEach-Object { $_.Path }"
    out = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", ps],
                         capture_output=True, text=True, creationflags=0x08000000).stdout
    want = os.path.normcase(os.path.abspath(terminal))
    return any(os.path.normcase(p.strip()) == want for p in out.splitlines() if p.strip())


if __name__ == "__main__":
    if not running() and Path(TERMINAL).exists():
        subprocess.Popen([TERMINAL], cwd=str(Path(TERMINAL).parent))
        (REPO / "logs").mkdir(exist_ok=True)
        with open(REPO / "logs" / "watchdog.log", "a", encoding="utf-8") as f:
            f.write(f"{datetime.now(timezone.utc):%Y-%m-%d %H:%M:%S} UTC | MT5 was not running: started\n")
