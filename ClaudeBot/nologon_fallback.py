"""Keeps the demo bots (accounts 1, 2 and 4) alive after a VPS restart while nobody is logged on to Windows.

Tasks "Claude_NoLogon_Fallback_1/_2/_4" run this every 5 minutes in session 0 (S4U, so no Windows password is stored),
one task per account: a background task gets only 768 KB of desktop heap, which is enough for one MT5, not for three.
(Account 3 was removed on 2026-12-19; its slot went to account 4.)
- Nobody logged on: runs the same watchdog and, when the bot's last good run is 14 minutes old or older, the same bot
  command as the normal tasks. (Until 2026-12-23 the bot ran only if the watchdog had finished before the fifth minute
  of a quarter hour: account 4, which starts at minute 3, had under two minutes, and after a restart it waited for the
  next quarter.)
- Somebody logged on (an RDP session, also a disconnected one): the normal tasks do the work; this only closes the
  terminals it had opened itself in session 0, so that they open again on the desktop.
Who is logged on is asked of quser alone. PowerShell, which takes up to 90 seconds on this one core, is started only when
quser gives no clear answer, or when a terminal opened here has to be handed back.
It holds no trading logic, no login and no password. The bots' own demo lock and kill switches are unchanged.

    --account N       1, 2 or 4 (required)
    --force-nologon   act as if nobody were logged on (used for the test)
"""
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

PY = r"C:\Program Files\Python311\python.exe"
LOG = Path(__file__).with_name("nologon_fallback.log")
ACCOUNT = int(sys.argv[sys.argv.index("--account") + 1])
STATE = Path(__file__).with_name(f"nologon_state_{ACCOUNT}.json")  # {"background": a terminal may be open in session 0, "bot": unix time}
BOT_EVERY = 14 * 60  # seconds between two good runs; the task starts every 5 minutes, so the bot runs every 15
TERMINAL, WATCHDOG, BOT, NORMAL_TASK = {
    1: (r"C:\Program Files\MetaTrader 5 EXNESS\terminal64.exe", [r"C:\trading_bot\vps\mt5_watchdog.py"],
        [r"C:\trading_bot\vps\run_exness_demo.py"], "Exness_MT5_Watchdog"),
    2: (r"C:\MT5_ACCOUNT2\terminal64.exe", [r"C:\trading_bot\vps\mt5_watchdog_acc2.py"],
        [r"C:\trading_bot\vps\run_exness_demo_acc2.py"], "Exness_MT5_Watchdog_Acc2"),
    4: (r"C:\MT5_fp1\terminal64.exe", [r"C:\MT5_fp1\mt5_watchdog_fp1.py"],
        [r"C:\trading_bot_fp1\live\mt5_ftmo_executor.py", "--strategy", "AEGIS_HYDRA_BLEND",
         "--profile", "<profile>", "--broker-sl", "on", "--day-start", "prague", "--account", "fp1"],
        "Exness_MT5_Watchdog_fp1"),
}[ACCOUNT]


def note(msg: str) -> None:
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now(timezone.utc):%Y-%m-%d %H:%M:%S} UTC | acc{ACCOUNT} | {msg}\n")


def ps(command: str) -> str:
    return subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", command],
                          capture_output=True, text=True, timeout=90).stdout


def processes() -> list:
    out = ps("ConvertTo-Json -Compress @(Get-CimInstance Win32_Process -Filter \"Name='terminal64.exe' or "
             "Name='python.exe' or Name='pythonw.exe' or Name='explorer.exe'\" | "
             "Select-Object ProcessId,Name,SessionId,ExecutablePath,CommandLine)")
    return json.loads(out)  # unreadable output raises: then this run does nothing


def logged_on() -> bool:
    """quser lists a disconnected session too. With nobody logged on it says so, and only that sentence counts as "no"."""
    try:
        r = subprocess.run(["quser"], capture_output=True, text=True, timeout=30)
        said = f"{r.stdout}\n{r.stderr}".lower()
        if "administrator" in said:
            return True
        if "no user exists" in said:
            return False
        note(f"quser gave no clear answer (exit {r.returncode}): asking PowerShell")
    except (OSError, subprocess.TimeoutExpired) as exc:
        note(f"quser: {type(exc).__name__}: asking PowerShell")
    return any(p["Name"].lower() == "explorer.exe" and p["SessionId"] > 0 for p in processes())


def load_state() -> dict:
    """What the last run left. Missing or unreadable: a terminal may be open in the background, and the bot is due."""
    try:
        s = json.loads(STATE.read_text(encoding="utf-8"))
        return {"background": s["background"] is not False, "bot": float(s["bot"])}
    except (OSError, ValueError, KeyError, TypeError):
        return {"background": True, "bot": 0.0}


def save_state(state: dict) -> None:
    new = STATE.with_suffix(".new")
    new.write_text(json.dumps(state), encoding="utf-8")
    os.replace(new, STATE)


def run(args: list) -> bool:
    name = Path(args[0]).name
    try:
        r = subprocess.run([PY, *args], cwd=str(Path(args[0]).parent), capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=420)
        note(f"{name}{' ' + args[-1] if len(args) > 1 else ''}: exit {r.returncode}" + (f" | {(r.stdout + r.stderr).strip()[-200:]}" if r.returncode else ""))
        return r.returncode == 0
    except subprocess.TimeoutExpired:
        note(f"{name}: did not finish in 420 s")
        return False


def hand_back(procs: list) -> bool:
    """True when no terminal of this account is left in session 0."""
    mine = [p for p in procs if p["SessionId"] == 0 and os.path.normcase(p["ExecutablePath"] or "") == os.path.normcase(TERMINAL)]
    if not mine:
        return True
    bot = Path(BOT[0]).name
    for _ in range(24):  # never close a terminal under a working bot
        if not any(bot in (p["CommandLine"] or "") for p in processes()):
            break
        time.sleep(5)
    else:
        note("a bot is still working; the terminals are handed back at the next run")
        return False
    for p in mine:
        subprocess.run(["taskkill", "/PID", str(p["ProcessId"])], capture_output=True)
    time.sleep(15)
    for p in mine:
        subprocess.run(["taskkill", "/F", "/PID", str(p["ProcessId"])], capture_output=True)
    ps(f"Start-ScheduledTask {NORMAL_TASK}")
    note("somebody is logged on: closed the background terminal, the normal tasks take over")
    return True


def main() -> None:
    began = time.time()  # the bot's turn is counted from here, however long the rest takes
    force = "--force-nologon" in sys.argv
    state = load_state()
    if not force and logged_on():
        if state["background"] and hand_back(processes()):
            save_state({"background": False, "bot": 0.0})  # when they log off, the bot runs at the first start
        return
    save_state({**state, "background": True})  # before the watchdog: it may open the terminal here
    run(WATCHDOG)
    if force or not 0 <= began - state["bot"] < BOT_EVERY:  # a time still to come (the clock was set back) counts as due
        good = run(BOT)
        save_state({"background": True, "bot": began if good else 0.0})  # a run that failed is tried again in 5 minutes


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # noqa: BLE001
        note(f"ERROR {type(exc).__name__}")
        raise
