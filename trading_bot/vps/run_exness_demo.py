"""Exness MT5 DEMO runner for this VPS (branch vps-exness-demo; never merged into main).

A thin wrapper around live/mt5_ftmo_executor.py, which is used unchanged: its demo lock (server name AND
ACCOUNT_TRADE_MODE_DEMO, ALLOW_LIVE_ACCOUNT = False), its kill switches (-3.8% daily, -8.0% total), its order
journal and its spread / slippage / swap / commission log all apply as they are. This wrapper only adds:

  1. one more safety check: the terminal's login must match EXNESS_LOGIN_SHA256 and its server EXNESS_SERVER (from
     .env); any other account, demo or not, is refused before the executor runs. The number is never logged;
  2. every file the executor writes goes to C:\\trading_bot\\logs (gitignored), and its CSV is named
     logs/exness_demo_execution.csv;
  3. each run's output is appended to logs/bot_runs.log, since the scheduled task runs without a console.

No password is read or stored here: MT5 itself keeps the saved login.

    python vps\\run_exness_demo.py --dry-run     reads the account and the record, prints the plan, sends nothing
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
LOGS = REPO / "logs"

try:
    from dotenv import load_dotenv
    load_dotenv(REPO / ".env")
except ImportError:  # pragma: no cover
    pass


def load_executor():
    spec = importlib.util.spec_from_file_location("mt5_ftmo_executor", REPO / "live" / "mt5_ftmo_executor.py")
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


def login_hash(login) -> str:
    return hashlib.sha256(str(int(login)).encode()).hexdigest()


def check_identity(mt5, terminal: str | None, login_sha256: str, server: str) -> None:
    """The terminal must be logged in to this exact demo account. The login number is compared by hash and never
    printed or logged (the repository is public)."""
    if not (mt5.initialize(terminal) if terminal else mt5.initialize()):
        raise RuntimeError(f"MT5 initialize() failed ({mt5.last_error()}): is the Exness terminal logged in?")
    try:
        acc = mt5.account_info()
        if acc is None or not getattr(acc, "login", 0):
            raise RuntimeError("account_info() returned no account: is the terminal logged in?")
        if login_hash(acc.login) != login_sha256.lower() or str(acc.server) != server:
            raise RuntimeError(f"wrong account: the terminal is on another login or on server {acc.server!r} "
                               f"(expected {server!r}). Refused.")
    finally:
        mt5.shutdown()


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Exness MT5 DEMO runner (VPS)")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    LOGS.mkdir(exist_ok=True)
    strategy = os.environ.get("BOT_STRATEGY", "AEGIS_SAFE")
    terminal = os.environ.get("MT5_TERMINAL") or None
    login_sha, server = os.environ.get("EXNESS_LOGIN_SHA256", ""), os.environ.get("EXNESS_SERVER", "")
    ex = load_executor()
    if ex._mt5 is None:
        say("NO TRADE: the MetaTrader5 package is not installed")
        return 2
    if len(login_sha) != 64 or not server:
        say("NO TRADE: EXNESS_LOGIN_SHA256 / EXNESS_SERVER missing from C:\\trading_bot\\.env")
        return 2
    now = datetime.now(timezone.utc)
    try:
        check_identity(ex._mt5, terminal, login_sha, server)
        r = ex.run(ex._mt5, strategy, now, LOGS, a.dry_run, out=say, terminal=terminal)
        msg, code = r["status"], 0
    except (ex.SafetyStop, ex.AmbiguousExecution, RuntimeError) as exc:
        msg, code = f"NO TRADE: {exc}", 1
    say(f"[{'DRY' if a.dry_run else 'RUN'} {strategy}] {msg}")
    if not a.dry_run:
        try:
            (LOGS / ex.FILES["last_run"]).write_text(f"{now:%Y-%m-%d %H:%M:%S} UTC | {strategy} | {msg}\n",
                                                     encoding="utf-8")
        except OSError:
            pass
    return code


if __name__ == "__main__":
    sys.exit(main())
