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

Writes are never retried. Each order's intent is saved before it is sent. An order whose outcome is unknown stops the
run; once it has had time to settle, the broker's own positions decide what happened.

Run it every 15 minutes (live/setup_ftmo_vps.bat schedules that). Every run checks the kill switches. A rebalance
happens once per paper session, inside the US session (15:00-19:30 UTC, Monday to Friday), once the record has booked
that session.

Two settings belong to an account, like its profile: a run that names one stores it, a run that does not keeps it.
--broker-sl on gives every position a stop loss held on the broker's server, set right after each fill (some firms,
CTI among them, require one within 60 seconds); the stops are placed so that all of them reached together land on
the nearer kill floor, and a position whose stop the broker will not take is closed. Off by default. --day-start says
when the account's trading day begins, which is when the daily stop's reference resets: prague (Prague midnight, the
default), ny-close (17:00 New York) or a fixed utc+H / utc-H / utc+H:MM.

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

VERSION = "ftmo-mt5-executor-1.10.1"  # 1.10.1: a stop request whose answer is lost is never sent again; the broker decides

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
DONE_RETCODES = (10009, 10010)  # done, done partially
# Broker-side stops (1.10.0, the owner, 2026-12-21): a firm that wants a visible stop loss on the broker's server on
# every trade within 60 seconds of opening it (City Traders Imperium). Off unless the account turns them on. Every
# open position's stop sits k x its own daily volatility from the price it would close at, with k chosen so that if
# every position reached its stop together the account would land on its nearer kill floor, never below it (a price
# gap can still jump a stop). A stop the broker will not take closes its position: none is kept without one.
STOP_TRIES = 3  # attempts at one position's stop in one run
STOP_RETRY_S = 1.0  # seconds between them
FILL_WAIT_S = 0.5  # a terminal can list a new position a moment after its fill: it is then looked for once more
REFRESH_RETRY_S = 3600  # a refresh that left a stop unmoved or unset (a market in its daily break, say) is redone then
MAX_STOP_DISTANCE = 0.5  # of the price: no stop is placed further away than this
NO_CHANGES, MARKET_CLOSED = 10025, 10018  # the stop is already there; the market is closed, so nothing can be done
# What the broker's positions show after a stop request whose answer was lost (EXECUTION_CONTRACT.md section 2):
# the stop asked for, no position any more, another stop, or none at all.
STOP_SEEN, STOP_GONE, STOP_OTHER, STOP_NONE = "seen", "gone", "other", "none"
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
FILES = {"state": "ftmo_state.json", "halt": "ftmo_halt.json", "journal": "ftmo_journal.jsonl",
         "log": "ftmo_demo_log.csv", "last_run": "ftmo_last_run.txt"}
LOG_COLUMNS = ["utc_time", "version", "strategy", "event", "record_session", "record_version", "balance", "equity",
               "initial_balance", "day_reference", "scale", "swap_total_usd", "commission_total_usd", "paper_equity",
               "paper_return_since_demo_start", "demo_return_since_start", "orders_sent", "orders_done", "notes",
               "weights", "orders"]


class SafetyStop(RuntimeError):
    """No order may be sent. The message says why and names the fields that were read."""

    def __init__(self, message: str, latch: bool = False):
        super().__init__(message)
        self.latch = latch  # True: the evidence contradicts demo, so a halt is written that only a person clears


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


# ---------- time ----------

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

def check_demo(mt5) -> object:
    """Both signals, read fresh each time. Returns the account record when both say demo."""
    if ALLOW_LIVE_ACCOUNT:
        raise SafetyStop("ALLOW_LIVE_ACCOUNT is True, but this build trades a DEMO account only: refused", latch=True)
    acc = mt5.account_info()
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


def read_positions(mt5) -> list:
    """Every open position, or a stop: an unreadable book is never treated as an empty one."""
    pos = mt5.positions_get()
    if pos is None:
        raise SafetyStop("the open positions could not be read (positions_get() returned nothing): no order is sent "
                         "on a guess")
    return list(pos)


def sign_of(p, mt5) -> int:
    return 1 if p.type == mt5.POSITION_TYPE_BUY else -1


def kill_status(state: dict, acc, now: datetime, daily_pct: float = DAILY_KILL_PCT,
                total_pct: float = TOTAL_KILL_PCT, start: str = "prague") -> tuple[str, str] | None:
    """FTMO-style limits, tighter than FTMO's: a daily floor 3.8% of the initial balance below the day's reference,
    and a total floor 8% below the initial balance. The reference is the highest of the day's first balance and
    equity and the previous day's last reading, rolled when the firm's day starts (Prague midnight by default)."""
    init = state["initial_balance"]
    bal, eq = float(acc.balance), float(acc.equity)
    day = trading_day(now, start)
    if (state.get("day") or {}).get("id") != day:
        prev = state.get("last_obs")
        cands = [bal, eq] + ([prev["equity"], prev["balance"]] if prev else [])
        state["day"] = {"id": day, "reference": max(cands)}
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


def _floor_step(x: float, step: float) -> float:
    return round(math.floor(x / step + 1e-9) * step, 8)


def _ceil_step(x: float, step: float) -> float:
    return round(math.ceil(x / step - 1e-9) * step, 8)


def lost_answer_note(p, has_stop: bool) -> str:
    """What the status and the log say about a position whose stop request lost its answer in this run."""
    if has_stop:
        return (f"{p.symbol} #{p.ticket}: the answer to its stop request was lost; the stop the broker shows stays until "
                "the next run reads it again")
    return (f"{p.symbol} #{p.ticket} has no stop: the answer to its stop request was lost and the broker shows none; it "
            "is never closed on a guess, and the next run reads it again")


def lots_for(usd: float, per_lot: float, info) -> float:
    """Signed lots for a signed notional, rounded toward less exposure; below the minimum is nothing."""
    step = info.volume_step if info.volume_step > 0 else info.volume_min
    lots = min(_floor_step(abs(usd) / per_lot, step), info.volume_max)
    return 0.0 if lots < info.volume_min else math.copysign(lots, usd)


def plan_symbol(asset: str, sym: str, mine: list, target: float, info, mt5) -> list[Leg]:
    """Legs that take this symbol's positions to `target` signed lots, hedging-safe: a reduction closes part of an
    existing position by its ticket, never by opening the other side. Opposite positions are closed first."""
    want, side = abs(target), (1 if target > 0 else -1 if target < 0 else 0)
    legs = []
    for p in mine:
        if side == 0 or sign_of(p, mt5) != side:
            legs.append(Leg(asset, sym, "sell" if sign_of(p, mt5) > 0 else "buy", p.volume, p.ticket, False))
    same = [p for p in mine if side != 0 and sign_of(p, mt5) == side]
    held = sum(p.volume for p in same)
    step = info.volume_step if info.volume_step > 0 else info.volume_min
    if held > want + 1e-9:
        excess = _ceil_step(held - want, step)  # rounded up: what stays open never exceeds the target
        for p in sorted(same, key=lambda q: q.ticket, reverse=True):
            if excess <= 1e-9:
                break
            v = min(p.volume, excess)
            if p.volume - v < info.volume_min - 1e-9:
                v = p.volume
            legs.append(Leg(asset, sym, "sell" if side > 0 else "buy", round(v, 8), p.ticket, False))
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
    def __init__(self, root: Path, dry: bool):
        self.root, self.dry = Path(root), dry
        self.p = {k: self.root / v for k, v in FILES.items()}

    def load_state(self) -> dict:
        f = self.p["state"]
        if not f.exists():
            return {}
        try:
            s = json.loads(f.read_text(encoding="utf-8"))
            if not isinstance(s, dict):
                raise ValueError("not an object")
            return s
        except Exception as exc:  # noqa: BLE001
            raise SafetyStop(f"{f.name} cannot be read ({exc}): the kill-switch state is unknown, so nothing is sent. "
                             "Fix or delete it on purpose (deleting resets the initial balance).") from None

    def save_state(self, s: dict) -> None:
        if self.dry:
            return
        try:
            tmp = self.p["state"].with_suffix(".tmp")
            tmp.write_text(json.dumps(s, indent=1, sort_keys=True), encoding="utf-8")
            os.replace(tmp, self.p["state"])
        except OSError as exc:
            raise SafetyStop(f"{self.p['state'].name} cannot be written ({exc}): without persistence nothing is "
                             "sent") from None

    def load_halt(self) -> dict | None:
        f = self.p["halt"]
        if not f.exists():
            return None
        try:
            h = json.loads(f.read_text(encoding="utf-8"))
            if isinstance(h, dict) and h.get("kind") in ("daily", "total", "guard", "target"):
                return h
        except Exception:  # noqa: BLE001
            pass
        return {"kind": "unreadable", "reason": f"{f.name} exists but cannot be read: treated as active"}

    def write_halt(self, h: dict) -> None:
        if not self.dry:
            self.p["halt"].write_text(json.dumps(h, indent=1, sort_keys=True), encoding="utf-8")

    def clear_halt(self) -> None:
        if not self.dry and self.p["halt"].exists():
            self.p["halt"].unlink()

    def journal(self, entry: dict) -> None:
        if self.dry:
            return
        try:
            with open(self.p["journal"], "a", encoding="utf-8") as f:
                f.write(json.dumps({"version": VERSION, **entry}, sort_keys=True) + "\n")
        except OSError as exc:
            raise SafetyStop(f"{self.p['journal'].name} cannot be written ({exc}): nothing is sent") from None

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
                 broker_sl: bool | None = None, day_start: str | None = None):
        self.mt5, self.strategy, self.now, self.f, self.out = mt5, strategy, now, files, out
        self.state: dict = {}
        self.sent = self.done = 0
        self.orders: list[dict] = []
        self.named = {"broker_sl": broker_sl, "day_start": day_start}  # None: the account keeps its own
        self.broker_sl, self.day_start = SETTINGS["broker_sl"], SETTINGS["day_start"]
        self.stop_note, self.sleep = "", _time.sleep
        self.lost: set[int] = set()  # tickets whose stop request lost its answer in this run: none is sent again
        self.use_profile(profile)

    def use_profile(self, profile: str | None) -> None:
        """The profile's size, throttle, stops and target, or the defaults without one. Sets nothing else."""
        self.profile = profile
        p = ALL_PROFILES[profile] if profile else {"mult": 1.0, "shield": SHIELD, "daily": DAILY_KILL_PCT,
                                                   "total": TOTAL_KILL_PCT, "target": None}
        self.mult, self.levels, self.daily_pct, self.total_pct = p["mult"], p["shield"], p["daily"], p["total"]
        self.target = p["target"]
        self.plock, self.ceiling = p.get("plock"), p.get("ceiling")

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
        """One order, sent once: final checks, the intent saved first, then exactly one order_send."""
        mt5 = self.mt5
        acc = check_demo(mt5)  # the fourth check point: immediately before submission
        if leg.adds:
            kill = kill_status(dict(self.state, day=self.state.get("day"), last_obs=self.state.get("last_obs")),
                               acc, self.now, self.daily_pct, self.total_pct, self.day_start) or \
                target_status(self.state, acc, self.target)
            if kill:
                raise SafetyStop(f"a kill switch is reached before submission: {kill[1]}")
            if self.f.load_halt() is not None:
                raise SafetyStop("a halt was written during this run: nothing more that adds exposure is sent")
        if any(i["id"] == ident for i in self.state.get("unresolved", [])) or ident in self.state.get("sent_ids", []):
            raise SafetyStop(f"order {ident} was already sent: a second attempt with the same identity is refused")
        tick, info = mt5.symbol_info_tick(leg.symbol), mt5.symbol_info(leg.symbol)
        if tick is None or info is None:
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
        self.state.setdefault("unresolved", []).append(intent)
        self.f.save_state(self.state)
        self.f.journal({"kind": "intent", **intent, "bid": tick.bid, "ask": tick.ask})
        t0 = _time.perf_counter()
        res = mt5.order_send(req)
        ms = round(1000 * (_time.perf_counter() - t0), 1)
        self.sent += 1
        rc = getattr(res, "retcode", None)
        if res is None or rc in AMBIGUOUS_RETCODES:
            self.f.journal({"kind": "ambiguous", "id": ident, "retcode": rc, "latency_ms": ms})
            self.orders.append({"id": ident, "symbol": leg.symbol, "side": leg.side, "lots": leg.volume,
                                "result": f"UNKNOWN ({rc})"})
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
               "slippage_bps": slip, "latency_ms": ms, "retcode": rc, "result": "done" if ok else "rejected"}
        self.orders.append(rec)
        self.f.journal({"kind": "result", **rec})
        self.f.save_state(self.state)
        return "done" if ok else f"rejected ({rc})"

    def protect(self, force: bool) -> str:
        """--broker-sl on: every open position on the account, the bot's and any other, carries a stop loss on the
        broker's server. A missing stop is set at once, and then every stop is moved to today's level, as it is with
        force (after a rebalance, and on the first run of a new trading day). Position i's stop sits d_i = k x vol_i
        of its price away from the price it would close at, vol_i being its symbol's daily volatility (VOL_DAYS
        returns), with k such that sum(value_i x d_i) is the room above the nearer kill floor: every stop reached at
        once lands the account on that floor. Without every symbol's volatility, all positions get the same d. A
        position whose stop the broker refuses STOP_TRIES times is closed, unless its market is closed. A request whose
        answer is lost is never sent again, and no other is sent for that position in this run: the broker's positions
        decide, and a position is never closed on a guess. A refresh that leaves any stop unmoved or unset is done
        again REFRESH_RETRY_S later. Returns a note for the log and the status ("" when there was nothing to do)."""
        mt5, f = self.mt5, self.f
        acc = check_demo(mt5)
        positions = read_positions(mt5)
        missing = [p for p in positions if not getattr(p, "sl", 0.0)]
        force = force or bool(missing)
        if not positions or not force:
            return ""
        init, ref = self.state["initial_balance"], self.state["day"]["reference"]
        floor = max(ref + self.daily_pct * init, init * (1.0 + self.total_pct))
        room = max(float(acc.equity) - floor, 0.0)
        held, kept, bad, closed = [], [], [], []  # kept: a stop left where it was; bad: a position left without one
        for p in positions:
            info, tick = mt5.symbol_info(p.symbol), mt5.symbol_info_tick(p.symbol)
            side = sign_of(p, mt5)
            px = (tick.bid if side > 0 else tick.ask) if tick is not None else 0.0
            tv = (getattr(info, "trade_tick_value", 0.0) or 0.0) if info is not None else 0.0
            ts = (getattr(info, "trade_tick_size", 0.0) or 0.0) if info is not None else 0.0
            if px <= 0 or tv <= 0 or ts <= 0:
                if getattr(p, "sl", 0.0):
                    kept.append(f"{p.symbol} #{p.ticket}: no price or contract value, so its stop is left as it is")
                else:
                    bad.append(f"{p.symbol} #{p.ticket} has no stop, and no price or contract value to place one")
                continue
            held.append((p, info, side, px, p.volume * px * tv / ts))
        vols = {s: symbol_vol(mt5, s) for s in sorted({h[0].symbol for h in held})}
        same = not all(vols.values())
        if same:
            vols = dict.fromkeys(vols, 1.0)  # one distance for every position
        budget = sum(value * vols[p.symbol] for p, _, _, _, value in held)
        k = room / budget if budget > 0 else 0.0
        plan = []
        for p, info, side, px, value in held:
            if p.ticket in self.lost:  # its answer was lost earlier in this run: the next run reads it again
                (kept if getattr(p, "sl", 0.0) else bad).append(lost_answer_note(p, bool(getattr(p, "sl", 0.0))))
                continue
            d = min(k * vols[p.symbol], MAX_STOP_DISTANCE)
            sl = stop_price(side, px, d, info)
            was = float(getattr(p, "sl", 0.0) or 0.0)
            if not was or abs(was - sl) >= 0.5 * info.trade_tick_size:
                plan.append((p, sl, was, d))
        plan.sort(key=lambda x: bool(x[2]))  # a position without a stop first: its 60 seconds run from its fill
        f.journal({"kind": "stops", "room": round(room, 2), "floor": round(floor, 2), "k": k, "same_distance": same,
                   "vols": vols})
        where = ", ".join(f"{p.symbol} {100 * min(k * vols[p.symbol], MAX_STOP_DISTANCE):.1f}%"
                          for p, _, _, _, _ in held)
        if f.dry:
            self.out("\n".join([f"DRY RUN broker stops: room {room:,.2f} above the floor {floor:,.2f}"] +
                               [f"  {p.symbol} #{p.ticket}: stop {was or 'none'} -> {sl}" for p, sl, was, _ in plan] +
                               [f"  {x}" for x in bad + kept]))
            return f"broker stops (dry run): {where}"
        for p, sl, was, _ in plan:
            rc = self.set_stop(p, sl, was)
            if rc in DONE_RETCODES or rc in (NO_CHANGES, STOP_SEEN, STOP_GONE):
                continue
            if rc in (STOP_OTHER, STOP_NONE):
                self.lost.add(p.ticket)
                (kept if rc == STOP_OTHER else bad).append(lost_answer_note(p, rc == STOP_OTHER))
            elif was:
                kept.append(f"{p.symbol} #{p.ticket}: the stop was not moved (retcode {rc}), so the earlier one stays")
            elif rc == MARKET_CLOSED:
                bad.append(f"{p.symbol} #{p.ticket} has no stop and its market is closed")
            else:
                n = self.state.get("stop_close", 0) + 1
                self.state["stop_close"] = n
                f.save_state(self.state)
                r = self.send(Leg(p.symbol, p.symbol, "sell" if sign_of(p, mt5) > 0 else "buy", p.volume, p.ticket,
                                  False), f"S{n}:{p.ticket}")
                if r == "done":
                    closed.append(f"{p.symbol} #{p.ticket} took no stop (retcode {rc}), so it was closed")
                else:
                    bad.append(f"{p.symbol} #{p.ticket} took no stop (retcode {rc}) and could not be closed ({r})")
        complete = not (kept or bad or closed)
        self.state["stops_day"] = self.state["day"]["id"] if complete else None
        if complete:
            self.state.pop("stops_retry", None)
        else:  # a market in its daily break or closed for the weekend reopens; a closed position frees its share
            self.state["stops_retry"] = (self.now + timedelta(seconds=REFRESH_RETRY_S)).isoformat()
        f.save_state(self.state)
        after = read_positions(mt5)
        have = sum(1 for p in after if getattr(p, "sl", 0.0))
        self.stop_note = "; ".join(
            ([f"UNPROTECTED: {'; '.join(bad)}"] if bad else []) +
            ([f"NO STOP, CLOSED: {'; '.join(closed)}"] if closed else []) +
            [f"broker stops on {have} of {len(after)} positions" +
             (f" ({where} from the price; all together land on the floor {floor:,.2f})" if held else "")] + kept)
        return self.stop_note

    def set_stop(self, p, sl: float, was: float):
        """One position's stop, by its ticket, demo checked before each request. A request the broker refuses is tried
        up to STOP_TRIES times; a closed market is not tried again. A request whose answer is lost (no reply, or a
        retcode in AMBIGUOUS_RETCODES) is never sent again: what the broker's positions show is returned instead."""
        mt5 = self.mt5
        req = {"action": mt5.TRADE_ACTION_SLTP, "symbol": p.symbol, "position": p.ticket, "sl": sl,
               "tp": float(getattr(p, "tp", 0.0) or 0.0)}
        rc = None
        for k in range(STOP_TRIES):
            check_demo(mt5)
            rc = getattr(mt5.order_send(req), "retcode", None)
            self.f.journal({"kind": "stop", "ticket": p.ticket, "symbol": p.symbol, "sl": sl, "was": was,
                            "retcode": rc, "try": k + 1})
            if rc is None or rc in AMBIGUOUS_RETCODES:
                return self.stop_after_lost_answer(p, sl, rc)
            if rc in DONE_RETCODES or rc in (NO_CHANGES, MARKET_CLOSED):
                break
            if k + 1 < STOP_TRIES:
                self.sleep(STOP_RETRY_S)
        return rc

    def stop_after_lost_answer(self, p, sl: float, rc) -> str:
        """The answer to a stop request was lost: the broker's own positions say what happened, and the request is
        never sent again. Its stop there: STOP_SEEN. The position gone: STOP_GONE. Another stop: STOP_OTHER. None:
        STOP_NONE."""
        info = self.mt5.symbol_info(p.symbol)
        step = (getattr(info, "trade_tick_size", 0.0) or 0.0) if info is not None else 0.0
        now = next((q for q in read_positions(self.mt5) if q.ticket == p.ticket), None)
        has = float(getattr(now, "sl", 0.0) or 0.0) if now is not None else 0.0
        if now is None:
            seen = STOP_GONE
        elif has and abs(has - sl) <= max(0.5 * step, 1e-9):
            seen = STOP_SEEN
        else:
            seen = STOP_OTHER if has else STOP_NONE
        self.f.journal({"kind": "stop_unknown", "ticket": p.ticket, "symbol": p.symbol, "sl": sl, "retcode": rc,
                        "found": seen, "sl_now": has if now is not None else None,
                        "note": "a stop request whose answer was lost is never sent again; the broker's positions decide"})
        return seen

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

    def flatten(self, reason: str, event: str = "KILL") -> None:
        """The kill switch: close every open position on the account by its ticket. Closing only ever reduces."""
        n = self.state.get("kill_attempt", 0) + 1
        self.state["kill_attempt"] = n
        for p in read_positions(self.mt5):
            leg = Leg(p.symbol, p.symbol, "sell" if sign_of(p, self.mt5) > 0 else "buy", p.volume, p.ticket, False)
            r = self.send(leg, f"K{n}:{p.ticket}")
            self.out(f"{event} close {p.symbol} {p.volume}: {r}")
        self.f.log(self.row(event, notes=reason))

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
        mt5, f, now = self.mt5, self.f, self.now
        self.sleep = sleep
        acc = check_demo(mt5)  # after connecting
        self.state = f.load_state()
        halt = f.load_halt()
        if halt and halt["kind"] in ("guard", "unreadable"):
            raise SafetyStop(f"halted: {halt.get('reason')}. Nothing is sent until a person deletes "
                             f"{FILES['halt']} on purpose.")
        positions = read_positions(mt5)
        if "initial_balance" not in self.state:
            if positions:
                raise SafetyStop("first run, but the account already has open positions: the initial balance cannot "
                                 "be read from it. Start on a fresh demo account.")
            self.state.update(initial_balance=float(acc.balance), strategy=self.strategy, version=VERSION,
                              started=now.isoformat())
            f.journal({"kind": "start", "initial_balance": float(acc.balance), "strategy": self.strategy,
                       "server": acc.server})
        settled = self.reconcile()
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
        f.save_state(self.state)
        if halt and halt["kind"] == "daily" and halt.get("until_day") != trading_day(now, self.day_start):
            f.clear_halt()
            f.journal({"kind": "halt_expired", "halt": halt})
            halt = None
        if kill and (halt is None or (kill[0] == "total" and halt["kind"] != "total")):
            h = {"kind": kill[0], "reason": kill[1], "at": now.isoformat(),
                 "until_day": trading_day(now, self.day_start) if kill[0] == "daily" else None}
            reached = kill[0] == "target"
            if f.dry:
                return {"status": f"DRY RUN: the {'target lock' if reached else kill[0] + ' kill switch'} would fire: "
                                  f"{kill[1]}"}
            f.write_halt(h)
            f.journal({"kind": "target" if reached else "kill", **h})
            self.flatten(kill[1], "TARGET" if reached else "KILL")
            return {"status": f"TARGET REACHED: {kill[1]}" if reached else f"KILL ({kill[0]}): {kill[1]}"}
        if halt:
            if not f.dry and read_positions(mt5):
                self.flatten(f"still halted ({halt['kind']}): closing what is left")
            return {"status": f"halted ({halt['kind']}): {halt.get('reason')}"}
        if self.broker_sl:  # every run, inside the window or not, before anything that may wait or refuse
            retry = self.state.get("stops_retry")
            due = self.state.get("stops_day") != self.state["day"]["id"] and \
                (retry is None or now >= datetime.fromisoformat(retry))
            note = self.protect(force=due)
            if note and not f.dry:
                f.log(self.row("STOPS", notes=note))
        if not settled:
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

    def rebalance(self, rec: dict, window: bool) -> dict:
        mt5, f = self.mt5, self.f
        acc = check_demo(mt5)  # the third check point: before orders are built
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
        mine = [p for p in read_positions(mt5) if p.magic == MAGIC_NUMBER]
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
        for sym in sorted(set(found.values()) | {p.symbol for p in mine}):
            asset = sym_asset.get(sym, sym)
            info, tick = mt5.symbol_info(sym), ticks.get(sym)
            held = [p for p in mine if p.symbol == sym]
            per_lot = notional_per_lot(info, tick) if info is not None else None
            if info is None or per_lot is None:
                notes.append(f"{sym}: contract value unknown (trade_tick_value / trade_tick_size): left alone")
                continue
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
        f.save_state(self.state)
        skip_symbol = set()
        try:
            for k, leg in enumerate(legs_all):
                if leg.symbol in skip_symbol:
                    continue
                r = self.send(leg, f"F1:{stamp}:{leg.asset[:6]}:{attempt}.{k}")
                self.out(f"{leg.side} {leg.volume} {leg.symbol}: {r}")
                if r != "done":
                    skip_symbol.add(leg.symbol)  # a failed close is never followed by an opening on that symbol
                elif leg.adds and self.broker_sl:  # its stop within seconds of the fill, before the next order
                    if not self.protect(force=False):  # not listed yet: a terminal can list a fill a moment late
                        self.sleep(FILL_WAIT_S)
                        self.protect(force=False)
            if self.broker_sl:
                notes.append(self.protect(force=True) or "broker stops: no position")
        except AmbiguousExecution as exc:
            f.log(self.row("AMBIGUOUS", rec, scale, notes="; ".join(notes + [str(exc)])))
            raise
        except SafetyStop as exc:
            f.log(self.row("STOPPED", rec, scale, notes="; ".join(notes + [str(exc)])))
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
        broker_sl: bool | None = None, day_start: str | None = None) -> dict:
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
    files = Files(root, dry_run)
    # A terminal installed with /portable keeps its saved login in its own folder: reopened without that flag it
    # would start logged out, so it is reopened the way it was installed.
    opened = (mt5.initialize(terminal, portable=True) if portable else mt5.initialize(terminal)) if terminal \
        else mt5.initialize()
    if not opened:
        raise SafetyStop(f"MT5 initialize() failed ({mt5.last_error()}): is the terminal installed and logged in, "
                         "with its password saved?")
    try:
        r = Run(mt5, strategy, now.astimezone(timezone.utc), files, out, profile, broker_sl, day_start)
        try:
            res = r.go(fetch, sleep)
            res.setdefault("profile", r.profile)  # the profile in force, stored or named
            if r.stop_note:
                res["status"] = f"{res['status']}; {r.stop_note}"
            return res
        except SafetyStop as exc:
            if exc.latch and not dry_run:
                files.write_halt({"kind": "guard", "reason": str(exc), "at": now.isoformat(), "until_day": None})
            raise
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
                         "fp_phase2_balanced (1.30x), fp_funded_fast (1.20x) or fp_funded_safe (1.00x), stops -4.3%% / "
                         "-9.4%%; see live/README.md")
    ap.add_argument("--broker-sl", default=None, choices=("on", "off"),
                    help="a stop loss on the broker's server on every open position, set within seconds of each "
                         "fill; kept by the account once set (default: the account's own, off for a new one)")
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
