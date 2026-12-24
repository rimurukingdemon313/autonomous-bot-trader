"""live/mt5_ftmo_executor.py against an in-memory MT5 demo account (tests/mt5_kit.py). Every scenario fixes a weight,
a balance, the prices and the clock, so the orders that must or must not follow are known before the run."""

from __future__ import annotations

import ast
import csv
import hashlib
import inspect
import json
import subprocess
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


def test_a_state_that_no_copy_can_replace_sends_nothing(tmp_path):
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


def test_nothing_that_adds_is_sent_when_the_state_cannot_be_read_or_written(tmp_path, monkeypatch):
    locked(monkeypatch)
    mt5 = FakeMT5()
    with pytest.raises(ex.SafetyStop, match="without persistence"):
        go(mt5, tmp_path)
    assert mt5.sent == []
    monkeypatch.undo()
    (tmp_path / ex.FILES["state"]).mkdir()
    mt5 = FakeMT5()
    with pytest.raises(ex.SafetyStop):
        go(mt5, tmp_path)
    assert mt5.sent == []


def locked(monkeypatch, tries=10**6):
    """Windows refuses to replace a file another program has open: the next `tries` replacements fail, then it works."""
    real, left = ex.os.replace, [tries]

    def replace(a, b):
        if left[0] > 0:
            left[0] -= 1
            raise PermissionError(5, "Access is denied")
        return real(a, b)
    monkeypatch.setattr(ex.os, "replace", replace)
    return left


# ---------- a state a power cut cannot lose (1.11.0) ----------

def zeros(root, *keys):
    """What a hard reset can leave of a file that was just written: its size, and nothing in it."""
    for key in keys:
        f = Path(root) / ex.FILES[key]
        f.write_bytes(b"\x00" * f.stat().st_size)


def kinds(root):
    return [json.loads(x)["kind"] for x in (Path(root) / ex.FILES["journal"]).read_text().splitlines()]


def test_a_damaged_state_is_replaced_by_its_copy_and_the_kill_switch_works(tmp_path):
    mt5 = FakeMT5()
    go(mt5, tmp_path)
    assert mt5.positions
    zeros(tmp_path, "state")
    mt5.acc.equity = 96_200.0  # the day's floor
    r = go(mt5, tmp_path, now=FRI + timedelta(minutes=15))
    assert r["status"].startswith("KILL (daily)") and mt5.positions == [] and "state_restored" in kinds(tmp_path)
    assert json.loads((tmp_path / ex.FILES["state"]).read_text())["initial_balance"] == 100_000.0  # whole again


def test_the_copy_keeps_the_days_reference_that_the_start_record_does_not(tmp_path):
    mt5 = FakeMT5()
    mt5.acc.equity = 101_000.0  # the day's reference: today's floor is $97,200, not $96,200
    go(mt5, tmp_path)
    zeros(tmp_path, "state")
    mt5.acc.equity = 97_200.0
    assert go(mt5, tmp_path, now=FRI + timedelta(minutes=15))["status"].startswith("KILL (daily)")


@pytest.mark.parametrize("how", ["damaged", "deleted"])
def test_the_initial_balance_is_never_taken_from_the_account_again(tmp_path, how):
    mt5 = FakeMT5()
    go(mt5, tmp_path)
    if how == "damaged":
        zeros(tmp_path, "state", "backup")
    else:
        (tmp_path / ex.FILES["state"]).unlink()
        (tmp_path / ex.FILES["backup"]).unlink()
    mt5.acc.balance = mt5.acc.equity = 94_000.0  # taken from here, the total floor would fall from $92,000 to $86,480
    r = go(mt5, tmp_path, now=MON, B=book(last="2026-12-11", today="2026-12-12"))
    state = json.loads((tmp_path / ex.FILES["state"]).read_text())
    assert state["initial_balance"] == 100_000.0 and state["strategy"] == "AEGIS_SAFE" and "KILL" not in r["status"]
    mt5.acc.equity = 92_000.0
    assert go(mt5, tmp_path, now=MON + timedelta(minutes=15))["status"].startswith("KILL (total)")


def test_the_start_record_wins_over_a_changed_initial_balance(tmp_path):
    mt5 = FakeMT5()
    go(mt5, tmp_path)
    f = tmp_path / ex.FILES["state"]
    f.write_text(json.dumps({**json.loads(f.read_text()), "initial_balance": 94_000.0}))
    go(mt5, tmp_path, now=FRI + timedelta(minutes=15))
    assert json.loads(f.read_text())["initial_balance"] == 100_000.0 and "initial_restored" in kinds(tmp_path)


def test_every_state_is_on_the_disk_before_it_takes_the_old_ones_place(tmp_path, monkeypatch):
    calls = []
    fsync, replace = ex.os.fsync, ex.os.replace
    monkeypatch.setattr(ex.os, "fsync", lambda fd: (calls.append("fsync"), fsync(fd))[1])
    monkeypatch.setattr(ex.os, "replace", lambda a, b: (calls.append(Path(b).name), replace(a, b))[1])
    go(FakeMT5(), tmp_path)
    assert calls[:8] == ["fsync", "ftmo_account.json", "fsync", "ftmo_state.json", "fsync", "ftmo_state.bak.json",
                         "fsync", "ftmo_start.json"]
    assert calls[0::2] == ["fsync"] * (len(calls) // 2)  # each file, every time
    later = calls[8:]
    assert later.count("ftmo_state.json") == later.count("ftmo_state.bak.json") > 0
    assert "ftmo_start.json" not in later and "ftmo_account.json" not in later  # these two are written once


def test_a_file_another_program_holds_for_a_moment_is_written_all_the_same(tmp_path, monkeypatch):
    left = locked(monkeypatch, tries=9)
    mt5 = FakeMT5()
    assert go(mt5, tmp_path)["status"].startswith("rebalanced") and left == [0]
    assert (tmp_path / ex.FILES["state"]).exists()


def test_a_state_that_stops_being_writable_stops_the_next_opening(tmp_path, monkeypatch):
    mt5 = FakeMT5()

    def hook(m, req):
        if len(m.sent) == 1:
            locked(monkeypatch)  # from the first fill on
        return PASS
    mt5.hook = hook
    with pytest.raises(ex.SafetyStop, match="without persistence"):
        go(mt5, tmp_path)
    assert len(mt5.sent) == 1


def test_a_read_that_fails_for_a_moment_is_asked_again(tmp_path):
    mt5 = FakeMT5()
    mt5.blind = 2
    assert go(mt5, tmp_path)["status"].startswith("rebalanced")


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


def three(root, **state):
    """An account with three open positions that has just lost 4% today: past the default daily floor, $96,200."""
    started(root, **{"day": {"id": "2026-12-11", "reference": 100_000.0}, "executed_session": "2026-12-10", **state})
    mt5 = FakeMT5()
    tickets = {"BTCUSD": mt5.hold("BTCUSD", 0.2, profit=-500.0), "USOIL.cash": mt5.hold("USOIL.cash", -5.0, profit=-4_300.0),
               "US100.cash": mt5.hold("US100.cash", 1.0, profit=800.0)}
    mt5.acc.equity = 96_000.0
    return mt5, tickets


def test_a_close_without_an_answer_does_not_keep_the_others_open(tmp_path):
    mt5, t = three(tmp_path)
    mt5.hook = lambda m, req: None if req["symbol"] == "BTCUSD" else PASS  # bitcoin's server never answers
    r = go(mt5, tmp_path)
    assert [p.symbol for p in mt5.positions] == ["BTCUSD"]
    assert "KILL (daily)" in r["status"] and "STILL OPEN: 1 positions, the next run goes on" in r["status"]
    assert [s["position"] for s in mt5.sent].count(t["BTCUSD"]) == ex.CLOSE_TRIES
    assert [s["position"] for s in mt5.sent][:3] == [t["US100.cash"], t["BTCUSD"], t["USOIL.cash"]]  # the profit first
    mt5.hook = None
    r = go(mt5, tmp_path, now=FRI + timedelta(minutes=15))
    assert mt5.positions == [] and "halted (daily)" in r["status"] and "STILL OPEN" not in r["status"]


def test_a_close_done_although_its_answer_was_lost_is_not_asked_again(tmp_path):
    mt5, _ = three(tmp_path)
    mt5.hook = lambda m, req: (m.fill(req), None)[1] if len(m.sent) == 1 else PASS
    r = go(mt5, tmp_path)
    assert mt5.positions == [] and len(mt5.sent) == 3 and "STILL OPEN" not in r["status"]


def test_an_unreadable_account_between_two_closes_does_not_stop_the_kill_switch(tmp_path):
    for blind in (3, ex.READ_TRIES + 2):  # asked again at once; and past that, asked again on the next pass
        root = tmp_path / str(blind)
        root.mkdir()
        mt5, _ = three(root)

        def hook(m, req, n=blind):
            if len(m.sent) == 1:
                m.blind = n
            return PASS
        mt5.hook = hook
        assert go(mt5, root)["status"].startswith("KILL (daily)") and mt5.positions == []


def test_a_locked_file_never_holds_the_kill_switch_back(tmp_path, monkeypatch):
    mt5, _ = three(tmp_path)
    locked(monkeypatch)  # neither the state nor the halt can be written
    r = go(mt5, tmp_path)
    assert mt5.positions == [] and "KILL (daily)" in r["status"]
    assert "ftmo_halt.json could not be written: the next run decides again" in r["status"]
    monkeypatch.undo()
    mt5.acc.balance = mt5.acc.equity  # the loss is closed; the floor is still where it was
    assert "KILL (daily)" in go(mt5, tmp_path, now=FRI + timedelta(minutes=15))["status"]
    assert json.loads((tmp_path / ex.FILES["halt"]).read_text())["kind"] == "daily"


def test_a_journal_that_cannot_be_written_stops_openings_and_never_a_close(tmp_path):
    (tmp_path / ex.FILES["journal"]).mkdir()
    mt5, _ = three(tmp_path)
    assert go(mt5, tmp_path)["status"].startswith("KILL (daily)") and mt5.positions == []
    root = tmp_path / "opening"
    (root / ex.FILES["journal"]).mkdir(parents=True)
    fresh = FakeMT5()
    with pytest.raises(ex.SafetyStop, match="ftmo_journal.jsonl cannot be written"):
        go(fresh, root)
    assert fresh.sent == []


def test_a_partly_filled_close_goes_on_until_the_position_is_gone(tmp_path):
    mt5, t = three(tmp_path)

    def hook(m, req):
        if req.get("position") == t["USOIL.cash"] and req["volume"] > 1.0:
            m.fill(dict(req, volume=2.0))
            return NS(retcode=10010, price=req["price"], volume=2.0)  # done partially
        return PASS
    mt5.hook = hook
    go(mt5, tmp_path)
    assert mt5.positions == [] and [s["volume"] for s in mt5.sent if s["symbol"] == "USOIL.cash"] == [5.0, 3.0, 1.0]


@pytest.mark.parametrize("sym", ["US100.cash", "USOIL.cash"])  # the first one to be closed, and the last
def test_a_market_without_a_price_does_not_keep_the_others_open(tmp_path, sym):
    mt5, _ = three(tmp_path)
    tick = mt5.ticks[sym]
    was, tick.bid, tick.ask = (tick.bid, tick.ask), 0.0, 0.0
    r = go(mt5, tmp_path)
    assert [p.symbol for p in mt5.positions] == [sym] and "STILL OPEN: 1 positions" in r["status"]
    assert sym not in [s["symbol"] for s in mt5.sent]  # nothing is asked for at a price of zero
    tick.bid, tick.ask = was
    assert "STILL OPEN" not in go(mt5, tmp_path, now=FRI + timedelta(minutes=15))["status"] and mt5.positions == []


def test_an_unexpected_error_at_one_close_does_not_keep_the_others_open(tmp_path):
    mt5, _ = three(tmp_path)

    def hook(m, req):
        if req["symbol"] == "US100.cash":  # the first one to be closed
            raise ZeroDivisionError("nobody thought of this")
        return PASS
    mt5.hook = hook
    r = go(mt5, tmp_path)
    assert [p.symbol for p in mt5.positions] == ["US100.cash"] and "STILL OPEN: 1 positions" in r["status"]


def test_a_closed_market_is_asked_once_a_run_and_the_rest_is_closed(tmp_path):
    mt5, t = three(tmp_path)
    mt5.hook = lambda m, req: NS(retcode=10018, comment="Market closed") if req["symbol"] == "USOIL.cash" else PASS
    r = go(mt5, tmp_path)
    assert [p.ticket for p in mt5.positions] == [t["USOIL.cash"]] and "STILL OPEN: 1" in r["status"]
    assert [s["symbol"] for s in mt5.sent].count("USOIL.cash") == 1


def test_closing_gives_up_for_this_run_after_two_minutes(tmp_path):
    mt5, _ = three(tmp_path)
    mt5.hook = lambda m, req: None
    now = [0.0]

    def clock():
        now[0] += 50.0  # each look at the clock finds it 50 seconds further on
        return now[0]
    r = ex.run(mt5, "AEGIS_SAFE", FRI, tmp_path, fetch=lambda u: json.dumps(book()).encode(), sleep=lambda s: None,
               out=lambda s: None, clock=clock)
    assert "STILL OPEN: 3" in r["status"] and len(mt5.sent) == 6  # two passes, not CLOSE_TRIES of them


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


def test_an_opening_that_is_rejected_is_not_retried_in_the_session(tmp_path):
    mt5 = FakeMT5()
    mt5.hook = lambda m, req: NS(retcode=10019, price=0.0, volume=0.0) if req["symbol"] == "USOIL.cash" else PASS
    go(mt5, tmp_path)
    n = len(mt5.sent)
    assert "already executed" in go(mt5, tmp_path, now=FRI + timedelta(minutes=15))["status"]
    assert len(mt5.sent) == n and mt5.net("USOIL.cash") == 0


@pytest.mark.parametrize("retcode", [10004, 10006, 10018, 10021])  # requote, rejected, market closed, no quotes
def test_a_close_that_is_rejected_is_tried_again_in_the_window(tmp_path, retcode):
    started(tmp_path)
    mt5 = FakeMT5()
    mt5.hold("USOIL.cash", 5.0)  # the record is short: this position must go
    mt5.hook = lambda m, req: NS(retcode=retcode) if "position" in req else PASS
    r = go(mt5, tmp_path)
    assert mt5.net("USOIL.cash") == 5.0 and not r["complete"]  # and the short is not opened on top of it
    assert any("USOIL.cash: its close was not done" in n for n in r["notes"])
    mt5.hook = None
    assert go(mt5, tmp_path, now=FRI + timedelta(minutes=15))["complete"] and mt5.net("USOIL.cash") == -3.38
    assert "already executed" in go(mt5, tmp_path, now=FRI + timedelta(minutes=30))["status"]


def test_a_close_filled_in_part_is_finished_before_the_other_side_is_opened(tmp_path):
    started(tmp_path)
    mt5 = FakeMT5()
    mt5.hold("USOIL.cash", 5.0)  # the record is short: this position must go

    def hook(m, req):
        if len(m.sent) == 1:
            m.fill(dict(req, volume=2.0))
            return NS(retcode=10010, price=req["price"], volume=2.0)
        return PASS
    mt5.hook = hook
    r = go(mt5, tmp_path)
    oil = [(p.type, p.volume) for p in mt5.positions if p.symbol == "USOIL.cash"]
    assert oil == [(0, 3.0)] and not r["complete"]  # the rest of the long, and no short beside it
    assert go(mt5, tmp_path, now=FRI + timedelta(minutes=15))["complete"] and mt5.net("USOIL.cash") == -3.38


def test_a_market_without_a_quote_is_tried_again_in_the_window_when_it_matters(tmp_path):
    started(tmp_path)
    mt5 = FakeMT5()
    mt5.hold("USOIL.cash", 5.0)
    quote = mt5.ticks.pop("USOIL.cash")
    assert not go(mt5, tmp_path)["complete"] and mt5.net("USOIL.cash") == 5.0
    mt5.ticks["USOIL.cash"] = quote
    gold = mt5.ticks.pop("XAUUSD")  # neither held nor wanted: nothing waits for it
    assert go(mt5, tmp_path, now=FRI + timedelta(minutes=15))["complete"] and mt5.net("USOIL.cash") == -3.38
    assert gold is not None


# ---------- the closed balance (1.11.0): some firms count closed trades only, CTI by its own pages ----------

def test_a_reduction_closes_the_most_profitable_ticket_first(tmp_path):
    started(tmp_path)
    mt5 = FakeMT5()
    winner = mt5.hold("USOIL.cash", 2.0, profit=400.0)
    loser = mt5.hold("USOIL.cash", 3.0, profit=-600.0)  # the newer one
    go(mt5, tmp_path, B=book(weights={"USO": 0.18}))  # $18,000 at $6,000 a lot: 3 lots of the 5 stay
    assert [(s["position"], s["volume"]) for s in mt5.sent] == [(winner, 2.0)] and mt5.acc.balance == 100_400.0
    assert [p.ticket for p in mt5.positions] == [loser]


def test_profits_are_closed_before_losses_and_both_before_anything_is_added(tmp_path):
    started(tmp_path)
    mt5 = FakeMT5()
    loser = mt5.hold("BTCUSD", 0.10, profit=-500.0)
    winner = mt5.hold("XAUUSD", 0.05, profit=700.0)
    go(mt5, tmp_path, B=book(weights={"USO": -0.18}))
    assert [(s["symbol"], s.get("position")) for s in mt5.sent] == [("XAUUSD", winner), ("BTCUSD", loser),
                                                                    ("USOIL.cash", None)]


def offset(root, oil=-5_000.0, btc=5_000.0, sl=True, **state):
    """Oil is $5,000 down and bitcoin $5,000 up: equity and the closed balance are both the initial $100,000."""
    on(root, **state)
    mt5 = FakeMT5()
    tickets = (mt5.hold("USOIL.cash", -5.0, profit=oil, sl=67.0 if sl else 0.0),
               mt5.hold("BTCUSD", 0.2, profit=btc, sl=80_000.0 if sl else 0.0))
    return mt5, tickets


def test_open_profit_is_banked_when_the_losses_alone_would_take_the_closed_balance_past_its_floor(tmp_path):
    mt5, (oil, btc) = offset(tmp_path, oil=-3_500.0, btc=3_500.0, sl=False, broker_sl=False)
    closed = []
    mt5.hook = lambda m, req: closed.append(m.acc.balance) or PASS
    r = sl_blend(mt5, tmp_path, books=TWO, broker_sl=None)
    # Reduced to the record's sizes, what is left of oil would lose $5,206 at its stop while bitcoin stays open: the
    # closed balance would be $95,200, past its floor ($95,700) by more than CLOSED_SLACK. The whole book is closed,
    # the profit first, and opened again at those sizes: the closed balance is the equity again.
    assert [s.get("position") for s in mt5.sent] == [btc, oil, None, None]
    assert closed + [mt5.acc.balance] == [100_000.0, 103_500.0, 100_000.0, 100_000.0, 100_000.0]
    assert (mt5.net("BTCUSD"), mt5.net("USOIL.cash")) == (0.11, -3.33) and all(p.profit == 0.0 for p in mt5.positions)
    assert r["status"].startswith("rebalanced session 2026-12-10: 2 of 2 orders done") and "BANKED" in r["status"]
    assert [x["event"] for x in rows(tmp_path)] == ["BANK", "REBALANCE"] and r["complete"]
    assert not (tmp_path / ex.FILES["halt"]).exists() and len(orders(tmp_path, "BANK")) == len(orders(tmp_path)) == 2


@pytest.mark.parametrize("oil,btc", [(-500.0, 500.0), (-5_000.0, -200.0)])  # small; and no profit left to bank
def test_the_book_is_not_banked_without_need(tmp_path, oil, btc):
    mt5, _ = offset(tmp_path, oil=oil, btc=btc, sl=False, broker_sl=False)
    mt5.acc.equity = 100_000.0 + oil + btc if btc > 0 else 100_000.0
    sl_blend(mt5, tmp_path, books=TWO, broker_sl=None)
    assert [x["event"] for x in rows(tmp_path)] == ["REBALANCE"] and all("position" in s for s in mt5.sent)


def test_what_is_about_to_be_opened_counts_in_the_closed_balance(tmp_path):
    # $3,000 of losses were closed today and bitcoin is $3,000 up. Oil is about to be sold: at its stop it would take
    # the closed balance to about $94,100, past its floor ($95,700), so bitcoin's profit is banked first.
    on(tmp_path, broker_sl=False, day={"id": "2026-12-11", "reference": 100_000.0, "balance": 100_000.0})
    mt5 = FakeMT5(balance=97_000.0)
    mt5.acc.equity = 100_000.0
    btc = mt5.hold("BTCUSD", 0.11, profit=3_000.0)
    sl_blend(mt5, tmp_path, books=TWO, broker_sl=None)
    assert [x["event"] for x in rows(tmp_path)] == ["BANK", "REBALANCE"] and mt5.sent[0]["position"] == btc
    assert mt5.acc.balance == 100_000.0 and (mt5.net("BTCUSD"), mt5.net("USOIL.cash")) == (0.11, -3.33)


NOON = datetime(2026, 12, 11, 12, 0, tzinfo=timezone.utc)  # outside the rebalance window


def test_between_rebalances_the_stops_already_placed_are_what_is_counted(tmp_path):
    # Oil, -$1,500, would lose 5 x 100 x (67.00 - 60.006) = $3,497 more at its stop: with bitcoin's $3,000 profit still
    # open the closed balance would be $95,003, past its floor ($95,700) by more than CLOSED_LATE.
    mt5, (oil, btc) = offset(tmp_path, oil=-1_500.0, btc=3_000.0, executed_session="2026-12-10")
    mt5.acc.equity = 101_500.0
    r = sl_blend(mt5, tmp_path, books=TWO, now=NOON, broker_sl=None)
    assert "outside" in r["status"] and "BANKED: the losing positions, closed at their stops while the winners stay " \
        "open, would take the closed balance to 95,003.00, past its floor 95,700.00" in r["status"]
    assert [s["position"] for s in mt5.sent] == [btc, oil] and mt5.positions == []
    assert not (tmp_path / ex.FILES["halt"]).exists() and state(tmp_path)["executed_session"] is None
    sl_blend(mt5, tmp_path, books=TWO, broker_sl=None)  # 15:30: the same session's book is opened again
    assert mt5.net("USOIL.cash") < 0 < mt5.net("BTCUSD") and all(p.sl for p in mt5.positions)


def test_the_closed_balance_is_watched_without_broker_stops_too(tmp_path):
    for oil, banked in ((-4_600.0, False), (-5_000.0, True)):  # closed now, oil alone would leave $95,400 or $95,000
        root = tmp_path / f"{oil:.0f}"
        root.mkdir()
        mt5, _ = offset(root, oil=oil, btc=-oil, sl=False, broker_sl=False, executed_session="2026-12-10")
        assert ("BANKED" in sl_blend(mt5, root, books=TWO, now=NOON, broker_sl=None)["status"]) is banked
        assert (mt5.positions == []) is banked


def test_a_nearer_stop_needs_no_banking(tmp_path):
    mt5, (oil, _) = offset(tmp_path, oil=-1_500.0, btc=3_000.0, executed_session="2026-12-10")
    mt5.pos(oil).sl = 65.0  # $2,497 from here: $96,003, above the floor
    mt5.acc.equity = 101_500.0
    sl_blend(mt5, tmp_path, books=TWO, now=NOON, broker_sl=None)
    assert mt5.sent == []


def test_the_losers_wait_while_a_winners_market_is_closed(tmp_path):
    mt5, (oil, btc) = offset(tmp_path, oil=5_000.0, btc=-5_000.0, executed_session="2026-12-10")
    mt5.hook = lambda m, req: NS(retcode=10018) if req["symbol"] == "USOIL.cash" else PASS
    r = sl_blend(mt5, tmp_path, books=TWO, now=NOON, broker_sl=None)
    # closing bitcoin first would itself put the closed balance at $95,000: nothing but the winner is asked for
    assert [s["position"] for s in mt5.sent] == [oil] and len(mt5.positions) == 2 and mt5.acc.balance == 100_000.0
    assert "1 could not be closed yet, tried again in an hour" in r["status"]
    sl_blend(mt5, tmp_path, books=TWO, now=NOON + timedelta(minutes=45), broker_sl=None)
    assert len(mt5.sent) == 1
    mt5.hook = None
    sl_blend(mt5, tmp_path, books=TWO, now=NOON + timedelta(minutes=60), broker_sl=None)
    assert [s["position"] for s in mt5.sent] == [oil, oil, btc] and mt5.positions == []
    assert "bank_retry" not in state(tmp_path)


def test_the_closed_floor_starts_from_the_days_closed_balance_not_from_its_reference(tmp_path):
    # $6,000 of open profit at the day's start: the reference is $106,000 and its floor $101,700, above the closed
    # balance. The closed balance is measured from its own start, $100,000, so nothing is wrong.
    mt5, _ = offset(tmp_path, oil=2_000.0, btc=4_000.0, executed_session="2026-12-10",
                    day={"id": "2026-12-11", "reference": 106_000.0, "balance": 100_000.0})
    mt5.acc.equity = 106_000.0
    sl_blend(mt5, tmp_path, books=TWO, now=NOON, broker_sl=None)
    assert mt5.sent == [] and ex.closed_floor(state(tmp_path), -0.043, -0.094) == 95_700.0


@pytest.mark.parametrize("day,closed", [
    ({"id": "2026-12-10", "reference": 99_000.0, "balance": 99_000.0}, 98_000.0),  # a new day: the previous day's last
    ({"id": "2026-12-11", "reference": 99_000.0}, 98_000.0),  # a day that 1.10 began kept no closed balance
    ({"id": "2026-12-11", "reference": 99_000.0, "balance": 97_500.0}, 97_500.0),  # the same day: it stays
])
def test_the_days_first_closed_balance_is_kept(day, closed):
    st = {"initial_balance": 100_000.0, "day": day, "last_obs": {"t": "", "equity": 98_500.0, "balance": 98_000.0}}
    ex.kill_status(st, NS(balance=97_000.0, equity=98_600.0), FRI)
    assert st["day"]["balance"] == closed


def test_a_dry_run_says_it_would_bank_and_sends_nothing(tmp_path):
    mt5, _ = offset(tmp_path)
    printed = []
    sl_blend(mt5, tmp_path, books=TWO, dry=True, printed=printed, broker_sl=None)
    assert mt5.sent == [] and any("would bank the open profit" in x for x in printed)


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


def test_a_profiles_stop_reached_between_two_orders_closes_everything_at_once(tmp_path):
    started(tmp_path, day={"id": "2026-12-11", "reference": 100_000.0})
    mt5 = FakeMT5()

    def drop(m, req):
        m.acc.equity = 96_500.0  # beyond the profile's -3.4%, short of the default -3.8%
        return PASS
    mt5.hook = drop
    r = prof(mt5, tmp_path, "phase1")
    # bitcoin is sold and equity falls past the stop: oil is not sold, and bitcoin is closed in this same run
    assert r["status"].startswith("KILL (daily)") and mt5.positions == []
    assert [(s["symbol"], s.get("position")) for s in mt5.sent] == [("BTCUSD", None), ("BTCUSD", 5001)]
    assert json.loads((tmp_path / ex.FILES["halt"]).read_text())["kind"] == "daily"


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
                                                    "fp_phase2_balanced": 1.30, "cti_phase1": 1.80, "cti_phase2": 1.30}
    assert {k: v["plock"] for k, v in P.items()} == {"fp_phase1": (0.060, 1.50), "fp_phase2": (0.035, 1.30),
                                                     "fp_funded_fast": None, "fp_funded_safe": None,
                                                     "fp_phase1_balanced": (0.060, 1.50),
                                                     "fp_phase2_balanced": (0.035, 1.00),
                                                     "cti_phase1": (0.060, 1.50), "cti_phase2": (0.035, 1.00)}
    assert {k: v["target"] for k, v in P.items()} == {"fp_phase1": 0.08, "fp_phase2": 0.05, "fp_funded_fast": None,
                                                      "fp_funded_safe": None, "fp_phase1_balanced": 0.08,
                                                      "fp_phase2_balanced": 0.05, "cti_phase1": 0.10,
                                                      "cti_phase2": 0.05}
    assert all((v["daily"], v["total"], v["ceiling"]) == (-0.043, -0.094, 0.0145) for v in P.values())
    assert P["fp_phase1"]["shield"] == P["fp_phase2"]["shield"] == ex.FP_GUARD
    assert P["fp_phase1_balanced"]["shield"] == P["fp_phase2_balanced"]["shield"] == ex.FP_GUARD
    assert P["fp_funded_fast"]["shield"] == P["fp_funded_safe"]["shield"] == ex.FP_FUNDED_SHIELD
    assert ex.BLENDS == {BLEND: (("AEGIS_SAFE", 0.5), ("HYDRA_V2_SAFE", 0.5))}
    assert sorted(ex.BLEND_MARKETS) == ["GLD", "IBIT", "QQQ", "SLV", "SPY", "USO"]
    assert (ex.VOL_DAYS, ex.COLD_MULT) == (20, 1.00)
    assert ex.ALL_PROFILES == {**ex.PROFILES, **P, **ex.BF_PROFILES}
    assert set(ex.PROFILES) == {"phase1", "phase2", "funded"}
    assert {k for k, v in ex.PROFILE_OWNER.items() if v == BLEND} == set(P) | set(ex.BF_PROFILES)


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


# ---------- City Traders Imperium's profiles (1.11.0) ----------

def test_ctis_phase_1_asks_for_10_percent_and_no_other_profile_changes(tmp_path):
    P = ex.FP_PROFILES
    for cti, base, target in (("cti_phase1", "fp_phase1_balanced", 0.10), ("cti_phase2", "fp_phase2_balanced", 0.05)):
        # the balanced pair's size, guard, stops and PLock, and what CTI asks of every account
        assert P[cti] == {**P[base], "target": target, "settings": {"broker_sl": True, "day_start": "ny-close,utc+2"}}
    assert (P["fp_phase1_balanced"]["target"], P["fp_phase1"]["target"]) == (0.08, 0.08)
    for equity, locked in ((108_200.0, False), (110_199.0, False), (110_200.0, True)):  # +10%, plus 0.2% to close
        root = tmp_path / f"{equity:.0f}"
        root.mkdir()
        started(root, strategy=BLEND)
        mt5 = FakeMT5()
        mt5.acc.equity = equity
        r = blend(mt5, root, profile="cti_phase1")
        assert r["status"].startswith("TARGET REACHED") is locked, (equity, r["status"])


# ---------- broker-side stops and the trading day's start (1.10.0; from 1.11.0 the stop is inside the order) ----------

TWO = two({"USO": -0.20, "IBIT": 0.10}, {"USO": -0.20, "IBIT": 0.10})  # the blend: oil -0.20 and bitcoin +0.10
DEAL, SLTP = FakeMT5.TRADE_ACTION_DEAL, FakeMT5.TRADE_ACTION_SLTP


def sl_blend(mt5, root, now=FRI, books=None, broker_sl=True, day_start=None, dry=False, printed=None, slept=None,
             strategy=BLEND, profile="fp_phase1_balanced", clock=lambda: 0.0):
    B = two(*OIL) if books is None else books  # the clock stands still: a wait counts for what it was asked to be
    return ex.run(mt5, strategy, now, root, dry_run=dry, fetch=lambda u: json.dumps(B[u]).encode(),
                  sleep=(slept.append if slept is not None else (lambda s: None)),
                  out=(printed.append if printed is not None else (lambda s: None)), profile=profile,
                  broker_sl=broker_sl, day_start=day_start, clock=clock)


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


def orders(root, event="REBALANCE"):
    """The orders of the last row of that kind in the log."""
    return json.loads([x for x in rows(root) if x["event"] == event][-1]["orders"])


def refusing(retcode):
    """A broker that opens positions without the stop inside the order, and answers every stop request this way."""
    mt5 = FakeMT5()
    mt5.takes_sl = False
    mt5.hook = lambda m, req: NS(retcode=retcode, comment="") if req["action"] == SLTP else PASS
    return mt5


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
    assert p.volume == 3.33 and p.sl == 72.91 and actions(mt5) == [DEAL]  # born with it: nothing else was asked for
    assert mt5.sent[0]["sl"] == 72.91
    assert "broker stops on 1 of 1 positions (USOIL.cash 21.5% from the price" in r["status"]
    assert "floor 95,700.00" in rows(tmp_path)[-1]["notes"]
    assert [(x["from"], x["to"]) for x in journal(tmp_path) if x["kind"] == "setting"] == [(False, True)]
    assert state(tmp_path)["stops_day"] == "2026-12-11"


def test_each_order_carries_its_stop_and_together_they_land_on_the_floor(tmp_path):
    mt5 = FakeMT5()
    bars(mt5, "USOIL.cash", alt(0.01))
    bars(mt5, "BTCUSD", alt(0.03))  # three times oil's daily volatility
    sl_blend(mt5, tmp_path, books=TWO)  # 1.80x: oil 6.0 lots short, bitcoin 0.2 long
    # Each order leaves with its stop at the level of the book about to be held, k x its own volatility away:
    # bitcoin 14.33% (77,092.04), oil 4.78% (62.87). Nothing has to be moved after.
    assert actions(mt5) == [DEAL, DEAL] and [s["sl"] for s in mt5.sent] == [77_092.04, 62.87]
    oil = next(p for p in mt5.positions if p.symbol == "USOIL.cash")
    btc = next(p for p in mt5.positions if p.symbol == "BTCUSD")
    assert (oil.volume, oil.sl, btc.volume, btc.sl) == (6.0, 62.87, 0.2, 77_092.04)
    loss = 6.0 * (oil.sl - 60.006) * 100 + 0.2 * (89_991.0 - btc.sl)  # every stop reached at once
    assert 4_290.0 < loss <= 4_300.0  # the room above the floor, never more
    assert (89_991.0 - btc.sl) / 89_991.0 == pytest.approx(3 * (oil.sl - 60.006) / 60.006, rel=0.01)


def test_the_stops_already_there_make_room_before_anything_is_opened(tmp_path):
    on(tmp_path)
    mt5 = FakeMT5()
    mt5.hold("USOIL.cash", -3.33, sl=72.91)  # alone, its stop takes the whole room above the floor
    at_risk = []

    def hook(m, req):
        if req["action"] == DEAL:  # what every stop, the new order's included, would lose together
            at_risk.append(sum(p.volume * abs(p.sl - 60.006) * 100 for p in m.positions) + req["volume"] *
                           (89_991.0 - req["sl"]))
        return PASS
    mt5.hook = hook
    sl_blend(mt5, tmp_path, books=TWO)  # oil stays as it is, bitcoin is added
    assert actions(mt5) == [SLTP, DEAL] and [s["symbol"] for s in mt5.sent] == ["USOIL.cash", "BTCUSD"]
    assert len(at_risk) == 1 and 4_290.0 < at_risk[0] <= 4_300.0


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


def test_a_missing_stop_is_set_before_the_others_move(tmp_path):
    on(tmp_path, stops_day="2026-12-10")  # yesterday's stops: today's are due
    mt5 = FakeMT5()
    old = mt5.hold("BTCUSD", 0.1, sl=50_000.0)
    bare = mt5.hold("USOIL.cash", -3.33)
    sl_blend(mt5, tmp_path, now=datetime(2026, 12, 11, 12, 0, tzinfo=timezone.utc), broker_sl=None)
    assert [s["position"] for s in mt5.sent] == [bare, old] and all(p.sl for p in mt5.positions)


THU = datetime(2026, 12, 10, 15, 30, tzinfo=timezone.utc)  # no closure ahead; the records have booked Wednesday
THU_OIL = two(*OIL, last=("2026-12-09", "2026-12-09"), today=("2026-12-10", "2026-12-10"))


def test_every_stop_moves_to_the_new_days_level_once_a_day(tmp_path):
    mt5 = FakeMT5()
    sl_blend(mt5, tmp_path, now=THU, books=THU_OIL)  # 3.33 lots short, stop 72.91
    (p,) = mt5.positions
    mt5.acc.equity = 101_000.0
    sl_blend(mt5, tmp_path, now=THU + timedelta(minutes=15), books=THU_OIL)  # the same day: the stop stays
    assert actions(mt5) == [DEAL] and p.sl == 72.91
    mt5.acc.equity = 100_500.0
    sl_blend(mt5, tmp_path, now=datetime(2026, 12, 10, 23, 15, tzinfo=timezone.utc))  # 00:15 in Prague: a new day
    # the new reference is the last reading, $101,000: the floor $96,700, the room $3,800, the stop 71.41
    assert actions(mt5) == [DEAL, SLTP] and p.sl == 71.41
    assert state(tmp_path)["stops_day"] == "2026-12-11" and rows(tmp_path)[-1]["event"] == "STOPS"
    sl_blend(mt5, tmp_path, now=datetime(2026, 12, 10, 23, 30, tzinfo=timezone.utc))
    assert len(mt5.sent) == 2


def test_after_a_rebalance_that_only_reduces_every_stop_moves_to_the_new_book(tmp_path):
    on(tmp_path)
    mt5 = FakeMT5()
    t = mt5.hold("USOIL.cash", -6.0, sl=67.17)  # 6.0 lots: the room spread over $36,003.60
    sl_blend(mt5, tmp_path)  # the record now wants 3.33 lots: part of the position is closed, nothing opened
    assert mt5.pos(t).volume == 3.33 and mt5.pos(t).sl == 72.91 and actions(mt5) == [DEAL, SLTP]
    assert "broker stops on 1 of 1 positions" in rows(tmp_path)[-1]["notes"]


def test_a_position_that_takes_no_stop_is_closed(tmp_path):
    mt5 = refusing(10013)
    slept = []
    r = sl_blend(mt5, tmp_path, books=TWO, slept=slept)
    # bitcoin is opened without its stop and three requests for one are refused: it is closed, and oil is not opened
    assert actions(mt5) == [DEAL, SLTP, SLTP, SLTP, DEAL] and mt5.positions == []
    assert mt5.sent[-1]["position"] == 5001 and slept == [ex.STOP_POLL_S] * 5
    assert "NO STOP, CLOSED: BTCUSD #5001 took no stop (retcode 10013), so it was closed" in r["status"]
    assert "UNPROTECTED" not in r["status"] and any("nothing more is opened" in n for n in r["notes"])
    assert [x["id"] for x in journal(tmp_path) if x["kind"] == "intent"][-1] == "S1:5001"
    n = len(mt5.sent)  # not opened and closed again every 15 minutes: each try would cost a spread
    assert "already executed" in sl_blend(mt5, tmp_path, books=TWO, now=FRI + timedelta(minutes=15))["status"]
    assert len(mt5.sent) == n


def test_a_position_that_takes_no_stop_and_cannot_be_closed_is_reported(tmp_path):
    mt5 = refusing(10027)
    algo_off = NS(retcode=10027, comment="AutoTrading disabled by client")
    mt5.hook = lambda m, req: algo_off if req["action"] == SLTP or "position" in req else PASS
    r = sl_blend(mt5, tmp_path)
    # after its fill, and again at the end of the run: three tries at the stop, then CLOSE_TRIES at the close
    assert mt5.net("USOIL.cash") == -3.33
    assert actions(mt5) == [DEAL] + ([SLTP] * 3 + [DEAL] * ex.CLOSE_TRIES) * 2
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


def test_a_stop_request_without_an_answer_is_made_again_while_the_broker_shows_none(tmp_path):
    # The broker opened the position without the stop inside the order, and the connection fails for the first two
    # requests. The broker's list is read before each new one: it shows no stop, so asking again is no guess.
    mt5 = refusing(10031)
    mt5.hook = lambda m, req: NS(retcode=10031) if req["action"] == SLTP and actions(m).count(SLTP) < 3 else PASS
    slept = []
    r = sl_blend(mt5, tmp_path, slept=slept)
    (p,) = mt5.positions
    assert actions(mt5) == [DEAL, SLTP, SLTP, SLTP] and p.sl == 72.91 and sum(slept) == 3 * ex.STOP_POLL_S
    assert "broker stops on 1 of 1 positions" in r["status"]
    assert "UNPROTECTED" not in r["status"] and "CLOSED" not in r["status"]
    assert orders(tmp_path)[0]["stop_after_s"] == 3.0 and state(tmp_path)["stops_day"] == "2026-12-11"


def test_a_position_still_without_a_stop_after_45_seconds_is_closed(tmp_path):
    mt5 = refusing(None)
    mt5.hook = lost()
    slept = []
    r = sl_blend(mt5, tmp_path, slept=slept)
    # one request a second, none answered, the list never shows a stop: at 45 seconds the position is closed
    assert actions(mt5) == [DEAL] + [SLTP] * 45 + [DEAL] and mt5.positions == []
    assert mt5.sent[-1]["position"] == 5001 and ex.STOP_DEADLINE_S == 45.0 < 60.0
    assert "NO STOP, CLOSED: USOIL.cash #5001 has no stop: its request got no answer (retcode None), so it was closed" \
        in r["status"]
    assert orders(tmp_path)[0]["stop_seen"] is None


def test_the_45_seconds_run_on_the_clock_from_the_opening_order(tmp_path):
    mt5 = refusing(None)
    mt5.hook = lost()
    ticks = iter(range(0, 10_000, 20))  # every look at the clock finds it 20 seconds further on
    sl_blend(mt5, tmp_path, clock=lambda: next(ticks))
    assert actions(mt5) == [DEAL, SLTP, SLTP, DEAL] and mt5.positions == []  # asked at 20 and 40 s, closed at 60


def test_a_stop_set_whose_answer_was_lost_is_found_on_the_position(tmp_path):
    mt5 = refusing(10012)
    mt5.hook = lost(apply=True, retcode=10012)  # a timeout, but the server did set it
    r = sl_blend(mt5, tmp_path)
    (p,) = mt5.positions
    assert actions(mt5) == [DEAL, SLTP] and p.sl == 72.91  # the list shows it: nothing is asked twice
    assert "broker stops on 1 of 1 positions" in r["status"] and "UNPROTECTED" not in r["status"]
    assert state(tmp_path)["stops_day"] == "2026-12-11"


@pytest.mark.parametrize("apply,gone,found,sl", [(True, False, "seen", 72.91), (False, True, "gone", None)])
def test_a_stop_moved_or_a_position_gone_although_the_answer_was_lost(tmp_path, apply, gone, found, sl):
    on(tmp_path, stops_day="2026-12-10")  # yesterday's stops: today's are due
    mt5 = FakeMT5()
    mt5.hold("USOIL.cash", -3.33, sl=80.0)
    mt5.hook = lost(apply=apply, gone=gone, retcode=10012)
    r = sl_blend(mt5, tmp_path, now=datetime(2026, 12, 11, 12, 0, tzinfo=timezone.utc), broker_sl=None)
    assert actions(mt5) == [SLTP] and [p.sl for p in mt5.positions] == ([sl] if sl else [])
    assert lost_found(tmp_path) == [found] and "UNPROTECTED" not in r["status"]
    assert state(tmp_path)["stops_day"] == "2026-12-11"


def test_a_position_gone_while_its_stop_answer_was_lost_needs_nothing_more(tmp_path):
    mt5 = refusing(10031)
    mt5.hook = lost(gone=True, retcode=10031)  # no connection, and the position was closed meanwhile
    r = sl_blend(mt5, tmp_path)
    assert actions(mt5) == [DEAL, SLTP] and mt5.positions == []
    assert "UNPROTECTED" not in r["status"] and "CLOSED" not in r["status"]


def test_a_moved_stop_whose_answer_was_lost_keeps_the_one_the_broker_shows(tmp_path):
    on(tmp_path, stops_day="2026-12-10")  # yesterday's stops: today's are due
    mt5 = FakeMT5()
    t = mt5.hold("USOIL.cash", -3.33, sl=80.0)
    mt5.hook = lost(retcode=10011)
    r = sl_blend(mt5, tmp_path, now=datetime(2026, 12, 11, 12, 0, tzinfo=timezone.utc), broker_sl=None)
    assert actions(mt5) == [SLTP] and mt5.pos(t).sl == 80.0
    assert f"USOIL.cash #{t}: the answer to its stop request was lost; the stop the broker shows stays" in r["status"]
    assert "UNPROTECTED" not in r["status"] and lost_found(tmp_path) == ["other"]


def test_an_order_filled_although_its_answer_was_lost_has_its_stop_and_is_not_sent_again(tmp_path):
    mt5 = FakeMT5()

    def hook(m, req):  # the broker opens the first position, and its answer is lost
        if len(m.sent) == 1:
            m.fill(req)
            return None
        return PASS
    mt5.hook = hook
    with pytest.raises(ex.AmbiguousExecution) as e:
        sl_blend(mt5, tmp_path, books=TWO)
    (p,) = mt5.positions
    assert p.symbol == "BTCUSD" and p.sl and actions(mt5) == [DEAL] and "UNPROTECTED" not in str(e.value)
    assert [x["ticket"] for x in journal(tmp_path) if x["kind"] == "opened"] == [p.ticket]  # seen with its stop
    sl_blend(mt5, tmp_path, books=TWO, now=FRI + timedelta(minutes=15))
    assert mt5.net("BTCUSD") == 0.11 and mt5.net("USOIL.cash") == -3.33 and all(q.sl for q in mt5.positions)


def test_an_order_without_an_answer_gets_its_stop_even_from_a_broker_that_dropped_it(tmp_path):
    mt5 = FakeMT5()
    mt5.takes_sl = False
    mt5.hook = lambda m, req: (m.fill(req), None)[1] if req["action"] == DEAL else PASS
    with pytest.raises(ex.AmbiguousExecution):
        sl_blend(mt5, tmp_path)
    (p,) = mt5.positions
    assert actions(mt5) == [DEAL, SLTP] and p.sl == 72.91  # in the same run, not 15 minutes later


def test_a_crash_right_after_a_fill_leaves_a_position_with_its_stop(tmp_path):
    class PowerCut(BaseException):
        pass

    def hook(m, req):
        m.fill(req)
        raise PowerCut
    mt5 = FakeMT5()
    mt5.hook = hook
    with pytest.raises(PowerCut):
        sl_blend(mt5, tmp_path)
    (p,) = mt5.positions
    assert p.sl == 72.91
    mt5.hook = None
    sl_blend(mt5, tmp_path, now=FRI + timedelta(minutes=15))
    assert mt5.net("USOIL.cash") == -3.33 and len(mt5.positions) == 1  # and it is not opened twice


def test_an_order_refused_for_its_stop_opens_nothing_and_is_tried_again_in_the_window(tmp_path):
    mt5 = FakeMT5()
    mt5.hook = lambda m, req: NS(retcode=10016, comment="Invalid stops") if req["action"] == DEAL else PASS
    r = sl_blend(mt5, tmp_path)
    assert mt5.positions == [] and all("sl" in s for s in mt5.sent)  # never sent again without the stop
    assert any("refused the order with its stop inside it" in n for n in r["notes"]) and not r["complete"]
    mt5.hook = None
    sl_blend(mt5, tmp_path, now=FRI + timedelta(minutes=15))
    (p,) = mt5.positions
    assert p.volume == 3.33 and p.sl == 72.91


def test_the_times_of_a_fill_and_of_its_stop_are_kept(tmp_path):
    mt5 = FakeMT5()

    def hook(m, req):
        m.late = 2  # the list shows the new position at the third look
        return PASS
    mt5.hook = hook
    sl_blend(mt5, tmp_path)
    (o,) = orders(tmp_path)
    (x,) = [j for j in journal(tmp_path) if j["kind"] == "opened"]
    assert o["sl"] == x["sl"] == 72.91 and o["stop_after_s"] == x["stop_after_s"] == 2.0
    assert datetime.fromisoformat(o["answered"]) <= datetime.fromisoformat(o["stop_seen"])
    assert (x["answered"], x["stop_seen"], x["opened_by_broker_ms"]) == (o["answered"], o["stop_seen"], 1000 * mt5.t)
    assert all(datetime.fromisoformat(j["utc"]).tzinfo for j in journal(tmp_path))  # every line says when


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


def test_nothing_else_is_sent_until_the_list_shows_the_new_position_with_its_stop(tmp_path):
    mt5 = FakeMT5()
    seen = []

    def late(m, req):
        if req["action"] == DEAL:
            seen.append(len(m.positions) - bool(m.late))  # what the terminal lists when each order leaves
            m.late = 5  # the first five looks after this fill do not find it
        return PASS
    mt5.hook = late
    slept = []
    r = sl_blend(mt5, tmp_path, books=TWO, slept=slept)
    assert actions(mt5) == [DEAL, DEAL] and seen == [0, 1] and slept == [ex.STOP_POLL_S] * 10
    assert all(p.sl for p in mt5.positions) and "UNPROTECTED" not in r["status"]


def test_a_position_the_list_never_shows_is_reported_and_nothing_more_is_opened(tmp_path):
    mt5 = FakeMT5()

    def hook(m, req):
        m.late = 10_000
        return PASS
    mt5.hook = hook
    r = sl_blend(mt5, tmp_path, books=TWO)
    assert actions(mt5) == [DEAL] and "UNPROTECTED: BTCUSD: its order was done with its stop" in r["status"]
    n = len(mt5.sent)  # still not listed 15 minutes later: opening it again would double it
    sl_blend(mt5, tmp_path, books=TWO, now=FRI + timedelta(minutes=15))
    assert len(mt5.sent) == n


def test_one_unreadable_answer_after_a_fill_does_not_end_the_run(tmp_path):
    mt5 = FakeMT5()
    mt5.takes_sl = False

    def hook(m, req):
        if req["action"] == DEAL:
            m.blind = 3  # the account cannot be read for the next three tries
        return PASS
    mt5.hook = hook
    r = sl_blend(mt5, tmp_path)
    (p,) = mt5.positions
    assert p.sl == 72.91 and r["status"].startswith("rebalanced")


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
    mt5 = refusing(10018)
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
    (btc,) = mt5.positions  # bought with its stop, then the oil order whose answer was lost
    assert btc.symbol == "BTCUSD" and 0 < btc.sl < 89_991.0 and actions(mt5) == [DEAL, DEAL]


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
    # is $100,700. The first order's fill takes equity to $100,600: the kill switch fires before the second one.
    on(tmp_path, broker_sl=False, day_start="utc+9", day={"id": "2026-12-12", "reference": 105_000.0},
       last_obs={"t": "2026-12-11T15:15:00+00:00", "equity": 101_000.0, "balance": 100_000.0})
    mt5 = FakeMT5()
    mt5.acc.equity = 101_000.0

    def drop(m, req):
        m.acc.equity = 100_600.0
        return PASS
    mt5.hook = drop
    r = sl_blend(mt5, tmp_path, books=TWO, broker_sl=None)
    assert r["status"].startswith("KILL (daily)") and mt5.positions == []
    assert [s["symbol"] for s in mt5.sent] == ["BTCUSD", "BTCUSD"]


# ---------- one folder, one account, one run (1.12.0) ----------

NUMBER = 12345  # a made-up account number


def numbered(login=NUMBER, **k):
    mt5 = FakeMT5(**k)
    mt5.acc.login = login
    return mt5


def written(root):
    """Everything the bot wrote in the folder, but for the account's own file."""
    return "".join(f.read_text(encoding="utf-8") for f in Path(root).iterdir()
                   if f.is_file() and f.name not in (ex.FILES["account"], ex.FILES["lock"]))


def test_a_folder_belongs_to_the_account_of_its_first_run(tmp_path):
    mt5 = numbered()
    go(mt5, tmp_path)
    lock = json.loads((tmp_path / ex.FILES["account"]).read_text())
    assert lock["login"] == hashlib.sha256(f"{lock['salt']}|{NUMBER}".encode()).hexdigest() and len(lock["salt"]) == 32
    assert str(NUMBER) not in written(tmp_path) + json.dumps(lock) and lock["login"] not in written(tmp_path)
    # The terminal is logged in to another account, far below this one's kill levels: nothing there is touched.
    other = numbered(123)
    other.hold("USOIL.cash", -5.0)
    other.acc.equity = 50_000.0
    with pytest.raises(ex.SafetyStop, match="another account"):
        go(other, tmp_path, now=FRI + timedelta(minutes=15))
    assert other.sent == [] and not (tmp_path / ex.FILES["halt"]).exists()
    assert "already executed" in go(mt5, tmp_path, now=FRI + timedelta(minutes=30))["status"]  # back by itself


def test_another_account_comes_before_everything_else_that_can_be_wrong(tmp_path):
    go(numbered(), tmp_path)
    with pytest.raises(ex.SafetyStop, match="another account"):  # a real-money account: no halt for a person to clear
        go(numbered(123, server="Broker-Live", mode=2), tmp_path, now=FRI + timedelta(minutes=15))
    assert not (tmp_path / ex.FILES["halt"]).exists()


def test_an_account_changed_between_two_orders_gets_none(tmp_path):
    mt5 = numbered()

    def hook(m, req):
        res = m.fill(req)
        m.acc.login = 123
        return res
    mt5.hook = hook
    with pytest.raises(ex.SafetyStop, match="another account"):
        go(mt5, tmp_path)
    assert len(mt5.sent) == 1


@pytest.mark.parametrize("text,login,says", [("", NUMBER, "whose folder"), ("[1]", NUMBER, "whose folder"),
                                             ("{}", NUMBER, "another account"), (None, 0, "number could not be read"),
                                             (None, None, "number could not be read")])
def test_whose_folder_it_is_must_be_known(tmp_path, text, login, says):
    if text is not None:
        (tmp_path / ex.FILES["account"]).write_text(text)
    mt5 = numbered(login)
    with pytest.raises(ex.SafetyStop, match=says):
        go(mt5, tmp_path)
    assert mt5.sent == [] and not (tmp_path / ex.FILES["state"]).exists()


def test_an_account_the_run_refuses_is_not_taken(tmp_path):
    mt5 = numbered()
    mt5.hold("USOIL.cash", -5.0)
    with pytest.raises(ex.SafetyStop, match="already has open positions"):
        go(mt5, tmp_path)
    assert not (tmp_path / ex.FILES["account"]).exists()


def test_one_account_has_one_folder(tmp_path):
    a, b = ex.account_dir(tmp_path, "a"), ex.account_dir(tmp_path, "b")
    go(numbered(), a)
    with pytest.raises(ex.SafetyStop, match="already belongs to the bot in a"):
        go(numbered(), b)
    with pytest.raises(ex.SafetyStop, match="already belongs to the bot in a"):
        go(numbered(), tmp_path)  # the first account's own folder
    go(numbered(123), b)  # another account


def test_a_second_run_at_the_same_moment_does_nothing(tmp_path):
    first, mt5 = ex.OneRun(tmp_path / ex.FILES["lock"]), FakeMT5()
    assert first.take() == ""
    r = go(mt5, tmp_path)
    assert "another run is still working" in r["status"] and mt5.sent == [] and not hasattr(mt5, "path")
    assert "dry run" in go(mt5, tmp_path, dry=True)["status"]  # it reads only, so it waits for nobody
    first.free()
    assert "rebalanced" in go(mt5, tmp_path)["status"] and mt5.net("USOIL.cash") == -3.38
    assert "already executed" in go(mt5, tmp_path, now=FRI + timedelta(minutes=15))["status"]  # and lets go itself


def test_a_run_that_hangs_is_not_waited_for(tmp_path):
    first, lock = ex.OneRun(tmp_path / ex.FILES["lock"]), tmp_path / ex.FILES["lock"]
    assert first.take() == ""
    old = lock.stat().st_mtime - ex.LOCK_LIMIT_S - 5
    ex.os.utime(lock, (old, old))
    assert "rebalanced" in go(FakeMT5(), tmp_path)["status"]
    first.free()
    assert ex.RUN_LIMIT_S < ex.LOCK_LIMIT_S < 900  # the schedule's 15 minutes


def test_a_process_that_dies_lets_go_of_the_account(tmp_path):
    code = ("import sys, time; sys.path.insert(0, sys.argv[1]); from pathlib import Path; from live import "
            "mt5_ftmo_executor as ex; one = ex.OneRun(Path(sys.argv[2])); print(repr(one.take()), flush=True); "
            "time.sleep(60)")
    lock = tmp_path / ex.FILES["lock"]
    p = subprocess.Popen([sys.executable, "-c", code, str(ROOT), str(lock)], stdout=subprocess.PIPE, text=True)
    try:
        assert p.stdout.readline().strip() == "''"
        assert "another run" in ex.OneRun(lock).take()
    finally:
        p.kill()
        p.wait()
    mine = ex.OneRun(lock)
    for _ in range(50):  # Windows lets go of a dead process's lock a moment later
        if mine.take() == "":
            break
        ex._time.sleep(0.1)
    assert mine.f is not None
    mine.free()


def test_a_lock_that_cannot_be_opened_never_holds_the_kill_switch_back(tmp_path):
    three(tmp_path)
    (tmp_path / ex.FILES["lock"]).mkdir()
    mt5 = FakeMT5()
    mt5.hold("USOIL.cash", -5.0)
    mt5.acc.equity = 90_000.0
    assert go(mt5, tmp_path)["status"].startswith("KILL") and mt5.positions == []


@pytest.mark.parametrize("equity,balance", [(0.0, 100_000.0), (0.0, 0.0), (100_000.0, 0.0)])
def test_a_reading_of_zero_is_no_reading(tmp_path, equity, balance):
    three(tmp_path)
    mt5 = FakeMT5()
    mt5.hold("USOIL.cash", -5.0)
    mt5.acc.equity, mt5.acc.balance = equity, balance
    with pytest.raises(ex.SafetyStop, match="could not be read"):  # never a loss of everything
        go(mt5, tmp_path)
    assert mt5.sent == [] and not (tmp_path / ex.FILES["halt"]).exists()
    mt5.acc.equity = mt5.acc.balance = 100_000.0
    real, reads = mt5.account_info, []

    def starting():
        reads.append(1)
        return NS(**{**vars(real()), "equity": 0.0}) if len(reads) < 3 else real()
    mt5.account_info = starting
    assert "KILL" not in go(mt5, tmp_path, now=FRI + timedelta(minutes=15))["status"]


def test_an_error_nobody_foresaw_is_said_and_journaled(tmp_path):
    mt5 = FakeMT5()
    mt5.hook = lambda m, q: 1 / 0
    with pytest.raises(ex.SafetyStop, match=r"unexpected error, the run ended: ZeroDivisionError.*py:\d+"):
        go(mt5, tmp_path)
    assert "ZeroDivisionError" in [x for x in journal(tmp_path) if x["kind"] == "error"][-1]["error"]
    assert not mt5.inited  # and the terminal is let go of


# ---------- an account that is not a demo (1.12.0) ----------

NOT_DEMOS = [("CTI-Server", 0), ("Firm-Contest", 1), ("FTMO-Server2", 2), ("Broker-Live", 2)]


def live(mt5, root, token=None, now=FRI, **k):
    mt5.add("TLT", 90.0, 0.01, 1.0)  # every market the record asks for: such an account trades the whole book (1.13.0)
    return ex.run(mt5, "AEGIS_SAFE", now, root, fetch=lambda u: json.dumps(book()).encode(), sleep=lambda s: None,
                  out=lambda s: None, live=token, **k)


@pytest.mark.parametrize("server,mode", NOT_DEMOS)
def test_an_account_that_is_not_a_demo_is_traded_only_by_its_own_token(tmp_path, server, mode):
    mt5 = numbered(server=server, mode=mode)
    token = ex.lock_account(mt5, tmp_path)
    assert mt5.sent == [] and not mt5.inited and token.split("-")[0] == ("demo", "contest", "real")[mode]
    r = live(mt5, tmp_path, token)
    assert r["status"].startswith("LIVE ACCOUNT, not a demo: rebalanced") and mt5.net("USOIL.cash") == -3.38
    kept = written(tmp_path)
    assert token not in kept and token.split("-")[1] not in kept and str(NUMBER) not in kept
    n = len(mt5.sent)
    with pytest.raises(ex.SafetyStop, match="signal fails"):  # the next run does not name it: a demo only, again
        live(mt5, tmp_path, now=FRI + timedelta(minutes=15))
    assert len(mt5.sent) == n and json.loads((tmp_path / ex.FILES["halt"]).read_text())["kind"] == "guard"


@pytest.mark.parametrize("change", [dict(server="CTI-Server2"), dict(trade_mode=0), dict(trade_mode=None),
                                    dict(server=None), dict(server=""), dict(trade_mode=True)])
def test_the_token_names_one_account_exactly(tmp_path, change):
    mt5 = numbered(server="CTI-Server", mode=2)
    token = ex.lock_account(mt5, tmp_path)
    vars(mt5.acc).update(change)
    with pytest.raises(ex.SafetyStop, match="does not name this account"):
        live(mt5, tmp_path, token)
    assert mt5.sent == [] and not (tmp_path / ex.FILES["halt"]).exists()


def test_a_wrong_token_or_one_of_another_folder_is_refused(tmp_path):
    a, b = ex.account_dir(tmp_path, "a"), ex.account_dir(tmp_path, "b")
    mt5 = numbered(server="CTI-Server", mode=0)
    token, other = ex.lock_account(mt5, a), ex.lock_account(numbered(123, server="CTI-Server", mode=0), b)
    for wrong in ("", "yes", other, token[:-1], token.upper(), token.split("-")[1], token.replace("demo", "real")):
        with pytest.raises(ex.SafetyStop, match="does not name this account"):
            live(mt5, a, wrong)
    with pytest.raises(ex.SafetyStop, match="another account"):
        live(mt5, b, token)
    assert mt5.sent == []


def test_a_demo_account_refuses_the_flag(tmp_path):
    mt5 = numbered()  # Demo #4's own case: its task must never carry it
    token = ex.lock_account(mt5, tmp_path)
    with pytest.raises(ex.SafetyStop, match="this account is a demo"):
        live(mt5, tmp_path, token)
    assert mt5.sent == [] and "rebalanced" in live(mt5, tmp_path)["status"]


def test_an_account_that_stops_being_the_one_named_gets_no_further_order(tmp_path):
    mt5 = numbered(server="CTI-Server", mode=0)
    token = ex.lock_account(mt5, tmp_path)

    def hook(m, req):
        res = m.fill(req)
        m.acc.trade_mode = m.ACCOUNT_TRADE_MODE_REAL
        return res
    mt5.hook = hook
    with pytest.raises(ex.SafetyStop, match="does not name this account"):
        live(mt5, tmp_path, token)
    assert len(mt5.sent) == 1


def test_the_edited_constant_is_refused_with_a_token_too(tmp_path, monkeypatch):
    mt5 = numbered(server="CTI-Server", mode=0)
    token = ex.lock_account(mt5, tmp_path)
    monkeypatch.setattr(ex, "ALLOW_LIVE_ACCOUNT", True)
    with pytest.raises(ex.SafetyStop, match="ALLOW_LIVE_ACCOUNT"):
        live(mt5, tmp_path, token)
    assert mt5.sent == []


def command(monkeypatch, root, mt5=None):
    """The command line, on a folder and a terminal of the test's own; returns what it passes to run()."""
    seen = {}
    monkeypatch.setattr(ex, "_mt5", mt5 or numbered())
    monkeypatch.setattr(ex, "__file__", str(Path(root) / "mt5_ftmo_executor.py"))
    monkeypatch.setattr(ex, "run", lambda *a, **k: seen.update(k) or {"status": "ran"})
    return seen


def test_the_command_line_trades_a_demo_unless_it_names_an_account(tmp_path, monkeypatch, capsys):
    mt5 = numbered(server="CTI-Server", mode=0)
    seen = command(monkeypatch, tmp_path, mt5)
    assert ex.main(["--account", "cti1"]) == 0 and seen["live"] is None
    capsys.readouterr()
    assert ex.main(["--account", "cti1", "--lock-account"]) == 0 and mt5.sent == []
    token = capsys.readouterr().out.split()[-1]
    assert token == ex.lock_account(mt5, ex.account_dir(tmp_path, "cti1"))
    assert ex.main(["--account", "cti1", "--live-account", token]) == 0 and seen["live"] == token
    with pytest.raises(SystemExit):
        ex.main(["--account", "cti1", "--live", token])  # no shortcut stands for it
    mt5.acc.login = 123
    assert ex.main(["--account", "cti1", "--lock-account"]) == 1  # a folder is never given to a second account


def test_a_run_that_does_not_end_is_ended(tmp_path, monkeypatch):
    command(monkeypatch, tmp_path)
    made = []

    class Clock:
        def __init__(self, s, f):
            self.s, self.f, self.did = s, f, []
            made.append(self)

        def start(self):
            self.did.append("start")

        def cancel(self):
            self.did.append("cancel")
    monkeypatch.setattr(ex.threading, "Timer", Clock)
    assert ex.main([]) == 0
    (t,) = made
    assert t.s == ex.RUN_LIMIT_S and t.did == ["start", "cancel"] and t.daemon is True
    codes = []
    monkeypatch.setattr(ex.os, "_exit", codes.append)
    t.f()  # what happens when the time is up
    assert codes == [3] and "NO TRADE: the run had not ended" in (tmp_path / ex.FILES["last_run"]).read_text()


def test_a_run_that_hangs_inside_mt5_is_ended(tmp_path):
    # The MetaTrader5 package keeps Python's lock while it waits, so no thread can stop a run that hangs in it.
    code = """
import ctypes, os, sys
sys.path.insert(0, sys.argv[1])
from live import mt5_ftmo_executor as ex
from tests.mt5_kit import FakeMT5

def hang(*a, **k):
    ctypes.PyDLL("kernel32").Sleep(40_000) if os.name == "nt" else ctypes.PyDLL(None).sleep(40)

ex._mt5, ex.run, ex.__file__ = FakeMT5(), hang, sys.argv[2]
ex.RUN_LIMIT_S, ex.HANG_GRACE_S = 0.5, 0.5
ex.main([])
"""
    t0 = ex._time.monotonic()
    r = subprocess.run([sys.executable, "-c", code, str(ROOT), str(tmp_path / "x.py")], capture_output=True, text=True)
    assert r.returncode == 1 and ex._time.monotonic() - t0 < 30
    assert "in hang" in (tmp_path / ex.FILES["hang"]).read_text()  # and where it hung is kept
    assert ex.RUN_LIMIT_S + ex.HANG_GRACE_S < ex.LOCK_LIMIT_S


# ---------- the day begins (1.12.0) ----------

SUMMER = datetime(2027, 7, 1, 21, 12, tzinfo=timezone.utc)  # Thursday: 00:12 at New York's close, 23:12 at GMT+2
BOTH = "ny-close,utc+2"


def two_days(root, **extra):
    """An account whose day starts at New York's close and at 00:00 GMT+2. This morning's equity was $104,000."""
    part = {"id": "2027-07-01", "reference": 104_000.0, "balance": 100_000.0}
    on(root, **{"day_start": BOTH, "broker_sl": False, "stops_day": None,
                "day": {"id": "2027-07-01/2027-07-01", "reference": 104_000.0, "balance": 100_000.0,
                        "each": {"ny-close": part, "utc+2": part}},
                "last_obs": {"t": "2027-07-01T20:57:00+00:00", "equity": 101_000.0, "balance": 100_000.0}, **extra})


def test_with_two_day_starts_the_strictest_floor_holds(tmp_path):
    two_days(tmp_path)
    mt5 = FakeMT5()
    mt5.acc.equity = 99_750.0
    r = sl_blend(mt5, tmp_path, now=SUMMER, broker_sl=None)
    d = state(tmp_path)["day"]  # one day has begun ($101,000, the last reading), the other still counts from $104,000
    assert "outside" in r["status"] and (d["id"], d["reference"]) == ("2027-07-02/2027-07-01", 104_000.0)
    assert {k: v["reference"] for k, v in d["each"].items()} == {"ny-close": 101_000.0, "utc+2": 104_000.0}
    mt5.acc.equity = 99_650.0  # below 104,000 - 4,300, though well above 101,000 - 4,300
    r = sl_blend(mt5, tmp_path, now=SUMMER + timedelta(minutes=15), broker_sl=None)
    assert r["status"].startswith("KILL (daily)")


def test_with_two_day_starts_a_daily_halt_lasts_until_both_have_passed(tmp_path):
    two_days(tmp_path)
    halt = tmp_path / ex.FILES["halt"]
    halt.write_text(json.dumps({"kind": "daily", "reason": "test", "until_day": "2027-07-01/2027-07-01"}))
    mt5 = FakeMT5()
    assert "halted (daily)" in sl_blend(mt5, tmp_path, now=SUMMER, broker_sl=None)["status"]
    assert "outside" in sl_blend(mt5, tmp_path, now=SUMMER + timedelta(hours=1), broker_sl=None)["status"]
    assert not halt.exists() and state(tmp_path)["day"]["reference"] == 101_000.0  # the last reading before the first


def test_in_winter_the_two_day_starts_are_one_day():
    for h, day in ((21, "2026-12-10"), (22, "2026-12-11")):
        assert ex.trading_day(datetime(2026, 12, 10, h, tzinfo=timezone.utc), BOTH) == f"{day}/{day}"


@pytest.mark.parametrize("start", [f"{BOTH},", "ny-close, utc+2", "ny-close,cet"])
def test_each_of_several_day_starts_must_be_known(tmp_path, start):
    with pytest.raises(ex.SafetyStop, match="day start .* refused"):
        sl_blend(FakeMT5(), tmp_path, broker_sl=None, day_start=start)


def test_a_day_start_that_is_added_keeps_todays_reference(tmp_path):
    today = {"id": "2026-12-11", "reference": 103_000.0, "balance": 99_000.0}
    on(tmp_path, broker_sl=False, day_start="ny-close", day=today)
    mt5 = FakeMT5()
    sl_blend(mt5, tmp_path, now=NOON, broker_sl=None, day_start=BOTH)
    assert state(tmp_path)["day"]["each"] == {"ny-close": today, "utc+2": today}
    sl_blend(mt5, tmp_path, now=NOON, broker_sl=None, day_start="utc+2")  # and one that is taken away
    assert state(tmp_path)["day"] == today


@pytest.mark.parametrize("start,utc,began", [
    ("ny-close", (2026, 12, 10, 22, 12), (2026, 12, 10, 22)), ("ny-close", (2027, 7, 1, 21, 12), (2027, 7, 1, 21)),
    ("ny-close", (2027, 3, 14, 12, 0), (2027, 3, 13, 22)), ("ny-close", (2027, 11, 7, 12, 0), (2027, 11, 6, 21)),
    ("prague", (2027, 3, 28, 12, 0), (2027, 3, 27, 23)), ("prague", (2027, 10, 31, 12, 0), (2027, 10, 30, 22)),
    ("utc+5:30", (2026, 12, 10, 18, 40), (2026, 12, 10, 18, 30)), ("utc-5", (2026, 12, 11, 4, 0), (2026, 12, 10, 5)),
])
def test_when_a_trading_day_began(start, utc, began):  # on the nights the clocks change too
    assert ex.day_began(datetime(*utc, tzinfo=timezone.utc), start) == datetime(*began, tzinfo=timezone.utc)


@pytest.mark.parametrize("seconds,hours", [(0, 0), (-250, 0), (7200 - 90, 2), (10_800 + 5, 3), (7200 - 400, None),
                                           (-86_400 * 2, None), (-18_000, -5)])
def test_the_servers_clock_is_told_by_a_fresh_quote_only(seconds, hours):
    assert ex.server_hours(FRI.timestamp() + seconds, FRI) == hours


NIGHT = datetime(2026, 12, 10, 22, 12, tzinfo=timezone.utc)  # Thursday, 12 minutes into New York's new trading day
LAST = {"t": "2026-12-10T21:57:00+00:00", "equity": 101_500.0, "balance": 100_000.0}


def night(root, last=LAST, ahead=2, **extra):
    """22:12 UTC on a server two hours ahead: short 5 lots of oil (+$700) and long 0.2 bitcoin (+$200), $100,000 closed.
    At 21:57 the bot read $101,500. At 22:00 oil's bid was 59.50 and bitcoin's 93,000: the equity was $101,748.80."""
    on(root, **{"broker_sl": False, "day_start": "ny-close", "last_obs": last,
                "day": {"id": "2026-12-10", "reference": 100_000.0, "balance": 100_000.0}, **extra})
    mt5 = FakeMT5()
    mt5.t = int(NIGHT.timestamp()) + 3600 * ahead
    for t in mt5.ticks.values():
        t.time = mt5.t
    mt5.hold("USOIL.cash", -5.0, profit=700.0)
    mt5.hold("BTCUSD", 0.2, profit=200.0)
    for d in mt5.deals:
        d.time -= 86_400  # opened yesterday
    mt5.acc.equity = 100_900.0
    midnight = int(datetime(2026, 12, 11, tzinfo=timezone.utc).timestamp()) + 3600 * (ahead - 2)
    mt5.minutes = {s: [(midnight - 240, a), (midnight - 60, b), (midnight, c)] for s, a, b, c in (
        ("USOIL.cash", 59.6, 59.5, 58.0), ("BTCUSD", 92_000.0, 93_000.0, 99_000.0),
        ("XAUUSD", 2_604.0, 2_605.0, 2_500.0))}
    return mt5


@pytest.mark.parametrize("ahead", [2, 0, 3])
def test_the_days_reference_is_the_equity_at_the_moment_it_began(tmp_path, ahead):
    mt5 = night(tmp_path, ahead=ahead)
    sl_blend(mt5, tmp_path, now=NIGHT, broker_sl=None)
    # oil: 5 x (60.006 - 59.512) x $100 = $247.00 more than now; bitcoin: 0.2 x (93,000 - 89,991) = $601.80 more
    assert state(tmp_path)["day"] == {"id": "2026-12-11", "reference": pytest.approx(101_748.80), "balance": 100_000.0}
    (d,) = [x for x in journal(tmp_path) if x["kind"] == "day_start"]
    assert (d["began"], d["balance"], d["equity"]) == ("2026-12-10T22:00:00+00:00", 100_000.0, 101_748.80)
    n = len(journal(tmp_path))
    sl_blend(mt5, tmp_path, now=NIGHT + timedelta(minutes=15), broker_sl=None)
    assert len(journal(tmp_path)) == n  # once a day


def test_that_equity_never_lowers_the_reference(tmp_path):
    mt5 = night(tmp_path)
    mt5.minutes = {k: [b[0], (b[1][0], b[0][1] - (b[1][1] - b[0][1])), b[2]] for k, b in mt5.minutes.items()}  # it fell
    sl_blend(mt5, tmp_path, now=NIGHT, broker_sl=None)
    (d,) = [x for x in journal(tmp_path) if x["kind"] == "day_start"]
    assert d["equity"] < 101_500.0 and state(tmp_path)["day"]["reference"] == 101_500.0  # the last reading before it


@pytest.mark.parametrize("kind,price,last,then", [(1, 2_590.0, 101_638.80, 50.0), (0, 2_620.0, 101_653.60, 44.80)])
def test_what_was_closed_since_the_day_began_was_still_open_then(tmp_path, kind, price, last, then):
    # 0.1 lot of gold reached its stop at 22:05, for a loss of $100. At 22:00, bid at 2,605, it still had: long, sold
    # at 2,590, a profit of $50; short, bought back at 2,620, one of $44.80, since a short closes at the ask, $0.52 up.
    mt5 = night(tmp_path, last={"t": LAST["t"], "equity": last, "balance": 100_100.0})
    deal = dict(symbol="XAUUSD", magic=0, comment="[sl]", volume=0.1, price=price, swap=0.0, commission=0.0, fee=0.0,
                profit=-100.0, type=kind, entry=1, position_id=77)
    mt5.deals += [NS(**deal, time=mt5.t - 420), NS(**{**deal, "profit": -9_000.0}, time=mt5.t - 86_400)]  # yesterday's
    sl_blend(mt5, tmp_path, now=NIGHT, broker_sl=None)
    d = state(tmp_path)["day"]
    assert d["reference"] == pytest.approx(100_100.0 + 947.0 + 801.8 + then) and d["balance"] == pytest.approx(100_100.0)


@pytest.mark.parametrize("what", ["no bars", "no quote", "no fresh quote", "no deals", "opened since",
                                  "another balance", "another equity", "an error"])
def test_an_equity_that_cannot_be_told_changes_nothing(tmp_path, what):
    mt5 = night(tmp_path)
    if what == "no bars":
        mt5.minutes = {}
    if what == "no quote":
        mt5.ticks["BTCUSD"].bid = 0.0
    if what == "no fresh quote":
        for t in mt5.ticks.values():
            t.time -= 1_800
    if what == "no deals":
        mt5.history_deals_get = lambda a, b: None
    if what in ("opened since", "another balance"):
        opened = what == "opened since"
        mt5.deals.append(NS(symbol="XAUUSD", magic=0, comment="", volume=0.1, price=2_590.0, swap=0.0, commission=0.0,
                            fee=0.0, profit=0.0 if opened else -50.0, type=0, entry=0 if opened else 1, position_id=77,
                            time=mt5.t - 420))
    if what == "another equity":
        mt5.positions[0].profit += 2_000.0
    if what == "an error":
        mt5.copy_rates_from = None
    sl_blend(mt5, tmp_path, now=NIGHT, broker_sl=None)
    assert state(tmp_path)["day"]["reference"] == 101_500.0  # the highest of the readings on both sides, as before
    (d,) = [x for x in journal(tmp_path) if x["kind"] == "day_start"]
    assert d["unknown"] and "equity" not in d


def test_a_server_whose_clock_was_told_earlier_is_remembered(tmp_path):
    mt5 = night(tmp_path, server_hours=2)
    for t in mt5.ticks.values():
        t.time -= 1_800  # every market is in its daily break
    sl_blend(mt5, tmp_path, now=NIGHT, broker_sl=None)
    assert state(tmp_path)["day"]["reference"] == pytest.approx(101_748.80)


def test_a_rebalance_notes_the_servers_clock(tmp_path):
    mt5 = FakeMT5()
    for t in mt5.ticks.values():
        t.time = int(FRI.timestamp()) + 3 * 3600 - 20
    sl_blend(mt5, tmp_path)
    assert state(tmp_path)["server_hours"] == 3


def test_a_loss_since_the_day_began_fires_the_kill_switch_on_the_first_run(tmp_path):
    # $101,748.80 at 22:00, so the floor is $97,448.80; at 22:12 oil has taken the equity to $97,440. The readings on
    # both sides alone would have put the floor at $97,200.
    mt5 = night(tmp_path)
    drop = 100_900.0 - 97_440.0
    mt5.acc.equity = 97_440.0
    mt5.positions[0].profit -= drop
    mt5.ticks["USOIL.cash"].bid += drop / 500
    mt5.ticks["USOIL.cash"].ask += drop / 500
    r = sl_blend(mt5, tmp_path, now=NIGHT, broker_sl=None)
    assert r["status"].startswith("KILL (daily)") and "97,448.80" in r["status"] and mt5.positions == []


# ---------- before a closure (1.12.0) ----------

def at(*a):
    return datetime(*a, tzinfo=timezone.utc)


def test_the_days_these_markets_are_shut():
    shut = [(2026, 4, 3), (2026, 12, 25), (2027, 1, 1), (2027, 3, 26), (2027, 12, 24), (2028, 4, 14), (2033, 12, 26),
            (2034, 1, 2), (2026, 12, 12), (2026, 12, 13)]
    opened = [(2026, 12, 24), (2026, 12, 31), (2027, 3, 29), (2027, 12, 31), (2027, 12, 27), (2028, 12, 26), (2026, 11, 26)]
    assert all(ex.closed_day(date(*d)) for d in shut) and not any(ex.closed_day(date(*d)) for d in opened)


@pytest.mark.parametrize("now,where", [
    (at(2026, 12, 11, 16, 29), ""), (at(2026, 12, 11, 16, 30), "near"), (at(2026, 12, 11, 20, 59), "near"),
    (at(2026, 12, 11, 21, 0), "last hour"), (at(2026, 12, 11, 22, 0), "shut"), (at(2026, 12, 13, 23, 59), "shut"),
    (at(2026, 12, 14, 0, 0), ""), (at(2026, 12, 10, 21, 0), ""), (at(2026, 12, 24, 16, 30), "near"),
    (at(2026, 12, 25, 12, 0), "shut"), (at(2026, 12, 28, 0, 0), ""), (at(2027, 7, 2, 19, 59), "near"),
    (at(2027, 7, 2, 20, 0), "last hour"), (at(2027, 7, 2, 21, 0), "shut")])  # an hour earlier in New York's summer
def test_where_a_moment_is_in_a_closure(now, where):
    assert ex.closure(now) == where


def test_over_a_weekend_the_stops_share_3_5_percent(tmp_path):
    on(tmp_path)
    mt5 = FakeMT5()
    mt5.acc.equity = 101_000.0  # a good Friday: today's floor is $95,700, but the weekend's days start from here
    t = mt5.hold("USOIL.cash", -3.33, sl=76.0)
    sl_blend(mt5, tmp_path, now=at(2026, 12, 11, 14, 45))
    assert mt5.sent == []
    r = sl_blend(mt5, tmp_path, now=at(2026, 12, 11, 19, 45))
    # the room is $3,500: 17.52% of $19,982.00 from 60.006; reached, it costs 3.33 x (70.51 - 60.006) x $100 = $3,497.83
    assert mt5.pos(t).sl == 70.51 and "floor 97,500.00" in r["status"] and state(tmp_path)["stops_day"] == "2026-12-11 gap"
    sl_blend(mt5, tmp_path, now=at(2026, 12, 11, 20, 0))
    assert len(mt5.sent) == 1  # once
    mt5.ticks["USOIL.cash"].ask, mt5.acc.equity = 59.0, 101_300.0
    sl_blend(mt5, tmp_path, now=at(2026, 12, 11, 21, 15))  # and once more in the last hour: 17.81% of 59.00
    assert mt5.pos(t).sl == 69.51 and state(tmp_path)["stops_day"] == "2026-12-11 gap, last" and len(mt5.sent) == 2
    mt5.ticks["USOIL.cash"].ask = 60.006
    sl_blend(mt5, tmp_path, now=at(2026, 12, 14, 0, 15))  # Monday: the markets have opened, and the day's own level holds
    assert mt5.pos(t).sl == 72.91 and state(tmp_path)["stops_day"] == "2026-12-14"


def test_over_a_closure_a_stop_only_moves_toward_the_price(tmp_path):
    on(tmp_path, stops_day="2026-12-11 gap, last")  # Saturday: bitcoin trades on, and a new day has given new room
    mt5 = FakeMT5()
    near, far = mt5.hold("BTCUSD", 0.1, sl=85_000.0), mt5.hold("BTCUSD", 0.1, sl=50_000.0)
    sl_blend(mt5, tmp_path, now=at(2026, 12, 12, 12, 0))
    # $3,500 over 0.2 x 89,991 is 19.45%: 72,491. One stop comes in to there; the nearer one is not moved out.
    assert mt5.pos(near).sl == 85_000.0 and mt5.pos(far).sl == pytest.approx(72_491.0, abs=0.02)
    assert state(tmp_path)["stops_day"] == "2026-12-12 gap, last" and len(mt5.sent) == 1


def test_a_shut_market_is_asked_once_a_day_over_a_weekend(tmp_path):
    on(tmp_path, stops_day="2026-12-11 gap, last")
    mt5 = FakeMT5()
    mt5.hold("USOIL.cash", -3.33, sl=75.0)
    mt5.hook = lambda m, q: NS(retcode=10018, comment="Market closed")
    for h in (0, 2, 4, 6):
        sl_blend(mt5, tmp_path, now=at(2026, 12, 12, 10 + h, 0))
    assert len(mt5.sent) == 1 and mt5.positions[0].sl == 75.0
    on(tmp_path, stops_day="2026-12-09", day={"id": "2026-12-10", "reference": 100_000.0})  # a week night: again later
    for h in (0, 2):
        sl_blend(mt5, tmp_path, now=at(2026, 12, 10, 12 + h, 0))
    assert len(mt5.sent) == 3


def test_todays_floor_holds_until_a_closure_begins(tmp_path):
    on(tmp_path)  # a bad Friday: $96,000 of the $100,000 it began with. The weekend's days would allow $3,500 more.
    mt5 = FakeMT5(balance=96_000.0)
    mt5.hold("USOIL.cash", -3.33, sl=72.91)
    r = sl_blend(mt5, tmp_path, now=at(2026, 12, 11, 19, 45))
    assert "floor 95,700.00" in r["status"] and mt5.positions[0].sl == 60.90  # $300 away: 1.50% of $19,982.00


@pytest.mark.parametrize("now,books,balance,sl,lots", [
    (FRI, two(*OIL), 102_000.0, True, -1.69),   # a bad gap takes $3,190 and the stop is $2,300 away: 0.72 of the size
    (FRI, two(*OIL), 100_000.0, True, -2.35),   # $4,300 away: it fits
    (THU, THU_OIL, 102_000.0, True, -2.35),     # no closure tomorrow
    (FRI, two(*OIL), 102_000.0, False, -2.35),  # an account without broker stops is left as it was
])
def test_before_a_closure_the_book_is_small_enough_for_a_bad_gap(tmp_path, now, books, balance, sl, lots):
    # The equity is $100,000. The weekend's days start from the balance when that is higher: its floor is $4,300 below.
    on(tmp_path, broker_sl=sl, day={"id": now.date().isoformat(), "reference": 100_000.0, "balance": 100_000.0})
    mt5 = FakeMT5(balance=balance)
    mt5.acc.equity = 100_000.0
    bars(mt5, "USOIL.cash", alt(0.10), last=now.date())  # 10% a day: the ceiling holds the blend at 1.45%, $14,134
    r = sl_blend(mt5, tmp_path, now=now, books=books, broker_sl=None)
    assert mt5.net("USOIL.cash") == lots
    assert any("before the closure" in n for n in r["notes"]) is (lots == -1.69)


def test_a_market_of_unknown_volatility_counts_as_a_wild_one(tmp_path):
    # No daily bars: 1.00x, $20,000 of oil at 3% a day: a bad gap takes $1,320; the weekend's stop is $1,000 away.
    on(tmp_path)
    mt5 = FakeMT5(balance=103_300.0)
    mt5.acc.equity = 100_000.0
    sl_blend(mt5, tmp_path)
    assert mt5.net("USOIL.cash") == -2.52  # 0.758 of 3.33


@pytest.mark.parametrize("now,extra,banks", [
    (NOON, {}, True), (NOON + timedelta(days=1), {}, False),
    (NOON, {"stops_shut": "2026-12-11T12:45:00+00:00"}, False), (NOON, {"stops_shut": "2026-12-11T11:45:00+00:00"}, True)])
def test_nothing_is_banked_while_the_winners_markets_are_shut(tmp_path, now, extra, banks):
    # Oil's stop alone would take the closed balance to $95,003 while bitcoin's profit stays open. On a Saturday, or in
    # the hour a market in its daily break is given to take its new stop, nothing is closed for it.
    day, near = now.date().isoformat(), ex.closure(now)
    mt5, _ = offset(tmp_path, oil=-1_500.0, btc=3_000.0, executed_session="2026-12-10",
                    stops_day=day + (" gap, last" if near else ""),
                    day={"id": day, "reference": 100_000.0, "balance": 100_000.0}, **extra)
    mt5.acc.equity = 101_500.0
    sl_blend(mt5, tmp_path, now=now, books=TWO, broker_sl=None)
    assert ("BANK" in [x["event"] for x in rows(tmp_path)]) is banks and (mt5.positions == []) is banks


@pytest.mark.parametrize("d,h,sl,banks", [(11, 19, True, True), (10, 19, True, False), (11, 14, True, False),
                                          (11, 19, False, False)])
def test_before_a_closure_the_next_days_closed_floor_counts_too(tmp_path, d, h, sl, banks):
    # $2,000 were closed in profit today. Oil's stop would take the closed balance to $97,003: above today's floor
    # ($95,700), but past the one the weekend's days will have, $4,300 below the $102,000 of now.
    now, day = at(2026, 12, d, h, 45), f"2026-12-{d}"
    mt5, _ = offset(tmp_path, oil=-1_500.0, btc=3_000.0, executed_session="2026-12-10", broker_sl=sl,
                    stops_day=ex.trading_day(now) + (" gap" if ex.closure(now) else ""),
                    day={"id": day, "reference": 100_000.0, "balance": 100_000.0})
    mt5.acc.balance, mt5.acc.equity = 102_000.0, 103_500.0
    sl_blend(mt5, tmp_path, now=now, books=TWO, broker_sl=None)
    assert ("BANK" in [x["event"] for x in rows(tmp_path)]) is banks


@pytest.mark.parametrize("now,last,banks", [(FRI, "2026-12-10", True), (THU, "2026-12-09", False)])
def test_the_last_rebalance_before_a_closure_counts_that_floor_too(tmp_path, now, last, banks):
    # The same book at the rebalance: on a Friday it is banked and opened again, on a Thursday only its sizes change.
    day = now.date().isoformat()
    mt5, _ = offset(tmp_path, oil=-1_500.0, btc=3_000.0, stops_day=day,
                    day={"id": day, "reference": 100_000.0, "balance": 100_000.0})
    mt5.acc.balance, mt5.acc.equity = 102_000.0, 103_500.0
    w = {"USO": -0.20, "IBIT": 0.10}
    sl_blend(mt5, tmp_path, now=now, books=two(w, w, last=(last, last), today=(day, day)), broker_sl=None)
    assert [x["event"] for x in rows(tmp_path)] == (["BANK", "REBALANCE"] if banks else ["REBALANCE"])


def test_a_market_in_its_nightly_break_has_an_hour_to_take_its_new_stop(tmp_path):
    on(tmp_path, day_start="ny-close", stops_day="2026-12-10", day={"id": "2026-12-10", "reference": 100_000.0})
    mt5 = FakeMT5()
    mt5.hold("USOIL.cash", -3.33, sl=80.0)
    mt5.hook = lambda m, q: NS(retcode=10018, comment="Market closed")
    sl_blend(mt5, tmp_path, now=NIGHT, broker_sl=None)
    assert state(tmp_path)["stops_shut"] == (NIGHT + timedelta(hours=1)).isoformat()
    sl_blend(mt5, tmp_path, now=NIGHT + timedelta(hours=1), broker_sl=None)
    assert state(tmp_path)["stops_shut"] == (NIGHT + timedelta(hours=1)).isoformat() and len(mt5.sent) == 2  # one hour only
    mt5.hook = None
    sl_blend(mt5, tmp_path, now=NIGHT + timedelta(hours=2), broker_sl=None)
    assert state(tmp_path)["stops_shut"] is None and mt5.positions[0].sl == 72.91


# ---------- an order filled in part, and what the broker's lists show (1.12.0) ----------

@pytest.mark.parametrize("rests", [False, True])
def test_an_opening_filled_in_part_has_its_stop_and_the_rest_is_asked_for_again(tmp_path, rests):
    mt5 = FakeMT5()
    mt5.part, mt5.rests = 0.4, rests
    r = sl_blend(mt5, tmp_path)
    (p,) = mt5.positions
    assert p.volume == 1.33 and p.sl > 0 and any("1.33 of 3.33 lots were filled" in n for n in r["notes"])
    assert orders(tmp_path)[0]["filled"] == 1.33 and orders(tmp_path)[0]["stop_after_s"] == 0.0
    assert mt5.orders == [] and (FakeMT5.TRADE_ACTION_REMOVE in actions(mt5)) is rests  # never filled later, on top
    mt5.part = None
    r = sl_blend(mt5, tmp_path, now=FRI + timedelta(minutes=15))
    assert mt5.net("USOIL.cash") == -3.33 and all(p.sl for p in mt5.positions) and "1 of 1 orders done" in r["status"]
    # together, the two stops lose the $4,300 above the floor and no more
    assert sum(p.volume * (p.sl - 60.006) * 100 for p in mt5.positions) == pytest.approx(4_300, abs=5)
    assert "already executed" in sl_blend(mt5, tmp_path, now=FRI + timedelta(minutes=30))["status"]


def test_a_done_answer_for_less_than_was_asked_is_a_part(tmp_path):
    mt5 = FakeMT5()
    mt5.hook = lambda m, q: m.fill({**q, "volume": 1.0}) if len(m.sent) == 1 else PASS
    sl_blend(mt5, tmp_path)
    assert mt5.net("USOIL.cash") == -1.0 and state(tmp_path).get("executed_session") is None
    sl_blend(mt5, tmp_path, now=FRI + timedelta(minutes=15))
    assert mt5.net("USOIL.cash") == -3.33


def test_an_order_still_on_the_book_is_taken_off_before_anything_new(tmp_path):
    mt5 = FakeMT5()
    mine = NS(ticket=9, symbol="USOIL.cash", magic=ex.MAGIC_NUMBER, volume_current=1.0)
    theirs = NS(ticket=10, symbol="USOIL.cash", magic=0, volume_current=1.0)
    mt5.orders = [mine, theirs]
    mt5.hook = lambda m, q: NS(retcode=10013) if q["action"] == m.TRADE_ACTION_REMOVE else PASS
    assert "still on the broker's book" in sl_blend(mt5, tmp_path)["status"] and mt5.positions == []
    mt5.hook = None
    assert "rebalanced" in sl_blend(mt5, tmp_path, now=FRI + timedelta(minutes=15))["status"]
    assert mt5.orders == [theirs] and mt5.net("USOIL.cash") == -3.33  # another's order is left alone
    mt5.orders_get = lambda: None  # the book cannot be read
    assert "cannot be read" in sl_blend(mt5, tmp_path, now=MON, books=MON_OIL)["status"]


def test_a_book_that_looks_empty_is_not_opened_a_second_time(tmp_path):
    mt5 = FakeMT5()
    sl_blend(mt5, tmp_path)
    held, n = list(mt5.positions), len(mt5.sent)
    mt5.positions.clear()  # the terminal has just started, and its list has not come yet
    for k in (0, 15):
        with pytest.raises(ex.SafetyStop, match="1 position.* not on the broker's list"):
            sl_blend(mt5, tmp_path, now=MON + timedelta(minutes=k), books=MON_OIL)
    assert len(mt5.sent) == n
    mt5.positions.extend(held)
    assert "rebalanced" in sl_blend(mt5, tmp_path, now=MON + timedelta(minutes=30), books=MON_OIL)["status"]
    assert mt5.net("USOIL.cash") == -3.33


def test_the_list_the_orders_are_planned_from_is_the_one_checked(tmp_path):
    mt5 = FakeMT5()
    sl_blend(mt5, tmp_path)
    n, real = len(mt5.sent), mt5.positions_get
    mt5.positions_get = lambda: () if any(f.function == "rebalance" for f in inspect.stack()[1:6]) else real()
    with pytest.raises(ex.SafetyStop, match="not on the broker's list"):  # every other read shows the position
        sl_blend(mt5, tmp_path, now=MON, books=MON_OIL)
    assert len(mt5.sent) == n and mt5.net("USOIL.cash") == -3.33


def test_a_list_that_is_still_loading_fires_no_kill_switch(tmp_path):
    mt5 = FakeMT5()
    sl_blend(mt5, tmp_path)
    held = list(mt5.positions)
    mt5.positions.clear()
    mt5.acc.equity = 95_000.0  # the open profit, $5,000, is not counted until the position is loaded

    class Loading(list):
        def append(self, s):
            super().append(s)
            if len(self) == 3:
                mt5.positions[:], mt5.acc.equity = held, 100_000.0
    waits = Loading()
    r = sl_blend(mt5, tmp_path, now=NOON + timedelta(days=3), slept=waits)
    assert "KILL" not in r["status"] and mt5.positions == held and waits[:3] == [ex.LIST_WAIT_S] * 3
    mt5.positions.clear()
    mt5.acc.equity = 95_000.0  # never explained: after LIST_TRIES the reading counts, as before
    assert sl_blend(mt5, tmp_path, now=NOON + timedelta(days=3, minutes=15))["status"].startswith("KILL")


def test_what_was_opened_before_a_crash_is_remembered(tmp_path):
    mt5 = FakeMT5()

    class Crash(BaseException):
        pass

    def hook(m, q):
        if m.positions:
            raise Crash  # the power goes at the second order
        return PASS
    mt5.hook = hook
    with pytest.raises(Crash):
        sl_blend(mt5, tmp_path, books=TWO)
    n = len(mt5.positions)
    mt5.hook, mt5.positions[:] = None, []  # and the terminal comes back with an empty list
    with pytest.raises(ex.SafetyStop, match="not on the broker's list"):
        sl_blend(mt5, tmp_path, now=FRI + timedelta(minutes=15), books=TWO)
    assert n == 1 and mt5.positions == []


def reach_stop(mt5, p, volume=None):
    """The broker's server closes a position, or a part of it, at its stop."""
    mt5.fill({"type": 1 - p.type, "position": p.ticket, "symbol": p.symbol, "volume": volume or p.volume, "price": p.sl,
              "magic": 0, "comment": "[sl]"})


def test_a_position_that_its_deals_closed_is_gone(tmp_path):
    mt5 = FakeMT5()
    sl_blend(mt5, tmp_path)
    reach_stop(mt5, mt5.positions[0], volume=1.0)  # filled in two parts
    reach_stop(mt5, mt5.positions[0])
    assert mt5.positions == []
    assert "rebalanced" in sl_blend(mt5, tmp_path, now=MON, books=MON_OIL)["status"] and mt5.net("USOIL.cash") == -3.33


def test_a_position_that_was_only_reduced_is_not_taken_for_closed(tmp_path):
    mt5 = FakeMT5()
    sl_blend(mt5, tmp_path)
    reach_stop(mt5, mt5.positions[0], volume=0.83)  # as a rebalance reduces one: a closing deal, and 2.50 lots left
    held, n = list(mt5.positions), len(mt5.sent)
    mt5.positions.clear()
    with pytest.raises(ex.SafetyStop, match="not on the broker's list"):
        sl_blend(mt5, tmp_path, now=MON, books=MON_OIL)
    assert len(mt5.sent) == n and held[0].volume == 2.5


def test_a_terminal_without_its_broker_trades_nothing(tmp_path):
    mt5 = FakeMT5()
    mt5.term.connected = False
    with pytest.raises(ex.SafetyStop, match="not connected"):
        sl_blend(mt5, tmp_path)
    assert mt5.sent == []


def test_old_daily_bars_say_nothing_about_today(tmp_path):
    mt5 = FakeMT5()
    bars(mt5, "USOIL.cash", alt(0.01), last=date(2026, 12, 4))  # the last completed one is of 3 December, 8 days ago
    r = sl_blend(mt5, tmp_path)
    assert mt5.net("USOIL.cash") == -3.33 and any("are old" in n for n in r["notes"])  # 1.00x, not 1.80x
    bars(mt5, "USOIL.cash", alt(0.01), last=date(2026, 12, 7))  # of 4 December: a week
    assert ex.symbol_vol(mt5, "USOIL.cash", FRI) == pytest.approx(0.01 * (20 / 19) ** 0.5, rel=0.01)


# ---------- the firms' presets (1.12.0) ----------

def test_the_brightfunded_preset_is_the_owners():
    base = {"ceiling": 0.0145, "shield": ex.TIGHT_GUARD, "daily": -0.034, "total": -0.075,
            "settings": {"broker_sl": True, "day_start": "prague"}}
    assert ex.BF_PROFILES == {"bf_phase1": {"mult": 1.35, "plock": (0.060, 1.10), "target": 0.08, **base},
                              "bf_phase2": {"mult": 1.05, "plock": (0.035, 0.80), "target": 0.05, **base},
                              "bf_funded": {"mult": 0.80, "plock": None, "target": None, **base}}


def test_the_brightfunded_preset_trades_inside_4_and_8_percent(tmp_path):
    mt5 = FakeMT5()
    bars(mt5, "USOIL.cash", alt(0.01), last=THU.date())
    sl_blend(mt5, tmp_path, now=THU, books=THU_OIL, profile="bf_phase1", broker_sl=None)
    (p,) = mt5.positions
    assert p.volume == 4.5  # $100,000 x 0.20 x 1.35 at $6,000 a lot
    assert p.volume * (p.sl - 60.006) * 100 == pytest.approx(3_400, abs=5)  # its stop: the whole 3.4%
    assert state(tmp_path)["broker_sl"] is True and state(tmp_path).get("day_start", "prague") == "prague"
    mt5.acc.equity = 96_600.0
    assert sl_blend(mt5, tmp_path, now=THU + timedelta(minutes=15), broker_sl=None,
                    profile=None)["status"].startswith("KILL (daily)")


@pytest.mark.parametrize("profile,stored,named,sl,start", [
    ("cti_phase1", {}, {}, True, BOTH), ("cti_phase2", {}, {}, True, BOTH), ("bf_funded", {}, {}, True, "prague"),
    ("fp_phase1_balanced", {}, {}, False, "prague"),
    ("cti_phase1", {}, dict(broker_sl=False, day_start="utc+2"), False, "utc+2"),        # a run that names one decides
    ("cti_phase1", dict(broker_sl=False, day_start="ny-close"), {}, False, "ny-close"),  # and so does what is stored
])
def test_a_firms_preset_brings_its_own_settings(tmp_path, profile, stored, named, sl, start):
    started(tmp_path, strategy=BLEND, **stored)
    sl_blend(FakeMT5(), tmp_path, now=NOON, profile=profile, **{"broker_sl": None, "day_start": None, **named})
    s = state(tmp_path)
    assert (s.get("broker_sl", False), s.get("day_start", "prague")) == (sl, start)
    sl_blend(FakeMT5(), tmp_path, now=NOON, profile="fp_phase1_balanced", broker_sl=None)  # kept under another profile
    assert (state(tmp_path).get("broker_sl", False), state(tmp_path).get("day_start", "prague")) == (sl, start)


def test_an_account_that_begins_on_a_default_nobody_named_says_so(tmp_path):
    a, b, c = (ex.account_dir(tmp_path, x) for x in "abc")
    assert "ON DEFAULTS NOBODY NAMED: no profile, broker sl False, day start prague" in go(numbered(1), a)["status"]
    assert "ON DEFAULTS" not in go(numbered(1), a, now=FRI + timedelta(minutes=15))["status"]  # once
    assert "ON DEFAULTS" not in sl_blend(numbered(2), b, day_start="ny-close")["status"]
    for k in ("state", "backup"):  # both are lost: the start record keeps the initial balance, not the settings
        (b / ex.FILES[k]).unlink()
    r = sl_blend(numbered(2), b, now=NOON, broker_sl=None)
    assert "ON DEFAULTS NOBODY NAMED: broker sl False, day start prague" in r["status"]
    assert "ON DEFAULTS" not in sl_blend(numbered(3), c, broker_sl=None, profile="cti_phase1")["status"]


# ---------- a firm's own names for its markets (1.12.0) ----------

CTI = {"USTEC": (20000.0, 0.01, 0.01), "US500": (6000.0, 0.01, 0.01), "XAUUSD": (2600.0, 0.01, 1.0),
       "XAGUSD": (30.0, 0.001, 5.0), "XTIUSD": (60.0, 0.01, 1.0), "BTCUSD": (90000.0, 0.01, 0.01)}


def test_city_traders_imperiums_names_are_known(tmp_path):
    mt5 = FakeMT5(symbols=CTI)
    six = dict(QQQ=0.10, SPY=-0.10, GLD=0.10, SLV=-0.10, USO=-0.20, IBIT=0.10)
    r = sl_blend(mt5, tmp_path, now=THU, profile="cti_phase1",
                 books=two(six, six, last=("2026-12-09",) * 2, today=("2026-12-10",) * 2))
    assert {p.symbol for p in mt5.positions} == set(CTI) and not any("not traded" in n for n in r["notes"])
    assert mt5.net("XTIUSD") == -3.33  # oil is the largest position: it is never skipped for its name


def test_an_account_can_name_its_symbols_itself(tmp_path):
    mt5 = FakeMT5(symbols={**CTI, "OIL.x": (60.0, 0.01, 1.0)})
    (tmp_path / "symbols.txt").write_text("USO=OIL.x\n\n IBIT = BTCUSD \n")
    sl_blend(mt5, tmp_path, books=TWO)
    assert (mt5.net("OIL.x"), mt5.net("XTIUSD"), mt5.net("BTCUSD")) == (-3.33, 0, 0.11)
    (tmp_path / "symbols.txt").write_text("USO=OIL.gone\n")  # named, but not on the account: reported, not replaced
    r = sl_blend(mt5, tmp_path, now=MON, books=MON_OIL)
    assert mt5.net("XTIUSD") == 0 and any("USO" in n and "no such symbol" in n for n in r["notes"])
    assert r["status"].startswith("rebalanced") and "NOT TRADED, no such symbol on this account: USO" in r["status"]


@pytest.mark.parametrize("text", ["OIL=XTIUSD", "USO", "USO=", "USO=A\nUSO=B", "USO=XTIUSD\nGLD=XTIUSD",
                                  "USO=XAUUSD"])  # the last one is gold's own name
def test_a_symbols_file_that_is_not_clear_trades_nothing(tmp_path, text):
    (tmp_path / "symbols.txt").write_text(text)
    mt5 = FakeMT5(symbols=CTI)
    with pytest.raises(ex.SafetyStop, match="symbols.txt"):
        sl_blend(mt5, tmp_path)
    assert mt5.sent == []
    mt5.hold("XTIUSD", -5.0)
    mt5.acc.equity = 90_000.0
    assert sl_blend(mt5, tmp_path, now=FRI + timedelta(minutes=15))["status"].startswith("KILL")  # and holds back nothing


# ---------- what the demo accounts' own days showed (1.13.0) ----------

def test_a_record_that_goes_back_to_an_older_session_is_not_traded_again(tmp_path):
    mt5 = FakeMT5()
    go(mt5, tmp_path)  # Thursday's session
    n = len(mt5.sent)
    back = book(last="2026-12-09", weights={"USO": 0.30})  # Thursday's close was withdrawn at its source
    r = go(mt5, tmp_path, now=FRI + timedelta(minutes=15), B=back)
    assert "went back to session 2026-12-09, and 2026-12-10 was already traded" in r["status"] and len(mt5.sent) == n
    assert "already executed" in go(mt5, tmp_path, now=FRI + timedelta(minutes=30))["status"] and len(mt5.sent) == n
    go(mt5, tmp_path, now=MON, B=book(last="2026-12-11", today="2026-12-12", weights={"USO": 0.30}))
    assert mt5.net("USOIL.cash") == pytest.approx(0.30 * mt5.acc.equity / 6_000, abs=0.011)  # a newer one is traded


def test_a_state_written_before_1_13_refuses_an_older_session_too(tmp_path):
    started(tmp_path, executed_session="2026-12-10")
    mt5 = FakeMT5()
    assert "went back" in go(mt5, tmp_path, B=book(last="2026-12-09"))["status"] and mt5.sent == []


def test_after_a_banked_book_an_older_session_does_not_open_it_again(tmp_path):
    on(tmp_path)
    mt5 = FakeMT5()
    sl_blend(mt5, tmp_path, books=TWO, broker_sl=None)  # Thursday's session
    oil, btc = (next(p for p in mt5.positions if p.symbol == s) for s in ("USOIL.cash", "BTCUSD"))
    oil.profit, oil.sl, btc.profit = -1_500.0, 75.0, 3_000.0
    mt5.acc.equity = mt5.acc.balance + 1_500.0
    r = sl_blend(mt5, tmp_path, books=TWO, now=FRI + timedelta(minutes=15), broker_sl=None)
    assert "BANKED" in r["status"]
    for p in list(mt5.positions):  # whatever that run opened again is closed by hand: only what is asked next counts
        mt5.positions.remove(p)
    s = state(tmp_path)
    s.update(executed_session=None, held=[])
    (tmp_path / ex.FILES["state"]).write_text(json.dumps(s))
    n, old = len(mt5.sent), two(*OIL, last=("2026-12-09", "2026-12-09"))
    r = sl_blend(mt5, tmp_path, books=old, now=FRI + timedelta(minutes=30), broker_sl=None)
    assert "went back" in r["status"] and len(mt5.sent) == n
    sl_blend(mt5, tmp_path, books=TWO, now=FRI + timedelta(minutes=45), broker_sl=None)
    assert mt5.net("USOIL.cash") < 0  # its own session opens the book again


@pytest.mark.parametrize("last,today", [("2026-12-10", "2026-12-14"), ("2026-12-14", "2026-12-14"),
                                        ("2026-12-11", "2026-12-10")])
def test_a_record_whose_dates_cannot_be_is_refused(tmp_path, last, today):
    # Traded once, a session still to come would make every real one after it an older one.
    mt5 = FakeMT5()
    with pytest.raises(ex.SafetyStop, match="dates cannot be"):
        go(mt5, tmp_path, B=book(last=last, today=today))
    assert mt5.sent == [] and "rebalanced" in go(mt5, tmp_path)["status"]


@pytest.mark.parametrize("waits", [{}, {"stops_retry": (NOON + timedelta(minutes=45)).isoformat()}])
def test_a_new_profile_moves_the_stops_before_the_book_is_judged_by_them(tmp_path, waits):
    # Oil's stop is where the earlier profile's 4.3% put it: reached, it would leave a closed balance of $96,003, inside
    # that profile's floor ($95,700) and past the new one's ($96,600). It moves first, so nothing has to be closed.
    mt5, (oil, btc) = offset(tmp_path, oil=-500.0, btc=1_000.0, executed_session="2026-12-10", **waits)
    mt5.acc.equity = 100_500.0
    r = sl_blend(mt5, tmp_path, books=TWO, now=NOON, profile="bf_phase1", broker_sl=None)
    assert set(actions(mt5)) == {mt5.TRADE_ACTION_SLTP} and len(mt5.positions) == 2 and "BANKED" not in r["status"]
    lost = 5 * 100 * (mt5.pos(oil).sl - 60.006) + 0.2 * (89_991.0 - mt5.pos(btc).sl)
    assert lost == pytest.approx(100_500.0 - 96_600.0, abs=10)  # together they land on the new floor


SLASH = {"NAS100": (20000.0, 0.01, 0.01), "US500": (6000.0, 0.01, 0.01), "XAU/USD": (2600.0, 0.01, 1.0),
         "XAG/USD": (30.0, 0.001, 5.0), "WTI/USD": (60.0, 0.01, 1.0), "BTC/USD": (90000.0, 0.01, 0.01)}


def test_names_with_a_slash_are_known(tmp_path):
    mt5 = FakeMT5(symbols=SLASH)
    six = dict(QQQ=0.10, SPY=-0.10, GLD=0.10, SLV=-0.10, USO=-0.20, IBIT=0.10)
    r = sl_blend(mt5, tmp_path, now=THU, profile="bf_phase1",
                 books=two(six, six, last=("2026-12-09",) * 2, today=("2026-12-10",) * 2))
    assert {p.symbol for p in mt5.positions} == set(SLASH) and not any("not traded" in n for n in r["notes"])


@pytest.mark.parametrize("gone,asset", [("WTI/USD", "USO"), ("XAG/USD", "SLV")])  # one the book sells; one it holds at zero
def test_an_account_that_is_not_a_demo_opens_its_whole_book_or_nothing(tmp_path, gone, asset):
    firm, trial = ex.account_dir(tmp_path, "firm"), ex.account_dir(tmp_path, "trial")
    names = {k: v for k, v in SLASH.items() if k != gone}
    mt5, said = numbered(server="Firm-Server", mode=0, symbols=names), []
    token = ex.lock_account(mt5, firm)

    def one(root, m, now=FRI, **k):
        return ex.run(m, BLEND, now, root, fetch=lambda u: json.dumps(TWO[u]).encode(), sleep=lambda s: None,
                      out=said.append, profile="bf_phase1", **k)
    one(firm, mt5, live=token, dry_run=True)
    assert f"NOTHING IS OPENED: no symbol on this account for {asset}" in "\n".join(said)
    with pytest.raises(ex.SafetyStop, match=f"no symbol on this account for {asset}, .* whole book or nothing"):
        one(firm, mt5, live=token)
    assert mt5.sent == [] and not (firm / ex.FILES["halt"]).exists()
    mt5.add(gone, *SLASH[gone])  # or its name in symbols.txt
    assert "rebalanced" in one(firm, mt5, now=FRI + timedelta(minutes=15), live=token)["status"]
    demo = numbered(5, symbols=names)  # a demo goes on without it, as before
    assert "rebalanced" in one(trial, demo)["status"] and demo.net("BTC/USD") > 0


def test_while_a_firm_has_one_market_disabled_its_book_is_only_made_smaller(tmp_path):
    mt5 = numbered(server="Firm-Server", mode=0, symbols=SLASH)
    token = ex.lock_account(mt5, tmp_path)

    def one(now, books, **k):
        return ex.run(mt5, BLEND, now, tmp_path, fetch=lambda u: json.dumps(books[u]).encode(), sleep=lambda s: None,
                      out=lambda s: None, profile="bf_phase1", live=token, **k)
    held = dict(USO=-0.20, IBIT=0.10)
    one(THU, two(held, held, last=("2026-12-09",) * 2, today=("2026-12-10",) * 2))
    (oil,) = [p for p in mt5.positions if p.symbol == "WTI/USD"]
    btc, before, n = mt5.net("BTC/USD"), (oil.volume, oil.sl), len(mt5.sent)
    assert btc > 0 and oil.sl > 60
    want = dict(USO=-0.10, IBIT=0.05, GLD=0.10)  # less oil, less bitcoin, new gold
    mt5.syms["WTI/USD"].trade_mode = mt5.SYMBOL_TRADE_MODE_DISABLED
    dry = one(FRI, two(want, want), dry_run=True)
    assert [(leg["side"], leg["symbol"]) for leg in dry["legs"]] == [("sell", "BTC/USD")] and len(mt5.sent) == n
    r = one(FRI, two(want, want))  # bitcoin is halved; gold is not opened, and oil keeps its position and its stop
    assert "1 of 1 orders done; NOTHING IS OPENED: no symbol on this account for USO" in r["status"]
    assert mt5.net("BTC/USD") == pytest.approx(btc / 2, abs=0.011) and mt5.net("XAU/USD") == 0
    assert oil in mt5.positions and oil.volume == before[0] and oil.sl > 60
    with pytest.raises(ex.SafetyStop, match="no symbol on this account for USO"):  # nothing is left to make smaller
        one(FRI + timedelta(minutes=15), two(want, want))
    mt5.syms["WTI/USD"].trade_mode = mt5.SYMBOL_TRADE_MODE_FULL
    r = one(FRI + timedelta(minutes=30), two(want, want))  # the market is back: the whole book of the same session
    assert "NOTHING IS OPENED" not in r["status"] and oil.volume < before[0] and mt5.net("XAU/USD") > 0
