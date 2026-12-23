"""Starts the strategies' two paper books again as soon as their prices have arrived. Every 10 minutes, task VPS_Signal_Watch.

    python signal_watch.py            look, start the books when it is time, write signal_watch_status.txt
    python signal_watch.py --look     look and say what it would do; nothing is changed
    python signal_watch.py --start    start the books now, whatever the prices say (a test)

Why: the bots trade on book.json of two branches. GitHub writes each book from Yahoo's daily table in three slots a day, which
start up to seven hours late, and the table itself often gets the newest session hours late (2026-12-23: it was still empty at
15:40 UTC). A session that arrives after those runs was traded that day only if somebody started the books by hand.

How: when the books lack the newest finished session and Yahoo now has it for every market they need, one empty commit goes to the
branch signal-kick. Its only workflow starts the books' own workflows on main, unchanged. The same happens at noon UTC on a weekday
when GitHub has not written a book since the last weekday ended (after a holiday, say): the bots take such a book for stale.

It looks at prices only to see that they are there. It computes no signal, fills no gap, writes to no book and touches no account:
a gap filled by hand would be worse than waiting, because the next ordinary run would take the book a session back and every bot
trades again on a book whose session is not the one it executed last.
"""
import argparse
import json
import os
import subprocess
import sys
import time
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

HOME = Path(r"C:\Users\Administrator")
STATUS = HOME / "signal_watch_status.txt"  # one line: when, and what it found; read by check_all.py
MEMORY = HOME / "ClaudeBot" / "signal_watch.json"
LOG = HOME / "ClaudeBot" / "signal_watch.log"  # one line each time the finding changes; read by daily_report.py
CLONE = HOME / "signal_kick_repo"  # a clone that holds the branch signal-kick only
BRANCH = "signal-kick"
BOOK = "https://raw.githubusercontent.com/rimurukingdemon313/autonomous-bot-trader/{}/book.json"  # as the bots read it
BOOKS = ("aegis-book-data", "hydra-v2-book-data")
CHART = "https://query1.finance.yahoo.com/v8/finance/chart/{}?period1={}&period2={}&interval=1d&events=div%2Csplit"  # as the books ask
MARKETS = ("QQQ", "SPY", "IWM", "GLD", "SLV", "USO", "TLT", "BTC-USD")  # a book holds a session once all of these have it
AGAIN = timedelta(minutes=15)  # between two starts for one session: a run takes 2 minutes, GitHub's copy up to 5 more
STARTS = 6  # for one session; then it is a fault
NOON = 12  # UTC: from then on, books that GitHub has not renewed for this day are started; the bots trade from 15:00
TRIES = 3  # looks in a row that may fail, or show an older book, before it is called a fault


def get(url: str):
    for k in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=20) as r:
                return json.loads(r.read())
        except Exception:  # noqa: BLE001 - asked again, then reported
            if k == 2:
                raise
            time.sleep(3)


def read_books() -> dict:
    """{branch: (the last session it holds, the day it was written)}"""
    return {b: tuple(date.fromisoformat(book[k]) for k in ("last", "today")) for b in BOOKS for book in [get(BOOK.format(b))]}


def table(symbol: str, now: datetime) -> dict:
    """{day: whether Yahoo's daily row of that day has a close}, by the exchange's own date, for the days that are over in UTC."""
    res = get(CHART.format(symbol, int((now - timedelta(days=12)).timestamp()), int(now.timestamp())))["chart"]["result"][0]
    zone = ZoneInfo(res["meta"].get("exchangeTimezoneName") or "America/New_York")
    closes, out = res["indicators"]["quote"][0].get("close") or [], {}
    for i, t in enumerate(res.get("timestamp") or []):
        day = datetime.fromtimestamp(t, timezone.utc).astimezone(zone).date()
        if day < now.date():
            c = closes[i] if i < len(closes) else None
            out[day] = out.get(day, False) or (isinstance(c, (int, float)) and c > 0)
    return out


def weekday_before(d: date) -> date:
    d -= timedelta(days=1)
    while d.weekday() >= 5:
        d -= timedelta(days=1)
    return d


def decide(now: datetime, books: dict, prices, memory: dict) -> tuple:
    """(state, what to say, the day to start the books for or None). `prices(symbol)` is table(); memory is only read."""
    held, written, due = min(b[0] for b in books.values()), min(b[1] for b in books.values()), weekday_before(now.date())
    if held >= due:
        return "OK", f"both books hold {due}", None
    first = prices(MARKETS[0])
    new = sorted(d for d, there in first.items() if there and held < d <= due)
    if not new:
        if now.weekday() < 5 and now.hour >= NOON and written <= due:
            return begin(now, now.date(), f"GitHub has not written the books since {written}", f"were not written on {now.date()}", memory)
        why = "is still empty" if due in first else "is not there (a holiday, or not yet)"
        return "WAITING", f"the books hold {held}; Yahoo's daily row for {due} {why}", None
    tables = {m: first if m == MARKETS[0] else prices(m) for m in MARKETS}
    full = [d for d in new if all(t.get(d) for t in tables.values())]
    if not full:
        lack = ", ".join(m for m, t in tables.items() if not t.get(new[-1]))
        return "WAITING", f"the books hold {held}; Yahoo has no close yet for {new[-1]} of {lack}", None
    return begin(now, full[-1], f"the prices of {full[-1]} have arrived", f"still hold {held}", memory)


def begin(now: datetime, day: date, why: str, still: str, memory: dict) -> tuple:
    """Start the books for `day`, unless they were started just now or too often already."""
    starts = [datetime.fromisoformat(x) for x in memory.get("starts", {}).get(day.isoformat(), [])]
    if starts and now - starts[-1] < AGAIN:
        return "STARTED", f"the books are being written for {day}", None
    if len(starts) >= STARTS:
        return "FAILED", f"the books were started {len(starts)} times for {day} and {still}", None
    return "START", f"{why}; the books are started", day


def git(*a) -> str:
    r = subprocess.run(["git", "-C", str(CLONE), *a], capture_output=True, timeout=90, check=False,
                       env={**os.environ, "GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "never"},  # it fails, it never waits for a person
                       creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    if r.returncode:
        raise RuntimeError(f"git {a[0]}: {(r.stderr.decode('utf-8', 'replace').strip().splitlines() or ['no answer'])[-1][:160]}")
    return r.stdout.decode("utf-8", "replace")


def start_books(why: str) -> None:
    git("fetch", "-q", "origin", f"+refs/heads/{BRANCH}:refs/remotes/origin/{BRANCH}")
    git("reset", "-q", "--hard", f"origin/{BRANCH}")  # this clone holds nothing of its own
    git("-c", "user.name=Claude", "-c", "user.email=noreply@anthropic.com", "commit", "-q", "--allow-empty", "-m", f"Start the books: {why}")
    git("push", "-q", "origin", f"HEAD:refs/heads/{BRANCH}")


def look(now: datetime, memory: dict, books=read_books, prices=None, start=start_books) -> str:
    """One look. Changes `memory`; returns the line to write down."""
    try:
        held = books()
        seen = memory.setdefault("seen", {})
        back = [f"{b} went from {seen[b]} back to {d}" for b, (d, _) in held.items() if d.isoformat() < seen.get(b, "")]
        memory["back"] = memory.get("back", 0) + 1 if back else 0  # GitHub's copies can differ for some minutes
        seen.update({b: max(d.isoformat(), seen.get(b, "")) for b, (d, _) in held.items()})
        state, text, day = decide(now, held, prices or (lambda m: table(m, now)), memory)
        if day:
            start(text.split(";")[0])
            old = memory.get("starts", {})
            memory["starts"] = {k: old[k] for k in sorted(old)[-5:]}
            memory["starts"].setdefault(day.isoformat(), []).append(now.isoformat(timespec="seconds"))
        elif memory["back"] >= TRIES and state == "WAITING":  # its prices are gone too: nothing to start it for
            state, text = "BACK", f"{'; '.join(back)}: the bots trade the older signal again"
        memory["failed"] = 0
    except Exception as exc:  # noqa: BLE001 - the next look tries again; a fault only when it lasts
        memory["failed"] = memory.get("failed", 0) + 1
        state, text = "PROBLEM" if memory["failed"] >= TRIES else "RETRY", f"{type(exc).__name__}: {str(exc)[:200]}"
    return f"{state}: {text}"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--look", action="store_true")
    ap.add_argument("--start", action="store_true")
    a = ap.parse_args(argv)
    now = datetime.now(timezone.utc)
    if a.start:
        start_books("a test")
        print("started")
        return 0
    try:
        memory = json.loads(MEMORY.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        memory = {}
    if a.look:
        print(look(now, memory, start=lambda why: None))
        return 0
    line = look(now, memory)
    if line != memory.get("line"):
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(f"{now:%Y-%m-%dT%H:%M:%S}Z {line}\n")
    memory["line"] = line
    MEMORY.write_text(json.dumps(memory, indent=1), encoding="utf-8")
    STATUS.write_text(f"{now:%Y-%m-%dT%H:%M:%S}Z {line}\n", encoding="utf-8")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
