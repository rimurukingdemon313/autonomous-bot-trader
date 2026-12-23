"""Tests of signal_watch.py with pretend books, prices and pushes. No network, no git, no file outside this process.

    python test_signal_watch.py
"""
import unittest
from datetime import date, datetime, timedelta, timezone

import signal_watch as w

A, H = w.BOOKS
WED = datetime(2026, 12, 23, 15, 44, tzinfo=timezone.utc)  # the day this was written for: Tuesday's row was empty
MON, TUE = date(2026, 12, 21), date(2026, 12, 22)


class Pretend:
    """Books that hold `last`, and a table with the given days of each market: True a close, False an empty row, absent no row."""

    def __init__(self, last, days, other=None, written=None, **markets):
        self.last, self.days, self.markets, self.asked, self.started = {A: last, H: other or last}, days, markets, [], []
        self.now, self.written = WED, written  # the day GitHub last wrote the books; None: today

    def books(self):
        if isinstance(self.last[A], Exception):
            raise self.last[A]
        return {b: (d, self.written or self.now.date()) for b, d in self.last.items()}

    def prices(self, m):
        self.asked.append(m)
        return self.markets.get(m.replace("-", "_"), self.days)

    def look(self, now=WED, memory=None):
        self.now, self.memory = now, {} if memory is None else memory
        return w.look(now, self.memory, self.books, self.prices, self.started.append)


class Look(unittest.TestCase):
    def test_books_that_hold_the_newest_session_ask_yahoo_nothing(self):
        p = Pretend(TUE, {})
        self.assertEqual(p.look(), "OK: both books hold 2026-12-22")
        self.assertEqual((p.asked, p.started), ([], []))

    def test_an_empty_row_is_waited_for_with_one_request(self):
        p = Pretend(MON, {MON: True, TUE: False})
        self.assertTrue(p.look().startswith("WAITING: the books hold 2026-12-21; Yahoo's daily row for 2026-12-22 is still empty"))
        self.assertEqual((p.asked, p.started), (["QQQ"], []))

    def test_the_books_are_started_once_every_market_has_its_close(self):
        p = Pretend(MON, {MON: True, TUE: True})
        self.assertTrue(p.look().startswith("START: the prices of 2026-12-22 have arrived"))
        self.assertEqual(sorted(p.asked), sorted(w.MARKETS))
        self.assertEqual(p.started, ["the prices of 2026-12-22 have arrived"])
        self.assertEqual(p.memory["starts"], {"2026-12-22": [WED.isoformat(timespec="seconds")]})

    def test_of_two_new_sessions_the_newest_counts_and_the_running_day_never(self):
        p = Pretend(date(2026, 12, 18), {date(2026, 12, 18): True, MON: True, TUE: True})
        p.look()
        self.assertEqual((p.started, list(p.memory["starts"])), (["the prices of 2026-12-22 have arrived"], ["2026-12-22"]))
        p = Pretend(MON, {MON: True, TUE: False, WED.date(): True})
        self.assertTrue(p.look().startswith("WAITING"))
        self.assertEqual(p.started, [])

    def test_one_market_without_its_close_holds_the_start_back(self):
        for m in w.MARKETS[1:]:
            for lacking in ({MON: True, TUE: False}, {MON: True}):
                p = Pretend(MON, {MON: True, TUE: True}, **{m.replace("-", "_"): lacking})
                self.assertIn(f"no close yet for 2026-12-22 of {m}", p.look())
                self.assertEqual(p.started, [])

    def test_a_book_that_is_behind_the_other_starts_both(self):
        p = Pretend(TUE, {MON: True, TUE: True}, other=MON)
        self.assertTrue(p.look().startswith("START"))
        self.assertEqual(len(p.started), 1)

    def test_a_started_session_is_given_time_then_started_again_then_a_fault(self):
        p, memory, now, said = Pretend(MON, {MON: True, TUE: True}), {}, WED, []
        for _ in range(12):
            said.append(p.look(now, memory).split(":")[0])
            now += timedelta(minutes=10)
        self.assertEqual(said, ["START", "STARTED"] * 6)
        self.assertEqual(p.look(now, memory), "FAILED: the books were started 6 times for 2026-12-22 and still hold 2026-12-21")
        self.assertEqual(len(p.started), 6)

    def test_a_push_that_fails_is_no_start_and_is_tried_again(self):
        p, memory = Pretend(MON, {MON: True, TUE: True}), {}

        def fails(why):
            raise RuntimeError("git push: rejected")
        self.assertEqual(w.look(WED, memory, p.books, p.prices, fails), "RETRY: RuntimeError: git push: rejected")
        self.assertNotIn("starts", memory)
        self.assertTrue(p.look(WED + timedelta(minutes=10), memory).startswith("START"))

    def test_a_fault_is_called_one_only_when_it_lasts(self):
        p, memory = Pretend(OSError("no route"), {}), {}
        self.assertEqual([p.look(WED, memory).split(":")[0] for _ in range(4)], ["RETRY", "RETRY", "PROBLEM", "PROBLEM"])
        p.last = {A: TUE, H: TUE}
        self.assertTrue(p.look(WED, memory).startswith("OK"))
        self.assertEqual(memory["failed"], 0)

    def test_a_weekend_and_a_monday_look_for_friday(self):
        fri, thu = date(2026, 12, 18), date(2026, 12, 17)
        for day in (19, 20, 21):
            p = Pretend(thu, {thu: True, fri: True})
            self.assertIn("2026-12-18", p.look(datetime(2026, 12, day, 9, 4, tzinfo=timezone.utc)))
            self.assertEqual(len(p.started), 1)

    def test_a_holiday_starts_nothing(self):
        p = Pretend(date(2026, 12, 24), {date(2026, 12, 24): True})  # Friday 25 December: no session
        self.assertIn("2026-12-25 is not there (a holiday, or not yet)", p.look(datetime(2026, 12, 28, 15, 4, tzinfo=timezone.utc)))
        self.assertEqual(p.started, [])

    def test_books_github_did_not_write_are_started_at_noon(self):
        thu, fri = date(2026, 12, 24), date(2026, 12, 25)  # Friday: no session; the bots want a book written after it
        days, mon = {thu: True}, lambda h: datetime(2026, 12, 28, h, 4, tzinfo=timezone.utc)
        self.assertTrue(Pretend(thu, days, written=fri).look(mon(11)).startswith("WAITING"))
        p = Pretend(thu, days, written=fri)
        self.assertEqual(p.look(mon(12)), "START: GitHub has not written the books since 2026-12-25; the books are started")
        self.assertEqual((p.started, list(p.memory["starts"])), (["GitHub has not written the books since 2026-12-25"], ["2026-12-28"]))
        self.assertTrue(p.look(mon(12) + timedelta(minutes=10), p.memory).startswith("STARTED"))
        p.written = date(2026, 12, 28)
        self.assertTrue(p.look(mon(12) + timedelta(minutes=20), p.memory).startswith("WAITING"))
        one = {A: (thu, fri), H: (thu, date(2026, 12, 28))}  # one of the two was written, the other was not
        self.assertEqual(w.decide(mon(13), one, lambda m: days, {})[0], "START")
        for day, h in ((26, 13), (27, 13)):  # nobody trades at the weekend
            self.assertTrue(Pretend(thu, days, written=thu).look(datetime(2026, 12, day, h, 4, tzinfo=timezone.utc)).startswith("WAITING"))

    def test_the_real_books_are_read_as_last_session_and_day_written(self):
        real, w.get = w.get, lambda url: {"last": "2026-12-21", "today": "2026-12-23"}
        try:
            self.assertEqual(w.read_books(), {A: (MON, WED.date()), H: (MON, WED.date())})
        finally:
            w.get = real

    def test_a_session_after_a_lost_one_is_started_too(self):
        wed = date(2026, 12, 23)  # Tuesday never comes, Wednesday does: the books go on with Wednesday
        p = Pretend(MON, {MON: True, TUE: False, wed: True})
        self.assertTrue(p.look(datetime(2026, 12, 24, 10, 4, tzinfo=timezone.utc)).startswith("START: the prices of 2026-12-23"))

    def test_a_book_that_steps_back_is_named_when_it_lasts(self):
        p, memory = Pretend(TUE, {MON: True, TUE: False}), {}
        p.look(WED, memory)
        p.last = {A: MON, H: TUE}
        said = [p.look(WED, memory) for _ in range(3)]
        self.assertEqual([s.split(":")[0] for s in said], ["WAITING", "WAITING", "BACK"])
        self.assertIn("aegis-book-data went from 2026-12-22 back to 2026-12-21", said[-1])
        p.last = {A: TUE, H: TUE}
        self.assertTrue(p.look(WED, memory).startswith("OK"))

    def test_a_book_that_steps_back_is_started_when_the_prices_are_there(self):
        p, memory = Pretend(TUE, {MON: True, TUE: True}), {"back": 5}
        p.look(WED, memory)
        p.last, memory["back"] = {A: MON, H: TUE}, 5
        self.assertTrue(p.look(WED, memory).startswith("START"))
        self.assertEqual(len(p.started), 1)

    def test_only_the_newest_starts_are_kept(self):
        memory = {"starts": {f"2026-12-{d:02}": ["2026-12-01T00:00:00+00:00"] for d in range(1, 12)}}
        Pretend(MON, {MON: True, TUE: True}).look(WED, memory)
        self.assertEqual(sorted(memory["starts"])[-1], "2026-12-22")
        self.assertEqual(len(memory["starts"]), 6)


class Table(unittest.TestCase):
    def answer(self, zone, rows):
        return {"chart": {"result": [{"meta": {"exchangeTimezoneName": zone}, "timestamp": [int(t.timestamp()) for t, _ in rows],
                                      "indicators": {"quote": [{"close": [c for _, c in rows]}]}}]}}

    def test_days_are_the_exchanges_own_and_today_is_left_out(self):
        at = lambda d, h: datetime(2026, 12, d, h, 30, tzinfo=timezone.utc)  # noqa: E731
        real, w.get = w.get, lambda url: self.answer("America/New_York", [(at(21, 14), 677.9), (at(22, 14), None), (at(23, 14), 671.2)])
        try:
            self.assertEqual(w.table("QQQ", WED), {MON: True, TUE: False})
            w.get = lambda url: self.answer("America/New_York", [(at(22, 14), None), (at(22, 20), 669.19), (at(21, 14), 0.0)])
            self.assertEqual(w.table("QQQ", WED), {MON: False, TUE: True})  # an empty row and a full one for one day
            w.get = lambda url: self.answer("America/New_York", [(at(22, 3), 677.9), (at(22, 14), 669.19), (at(22, 20), None)])
            self.assertEqual(w.table("QQQ", WED), {MON: True, TUE: True})  # 03:30 UTC is still Monday in New York
        finally:
            w.get = real


if __name__ == "__main__":
    unittest.main()
