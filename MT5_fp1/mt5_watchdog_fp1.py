"""Keeps account #4's portable Exness terminal (C:\\MT5_fp1) running. Run by Task Scheduler every 5 minutes.

Starts it with /portable if that exact path is not running; MT5 logs in by itself with its saved password.
Lives outside every repository. Never trades, never reads or prints a login. Other terminals are never touched.
"""
import subprocess
from datetime import datetime, timezone
from pathlib import Path

TERM = r"C:\MT5_fp1\terminal64.exe"
LOG = Path(r"C:\MT5_fp1\watchdog.log")


def running() -> bool:
    ps = "Get-Process terminal64 -ErrorAction SilentlyContinue | ForEach-Object { $_.Path }"
    out = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", ps],
                         capture_output=True, text=True, creationflags=0x08000000).stdout
    return TERM.lower() in [p.strip().lower() for p in out.splitlines()]


if __name__ == "__main__":
    if not running():
        subprocess.Popen([TERM, "/portable"], cwd=str(Path(TERM).parent))
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(f"{datetime.now(timezone.utc):%Y-%m-%d %H:%M:%S} UTC | MT5 #4 was not running: started with /portable\n")
