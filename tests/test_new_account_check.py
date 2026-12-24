"""new_account_check.py on a pretend account that is not a demo: READY only when everything the bot needs is there, and
each thing that is missing is named. It never sends an order and never writes a file."""
from __future__ import annotations

import io
import json
from contextlib import redirect_stdout
from datetime import datetime, timezone
from types import SimpleNamespace as NS

import pytest

from live import mt5_ftmo_executor as ex
from live import new_account_check as nac
from tests.mt5_kit import FakeMT5, book

UTC = timezone.utc
NOW = datetime(2026, 12, 22, 16, 0, tzinfo=UTC)  # a Tuesday, every market open
STRATEGY = "AEGIS_HYDRA_BLEND"
PROFILE = next(p for p, owner in ex.PROFILE_OWNER.items() if owner == STRATEGY)
PX = {"IBIT": 47465.0, "QQQ": 26678.7, "SPY": 7191.6, "GLD": 3751.8, "SLV": 44.675, "USO": 81.823}
NAMES = {"IBIT": "BTCUSD", "QQQ": "US100", "SPY": "US500", "GLD": "XAUUSD", "SLV": "XAGUSD", "USO": "USOIL"}
UNIT = {"IBIT": 1, "QQQ": 1, "SPY": 1, "GLD": 100, "SLV": 5000, "USO": 100}
LEV = {"IBIT": 5, "QQQ": 20, "SPY": 20, "GLD": 40, "SLV": 40, "USO": 40}


class Firm(FakeMT5):
    def __init__(self, names=NAMES, mode=1, server="Some-Server", vmin=0.01):
        super().__init__(server=server, mode=mode, balance=100_000.0, symbols={})
        self.acc.login, self.acc.trade_allowed, self.acc.margin_mode, self.acc.leverage = 77001, True, 2, 100
        self.term.connected, self.term.tradeapi_disabled = True, False
        self.t, self.asked, self.refuse, self.names = int(NOW.timestamp()) + 7200, [], {}, names
        for a, n in names.items():
            size = 0.01 if PX[a] > 100 else 0.001
            self.add(n, PX[a], size, UNIT[a] * size, spread_bps=3.0)
            i = self.syms[n]
            i.volume_min, i.swap_long, i.swap_short = vmin, 0.0, 0.0
            day = int(NOW.timestamp()) // 86400 * 86400
            self.rates[n] = [(day - 86400 * (39 - k), PX[a] * (1 + 0.008 * (-1) ** k)) for k in range(40)]

    def symbols_get(self):
        return tuple(self.syms.values())

    def orders_get(self):
        return ()

    def order_calc_margin(self, typ, name, lots, price):
        a = next(k for k, v in self.names.items() if v == name)
        return lots * UNIT[a] * price / LEV[a]

    def order_check(self, q):
        self.asked.append(q)
        return NS(retcode=self.refuse.get(q["symbol"], 0), comment="x")


@pytest.fixture
def ask(tmp_path, monkeypatch):
    monkeypatch.setattr(ex, "__file__", str(tmp_path / "mt5_ftmo_executor.py"))
    day = {"last": "2026-12-21", "today": "2026-12-22"}
    b = {"aegis": book(weights={"QQQ": 0.1, "USO": -0.1}, **day),
         "hydra": book(rule="HYDRA-V2-SAFE", version="hydra-v2-book-1", weights={"QQQ": 0.1, "USO": -0.1}, **day)}
    monkeypatch.setattr(ex.urllib.request, "urlopen",
                        lambda q, timeout=0: io.BytesIO(json.dumps(b["aegis" if "aegis" in q.full_url else "hydra"]).encode()))
    root = tmp_path / "accounts" / "next"

    def run(m, *more, lock=True, token=True, symbols=None):
        tok = ex.lock_account(m, ex.account_dir(tmp_path, "next")) if lock else None
        if symbols:
            (root / "symbols.txt").write_text(symbols, encoding="utf-8")
        before = {p.name: p.read_bytes() for p in root.glob("*")} if root.exists() else {}
        args = ["--bot", ".", "--account", "next", "--strategy", STRATEGY, "--profile", PROFILE, *more]
        if token and tok and not (m.acc.trade_mode == 0 and "demo" in m.acc.server.lower()):
            args += ["--live-account", tok]
        out = io.StringIO()
        with redirect_stdout(out):
            code = nac.main(args, m, NOW)
        after = {p.name: p.read_bytes() for p in root.glob("*")} if root.exists() else {}
        assert m.sent == [] and after == before, "it reads only"
        text = out.getvalue()
        assert (code == 0) == text.rstrip().endswith("READY") == ("NOT READY" not in text)
        return code, text
    run.root = root
    return run


def test_ready_when_everything_is_there_and_all_six_markets_were_asked_both_ways(ask):
    m = Firm()
    code, text = ask(m, "--balance", "100000")
    assert code == 0, text
    assert {(q["symbol"], q["type"]) for q in m.asked} == {(n, t) for n in NAMES.values() for t in (0, 1)}
    assert all(q["sl"] < q["price"] if q["type"] == 0 else q["sl"] > q["price"] for q in m.asked)
    assert "leverage 1:20" in text and "dry run: nothing sent" in text and "UTC+2" in text


def test_a_market_without_a_weight_today_is_asked_for_too(ask):
    code, text = ask(Firm({**NAMES, "SLV": "XAGUSD.b"}))
    assert code == 1 and "silver (SLV)" in text and "XAGUSD.b" in text and "SLV=NAME" in text
    code, text = ask(Firm({**NAMES, "SLV": "XAGUSD.b"}), lock=True, symbols="SLV=XAGUSD.b\n")
    assert code == 0, text


@pytest.mark.parametrize("change, said", [
    (lambda m: setattr(m.term, "connected", False), "not connected"),
    (lambda m: setattr(m.term, "trade_allowed", False), "Algo Trading is off"),
    (lambda m: setattr(m.term, "tradeapi_disabled", True), "refuses orders from Python"),
    (lambda m: setattr(m.acc, "trade_allowed", False), "read-only (investor) password"),
    (lambda m: setattr(m.acc, "trade_expert", False), "does not allow bots"),
    (lambda m: m.hold("XAUUSD", 0.01, magic=0), "needs an empty account"),
    (lambda m: m.rates.pop("BTCUSD"), "BTCUSD: its daily bars"),
    (lambda m: setattr(m.syms["USOIL"], "trade_mode", 3), "USOIL: the broker does not allow opening"),
    (lambda m: setattr(m.syms["US500"], "trade_stops_level", 30_000), "US500: a stop must be"),
    (lambda m: m.refuse.update({"XAUUSD": 10030}), "XAUUSD: the broker would refuse the bot's buy order: 10030"),
    (lambda m: setattr(m, "blind", 50), "the account could not be read"),
    (lambda m: setattr(m.syms["US100"], "trade_tick_value", 0.0), "US100: no quote or no contract value"),
])
def test_each_thing_that_is_missing_is_named(ask, change, said):
    m = Firm()
    ask(m)
    change(m)
    code, text = ask(m, lock=False) if "blind" in vars(m) and m.blind else ask(m)
    assert code == 1 and said in text, text


def test_a_share_with_the_name_of_a_metal_is_not_the_metal(ask):
    m = Firm({**NAMES, "GLD": "GOLD"})
    t = m.ticks["GOLD"]
    t.bid, t.ask = 41.0, 41.1
    code, text = ask(m)
    assert code == 1 and "GOLD: a price of 41.05 is not gold's" in text


def test_the_balance_that_was_bought(ask):
    code, text = ask(Firm(), "--balance", "25000")
    assert code == 1 and "not the 25,000.00 that was expected" in text


def test_before_the_folder_is_locked_it_says_what_comes_first(ask):
    code, text = ask(Firm(), lock=False)
    assert code == 1 and "run --lock-account first" in text


def test_the_token_is_asked_for_when_it_is_no_demo_and_refused_for_a_demo(ask):
    code, text = ask(Firm(), token=False)
    assert code == 1 and "none was given" in text
    code, text = ask(Firm(), "--live-account", "contest-0000000000000000", token=False)
    assert code == 1 and "this one is not it" in text


def test_a_demo_by_both_signs_needs_no_token(ask):
    code, text = ask(Firm(mode=0, server="Some-Demo"))
    assert code == 0, text
    code, text = ask(Firm(mode=0, server="Some-Demo"), "--live-account", "demo-0000000000000000")
    assert code == 1 and "WITHOUT --live-account" in text


def test_a_halt_left_by_a_run_before_the_token_is_found(ask):
    m = Firm()
    ask(m)
    (ask.root / ex.FILES["halt"]).write_text('{"kind": "guard", "reason": "x", "at": "2026-12-21", "until_day": null}')
    code, text = ask(m)
    assert code == 1 and "a halt stands in this folder" in text


def test_a_closed_market_is_said_and_does_not_make_it_unready(ask):
    m = Firm()
    for n in ("US100", "US500", "USOIL"):
        m.ticks[n].time -= 3600
        m.refuse[n] = 10018
    code, text = ask(m)
    assert code == 0 and text.count("look again when it is open") == 3


def test_coarse_lots_swaps_and_wide_spreads_are_told(ask):
    m = Firm(vmin=0.1)
    m.syms["XAUUSD"].swap_long = -12.5
    m.ticks["USOIL"].ask *= 1.01
    code, text = ask(m)
    assert code == 0 and "BTCUSD: its smallest lot" in text and "not swap-free" in text and "USOIL: a spread of" in text
