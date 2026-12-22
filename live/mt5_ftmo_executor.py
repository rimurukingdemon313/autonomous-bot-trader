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
and again before every order is sent. A contradiction latches a halt that only a person can clear.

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
prague (Prague midnight, the default), ny-close (17:00 New York) or a fixed utc+H / utc-H / utc+H:MM.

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
import json
import math
import os
import random
import re
import statistics
import sys
import time as _time
import urllib.request
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path

try:
    import MetaTrader5 as _mt5  # Windows only; tests pass a fake broker
except ImportError:  # pragma: no cover - the Linux CI has no terminal
    _mt5 = None

# 1.11.0, the audit of 2026-12-22: stops inside the opening order, limits on the closed balance too, closes that finish,
# a state a power cut cannot lose, CTI's +10% phase 1, and a refused close tried again.
VERSION = "ftmo-mt5-executor-1.11.0"

# The handoff's lock, kept. This build refuses to run at all if it is ever set True: going live needs a new,
# reviewed build and the owner's explicit approval, never an edited constant.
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
ALL_PROFILES = {**PROFILES, **FP_PROFILES}
PROFILE_OWNER = {**{k: "AEGIS_SAFE" for k in PROFILES}, **{k: "AEGIS_HYDRA_BLEND" for k in FP_PROFILES}}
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
# What the broker's positions show after a request to move a stop whose answer was lost (EXECUTION_CONTRACT.md
# section 2): the stop asked for, no position any more, another stop, or none at all.
STOP_SEEN, STOP_GONE, STOP_OTHER, STOP_NONE = "seen", "gone", "other", "none"
# Closing (1.11.0): one close refused, unanswered or unreadable never keeps the other positions open.
CLOSE_TRIES = 5  # requests for one position in one run
CLOSE_WAIT_S = 3.0  # between two passes over what is still open
CLOSE_LIMIT_S = 120.0  # the longest one run keeps closing; the next run goes on
READ_TRIES, READ_RETRY_S = 5, 1.0  # a read that gives nothing is asked again; an order that adds never is
WRITE_TRIES, WRITE_RETRY_S = 10, 0.2  # Windows refuses to replace a file while another program has it open
# The closed balance (1.11.0). Below its floor, the bot's own, there is 0.6% or 0.7% of the initial balance to the
# firm's line. A rebalance may leave at most CLOSED_SLACK of it to the projection in Run.closed_risk; later runs, whose
# prices have moved a little, CLOSED_LATE, so a book that has just passed is not banked over a cent.
CLOSED_SLACK, CLOSED_LATE = 0.003, 0.004
# Where the firm's trading day starts, for the daily stop (1.10.0): see day_offset. Prague's midnight is the default.
DAY_START_RE = re.compile(r"utc([+-])(\d{1,2})(?::([0-5]\d))?")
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
# a 10-year note future is not a 20-year bond fund, so a missing TLT (or US2000) is skipped and reported.
FTMO_SYMBOL_MAP = {
    "QQQ": ("US100.cash", "NAS100", "USTEC", "USTECm", "NAS100m"),
    "SPY": ("US500.cash", "US500", "SPX500", "US500m"),
    "IWM": ("US2000.cash", "US2000", "US2000m"),
    "GLD": ("XAUUSD", "GOLD", "XAUUSDm"),
    "SLV": ("XAGUSD", "SILVER", "XAGUSDm"),
    "USO": ("USOIL.cash", "USOIL", "WTI", "USOILm"),
    "TLT": ("TLT",),
    "IBIT": ("BTCUSD", "BTCUSD.cash", "BTCUSDm"),
}
# The widest spread accepted for an order that adds exposure, in basis points of the mid price. A limit, not a
# model: closing orders are never held back by it.
MAX_SPREAD_BPS = {"QQQ": 15.0, "SPY": 15.0, "IWM": 20.0, "GLD": 15.0, "SLV": 40.0, "USO": 25.0, "TLT": 25.0,
                  "IBIT": 40.0}
FILES = {"state": "ftmo_state.json", "backup": "ftmo_state.bak.json", "start": "ftmo_start.json",
         "halt": "ftmo_halt.json", "journal": "ftmo_journal.jsonl", "log": "ftmo_demo_log.csv",
         "last_run": "ftmo_last_run.txt"}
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


def trading_day(now: datetime, start: str = "prague") -> str:
    """The firm's trading day: its daily loss limit resets when this date changes."""
    return (now + day_offset(now, start)).date().isoformat()


def prague_day(now: datetime) -> str:
    """FTMO's trading day: the calendar date in Prague. Its daily loss limit resets at Prague midnight."""
    return trading_day(now, "prague")


def in_window(now: datetime) -> bool:
    return now.weekday() < 5 and WINDOW_UTC[0] <= now.time() < WINDOW_UTC[1]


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


def check_demo(mt5, sleep=_time.sleep) -> object:
    """Both signals, read fresh each time. Returns the account record when both say demo."""
    if ALLOW_LIVE_ACCOUNT:
        raise SafetyStop("ALLOW_LIVE_ACCOUNT is True, but this build trades a DEMO account only: refused", latch=True)
    acc = read_again(mt5.account_info, sleep)
    if acc is None:
        raise SafetyStop("the account could not be read (account_info() returned nothing): absence of evidence "
                         "fails, so nothing is sent")
    server, mode = getattr(acc, "server", None), getattr(acc, "trade_mode", None)
    name = server.lower() if isinstance(server, str) else ""
    if not any(m in name for m in DEMO_MARKERS) or any(m in name for m in LIVE_MARKERS):
        raise SafetyStop(f"our signal fails: account_info().server = {server!r} does not name a demo server (it must "
                         f"contain one of {DEMO_MARKERS} and none of {LIVE_MARKERS}); account_info().trade_mode = "
                         f"{mode!r}", latch=bool(name))
    if mode is None or isinstance(mode, bool) or mode != mt5.ACCOUNT_TRADE_MODE_DEMO:
        raise SafetyStop(f"the broker's signal fails: account_info().trade_mode = {mode!r}, not "
                         f"ACCOUNT_TRADE_MODE_DEMO ({mt5.ACCOUNT_TRADE_MODE_DEMO}); account_info().server = "
                         f"{server!r}", latch=mode is not None)
    return acc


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


def kill_status(state: dict, acc, now: datetime, daily_pct: float = DAILY_KILL_PCT,
                total_pct: float = TOTAL_KILL_PCT, start: str = "prague") -> tuple[str, str] | None:
    """FTMO-style limits, tighter than FTMO's: a daily floor 3.8% of the initial balance below the day's reference,
    and a total floor 8% below the initial balance. The reference is the highest of the day's first balance and
    equity and the previous day's last reading, rolled when the firm's day starts (Prague midnight by default). The
    day's first closed balance is kept beside it, for closed_floor."""
    init = state["initial_balance"]
    bal, eq = float(acc.balance), float(acc.equity)
    day, prev = trading_day(now, start), state.get("last_obs")
    closed = max([bal] + ([prev["balance"]] if prev else []))
    if (state.get("day") or {}).get("id") != day:
        cands = [bal, eq] + ([prev["equity"], prev["balance"]] if prev else [])
        state["day"] = {"id": day, "reference": max(cands), "balance": closed}
    elif "balance" not in state["day"]:  # a day that a version before 1.11.0 began
        state["day"] = {**state["day"], "balance": closed}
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


def daily_closes(mt5, sym: str) -> dict | None:
    """The symbol's last VOL_BARS completed daily closes, by date. They are read from position 1: position 0 is the
    bar still forming, which is never used. An unreadable or impossible price makes the whole series unknown."""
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
    return out


def blend_vol(mt5, weights: dict, found: dict) -> tuple[float | None, str]:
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
        c = daily_closes(mt5, sym)
        if c is None:
            return None, f"the daily bars of {sym} cannot be read"
        closes[a] = c
    days = sorted(set.intersection(*(set(c) for c in closes.values())))[-(VOL_DAYS + 1):]
    if len(days) < VOL_DAYS + 1:
        return None, f"only {max(len(days) - 1, 0)} daily returns shared by its markets, fewer than {VOL_DAYS}"
    rets = [sum(w * (closes[a][d1] / closes[a][d0] - 1.0) for a, w in live.items()) for d0, d1 in zip(days, days[1:])]
    return statistics.stdev(rets), f"{VOL_DAYS} returns to {days[-1]}"


def symbol_vol(mt5, sym: str) -> float | None:
    """The standard deviation (n-1) of the symbol's last VOL_DAYS completed daily returns; None when unknown."""
    c = daily_closes(mt5, sym)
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


def resolve_symbols(mt5, assets) -> tuple[dict, list]:
    """Each market's first symbol that the account has and does not disable for trading."""
    found, missing = {}, []
    off = getattr(mt5, "SYMBOL_TRADE_MODE_DISABLED", 0)
    for a in assets:
        for sym in FTMO_SYMBOL_MAP.get(a, ()):
            info = mt5.symbol_info(sym)
            if info is not None and getattr(info, "trade_mode", off) != off:
                mt5.symbol_select(sym, True)
                found[a] = sym
                break
        else:
            missing.append(a)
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


# ---------- the run ----------

class Run:
    def __init__(self, mt5, strategy: str, now: datetime, files: Files, out=print, profile: str | None = None,
                 broker_sl: bool | None = None, day_start: str | None = None, clock=_time.monotonic):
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
        self.stop_note = self.bank_note = ""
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
        return check_demo(self.mt5, self.sleep)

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
            pvol, why = blend_vol(self.mt5, base, found)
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
        ok = rc in DONE_RETCODES
        self.done += ok
        rec = {"id": ident, "symbol": leg.symbol, "side": leg.side, "lots": leg.volume, "bid": tick.bid,
               "ask": tick.ask, "spread_bps": round((tick.ask - tick.bid) / mid * 1e4, 2), "fill": fill,
               "slippage_bps": slip, "latency_ms": ms, "retcode": rc, "result": "done" if ok else "rejected",
               "answered": answered, **stop}
        self.orders.append(rec)
        self.f.journal({"kind": "result", **rec})
        self.keep(strict=False)  # the order is done either way; the next one that adds needs this saved first
        if rc == PART_DONE and not leg.adds:
            return f"filled in part ({rc})"  # the rest of the position is still open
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
        is the room above the nearer kill floor: every stop reached at once lands the account on that floor. Without
        every symbol's volatility all of them get the same d."""
        init, ref = self.state["initial_balance"], self.state["day"]["reference"]
        floor = max(ref + self.daily_pct * init, init * (1.0 + self.total_pct))
        room = max(float(acc.equity) - floor, 0.0)
        vols = {s: symbol_vol(self.mt5, s) for s in sorted({s for s, _ in pairs})}
        same = not all(vols.values())
        if same:
            vols = dict.fromkeys(vols, 1.0)  # one distance for every position
        budget = sum(value * vols[s] for s, value in pairs)
        return Levels(floor, room, room / budget if budget > 0 else 0.0, vols, same)

    def protect(self, force: bool, coming=()) -> str:
        """--broker-sl on: every open position on the account, the bot's and any other, carries a stop loss on the
        broker's server. A missing one is seen to first (cover). With force (the first run of a trading day, around a
        rebalance), or once one was missing, every stop is then moved to its level (stop_levels). `coming`: the (symbol,
        value) of the orders about to be sent, so the stops already there make room for theirs first. A stop that is
        there is moved with one request; if its answer is lost, what the broker shows stays (set_stop). A refresh
        that leaves any stop unmoved or unset is done again REFRESH_RETRY_S later. Returns a note for the log and
        the status, "" when there was nothing to do."""
        f = self.f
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
        for p, sl, was in plan:
            rc = self.set_stop(p, sl, was)
            if rc == STOP_OTHER:
                kept.append(f"{p.symbol} #{p.ticket}: the answer to its stop request was lost; the stop the broker "
                            "shows stays until the next run reads it again")
            elif rc not in DONE_RETCODES and rc not in (NO_CHANGES, STOP_SEEN, STOP_GONE, STOP_NONE):
                kept.append(f"{p.symbol} #{p.ticket}: the stop was not moved (retcode {rc}), so the earlier one stays")
        if any(not stop_of(p) and p.ticket not in self.bare for p in self.positions()):  # a stop lost on the way
            self.cover()
        complete = not (kept or self.bare)
        self.state["stops_day"] = self.state["day"]["id"] if complete else None
        if complete:
            self.state.pop("stops_retry", None)
        else:  # a market in its daily break or closed for the weekend reopens
            self.state["stops_retry"] = (self.now + timedelta(seconds=REFRESH_RETRY_S)).isoformat()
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
        taken at its price now; otherwise the levels the book after `legs` will get. With no position in profit the
        closed balance cannot fall below equity, which the kill switch watches."""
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
        lv = self.stop_levels(acc, [(h.p.symbol, h.value * part) for h, part in rest] + list(coming))
        for h, part in rest:
            sl = stop_of(h.p)
            d = lv.dist(h.p.symbol) if not placed else abs(h.px - sl) / h.px if sl else 0.0
            low += min(h.pl - h.value * d, 0.0) * part
        low -= sum(value * lv.dist(s) for s, value in coming)
        init, floor = self.state["initial_balance"], closed_floor(self.state, self.daily_pct, self.total_pct)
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
        if "initial_balance" not in self.state:
            if positions:
                raise SafetyStop("first run, but the account already has open positions: the initial balance cannot "
                                 "be read from it. Start on a fresh demo account.")
            self.state.update(initial_balance=float(acc.balance), strategy=self.strategy, version=VERSION,
                              started=now.isoformat())
            f.journal({"kind": "start", "initial_balance": float(acc.balance), "strategy": self.strategy,
                       "server": acc.server})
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
        # The account's settings work like its profile: a run that does not name one keeps the stored one, so a
        # forgotten flag never drops the broker stops or moves the day back to Prague's; a run for another strategy
        # never changes them; a change is journaled.
        for key, named in self.named.items():
            if own and named is not None and named != self.state.get(key, SETTINGS[key]):
                f.journal({"kind": "setting", "name": key, "from": self.state.get(key, SETTINGS[key]), "to": named})
                self.state[key] = named
        self.broker_sl = bool(self.state.get("broker_sl", SETTINGS["broker_sl"]))
        self.day_start = self.state.get("day_start", SETTINGS["day_start"])
        kill = kill_status(self.state, acc, now, self.daily_pct, self.total_pct, self.day_start) or \
            target_status(self.state, acc, self.target)
        self.note_plock(acc)
        saved = self.keep(strict=False)  # a kill switch and the stops do not wait for a file; what adds does, below
        if halt and halt["kind"] == "daily" and halt.get("until_day") != trading_day(now, self.day_start):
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
            due = self.state.get("stops_day") != self.state["day"]["id"] and \
                (retry is None or now >= datetime.fromisoformat(retry))
            note = self.protect(force=due)
            if note and not f.dry:
                f.log(self.row("STOPS", notes=note))
        banked = self.state.get("bank_retry")
        why = self.closed_risk(slack=CLOSED_LATE, placed=True)  # on every run: stops close positions between rebalances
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
        return self.rebalance(rec, window)

    def rebalance(self, rec: dict, window: bool, banked: bool = False) -> dict:
        mt5, f = self.mt5, self.f
        acc = self.demo()  # the third check point: before orders are built
        ti = mt5.terminal_info()
        algo_off = ti is None or not getattr(ti, "trade_allowed", False) or not getattr(acc, "trade_expert", False)
        if algo_off and not f.dry:
            raise SafetyStop("Algo Trading is off (terminal_info().trade_allowed or account_info().trade_expert is not "
                             "True): switch on the Algo Trading button in MT5")
        scale = shield_scale(float(acc.equity), self.state["initial_balance"], self.levels)
        weights = rec["weights"]
        found, missing = resolve_symbols(mt5, sorted(set(weights) | set(FTMO_SYMBOL_MAP)))
        notes: list[str] = []
        if self.profile:  # the profile's markets only, each scaled by the profile's multiplier
            weights = {a: (0.0 if a in PROFILE_ZEROED else w) for a, w in weights.items()}
            mult = self.multiplier(weights, found, notes)
            weights = {a: w * mult for a, w in weights.items()}
        sym_asset = {s: a for a, s in found.items()}
        mine = [p for p in self.positions() if p.magic == MAGIC_NUMBER]
        ticks = {s: mt5.symbol_info_tick(s) for s in set(found.values()) | {p.symbol for p in mine}}
        fresh_t = max((t.time for t in ticks.values() if t is not None), default=None)
        attempt = self.state.get("attempt", {}).get(rec["session"], 0) + 1
        stamp = rec["session"].replace("-", "")
        legs_all, temporary = [], False
        if algo_off:
            notes.append("Algo Trading is OFF in MT5: switch it on, or no order can be sent")
        unknown = [a for a in weights if a not in FTMO_SYMBOL_MAP]
        for a in missing + unknown:
            if abs(weights.get(a, 0.0)) > 0:
                notes.append(f"{a} {weights[a]:+.4f} not traded: no such symbol on this account")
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
                if r != "done":
                    skip_symbol.add(leg.symbol)  # a failed close is never followed by an opening on that symbol
                    if not leg.adds:  # what the record no longer holds is not kept for a day over a passing refusal
                        temporary = True
                        notes.append(f"{leg.symbol}: its close was not done ({r}), so it is tried again in this window")
                    elif self.broker_sl and r == f"rejected ({INVALID_STOPS})":  # never opened without it
                        temporary = True
                        notes.append(f"{leg.symbol}: the broker refused the order with its stop inside it ({r}), so "
                                     "nothing was opened; it is tried again in this window")
                elif before is not None and not self.confirm(leg, before, timer):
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
        return {"status": f"rebalanced session {rec['session']}: {self.done} of {self.sent} orders done",
                "notes": notes, "complete": not temporary}


def run(mt5, strategy: str, now: datetime, root: Path, dry_run: bool = False, fetch=None, sleep=_time.sleep,
        out=print, terminal: str | None = None, portable: bool = False, profile: str | None = None,
        broker_sl: bool | None = None, day_start: str | None = None, clock=_time.monotonic) -> dict:
    """One scheduled run. Raises SafetyStop or AmbiguousExecution when it stops; nothing is sent after either.
    Connecting starts the MT5 terminal if it is closed, so the 15-minute schedule also keeps it open.
    broker_sl and day_start set the account's own settings; None keeps the ones it has."""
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
        day_offset(now, day_start)  # an unknown day start is refused before anything is read
    files = Files(root, dry_run, sleep)
    # A terminal installed with /portable keeps its saved login in its own folder: reopened without that flag it
    # would start logged out, so it is reopened the way it was installed.
    opened = (mt5.initialize(terminal, portable=True) if portable else mt5.initialize(terminal)) if terminal \
        else mt5.initialize()
    if not opened:
        raise SafetyStop(f"MT5 initialize() failed ({mt5.last_error()}): is the terminal installed and logged in, "
                         "with its password saved?")
    try:
        r = Run(mt5, strategy, now.astimezone(timezone.utc), files, out, profile, broker_sl, day_start, clock)
        try:
            res = r.go(fetch, sleep)
            res.setdefault("profile", r.profile)  # the profile in force, stored or named
            notes = [x for x in (r.bank_note, r.stop_note or "; ".join(r.trouble())) if x]
            res["status"] = "; ".join([res["status"]] + notes)
            return res
        except AmbiguousExecution as exc:
            raise AmbiguousExecution("; ".join([str(exc)] + r.trouble())) from None
        except SafetyStop as exc:
            if exc.latch and not dry_run:
                files.write_halt({"kind": "guard", "reason": str(exc), "at": now.isoformat(), "until_day": None})
            raise SafetyStop("; ".join([str(exc)] + r.trouble()), exc.latch) from None
    finally:
        mt5.shutdown()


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
    ap = argparse.ArgumentParser(description="FTMO MT5 DEMO executor for one paper record")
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
                         "fp_funded_fast (1.20x) or fp_funded_safe (1.00x), stops -4.3%% / -9.4%%; see live/README.md")
    ap.add_argument("--broker-sl", default=None, choices=("on", "off"),
                    help="a stop loss on the broker's server on every open position, sent inside each opening order; "
                         "kept by the account once set (default: the account's own, off for a new one)")
    ap.add_argument("--day-start", default=None,
                    help="when the firm's trading day starts, for the daily stop: prague (the default), ny-close, or "
                         "a fixed offset such as utc+2; kept by the account once set")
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
    profile = profile_for(here, a.profile)
    used = profile
    try:
        r = run(_mt5, a.strategy, now, here, a.dry_run, terminal=terminal_for(here, a.terminal),
                portable=portable_for(here, a.portable), profile=profile,
                broker_sl=None if a.broker_sl is None else a.broker_sl == "on", day_start=a.day_start)
        msg, code, used = r["status"], 0, r.get("profile", profile)
    except (SafetyStop, AmbiguousExecution) as exc:
        msg, code = f"NO TRADE: {exc}", 1
    print(msg)
    if not a.dry_run:  # one line a person can check to see the bot is alive
        try:
            (here / FILES["last_run"]).write_text(f"{now:%Y-%m-%d %H:%M:%S} UTC | {a.strategy}{' ' + used if used else ''} | {msg}\n",
                                                  encoding="utf-8")
        except OSError:
            pass
    return code


if __name__ == "__main__":
    sys.exit(main())
