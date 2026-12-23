"""Runs the three read-only (accounts #4, #2, #1; #3 was removed 2026-12-19) account checks looks at the signals the bots read from GitHub, at the task that starts late signals again and at the backup there. One line: OK, or PROBLEMS with the account (or SIGNALS, WATCH, BACKUP) named. Never trades."""
import json
import re
import subprocess
import sys
import time
import urllib.request
from datetime import datetime, time as clock, timedelta, timezone
from pathlib import Path

CHECKS = [("ACC4", r"C:\MT5_fp1\health_check_fp1.py"),
          ("ACC2", r"C:\trading_bot\vps\health_check_acc2.py"),
          ("ACC1", r"C:\trading_bot\vps\health_check.py")]


PROP = Path(r"C:\prop\accounts.json")  # accounts that prop.py runs; one is checked here once it has been started


def prop_checks() -> list:
    try:
        return [(n.upper(), r"C:\prop\prop.py", "health", n) for n, a in json.loads(PROP.read_text(encoding="utf-8")).items() if a.get("live")]
    except FileNotFoundError:
        return []
    except (OSError, ValueError, AttributeError) as exc:
        return [("PROP", "", type(exc).__name__)]  # its check then fails, which is what should be seen


BACKUP = Path(r"C:\Users\Administrator\backup_status.txt")  # written by backup_vps.py --auto, every hour at minute 16


def backup_fault(now: datetime) -> str:
    """Why there is no good backup on GitHub, "" when there is one. A NEW file is no fault: it waits to be read and added."""
    try:
        text = BACKUP.read_text(encoding="utf-8").strip()
        at, said = re.fullmatch(r"(\S+)Z (.*)", text, re.S).groups()
        age = (now - datetime.fromisoformat(at + "+00:00")).total_seconds() / 60
        if age > 130:
            return f"its hourly task has not run for {age:.0f} min"
        if not said.startswith("OK"):
            return said[:200]
        last = re.search(r"last backup (\S+?)Z", said).group(1)
        hours = (now - datetime.fromisoformat(last + "+00:00")).total_seconds() / 3600
        return f"the last backup is {hours:.0f} hours old" if hours > 26 else ""
    except (OSError, ValueError, AttributeError) as exc:
        return f"backup_status.txt cannot be read ({type(exc).__name__})"


SIGNALS = "https://raw.githubusercontent.com/rimurukingdemon313/autonomous-bot-trader/{}/book.json"  # as the bots read them: without a sign-in
BOOKS = ("aegis-book-data", "hydra-v2-book-data")


def newest_due(now: datetime):
    """The day the books must have been renewed on by now: GitHub renews them from Tuesday to Saturday, before 15:00 UTC."""
    d = now.date() if now.time() >= clock(15, 0) else now.date() - timedelta(days=1)
    while d.weekday() in (6, 0):  # Sunday, Monday
        d -= timedelta(days=1)
    return d


def read_book(branch: str) -> dict:
    with urllib.request.urlopen(urllib.request.Request(SIGNALS.format(branch), headers={"User-Agent": "check"}), timeout=20) as r:
        return json.loads(r.read())


def signals_fault(now: datetime, read=read_book, wait=time.sleep) -> str:
    """Why the bots cannot trade on their signals, "" when they can: unreadable (the repository has to be public) or not renewed."""
    bad = []
    for b in BOOKS:
        for k in range(3):
            try:
                day = datetime.fromisoformat(read(b)["today"]).date()
                if day < newest_due(now):
                    bad.append(f"{b} has not been renewed since {day}")
                break
            except Exception as exc:  # noqa: BLE001 - whatever stops a bot's read is a fault
                if k == 2:
                    bad.append(f"{b} cannot be read ({exc})"[:110])
                else:
                    wait(5)
    return "; ".join(bad)


WATCH = Path(r"C:\Users\Administrator\signal_watch_status.txt")  # written by signal_watch.py, every 10 minutes


def watch_fault(now: datetime) -> str:
    """Why signals that come late would not be picked up, "" when they would. Prices that are late at the source are no fault: the bots hold."""
    try:
        at, said = re.fullmatch(r"(\S+)Z (.*)", WATCH.read_text(encoding="utf-8").strip(), re.S).groups()
        age = (now - datetime.fromisoformat(at + "+00:00")).total_seconds() / 60
    except (OSError, ValueError, AttributeError) as exc:
        return f"signal_watch_status.txt cannot be read ({type(exc).__name__})"
    if age > 45:
        return f"its task VPS_Signal_Watch has not run for {age:.0f} min"
    return said[:200] if said.startswith(("FAILED", "BACK", "PROBLEM")) else ""


def main() -> int:
    bad = []
    for name, *script in prop_checks() + CHECKS:
        try:
            r = subprocess.run([sys.executable, *script], capture_output=True, text=True, encoding="utf-8",
                               errors="replace", timeout=170)
            first = (r.stdout.strip().splitlines() or ["no output"])[0]
            if first != "OK":
                bad.append(f"{name}: {first if r.stdout.strip() else 'check crashed: ' + r.stderr.strip()[-200:]}")
        except subprocess.TimeoutExpired:
            bad.append(f"{name}: the check did not finish in 170 s")
    fault = signals_fault(datetime.now(timezone.utc))
    if fault:
        bad.append(f"SIGNALS: PROBLEMS, no account can rebalance: {fault}")
    fault = watch_fault(datetime.now(timezone.utc))
    if fault:
        bad.append(f"WATCH: PROBLEMS: {fault}")
    fault = backup_fault(datetime.now(timezone.utc))
    if fault:
        bad.append(f"BACKUP: PROBLEMS: {fault}")
    print("OK" if not bad else "PROBLEMS\n" + "\n".join(bad))
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
