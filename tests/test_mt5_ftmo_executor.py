"""live/mt5_ftmo_executor.py against an in-memory MT5 demo account (tests/mt5_kit.py). Every scenario fixes a weight,
a balance, the prices and the clock, so the orders that must or must not follow are known before the run."""

from __future__ import annotations

import ast
import csv
import hashlib
import json
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace as NS

import pytest

from live import mt5_ftmo_executor as ex
from tests.mt5_kit import EXNESS, PASS, FakeMT5, book

ROOT = Path(__file__).resolve().parents[1]
FRI = datetime(2026, 12, 11, 15, 30, tzinfo=timezone.utc)  # Friday; the AEGIS record has booked Thursday 12-10
MON = datetime(2026, 12, 14, 15, 30, tzinfo=timezone.utc)


def go(mt5, root, now=FRI, B=None, strategy="AEGIS_SAFE", dry=False, printed=None, profile=None):
    B = book() if B is None else B
    urls = []

    def fetch(url):
        urls.append(url)
        return json.dumps(B).encode()

    r = ex.run(mt5, strategy, now, root, dry_run=dry, fetch=fetch, sleep=lambda s: None,
               out=(printed.append if printed is not None else (lambda s: None)), profile=profile)
    return r


def started(root, initial=100_000.0, strategy="AEGIS_SAFE", **extra):
    """The state file of an account the bot already runs on."""
    (Path(root) / ex.FILES["state"]).write_text(json.dumps({"initial_balance": initial, "strategy": strategy,
                                                            "version": ex.VERSION, **extra}))


def rows(root):
    f = Path(root) / ex.FILES["log"]
    return list(csv.DictReader(open(f, encoding="utf-8"))) if f.exists() else []


# ---------- the normal day ----------

def test_a_fresh_session_is_traded_once_with_the_records_weights(tmp_path):
    mt5 = FakeMT5()
    r = go(mt5, tmp_path)
    # $100,000 x +0.0208 = $2,080 of US2000 at $2,300 a lot -> 0.90; $100,000 x -0.203 = -$20,300 of oil at $6,000 a lot
    assert mt5.net("US2000.cash") == 0.90 and mt5.net("USOIL.cash") == -3.38
    assert {s["symbol"] for s in mt5.sent} == {"US2000.cash", "USOIL.cash"}
    assert all(s["magic"] == ex.MAGIC_NUMBER for s in mt5.sent)
    assert any("TLT +0.1153 not traded" in n for n in r["notes"])  # no stand-in: US10Y.cash is on the account
    n = len(mt5.sent)
    assert "already executed" in go(mt5, tmp_path, now=FRI + timedelta(minutes=15))["status"]
    assert len(mt5.sent) == n


def test_the_record_is_read_from_its_own_data_branch(tmp_path):
    seen = []
    mt5 = FakeMT5()
    ex.run(mt5, "HYDRA_V2_PRO", FRI, tmp_path,
           fetch=lambda u: seen.append(u) or json.dumps(book(rule="HYDRA-V2-PRO", version="hydra-v2-book-1.0.0")).encode(),
           sleep=lambda s: None, out=lambda s: None)
    assert seen == [f"{ex.REPO_RAW}/hydra-v2-book-data/book.json"]
    assert mt5.net("USOIL.cash") == -3.38


def test_monday_trades_the_session_the_record_booked_on_saturday(tmp_path):
    mt5 = FakeMT5()
    go(mt5, tmp_path, now=MON, B=book(last="2026-12-11", today="2026-12-12"))
    assert mt5.net("USOIL.cash") == -3.38


@pytest.mark.parametrize("B", [book(last="2026-12-09", today="2026-12-10"),  # ran before Thursday ended
                               book(waiting=["2026-12-10"]),                   # Thursday waits for bitcoin's bar
                               book(last="2026-12-10", today="2026-12-11")])   # on Monday, Friday is not booked
def test_a_stale_record_holds_positions(tmp_path, B):
    mt5 = FakeMT5()
    now = MON if B["today"] == "2026-12-11" and not B["waiting"] else FRI
    r = go(mt5, tmp_path, now=now, B=B)
    assert mt5.sent == [] and "not fresh" in r["status"]


def test_the_window_is_15_00_to_19_30_utc_on_weekdays(tmp_path):
    at = lambda h, m, d=11: datetime(2026, 12, d, h, m, tzinfo=timezone.utc)  # noqa: E731
    assert [ex.in_window(at(14, 59)), ex.in_window(at(15, 0)), ex.in_window(at(19, 29)), ex.in_window(at(19, 30)),
            ex.in_window(at(16, 0, 12))] == [False, True, True, False, False]
    mt5 = FakeMT5()
    assert "outside" in go(mt5, tmp_path, now=at(12, 0))["status"] and mt5.sent == []


# ---------- demo only ----------

@pytest.mark.parametrize("server,mode,field,latched", [
    ("FTMO-Server2", 0, "account_info().server", True),
    ("FTMO-Demo", 2, "account_info().trade_mode", True),
    ("FTMO-Demo-Live", 0, "account_info().server", True),
    ("", 0, "account_info().server", False),
    ("FTMO-Demo", None, "account_info().trade_mode", False),
    ("Exness-MT5Real8", 0, "account_info().server", True),
    ("Exness-MT5Trial7", 2, "account_info().trade_mode", True),
])
def test_both_demo_signals_must_agree(tmp_path, server, mode, field, latched):
    mt5 = FakeMT5(server=server, mode=mode)
    with pytest.raises(ex.SafetyStop) as e:
        go(mt5, tmp_path)
    assert field in str(e.value) and mt5.sent == []
    halt = tmp_path / ex.FILES["halt"]
    assert halt.exists() == latched
    if latched:
        assert json.loads(halt.read_text())["kind"] == "guard"
        mt5.acc.server, mt5.acc.trade_mode = "FTMO-Demo", 0  # even once it looks right, a person must clear it
        with pytest.raises(ex.SafetyStop, match="halted"):
            go(mt5, tmp_path)
        assert mt5.sent == []


def test_an_account_that_turns_live_mid_run_gets_no_further_order(tmp_path):
    mt5 = FakeMT5()

    def hook(m, req):
        res = m.fill(req)
        m.acc.trade_mode = m.ACCOUNT_TRADE_MODE_REAL
        return res

    mt5.hook = hook
    with pytest.raises(ex.SafetyStop, match="trade_mode"):
        go(mt5, tmp_path)
    assert len(mt5.sent) == 1


def test_allow_live_account_set_true_is_refused(tmp_path, monkeypatch):
    monkeypatch.setattr(ex, "ALLOW_LIVE_ACCOUNT", True)
    mt5 = FakeMT5()
    with pytest.raises(ex.SafetyStop, match="DEMO account only"):
        go(mt5, tmp_path)
    assert mt5.sent == []


def test_an_unknown_strategy_is_refused_not_replaced(tmp_path):
    mt5 = FakeMT5()
    with pytest.raises(ex.SafetyStop, match="unknown strategy"):
        go(mt5, tmp_path, strategy="AEGIS")
    assert mt5.sent == [] and not mt5.inited


def test_one_account_follows_one_strategy(tmp_path):
    started(tmp_path, strategy="HYDRA_V2_SAFE")
    mt5 = FakeMT5()
    with pytest.raises(ex.SafetyStop, match="one account follows one strategy"):
        go(mt5, tmp_path)
    assert mt5.sent == []
    mt5.hold("USOIL.cash", -3.0)
    mt5.acc.equity = 96_000.0  # a mismatched strategy name never switches the kill switches off
    assert go(mt5, tmp_path, now=FRI + timedelta(minutes=15))["status"].startswith("KILL (daily)")
    assert mt5.positions == []


def test_an_exness_trial_server_is_demo_and_its_m_symbols_are_traded(tmp_path):
    mt5 = FakeMT5(server="Exness-MT5Trial7", symbols=EXNESS)
    r = go(mt5, tmp_path)
    assert {s["symbol"] for s in mt5.sent} == {"USOILm"} and mt5.net("USOILm") == -3.38
    assert any("IWM +0.0208 not traded" in n for n in r["notes"]) and any("TLT +0.1153" in n for n in r["notes"])


def test_a_symbol_the_account_may_not_trade_is_passed_over_for_the_next_name(tmp_path):
    mt5 = FakeMT5(symbols={"XAUUSD": (2600.0, 0.01, 1.0), "XAUUSDm": (2600.0, 0.001, 0.1)})
    mt5.syms["XAUUSD"].trade_mode = mt5.SYMBOL_TRADE_MODE_DISABLED
    go(mt5, tmp_path, B=book(weights={"GLD": 0.26}))  # $26,000 at $260,000 a lot: 0.10
    assert [s["symbol"] for s in mt5.sent] == ["XAUUSDm"] and mt5.net("XAUUSDm") == 0.10


def test_a_portable_terminal_is_reopened_in_portable_mode(tmp_path):
    d = ex.account_dir(tmp_path, "demo2")
    (d / "terminal.txt").write_text("C:\\MT5_ACCOUNT2\\terminal64.exe\nportable\n")
    assert ex.terminal_for(d, None) == "C:\\MT5_ACCOUNT2\\terminal64.exe" and ex.portable_for(d, False)
    mt5 = FakeMT5()
    ex.run(mt5, "AEGIS_SAFE", FRI, d, dry_run=True, fetch=lambda u: json.dumps(book()).encode(), sleep=lambda s: None,
           out=lambda s: None, terminal=ex.terminal_for(d, None), portable=ex.portable_for(d, False))
    assert (mt5.path, mt5.portable) == ("C:\\MT5_ACCOUNT2\\terminal64.exe", True)
    (d / "terminal.txt").write_text("C:\\MT5_ACCOUNT2\\terminal64.exe\n")
    assert not ex.portable_for(d, False) and ex.portable_for(d, True)


def test_the_terminal_path_goes_to_initialize(tmp_path):
    mt5 = FakeMT5()
    ex.run(mt5, "AEGIS_SAFE", FRI, tmp_path, dry_run=True, fetch=lambda u: json.dumps(book()).encode(),
           sleep=lambda s: None, out=lambda s: None, terminal=r"C:\MT5 EXNESS\terminal64.exe")
    assert mt5.path == r"C:\MT5 EXNESS\terminal64.exe"


def sovereign_book(weights, waiting=(), last="2026-12-10", today="2026-12-11"):
    """The SOVEREIGN record's book.json: its waiting list is named bitcoin_waiting, and its settings' names have spaces."""
    return {"version": "sovereign-v2-book-1.1.0", "label": "PAPER RECORD · MEASURED · NEVER TRADED · NOT REAL MONEY",
            "last": last, "today": today, "bitcoin_waiting": list(waiting),
            "rules": {"SOVEREIGN-TITAN-MAX (funded)": {"next_weights": weights, "equity": 215000.0}}}


def test_the_sovereign_records_settings_are_followed_from_their_own_branch(tmp_path):
    seen = []
    mt5 = FakeMT5()
    ex.run(mt5, "TITAN_MAX_FUNDED", FRI, tmp_path,
           fetch=lambda u: seen.append(u) or json.dumps(sovereign_book({"USO": -0.30, "IBIT": -0.25})).encode(),
           sleep=lambda s: None, out=lambda s: None)
    assert seen == [f"{ex.REPO_RAW}/sovereign-v2-book-data/book.json"]
    # $100,000 x -0.30 at $6,000 a lot -> 5.00; $100,000 x -0.25 at $90,000 a lot -> 0.27 (rounded toward less)
    assert mt5.net("USOIL.cash") == -5.0 and mt5.net("BTCUSD") == -0.27


def test_bitcoin_waiting_in_the_sovereign_record_holds_positions(tmp_path):
    mt5 = FakeMT5()
    r = ex.run(mt5, "TITAN_MAX_FUNDED", FRI, tmp_path,
               fetch=lambda u: json.dumps(sovereign_book({"USO": -0.3}, waiting=["2026-12-10"])).encode(),
               sleep=lambda s: None, out=lambda s: None)
    assert mt5.sent == [] and "not fresh" in r["status"]


def test_each_account_keeps_its_own_folder_and_terminal(tmp_path):
    assert ex.account_dir(tmp_path, None) == tmp_path
    d = ex.account_dir(tmp_path, "demo2")
    assert d == tmp_path / "accounts" / "demo2" and d.is_dir()
    for bad in ("../evil", "a/b", "", "x" * 40, "..", "demo 2"):
        with pytest.raises(ex.SafetyStop, match="refused"):
            ex.account_dir(tmp_path, bad)
    assert ex.terminal_for(d, None) is None
    (d / "terminal.txt").write_text("\n  C:\\MT5 two\\terminal64.exe  \n")
    assert ex.terminal_for(d, None) == "C:\\MT5 two\\terminal64.exe"
    assert ex.terminal_for(d, "D:\\given.exe") == "D:\\given.exe"


# ---------- never act on a guess ----------

def test_unreadable_positions_send_nothing(tmp_path):
    mt5 = FakeMT5()
    mt5.positions_fail = True
    with pytest.raises(ex.SafetyStop, match="positions_get"):
        go(mt5, tmp_path)
    assert mt5.sent == []


def test_an_unreadable_account_sends_nothing_and_latches_nothing(tmp_path):
    mt5 = FakeMT5()
    mt5.account_fail = True
    with pytest.raises(ex.SafetyStop, match="absence of evidence"):
        go(mt5, tmp_path)
    assert mt5.sent == [] and not (tmp_path / ex.FILES["halt"]).exists()


def test_a_corrupt_state_file_sends_nothing(tmp_path):
    (tmp_path / ex.FILES["state"]).write_text("{")
    mt5 = FakeMT5()
    with pytest.raises(ex.SafetyStop, match="kill-switch state is unknown"):
        go(mt5, tmp_path)
    assert mt5.sent == []


def test_an_unreadable_halt_file_counts_as_active(tmp_path):
    started(tmp_path)
    (tmp_path / ex.FILES["halt"]).write_text("garbage")
    mt5 = FakeMT5()
    with pytest.raises(ex.SafetyStop, match="treated as active"):
        go(mt5, tmp_path)
    assert mt5.sent == []


def test_a_first_run_on_an_account_with_positions_is_refused(tmp_path):
    mt5 = FakeMT5()
    mt5.hold("USOIL.cash", 1.0, magic=0)
    with pytest.raises(ex.SafetyStop, match="fresh demo account"):
        go(mt5, tmp_path)
    assert mt5.sent == []


def test_unknown_contract_value_leaves_the_symbol_alone(tmp_path):
    mt5 = FakeMT5()
    mt5.syms["USOIL.cash"].trade_tick_value = 0.0
    r = go(mt5, tmp_path)
    assert mt5.net("USOIL.cash") == 0 and mt5.net("US2000.cash") == 0.90
    assert any("contract value unknown" in n for n in r["notes"])


@pytest.mark.parametrize("B,match", [
    (book(version="hydra-v2-book-1.0.0"), "not the aegis-book-"),
    (book(label="SOMETHING ELSE"), "PAPER RECORD"),
    (book(weights={"USO": -1.5}), "outside"),
    (book(weights={"USO": float("nan")}), "outside"),
    (book(rule="SOVEREIGN-AEGIS-PRO"), "no next_weights"),
    (dict(book(), last="yesterday"), "not a date"),
])
def test_the_record_must_be_the_one_expected(tmp_path, B, match):
    mt5 = FakeMT5()
    with pytest.raises(ex.SafetyStop, match=match):
        go(mt5, tmp_path, B=B)
    assert mt5.sent == []


def test_persistence_failure_sends_nothing(tmp_path):
    (tmp_path / ex.FILES["state"]).mkdir()
    mt5 = FakeMT5()
    with pytest.raises(ex.SafetyStop):
        go(mt5, tmp_path)
    assert mt5.sent == []


# ---------- the kill switches ----------

def test_the_daily_kill_fires_3_8_percent_of_the_initial_below_the_days_reference(tmp_path):
    mt5 = FakeMT5()
    manual = mt5.hold("BTCUSD", 0.05, magic=0)  # someone's own trade: the kill closes it too
    started(tmp_path)
    go(mt5, tmp_path)
    assert mt5.positions
    mt5.acc.equity = 96_201.0  # the reference is $100,000: the floor is $96,200
    go(mt5, tmp_path, now=FRI + timedelta(minutes=15))
    assert not (tmp_path / ex.FILES["halt"]).exists()
    mt5.acc.equity = 96_200.0
    r = go(mt5, tmp_path, now=FRI + timedelta(minutes=30))
    assert r["status"].startswith("KILL (daily)") and mt5.positions == []
    assert any(s.get("position") == manual for s in mt5.sent)
    halt = json.loads((tmp_path / ex.FILES["halt"]).read_text())
    assert halt["kind"] == "daily" and halt["until_day"] == "2026-12-11"
    kills = len([x for x in rows(tmp_path) if x["event"] == "KILL"])
    n = len(mt5.sent)
    mt5.acc.balance = 96_200.0  # the closes realised the loss
    r = go(mt5, tmp_path, now=FRI + timedelta(minutes=45))  # same Prague day: held, nothing sent, nothing re-logged
    assert "halted (daily)" in r["status"] and len(mt5.sent) == n
    assert len([x for x in rows(tmp_path) if x["event"] == "KILL"]) == kills
    r = go(mt5, tmp_path, now=datetime(2026, 12, 11, 23, 15, tzinfo=timezone.utc))  # 00:15 in Prague: a new day
    assert not (tmp_path / ex.FILES["halt"]).exists() and "outside" in r["status"]  # the new floor is $92,400


def test_a_once_a_day_run_still_catches_a_drop(tmp_path):
    # The handoff reset its day start at every run, so a bot run once a day measured each day from its own equity
    # and its daily stop could never fire. Here the previous day's last reading carries into the new day.
    mt5 = FakeMT5()
    go(mt5, tmp_path)
    mt5.acc.equity = 95_700.0  # Monday: 4.3% below Friday, with no run in between
    r = go(mt5, tmp_path, now=MON)
    assert r["status"].startswith("KILL (daily)") and mt5.positions == []


def test_the_total_stop_latches_until_a_person_clears_it(tmp_path):
    mt5 = FakeMT5()
    go(mt5, tmp_path)
    mt5.acc.equity = 92_000.0  # 8% below the initial $100,000
    assert go(mt5, tmp_path, now=FRI + timedelta(minutes=15))["status"].startswith("KILL (total)")
    assert mt5.positions == []
    mt5.acc.balance = 92_000.0  # the closes realised the loss
    go(mt5, tmp_path, now=FRI + timedelta(minutes=30))
    mt5.acc.equity = mt5.acc.balance = 93_000.0  # back above the floor: the stop still holds
    n = len(mt5.sent)
    r = go(mt5, tmp_path, now=MON, B=book(last="2026-12-11", today="2026-12-12"))
    assert "halted (total)" in r["status"] and len(mt5.sent) == n
    (tmp_path / ex.FILES["halt"]).unlink()  # the person's decision
    go(mt5, tmp_path, now=MON + timedelta(minutes=15), B=book(last="2026-12-11", today="2026-12-12"))
    assert len(mt5.sent) > n


@pytest.mark.parametrize("utc,day", [
    (datetime(2026, 12, 11, 22, 59), "2026-12-11"), (datetime(2026, 12, 11, 23, 0), "2026-12-12"),
    (datetime(2026, 7, 1, 21, 59), "2026-07-01"), (datetime(2026, 7, 1, 22, 0), "2026-07-02"),
])
def test_the_day_rolls_at_prague_midnight(utc, day):
    assert ex.prague_day(utc.replace(tzinfo=timezone.utc)) == day


def test_prague_summer_time_follows_the_eu_rule():
    at = lambda *a: datetime(*a, tzinfo=timezone.utc)  # noqa: E731
    assert [ex.prague_offset(at(2026, 3, 29, 0, 59)), ex.prague_offset(at(2026, 3, 29, 1, 0)),
            ex.prague_offset(at(2026, 10, 25, 0, 59)), ex.prague_offset(at(2026, 10, 25, 1, 0))] == \
        [timedelta(hours=1), timedelta(hours=2), timedelta(hours=2), timedelta(hours=1)]


def test_the_shield_only_scales_down(tmp_path):
    assert [ex.shield_scale(e, 100_000) for e in (120_000, 95_001, 95_000, 92_501, 92_500)] == [1.0, 1.0, 0.5, 0.5,
                                                                                                 0.25]
    started(tmp_path, day={"id": "2026-12-11", "reference": 95_000.0})
    mt5 = FakeMT5()
    mt5.acc.equity = 94_900.0  # -5.1% from the start: half size; the day's floor ($91,200) is not reached
    r = go(mt5, tmp_path)
    assert r["status"].startswith("rebalanced")
    assert mt5.net("USOIL.cash") == -1.6  # $94,900 x -0.203 x 0.5 = -$9,632.35 at $6,000 a lot -> 1.60


# ---------- orders ----------

def test_a_reduction_closes_part_of_the_position_by_ticket(tmp_path):
    started(tmp_path)
    mt5 = FakeMT5()
    t = mt5.hold("USOIL.cash", 5.0)
    go(mt5, tmp_path, B=book(weights={"USO": 0.18}))  # $18,000 at $6,000 a lot: 3 lots
    assert mt5.sent == [dict(mt5.sent[0], position=t, volume=2.0, type=mt5.ORDER_TYPE_SELL)]
    assert [(p.ticket, p.volume, p.type) for p in mt5.positions] == [(t, 3.0, 0)]


def test_a_flip_closes_first_then_opens(tmp_path):
    started(tmp_path)
    mt5 = FakeMT5()
    t = mt5.hold("USOIL.cash", 2.0)
    go(mt5, tmp_path, B=book(weights={"USO": -0.18}))
    assert [(s.get("position"), s["volume"], s["type"]) for s in mt5.sent] == [(t, 2.0, 1), (None, 3.0, 1)]
    assert mt5.net("USOIL.cash") == -3.0


def test_a_market_without_a_weight_is_closed_and_other_trades_are_left_alone(tmp_path):
    started(tmp_path)
    mt5 = FakeMT5()
    mine = mt5.hold("BTCUSD", 0.10)
    theirs = mt5.hold("BTCUSD", 0.20, magic=0)
    go(mt5, tmp_path)
    assert any(s.get("position") == mine for s in mt5.sent)
    assert not any(s.get("position") == theirs for s in mt5.sent)
    assert mt5.net("BTCUSD") == 0 and mt5.net("BTCUSD", magic=0) == 0.20


def test_an_order_with_no_known_outcome_is_never_resent(tmp_path):
    mt5 = FakeMT5()

    def hook(m, req):  # the first order fills at the broker, but its answer is lost
        if len(m.sent) == 1:
            m.fill(req)
            return None
        return PASS

    mt5.hook = hook
    with pytest.raises(ex.AmbiguousExecution):
        go(mt5, tmp_path)
    assert len(mt5.sent) == 1 and mt5.net("US2000.cash") == 0.90
    assert "settle" in go(mt5, tmp_path, now=FRI + timedelta(minutes=5))["status"] and len(mt5.sent) == 1
    go(mt5, tmp_path, now=FRI + timedelta(minutes=11))
    assert mt5.net("US2000.cash") == 0.90  # the broker's position decided: no second buy
    assert mt5.net("USOIL.cash") == -3.38
    journal = [json.loads(x) for x in (tmp_path / ex.FILES["journal"]).read_text().splitlines()]
    assert [j["kind"] for j in journal if j["kind"] in ("ambiguous", "reconciled")] == ["ambiguous", "reconciled"]


def test_the_intent_is_saved_before_the_order_is_sent(tmp_path):
    mt5 = FakeMT5()
    seen = []

    def hook(m, req):
        state = json.loads((tmp_path / ex.FILES["state"]).read_text())
        seen.append([i["id"] for i in state["unresolved"]])
        return PASS

    mt5.hook = hook
    go(mt5, tmp_path)
    assert [len(s) for s in seen] == [1, 1] and seen[0][0].startswith("F1:20261210:")


def test_a_definite_rejection_is_not_retried_in_the_session(tmp_path):
    mt5 = FakeMT5()
    mt5.hook = lambda m, req: NS(retcode=10019, price=0.0, volume=0.0) if req["symbol"] == "USOIL.cash" else PASS
    go(mt5, tmp_path)
    n = len(mt5.sent)
    assert "already executed" in go(mt5, tmp_path, now=FRI + timedelta(minutes=15))["status"]
    assert len(mt5.sent) == n and mt5.net("USOIL.cash") == 0


def test_a_closed_market_is_tried_again_later_in_the_window(tmp_path):
    mt5 = FakeMT5()
    mt5.ticks["USOIL.cash"].time = mt5.t - 1000  # no tick for 16 minutes while the rest of the board ticks
    r = go(mt5, tmp_path)
    assert mt5.net("USOIL.cash") == 0 and mt5.net("US2000.cash") == 0.90 and not r["complete"]
    mt5.ticks["USOIL.cash"].time = mt5.t
    go(mt5, tmp_path, now=FRI + timedelta(minutes=15))
    assert mt5.net("USOIL.cash") == -3.38 and mt5.net("US2000.cash") == 0.90


def test_a_wide_spread_blocks_new_exposure_but_not_closing(tmp_path):
    started(tmp_path)
    mt5 = FakeMT5()
    mt5.add("USOIL.cash", 60.0, 0.01, 1.0, spread_bps=100.0)
    mine = mt5.hold("BTCUSD", 0.10)
    r = go(mt5, tmp_path)
    assert any(s.get("position") == mine for s in mt5.sent) and mt5.net("USOIL.cash") == 0
    assert any("spread" in n for n in r["notes"])


def test_lots_round_toward_less_exposure():
    info = NS(volume_min=0.01, volume_step=0.01, volume_max=1000.0)
    assert [ex.lots_for(2080, 2300, info), ex.lots_for(-20300, 6000, info), ex.lots_for(10, 2300, info)] == \
        [0.90, -3.38, 0.0]
    p = NS(ticket=1, type=0, volume=2.0)
    legs = ex.plan_symbol("USO", "USOIL.cash", [p], 0.766, info, FakeMT5())
    assert [(leg.volume, leg.position) for leg in legs] == [(1.24, 1)]  # 0.76 stays: never above the target


def test_a_dry_run_sends_and_writes_nothing(tmp_path):
    mt5 = FakeMT5()
    printed = []
    r = go(mt5, tmp_path, now=datetime(2026, 12, 12, 9, 0, tzinfo=timezone.utc), dry=True, printed=printed)
    assert mt5.sent == [] and list(tmp_path.iterdir()) == []
    assert {(leg["symbol"], leg["side"], leg["volume"]) for leg in r["legs"]} == {("US2000.cash", "buy", 0.90),
                                                                                  ("USOIL.cash", "sell", 3.38)}
    assert "DRY RUN" in printed[0]


def test_the_log_carries_spread_fill_swap_and_the_paper_record(tmp_path):
    mt5 = FakeMT5()
    mt5.deals.append(NS(magic=ex.MAGIC_NUMBER, swap=-12.5, commission=-3.0, fee=0.0, comment="earlier"))
    mt5.deals.append(NS(magic=0, swap=-99.0, commission=-99.0, fee=0.0, comment="someone else's"))
    go(mt5, tmp_path)
    (row,) = rows(tmp_path)
    assert row["event"] == "REBALANCE" and row["record_session"] == "2026-12-10" and row["version"] == ex.VERSION
    assert float(row["swap_total_usd"]) == -12.5 and float(row["commission_total_usd"]) == -3.0
    assert float(row["paper_equity"]) == 200000.0
    orders = json.loads(row["orders"])
    assert {o["symbol"] for o in orders} == {"US2000.cash", "USOIL.cash"}
    assert all(o["spread_bps"] == 2.0 and o["fill"] and o["result"] == "done" for o in orders)


# ---------- the files that go to the VPS ----------

def test_the_handoff_is_stored_as_received():
    f = ROOT / "research/external/ftmo-mt5/FTMO_MT5_VPS_BOT_HANDOFF.md"
    assert hashlib.sha256(f.read_bytes()).hexdigest() == \
        "b531b2cdad2597cae1fd5730807ac564dbd97efde27fd1213c1083f24768f7e9"


def test_the_setup_script_schedules_every_15_minutes_and_dry_runs_first():
    raw = (ROOT / "live/setup_ftmo_vps.bat").read_bytes()
    assert raw.count(b"\n") == raw.count(b"\r\n")  # Windows line endings, whatever git does
    text = raw.decode("ascii")
    assert "/SC MINUTE /MO 15" in text and "--dry-run" in text and "MetaTrader5" in text
    assert "--account %ACCOUNT%" in text and "accounts\\%ACCOUNT%\\terminal.txt" in text
    assert 'if /i "%PORTABLE%"=="portable"' in text
    assert "/ST 22:15" not in text  # Task Scheduler reads local time, and 22:15 UTC falls in the futures' break


def test_the_executor_needs_nothing_but_the_standard_library_and_metatrader5():
    tree = ast.parse((ROOT / "live/mt5_ftmo_executor.py").read_text())
    mods = {n.names[0].name.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.Import)}
    mods |= {n.module.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module}
    assert mods - set(sys.stdlib_module_names) == {"MetaTrader5"}


# ---------- the AEGIS_SAFE profiles (1.4.0) ----------

def test_phase1_sizes_at_1_6x_and_never_trades_tlt_or_iwm(tmp_path):
    mt5 = FakeMT5()
    r = go(mt5, tmp_path, profile="phase1")
    # $100,000 x -0.203 x 1.60 = -$32,480 of oil at $6,000 a lot -> 5.41; IWM and TLT are zero, not moved elsewhere
    assert mt5.net("USOIL.cash") == -5.41 and mt5.net("US2000.cash") == 0
    assert {s["symbol"] for s in mt5.sent} == {"USOIL.cash"}
    assert not any("TLT" in n for n in r["notes"])
    assert rows(tmp_path)[-1]["strategy"] == "AEGIS_SAFE (phase1)"
    assert json.loads((tmp_path / ex.FILES["state"]).read_text())["profile"] == "phase1"


def test_phase2_and_funded_multipliers(tmp_path):
    for profile, lots in (("phase2", -4.56), ("funded", -2.70)):  # 1.35x and 0.80x of -$20,300 at $6,000 a lot
        mt5, root = FakeMT5(), tmp_path / profile
        root.mkdir()
        go(mt5, root, profile=profile)
        assert mt5.net("USOIL.cash") == lots and mt5.net("US2000.cash") == 0


def test_the_profile_throttles_only_scale_down():
    p1, fu = ex.PROFILES["phase1"]["shield"], ex.PROFILES["funded"]["shield"]
    assert ex.PROFILES["phase2"]["shield"] == p1
    assert [ex.shield_scale(e, 100_000, p1) for e in (110_000, 97_501, 97_500, 95_801, 95_800, 94_201, 94_200,
                                                      80_000)] == [1.0, 1.0, 0.70, 0.70, 0.45, 0.45, 0.20, 0.20]
    assert [ex.shield_scale(e, 100_000, fu) for e in (96_001, 96_000, 94_501, 94_500, 92_501, 92_500)] == \
        [1.0, 0.75, 0.75, 0.5, 0.5, 0.25]


def test_phase1_throttle_is_applied_to_the_orders(tmp_path):
    started(tmp_path, day={"id": "2026-12-11", "reference": 95_000.0})
    mt5 = FakeMT5()
    mt5.acc.equity = 94_900.0  # -5.1%: TightGuard's 0.45x; the day's floor ($91,600) is not reached
    go(mt5, tmp_path, profile="phase1")
    assert mt5.net("USOIL.cash") == -2.31  # $94,900 x -0.203 x 1.60 x 0.45 = -$13,871 at $6,000 a lot -> 2.31


def test_the_profile_daily_stop_is_3_4_percent(tmp_path):
    mt5 = FakeMT5()
    go(mt5, tmp_path, profile="phase1")
    mt5.acc.equity = 96_601.0  # the reference is $100,000: the floor is $96,600
    assert not go(mt5, tmp_path, now=FRI + timedelta(minutes=15), profile="phase1")["status"].startswith("KILL")
    mt5.acc.equity = 96_600.0
    r = go(mt5, tmp_path, now=FRI + timedelta(minutes=30), profile="phase1")
    assert r["status"].startswith("KILL (daily)") and mt5.positions == []


def test_the_profile_total_stop_is_7_5_percent(tmp_path):
    started(tmp_path, day={"id": "2026-12-11", "reference": 92_600.0})  # the day's floor is $89,200
    mt5 = FakeMT5()
    mt5.acc.equity = 92_501.0
    assert not go(mt5, tmp_path, profile="funded")["status"].startswith("KILL")
    mt5.acc.equity = 92_500.0
    r = go(mt5, tmp_path, now=FRI + timedelta(minutes=15), profile="funded")
    assert r["status"].startswith("KILL (total)")
    assert json.loads((tmp_path / ex.FILES["halt"]).read_text())["kind"] == "total"


def test_a_profile_is_refused_for_other_strategies_and_unknown_names(tmp_path):
    with pytest.raises(ex.SafetyStop, match="refused with HYDRA_V2_SAFE: it is defined for AEGIS_SAFE only"):
        go(FakeMT5(), tmp_path, strategy="HYDRA_V2_SAFE", profile="phase1")
    with pytest.raises(ex.SafetyStop, match="unknown profile"):
        go(FakeMT5(), tmp_path, profile="phase3")


def test_the_profiles_never_raise_risk_from_account_state():
    for p in ex.PROFILES.values():
        assert all(lv < 0 and 0 < sc < 1 for lv, sc in p["shield"])
        assert p["daily"] == -0.034 and p["total"] == -0.075


def test_profile_txt_sets_one_accounts_profile_and_no_other(tmp_path):
    a2 = ex.account_dir(tmp_path, "account2")
    (a2 / "profile.txt").write_text("phase1\n")
    assert ex.profile_for(a2, None) == "phase1"
    assert ex.profile_for(tmp_path, None) is None  # the first account's folder has no profile
    assert ex.profile_for(ex.account_dir(tmp_path, "demo3"), None) is None
    assert ex.profile_for(a2, "funded") == "funded"  # the command line wins
    (a2 / "profile.txt").write_text("phase9")
    with pytest.raises(ex.SafetyStop, match="unknown profile"):
        go(FakeMT5(), a2, profile=ex.profile_for(a2, None))


# ---------- the challenge target lock (1.5.0) ----------

def test_phase1_locks_its_target_closes_everything_and_stays_stopped(tmp_path):
    mt5 = FakeMT5()
    go(mt5, tmp_path, profile="phase1")
    manual = mt5.hold("BTCUSD", 0.05, magic=0)  # someone's own trade is closed too: the account must be flat
    assert mt5.positions
    mt5.acc.equity = 108_199.0  # the lock is at $100,000 x (1 + 8% + 0.2%) = $108,200
    assert not go(mt5, tmp_path, now=FRI + timedelta(minutes=15), profile="phase1")["status"].startswith("TARGET")
    mt5.acc.equity = 108_200.0
    r = go(mt5, tmp_path, now=FRI + timedelta(minutes=30), profile="phase1")
    assert r["status"].startswith("TARGET REACHED") and mt5.positions == []
    assert any(s.get("position") == manual for s in mt5.sent)
    halt = json.loads((tmp_path / ex.FILES["halt"]).read_text())
    assert halt["kind"] == "target" and halt["until_day"] is None  # never expires by itself
    assert rows(tmp_path)[-1]["event"] == "TARGET"
    n = len(mt5.sent)
    mt5.acc.balance = 108_150.0
    mt5.acc.equity = 108_150.0  # the next days: still stopped, nothing sent, a new record session changes nothing
    r = go(mt5, tmp_path, now=MON, B=book(last="2026-12-11", today="2026-12-14"), profile="phase1")
    assert "halted (target)" in r["status"] and len(mt5.sent) == n


def test_phase2_locks_at_5_percent_and_funded_never_locks(tmp_path):
    for profile, eq, locked in (("phase2", 105_199.0, False), ("phase2", 105_200.0, True), ("funded", 125_000.0, False)):
        root = tmp_path / f"{profile}{eq:.0f}"
        root.mkdir()
        started(root)
        mt5 = FakeMT5()
        mt5.acc.equity = eq
        r = go(mt5, root, profile=profile)
        assert r["status"].startswith("TARGET REACHED") is locked, (profile, eq, r["status"])


def test_without_a_profile_there_is_no_target(tmp_path):
    started(tmp_path)
    mt5 = FakeMT5()
    mt5.acc.equity = 130_000.0
    assert go(mt5, tmp_path)["status"].startswith("rebalanced")


def test_a_dry_run_only_reports_the_target_lock(tmp_path):
    started(tmp_path)
    mt5 = FakeMT5()
    mt5.hold("USOIL.cash", 1.0)
    mt5.acc.equity = 110_000.0
    r = go(mt5, tmp_path, profile="phase1", dry=True)
    assert r["status"].startswith("DRY RUN: the target lock would fire") and mt5.sent == []
    assert not (tmp_path / ex.FILES["halt"]).exists()


def test_a_loss_kill_wins_over_the_target_and_nothing_is_added_past_it():
    st = {"initial_balance": 100_000.0}
    assert ex.target_status(st, NS(equity=108_200.0), 0.08)[0] == "target"
    assert ex.target_status(st, NS(equity=108_199.0), 0.08) is None
    assert ex.target_status(st, NS(equity=999_999.0), None) is None
    assert all(p["target"] in (0.08, 0.05, None) for p in ex.PROFILES.values())
    assert ex.PROFILES["funded"]["target"] is None


# ---------- from the VPS session's aegis-profiles branch (merged in 1.6.0), adapted to this implementation ----------

BTC_OIL = {"IBIT": -0.10, "USO": -0.16, "TLT": 0.24, "IWM": 0.02}


def prof(mt5, root, profile, now=FRI, strategy="AEGIS_SAFE", dry=False, weights=None):
    B = book(weights=BTC_OIL if weights is None else weights)
    return ex.run(mt5, strategy, now, root, dry_run=dry, fetch=lambda u: json.dumps(B).encode(),
                  sleep=lambda s: None, out=lambda s: None, profile=profile)


def test_the_profiles_are_the_owners_numbers():
    P = ex.PROFILES
    assert {k: v["mult"] for k, v in P.items()} == {"phase1": 1.60, "phase2": 1.35, "funded": 0.80}
    assert all((v["daily"], v["total"]) == (-0.034, -0.075) for v in P.values())
    assert {k: v["target"] for k, v in P.items()} == {"phase1": 0.08, "phase2": 0.05, "funded": None}
    assert ex.PROFILE_ZEROED == ("TLT", "IWM")
    for name in ("phase1", "phase2"):
        assert [ex.shield_scale(e, 100_000.0, P[name]["shield"]) for e in (
            97_501, 97_500, 95_801, 95_800, 94_201, 94_200, 92_501)] == [1.0, 0.70, 0.70, 0.45, 0.45, 0.20, 0.20]
    assert [ex.shield_scale(e, 100_000.0, P["funded"]["shield"]) for e in (
        96_001, 96_000, 94_501, 94_500, 92_501, 92_500)] == [1.0, 0.75, 0.75, 0.50, 0.50, 0.25]


@pytest.mark.parametrize("profile,oil,btc", [("phase1", -4.26, -0.17), ("phase2", -3.60, -0.15),
                                             ("funded", -2.13, -0.08), (None, -2.66, -0.11)])
def test_a_profile_multiplies_the_records_weights(tmp_path, profile, oil, btc):
    mt5 = FakeMT5()
    prof(mt5, tmp_path, profile)  # phase1: $100,000 x 0.16 x 1.60 = $25,600 of oil at $6,000 a lot -> 4.26
    assert mt5.net("USOIL.cash") == oil and mt5.net("BTCUSD") == btc
    assert (mt5.net("US2000.cash") == 0) is (profile is not None)  # IWM is zero under a profile only


@pytest.mark.parametrize("equity,oil", [(97_500.0, -2.91), (95_000.0, -1.82), (94_200.0, -0.80)])
def test_the_phase1_shield_scales_the_multiplied_weights_down(tmp_path, equity, oil):
    started(tmp_path, day={"id": "2026-12-11", "reference": equity})
    mt5 = FakeMT5(balance=equity)
    prof(mt5, tmp_path, "phase1")  # $97,500 x 0.16 x 1.60 x 0.70 = $17,472 -> 2.91 lots
    assert mt5.net("USOIL.cash") == oil


@pytest.mark.parametrize("profile", ["phase1", "phase2", "funded"])
def test_a_profiles_daily_stop_is_3_4_percent(tmp_path, profile):
    started(tmp_path, day={"id": "2026-12-11", "reference": 100_000.0}, executed_session="2026-12-10")
    mt5 = FakeMT5()
    mt5.hold("USOIL.cash", -1.0)
    mt5.acc.equity = 96_601.0
    assert "already executed" in prof(mt5, tmp_path, profile)["status"]
    mt5.acc.equity = 96_600.0  # the open loss counts: the balance is still 100,000
    assert "KILL (daily)" in prof(mt5, tmp_path, profile)["status"] and not mt5.positions


def test_a_profiles_total_stop_is_7_5_percent_and_latches(tmp_path):
    started(tmp_path, day={"id": "2026-12-11", "reference": 93_000.0}, executed_session="2026-12-10")
    mt5 = FakeMT5(balance=93_000.0)
    mt5.hold("USOIL.cash", -1.0)
    mt5.acc.equity = 92_501.0
    assert "already executed" in prof(mt5, tmp_path, "phase1")["status"]
    mt5.acc.equity = 92_500.0
    assert "KILL (total)" in prof(mt5, tmp_path, "phase1")["status"] and not mt5.positions
    mt5.acc.equity = mt5.acc.balance = 99_000.0
    assert "halted (total)" in prof(mt5, tmp_path, "phase1", now=MON)["status"]


def test_a_profiles_stop_is_checked_again_before_an_order_that_adds(tmp_path):
    started(tmp_path, day={"id": "2026-12-11", "reference": 100_000.0})
    mt5 = FakeMT5()

    def drop(m, req):
        m.acc.equity = 96_500.0  # beyond the profile's -3.4%, short of the default -3.8%
        return PASS
    mt5.hook = drop
    with pytest.raises(ex.SafetyStop, match="kill switch is reached before submission"):
        prof(mt5, tmp_path, "phase1")
    assert len(mt5.sent) == 1


def test_a_run_that_does_not_name_the_profile_keeps_it(tmp_path):
    started(tmp_path, profile="phase1", day={"id": "2026-12-11", "reference": 100_000.0},
            executed_session="2026-12-10")
    mt5 = FakeMT5()
    mt5.acc.equity = 96_600.0  # phase1's -3.4%; the default -3.8% would not fire here
    r = prof(mt5, tmp_path, None)
    assert "KILL (daily)" in r["status"] and r["profile"] == "phase1"
    assert json.loads((tmp_path / ex.FILES["state"]).read_text())["profile"] == "phase1"


def test_a_profile_is_taken_on_a_running_account_and_the_change_is_journaled(tmp_path):
    started(tmp_path, executed_session="2026-12-10")
    prof(FakeMT5(), tmp_path, "phase1")
    prof(FakeMT5(), tmp_path, "phase2", now=FRI + timedelta(minutes=15))
    prof(FakeMT5(), tmp_path, None, now=FRI + timedelta(minutes=30))  # kept: no third entry
    state = json.loads((tmp_path / ex.FILES["state"]).read_text())
    lines = [json.loads(x) for x in (tmp_path / ex.FILES["journal"]).read_text().splitlines()]
    assert state["profile"] == "phase2" and state["initial_balance"] == 100_000.0
    assert [(x["from"], x["to"]) for x in lines if x["kind"] == "profile"] == [(None, "phase1"), ("phase1", "phase2")]


def test_an_unknown_stored_profile_stops_the_run(tmp_path):
    started(tmp_path, profile="phase9")
    mt5 = FakeMT5()
    with pytest.raises(ex.SafetyStop, match="stored profile 'phase9' is refused"):
        prof(mt5, tmp_path, None)
    assert not mt5.sent


@pytest.mark.parametrize("profile,strategy", [("phase3", "AEGIS_SAFE"), ("", "AEGIS_SAFE"), ("phase1", "AEGIS_PRO"),
                                              ("phase1", "HYDRA_V2_SAFE"), ("funded", "TITAN_MAX_FUNDED")])
def test_an_unknown_profile_or_another_strategy_is_refused(tmp_path, profile, strategy):
    mt5 = FakeMT5()
    with pytest.raises(ex.SafetyStop, match="refused"):
        prof(mt5, tmp_path, profile, strategy=strategy)
    assert not mt5.sent


def test_a_profile_never_opens_a_live_account(tmp_path):
    mt5 = FakeMT5(server="FTMO-Server", mode=2)
    with pytest.raises(ex.SafetyStop):
        prof(mt5, tmp_path, "phase1")
    assert not mt5.sent


# ---------- the FundingPips blend and its fp_* profiles (1.8.0) ----------

BLEND = "AEGIS_HYDRA_BLEND"
AEGIS_W = {"IBIT": -0.10, "USO": -0.16, "TLT": 0.24, "IWM": 0.02, "SPY": 0.04}
HV2_W = {"USO": -0.20, "TLT": 0.30, "GLD": 0.06, "IWM": 0.03}
OIL = ({"USO": -0.20, "TLT": 0.24}, {"USO": -0.20, "TLT": 0.30, "IWM": 0.02})  # the blend: oil -0.20 and nothing else


def two(aegis=None, hv2=None, last=("2026-12-10", "2026-12-10"), today=("2026-12-11", "2026-12-11"), waiting=((), ())):
    """The two records the blend reads, each from its own data branch."""
    A = book(weights=AEGIS_W if aegis is None else aegis, last=last[0], today=today[0], waiting=waiting[0])
    H = book(rule="HYDRA-V2-SAFE", version="hydra-v2-book-1.0.0", weights=HV2_W if hv2 is None else hv2,
             last=last[1], today=today[1], waiting=waiting[1])
    return {f"{ex.REPO_RAW}/aegis-book-data/book.json": A, f"{ex.REPO_RAW}/hydra-v2-book-data/book.json": H}


MON_OIL = two(*OIL, last=("2026-12-11", "2026-12-11"), today=("2026-12-12", "2026-12-12"))


def blend(mt5, root, profile="fp_phase1", now=FRI, books=None, dry=False, printed=None):
    B = two(*OIL) if books is None else books
    return ex.run(mt5, BLEND, now, root, dry_run=dry, fetch=lambda u: json.dumps(B[u]).encode(), sleep=lambda s: None,
                  out=(printed.append if printed is not None else (lambda s: None)), profile=profile)


def alt(x, n=25):
    """Daily returns +x, -x, +x...: over any 20 of them, 10 of each sign."""
    return [x if i % 2 == 0 else -x for i in range(n)]


def bars(mt5, symbol, returns, last=date(2026, 12, 11), forming=None):
    """Weekday daily bars: closes from 100 moved by `returns`, the last completed one on the weekday before `last`,
    then the bar still forming on `last` (its close `forming`, else unchanged)."""
    ds = [ex.previous_weekday(last)]
    while len(ds) < len(returns) + 1:
        ds.append(ex.previous_weekday(ds[-1]))
    closes = [100.0]
    for r in returns:
        closes.append(closes[-1] * (1 + r))
    stamp = lambda d: int(datetime(d.year, d.month, d.day, tzinfo=timezone.utc).timestamp())  # noqa: E731
    mt5.rates[symbol] = [(stamp(d), c) for d, c in zip(ds[::-1], closes)] + [(stamp(last), forming or closes[-1])]


def test_the_blend_is_half_of_each_record_on_six_markets(tmp_path):
    mt5 = FakeMT5()  # no daily bars on this account: the multiplier is at most 1.00x
    r = blend(mt5, tmp_path, books=two())
    # bitcoin -0.05, oil -0.18, S&P +0.02, gold +0.03 of $100,000; TLT and IWM are zero and moved nowhere
    assert (mt5.net("BTCUSD"), mt5.net("USOIL.cash"), mt5.net("US500.cash"), mt5.net("XAUUSD")) == (-0.05, -3.0, 0.33,
                                                                                                     0.01)
    assert mt5.net("US2000.cash") == 0 and not any("TLT" in n or "IWM" in n for n in r["notes"])
    row = rows(tmp_path)[-1]
    assert row["strategy"] == "AEGIS_HYDRA_BLEND (fp_phase1)"
    assert row["record_version"] == "aegis-book-1.0.0+hydra-v2-book-1.0.0" and row["paper_equity"] == ""
    assert json.loads(row["weights"]) == pytest.approx({"IBIT": -0.05, "USO": -0.18, "SPY": 0.02, "GLD": 0.03})
    assert "at most 1.00x" in row["notes"]


@pytest.mark.parametrize("books,says", [
    (two(last=("2026-12-10", "2026-12-09")), "different sessions"),  # both ran today; one has no Thursday
    (two(waiting=((), ("2026-12-10",))), "not fresh"),
    (two(today=("2026-12-10", "2026-12-11")), "not fresh"),
])
def test_both_records_must_have_booked_the_same_fresh_session(tmp_path, books, says):
    mt5 = FakeMT5()
    assert says in blend(mt5, tmp_path, books=books)["status"] and mt5.sent == []


def test_records_on_different_sessions_are_not_even_planned(tmp_path):
    mt5 = FakeMT5()
    r = blend(mt5, tmp_path, books=two(last=("2026-12-10", "2026-12-09")), dry=True)
    assert "different sessions" in r["status"] and "legs" not in r and mt5.sent == []


def test_the_volatility_ceiling_caps_the_multiplier_on_completed_bars_only(tmp_path):
    mt5 = FakeMT5()
    bars(mt5, "USOIL.cash", alt(0.04), forming=150.0)  # the bar still forming is never read
    r = blend(mt5, tmp_path)
    # pvol = 0.20 x 4% x sqrt(20/19) = 0.821% a day; 1.45% / 0.821% = 1.77x: $100,000 x -0.20 x 1.77 -> 5.88 lots
    assert mt5.net("USOIL.cash") == -5.88
    assert any("multiplier is 1.77x" in n for n in r["notes"])


@pytest.mark.parametrize("move", [0.02, 0.001])
def test_a_calm_blend_keeps_the_profiles_multiplier_and_never_more(tmp_path, move):
    mt5 = FakeMT5()
    bars(mt5, "USOIL.cash", alt(move))  # 3.00 x 0.41% = 1.23% a day, under the ceiling; calmer never raises it
    r = blend(mt5, tmp_path)
    assert mt5.net("USOIL.cash") == -10.0 and any("stays 3.00x" in n for n in r["notes"])


@pytest.mark.parametrize("returns,why", [(alt(0.02, 19), "only 19 daily returns"), (None, "cannot be read")])
def test_without_20_daily_returns_the_multiplier_is_at_most_1x(tmp_path, returns, why):
    mt5 = FakeMT5()
    if returns is not None:
        bars(mt5, "USOIL.cash", returns)
    r = blend(mt5, tmp_path)
    assert mt5.net("USOIL.cash") == -3.33 and any(why in n and "at most 1.00x" in n for n in r["notes"])


def test_the_ceiling_measures_the_blend_with_its_signs(tmp_path):
    mt5 = FakeMT5()
    for sym in ("US500.cash", "US100.cash"):
        bars(mt5, sym, alt(0.04))
    hedge = {"SPY": 0.15, "QQQ": -0.15}  # the same moves, held long and short: the blend does not move at all
    blend(mt5, tmp_path, books=two(hedge, hedge))
    assert mt5.net("US500.cash") == 7.5 and mt5.net("US100.cash") == -2.25  # 3.00x: $45,000 each way


def test_plock_latches_the_lower_multiplier_for_the_rest_of_the_phase(tmp_path):
    started(tmp_path, strategy=BLEND, day={"id": "2026-12-11", "reference": 106_000.0})
    mt5 = FakeMT5()
    bars(mt5, "USOIL.cash", alt(0.02))
    mt5.acc.equity = 106_000.0  # +6.0%: PLock
    r = blend(mt5, tmp_path)
    assert mt5.net("USOIL.cash") == -5.3  # $106,000 x -0.20 x 1.50 = -$31,800
    assert any("PLock" in n and "1.50x" in n for n in r["notes"])
    lines = [json.loads(x) for x in (tmp_path / ex.FILES["journal"]).read_text().splitlines()]
    assert [x["profile"] for x in lines if x["kind"] == "plock"] == ["fp_phase1"]
    mt5.acc.equity = 104_000.0  # Monday: back under +6%, and still 1.50x
    bars(mt5, "USOIL.cash", alt(0.02), last=date(2026, 12, 14))
    blend(mt5, tmp_path, now=MON, books=MON_OIL)
    assert mt5.net("USOIL.cash") == -5.2  # $104,000 x -0.20 x 1.50 = -$31,200


def test_below_the_plock_level_the_full_multiplier_stays(tmp_path):
    started(tmp_path, strategy=BLEND, day={"id": "2026-12-11", "reference": 105_999.0})
    mt5 = FakeMT5()
    bars(mt5, "USOIL.cash", alt(0.02))
    mt5.acc.equity = 105_999.0
    blend(mt5, tmp_path)
    assert mt5.net("USOIL.cash") == -10.59  # $105,999 x -0.20 x 3.00 = -$63,599
    assert "plock" not in json.loads((tmp_path / ex.FILES["state"]).read_text())


@pytest.mark.parametrize("equity,lots", [(103_500.0, -4.48), (103_499.0, -8.62)])
def test_fp_phase2_plock_is_1_30x_from_3_5_percent(tmp_path, equity, lots):
    started(tmp_path, strategy=BLEND, day={"id": "2026-12-11", "reference": equity})
    mt5 = FakeMT5()
    bars(mt5, "USOIL.cash", alt(0.02))
    mt5.acc.equity = equity
    blend(mt5, tmp_path, profile="fp_phase2")  # 1.30x: -$26,910; 2.50x: -$51,750
    assert mt5.net("USOIL.cash") == lots


@pytest.mark.parametrize("profile,returns,lots,says", [
    ("fp_phase1_balanced", alt(0.02), -6.0, "stays 1.80x"),  # 1.80 x 0.41% = 0.74% a day, under the ceiling
    ("fp_phase1_balanced", alt(0.04), -5.88, "multiplier is 1.77x"),  # 1.80 x 0.82% = 1.48%: capped at 1.77x
    ("fp_phase2_balanced", alt(0.02), -4.33, "stays 1.30x"),
    ("fp_phase2_balanced", alt(0.04), -4.33, "stays 1.30x"),  # 1.30 x 0.82% = 1.07%, under the ceiling
    ("fp_phase1_balanced", None, -3.33, "at most 1.00x"),  # no daily bars: 1.00x, as for every fp profile
])
def test_the_balanced_pair_trades_at_1_80x_and_1_30x_under_the_same_ceiling(tmp_path, profile, returns, lots, says):
    mt5 = FakeMT5()
    if returns is not None:
        bars(mt5, "USOIL.cash", returns)
    r = blend(mt5, tmp_path, profile=profile)
    assert mt5.net("USOIL.cash") == lots and any(says in n for n in r["notes"])


@pytest.mark.parametrize("profile,level,locked_lots,below_lots,later_lots", [
    ("fp_phase1_balanced", 106_000.0, -5.3, -6.35, -5.2),  # 1.50x from +6.0%, else 1.80x
    ("fp_phase2_balanced", 103_500.0, -3.45, -4.48, -3.4),  # 1.00x from +3.5%, else 1.30x
])
def test_the_balanced_plock_lowers_the_size_and_latches(tmp_path, profile, level, locked_lots, below_lots, later_lots):
    root = tmp_path / "below"
    root.mkdir()
    started(root, strategy=BLEND, day={"id": "2026-12-11", "reference": level - 1})
    mt5 = FakeMT5()
    bars(mt5, "USOIL.cash", alt(0.02))
    mt5.acc.equity = level - 1  # a dollar short of the level: the full multiplier
    blend(mt5, root, profile=profile)
    assert mt5.net("USOIL.cash") == below_lots
    started(tmp_path, strategy=BLEND, day={"id": "2026-12-11", "reference": level})
    mt5 = FakeMT5()
    bars(mt5, "USOIL.cash", alt(0.02))
    mt5.acc.equity = level
    r = blend(mt5, tmp_path, profile=profile)
    assert mt5.net("USOIL.cash") == locked_lots and any("PLock" in n for n in r["notes"])
    mt5.acc.equity = 104_000.0 if profile == "fp_phase1_balanced" else 102_000.0  # Monday: below, and still lowered
    bars(mt5, "USOIL.cash", alt(0.02), last=date(2026, 12, 14))
    blend(mt5, tmp_path, profile=profile, now=MON, books=MON_OIL)
    assert mt5.net("USOIL.cash") == later_lots


def test_the_balanced_pair_is_its_phase_profile_with_a_lower_size():
    P = ex.FP_PROFILES
    for bal, base in (("fp_phase1_balanced", "fp_phase1"), ("fp_phase2_balanced", "fp_phase2")):
        same = {k: v for k, v in P[base].items() if k not in ("mult", "plock")}
        assert {k: v for k, v in P[bal].items() if k not in ("mult", "plock")} == same
        assert P[bal]["plock"][0] == P[base]["plock"][0]  # the same PLock level
        assert P[bal]["plock"][1] < P[bal]["mult"] < P[base]["mult"]


@pytest.mark.parametrize("profile,equity,locked", [("fp_phase1", 108_199.0, False), ("fp_phase1", 108_200.0, True),
                                                   ("fp_phase2", 105_199.0, False), ("fp_phase2", 105_200.0, True),
                                                   ("fp_phase1_balanced", 108_199.0, False),
                                                   ("fp_phase1_balanced", 108_200.0, True),
                                                   ("fp_phase2_balanced", 105_199.0, False),
                                                   ("fp_phase2_balanced", 105_200.0, True),
                                                   ("fp_funded_fast", 125_000.0, False),
                                                   ("fp_funded_safe", 125_000.0, False)])
def test_the_fp_targets_lock_at_8_2_and_5_2_percent_and_funded_never(tmp_path, profile, equity, locked):
    started(tmp_path, strategy=BLEND)
    mt5 = FakeMT5()
    mt5.acc.equity = equity
    assert blend(mt5, tmp_path, profile=profile)["status"].startswith("TARGET REACHED") is locked


@pytest.mark.parametrize("profile", sorted(ex.FP_PROFILES))
def test_the_fp_daily_stop_is_4_3_percent(tmp_path, profile):
    started(tmp_path, strategy=BLEND, day={"id": "2026-12-11", "reference": 100_000.0}, executed_session="2026-12-10")
    mt5 = FakeMT5()
    mt5.hold("USOIL.cash", -1.0)
    mt5.acc.equity = 95_701.0
    assert "already executed" in blend(mt5, tmp_path, profile=profile)["status"]
    mt5.acc.equity = 95_700.0
    assert "KILL (daily)" in blend(mt5, tmp_path, profile=profile)["status"] and not mt5.positions


@pytest.mark.parametrize("profile", sorted(ex.FP_PROFILES))
def test_the_fp_total_stop_is_9_4_percent_and_latches(tmp_path, profile):
    started(tmp_path, strategy=BLEND, day={"id": "2026-12-11", "reference": 91_000.0}, executed_session="2026-12-10")
    mt5 = FakeMT5(balance=91_000.0)
    mt5.hold("USOIL.cash", -1.0)
    mt5.acc.equity = 90_601.0
    assert "already executed" in blend(mt5, tmp_path, profile=profile)["status"]
    mt5.acc.equity = 90_600.0
    assert "KILL (total)" in blend(mt5, tmp_path, profile=profile)["status"] and not mt5.positions
    assert json.loads((tmp_path / ex.FILES["halt"]).read_text())["kind"] == "total"


def test_the_fp_guards_only_scale_down():
    g, fs = ex.FP_GUARD, ex.FP_FUNDED_SHIELD
    assert [ex.shield_scale(e, 100_000, g) for e in (100_000, 96_801, 96_800, 94_801, 94_800, 92_801, 92_800,
                                                     80_000)] == [1.0, 1.0, 0.75, 0.75, 0.55, 0.55, 0.35, 0.35]
    assert [ex.shield_scale(e, 100_000, fs) for e in (95_001, 95_000, 93_001, 93_000)] == [1.0, 0.65, 0.65, 0.45]


@pytest.mark.parametrize("profile,lots", [("fp_phase1", -7.2), ("fp_phase1_balanced", -4.32),
                                          ("fp_phase2_balanced", -3.12)])
def test_the_fp_guard_is_applied_to_the_orders(tmp_path, profile, lots):
    started(tmp_path, strategy=BLEND, day={"id": "2026-12-11", "reference": 96_000.0})
    mt5 = FakeMT5()
    bars(mt5, "USOIL.cash", alt(0.02))
    mt5.acc.equity = 96_000.0  # -4%: 0.75x
    blend(mt5, tmp_path, profile=profile)
    assert mt5.net("USOIL.cash") == lots  # $96,000 x -0.20 x 0.75 x 3.00 / 1.80 / 1.30


@pytest.mark.parametrize("profile,lots", [("fp_funded_fast", -4.0), ("fp_funded_safe", -3.33)])
def test_the_funded_modes_trade_at_1_20x_and_1_00x(tmp_path, profile, lots):
    mt5 = FakeMT5()
    bars(mt5, "USOIL.cash", alt(0.02))
    blend(mt5, tmp_path, profile=profile)
    assert mt5.net("USOIL.cash") == lots


def test_the_fp_profiles_are_the_owners_numbers():
    P = ex.FP_PROFILES
    assert {k: v["mult"] for k, v in P.items()} == {"fp_phase1": 3.00, "fp_phase2": 2.50, "fp_funded_fast": 1.20,
                                                    "fp_funded_safe": 1.00, "fp_phase1_balanced": 1.80,
                                                    "fp_phase2_balanced": 1.30}
    assert {k: v["plock"] for k, v in P.items()} == {"fp_phase1": (0.060, 1.50), "fp_phase2": (0.035, 1.30),
                                                     "fp_funded_fast": None, "fp_funded_safe": None,
                                                     "fp_phase1_balanced": (0.060, 1.50),
                                                     "fp_phase2_balanced": (0.035, 1.00)}
    assert {k: v["target"] for k, v in P.items()} == {"fp_phase1": 0.08, "fp_phase2": 0.05, "fp_funded_fast": None,
                                                      "fp_funded_safe": None, "fp_phase1_balanced": 0.08,
                                                      "fp_phase2_balanced": 0.05}
    assert all((v["daily"], v["total"], v["ceiling"]) == (-0.043, -0.094, 0.0145) for v in P.values())
    assert P["fp_phase1"]["shield"] == P["fp_phase2"]["shield"] == ex.FP_GUARD
    assert P["fp_phase1_balanced"]["shield"] == P["fp_phase2_balanced"]["shield"] == ex.FP_GUARD
    assert P["fp_funded_fast"]["shield"] == P["fp_funded_safe"]["shield"] == ex.FP_FUNDED_SHIELD
    assert ex.BLENDS == {BLEND: (("AEGIS_SAFE", 0.5), ("HYDRA_V2_SAFE", 0.5))}
    assert sorted(ex.BLEND_MARKETS) == ["GLD", "IBIT", "QQQ", "SLV", "SPY", "USO"]
    assert (ex.VOL_DAYS, ex.COLD_MULT) == (20, 1.00)
    assert ex.ALL_PROFILES == {**ex.PROFILES, **P} and set(ex.PROFILES) == {"phase1", "phase2", "funded"}
    assert {k for k, v in ex.PROFILE_OWNER.items() if v == BLEND} == set(P)


def test_the_fp_profiles_never_raise_risk_from_account_state():
    for p in ex.FP_PROFILES.values():
        assert all(lv < 0 and 0 < sc < 1 for lv, sc in p["shield"])
        assert p["plock"] is None or p["plock"][1] < p["mult"]
        assert ex.COLD_MULT <= p["mult"]


@pytest.mark.parametrize("profile,strategy,says", [("fp_phase1", "AEGIS_SAFE", "refused with AEGIS_SAFE"),
                                                   ("phase1", BLEND, "refused with AEGIS_HYDRA_BLEND"),
                                                   ("fp_funded_safe", "HYDRA_V2_SAFE", "refused with HYDRA_V2_SAFE"),
                                                   ("fp_phase1_balanced", "AEGIS_SAFE", "refused with AEGIS_SAFE")])
def test_a_profile_is_refused_with_another_strategy(tmp_path, profile, strategy, says):
    mt5 = FakeMT5()
    with pytest.raises(ex.SafetyStop, match=says):
        ex.run(mt5, strategy, FRI, tmp_path, fetch=lambda u: json.dumps(two(*OIL)[u]).encode(), sleep=lambda s: None,
               out=lambda s: None, profile=profile)
    assert not mt5.sent


def test_the_blend_needs_one_of_its_profiles_and_its_kill_switch_runs_first(tmp_path):
    started(tmp_path, strategy=BLEND, day={"id": "2026-12-11", "reference": 100_000.0})
    mt5 = FakeMT5()
    with pytest.raises(ex.SafetyStop, match="only under one of its own profiles"):
        blend(mt5, tmp_path, profile=None)
    assert not mt5.sent
    mt5.hold("USOIL.cash", -1.0)
    mt5.acc.equity = 96_000.0  # with no profile the default -3.8% applies, and it still fires
    assert blend(mt5, tmp_path, profile=None, now=FRI + timedelta(minutes=15))["status"].startswith("KILL (daily)")


def test_a_stored_profile_of_another_strategy_stops_the_run(tmp_path):
    started(tmp_path, strategy=BLEND, profile="phase1")  # an AEGIS_SAFE profile in a blend account's state
    mt5 = FakeMT5()
    with pytest.raises(ex.SafetyStop, match="defined for AEGIS_SAFE only, not AEGIS_HYDRA_BLEND"):
        blend(mt5, tmp_path, profile=None)
    assert not mt5.sent


def test_a_blend_run_that_does_not_name_the_profile_keeps_it(tmp_path):
    started(tmp_path, strategy=BLEND, profile="fp_funded_safe")
    mt5 = FakeMT5()
    bars(mt5, "USOIL.cash", alt(0.02))
    r = blend(mt5, tmp_path, profile=None)
    assert r["profile"] == "fp_funded_safe" and mt5.net("USOIL.cash") == -3.33


def test_the_blend_is_refused_on_an_account_started_with_another_strategy(tmp_path):
    started(tmp_path, strategy="AEGIS_SAFE", profile="phase1")  # account #2 today
    mt5 = FakeMT5()
    with pytest.raises(ex.SafetyStop, match="one account follows one strategy"):
        blend(mt5, tmp_path, dry=True)
    assert not mt5.sent


def test_a_run_for_another_strategy_keeps_the_accounts_profile_and_its_stops(tmp_path):
    started(tmp_path, strategy="AEGIS_SAFE", profile="phase1", day={"id": "2026-12-11", "reference": 100_000.0})
    mt5 = FakeMT5()
    with pytest.raises(ex.SafetyStop, match="one account follows one strategy"):
        blend(mt5, tmp_path)  # a mistaken command on account #2, not a dry run
    assert json.loads((tmp_path / ex.FILES["state"]).read_text())["profile"] == "phase1" and not mt5.sent
    journal = tmp_path / ex.FILES["journal"]
    assert not journal.exists() or all(json.loads(x)["kind"] != "profile" for x in journal.read_text().splitlines())
    mt5.hold("USOIL.cash", -3.0)
    mt5.acc.equity = 96_500.0  # -3.5% today: past phase1's -3.4%, short of fp_phase1's -4.3%
    r = blend(mt5, tmp_path, now=FRI + timedelta(minutes=15))
    assert r["status"].startswith("KILL (daily)") and r["profile"] == "phase1" and mt5.positions == []


def test_a_run_for_another_strategy_never_stores_the_profile_it_named(tmp_path):
    started(tmp_path, strategy="HYDRA_V2_SAFE")  # account #1 today: no profile
    mt5 = FakeMT5()
    with pytest.raises(ex.SafetyStop, match="one account follows one strategy"):
        blend(mt5, tmp_path)
    assert "profile" not in json.loads((tmp_path / ex.FILES["state"]).read_text())
    hv2 = book(rule="HYDRA-V2-SAFE", version="hydra-v2-book-1.0.0", weights={"USO": -0.20})
    r = go(mt5, tmp_path, strategy="HYDRA_V2_SAFE", B=hv2, now=FRI + timedelta(minutes=15))
    assert r["status"].startswith("rebalanced") and r["profile"] is None and mt5.net("USOIL.cash") < 0


def test_a_blend_dry_run_prints_the_plan_and_the_multiplier_and_sends_nothing(tmp_path):
    mt5 = FakeMT5()
    bars(mt5, "USOIL.cash", alt(0.04))
    printed = []
    r = blend(mt5, tmp_path, dry=True, printed=printed)
    assert mt5.sent == [] and list(tmp_path.iterdir()) == []
    assert {(leg["symbol"], leg["side"], leg["volume"]) for leg in r["legs"]} == {("USOIL.cash", "sell", 5.88)}
    assert "DRY RUN AEGIS_HYDRA_BLEND" in printed[0] and "multiplier is 1.77x" in printed[0]


# ---------- broker-side stops and the trading day's start (1.10.0) ----------

TWO = two({"USO": -0.20, "IBIT": 0.10}, {"USO": -0.20, "IBIT": 0.10})  # the blend: oil -0.20 and bitcoin +0.10
DEAL, SLTP = FakeMT5.TRADE_ACTION_DEAL, FakeMT5.TRADE_ACTION_SLTP


def sl_blend(mt5, root, now=FRI, books=None, broker_sl=True, day_start=None, dry=False, printed=None, slept=None,
             strategy=BLEND, profile="fp_phase1_balanced"):
    B = two(*OIL) if books is None else books
    return ex.run(mt5, strategy, now, root, dry_run=dry, fetch=lambda u: json.dumps(B[u]).encode(),
                  sleep=(slept.append if slept is not None else (lambda s: None)),
                  out=(printed.append if printed is not None else (lambda s: None)), profile=profile,
                  broker_sl=broker_sl, day_start=day_start)


def on(root, **extra):
    """A blend account already running with its broker stops on, today's reference $100,000, its stops set today."""
    started(root, strategy=BLEND, **{"profile": "fp_phase1_balanced", "broker_sl": True, "stops_day": "2026-12-11",
                                     "day": {"id": "2026-12-11", "reference": 100_000.0}, **extra})


def state(root):
    return json.loads((Path(root) / ex.FILES["state"]).read_text())


def journal(root):
    return [json.loads(x) for x in (Path(root) / ex.FILES["journal"]).read_text().splitlines()]


def actions(mt5):
    return [s["action"] for s in mt5.sent]


def test_without_the_setting_no_stop_is_ever_sent(tmp_path):
    mt5 = FakeMT5()
    sl_blend(mt5, tmp_path, broker_sl=None)
    assert mt5.positions and set(actions(mt5)) == {DEAL} and all(p.sl == 0.0 for p in mt5.positions)
    assert "broker_sl" not in state(tmp_path)


def test_one_positions_stop_takes_the_whole_room_above_the_floor(tmp_path):
    mt5 = FakeMT5()
    r = sl_blend(mt5, tmp_path)
    # $100,000 x -0.20 x 1.00 (no daily bars) -> 3.33 lots short, closing at the ask 60.006: $19,982.00. The floor is
    # $95,700 (the reference less 4.3%), so the room is $4,300: d = 21.52%, stop 72.91 (60.006 x 1.2152, rounded
    # toward the price). Reached, it loses 3.33 x (72.91 - 60.006) x $100 = $4,297.03, landing on the floor.
    (p,) = mt5.positions
    assert p.volume == 3.33 and p.sl == 72.91 and actions(mt5) == [DEAL, SLTP]
    assert "broker stops on 1 of 1 positions (USOIL.cash 21.5% from the price" in r["status"]
    assert "floor 95,700.00" in rows(tmp_path)[-1]["notes"]
    assert [(x["from"], x["to"]) for x in journal(tmp_path) if x["kind"] == "setting"] == [(False, True)]
    assert state(tmp_path)["stops_day"] == "2026-12-11"


def test_each_fill_gets_its_stop_before_the_next_order_and_together_they_land_on_the_floor(tmp_path):
    mt5 = FakeMT5()
    bars(mt5, "USOIL.cash", alt(0.01))
    bars(mt5, "BTCUSD", alt(0.03))  # three times oil's daily volatility
    sl_blend(mt5, tmp_path, books=TWO)  # 1.80x: oil 6.0 lots short, bitcoin 0.2 long
    # bitcoin is bought first and gets its stop (alone, the whole room: 68,491.00) before oil is sold; then both
    # stops move so that each sits k x its own volatility away: oil 4.78% (62.87), bitcoin 14.33% (77,092.04).
    assert actions(mt5) == [DEAL, SLTP, DEAL, SLTP, SLTP]
    assert mt5.sent[1]["sl"] == 68_491.0
    assert [s["position"] for s in mt5.sent if s["action"] == SLTP] == [5001, 5002, 5001]  # the new stop first
    oil = next(p for p in mt5.positions if p.symbol == "USOIL.cash")
    btc = next(p for p in mt5.positions if p.symbol == "BTCUSD")
    assert (oil.volume, oil.sl, btc.volume, btc.sl) == (6.0, 62.87, 0.2, 77_092.04)
    loss = 6.0 * (oil.sl - 60.006) * 100 + 0.2 * (89_991.0 - btc.sl)  # every stop reached at once
    assert 4_290.0 < loss <= 4_300.0  # the room above the floor, never more
    assert (89_991.0 - btc.sl) / 89_991.0 == pytest.approx(3 * (oil.sl - 60.006) / 60.006, rel=0.01)


def test_a_position_without_a_stop_gets_one_on_the_next_run_inside_the_window_or_not(tmp_path):
    on(tmp_path)
    mt5 = FakeMT5()
    t = mt5.hold("USOIL.cash", -3.33)  # opened by hand, or its stop was taken off
    r = sl_blend(mt5, tmp_path, now=datetime(2026, 12, 11, 12, 0, tzinfo=timezone.utc), broker_sl=None)
    assert mt5.pos(t).sl == 72.91 and actions(mt5) == [SLTP]
    assert "outside" in r["status"] and "broker stops on 1 of 1 positions" in r["status"]
    assert rows(tmp_path)[-1]["event"] == "STOPS"
    sl_blend(mt5, tmp_path, now=datetime(2026, 12, 11, 12, 15, tzinfo=timezone.utc), broker_sl=None)
    assert actions(mt5) == [SLTP]  # it has one, and it is the same day: nothing to do


def test_every_stop_moves_to_the_new_days_level_once_a_day(tmp_path):
    mt5 = FakeMT5()
    sl_blend(mt5, tmp_path)  # Friday: 3.33 lots short, stop 72.91
    (p,) = mt5.positions
    mt5.acc.equity = 101_000.0
    sl_blend(mt5, tmp_path, now=FRI + timedelta(minutes=15))  # the same day: the stop stays
    assert actions(mt5) == [DEAL, SLTP] and p.sl == 72.91
    mt5.acc.equity = 100_500.0
    sl_blend(mt5, tmp_path, now=datetime(2026, 12, 11, 23, 15, tzinfo=timezone.utc))  # 00:15 in Prague: a new day
    # the new reference is the last reading, $101,000: the floor $96,700, the room $3,800, the stop 71.41
    assert actions(mt5) == [DEAL, SLTP, SLTP] and p.sl == 71.41
    assert state(tmp_path)["stops_day"] == "2026-12-12" and rows(tmp_path)[-1]["event"] == "STOPS"
    sl_blend(mt5, tmp_path, now=datetime(2026, 12, 11, 23, 30, tzinfo=timezone.utc))
    assert len(mt5.sent) == 3


def test_after_a_rebalance_that_only_reduces_every_stop_moves_to_the_new_book(tmp_path):
    on(tmp_path)
    mt5 = FakeMT5()
    t = mt5.hold("USOIL.cash", -6.0, sl=67.17)  # 6.0 lots: the room spread over $36,003.60
    sl_blend(mt5, tmp_path)  # the record now wants 3.33 lots: part of the position is closed, nothing opened
    assert mt5.pos(t).volume == 3.33 and mt5.pos(t).sl == 72.91 and actions(mt5) == [DEAL, SLTP]
    assert "broker stops on 1 of 1 positions" in rows(tmp_path)[-1]["notes"]


def test_a_position_that_takes_no_stop_is_closed(tmp_path):
    mt5 = FakeMT5()
    mt5.hook = lambda m, req: NS(retcode=10013, comment="Invalid request") if req["action"] == SLTP else PASS
    slept = []
    r = sl_blend(mt5, tmp_path, slept=slept)
    assert actions(mt5) == [DEAL, SLTP, SLTP, SLTP, DEAL] and mt5.positions == []
    assert mt5.sent[-1]["position"] == 5001 and slept == [ex.STOP_RETRY_S] * 2
    assert "NO STOP, CLOSED: USOIL.cash #5001 took no stop (retcode 10013), so it was closed" in r["status"]
    assert "UNPROTECTED" not in r["status"]
    assert [x["id"] for x in journal(tmp_path) if x["kind"] == "intent"][-1] == "S1:5001"


def test_a_position_that_takes_no_stop_and_cannot_be_closed_is_reported(tmp_path):
    mt5 = FakeMT5()
    algo_off = NS(retcode=10027, comment="AutoTrading disabled by client")
    mt5.hook = lambda m, req: algo_off if req["action"] == SLTP or "position" in req else PASS
    r = sl_blend(mt5, tmp_path)
    # after its fill, and again once every order is done: three tries at the stop, then the close, each time
    assert mt5.net("USOIL.cash") == -3.33 and actions(mt5) == [DEAL] + [SLTP, SLTP, SLTP, DEAL] * 2
    assert "UNPROTECTED: USOIL.cash #5001 took no stop (retcode 10027) and could not be closed (rejected (10027))" \
        in r["status"]


def lost(apply=False, gone=False, retcode=None):
    """A stop request whose answer is lost: no reply at all (retcode None), or an ambiguous retcode. The server may
    still have set the stop (apply), or the position may be gone meanwhile (gone)."""
    def hook(m, req):
        if req["action"] != SLTP:
            return PASS
        if apply:
            p = m.pos(req["position"])
            p.sl, p.tp = req["sl"], req["tp"]
        if gone:
            m.positions.remove(m.pos(req["position"]))
        return None if retcode is None else NS(retcode=retcode, comment="Request timeout")
    return hook


def lost_found(root):
    return [x["found"] for x in journal(root) if x["kind"] == "stop_unknown"]


def test_a_stop_whose_answer_is_lost_is_never_sent_again_nor_its_position_closed_on_a_guess(tmp_path):
    mt5 = FakeMT5()
    mt5.hook = lost()
    slept = []
    r = sl_blend(mt5, tmp_path, slept=slept)
    # one request, no reply: the broker's positions show no stop, so nothing more is sent in this run, not even by the
    # refresh after the rebalance, and the position is kept
    assert actions(mt5) == [DEAL, SLTP] and slept == []
    (p,) = mt5.positions
    assert (p.ticket, p.volume, p.sl) == (5001, 3.33, 0.0)
    assert "UNPROTECTED: USOIL.cash #5001 has no stop: the answer to its stop request was lost and the broker shows " \
        "none; it is never closed on a guess, and the next run reads it again" in r["status"]
    assert "CLOSED" not in r["status"]
    assert lost_found(tmp_path) == ["none"]
    assert (state(tmp_path)["stops_day"], state(tmp_path)["stops_retry"]) == (None, "2026-12-11T16:30:00+00:00")


def test_a_stop_set_whose_answer_was_lost_is_found_on_the_position(tmp_path):
    mt5 = FakeMT5()
    mt5.hook = lost(apply=True, retcode=10012)  # a timeout, but the server did set it
    r = sl_blend(mt5, tmp_path)
    (p,) = mt5.positions
    assert actions(mt5) == [DEAL, SLTP] and p.sl == 72.91
    assert "broker stops on 1 of 1 positions" in r["status"] and "UNPROTECTED" not in r["status"]
    assert lost_found(tmp_path) == ["seen"] and state(tmp_path)["stops_day"] == "2026-12-11"


def test_a_position_gone_while_its_stop_answer_was_lost_needs_nothing_more(tmp_path):
    mt5 = FakeMT5()
    mt5.hook = lost(gone=True, retcode=10031)  # no connection, and the position was closed meanwhile
    r = sl_blend(mt5, tmp_path)
    assert actions(mt5) == [DEAL, SLTP] and mt5.positions == []
    assert "UNPROTECTED" not in r["status"] and "CLOSED" not in r["status"]
    assert lost_found(tmp_path) == ["gone"]


def test_a_moved_stop_whose_answer_was_lost_keeps_the_one_the_broker_shows(tmp_path):
    on(tmp_path, stops_day="2026-12-10")  # yesterday's stops: today's are due
    mt5 = FakeMT5()
    t = mt5.hold("USOIL.cash", -3.33, sl=80.0)
    mt5.hook = lost(retcode=10011)
    r = sl_blend(mt5, tmp_path, now=datetime(2026, 12, 11, 12, 0, tzinfo=timezone.utc), broker_sl=None)
    assert actions(mt5) == [SLTP] and mt5.pos(t).sl == 80.0
    assert f"USOIL.cash #{t}: the answer to its stop request was lost; the stop the broker shows stays" in r["status"]
    assert "UNPROTECTED" not in r["status"] and lost_found(tmp_path) == ["other"]


def test_after_a_lost_answer_the_next_run_reads_the_position_and_sends_a_new_stop(tmp_path):
    mt5 = FakeMT5()
    mt5.hook = lost()
    sl_blend(mt5, tmp_path)
    mt5.hook = None
    r = sl_blend(mt5, tmp_path, now=FRI + timedelta(minutes=15))  # the session is executed: only the stops are seen to
    (p,) = mt5.positions
    assert actions(mt5) == [DEAL, SLTP, SLTP] and p.sl == 72.91
    assert "already executed" in r["status"] and "broker stops on 1 of 1 positions" in r["status"]


def test_a_stop_the_market_would_not_move_is_tried_again_an_hour_later(tmp_path):
    on(tmp_path, stops_day="2026-12-10")  # yesterday's stops: today's are due
    mt5 = FakeMT5()
    t = mt5.hold("USOIL.cash", -3.33, sl=80.0)
    mt5.hook = lambda m, req: NS(retcode=10018, comment="Market closed") if req["action"] == SLTP else PASS
    at = lambda h, m: datetime(2026, 12, 11, h, m, tzinfo=timezone.utc)  # noqa: E731
    r = sl_blend(mt5, tmp_path, now=at(12, 0), broker_sl=None)
    assert actions(mt5) == [SLTP] and mt5.pos(t).sl == 80.0  # tried once: a closed market is not asked again
    assert "the stop was not moved (retcode 10018), so the earlier one stays" in r["status"]
    assert (state(tmp_path)["stops_day"], state(tmp_path)["stops_retry"]) == (None, "2026-12-11T13:00:00+00:00")
    sl_blend(mt5, tmp_path, now=at(12, 15), broker_sl=None)
    mt5.hook = None  # the market opens again
    sl_blend(mt5, tmp_path, now=at(12, 45), broker_sl=None)
    assert actions(mt5) == [SLTP]  # not before the hour is up
    sl_blend(mt5, tmp_path, now=at(13, 0), broker_sl=None)
    assert actions(mt5) == [SLTP, SLTP] and mt5.pos(t).sl == 72.91
    assert state(tmp_path)["stops_day"] == "2026-12-11" and "stops_retry" not in state(tmp_path)
    sl_blend(mt5, tmp_path, now=at(13, 15), broker_sl=None)
    assert len(mt5.sent) == 2


def test_a_fill_the_terminal_lists_late_still_gets_its_stop_before_the_next_order(tmp_path):
    mt5 = FakeMT5()
    bars(mt5, "USOIL.cash", alt(0.01))
    bars(mt5, "BTCUSD", alt(0.03))

    def late(m, req):
        if req["action"] == DEAL:
            m.late = 1  # the first read after this fill does not list it yet
        return PASS
    mt5.hook = late
    slept = []
    sl_blend(mt5, tmp_path, books=TWO, slept=slept)
    assert actions(mt5) == [DEAL, SLTP, DEAL, SLTP, SLTP] and slept == [ex.FILL_WAIT_S] * 2
    assert all(p.sl for p in mt5.positions)


def test_a_position_with_no_price_and_no_stop_is_reported(tmp_path):
    on(tmp_path)
    mt5 = FakeMT5()
    t = mt5.hold("USOIL.cash", -3.33)
    del mt5.ticks["USOIL.cash"]
    r = sl_blend(mt5, tmp_path, now=datetime(2026, 12, 11, 12, 0, tzinfo=timezone.utc), broker_sl=None)
    assert mt5.sent == [] and mt5.pos(t).sl == 0.0
    assert f"UNPROTECTED: USOIL.cash #{t} has no stop, and no price or contract value to place one" in r["status"]
    assert state(tmp_path)["stops_day"] is None


def test_a_closed_market_keeps_the_position_and_says_it_has_no_stop(tmp_path):
    mt5 = FakeMT5()
    mt5.hook = lambda m, req: NS(retcode=10018, comment="Market closed") if req["action"] == SLTP else PASS
    r = sl_blend(mt5, tmp_path)
    assert actions(mt5) == [DEAL, SLTP, SLTP] and mt5.net("USOIL.cash") == -3.33  # tried once a pass, never closed
    assert "UNPROTECTED: USOIL.cash #5001 has no stop and its market is closed" in r["status"]


def test_a_stop_keeps_the_brokers_minimum_distance(tmp_path):
    mt5 = FakeMT5()
    mt5.add("USOIL.cash", 60.0, 0.01, 1.0, stops_level=2000)  # no stop nearer than 20.00
    sl_blend(mt5, tmp_path)
    (p,) = mt5.positions
    assert p.sl == 80.01  # the room would put it at 72.91: the broker's 20.00 from the ask 60.006 wins


def test_a_stop_is_never_further_than_half_the_price(tmp_path):
    on(tmp_path)
    mt5 = FakeMT5()
    t = mt5.hold("BTCUSD", 0.01)  # $899.91 of bitcoin: the room alone would put its stop 478% away
    sl_blend(mt5, tmp_path, now=datetime(2026, 12, 11, 12, 0, tzinfo=timezone.utc))
    assert mt5.pos(t).sl == 44_995.5  # half the bid, 89,991


def test_the_nearer_floor_sets_the_room(tmp_path):
    on(tmp_path, day={"id": "2026-12-11", "reference": 94_000.0})
    mt5 = FakeMT5()
    mt5.acc.equity = mt5.acc.balance = 94_000.0  # the day's floor $89,700; the total floor $90,600 is nearer
    t = mt5.hold("USOIL.cash", -3.33)
    sl_blend(mt5, tmp_path, now=datetime(2026, 12, 11, 12, 0, tzinfo=timezone.utc))
    assert mt5.pos(t).sl == 70.21  # a room of $3,400, not $4,300


def test_a_fill_keeps_its_stop_when_a_later_order_has_no_known_outcome(tmp_path):
    mt5 = FakeMT5()
    mt5.hook = lambda m, req: NS(retcode=10012) if req["action"] == DEAL and req["symbol"] == "USOIL.cash" else PASS
    with pytest.raises(ex.AmbiguousExecution):
        sl_blend(mt5, tmp_path, books=TWO)
    (btc,) = mt5.positions  # bought, then its stop, then the oil order whose answer was lost
    assert btc.symbol == "BTCUSD" and 0 < btc.sl < 89_991.0 and actions(mt5) == [DEAL, SLTP, DEAL]


def test_the_account_keeps_its_broker_stops_until_a_run_turns_them_off(tmp_path):
    mt5 = FakeMT5()
    sl_blend(mt5, tmp_path)
    (p,) = mt5.positions
    p.sl = 0.0  # taken off by hand
    sl_blend(mt5, tmp_path, now=FRI + timedelta(minutes=15), broker_sl=None)  # a forgotten flag keeps them on
    assert p.sl == 72.91 and state(tmp_path)["broker_sl"] is True
    sl_blend(mt5, tmp_path, now=FRI + timedelta(minutes=30), broker_sl=False)
    p.sl, n = 0.0, len(mt5.sent)
    sl_blend(mt5, tmp_path, now=FRI + timedelta(minutes=45), broker_sl=None)
    assert len(mt5.sent) == n and p.sl == 0.0 and state(tmp_path)["broker_sl"] is False
    assert [(x["from"], x["to"]) for x in journal(tmp_path) if x["kind"] == "setting"] == [(False, True), (True, False)]


def test_a_run_for_another_strategy_never_changes_the_settings(tmp_path):
    on(tmp_path, day_start="utc+2")
    mt5 = FakeMT5()
    with pytest.raises(ex.SafetyStop, match="one account follows one strategy"):
        sl_blend(mt5, tmp_path, strategy="AEGIS_SAFE", profile=None, broker_sl=False, day_start="prague")
    assert (state(tmp_path)["broker_sl"], state(tmp_path)["day_start"]) == (True, "utc+2")


def test_a_dry_run_prints_the_stops_and_sends_nothing(tmp_path):
    on(tmp_path)
    mt5 = FakeMT5()
    mt5.hold("USOIL.cash", -3.33)
    before = state(tmp_path)
    printed = []
    sl_blend(mt5, tmp_path, dry=True, printed=printed, broker_sl=None)
    assert mt5.sent == [] and state(tmp_path) == before and not (tmp_path / ex.FILES["journal"]).exists()
    assert any("DRY RUN broker stops" in x and "USOIL.cash #5001: stop none -> 72.91" in x for x in printed)


@pytest.mark.parametrize("start,utc,day", [
    ("prague", datetime(2026, 12, 11, 22, 59), "2026-12-11"), ("prague", datetime(2026, 12, 11, 23, 0), "2026-12-12"),
    ("utc+2", datetime(2026, 12, 11, 21, 59), "2026-12-11"), ("utc+2", datetime(2026, 12, 11, 22, 0), "2026-12-12"),
    ("utc+2", datetime(2026, 7, 1, 22, 0), "2026-07-02"), ("utc+5:30", datetime(2026, 12, 11, 18, 30), "2026-12-12"),
    ("utc-5", datetime(2026, 12, 11, 4, 59), "2026-12-10"), ("utc-5", datetime(2026, 12, 11, 5, 0), "2026-12-11"),
    ("ny-close", datetime(2026, 12, 11, 21, 59), "2026-12-11"), ("ny-close", datetime(2026, 12, 11, 22, 0), "2026-12-12"),
    ("ny-close", datetime(2026, 7, 1, 20, 59), "2026-07-01"), ("ny-close", datetime(2026, 7, 1, 21, 0), "2026-07-02"),
])
def test_the_trading_day_starts_where_the_account_says(start, utc, day):
    assert ex.trading_day(utc.replace(tzinfo=timezone.utc), start) == day


def test_new_york_summer_time_follows_the_us_rule():
    at = lambda *a: datetime(*a, tzinfo=timezone.utc)  # noqa: E731
    assert [ex.us_summer(at(2026, 3, 8, 6, 59)), ex.us_summer(at(2026, 3, 8, 7, 0)),
            ex.us_summer(at(2026, 11, 1, 5, 59)), ex.us_summer(at(2026, 11, 1, 6, 0))] == [False, True, True, False]


@pytest.mark.parametrize("start", ["utc+15", "UTC+2", "cet", "utc+2:60", "utc2", ""])
def test_an_unknown_day_start_is_refused_named_or_stored(tmp_path, start):
    mt5 = FakeMT5()
    with pytest.raises(ex.SafetyStop, match="day start .* refused"):
        sl_blend(mt5, tmp_path, broker_sl=None, day_start=start)
    assert not mt5.inited and list(tmp_path.iterdir()) == []  # refused before connecting
    on(tmp_path, day_start=start)
    with pytest.raises(ex.SafetyStop, match="day start .* refused"):
        sl_blend(mt5, tmp_path, broker_sl=None)
    assert mt5.sent == []


@pytest.mark.parametrize("day_start,says", [("utc+2", "outside"), (None, "KILL (daily)")])
def test_the_days_reference_rolls_at_the_accounts_day_start(tmp_path, day_start, says):
    # Earlier today equity was $105,000: the floor is $100,700. At 22:15 UTC it is already tomorrow at GMT+2, where
    # the new reference is the last reading, $101,000, and the floor $96,700; in Prague it is still today.
    on(tmp_path, broker_sl=False, day={"id": "2026-12-11", "reference": 105_000.0},
       last_obs={"t": "2026-12-11T22:00:00+00:00", "equity": 101_000.0, "balance": 100_000.0})
    mt5 = FakeMT5()
    mt5.acc.equity = 100_600.0
    r = sl_blend(mt5, tmp_path, now=datetime(2026, 12, 11, 22, 15, tzinfo=timezone.utc), broker_sl=None,
                 day_start=day_start)
    assert says in r["status"]


def test_a_daily_halt_expires_when_the_accounts_day_starts(tmp_path):
    on(tmp_path, broker_sl=False, day_start="utc+2")
    (tmp_path / ex.FILES["halt"]).write_text(json.dumps({"kind": "daily", "reason": "test", "until_day": "2026-12-11"}))
    mt5 = FakeMT5()
    r = sl_blend(mt5, tmp_path, now=datetime(2026, 12, 11, 21, 45, tzinfo=timezone.utc), broker_sl=None)
    assert "halted (daily)" in r["status"]  # 23:45 at GMT+2
    r = sl_blend(mt5, tmp_path, now=datetime(2026, 12, 11, 22, 15, tzinfo=timezone.utc), broker_sl=None)
    assert "outside" in r["status"] and not (tmp_path / ex.FILES["halt"]).exists()  # 00:15 at GMT+2; 23:15 in Prague


def test_the_check_before_each_order_uses_the_accounts_day_start(tmp_path):
    # At 15:30 UTC it is already Saturday at GMT+9: today's reference ($105,000) was set this morning, so the floor
    # is $100,700. The first order's fill takes equity to $100,600, and the second order is refused.
    on(tmp_path, broker_sl=False, day_start="utc+9", day={"id": "2026-12-12", "reference": 105_000.0},
       last_obs={"t": "2026-12-11T15:15:00+00:00", "equity": 101_000.0, "balance": 100_000.0})
    mt5 = FakeMT5()
    mt5.acc.equity = 101_000.0

    def drop(m, req):
        m.acc.equity = 100_600.0
        return PASS
    mt5.hook = drop
    with pytest.raises(ex.SafetyStop, match="kill switch is reached before submission"):
        sl_blend(mt5, tmp_path, books=TWO, broker_sl=None)
    assert len(mt5.sent) == 1