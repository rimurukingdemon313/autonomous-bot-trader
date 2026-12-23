"""Exness MT5 DEMO runner for ACCOUNT #2 (branch vps-exness-demo; never merged into main).

Account #2 runs in its own portable terminal (C:\\MT5_ACCOUNT2, started with /portable) so it never touches
account #1. Its settings and credentials live in C:\\MT5_ACCOUNT2\\account2.env, outside every git repository, and
its state, journal and logs in C:\\MT5_ACCOUNT2\\bot_logs (a separate state file, so its strategy and starting balance
are locked independently of account #1).

The executor is used unchanged, from ACC2_REPO (its own worktree, so account #1's copy stays as it is) with the risk
profile ACC2_PROFILE: its demo lock (server name AND ACCOUNT_TRADE_MODE_DEMO, ALLOW_LIVE_ACCOUNT = False), its kill
switches (the profile's: -3.4% daily, -7.5% total), its order journal, its skipping of
markets the broker does not list (IWM, TLT on Exness) and its spread / slippage / swap log all apply as they are.
This wrapper only:
  1. logs the portable terminal in with the local credentials, then refuses anything but a DEMO account whose login
     and server equal ACC2_LOGIN / ACC2_SERVER (the number and the password are never printed or logged);
  2. points every executor file to C:\\MT5_ACCOUNT2\\bot_logs, with its CSV named exness_demo_execution.csv.

    python vps\\run_exness_demo_acc2.py --dry-run     reads the account and the record, prints the plan, sends nothing
"""

from __future__ import annotations

import argparse
import importlib.util
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
HOME = Path(r"C:\MT5_ACCOUNT2")
ENV = HOME / "account2.env"
LOGS = HOME / "bot_logs"  # not "logs": the portable terminal writes its own logs there


def load_env(path: Path) -> dict:
    out = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            out[k.strip()] = v.strip()
    return out


def load_executor(repo: Path = REPO):
    spec = importlib.util.spec_from_file_location("mt5_ftmo_executor", repo / "live" / "mt5_ftmo_executor.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod  # dataclasses look the module up while it loads
    spec.loader.exec_module(mod)
    mod.FILES = dict(mod.FILES, log="exness_demo_execution.csv")  # read by Files() when each run starts
    return mod


def say(line: str) -> None:
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    try:
        with open(LOGS / "bot_runs.log", "a", encoding="utf-8") as f:
            for ln in str(line).splitlines() or [""]:
                f.write(f"{stamp} UTC | {ln}\n")
    except OSError:
        pass
    print(line)


def login_and_check(mt5, e: dict) -> None:
    """Log the portable terminal in to account #2 and refuse anything but that exact DEMO account."""
    ok = mt5.initialize(path=e["ACC2_TERMINAL"], login=int(e["ACC2_LOGIN"]), password=e["ACC2_PASSWORD"],
                        server=e["ACC2_SERVER"], portable=True, timeout=90000)
    if not ok:
        raise RuntimeError(f"MT5 #2 initialize() failed ({mt5.last_error()})")
    try:
        acc = mt5.account_info()
        if acc is None or not getattr(acc, "login", 0):
            raise RuntimeError("account #2: account_info() returned no account")
        if int(acc.login) != int(e["ACC2_LOGIN"]) or str(acc.server) != e["ACC2_SERVER"]:
            raise RuntimeError(f"account #2: wrong account or server {acc.server!r}. Refused.")
        if acc.trade_mode != mt5.ACCOUNT_TRADE_MODE_DEMO:
            raise RuntimeError("account #2: not a DEMO account. Refused.")
    finally:
        mt5.shutdown()


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Exness MT5 DEMO runner, account #2 (VPS)")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    LOGS.mkdir(exist_ok=True)
    try:
        e = load_env(ENV)
        strategy, terminal = e["ACC2_STRATEGY"], e["ACC2_TERMINAL"]
        for k in ("ACC2_LOGIN", "ACC2_PASSWORD", "ACC2_SERVER", "ACC2_REPO", "ACC2_PROFILE"):
            if not e.get(k):
                raise KeyError(k)
    except (OSError, KeyError) as exc:
        say(f"NO TRADE: {ENV} is missing or incomplete ({type(exc).__name__}: {exc})")
        return 2
    ex = load_executor(Path(e["ACC2_REPO"]))
    if ex._mt5 is None:
        say("NO TRADE: the MetaTrader5 package is not installed")
        return 2
    now = datetime.now(timezone.utc)
    try:
        login_and_check(ex._mt5, e)
        r = ex.run(ex._mt5, strategy, now, LOGS, a.dry_run, out=say, terminal=terminal, portable=True,
                   profile=e["ACC2_PROFILE"])
        msg, code = r["status"], 0
    except (ex.SafetyStop, ex.AmbiguousExecution, RuntimeError) as exc:
        msg, code = f"NO TRADE: {exc}", 1
    say(f"[ACC2 {'DRY' if a.dry_run else 'RUN'} {strategy}] {msg}")
    if not a.dry_run:
        try:
            (LOGS / ex.FILES["last_run"]).write_text(f"{now:%Y-%m-%d %H:%M:%S} UTC | {strategy} | {msg}\n",
                                                     encoding="utf-8")
        except OSError:
            pass
    return code


if __name__ == "__main__":
    sys.exit(main())
