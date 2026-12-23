"""Runs the three read-only (accounts #4, #2, #1; #3 was removed 2026-12-19) account checks and looks at the backup on GitHub. One line: OK, or PROBLEMS with the account (or BACKUP) named. Never trades."""
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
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
    fault = backup_fault(datetime.now(timezone.utc))
    if fault:
        bad.append(f"BACKUP: PROBLEMS: {fault}")
    print("OK" if not bad else "PROBLEMS\n" + "\n".join(bad))
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
