"""FTMO MT5 demo executor: follows one paper record's daily weights on an MT5 DEMO account, and nothing else.

Built from the owner's handoff, research/external/ftmo-mt5/FTMO_MT5_VPS_BOT_HANDOFF.md (stored as received), with the
changes listed in live/README.md. Who decides what:

    the paper record on GitHub    the strategy's weights: the only place a position size is decided
      -> this executor            FTMO limits: it may only scale down or refuse, never add
      -> MetaTrader 5 DEMO        the account it trades

DEMO ONLY. Two independent signals must agree before anything can reach the broker, and missing evidence fails:
ours, the trade server the terminal is logged in to names a demo server (FTMO's "...Demo...", Exness's
"...Trial...") and nothing live; the broker's, its own
account record says ACCOUNT_TRADE_MODE_DEMO. Checked when the run starts, after connecting, before orders are built
and again before every order is sent. A contradiction latches a halt that only a person can clear. An account that is
not a demo by both signals is traded only when the run itself names it: --live-account with the token --lock-account
prints for that one account (1.12.0). Nothing stores the flag, so a run without it trades a demo only.

One folder, one account, one run at a time (1.12.0). The folder keeps a salted hash of its account's number, never the
number, and refuses any other account the terminal is logged in to before a position is read. A second run that starts
while one is still working does nothing.

An order that adds exposure is sent once. Its intent is saved before it is sent, and one whose outcome is unknown
stops the run; once it has had time to settle, the broker's own positions decide what happened. A close goes on until
the broker's list shows the position gone: the list is read again before a second request, and neither an unanswered
close nor a file that cannot be written keeps the other positions open.

Run it every 15 minutes (live/setup_ftmo_vps.bat schedules that). Every run checks the kill switches. A rebalance
happens once per paper session, inside the US session (15:00-19:30 UTC, Monday to Friday), once the record has booked
that session.

Two settings belong to an account, like its profile: a run that names one stores it, a run that does not keeps it.
--broker-sl on gives every position a stop loss held on the broker's server, sent inside its opening order (some firms,
CTI among them, require one within 60 seconds) and then looked for on the broker's list; a position without one 45
seconds later is closed. The stops are placed so that all of them reached together land on the nearer kill floor. Off
by default. --day-start says when the account's trading day begins, which is when the daily stop's reference resets:
prague (Prague midnight, the default), ny-close (17:00 New York) or a fixed utc+H / utc-H / utc+H:MM; several of them,
separated by commas, are all followed and the strictest counts. The reference is the equity at that very moment, worked
out from the broker's own deals and prices when the run comes later.

Before a weekend or a holiday (1.12.0) the stops move nearer, 3.5% of the initial balance instead of 4.3%, and the last
rebalance keeps the book small enough for a gap about as bad as any since 2008: a gap jumps a stop.

The limits hold for the closed balance too, which some firms count instead of equity (CTI's pages: closed trades
only). When the losing positions, closed at their stops, could take it past its floor while the winners stay open, the
whole book is closed, winners first, and opened again (BANK).

    python live/mt5_ftmo_executor.py --strategy AEGIS_SAFE --dry-run   reads everything, prints the plan, sends nothing
    python live/mt5_ftmo_executor.py --strategy AEGIS_HYDRA_BLEND --profile fp_phase1_balanced --dry-run
    python live/mt5_ftmo_executor.py --strategy AEGIS_HYDRA_BLEND --broker-sl on --day-start utc+2 --dry-run
"""

from __future__ import annotations

import argparse
import csv
import faulthandler
import hashlib
import json
import math
import os
import random
import re
import statistics
import sys
import threading
import time as _time
import traceback
import urllib.request
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path

try:
    import MetaTrader5 as _mt5  # Windows only; tests pass a fake broker
except ImportError:  # pragma: no cover - the Linux CI has no terminal
    _mt5 = None

# 1.13.0, from the demo accounts' own days: a record that goes back to an older session is not traded again, a change of
# profile moves the stops before anything is judged by them, an account that is not a demo trades its whole book or
# nothing, and names with a slash are known. (1.12.0: the second half of the audit of 2026-12-22.)
VERSION = "ftmo-mt5-executor-1.13.0"

# The handoff's lock, kept. This build refuses to run at all if it is ever set True: an account that is not a demo is
# traded only when a run names that one account (--live-account), never by an edited constant.
ALLOW_LIVE_ACCOUNT = False
MAGIC_NUMBER = 20261210
DAILY_KILL_PCT = -0.038  # of the initial balance, below the day's reference (FTMO's own limit: -5%)
TOTAL_KILL_PCT = -0.080  # of the initial balance (FTMO's own limit: -10%)
SHIELD = ((-0.075, 0.25), (-0.050, 0.50))  # the handoff's drawdown shield, from the initial balance: it only scales down
# The owner's three AEGIS_SAFE profiles (2026-12-16). A profile is chosen by the operator for one account, never by
# the account's results: the multiplier is fixed for the whole phase, and everything that follows from adverse state
# (the drawdown throttle, the two stops) only ever scales down or stops. Markets the profile does not trade (TLT, IWM)
# are always zero, so no weight is moved onto another market.
PROFILE_ZEROED = ("TLT", "IWM")
# A challenge phase is passed once its target is reached: the bot then closes everything and stops, so a reached
# target is never given back and the closed balance shows it. The lock fires a little above the target so the cost
# of closing still leaves the balance at or above it. A funded account has no target.
# TightGuard (the owner, 2026-12-16, from the VPS session's aegis-profiles branch): phase1 and phase2 scale down
# earlier and deeper than the first profiles did (0.65x at -5.0%, 0.35x at -6.8%).
TIGHT_GUARD = ((-0.058, 0.20), (-0.042, 0.45), (-0.025, 0.70))
PROFILES = {
    "phase1": {"mult": 1.60, "shield": TIGHT_GUARD, "daily": -0.034, "total": -0.075, "target": 0.08},
    "phase2": {"mult": 1.35, "shield": TIGHT_GUARD, "daily": -0.034, "total": -0.075, "target": 0.05},
    "funded": {"mult": 0.80, "shield": ((-0.075, 0.25), (-0.055, 0.50), (-0.040, 0.75)), "daily": -0.034,
               "total": -0.075, "target": None},
}
TARGET_BUFFER = 0.002  # of the initial balance, above the target
# The owner's FundingPips 2-Step Standard family (2026-12-17, relayed by the VPS session; the firm's own limits are
# 5% a day and 10% static). Its weights are half AEGIS_SAFE's and half HYDRA_V2_SAFE's record weights, on the six
# markets both brokers carry: TLT and IWM are zero, never moved onto another market. Both records must have booked
# the same session and both must be fresh, or nothing is traded.
# Its multiplier only ever comes down from the profile's own. PLock lowers it for the rest of the phase once equity
# has reached the profit level: a latch, because falling back below the level must never restore the larger size.
# The volatility ceiling keeps multiplier x pvol at or below 1.45% a day, where pvol is the standard deviation of the
# last 20 completed daily returns of the base blend (the weights about to be held, before any multiplier, on the
# account's own daily bars). While those 20 returns cannot be read, the multiplier is at most 1.00x.
BLENDS = {"AEGIS_HYDRA_BLEND": (("AEGIS_SAFE", 0.5), ("HYDRA_V2_SAFE", 0.5))}
BLEND_MARKETS = ("QQQ", "SPY", "GLD", "SLV", "USO", "IBIT")
FP_GUARD = ((-0.072, 0.35), (-0.052, 0.55), (-0.032, 0.75))  # from the initial balance: for the firm's 10%
FP_FUNDED_SHIELD = ((-0.070, 0.45), (-0.050, 0.65))
VOL_CEILING = 0.0145  # a day: multiplier x pvol
VOL_DAYS = 20
VOL_BARS = 60  # completed daily bars read per symbol: bitcoin's weekends leave about 40 weekdays, so 20 shared returns
BARS_AGE = timedelta(days=7)  # daily bars whose last one is older than this say nothing about today (1.12.0)
COLD_MULT = 1.00  # the most a profile with a ceiling trades at while its 20 returns cannot be read
FP_PROFILES = {
    "fp_phase1": {"mult": 3.00, "plock": (0.060, 1.50), "ceiling": VOL_CEILING, "shield": FP_GUARD, "daily": -0.043,
                  "total": -0.094, "target": 0.08},
    "fp_phase2": {"mult": 2.50, "plock": (0.035, 1.30), "ceiling": VOL_CEILING, "shield": FP_GUARD, "daily": -0.043,
                  "total": -0.094, "target": 0.05},
    "fp_funded_fast": {"mult": 1.20, "plock": None, "ceiling": VOL_CEILING, "shield": FP_FUNDED_SHIELD,
                       "daily": -0.043, "total": -0.094, "target": None},
    "fp_funded_safe": {"mult": 1.00, "plock": None, "ceiling": VOL_CEILING, "shield": FP_FUNDED_SHIELD,
                       "daily": -0.043, "total": -0.094, "target": None},
}
# The balanced pair (the owner, 2026-12-18, relayed by the VPS session), meant for a paid challenge: each is its phase's
# profile with a lower multiplier and a PLock size below that multiplier, so the latch still lowers it. Everything else
# (the ceiling, the guard, the stops, the target and the PLock level) is that profile's, by construction.
FP_PROFILES["fp_phase1_balanced"] = {**FP_PROFILES["fp_phase1"], "mult": 1.80, "plock": (0.060, 1.50)}
FP_PROFILES["fp_phase2_balanced"] = {**FP_PROFILES["fp_phase2"], "mult": 1.30, "plock": (0.035, 1.00)}
# City Traders Imperium's 2-Step (the owner, 2026-12-22): phase 1 asks for 10%, phase 2 for 5%. Everything else is the
# balanced pair's, by construction, and the other firms' profiles keep their own targets.
FP_PROFILES["cti_phase1"] = {**FP_PROFILES["fp_phase1_balanced"], "target": 0.10}
FP_PROFILES["cti_phase2"] = {**FP_PROFILES["fp_phase2_balanced"], "target": 0.05}
# What a firm asks of every account, so that a forgotten flag does not drop it (1.12.0): CTI wants a stop on the
# broker's server, and its day starts at "00:00 GMT+2": New York's close in winter, an hour after it in summer.
CTI_SETTINGS = {"broker_sl": True, "day_start": "ny-close,utc+2"}
for _p in ("cti_phase1", "cti_phase2"):
    FP_PROFILES[_p] = {**FP_PROFILES[_p], "settings": CTI_SETTINGS}
# BrightFunded's 2-Step (the owner, 2026-12-22): 4% a day and 8% static, so lower multipliers, TightGuard and nearer
# stops. A preset no account uses unless --profile names it.
BF_LIMITS = {"ceiling": VOL_CEILING, "shield": TIGHT_GUARD, "daily": -0.034, "total": -0.075,
             "settings": {"broker_sl": True, "day_start": "prague"}}
BF_PROFILES = {
    "bf_phase1": {"mult": 1.35, "plock": (0.060, 1.10), "target": 0.08, **BF_LIMITS},
    "bf_phase2": {"mult": 1.05, "plock": (0.035, 0.80), "target": 0.05, **BF_LIMITS},
    "bf_funded": {"mult": 0.80, "plock": None, "target": None, **BF_LIMITS},
}
ALL_PROFILES = {**PROFILES, **FP_PROFILES, **BF_PROFILES}
PROFILE_OWNER = {**{k: "AEGIS_SAFE" for k in PROFILES},
                 **{k: "AEGIS_HYDRA_BLEND" for k in (*FP_PROFILES, *BF_PROFILES)}}
MIN_REBALANCE_DELTA_USD = 250.0  # smaller changes are left alone to save the spread
WINDOW_UTC = (time(15, 0), time(19, 30))  # inside the US cash session in winter (14:30-21:00) and summer (13:30-20:00)
MAX_TICK_LAG_S = 300  # a symbol whose last tick is this much older than the freshest one is treated as closed
SETTLE_S = 600  # an order with no known outcome is left this long before the broker's positions are trusted
DEMO_MARKERS = ("demo", "trial")  # FTMO-Demo..., Exness-MT5Trial...
LIVE_MARKERS = ("live", "real")  # ...and never Exness-MT5Real... or anything live
EPS = 1e-6  # dollars: a limit is reached AT its level, whatever the floating-point rounding of the level
AMBIGUOUS_RETCODES = (10008, 10011, 10012, 10031)  # placed-not-filled, processing error, timeout, no connection
PART_DONE = 10010
DONE_RETCODES = (10009, PART_DONE)  # done, done partially
# Broker-side stops (1.10.0, the owner, 2026-12-21): a firm that wants a visible stop loss on the broker's server on
# every trade within 60 seconds of opening it (City Traders Imperium). Off unless the account turns them on. Every
# open position's stop sits k x its own daily volatility from the price it would close at, with k chosen so that if
# every position reached its stop together the account would land on its nearer kill floor, never below it (a price
# gap can still jump a stop). From 1.11.0 the stop travels inside the opening order, so no position is born without
# one; the broker's list must show it by STOP_DEADLINE_S, or the position is closed.
STOP_DEADLINE_S = 45.0  # seconds from an opening order, or from finding a position without a stop
STOP_POLL_S = 1.0  # between two looks at the broker's list
STOP_TRIES = 3  # refusals of one position's stop before the position is closed
STOP_RETRY_S = 1.0  # seconds between two tries at moving a stop that is already there
STOP_TOLERANCE = 0.01  # of its distance: a stop this close to its new level is not moved
REFRESH_RETRY_S = 3600  # a refresh that left a stop unmoved or unset (a market in its daily break, say) is redone then
MAX_STOP_DISTANCE = 0.5  # of the price: no stop is placed further away than this
NO_CHANGES, MARKET_CLOSED = 10025, 10018  # the stop is already there; the market is closed, so nothing can be done
INVALID_STOPS = 10016  # the broker refuses an order because of the stop inside it
# Before a closure (1.12.0). An opening gap jumps a stop, so over a weekend, or a holiday these markets are shut all
# day, the stops share GAP_SHARE of the daily limit (3.5% where the bot stops at 4.3%): the rest of the way to the
# firm's line is for what a gap takes past them. They are set so from GAP_FROM on the last day before the closure (on a
# New York half day these markets shut at 17:00 UTC at the earliest) and once more in its last hour (closure).
GAP_FROM = time(16, 30)
GAP_SHARE = 3.5 / 4.3
# The last rebalance before a closure also keeps the book small enough for a bad gap to end above the kill floor. The
# worst weekend opening of this blend since 2008 cost 2.1 times the sum of each position's value x its own daily
# volatility by one count (6 May 2019) and 2.3 by another (5 August 2024): a book cut to fit 2.2 loses 4.5% then, still
# inside a firm's 5% (in-sample).
GAP_STRESS = 2.2
GAP_VOL = 0.03  # a day: what a market is taken to move when its own volatility cannot be read
# What the broker's positions show after a request to move a stop whose answer was lost (EXECUTION_CONTRACT.md
# section 2): the stop asked for, no position any more, another stop, or none at all.
STOP_SEEN, STOP_GONE, STOP_OTHER, STOP_NONE = "seen", "gone", "other", "none"
# Closing (1.11.0): one close refused, unanswered or unreadable never keeps the other positions open.
CLOSE_TRIES = 5  # requests for one position in one run
CLOSE_WAIT_S = 3.0  # between two passes over what is still open
CLOSE_LIMIT_S = 120.0  # the longest one run keeps closing; the next run goes on
READ_TRIES, READ_RETRY_S = 5, 1.0  # a read that gives nothing is asked again; an order that adds never is
LIST_TRIES, LIST_WAIT_S = 10, 2.0  # a list that lacks a position is given this long to load, before equity is believed
WRITE_TRIES, WRITE_RETRY_S = 10, 0.2  # Windows refuses to replace a file while another program has it open
# The closed balance (1.11.0). Below its floor, the bot's own, there is 0.6% or 0.7% of the initial balance to the
# firm's line. A rebalance may leave at most CLOSED_SLACK of it to the projection in Run.closed_risk; later runs, whose
# prices have moved a little, CLOSED_LATE, so a book that has just passed is not banked over a cent.
CLOSED_SLACK, CLOSED_LATE = 0.003, 0.004
# Where the firm's trading day starts, for the daily stop (1.10.0): see day_offset. Prague's midnight is the default.
DAY_START_RE = re.compile(r"utc([+-])(\d{1,2})(?::([0-5]\d))?")
EXACT_SLACK = 0.003  # of the initial balance: how far a past equity worked out again may be from the one read then
# One run at a time (1.12.0). A run ends itself after RUN_LIMIT_S, before the next one of the 15-minute schedule. The
# MetaTrader5 package keeps Python's own lock while it waits, so no thread of Python can end a run that hangs inside it:
# HANG_GRACE_S later the C runtime does. One that holds the account longer than LOCK_LIMIT_S all the same is not waited
# for by the next run.
RUN_LIMIT_S, HANG_GRACE_S, LOCK_LIMIT_S = 780.0, 20.0, 840.0
SETTINGS = {"broker_sl": False, "day_start": "prague"}  # an account's own settings and their defaults
REPO_RAW = "https://raw.githubusercontent.com/rimurukingdemon313/autonomous-bot-trader"

# name -> (data branch, record version prefix, the record's name for it)
STRATEGIES = {
    "AEGIS_SAFE": ("aegis-book-data", "aegis-book-", "SOVEREIGN-AEGIS-SAFE"),
    "AEGIS_PRO": ("aegis-book-data", "aegis-book-", "SOVEREIGN-AEGIS-PRO"),
    "HYDRA_V2_SAFE": ("hydra-v2-book-data", "hydra-v2-book-", "HYDRA-V2-SAFE"),
    "HYDRA_V2_PRO": ("hydra-v2-book-data", "hydra-v2-book-", "HYDRA-V2-PRO"),
    "TITAN_MAX_EVAL": ("sovereign-v2-book-data", "sovereign-v2-book-", "SOVEREIGN-TITAN-MAX (eval)"),
    "TITAN_MAX_FUNDED": ("sovereign-v2-book-data", "sovereign-v2-book-", "SOVEREIGN-TITAN-MAX (funded)"),
    "TITAN_ULTRA_EVAL": ("sovereign-v2-book-data", "sovereign-v2-book-", "TITAN-ULTRA (eval)"),
    "TITAN_ULTRA_FUNDED": ("sovereign-v2-book-data", "sovereign-v2-book-", "TITAN-ULTRA (funded)"),
    "SEC_TSMOM4_EVAL": ("sovereign-v2-book-data", "sovereign-v2-book-", "SEC-TSMOM-4 (eval)"),
    "SEC_TSMOM4_FUNDED": ("sovereign-v2-book-data", "sovereign-v2-book-", "SEC-TSMOM-4 (funded)"),
    "HYDRA3_PRO": ("sovereign-v2-book-data", "sovereign-v2-book-", "HYDRA-3-PRO (as given, no shield)"),
    "HYDRA3_STRICT": ("sovereign-v2-book-data", "sovereign-v2-book-", "HYDRA-3-STRICT (as given, no shield)"),
    "APEX_6": ("apex6-book-data", "apex6-book-", "SOVEREIGN_APEX_6"),
    "APEX_ENSEMBLE": ("apex6-book-data", "apex6-book-", "SOVEREIGN_APEX_ENSEMBLE"),
}
ACCOUNT_NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,31}")
DEFAULT_STRATEGY = "AEGIS_SAFE"

# The record's market -> MT5 symbols to look for, in order: FTMO's names, then Exness Standard's ("m" suffix). The
# first one the account has and may trade is used. The record keeps bitcoin in its IBIT column. TLT has no stand-in:
# a 10-year note future is not a 20-year bond fund, so a missing TLT (or US2000) is skipped and reported. The last names
# of QQQ, SPY and USO are other firms' (1.12.0: City Traders Imperium lists its oil as XTIUSD), and so are those with a
# slash (1.13.0). A name that is not here goes into the account's own symbols.txt (symbols_for).
FTMO_SYMBOL_MAP = {
    "QQQ": ("US100.cash", "NAS100", "USTEC", "USTECm", "NAS100m", "US100", "NDX100"),
    "SPY": ("US500.cash", "US500", "SPX500", "US500m", "SP500"),
    "IWM": ("US2000.cash", "US2000", "US2000m"),
    "GLD": ("XAUUSD", "GOLD", "XAUUSDm", "XAU/USD"),
    "SLV": ("XAGUSD", "SILVER", "XAGUSDm", "XAG/USD"),
    "USO": ("USOIL.cash", "USOIL", "WTI", "USOILm", "XTIUSD", "WTI/USD"),
    "TLT": ("TLT",),
    "IBIT": ("BTCUSD", "BTCUSD.cash", "BTCUSDm", "BTC/USD"),
}
# The widest spread accepted for an order that adds exposure, in basis points of the mid price. A limit, not a
# model: closing orders are never held back by it.
MAX_SPREAD_BPS = {"QQQ": 15.0, "SPY": 15.0, "IWM": 20.0, "GLD": 15.0, "SLV": 40.0, "USO": 25.0, "TLT": 25.0,
                  "IBIT": 40.0}
FILES = {"state": "ftmo_state.json", "backup": "ftmo_state.bak.json", "start": "ftmo_start.json",
         "account": "ftmo_account.json", "lock": "ftmo_run.lock",
         "halt": "ftmo_halt.json", "journal": "ftmo_journal.jsonl", "log": "ftmo_demo_log.csv",
         "last_run": "ftmo_last_run.txt", "hang": "ftmo_hang.txt"}
LOG_COLUMNS = ["utc_time", "version", "strategy", "event", "record_session", "record_version", "balance", "equity",
               "initial_balance", "day_reference", "scale", "swap_total_usd", "commission_total_usd", "paper_equity",
               "paper_return_since_demo_start", "demo_return_since_start", "orders_sent", "orders_done", "notes",
               "weights", "orders"]


class SafetyStop(RuntimeError):
    """No order may be sent. The message says why and names the fields that were read."""

    def __init__(self, message: str, latch: bool = False):
        super().__init__(message)
        self.latch = latch  # True: the evidence contradicts demo, so a halt is written that only a person clears


class KillReached(SafetyStop):
    """A kill switch or the target was reached between two orders of a rebalance: it fires at once, not a run later."""

    def __init__(self, kill: tuple[str, str]):
        super().__init__(f"a kill switch is reached before submission: {kill[1]}")
        self.kill = kill


class AmbiguousExecution(RuntimeError):
    """An order's outcome is unknown. It is never sent again; the broker's positions decide what happened."""


@dataclass
class Leg:
    asset: str
    symbol: str
    side: str  # "buy" | "sell"
    volume: float
    position: int | None  # the ticket being closed or reduced; None opens a new position
    adds: bool  # True only for a leg that adds exposure
    pl: float = 0.0  # a close's open profit: it becomes closed balance, so the profits are closed first


@dataclass
class Held:
    """An open position, the price it would close at, its value there and its open profit."""
    p: object
    info: object
    side: int
    px: float
    value: float
    pl: float


@dataclass
class Levels:
    """Where today's stops sit (Run.stop_levels)."""
    floor: float
    room: float
    k: float
    vols: dict
    same: bool  # one distance for every position: a symbol's volatility is unknown

    def dist(self, sym: str) -> float:
        return min(self.k * self.vols[sym], MAX_STOP_DISTANCE)


class Timer:
    """Seconds since it was made. A wait counts for at least what it was asked to be, so a loop that waits for a
    deadline always reaches it."""

    def __init__(self, clock, sleep):
        self.clock, self.sleep, self.t0, self.slept = clock, sleep, clock(), 0.0

    def wait(self, s: float) -> None:
        self.sleep(s)
        self.slept += s

    def seconds(self) -> float:
        return max(self.clock() - self.t0, self.slept)


# ---------- time ----------

def utc_now() -> str:
    """The clock now, for the journal: when an order was answered, and when its stop was seen."""
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds")


def _last_sunday(year: int, month: int) -> date:
    d = date(year, month, 31)  # March and October both have 31 days
    return d - timedelta(days=(d.weekday() + 1) % 7)


def prague_offset(now: datetime) -> timedelta:
    """CET or CEST by the EU rule: summer time runs from 01:00 UTC on the last Sunday of March to 01:00 UTC on the
    last Sunday of October. Written out so the VPS needs no time-zone database."""
    start = datetime.combine(_last_sunday(now.year, 3), time(1), tzinfo=timezone.utc)
    end = datetime.combine(_last_sunday(now.year, 10), time(1), tzinfo=timezone.utc)
    return timedelta(hours=2 if start <= now < end else 1)


def _nth_sunday(year: int, month: int, n: int) -> date:
    d = date(year, month, 1)
    return d + timedelta(days=(6 - d.weekday()) % 7 + 7 * (n - 1))


def us_summer(now: datetime) -> bool:
    """New York's summer time by the US rule: from 07:00 UTC on the second Sunday of March (02:00 EST) to 06:00 UTC on
    the first Sunday of November (02:00 EDT)."""
    start = datetime.combine(_nth_sunday(now.year, 3, 2), time(7), tzinfo=timezone.utc)
    end = datetime.combine(_nth_sunday(now.year, 11, 1), time(6), tzinfo=timezone.utc)
    return start <= now < end


def day_offset(now: datetime, start: str = "prague") -> timedelta:
    """How far the firm's trading day runs ahead of UTC: the day rolls when UTC plus this reaches midnight.
    prague: midnight in Prague, CET or CEST (FTMO). ny-close: 17:00 in New York, which is midnight on a broker server
    kept at GMT+2, GMT+3 while New York is on summer time: FundingPips' day, whose daily loss resets at 00:00 platform
    time, UTC+2 in winter and UTC+3 in summer (22:00 and 21:00 UTC), an hour before Prague's midnight. utc+H,
    utc+H:MM, utc-H: midnight at that fixed offset all year (utc+2 for "00:00 GMT+2"). Anything else is refused,
    never replaced by a default."""
    if start == "prague":
        return prague_offset(now)
    if start == "ny-close":
        return timedelta(hours=3 if us_summer(now) else 2)
    m = DAY_START_RE.fullmatch(start) if isinstance(start, str) else None
    if m is None or int(m.group(2)) > 14:
        raise SafetyStop(f"day start {start!r} refused: prague, ny-close, or a fixed offset such as utc+2, utc+5:30 or "
                         "utc-5")
    off = timedelta(hours=int(m.group(2)), minutes=int(m.group(3) or 0))
    return off if m.group(1) == "+" else -off


def day_starts(start) -> list:
    """An account's day starts: one, or several separated by commas. Each begins a day of its own and the strictest of
    them counts, so a firm whose "00:00 GMT+2" may or may not follow New York's summer time (an hour's difference from
    March to November) is kept to either way: ny-close,utc+2."""
    return start.split(",") if isinstance(start, str) else [start]


def trading_day(now: datetime, start: str = "prague") -> str:
    """The firm's trading day: its daily loss limit resets when this date changes. With several day starts, each one's
    date, joined by "/"."""
    return "/".join((now + day_offset(now, s)).date().isoformat() for s in day_starts(start))


def day_over(was, day: str) -> bool:
    """Whether a daily stop of the trading day `was` is over on `day`: once every one of its day starts has passed."""
    return all(a != b for a, b in zip(str(was).split("/"), day.split("/")))


def day_began(now: datetime, start: str) -> datetime:
    """The UTC moment `now`'s trading day began, for one day start: midnight there, at the offset of that night."""
    off = day_offset(now, start)
    midnight = datetime.combine((now + off).date(), time(0), tzinfo=timezone.utc)
    return midnight - day_offset(midnight - off, start)


def prague_day(now: datetime) -> str:
    """FTMO's trading day: the calendar date in Prague. Its daily loss limit resets at Prague midnight."""
    return trading_day(now, "prague")


def in_window(now: datetime) -> bool:
    return now.weekday() < 5 and WINDOW_UTC[0] <= now.time() < WINDOW_UTC[1]


def easter(year: int) -> date:
    """Easter Sunday (the anonymous Gregorian rule), written out so that Good Friday needs no calendar."""
    a, b, c = year % 19, year // 100, year % 100
    h = (19 * a + b - b // 4 - (8 * b + 13) // 25 + 15) % 30
    k = (32 + 2 * (b % 4) + 2 * (c // 4) - h - c % 4) % 7
    month, day = divmod(h + k - 7 * ((a + 11 * h + 22 * k) // 451) + 114, 31)
    return date(year, month, day + 1)


def closed_day(d: date) -> bool:
    """A day with no session in the markets traded here, bitcoin apart: a weekend, Good Friday, Christmas and New Year's
    Day. When Christmas falls on a Saturday New York keeps the Friday before it; when either falls on a Sunday, the
    Monday after. A day wrongly taken for closed only keeps the stops nearer."""
    if d.weekday() >= 5 or d == easter(d.year) - timedelta(days=2) or (d.month, d.day) in ((12, 25), (1, 1)):
        return True
    return (d.weekday(), d.month, d.day) in ((4, 12, 24), (0, 12, 26), (0, 1, 2))


def closure(now: datetime) -> str:
    """Where `now` is in a closure of these markets: "near" from GAP_FROM on the last day before it, "last hour" from
    16:00 in New York that day, "shut" from 17:00 there to the end of the closure's last day (UTC), "" otherwise."""
    if closed_day(now.date()):
        return "shut"
    end = 21 if us_summer(now) else 22  # 17:00 in New York
    if not closed_day(now.date() + timedelta(days=1)) or now.time() < GAP_FROM:
        return ""
    return "near" if now.hour < end - 1 else "last hour" if now.hour < end else "shut"


def server_hours(quoted: float, now: datetime) -> int | None:
    """How many hours the trade server's clock runs ahead of UTC, from the time on its freshest quote: the broker stamps
    quotes, bars and deals with its own clock. None when that quote is not fresh (every market closed)."""
    ahead = quoted - now.timestamp()
    h = round(ahead / 3600.0)
    return h if abs(ahead - 3600.0 * h) <= MAX_TICK_LAG_S and -12 <= h <= 14 else None


def previous_weekday(d: date) -> date:
    d -= timedelta(days=1)
    while d.weekday() >= 5:
        d -= timedelta(days=1)
    return d


# ---------- the paper record ----------

def fetch_record(branch: str, fetch=None, sleep=_time.sleep, tries: int = 3) -> dict:
    """The record's book.json from its data branch. A read: retried a bounded number of times with backoff."""
    url = f"{REPO_RAW}/{branch}/book.json"
    get = fetch or (lambda u: urllib.request.urlopen(urllib.request.Request(  # noqa: S310 - a fixed https URL
        u, headers={"User-Agent": f"ftmo-demo-executor/{VERSION}"}), timeout=20).read())
    last = None
    for k in range(tries):
        try:
            return json.loads(get(url))
        except Exception as exc:  # noqa: BLE001 - any failure to read is retried, then reported
            last = exc
            if k + 1 < tries:
                sleep(2 ** k + random.uniform(0.0, 1.0))
    raise SafetyStop(f"the paper record could not be read from {url} after {tries} tries: {last}")


def read_record(book: dict, strategy: str, now: datetime) -> dict:
    """The weights the record holds for its next session, and whether that session is the newest one possible.
    Anything malformed stops: a record is never repaired."""
    _, prefix, rule = STRATEGIES[strategy]
    looked = "book.json: version, label, last, today, waiting (bitcoin_waiting), rules[...].next_weights"
    if not isinstance(book, dict) or not str(book.get("version", "")).startswith(prefix):
        raise SafetyStop(f"not the {prefix}* record ({looked}): version = {book.get('version')!r}"
                         if isinstance(book, dict) else f"the record is not a JSON object ({looked})")
    if "PAPER RECORD" not in str(book.get("label", "")):
        raise SafetyStop(f"the record's label does not say PAPER RECORD ({looked})")
    rec = (book.get("rules") or {}).get(rule)
    if not isinstance(rec, dict) or not isinstance(rec.get("next_weights"), dict):
        raise SafetyStop(f"the record has no next_weights for {rule} ({looked})")
    w = rec["next_weights"]
    for a, v in w.items():
        if not isinstance(v, (int, float)) or isinstance(v, bool) or not math.isfinite(v) or abs(v) > 1.0:
            raise SafetyStop(f"the record's weight for {a} is {v!r}: outside [-1, 1] ({looked})")
    if sum(abs(v) for v in w.values()) > 2.0:
        raise SafetyStop(f"the record's weights add up to {sum(abs(v) for v in w.values()):.3f} gross, above 2.0")
    try:
        last, today = date.fromisoformat(book["last"]), date.fromisoformat(book["today"])
    except (KeyError, TypeError, ValueError):
        raise SafetyStop(f"the record's last or today is not a date ({looked})") from None
    if not last <= today <= now.date():  # a date still to come, once traded, would make every real session an older one
        raise SafetyStop(f"the record's dates cannot be: last {last}, ran on {today}, and now it is {now.date()}")
    waiting = book["waiting"] if "waiting" in book else book.get("bitcoin_waiting")  # the SOVEREIGN record's name
    if not isinstance(waiting, list):
        raise SafetyStop(f"the record's waiting list is missing ({looked})")
    # Fresh: nothing waits for a bar, and the record ran after the last weekday before today ended, so every
    # final session up to that weekday is booked (a holiday simply is not a session). No holiday calendar needed.
    fresh = not waiting and today > previous_weekday(now.date())
    paper = rec.get("equity")
    return {"session": last.isoformat(), "weights": {a: float(v) for a, v in w.items()}, "fresh": fresh,
            "today": today.isoformat(), "waiting": list(waiting), "version": book["version"],
            "paper_equity": float(paper) if isinstance(paper, (int, float)) and math.isfinite(paper) else None}


def read_blend(strategy: str, now: datetime, fetch=None, sleep=_time.sleep) -> dict:
    """A blend's weights: each part's record is read and checked on its own (read_record), then added by its share
    on BLEND_MARKETS only. Fresh only when every part is fresh and all of them have booked the same session."""
    parts = [(s, share, read_record(fetch_record(STRATEGIES[s][0], fetch, sleep), s, now))
             for s, share in BLENDS[strategy]]
    sessions = {r["session"] for _, _, r in parts}
    w: dict[str, float] = {}
    for _, share, r in parts:
        for a, v in r["weights"].items():
            if a in BLEND_MARKETS:
                w[a] = w.get(a, 0.0) + share * v
    same = len(sessions) == 1
    return {"session": next(iter(sessions)) if same else ", ".join(f"{s} {r['session']}" for s, _, r in parts),
            "weights": {a: v for a, v in w.items() if v}, "same": same,
            "fresh": same and all(r["fresh"] for _, _, r in parts),
            "today": ", ".join(r["today"] for _, _, r in parts),
            "waiting": sorted({d for _, _, r in parts for d in r["waiting"]}),
            "version": "+".join(r["version"] for _, _, r in parts), "paper_equity": None}


# ---------- the account ----------

def read_again(read, sleep):
    """A read that gives nothing is asked again, READ_TRIES times in all: one lost answer must not end a run with a
    kill switch half done. Nothing after that stays nothing."""
    for k in range(READ_TRIES):
        got = read()
        if got is not None:
            return got
        if k + 1 < READ_TRIES:
            sleep(READ_RETRY_S)
    return None


def read_account(mt5, sleep=_time.sleep) -> object:
    """The account's record, read fresh. A terminal that has only just started can answer with zeros, and an equity of
    0 would look like a total loss: a reading without a balance and an equity is no reading, and is asked for again."""
    if ALLOW_LIVE_ACCOUNT:
        raise SafetyStop("ALLOW_LIVE_ACCOUNT is True, but this build trades a DEMO account only: refused", latch=True)

    def read():
        acc = mt5.account_info()
        return acc if acc is not None and acc.balance > 0 and acc.equity > 0 else None

    acc = read_again(read, sleep)
    if acc is None:
        raise SafetyStop("the account could not be read (account_info() returned nothing, or a balance or an equity of "
                         "0): absence of evidence fails, so nothing is sent")
    return acc


def not_demo(acc, mt5) -> SafetyStop | None:
    """Both signals. None when both say demo; otherwise the stop that says which one does not."""
    server, mode = getattr(acc, "server", None), getattr(acc, "trade_mode", None)
    name = server.lower() if isinstance(server, str) else ""
    if not any(m in name for m in DEMO_MARKERS) or any(m in name for m in LIVE_MARKERS):
        return SafetyStop(f"our signal fails: account_info().server = {server!r} does not name a demo server (it must "
                          f"contain one of {DEMO_MARKERS} and none of {LIVE_MARKERS}); account_info().trade_mode = "
                          f"{mode!r}", latch=bool(name))
    if mode is None or isinstance(mode, bool) or mode != mt5.ACCOUNT_TRADE_MODE_DEMO:
        return SafetyStop(f"the broker's signal fails: account_info().trade_mode = {mode!r}, not "
                          f"ACCOUNT_TRADE_MODE_DEMO ({mt5.ACCOUNT_TRADE_MODE_DEMO}); account_info().server = "
                          f"{server!r}", latch=mode is not None)
    return None


def account_hash(salt: str, *parts) -> str:
    """A fingerprint of an account's number (and of what else is named), salted, so that whatever keeps it does not give
    the number away."""
    return hashlib.sha256("|".join([salt, *(str(p) for p in parts)]).encode()).hexdigest()


def live_token(acc, salt: str, mt5) -> str | None:
    """What --live-account must say to trade an account that is not a demo: what the broker calls it, and a fingerprint
    of its number and its server, so it names exactly one account. None when any of the three is missing."""
    login, server, mode = (getattr(acc, k, None) for k in ("login", "server", "trade_mode"))
    kinds = {mt5.ACCOUNT_TRADE_MODE_DEMO: "demo", mt5.ACCOUNT_TRADE_MODE_CONTEST: "contest",
             mt5.ACCOUNT_TRADE_MODE_REAL: "real"}
    if not login or not server or isinstance(mode, bool) or mode not in kinds:
        return None
    return f"{kinds[mode]}-{account_hash(salt, login, server)[:16]}"


def read_positions(mt5, sleep=_time.sleep) -> list:
    """Every open position, or a stop: an unreadable book is never treated as an empty one."""
    pos = read_again(mt5.positions_get, sleep)
    if pos is None:
        raise SafetyStop("the open positions could not be read (positions_get() returned nothing): no order is sent "
                         "on a guess")
    return list(pos)


def sign_of(p, mt5) -> int:
    return 1 if p.type == mt5.POSITION_TYPE_BUY else -1


def stop_of(p) -> float:
    return float(getattr(p, "sl", 0.0) or 0.0)


def profit_of(p) -> float:
    """What closing the position now adds to the closed balance: its open profit and the swap it has run up."""
    return float(getattr(p, "profit", 0.0) or 0.0) + float(getattr(p, "swap", 0.0) or 0.0)


def begin_day(state: dict, acc, now: datetime, start: str = "prague", exact=None) -> None:
    """Keeps state["day"]: the trading day's date, its reference (the highest of the day's first balance and equity, the
    previous day's last reading and, when `exact` can tell, both at the very moment the day began) and its first closed
    balance, for closed_floor. With several day starts each has its own ("each"), and the strictest makes the day."""
    bal, eq = float(acc.balance), float(acc.equity)
    prev, old = state.get("last_obs"), state.get("day") or {}
    closed = max([bal] + ([prev["balance"]] if prev else []))
    each = {}
    for s in day_starts(start):
        day = trading_day(now, s)
        was = (old.get("each") or {}).get(s) or next(
            (d for d in sorted((old.get("each") or {"": old}).values(), key=lambda d: -d.get("reference", 0.0))
             if d.get("id") == day), {})  # a start just added keeps the reference of the same day
        if was.get("id") != day:
            cands = [bal, eq] + ([prev["equity"], prev["balance"]] if prev else [])
            was = {"id": day, "reference": max(cands), "balance": closed}
            then = exact(s) if exact is not None and prev else None
            if then is not None:  # the closed balance and the equity at that very moment: they can only raise these
                was = {"id": day, "reference": max(was["reference"], *then), "balance": max(was["balance"], then[0])}
        elif "balance" not in was:  # a day that a version before 1.11.0 began
            was = {**was, "balance": closed}
        each[s] = was
    if len(each) == 1:
        state["day"] = was
    else:
        state["day"] = {"id": trading_day(now, start), "reference": max(d["reference"] for d in each.values()),
                        "balance": max(d["balance"] for d in each.values()), "each": each}


def kill_status(state: dict, acc, now: datetime, daily_pct: float = DAILY_KILL_PCT,
                total_pct: float = TOTAL_KILL_PCT, start: str = "prague", exact=None) -> tuple[str, str] | None:
    """FTMO-style limits, tighter than FTMO's: a daily floor 3.8% of the initial balance below the day's reference
    (begin_day), rolled when the firm's day starts (Prague midnight by default), and a total floor 8% below the
    initial balance."""
    init = state["initial_balance"]
    bal, eq = float(acc.balance), float(acc.equity)
    begin_day(state, acc, now, start, exact)
    state["last_obs"] = {"t": now.isoformat(), "equity": eq, "balance": bal}
    ref = state["day"]["reference"]
    total_floor, daily_floor = init * (1.0 + total_pct), ref + daily_pct * init
    if eq <= total_floor + EPS:
        return "total", (f"equity {eq:,.2f} is at or below the total floor {total_floor:,.2f} "
                         f"({100 * total_pct:.1f}% of the initial {init:,.2f})")
    if eq <= daily_floor + EPS:
        return "daily", (f"equity {eq:,.2f} is at or below today's floor {daily_floor:,.2f} (the day's reference "
                         f"{ref:,.2f} less {-100 * daily_pct:.1f}% of the initial {init:,.2f})")
    return None


def closed_floor(state: dict, daily_pct: float, total_pct: float) -> float:
    """The lowest the closed balance may go: the nearer of the total floor and today's, which starts from the day's
    first closed balance (not from the reference, which also counts open profit)."""
    init = state["initial_balance"]
    return max(state["day"]["balance"] + daily_pct * init, init * (1.0 + total_pct))


def target_status(state: dict, acc, target: float | None) -> tuple[str, str] | None:
    """A challenge profile's target: reached when equity is at or above the initial balance plus the target and
    the buffer. It only ever stops trading; it never adds."""
    if target is None:
        return None
    init, eq = state["initial_balance"], float(acc.equity)
    level = init * (1.0 + target + TARGET_BUFFER)
    if eq >= level - EPS:
        return "target", (f"equity {eq:,.2f} reached the target {level:,.2f} (+{100 * target:.1f}% of the initial "
                          f"{init:,.2f}, plus {100 * TARGET_BUFFER:.1f}% for the cost of closing): phase passed")
    return None


def shield_scale(equity: float, initial: float, levels=SHIELD) -> float:
    for level, scale in sorted(levels):
        if equity <= initial * (1.0 + level) + EPS:
            return scale
    return 1.0


def account_at(mt5, acc, positions, when: datetime, ahead: int) -> tuple[float, float]:
    """The closed balance and the equity at a moment in the past, from what the broker keeps: every deal since then is
    taken back, and every position is priced at the last one-minute close before it (a market that is shut keeps its
    last price). `ahead`: server_hours. LookupError when anything it needs is missing."""
    edge = when.timestamp() + 3600.0 * ahead  # on the server's clock
    deals = mt5.history_deals_get(datetime.fromtimestamp(edge, timezone.utc) - timedelta(days=1),
                                  datetime.now(timezone.utc) + timedelta(days=2))
    if deals is None:
        raise LookupError("the deal history could not be read")
    since = [d for d in deals if d.time >= edge]
    trades = [d for d in since if d.type in (mt5.DEAL_TYPE_BUY, mt5.DEAL_TYPE_SELL)]
    if any(d.entry not in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY) for d in trades):
        raise LookupError("a position was opened since then")
    balance = float(acc.balance) - sum(d.profit + d.swap + d.commission + d.fee for d in since)

    def lost(sym: str, side: int, volume: float, px: float | None) -> float:
        """What the move from that moment's price to px (None: the price now) brought a position of this size."""
        info, tick = mt5.symbol_info(sym), mt5.symbol_info_tick(sym)
        bars = mt5.copy_rates_from(sym, mt5.TIMEFRAME_M1, int(edge) - 60, 1)  # bars hold the bid
        if info is None or tick is None or tick.bid <= 0 or bars is None or len(bars) == 0:
            raise LookupError(f"{sym} has no price for that moment")
        t, bid = int(bars[-1]["time"]), float(bars[-1]["close"])
        if not (math.isfinite(bid) and bid > 0 and t <= edge - 60):
            raise LookupError(f"{sym} has no one-minute bar just before that moment")
        spread = 0.0 if side > 0 else tick.ask - tick.bid  # a short closes at the ask
        now_px = px if px is not None else tick.bid + spread
        return side * volume * (now_px - (bid + spread)) * info.trade_tick_value / info.trade_tick_size

    equity = balance
    for p in positions:
        equity += profit_of(p) - lost(p.symbol, sign_of(p, mt5), p.volume, getattr(p, "price_current", None))
    for d in trades:  # what was closed since was still open then
        side = 1 if d.type == mt5.DEAL_TYPE_SELL else -1
        equity += d.profit + d.swap - lost(d.symbol, side, d.volume, d.price)
    return balance, equity


def daily_closes(mt5, sym: str, now: datetime) -> dict | None:
    """The symbol's last VOL_BARS completed daily closes, by date. They are read from position 1: position 0 is the
    bar still forming, which is never used. An unreadable or impossible price makes the whole series unknown, and so
    does a last bar older than BARS_AGE: a terminal that has not loaded its history shows an old month as the last."""
    try:
        rates = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_D1, 1, VOL_BARS)
    except Exception:  # noqa: BLE001 - a failed read only ever leaves the multiplier lower
        return None
    if rates is None:
        return None
    out = {}
    try:
        for r in rates:
            c = float(r["close"])
            if not math.isfinite(c) or c <= 0:
                return None
            out[datetime.fromtimestamp(int(r["time"]), timezone.utc).date().isoformat()] = c
    except (KeyError, TypeError, ValueError, IndexError, OverflowError, OSError):
        return None
    return out if out and max(out) >= (now.date() - BARS_AGE).isoformat() else None


def blend_vol(mt5, weights: dict, found: dict, now: datetime) -> tuple[float | None, str]:
    """pvol: the standard deviation (n-1) of the last VOL_DAYS daily returns of the base blend, that is the weights
    about to be held, before any multiplier, applied to each day's close-to-close returns on the days every one of
    its markets has a completed bar. None, with the reason, when it cannot be measured."""
    live = {a: w for a, w in weights.items() if w}
    if not live:
        return 0.0, "no position"
    closes = {}
    for a in sorted(live):
        sym = found.get(a)
        if sym is None:
            return None, f"{a} has no symbol on this account"
        c = daily_closes(mt5, sym, now)
        if c is None:
            return None, f"the daily bars of {sym} cannot be read, or are old"
        closes[a] = c
    days = sorted(set.intersection(*(set(c) for c in closes.values())))[-(VOL_DAYS + 1):]
    if len(days) < VOL_DAYS + 1:
        return None, f"only {max(len(days) - 1, 0)} daily returns shared by its markets, fewer than {VOL_DAYS}"
    rets = [sum(w * (closes[a][d1] / closes[a][d0] - 1.0) for a, w in live.items()) for d0, d1 in zip(days, days[1:])]
    return statistics.stdev(rets), f"{VOL_DAYS} returns to {days[-1]}"


def symbol_vol(mt5, sym: str, now: datetime) -> float | None:
    """The standard deviation (n-1) of the symbol's last VOL_DAYS completed daily returns; None when unknown."""
    c = daily_closes(mt5, sym, now)
    days = sorted(c)[-(VOL_DAYS + 1):] if c else []
    if len(days) < VOL_DAYS + 1:
        return None
    v = statistics.stdev([c[d1] / c[d0] - 1.0 for d0, d1 in zip(days, days[1:])])
    return v if v > 0 else None


def stop_price(side: int, px: float, d: float, info) -> float:
    """A stop d of the price away from px on the losing side (side +1 long, -1 short). Rounded to the tick toward the
    price, so it never loses more than its share; then held at least the broker's stop level, and one tick, away."""
    point = getattr(info, "point", 0.0) or 0.0
    step = getattr(info, "trade_tick_size", 0.0) or point
    near = max((getattr(info, "trade_stops_level", 0) or 0) * point, step)
    if side > 0:
        return min(_ceil_step(px * (1.0 - d), step), _floor_step(px - near, step))
    return max(_floor_step(px * (1.0 + d), step), _ceil_step(px + near, step))


def symbols_for(root: Path) -> dict:
    """The account's own names for its markets: symbols.txt in its folder, one "MARKET=SYMBOL" a line (USO=XTIUSD.r), for
    a broker whose names are not in FTMO_SYMBOL_MAP. A line that is not that, a market twice or one symbol for two
    markets is refused: nothing is traded on a guess."""
    f, own = root / "symbols.txt", {}
    for line in f.read_text(encoding="utf-8").splitlines() if f.exists() else ():
        if line.strip():
            a, _, sym = (x.strip() for x in line.partition("="))
            if a not in FTMO_SYMBOL_MAP or not sym or a in own or sym in own.values():
                raise SafetyStop(f"symbols.txt: {line.strip()!r} is refused: one MARKET=SYMBOL a line, each market once, "
                                 f"the market one of {sorted(FTMO_SYMBOL_MAP)}")
            own[a] = sym
    return own


def resolve_symbols(mt5, assets, own=None) -> tuple[dict, list]:
    """Each market's first symbol that the account has and does not disable for trading. A market with a name of its own
    (symbols_for) has that one only: missing, it is reported like any other, never replaced. Two markets on one symbol
    are refused: one would be traded with the other's weight."""
    found, missing = {}, []
    off = getattr(mt5, "SYMBOL_TRADE_MODE_DISABLED", 0)
    for a in assets:
        for sym in (own[a],) if a in (own or {}) else FTMO_SYMBOL_MAP.get(a, ()):
            info = mt5.symbol_info(sym)
            if info is not None and getattr(info, "trade_mode", off) != off:
                mt5.symbol_select(sym, True)
                found[a] = sym
                break
        else:
            missing.append(a)
    if len(set(found.values())) < len(found):
        raise SafetyStop(f"two markets have the same symbol ({found}): check symbols.txt; nothing is traded")
    return found, missing


def notional_per_lot(info, tick) -> float | None:
    """One lot's value in the account currency, from the broker's tick value and size. Unknown stays unknown."""
    tv, ts = getattr(info, "trade_tick_value", 0.0) or 0.0, getattr(info, "trade_tick_size", 0.0) or 0.0
    if tv <= 0 or ts <= 0 or tick is None or tick.bid <= 0 or tick.ask <= 0:
        return None
    return 0.5 * (tick.bid + tick.ask) * tv / ts


def closing_price(leg: Leg, tick) -> float:
    """What the position an opening leg makes would close at now: the bid for a buy, the ask for a sell."""
    return tick.bid if leg.side == "buy" else tick.ask


def _floor_step(x: float, step: float) -> float:
    return round(math.floor(x / step + 1e-9) * step, 8)


def _ceil_step(x: float, step: float) -> float:
    return round(math.ceil(x / step - 1e-9) * step, 8)


def lots_for(usd: float, per_lot: float, info) -> float:
    """Signed lots for a signed notional, rounded toward less exposure; below the minimum is nothing."""
    step = info.volume_step if info.volume_step > 0 else info.volume_min
    lots = min(_floor_step(abs(usd) / per_lot, step), info.volume_max)
    return 0.0 if lots < info.volume_min else math.copysign(lots, usd)


def plan_symbol(asset: str, sym: str, mine: list, target: float, info, mt5) -> list[Leg]:
    """Legs that take this symbol's positions to `target` signed lots, hedging-safe: a reduction closes part of an
    existing position by its ticket, never by opening the other side. Opposite positions are closed first. Of several
    on the same side the most profitable goes first: closing the newest first would turn the losses into closed
    balance and leave the profits open, and some firms count the closed balance only."""
    want, side = abs(target), (1 if target > 0 else -1 if target < 0 else 0)
    legs = []
    for p in mine:
        if side == 0 or sign_of(p, mt5) != side:
            legs.append(Leg(asset, sym, "sell" if sign_of(p, mt5) > 0 else "buy", p.volume, p.ticket, False,
                            profit_of(p)))
    same = [p for p in mine if side != 0 and sign_of(p, mt5) == side]
    held = sum(p.volume for p in same)
    step = info.volume_step if info.volume_step > 0 else info.volume_min
    if held > want + 1e-9:
        excess = _ceil_step(held - want, step)  # rounded up: what stays open never exceeds the target
        for p in sorted(same, key=lambda q: (profit_of(q) / q.volume, q.ticket), reverse=True):
            if excess <= 1e-9:
                break
            v = min(p.volume, excess)
            if p.volume - v < info.volume_min - 1e-9:
                v = p.volume
            legs.append(Leg(asset, sym, "sell" if side > 0 else "buy", round(v, 8), p.ticket, False,
                            profit_of(p) * v / p.volume))
            excess = round(excess - v, 8)
    elif want > held + 1e-9:
        need = min(_floor_step(want - held, step), info.volume_max)
        if need >= info.volume_min:
            legs.append(Leg(asset, sym, "buy" if side > 0 else "sell", need, None, True))
    return legs


def _filling(info, mt5) -> int:
    fm = getattr(info, "filling_mode", 0) or 0
    if fm & 1:
        return mt5.ORDER_FILLING_FOK
    if fm & 2:
        return mt5.ORDER_FILLING_IOC
    return mt5.ORDER_FILLING_RETURN


# ---------- files ----------

class Files:
    def __init__(self, root: Path, dry: bool, sleep=_time.sleep):
        self.root, self.dry, self.sleep = Path(root), dry, sleep
        self.p = {k: self.root / v for k, v in FILES.items()}
        self.restored = ""  # why the state came from a copy, when it did
        self.account: dict | None = None  # the account this folder belongs to (same_account)

    def _read(self, key: str) -> dict | None:
        """One JSON file: None when it is not there; OSError (another program has it open, tried again for a moment)
        or ValueError when it cannot be read."""
        if not self.p[key].exists():
            return None
        for k in range(WRITE_TRIES):
            try:
                text = self.p[key].read_text(encoding="utf-8")
                break
            except OSError:
                if k + 1 == WRITE_TRIES:
                    raise
                self.sleep(WRITE_RETRY_S)
        s = json.loads(text)
        if not isinstance(s, dict):
            raise ValueError("not an object")
        return s

    def _write(self, key: str, obj: dict) -> None:
        """One JSON file, so that a power cut leaves the old one or the new one, never half of it: a temporary file is
        on the disk before it takes the old one's place. Windows refuses that last step while another program has the
        file open, for a moment, so it is tried again."""
        tmp = self.p[key].with_suffix(".tmp")
        with open(tmp, "w", encoding="utf-8") as f:
            f.write(json.dumps(obj, indent=1, sort_keys=True))
            f.flush()
            os.fsync(f.fileno())
        for k in range(WRITE_TRIES):
            try:
                os.replace(tmp, self.p[key])
                return
            except OSError:
                if k + 1 == WRITE_TRIES:
                    raise
                self.sleep(WRITE_RETRY_S)

    def load_state(self) -> dict:
        """The account's state, else its copy, else what the start record keeps. The initial balance is never read
        from the account a second time: taken again after a loss, it would move the total floor below the firm's.
        With none of the three the account is new; with none of them readable, nothing is sent."""
        bad = []
        for key in ("state", "backup"):
            try:
                s = self._read(key)
                if s is not None and not isinstance(s.get("initial_balance"), (int, float)):
                    raise ValueError("it holds no initial balance")
            except (OSError, ValueError) as exc:
                bad.append(f"{self.p[key].name} cannot be read ({exc})")
                continue
            if s is not None:
                if key != "state":
                    self.restored = "; ".join(bad) or f"{self.p['state'].name} was gone"
                return s
        start = self.start_record()
        if start is not None:
            self.restored = "; ".join(bad) or f"{self.p['state'].name} and its copy were gone"
            return {k: start[k] for k in ("initial_balance", "strategy", "started") if k in start}
        if bad:
            raise SafetyStop(f"{'; '.join(bad)}, and no other copy is left: the kill-switch state is unknown, so "
                             f"nothing is sent. Put a good copy of {self.p['state'].name} back; never delete it on a "
                             "running account.")
        return {}

    def start_record(self) -> dict | None:
        """The account's first run, written once: its initial balance and strategy. None when it is not there or
        cannot be read; it is then written again from the state."""
        try:
            s = self._read("start")
        except (OSError, ValueError):
            return None
        return s if s is not None and isinstance(s.get("initial_balance"), (int, float)) else None

    def save_state(self, s: dict) -> None:
        """The state, then its copy: whenever the power goes, one of them is whole. And, once, the start record."""
        if self.dry:
            return
        try:
            self._write("state", s)
            self._write("backup", s)
            if "initial_balance" in s and self.start_record() is None:
                self._write("start", {k: s[k] for k in ("initial_balance", "strategy", "started") if k in s})
        except OSError as exc:
            raise SafetyStop(f"{self.p['state'].name} cannot be written ({exc}): without persistence nothing that adds "
                             "is sent") from None

    def same_account(self, acc) -> None:
        """The account the terminal is logged in to is the one this folder belongs to. The folder keeps a salted hash of
        the number of its first run's account; until there is one, this account is the one meant. Any other account is
        refused: its positions are not this bot's, and a kill switch would close them. No halt is written, so the bot
        goes on by itself once the right account is back. An account that another folder here belongs to already is
        refused too: two bots on one account would each trade all of it."""
        login, name = getattr(acc, "login", None), self.p["account"].name
        if not login:
            raise SafetyStop("the account's number could not be read: absence of evidence fails, so nothing is sent")
        if self.account is None:
            try:
                self.account = self._read("account")
            except (OSError, ValueError) as exc:
                raise SafetyStop(f"{name} cannot be read ({exc}), so whose folder this is stays unknown: nothing is "
                                 "sent") from None
        if self.account is None:
            taken = self._taken(login)
            if taken:
                raise SafetyStop(f"this account already belongs to the bot in {taken}: refused, one account has one "
                                 "bot")
            salt = os.urandom(16).hex()
            self.account = {"salt": salt, "login": account_hash(salt, login)}  # keep_account writes it
        elif self.account.get("login") != account_hash(str(self.account.get("salt")), login):
            raise SafetyStop("the terminal is logged in to another account than the one this folder belongs to "
                             f"({name}): nothing is read or sent. Log it in to the right one; another account gets its "
                             "own folder (--account NAME)")

    def _taken(self, login) -> str | None:
        """The other account folder of this copy of the bot that already belongs to this account."""
        base = self.root.parent.parent if self.root.parent.name == "accounts" else self.root
        for d in [base, *sorted((base / "accounts").glob("*"))]:
            try:
                s = json.loads((d / FILES["account"]).read_text(encoding="utf-8")) if d != self.root else {}
            except (OSError, ValueError):
                continue
            if isinstance(s, dict) and s.get("login") == account_hash(str(s.get("salt")), login):
                return d.name
        return None

    def keep_account(self) -> None:
        """Written once, when a run has accepted the account. A file that cannot be written never holds a kill switch
        back: the next run tries again."""
        if self.dry or self.account is None or self.p["account"].exists():
            return
        try:
            self._write("account", self.account)
            self.journal({"kind": "account_locked", "note": "this folder belongs to this run's account from now on"})
        except OSError as exc:
            print(f"WARNING: {self.p['account'].name} could not be written: {exc}")

    def load_halt(self) -> dict | None:
        try:
            h = self._read("halt")
            if h is None or h.get("kind") in ("daily", "total", "guard", "target"):
                return h
        except (OSError, ValueError):
            pass
        return {"kind": "unreadable", "reason": f"{self.p['halt'].name} exists but cannot be read: treated as active"}

    def write_halt(self, h: dict) -> bool:
        """False when it could not be written: a kill switch closes the book all the same."""
        if self.dry:
            return True
        try:
            self._write("halt", h)
            return True
        except OSError as exc:
            print(f"WARNING: {self.p['halt'].name} could not be written: {exc}")
            return False

    def clear_halt(self) -> None:
        """A halt that cannot be removed yet still blocks every order that adds (Run.send); the next run tries again."""
        for _ in range(0 if self.dry else WRITE_TRIES):
            try:
                self.p["halt"].unlink(missing_ok=True)
                return
            except OSError:
                self.sleep(WRITE_RETRY_S)

    def journal(self, entry: dict, strict: bool = False) -> None:
        """One line, with the time it was written. An order that adds is not sent when its intent cannot be written
        (strict); any other line that cannot be written is reported, never fatal."""
        if self.dry:
            return
        try:
            with open(self.p["journal"], "a", encoding="utf-8") as f:
                f.write(json.dumps({"version": VERSION, "utc": utc_now(), **entry}, sort_keys=True) + "\n")
        except OSError as exc:
            if strict:
                raise SafetyStop(f"{self.p['journal'].name} cannot be written ({exc}): nothing that adds is "
                                 "sent") from None
            print(f"WARNING: {self.p['journal'].name} could not be written: {exc}")

    def log(self, row: dict) -> None:
        """The CSV for people to read. A failure to write it is reported, never fatal: the state and the journal
        carry what safety needs."""
        if self.dry:
            return
        try:
            new = not self.p["log"].exists()
            with open(self.p["log"], "a", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=LOG_COLUMNS)
                if new:
                    w.writeheader()
                w.writerow({k: row.get(k, "") for k in LOG_COLUMNS})
        except OSError as exc:
            print(f"WARNING: {self.p['log'].name} could not be written: {exc}")


class OneRun:
    """One run at a time on an account: two at once would each open what the record asks for. The lock is the system's
    own, on an open file, so it is gone when the process is, however that ended."""

    def __init__(self, path: Path):
        self.path, self.f = path, None

    def take(self) -> str:
        """"" when this run may go on, else why not. A file that cannot be opened never holds a kill switch back, and a
        run that has held the account for longer than LOCK_LIMIT_S hangs: it is not waited for."""
        try:
            self.f = open(self.path, "a+", encoding="utf-8")
        except OSError as exc:
            print(f"WARNING: {self.path.name} could not be opened: {exc}")
            return ""
        if self._lock(True):
            os.utime(self.path)  # since when it is held
            return ""
        self.f.close()
        self.f = None
        try:
            held = _time.time() - self.path.stat().st_mtime
        except OSError:
            held = 0.0
        if held > LOCK_LIMIT_S:
            print(f"WARNING: another run has held this account for {held / 60:.0f} minutes: not waited for any longer")
            return ""
        return "another run is still working on this account: this one does nothing"

    def _lock(self, on: bool) -> bool:
        try:
            if os.name == "nt":
                import msvcrt
                self.f.seek(0)
                msvcrt.locking(self.f.fileno(), msvcrt.LK_NBLCK if on else msvcrt.LK_UNLCK, 1)
            else:
                import fcntl
                fcntl.flock(self.f, (fcntl.LOCK_EX | fcntl.LOCK_NB) if on else fcntl.LOCK_UN)
            return True
        except OSError:
            return False

    def free(self) -> None:
        if self.f is not None:
            self._lock(False)
            self.f.close()
            self.f = None


# ---------- the run ----------

class Run:
    def __init__(self, mt5, strategy: str, now: datetime, files: Files, out=print, profile: str | None = None,
                 broker_sl: bool | None = None, day_start: str | None = None, clock=_time.monotonic,
                 live: str | None = None):
        self.mt5, self.strategy, self.now, self.f, self.out = mt5, strategy, now, files, out
        self.state: dict = {}
        self.sent = self.done = 0
        self.orders: list[dict] = []
        self.named = {"broker_sl": broker_sl, "day_start": day_start}  # None: the account keeps its own
        self.broker_sl, self.day_start = SETTINGS["broker_sl"], SETTINGS["day_start"]
        self.sleep, self.clock = _time.sleep, clock
        self.lv: Levels | None = None  # where the stops sit; an opening order takes its own from here
        self.bare: dict = {}  # a position left without a stop in this run -> why
        self.shut: list[str] = []  # the positions closed in this run because they had no stop
        self.unseen: list[str] = []  # orders done whose position the terminal's list never showed
        self.stop_note = self.bank_note = self.default_note = ""
        self.live, self.is_live = live, False  # --live-account's token; whether the account is one that is not a demo
        self.unlisted = ""  # why the broker's list of positions cannot be believed yet
        self.use_profile(profile)

    def use_profile(self, profile: str | None) -> None:
        """The profile's size, throttle, stops and target, or the defaults without one. Sets nothing else."""
        self.profile = profile
        p = ALL_PROFILES[profile] if profile else {"mult": 1.0, "shield": SHIELD, "daily": DAILY_KILL_PCT,
                                                   "total": TOTAL_KILL_PCT, "target": None}
        self.mult, self.levels, self.daily_pct, self.total_pct = p["mult"], p["shield"], p["daily"], p["total"]
        self.target = p["target"]
        self.plock, self.ceiling = p.get("plock"), p.get("ceiling")

    def demo(self):
        """The account, read fresh: the one this folder belongs to, which comes first, and a demo by both signals. One
        that is not a demo is traded only when this run names it with its own token (--live-account), compared whole; a
        demo never is under that flag, so that nobody gets used to carrying it."""
        acc = read_account(self.mt5, self.sleep)
        self.f.same_account(acc)
        why = not_demo(acc, self.mt5)
        if self.live is None:
            if why is not None:
                raise why
        elif why is None:
            raise SafetyStop("--live-account is refused: this account is a demo, and a demo is traded without it")
        elif self.live != live_token(acc, self.f.account["salt"], self.mt5):
            raise SafetyStop("--live-account does not name this account (its number, its server and what the broker "
                             "calls it): refused. --lock-account prints the token of the account logged in now")
        self.is_live = why is not None
        return acc

    def at_day_start(self, start: str) -> tuple[float, float] | None:
        """The closed balance and the equity at the very moment the trading day began. The firm counts from there; a run
        comes up to 15 minutes later, or hours later when the server was down. Worked out again from the broker's own
        records (account_at), and believed only when the same sum for the moment of the last reading, before the day
        began, gives what was read then. None when it cannot be told: the readings on both sides then stand alone. It
        never raises: a kill switch comes next."""
        began, last = day_began(self.now, start), self.state["last_obs"]
        note, then = {"kind": "day_start", "start": start, "began": began.isoformat()}, None
        try:
            acc, positions = self.demo(), self.positions()
            found, _ = resolve_symbols(self.mt5, FTMO_SYMBOL_MAP, symbols_for(self.f.root))
            self.note_clock([self.mt5.symbol_info_tick(x) for x in {*found.values(), *(p.symbol for p in positions)}])
            ahead = self.state.get("server_hours")
            if ahead is None:
                raise LookupError("no fresh quote tells the trade server's clock")
            check = account_at(self.mt5, acc, positions, datetime.fromisoformat(last["t"]), ahead)
            if abs(check[0] - last["balance"]) > 0.05 or \
                    abs(check[1] - last["equity"]) > EXACT_SLACK * self.state["initial_balance"]:
                raise LookupError(f"the same sum for the last reading gives {check[0]:,.2f} and {check[1]:,.2f}, and "
                                  f"{last['balance']:,.2f} and {last['equity']:,.2f} were read")
            then = account_at(self.mt5, acc, positions, began, ahead)
            note.update(balance=round(then[0], 2), equity=round(then[1], 2))
        except Exception as exc:  # noqa: BLE001 - whatever is missing, the kill switch still runs
            note["unknown"] = f"{type(exc).__name__}: {exc}"
        self.f.journal(note)
        return then

    def note_clock(self, ticks) -> None:
        """Keeps how far the trade server's clock runs ahead of UTC, when one of these quotes is fresh enough."""
        h = server_hours(max((t.time for t in ticks if t is not None), default=0), self.now)
        if h is not None:
            self.state["server_hours"] = h

    def check_list(self, positions) -> None:
        """A terminal that has just started can show no position, or not all of them yet, and a book taken for empty
        would be opened a second time. So a position the bot saw before and does not see now must have been closed by
        its deals, all of its lots: one that was only reduced has a closing deal too. Until then nothing is planned
        (unlisted), and what was seen is remembered."""
        self.unlisted = ""
        now, before = {str(p.ticket) for p in positions}, set(self.state.get("held") or ())
        if before - now:
            deals = self.mt5.history_deals_get(datetime(2000, 1, 1, tzinfo=timezone.utc), self.now + timedelta(days=2))
            lots: dict[str, float] = {}  # what the deals of each position leave open: bought less sold
            for d in deals or ():
                if d.type in (self.mt5.DEAL_TYPE_BUY, self.mt5.DEAL_TYPE_SELL):
                    side = 1 if d.type == self.mt5.DEAL_TYPE_BUY else -1
                    lots[str(d.position_id)] = lots.get(str(d.position_id), 0.0) + side * d.volume
            lost = {t for t in before - now if abs(lots.get(t, 1.0)) > 1e-6}
            if lost:
                self.unlisted = (f"{len(lost)} position(s) seen before are not on the broker's list, and their deals "
                                 "do not close them: the terminal may not have loaded yet")
                return
        self.state["held"] = sorted(now)

    def clear_orders(self) -> bool:
        """The bot sends market orders only, so an order of its own still on the broker's book is one not filled yet, or
        the rest of one filled in part. It is taken off before anything is planned or asked for again: filled later, it
        would come on top. False while one is left, or when the book cannot be read."""
        for k in range(READ_TRIES):
            left = read_again(self.mt5.orders_get, self.sleep)
            if left is None:
                return False
            left = [o for o in left if o.magic == MAGIC_NUMBER]
            if not left:
                return True
            for o in left:
                self.demo()
                res = self.mt5.order_send({"action": self.mt5.TRADE_ACTION_REMOVE, "order": o.ticket})
                rc = getattr(res, "retcode", None)
                self.f.journal({"kind": "removed", "order": o.ticket, "symbol": o.symbol, "retcode": rc, "try": k + 1})
            self.sleep(STOP_POLL_S)
        return False

    def positions(self) -> list:
        return read_positions(self.mt5, self.sleep)

    def timer(self) -> Timer:
        return Timer(self.clock, self.sleep)

    def keep(self, strict: bool = True) -> bool:
        """Saves the state. strict: an order that adds may follow, so a state that cannot be saved stops the run.
        Otherwise (a kill switch, a stop, a close) it is reported, the run goes on and this returns False."""
        try:
            self.f.save_state(self.state)
            return True
        except SafetyStop as exc:
            if strict:
                raise
            self.out(f"WARNING: {exc}; what only reduces risk goes on")
            return False

    def note_plock(self, acc) -> None:
        """PLock: the first reading at or above the profile's profit level latches its lower multiplier for the rest
        of the phase. A fall back below the level never clears it: that would raise the size after a loss."""
        if self.plock is None or self.profile in (self.state.get("plock") or {}):
            return
        level = self.state["initial_balance"] * (1.0 + self.plock[0])
        if float(acc.equity) >= level - EPS:
            self.state.setdefault("plock", {})[self.profile] = {"at": self.now.isoformat(), "equity": float(acc.equity)}
            self.f.journal({"kind": "plock", "profile": self.profile, "level": round(level, 2),
                            "equity": float(acc.equity), "multiplier": self.plock[1]})

    def multiplier(self, base: dict, found: dict, notes: list) -> float:
        """This rebalance's multiplier: the profile's own, lowered by PLock once it has latched and by the volatility
        ceiling. Never above the profile's own."""
        m = self.mult
        if self.plock is not None and self.profile in (self.state.get("plock") or {}):
            m = min(m, self.plock[1])
            notes.append(f"PLock: +{100 * self.plock[0]:.1f}% was reached, so the multiplier is {m:.2f}x for the rest "
                         "of this phase")
        if self.ceiling is not None:
            pvol, why = blend_vol(self.mt5, base, found, self.now)
            if pvol is None:
                m = min(m, COLD_MULT)
                notes.append(f"volatility ceiling: {why}, so the multiplier is at most {COLD_MULT:.2f}x")
            elif pvol > 0 and m * pvol > self.ceiling:
                m = self.ceiling / pvol
                notes.append(f"volatility ceiling: the base blend moved {100 * pvol:.2f}% a day ({why}), so the "
                             f"multiplier is {m:.2f}x")
            else:
                notes.append(f"volatility ceiling: the base blend moved {100 * pvol:.2f}% a day ({why}), so the "
                             f"multiplier stays {m:.2f}x")
        return m

    def send(self, leg: Leg, ident: str) -> str:
        """One order, sent once: final checks, the intent saved first, then exactly one order_send. An order that adds
        carries its stop loss inside it (--broker-sl on), so its position is never without one, and it is not sent
        when its intent cannot be saved. A close is: it only ever reduces."""
        mt5 = self.mt5
        acc = self.demo()  # the fourth check point: immediately before submission
        if leg.adds:
            kill = kill_status(dict(self.state, day=self.state.get("day"), last_obs=self.state.get("last_obs")),
                               acc, self.now, self.daily_pct, self.total_pct, self.day_start) or \
                target_status(self.state, acc, self.target)
            if kill:
                raise KillReached(kill)
            if self.f.load_halt() is not None:
                raise SafetyStop("a halt was written during this run: nothing more that adds exposure is sent")
        if any(i["id"] == ident for i in self.state.get("unresolved", [])) or ident in self.state.get("sent_ids", []):
            raise SafetyStop(f"order {ident} was already sent: a second attempt with the same identity is refused")
        tick, info = mt5.symbol_info_tick(leg.symbol), mt5.symbol_info(leg.symbol)
        if tick is None or info is None or tick.bid <= 0 or tick.ask <= 0:
            return "skipped: no quote"
        price = tick.ask if leg.side == "buy" else tick.bid
        req = {"action": mt5.TRADE_ACTION_DEAL, "symbol": leg.symbol, "volume": leg.volume,
               "type": mt5.ORDER_TYPE_BUY if leg.side == "buy" else mt5.ORDER_TYPE_SELL, "price": price,
               "deviation": 30, "magic": MAGIC_NUMBER, "comment": ident[:31], "type_time": mt5.ORDER_TIME_GTC,
               "type_filling": _filling(info, mt5)}
        if leg.position is not None:
            req["position"] = leg.position
        intent = {"id": ident, "t": self.now.isoformat(), "symbol": leg.symbol, "side": leg.side,
                  "volume": leg.volume, "position": leg.position}
        if leg.adds and self.broker_sl:
            req["sl"] = intent["sl"] = stop_price(1 if leg.side == "buy" else -1, closing_price(leg, tick),
                                                  self.lv.dist(leg.symbol), info)
        self.state.setdefault("unresolved", []).append(intent)
        self.keep(strict=leg.adds)
        self.f.journal({"kind": "intent", **intent, "bid": tick.bid, "ask": tick.ask}, strict=leg.adds)
        t0 = _time.perf_counter()
        res = mt5.order_send(req)
        ms, answered = round(1000 * (_time.perf_counter() - t0), 1), utc_now()
        self.sent += 1
        rc = getattr(res, "retcode", None)
        stop = {"sl": req["sl"]} if "sl" in req else {}
        if res is None or rc in AMBIGUOUS_RETCODES:
            self.f.journal({"kind": "ambiguous", "id": ident, "retcode": rc, "latency_ms": ms})
            self.orders.append({"id": ident, "symbol": leg.symbol, "side": leg.side, "lots": leg.volume,
                                "result": f"UNKNOWN ({rc})", "answered": answered, **stop})
            raise AmbiguousExecution(f"order {ident} ({leg.side} {leg.volume} {leg.symbol}) has no known outcome "
                                     f"(retcode {rc}): it is never resent; the broker's positions will decide")
        self.state["unresolved"] = [i for i in self.state["unresolved"] if i["id"] != ident]
        self.state.setdefault("sent_ids", []).append(ident)
        self.state["sent_ids"] = self.state["sent_ids"][-500:]
        fill = getattr(res, "price", None) or None
        slip = (None if not fill else round((fill - price) / price * 1e4 * (1 if leg.side == "buy" else -1), 2))
        mid = 0.5 * (tick.bid + tick.ask)
        ok, got = rc in DONE_RETCODES, float(getattr(res, "volume", 0.0) or 0.0)
        part = rc == PART_DONE or (ok and 0.0 < got < leg.volume - 1e-9)
        self.done += ok
        rec = {"id": ident, "symbol": leg.symbol, "side": leg.side, "lots": leg.volume, "bid": tick.bid,
               "ask": tick.ask, "spread_bps": round((tick.ask - tick.bid) / mid * 1e4, 2), "fill": fill,
               "slippage_bps": slip, "latency_ms": ms, "retcode": rc, "result": "done" if ok else "rejected",
               "answered": answered, **stop, **({"filled": got} if part else {})}
        self.orders.append(rec)
        self.f.journal({"kind": "result", **rec})
        self.keep(strict=False)  # the order is done either way; the next one that adds needs this saved first
        if part:
            return f"filled in part ({rc})"  # the rest is still to be closed, or to be opened
        return "done" if ok else f"rejected ({rc})"

    # ---- the stops on the broker's server ----

    def book(self, positions) -> tuple[list[Held], list]:
        """The positions with a price and a contract value, and those without."""
        held, blind = [], []
        for p in positions:
            info, tick = self.mt5.symbol_info(p.symbol), self.mt5.symbol_info_tick(p.symbol)
            side = sign_of(p, self.mt5)
            px = (tick.bid if side > 0 else tick.ask) if tick is not None else 0.0
            tv = (getattr(info, "trade_tick_value", 0.0) or 0.0) if info is not None else 0.0
            ts = (getattr(info, "trade_tick_size", 0.0) or 0.0) if info is not None else 0.0
            if px <= 0 or tv <= 0 or ts <= 0:
                blind.append(p)
            else:
                held.append(Held(p, info, side, px, p.volume * px * tv / ts, profit_of(p)))
        return held, blind

    def stop_levels(self, acc, pairs) -> Levels:
        """Where the stops sit: d = k x vol of the price away from the price each position would close at, vol being
        its symbol's daily volatility (VOL_DAYS returns), with k such that sum(value x d) over `pairs` (symbol, value)
        is the room above the nearer kill floor: every stop reached at once lands the account on that floor. Around a
        closure the floor of its own days counts too, GAP_SHARE of the daily limit below closure_reference, because a gap
        takes more than the stop. Without every symbol's volatility all of them get the same d."""
        init, ref = self.state["initial_balance"], self.state["day"]["reference"]
        floor = max(ref + self.daily_pct * init, init * (1.0 + self.total_pct))
        if closure(self.now):
            floor = max(floor, self.closure_reference(acc) + GAP_SHARE * self.daily_pct * init)
        room = max(float(acc.equity) - floor, 0.0)
        vols = {s: symbol_vol(self.mt5, s, self.now) for s in sorted({s for s, _ in pairs})}
        same = not all(vols.values())
        if same:
            vols = dict.fromkeys(vols, 1.0)  # one distance for every position
        budget = sum(value * vols[s] for s, value in pairs)
        return Levels(floor, room, room / budget if budget > 0 else 0.0, vols, same)

    def closure_reference(self, acc) -> float:
        """What a loss over a closure is measured from: its days begin while the markets are shut and no stop can be
        moved, with the higher of the balance and the equity it is entered with."""
        return max(float(acc.balance), float(acc.equity))

    def stops_key(self) -> str:
        """What the stops on the server are set for: the trading day, and how near a closure is. Another key means they
        move."""
        near = closure(self.now)
        return self.state["day"]["id"] + (" gap" if near == "near" else " gap, last" if near else "")

    def protect(self, force: bool, coming=()) -> str:
        """--broker-sl on: every open position on the account, the bot's and any other, carries a stop loss on the
        broker's server. A missing one is seen to first (cover). With force (the first run of a trading day, around a
        rebalance), or once one was missing, every stop is then moved to its level (stop_levels). `coming`: the (symbol,
        value) of the orders about to be sent, so the stops already there make room for theirs first. A stop that is
        there is moved with one request; if its answer is lost, what the broker shows stays (set_stop). A refresh
        that leaves any stop unmoved or unset is done again REFRESH_RETRY_S later. Around a closure a stop only moves
        toward the price: moved away again on each day of a weekend, bitcoin's could cost more than was counted when the
        other markets were last open, and no profit there could be banked for it. A market that is shut then keeps its
        stop until it opens. Returns a note for the log and the status, "" when there was nothing to do."""
        f, gap = self.f, closure(self.now)
        self.bare = {}  # what an earlier pass had to leave is tried again
        if any(not stop_of(p) for p in self.positions()):
            if not f.dry:
                self.cover()
                self.stop_note = "; ".join(self.trouble())
            force = True
        positions = self.positions()
        if not force or not (positions or coming):
            return self.stop_note
        acc = self.demo()
        held, blind = self.book(positions)
        lv = self.lv = self.stop_levels(acc, [(h.p.symbol, h.value) for h in held] + list(coming))
        kept = [f"{p.symbol} #{p.ticket}: no price or contract value, so its stop is left as it is"
                for p in blind if stop_of(p)]
        plan = []
        for h in held:
            was, sl = stop_of(h.p), stop_price(h.side, h.px, lv.dist(h.p.symbol), h.info)
            if gap and was and h.side * (h.px - was) <= h.side * (h.px - sl):
                continue
            if (was or f.dry) and abs(was - sl) >= max(0.5 * h.info.trade_tick_size, STOP_TOLERANCE * abs(h.px - sl)):
                plan.append((h.p, sl, was))
        f.journal({"kind": "stops", "room": round(lv.room, 2), "floor": round(lv.floor, 2), "k": lv.k,
                   "same_distance": lv.same, "vols": lv.vols})
        where = ", ".join(f"{h.p.symbol} {100 * lv.dist(h.p.symbol):.1f}%" for h in held)
        if f.dry:
            blank = [f"{p.symbol} #{p.ticket} has no stop, and no price or contract value to place one"
                     for p in blind if not stop_of(p)]
            self.out("\n".join([f"DRY RUN broker stops: room {lv.room:,.2f} above the floor {lv.floor:,.2f}"] +
                               [f"  {p.symbol} #{p.ticket}: stop {was or 'none'} -> {sl}" for p, sl, was in plan] +
                               [f"  {x}" for x in blank + kept]))
            return f"broker stops (dry run): {where}"
        shut = False
        for p, sl, was in plan:
            rc = self.set_stop(p, sl, was)
            shut = shut or rc == MARKET_CLOSED
            if rc == MARKET_CLOSED and gap:
                continue  # until the markets open, and then every stop moves
            if rc == STOP_OTHER:
                kept.append(f"{p.symbol} #{p.ticket}: the answer to its stop request was lost; the stop the broker "
                            "shows stays until the next run reads it again")
            elif rc not in DONE_RETCODES and rc not in (NO_CHANGES, STOP_SEEN, STOP_GONE, STOP_NONE):
                kept.append(f"{p.symbol} #{p.ticket}: the stop was not moved (retcode {rc}), so the earlier one stays")
        if any(not stop_of(p) and p.ticket not in self.bare for p in self.positions()):  # a stop lost on the way
            self.cover()
        complete = not (kept or self.bare)
        again = (self.now + timedelta(seconds=REFRESH_RETRY_S)).isoformat()
        self.state["stops_day"] = self.stops_key() if complete else None
        if complete:
            self.state.pop("stops_retry", None)
        else:  # a market in its daily break or closed for the weekend reopens
            self.state["stops_retry"] = again
        # Until when a market in its daily break is given time to take the new day's stop, before what is on the server
        # is counted (go): one retry, however long it stays shut.
        self.state["stops_shut"] = (self.state.get("stops_shut") or again) if shut else None
        self.keep(strict=False)
        after = self.positions()
        have = sum(1 for p in after if stop_of(p))
        self.stop_note = "; ".join(
            self.trouble() + ([f"broker stops on {have} of {len(after)} positions" + (
                f" ({where} from the price; all together land on the floor {lv.floor:,.2f})" if held else "")]
                if after else []) + kept)
        return self.stop_note

    def trouble(self) -> list[str]:
        """What the status must say about this run's stops, whatever else happened in it."""
        bare = list(self.bare.values()) + self.unseen
        return ([f"UNPROTECTED: {'; '.join(bare)}"] if bare else []) + \
            ([f"NO STOP, CLOSED: {'; '.join(self.shut)}"] if self.shut else [])

    def cover(self, timer: Timer | None = None) -> None:
        """A position without a stop has one by STOP_DEADLINE_S, or is closed. The broker's own list is read before
        every request: an unanswered one may have been carried out, and only a position still shown without a stop
        gets a new one (a stop set twice is one stop). A stop refused STOP_TRIES times closes its position at once. A
        closed market takes neither a stop nor a close: the position is kept and reported."""
        timer, refused, why = timer or self.timer(), {}, {}
        while True:
            late = timer.seconds() >= STOP_DEADLINE_S
            try:
                naked = [p for p in self.positions() if not stop_of(p) and p.ticket not in self.bare]
                if not naked:
                    return
                drop = [p for p in naked if late or refused.get(p.ticket, 0) >= STOP_TRIES]
                asked = [p for p in naked if p not in drop]
                if asked:
                    acc = self.demo()
                    held, _ = self.book(self.positions())
                    lv = self.stop_levels(acc, [(h.p.symbol, h.value) for h in held])
                for p in asked:
                    h = next((h for h in held if h.p.ticket == p.ticket), None)
                    if h is None:
                        why[p.ticket] = "has no stop, and no price or contract value to place one"
                        continue
                    n = refused.get(p.ticket, 0)
                    rc = self.ask_stop(p, stop_price(h.side, h.px, lv.dist(p.symbol), h.info), 0.0, n + 1)
                    if rc == MARKET_CLOSED:
                        self.bare[p.ticket] = f"{p.symbol} #{p.ticket} has no stop and its market is closed"
                    elif rc is None or rc in AMBIGUOUS_RETCODES:
                        why[p.ticket] = f"has no stop: its request got no answer (retcode {rc})"
                    elif rc not in DONE_RETCODES and rc != NO_CHANGES:
                        refused[p.ticket], why[p.ticket] = n + 1, f"took no stop (retcode {rc})"
                if drop:
                    self.drop(drop, why)  # closed, or left and reported
                    if late:
                        return  # each one without a stop has been through it: never past the deadline
            except SafetyStop as exc:
                if exc.latch or late:
                    raise
            timer.wait(STOP_POLL_S)

    def drop(self, ps: list, why: dict) -> None:
        """Closes positions that have no stop, and says so."""
        n = self.state.get("stop_close", 0) + 1
        self.state["stop_close"] = n
        left = self.close({p.ticket for p in ps}, f"S{n}")
        for p in ps:
            text = f"{p.symbol} #{p.ticket} " + why.get(p.ticket, f"had no stop after {STOP_DEADLINE_S:.0f} s")
            if p.ticket in left:
                self.bare[p.ticket] = f"{text} and could not be closed ({left[p.ticket]})"
            else:
                self.shut.append(f"{text}, so it was closed")

    def confirm(self, leg: Leg, before: dict, timer: Timer) -> bool:
        """After an opening order, answered or not, and before anything else is sent: its position is looked for on
        the broker's list until it is there with its stop. The journal and the log keep both times: a firm that wants
        a stop within 60 seconds can be shown them. False when it was not seen so by STOP_DEADLINE_S."""
        rec = self.orders[-1]
        while True:
            try:
                new = [p for p in self.positions() if p.symbol == leg.symbol and
                       p.volume > before.get(p.ticket, 0.0) + 1e-9]
                if any(not stop_of(p) for p in new):  # the broker took the order but not its stop
                    self.cover(timer)
                    has = {p.ticket: stop_of(p) for p in self.positions()}
                    if not all(has.get(p.ticket) for p in new):  # closed, or left and reported
                        rec["stop_seen"] = None
                        return False
                    continue
                if new:
                    rec.update(stop_seen=utc_now(), stop_after_s=round(timer.seconds(), 1))
                    self.f.journal({"kind": "opened", "id": rec["id"], "symbol": leg.symbol, "ticket": new[-1].ticket,
                                    "answered": rec["answered"], "stop_seen": rec["stop_seen"],
                                    "stop_after_s": rec["stop_after_s"], "sl": stop_of(new[-1]),
                                    "opened_by_broker_ms": getattr(new[-1], "time_msc", None)})
                    return True
            except SafetyStop as exc:
                if exc.latch:
                    raise
            if timer.seconds() >= STOP_DEADLINE_S:
                rec["stop_seen"] = None
                if rec["result"] == "done":
                    self.unseen.append(f"{leg.symbol}: its order was done with its stop, but the position was not on "
                                       f"the terminal's list {STOP_DEADLINE_S:.0f} s later")
                return False
            timer.wait(STOP_POLL_S)

    def ask_stop(self, p, sl: float, was: float, n: int):
        """One request for one position's stop, demo checked before it. Returns the retcode, None without an answer."""
        mt5 = self.mt5
        self.demo()
        req = {"action": mt5.TRADE_ACTION_SLTP, "symbol": p.symbol, "position": p.ticket, "sl": sl,
               "tp": float(getattr(p, "tp", 0.0) or 0.0)}
        rc = getattr(mt5.order_send(req), "retcode", None)
        self.f.journal({"kind": "stop", "ticket": p.ticket, "symbol": p.symbol, "sl": sl, "was": was, "retcode": rc,
                        "try": n})
        return rc

    def set_stop(self, p, sl: float, was: float):
        """Moves the stop a position already has. A request the broker refuses is tried up to STOP_TRIES times; a
        closed market is not tried again. A request whose answer is lost is not sent again: what the broker's
        positions show is returned instead, and the stop that is there stays."""
        rc = None
        for k in range(STOP_TRIES):
            rc = self.ask_stop(p, sl, was, k + 1)
            if rc is None or rc in AMBIGUOUS_RETCODES:
                return self.stop_after_lost_answer(p, sl, rc)
            if rc in DONE_RETCODES or rc in (NO_CHANGES, MARKET_CLOSED):
                break
            if k + 1 < STOP_TRIES:
                self.sleep(STOP_RETRY_S)
        return rc

    def stop_after_lost_answer(self, p, sl: float, rc) -> str:
        """The answer to a request to move a stop was lost: the broker's own positions say what happened. Its stop
        there: STOP_SEEN. The position gone: STOP_GONE. Another stop: STOP_OTHER. None: STOP_NONE (then cover)."""
        info = self.mt5.symbol_info(p.symbol)
        step = (getattr(info, "trade_tick_size", 0.0) or 0.0) if info is not None else 0.0
        now = next((q for q in self.positions() if q.ticket == p.ticket), None)
        has = stop_of(now) if now is not None else 0.0
        if now is None:
            seen = STOP_GONE
        elif has and abs(has - sl) <= max(0.5 * step, 1e-9):
            seen = STOP_SEEN
        else:
            seen = STOP_OTHER if has else STOP_NONE
        self.f.journal({"kind": "stop_unknown", "ticket": p.ticket, "symbol": p.symbol, "sl": sl, "retcode": rc,
                        "found": seen, "sl_now": has if now is not None else None,
                        "note": "a request to move a stop whose answer was lost is not sent again; the broker's "
                                "positions decide"})
        return seen

    # ---- closing ----

    def close(self, only: set | None, tag: str) -> dict:
        """Closes the account's positions (all of them, or the tickets in `only`), the most profitable first, until
        the broker's list shows none. A close that is refused, gets no answer or cannot be checked never keeps the
        others open: it is asked again once the list has been read again, CLOSE_TRIES times at most and for
        CLOSE_LIMIT_S in all. A close names its ticket, so asking again can never open anything. A closed market is
        not asked twice in one run. An empty list is looked at twice: a position opened a moment ago can be listed
        late. Returns what is still open: ticket -> the last answer about it."""
        timer, asked, last, n, empty = self.timer(), {}, {}, 0, 0
        while True:
            try:
                here = [p for p in self.positions() if only is None or p.ticket in only]
            except SafetyStop as exc:
                if exc.latch or timer.seconds() >= CLOSE_LIMIT_S:
                    raise
                timer.wait(CLOSE_WAIT_S)
                continue
            if not here and only is None and not empty:
                empty = 1
                timer.wait(STOP_POLL_S)
                continue
            todo = [p for p in sorted(here, key=profit_of, reverse=True) if asked.get(p.ticket, 0) < CLOSE_TRIES]
            if not todo or timer.seconds() >= CLOSE_LIMIT_S:
                return {p.ticket: last.get(p.ticket, "not tried") for p in here}
            n += 1
            for p in todo:
                leg = Leg(p.symbol, p.symbol, "sell" if sign_of(p, self.mt5) > 0 else "buy", p.volume, p.ticket, False,
                          profit_of(p))
                try:
                    r = self.send(leg, f"{tag}{'' if n == 1 else f'.{n}'}:{p.ticket}")
                except AmbiguousExecution:
                    r = "no answer"
                except SafetyStop as exc:
                    if exc.latch:
                        raise
                    r = f"not sent ({exc})"
                except Exception as exc:  # noqa: BLE001 - whatever one position does, the others are still closed
                    r = f"failed ({type(exc).__name__}: {exc})"
                closed = r == f"rejected ({MARKET_CLOSED})"
                asked[p.ticket], last[p.ticket] = CLOSE_TRIES if closed else asked.get(p.ticket, 0) + 1, r
                self.out(f"close {p.symbol} {p.volume}: {r}")
            timer.wait(STOP_POLL_S if all(last[p.ticket] == "done" for p in todo) else CLOSE_WAIT_S)

    def flatten(self, reason: str, event: str = "KILL") -> dict:
        """Every position on the account closed (close), with one row in the log. Returns what is still open."""
        n = self.state.get("kill_attempt", 0) + 1
        self.state["kill_attempt"] = n
        left = self.close(None, f"K{n}")
        self.f.log(self.row(event, notes=reason + (f"; STILL OPEN: {left}" if left else "")))
        return left

    def fire(self, kill: tuple[str, str]) -> dict:
        """A kill switch or the target lock: the halt written, then every position closed. A halt that cannot be
        written yet never holds the closing back; it is written again after."""
        reached = kill[0] == "target"
        h = {"kind": kill[0], "reason": kill[1], "at": self.now.isoformat(),
             "until_day": trading_day(self.now, self.day_start) if kill[0] == "daily" else None}
        written = self.f.write_halt(h)
        self.f.journal({"kind": "target" if reached else "kill", **h})
        left = self.flatten(kill[1], "TARGET" if reached else "KILL")
        written = written or self.f.write_halt(h)
        self.keep(strict=False)
        self.stop_note, self.bare, self.unseen = "", {}, []  # the book is closed: only what is still open matters
        return {"status": (f"TARGET REACHED: {kill[1]}" if reached else f"KILL ({kill[0]}): {kill[1]}") +
                (f"; STILL OPEN: {len(left)} positions, the next run goes on" if left else "") +
                ("" if written else f"; {FILES['halt']} could not be written: the next run decides again")}

    # ---- the closed balance ----

    def closed_risk(self, legs=(), coming=(), slack: float = CLOSED_SLACK, placed: bool = False) -> str:
        """Why the closed balance is in danger, "" when it is not. Equity can be well while the closed balance is not:
        losses are closed, profits stay open. The lowest the firm could ever read is the closed balance once `legs`
        are done (`coming`: the symbol and value of each one that adds) and every losing position has then been closed
        at its stop while every winner stays open. Below its own floor (closed_floor) by more than `slack` of the
        initial balance, that is a danger. placed: the stops on the server now are used, and a position without one is
        taken at its price now; otherwise the levels the book after `legs` will get. Before a closure (--broker-sl on)
        the floor of the day after it counts as well, which starts from the closed balance `legs` leave: once the markets
        are shut, no profit can be banked. With no position in profit the closed balance cannot fall below equity, which
        the kill switch watches."""
        acc = self.demo()
        held, _ = self.book(self.positions())
        if not any(h.pl > 0 for h in held):
            return ""
        cut: dict[int, float] = {}
        for leg in legs:
            if leg.position is not None:
                cut[leg.position] = cut.get(leg.position, 0.0) + leg.volume
        low, rest = float(acc.balance), []
        for h in held:
            gone = min(cut.get(h.p.ticket, 0.0) / h.p.volume, 1.0)
            low += h.pl * gone
            if gone < 1.0 - 1e-9:
                rest.append((h, 1.0 - gone))
        after = low  # the closed balance once `legs` are done
        lv = self.stop_levels(acc, [(h.p.symbol, h.value * part) for h, part in rest] + list(coming))
        for h, part in rest:
            sl = stop_of(h.p)
            d = lv.dist(h.p.symbol) if not placed else abs(h.px - sl) / h.px if sl else 0.0
            low += min(h.pl - h.value * d, 0.0) * part
        low -= sum(value * lv.dist(s) for s, value in coming)
        init, floor = self.state["initial_balance"], closed_floor(self.state, self.daily_pct, self.total_pct)
        if self.broker_sl and (closure(self.now) if placed else closed_day(self.now.date() + timedelta(days=1))):
            floor = max(floor, after + self.daily_pct * init)
        if low >= floor - slack * init - EPS:
            return ""
        return (f"the losing positions, closed at their stops while the winners stay open, would take the closed "
                f"balance to {low:,.2f}, past its floor {floor:,.2f}")

    def bank(self, why: str) -> dict:
        """Open profit turned into closed balance: every position is closed, the winners first and the losers only once
        no winner is left, so the closed balance never dips on the way and ends as the equity. A winner that cannot be
        closed now (its market is closed) leaves the losers open too, each with its stop, and it is tried again
        REFRESH_RETRY_S later. No limit was reached: no halt is written, and the next rebalance opens the book again
        (in this run when it is the rebalance that asked). Returns what is still open."""
        self.f.journal({"kind": "bank", "why": why})
        n = self.state.get("banks", 0) + 1
        self.state["banks"] = n
        left = self.close({p.ticket for p in self.positions() if profit_of(p) > 0}, f"B{n}") or self.close(None, f"B{n}")
        waits = f"; {len(left)} could not be closed yet, tried again in an hour" if left else ""
        self.f.log(self.row("BANK", notes=why + waits))
        self.orders, self.sent, self.done = [], 0, 0  # they are in the BANK row; the rebalance after it logs its own
        self.state["executed_session"] = None
        self.state.pop("bank_retry", None)
        if left:
            self.state["bank_retry"] = (self.now + timedelta(seconds=REFRESH_RETRY_S)).isoformat()
        self.keep(strict=False)
        self.bank_note = f"BANKED: {why}{waits}"
        return left

    # ---- the run ----

    def reconcile(self) -> bool:
        """Unresolved intents: wait until they have settled, then let the broker's deals and positions decide."""
        un = self.state.get("unresolved") or []
        if not un:
            return True
        young = [i for i in un if (self.now - datetime.fromisoformat(i["t"])).total_seconds() < SETTLE_S]
        if young:
            self.out(f"WAIT: {len(young)} order(s) with no known outcome are still settling; nothing new is sent")
            return False
        deals = self.mt5.history_deals_get(datetime(2000, 1, 1, tzinfo=timezone.utc), self.now + timedelta(days=2))
        if deals is None:
            self.out("WAIT: the deal history could not be read to settle earlier orders; nothing new is sent")
            return False
        comments = {getattr(d, "comment", "") for d in deals}
        for i in un:
            seen = i["id"][:31] in comments
            self.f.journal({"kind": "reconciled", "id": i["id"], "deal_found": seen,
                            "note": "settled from the broker's own records; never resent"})
        self.state["unresolved"] = []
        self.f.save_state(self.state)
        return True

    def costs(self) -> tuple[float | None, float | None]:
        """Swap and commission paid by this bot so far: closed deals plus open positions. Unknown stays unknown."""
        deals = self.mt5.history_deals_get(datetime(2000, 1, 1, tzinfo=timezone.utc), self.now + timedelta(days=2))
        pos = self.mt5.positions_get()
        if deals is None or pos is None:
            return None, None
        mine = [d for d in deals if getattr(d, "magic", None) == MAGIC_NUMBER]
        swap = sum(getattr(d, "swap", 0.0) for d in mine) + sum(p.swap for p in pos if p.magic == MAGIC_NUMBER)
        comm = sum(getattr(d, "commission", 0.0) + getattr(d, "fee", 0.0) for d in mine)
        return round(swap, 2), round(comm, 2)

    def row(self, event: str, rec: dict | None = None, scale: float | None = None, notes: str = "") -> dict:
        acc = self.mt5.account_info()
        swap, comm = self.costs()
        init = self.state.get("initial_balance")
        start = self.state.get("paper_at_start") or {}
        pe = (rec or {}).get("paper_equity")
        return {"utc_time": self.now.strftime("%Y-%m-%d %H:%M:%S"), "version": VERSION, "strategy": self.strategy + (f" ({self.profile})" if self.profile else ""),
                "event": event, "record_session": (rec or {}).get("session", ""),
                "record_version": (rec or {}).get("version", ""),
                "balance": round(acc.balance, 2) if acc else "unknown",
                "equity": round(acc.equity, 2) if acc else "unknown", "initial_balance": init,
                "day_reference": (self.state.get("day") or {}).get("reference", ""),
                "scale": "" if scale is None else scale,
                "swap_total_usd": "unknown" if swap is None else swap,
                "commission_total_usd": "unknown" if comm is None else comm,
                "paper_equity": "" if pe is None else round(pe, 2),
                "paper_return_since_demo_start": (round(pe / start["equity"] - 1.0, 6)
                                                  if pe and start.get("equity") else ""),
                "demo_return_since_start": round(acc.equity / init - 1.0, 6) if acc and init else "",
                "orders_sent": self.sent, "orders_done": self.done, "notes": notes,
                "weights": json.dumps((rec or {}).get("weights", {}), sort_keys=True),
                "orders": json.dumps(self.orders, sort_keys=True)}

    def go(self, fetch=None, sleep=_time.sleep) -> dict:
        f, now = self.f, self.now
        self.sleep = sleep
        acc = self.demo()  # after connecting
        self.state = f.load_state()
        if f.restored:
            f.journal({"kind": "state_restored", "why": f.restored})
            self.out(f"the state was restored from a copy: {f.restored}")
        start = f.start_record()
        if start is not None and self.state.get("initial_balance") not in (None, start["initial_balance"]):
            f.journal({"kind": "initial_restored", "from": self.state["initial_balance"],
                       "to": start["initial_balance"]})
            self.state["initial_balance"] = start["initial_balance"]
        halt = f.load_halt()
        if halt and halt["kind"] in ("guard", "unreadable"):
            raise SafetyStop(f"halted: {halt.get('reason')}. Nothing is sent until a person deletes "
                             f"{FILES['halt']} on purpose.")
        positions = self.positions()
        self.check_list(positions)
        for _ in range(LIST_TRIES):  # the terminal works equity out from this list: short of a profit, it could look
            if not self.unlisted:    # like a loss that is none, and fire a kill switch for nothing
                break
            sleep(LIST_WAIT_S)
            acc, positions = self.demo(), self.positions()
            self.check_list(positions)
        if "initial_balance" not in self.state:
            if positions:
                raise SafetyStop("first run, but the account already has open positions: the initial balance cannot "
                                 "be read from it. Start on a fresh demo account.")
            self.state.update(initial_balance=float(acc.balance), strategy=self.strategy, version=VERSION,
                              started=now.isoformat())
            f.journal({"kind": "start", "initial_balance": float(acc.balance), "strategy": self.strategy,
                       "server": acc.server})
        f.keep_account()  # the run is on an account it accepts: the folder belongs to it from now on
        if self.is_live and not self.state.get("live"):
            f.journal({"kind": "live", "note": "not a demo: traded because the run named this account"})
            self.state["live"] = True
        stored = self.state.get("profile")
        own = self.state.get("strategy") == self.strategy
        if stored is not None and (self.profile is None or not own):
            # A run that does not name the profile keeps the account's own: a lost profile.txt or a forgotten
            # --profile must never fall back to the looser default stops and drop the target lock.
            if stored not in ALL_PROFILES:
                raise SafetyStop(f"the account's stored profile {stored!r} is refused: one of {sorted(ALL_PROFILES)}")
            self.use_profile(stored)
        elif not own:
            self.use_profile(None)
        # A run for another strategy is refused below, after the kill switches. Until then it is checked with the
        # account's own profile and never stores the one it named: a mistaken command must not leave the account
        # with another profile's looser stops, or with a profile its own strategy then refuses.
        if stored != self.profile:
            f.journal({"kind": "profile", "from": stored, "to": self.profile})
            self.state["profile"] = self.profile
            # Its limits put the stops on another floor, so this run moves them before anything is judged by where they
            # are: closed_risk took the earlier profile's stops for a danger and closed the whole book (1.13.0).
            self.state["stops_day"] = None
            self.state.pop("stops_retry", None)
        # The account's settings work like its profile: a run that does not name one keeps the stored one, so a
        # forgotten flag never drops the broker stops or moves the day back to Prague's; a run for another strategy
        # never changes them; a change is journaled. With nothing stored, the profile's own ("settings") hold; and an
        # account that begins on a default nobody named says so.
        preset = ALL_PROFILES[self.profile].get("settings", {}) if self.profile else {}
        unnamed = ["no profile"] if self.profile is None else []
        for key, named in self.named.items():
            if named is None and key not in self.state:
                named = preset.get(key)
                if named is None:
                    unnamed.append(f"{key.replace('_', ' ')} {SETTINGS[key]}")
            if own and named is not None and named != self.state.get(key, SETTINGS[key]):
                f.journal({"kind": "setting", "name": key, "from": self.state.get(key, SETTINGS[key]), "to": named})
                self.state[key] = named
        self.broker_sl = bool(self.state.get("broker_sl", SETTINGS["broker_sl"]))
        self.day_start = self.state.get("day_start", SETTINGS["day_start"])
        if unnamed and "day" not in self.state:  # its first run, or its state came back from the start record alone
            self.default_note = f"ON DEFAULTS NOBODY NAMED: {', '.join(unnamed)}"
            f.journal({"kind": "defaults", "unnamed": unnamed})
        kill = kill_status(self.state, acc, now, self.daily_pct, self.total_pct, self.day_start, self.at_day_start) or \
            target_status(self.state, acc, self.target)
        self.note_plock(acc)
        saved = self.keep(strict=False)  # a kill switch and the stops do not wait for a file; what adds does, below
        if halt and halt["kind"] == "daily" and day_over(halt.get("until_day"), trading_day(now, self.day_start)):
            f.clear_halt()
            f.journal({"kind": "halt_expired", "halt": halt})
            halt = None
        if kill and (halt is None or (kill[0] == "total" and halt["kind"] != "total")):
            if f.dry:
                return {"status": f"DRY RUN: the {'target lock' if kill[0] == 'target' else kill[0] + ' kill switch'} "
                                  f"would fire: {kill[1]}"}
            return self.fire(kill)
        if halt:
            left = self.flatten(f"still halted ({halt['kind']}): closing what is left") \
                if not f.dry and self.positions() else {}
            self.keep(strict=False)
            return {"status": f"halted ({halt['kind']}): {halt.get('reason')}" +
                    (f"; STILL OPEN: {len(left)} positions, the next run goes on" if left else "")}
        if self.broker_sl:  # every run, inside the window or not, before anything that may wait or refuse
            retry = self.state.get("stops_retry")
            due = self.state.get("stops_day") != self.stops_key() and \
                (retry is None or now >= datetime.fromisoformat(retry))
            note = self.protect(force=due)
            if note and not f.dry:
                f.log(self.row("STOPS", notes=note))
        banked, shut = self.state.get("bank_retry"), self.state.get("stops_shut")
        if self.broker_sl and (closure(now) == "shut" or (shut and now < datetime.fromisoformat(shut))):
            # The winners' markets are shut: nothing there can be banked, and their stops are still the day before's.
            # What bitcoin's stop can cost was counted before a closure began, and protect() does not move it away.
            why = ""
        else:  # on every run: stops close positions between rebalances
            why = self.closed_risk(slack=CLOSED_LATE, placed=True)
        if why and f.dry:
            self.out(f"DRY RUN: would bank the open profit: {why}")
        elif why and (banked is None or now >= datetime.fromisoformat(banked)):
            self.bank(why)
        if not saved:
            self.keep()
        if not self.reconcile():
            return {"status": "waiting for earlier orders to settle"}
        if self.state.get("strategy") != self.strategy:  # checked after the kill switches, which always run
            raise SafetyStop(f"this account was started with {self.state.get('strategy')}, not {self.strategy}: one "
                             "account follows one strategy, so its record is never mixed")
        if self.profile is not None and PROFILE_OWNER[self.profile] != self.strategy:
            raise SafetyStop(f"the account's profile {self.profile} is defined for {PROFILE_OWNER[self.profile]} "
                             f"only, not {self.strategy}")
        if self.profile is None and self.strategy in BLENDS:
            raise SafetyStop(f"{self.strategy} is traded only under one of its own profiles "
                             f"({', '.join(k for k, v in PROFILE_OWNER.items() if v == self.strategy)}): none was "
                             "named and the account has none stored")
        window = in_window(now)
        if not window and not f.dry:
            return {"status": "outside the rebalance window (15:00-19:30 UTC, Monday to Friday)"}
        if self.strategy in BLENDS:
            rec = read_blend(self.strategy, now, fetch, sleep)
            if not rec["same"]:
                return {"status": f"the records have booked different sessions ({rec['session']}): nothing is traded "
                                  "until both have booked the same one"}
        else:
            rec = read_record(fetch_record(STRATEGIES[self.strategy][0], fetch, sleep), self.strategy, now)
        if not f.dry:
            if not rec["fresh"]:
                return {"status": f"the record is not fresh yet (last {rec['session']}, ran on {rec['today']}, "
                                  f"waiting {rec['waiting']}): positions are held"}
            if self.state.get("executed_session") == rec["session"]:
                return {"status": f"session {rec['session']} is already executed"}
            newest = self.state.get("newest_session") or self.state.get("executed_session") or ""
            if rec["session"] < newest:  # its prices were withdrawn or changed at their source: two needless rebalances
                return {"status": f"the record went back to session {rec['session']}, and {newest} was already "
                                  "traded: positions are held"}
        return self.rebalance(rec, window)

    def fit_gap(self, acc, weights: dict, scale: float, found: dict, notes: list) -> dict:
        """The last rebalance before a closure: the weights, made small enough for a gap about as bad as any since 2008
        (GAP_STRESS x each market's daily volatility, all of them against the book) to end above the kill floor of the
        closure's own days. It only ever makes them smaller; the next rebalance after it sizes the book as usual."""
        init, eq = self.state["initial_balance"], float(acc.equity)
        room = eq - max(self.closure_reference(acc) + self.daily_pct * init, init * (1.0 + self.total_pct))
        gap = GAP_STRESS * eq * scale * sum(abs(w) * (symbol_vol(self.mt5, found[a], self.now) or GAP_VOL)
                                            for a, w in weights.items() if w and a in found)
        if gap <= max(room, 0.0):
            return weights
        part = max(room, 0.0) / gap
        notes.append(f"before the closure: a gap about as bad as any since 2008 would take {gap:,.0f} from this book and "
                     f"the kill floor is {room:,.0f} away, so it is held at {part:.2f} of its size")
        return {a: w * part for a, w in weights.items()}

    def remember(self) -> None:
        """What the broker's list shows now is what the next run expects to see (check_list)."""
        try:
            now = {str(p.ticket) for p in self.positions()}
        except SafetyStop:  # it is read again by the next run
            return
        self.state["held"] = sorted(now | set(self.state.get("held") or ()))
        self.keep(strict=False)

    def rebalance(self, rec: dict, window: bool, banked: bool = False) -> dict:
        mt5, f = self.mt5, self.f
        acc = self.demo()  # the third check point: before orders are built
        ti = mt5.terminal_info()
        algo_off = ti is None or not getattr(ti, "trade_allowed", False) or not getattr(acc, "trade_expert", False)
        if algo_off and not f.dry:
            raise SafetyStop("Algo Trading is off (terminal_info().trade_allowed or account_info().trade_expert is not "
                             "True): switch on the Algo Trading button in MT5")
        if not f.dry and window:
            if not getattr(ti, "connected", True):
                raise SafetyStop("the terminal is not connected to its broker: nothing is traded")
            if not self.clear_orders():
                return {"status": "an earlier order of this bot is still on the broker's book, or the book cannot be "
                                  "read: nothing is traded until it is gone"}
        listed = self.positions()  # what the orders are planned from
        self.check_list(listed)
        if self.unlisted and not f.dry and window:
            raise SafetyStop(f"{self.unlisted}: nothing is traded")
        scale = shield_scale(float(acc.equity), self.state["initial_balance"], self.levels)
        weights = rec["weights"]
        found, missing = resolve_symbols(mt5, sorted(set(weights) | set(FTMO_SYMBOL_MAP)), symbols_for(f.root))
        notes: list[str] = [self.unlisted] if self.unlisted else []
        if self.profile:  # the profile's markets only, each scaled by the profile's multiplier
            weights = {a: (0.0 if a in PROFILE_ZEROED else w) for a, w in weights.items()}
            mult = self.multiplier(weights, found, notes)
            weights = {a: w * mult for a, w in weights.items()}
        if self.broker_sl and closed_day(self.now.date() + timedelta(days=1)):
            weights = self.fit_gap(acc, weights, scale, found, notes)
        sym_asset = {s: a for a, s in found.items()}
        mine = [p for p in listed if p.magic == MAGIC_NUMBER]
        ticks = {s: mt5.symbol_info_tick(s) for s in set(found.values()) | {p.symbol for p in mine}}
        fresh_t = max((t.time for t in ticks.values() if t is not None), default=None)
        self.note_clock(ticks.values())
        attempt = self.state.get("attempt", {}).get(rec["session"], 0) + 1
        stamp = rec["session"].replace("-", "")
        legs_all, temporary = [], False
        if algo_off:
            notes.append("Algo Trading is OFF in MT5: switch it on, or no order can be sent")
        unknown = [a for a in weights if a not in FTMO_SYMBOL_MAP]
        absent = [a for a in missing + unknown if abs(weights.get(a, 0.0)) > 0]
        lost = sorted({*absent, *(a for a in missing if self.strategy in BLENDS and a in BLEND_MARKETS)})
        withheld = ""
        if self.is_live and lost:  # part of a book is another book than the one that was tested
            withheld = (f"no symbol on this account for {', '.join(lost)}, and an account that is not a demo opens its "
                        "whole book or nothing: name it in symbols.txt")
        notes += [f"{a} {weights[a]:+.4f} not traded: no such symbol on this account" for a in absent]
        per_lot_of: dict[str, float] = {}
        for sym in sorted(set(found.values()) | {p.symbol for p in mine}):
            asset = sym_asset.get(sym, sym)
            info, tick = mt5.symbol_info(sym), ticks.get(sym)
            held = [p for p in mine if p.symbol == sym]
            per_lot = notional_per_lot(info, tick) if info is not None else None
            if info is None or per_lot is None:
                notes.append(f"{sym}: contract value unknown (trade_tick_value / trade_tick_size): left alone")
                temporary = temporary or bool(held or weights.get(asset))  # tried again later in the window
                continue
            per_lot_of[sym] = per_lot
            target_usd = float(acc.equity) * weights.get(asset, 0.0) * scale
            target = lots_for(target_usd, per_lot, info)
            legs = plan_symbol(asset, sym, held, target, info, mt5)
            cur = sum(sign_of(p, mt5) * p.volume for p in held)
            flips = any(not leg.adds for leg in legs) and (target == 0 or cur * target < 0)
            if not legs or (not flips and abs(target - cur) * per_lot < MIN_REBALANCE_DELTA_USD):
                continue
            if fresh_t is not None and tick is not None and fresh_t - tick.time > MAX_TICK_LAG_S:
                notes.append(f"{sym}: no recent tick (market closed?): tried again later")
                temporary = True
                continue
            if any(leg.adds for leg in legs):
                mid = 0.5 * (tick.bid + tick.ask)
                bps = (tick.ask - tick.bid) / mid * 1e4
                if bps > MAX_SPREAD_BPS.get(asset, 25.0):
                    notes.append(f"{sym}: spread {bps:.1f} bps above {MAX_SPREAD_BPS.get(asset, 25.0)}: no added "
                                 "exposure now")
                    legs = [leg for leg in legs if not leg.adds]
                    temporary = True
                if info.trade_mode != getattr(mt5, "SYMBOL_TRADE_MODE_FULL", 4):
                    notes.append(f"{sym}: the broker does not allow opening now (trade_mode {info.trade_mode})")
                    legs = [leg for leg in legs if not leg.adds]
            legs_all += legs
        # The closes first, the profits before the losses, then what adds: the closed balance never dips on the way, and
        # nothing is added before what must go has gone.
        legs_all = sorted((leg for leg in legs_all if not leg.adds), key=lambda leg: leg.pl, reverse=True) + \
            [leg for leg in legs_all if leg.adds]
        if withheld:  # a firm can shut one market for some hours: what only reduces another one still goes on
            legs_all = [leg for leg in legs_all if not leg.adds and leg.symbol in sym_asset]
            if not legs_all and not f.dry:
                raise SafetyStop(withheld)
            notes.append(f"NOTHING IS OPENED: {withheld}")
            temporary = True
        coming = [(leg.symbol, leg.volume * per_lot_of[leg.symbol] * closing_price(leg, ticks[leg.symbol]) /
                   (0.5 * (ticks[leg.symbol].bid + ticks[leg.symbol].ask))) for leg in legs_all if leg.adds]
        why = "" if banked else self.closed_risk(legs_all, coming)
        if why and (f.dry or not window):
            notes.append(f"would bank the open profit first: {why}")
        elif why:
            if self.bank(why) or self.state.get("unresolved"):  # nothing is moved while a winner is still open
                return {"status": "waiting for the open profit to be banked"}
            return self.rebalance(rec, window, banked=True)
        if f.dry or not window:
            lines = [f"DRY RUN {self.strategy}: record {rec['version']} session {rec['session']} "
                     f"(fresh: {rec['fresh']}), equity {acc.equity:,.2f}, scale {scale}"]
            lines += [f"  {leg.side} {leg.volume} {leg.symbol}" + (f" (closes ticket {leg.position})"
                                                                   if leg.position else "") for leg in legs_all]
            lines += [f"  note: {n}" for n in notes]
            self.out("\n".join(lines))
            return {"status": "dry run: nothing sent", "legs": [vars(leg) for leg in legs_all], "notes": notes,
                    "scale": scale}
        self.state.setdefault("attempt", {})[rec["session"]] = attempt
        self.state["attempt"] = dict(list(self.state["attempt"].items())[-30:])
        self.state["newest_session"] = rec["session"]  # go() lets no older one through; bank() leaves it
        if self.broker_sl:  # until the last step below: a run cut off before it is finished by the next one
            self.state["stops_day"] = None
            self.state.pop("stops_retry", None)
        self.keep()
        skip_symbol, room_made = set(), False
        try:
            for k, leg in enumerate(legs_all):
                if leg.symbol in skip_symbol:
                    continue
                before = timer = None
                if leg.adds and self.broker_sl:
                    if not room_made:  # the stops already there make room for the new ones before anything is opened
                        self.protect(force=True, coming=coming)
                        room_made = True
                    before, timer = {p.ticket: p.volume for p in self.positions()}, self.timer()
                try:
                    r = self.send(leg, f"F1:{stamp}:{leg.asset[:6]}:{attempt}.{k}")
                except AmbiguousExecution:
                    if before is not None:  # it may have been filled: its stop is looked for all the same
                        self.confirm(leg, before, timer)
                    raise
                self.out(f"{leg.side} {leg.volume} {leg.symbol}: {r}")
                part = leg.adds and r.startswith("filled in part")
                if r != "done" and not part:
                    skip_symbol.add(leg.symbol)  # a failed close is never followed by an opening on that symbol
                    if not leg.adds:  # what the record no longer holds is not kept for a day over a passing refusal
                        temporary = True
                        notes.append(f"{leg.symbol}: its close was not done ({r}), so it is tried again in this window")
                    elif self.broker_sl and r == f"rejected ({INVALID_STOPS})":  # never opened without it
                        temporary = True
                        notes.append(f"{leg.symbol}: the broker refused the order with its stop inside it ({r}), so "
                                     "nothing was opened; it is tried again in this window")
                    continue
                seen = before is None or self.confirm(leg, before, timer)
                if part:  # what was filled is a position like any other; the next run asks for what is missing
                    temporary = True
                    notes.append(f"{leg.symbol}: {self.orders[-1]['filled']} of {leg.volume} lots were filled, so the "
                                 "rest is asked for again in this window")
                    self.clear_orders()
                if leg.adds:
                    self.remember()
                if not seen:
                    # Nothing more is opened, and not tried again in this session: a broker that takes no stop would
                    # be paid a spread for every try, and a position the list does not show would be opened twice.
                    temporary = False
                    notes.append(f"{leg.symbol}: its position was not seen with its stop, so nothing more is opened "
                                 "in this session")
                    break
            if self.broker_sl:
                notes.append(self.protect(force=True) or "broker stops: no position")
        except AmbiguousExecution as exc:
            f.log(self.row("AMBIGUOUS", rec, scale, notes="; ".join(notes + self.trouble() + [str(exc)])))
            raise
        except KillReached as exc:
            f.log(self.row("STOPPED", rec, scale, notes="; ".join(notes + self.trouble() + [str(exc)])))
            return self.fire(exc.kill)
        except SafetyStop as exc:
            f.log(self.row("STOPPED", rec, scale, notes="; ".join(notes + self.trouble() + [str(exc)])))
            raise
        if not temporary:
            self.state["executed_session"] = rec["session"]
        if self.state.get("paper_at_start") is None and rec["paper_equity"]:
            self.state["paper_at_start"] = {"session": rec["session"], "equity": rec["paper_equity"]}
        f.save_state(self.state)
        f.log(self.row("REBALANCE", rec, scale, notes="; ".join(notes)))
        return {"status": f"rebalanced session {rec['session']}: {self.done} of {self.sent} orders done" +
                (f"; NOTHING IS OPENED: {withheld}" if withheld else
                 f"; NOT TRADED, no such symbol on this account: {', '.join(absent)}" if absent else ""),
                "notes": notes, "complete": not temporary}


def connect(mt5, terminal: str | None, portable: bool) -> None:
    """A terminal installed with /portable keeps its saved login in its own folder: reopened without that flag it
    would start logged out, so it is reopened the way it was installed."""
    opened = (mt5.initialize(terminal, portable=True) if portable else mt5.initialize(terminal)) if terminal \
        else mt5.initialize()
    if not opened:
        raise SafetyStop(f"MT5 initialize() failed ({mt5.last_error()}): is the terminal installed and logged in, "
                         "with its password saved?")


def lock_account(mt5, root: Path, terminal: str | None = None, portable: bool = False, sleep=_time.sleep) -> str:
    """--lock-account: the folder is given to the account the terminal is logged in to, unless it has one already, and
    the token --live-account asks for is returned. Reads the account, sends nothing."""
    files = Files(root, False, sleep)
    connect(mt5, terminal, portable)
    try:
        acc = read_account(mt5, sleep)
        files.same_account(acc)
        files.keep_account()
        token = live_token(acc, files.account["salt"], mt5)
        if token is None:
            raise SafetyStop("the account's number, server or trade_mode could not be read: no token")
        return token
    finally:
        mt5.shutdown()


def run(mt5, strategy: str, now: datetime, root: Path, dry_run: bool = False, fetch=None, sleep=_time.sleep,
        out=print, terminal: str | None = None, portable: bool = False, profile: str | None = None,
        broker_sl: bool | None = None, day_start: str | None = None, clock=_time.monotonic,
        live: str | None = None) -> dict:
    """One scheduled run. Raises SafetyStop or AmbiguousExecution when it stops; nothing is sent after either.
    Connecting starts the MT5 terminal if it is closed, so the 15-minute schedule also keeps it open.
    broker_sl and day_start set the account's own settings; None keeps the ones it has. live: --live-account's token,
    the only way to trade an account that is not a demo, and never kept for the next run."""
    if strategy not in STRATEGIES and strategy not in BLENDS:
        raise SafetyStop(f"unknown strategy {strategy!r}: one of {sorted(STRATEGIES) + sorted(BLENDS)} (never replaced "
                         "by a default)")
    if profile is not None and profile not in ALL_PROFILES:
        raise SafetyStop(f"unknown profile {profile!r} refused: one of {sorted(ALL_PROFILES)} (never replaced by a "
                         "default)")
    if profile is not None and PROFILE_OWNER[profile] != strategy:
        raise SafetyStop(f"profile {profile} refused with {strategy}: it is defined for {PROFILE_OWNER[profile]} only")
    if now.tzinfo is None:
        raise SafetyStop("the clock has no time zone: refused")
    if day_start is not None:
        trading_day(now, day_start)  # an unknown day start is refused before anything is read
    files, one = Files(root, dry_run, sleep), OneRun(Path(root) / FILES["lock"])
    busy = "" if dry_run else one.take()  # a dry run reads only
    if busy:
        return {"status": busy, "profile": profile}
    try:
        connect(mt5, terminal, portable)
        try:
            return _run(mt5, strategy, now, files, fetch, sleep, out, profile, broker_sl, day_start, clock, live)
        finally:
            mt5.shutdown()
    finally:
        one.free()


def _run(mt5, strategy, now, files: Files, fetch, sleep, out, profile, broker_sl, day_start, clock, live) -> dict:
    r = Run(mt5, strategy, now.astimezone(timezone.utc), files, out, profile, broker_sl, day_start, clock, live)
    try:
        res = r.go(fetch, sleep)
        res.setdefault("profile", r.profile)  # the profile in force, stored or named
        notes = [x for x in (r.bank_note, r.stop_note or "; ".join(r.trouble()), r.default_note) if x]
        res["status"] = "; ".join([("LIVE ACCOUNT, not a demo: " if r.is_live else "") + res["status"]] + notes)
        return res
    except AmbiguousExecution as exc:
        raise AmbiguousExecution("; ".join([str(exc)] + r.trouble())) from None
    except SafetyStop as exc:
        if exc.latch and not files.dry:
            files.write_halt({"kind": "guard", "reason": str(exc), "at": now.isoformat(), "until_day": None})
        raise SafetyStop("; ".join([str(exc)] + r.trouble()), exc.latch) from None
    except Exception as exc:  # noqa: BLE001 - an error nobody foresaw ends the run, and is said instead of vanishing
        at = traceback.extract_tb(exc.__traceback__)[-1]
        what = f"{type(exc).__name__}: {exc} ({Path(at.filename).name}:{at.lineno})"
        files.journal({"kind": "error", "error": what})
        raise SafetyStop("; ".join([f"unexpected error, the run ended: {what}"] + r.trouble())) from exc


def account_dir(base: Path, account: str | None) -> Path:
    """Where one account's files live: the executor's own folder for the first account, accounts/<NAME> for any
    other, so two accounts never share a state, a halt or a journal."""
    if account is None:
        return base
    if not ACCOUNT_NAME.fullmatch(account):
        raise SafetyStop(f"account name {account!r} refused: up to 32 letters, digits, '-' and '_'")
    d = base / "accounts" / account
    d.mkdir(parents=True, exist_ok=True)
    return d


def terminal_for(root: Path, given: str | None) -> str | None:
    """The MT5 terminal to connect to: --terminal, else the first line of terminal.txt in the account's folder."""
    if given:
        return given
    lines = _terminal_lines(root)
    return lines[0] if lines else None


def portable_for(root: Path, given: bool) -> bool:
    """Portable mode: --portable, or a line reading 'portable' after the path in terminal.txt."""
    return given or any(x.lower() == "portable" for x in _terminal_lines(root)[1:])


def profile_for(root: Path, given: str | None) -> str | None:
    """The account's profile: --profile, else the one word in profile.txt in the account's folder. Only that
    account's folder is read, so a profile set for one account never reaches another. A word that is not a known
    profile is refused by run(), never replaced by a default."""
    if given:
        return given
    f = root / "profile.txt"
    if not f.exists():
        return None
    words = f.read_text(encoding="utf-8").split()
    return words[0].lower() if words else None


def _terminal_lines(root: Path) -> list[str]:
    f = root / "terminal.txt"
    return [x.strip() for x in f.read_text(encoding="utf-8").splitlines() if x.strip()] if f.exists() else []


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="MT5 DEMO executor for one paper record", allow_abbrev=False)
    ap.add_argument("--strategy", default=os.environ.get("BOT_STRATEGY", DEFAULT_STRATEGY),
                    help=str(sorted(STRATEGIES) + sorted(BLENDS)))
    ap.add_argument("--dry-run", action="store_true", help="read everything and print the plan; send nothing")
    ap.add_argument("--terminal", default=None, help="path to terminal64.exe, when more than one MT5 is installed")
    ap.add_argument("--account", default=None, help="a second (third...) account: its files go to live/accounts/NAME")
    ap.add_argument("--portable", action="store_true", help="the terminal was installed with /portable")
    ap.add_argument("--profile", default=None, choices=sorted(ALL_PROFILES),  # else profile.txt in the account folder
                    help="AEGIS_SAFE: phase1 (1.60x), phase2 (1.35x) or funded (0.80x), stops -3.4%% / -7.5%%. "
                         "AEGIS_HYDRA_BLEND: fp_phase1 (3.00x), fp_phase2 (2.50x), fp_phase1_balanced (1.80x), "
                         "fp_phase2_balanced (1.30x), cti_phase1 (1.80x, target +10%%), cti_phase2 (1.30x), "
                         "fp_funded_fast (1.20x) or fp_funded_safe (1.00x), stops -4.3%% / -9.4%%; for a firm with "
                         "4%% / 8%%: bf_phase1 (1.35x), bf_phase2 (1.05x) or bf_funded (0.80x), stops -3.4%% / -7.5%%; "
                         "see live/README.md")
    ap.add_argument("--broker-sl", default=None, choices=("on", "off"),
                    help="a stop loss on the broker's server on every open position, sent inside each opening order; "
                         "kept by the account once set (default: the account's own, off for a new one)")
    ap.add_argument("--day-start", default=None,
                    help="when the firm's trading day starts, for the daily stop: prague (the default), ny-close, or "
                         "a fixed offset such as utc+2; several separated by commas are all followed and the strictest "
                         "counts (ny-close,utc+2); kept by the account once set")
    ap.add_argument("--lock-account", action="store_true",
                    help="give this account folder to the account the terminal is logged in to, print the token that "
                         "--live-account asks for, and exit; sends nothing")
    ap.add_argument("--live-account", default=None, metavar="TOKEN",
                    help="trade an account that is NOT a demo: the token --lock-account printed for that one account. "
                         "Never kept: a run without it trades a demo only")
    a = ap.parse_args(argv)
    if _mt5 is None:
        print("NO TRADE: the MetaTrader5 package is not installed (run live\\setup_ftmo_vps.bat on the Windows VPS)")
        return 2
    now = datetime.now(timezone.utc)
    try:
        here = account_dir(Path(__file__).resolve().parent, a.account)
    except SafetyStop as exc:
        print(f"NO TRADE: {exc}")
        return 1
    terminal, portable = terminal_for(here, a.terminal), portable_for(here, a.portable)
    if a.lock_account:
        try:
            token = lock_account(_mt5, here, terminal, portable)
            print(f"this folder belongs to the account logged in now; to trade it when it is not a demo: "
                  f"--live-account {token}")
            return 0
        except SafetyStop as exc:
            print(f"NOT LOCKED: {exc}")
            return 1
    profile = profile_for(here, a.profile)

    def say(msg: str, used: str | None) -> None:
        """One line a person can check to see the bot is alive."""
        print(msg)
        line = f"{now:%Y-%m-%d %H:%M:%S} UTC | {a.strategy}{' ' + used if used else ''} | {msg}\n"
        try:
            if not a.dry_run:
                (here / FILES["last_run"]).write_text(line, encoding="utf-8")
        except OSError:
            pass

    def overdue() -> None:
        """A run that hangs would hold the account, and no later run, kill switch included, could do anything."""
        say(f"NO TRADE: the run had not ended after {RUN_LIMIT_S / 60:.0f} minutes, so it was ended", profile)
        os._exit(3)

    limit = threading.Timer(RUN_LIMIT_S, overdue)
    limit.daemon = True
    limit.start()
    trace = None
    try:  # where a run hung inside MT5 is written there
        trace = open(here / FILES["hang"], "a", encoding="utf-8")
        faulthandler.dump_traceback_later(RUN_LIMIT_S + HANG_GRACE_S, exit=True, file=trace)
    except OSError as exc:
        print(f"WARNING: {FILES['hang']} could not be opened: {exc}")
    try:
        r = run(_mt5, a.strategy, now, here, a.dry_run, terminal=terminal, portable=portable, profile=profile,
                broker_sl=None if a.broker_sl is None else a.broker_sl == "on", day_start=a.day_start,
                live=a.live_account)
        msg, code, used = r["status"], 0, r.get("profile", profile)
    except (SafetyStop, AmbiguousExecution) as exc:
        msg, code, used = f"NO TRADE: {exc}", 1, profile
    finally:
        limit.cancel()
        faulthandler.cancel_dump_traceback_later()
        if trace is not None:
            trace.close()
    say(msg, used)
    return code


if __name__ == "__main__":
    sys.exit(main())
