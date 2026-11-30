"""The forward paper record of the owner's new rules (scripts/sovereign_v2_book.py), on markets built so the answer
is known: every setting starts flat at the start's close with $200,000, a session enters only once its bars are
final (never the UTC day still running, never a session bitcoin has no bar of its own for), the record is the red
team's replay of the package's own weights with the entry charged, and the report says so when nothing has been
booked yet and never adds the settings together."""

import datetime as dt
import json

import numpy as np
import pytest

from scripts import sovereign_everything as ev
from scripts import sovereign_redteam as rt
from scripts import sovereign_v2_book as bk

CORE = ("QQQ", "SPY", "IWM", "GLD", "SLV", "USO")


def _days(n, first="2026-03-02"):
    d0, out = dt.date.fromisoformat(first), []
    while len(out) < n:
        if d0.weekday() < 5:
            out.append(d0.isoformat())
        d0 += dt.timedelta(days=1)
    return out


def _series(days, path):
    return {d: {"o": float(x), "h": float(x) * 1.004, "l": float(x) * 0.996, "c": float(x), "adj": float(x)}
            for d, x in zip(days, path)}


def _market(n=160, seed=3, btc_skip=()):
    rng = np.random.default_rng(seed)
    days = _days(n)
    raw = {a: _series(days, 100 * np.cumprod(1 + rng.normal(0.0004, 0.012, n))) for a in CORE}
    btc_days = [d for d in days if d not in btc_skip]
    raw_x = {"BTC-USD": _series(btc_days, 30000 * np.cumprod(1 + rng.normal(0.001, 0.03, len(btc_days))))}
    return days, raw, raw_x


def test_nothing_is_booked_while_the_first_session_after_the_start_is_still_running():
    days, raw, raw_x = _market()
    B = bk.build(raw, raw_x, today=days[121], start=days[120])
    assert B["sessions"] == 0 and B["last"] == days[120]
    for r in B["rules"].values():
        assert r["rows"] == [] and r["equity"] == rt.CAPITAL and r["last_session"] is None and r["firm"] is None
    assert "No session after the start yet" in bk.report(B, "t")
    assert list(B["rules"]) == bk.keys() and len(B["rules"]) == 8


def test_a_session_enters_only_after_its_utc_day_is_over():
    days, raw, raw_x = _market()
    B = bk.build(raw, raw_x, today=days[123], start=days[120])
    assert B["sessions"] == 2 and B["last"] == days[122]
    assert [r["day"] for r in B["rules"][bk.key("TITAN-ULTRA", "eval")]["rows"]] == [days[121], days[122]]


def test_the_record_is_the_red_team_replay_of_the_package_s_own_weights_entry_charged():
    days, raw, raw_x = _market(seed=8)
    start, today = days[110], days[140]
    B = bk.build(raw, raw_x, today=today, start=start)
    M = ev.extended_module(str(bk.PKG), ())
    px, assets = ev.wide_panel(raw, raw_x, (), last=days[139])
    i0 = px["days"].index(start)
    moved = 0
    for name, mode in bk.RULES:
        W = ev.weights_of(lambda name=name, mode=mode: M.STRATEGY_REGISTRY[name](risk_mode=mode), px, assets)
        book = rt.replay(M, W, px, assets, i0, len(px["days"]) - 1, 8.0)
        r = B["rules"][bk.key(name, mode)]
        assert r["equity"] == book["rows"][-1]["equity"] and len(r["rows"]) == 29
        w0 = M.apply_prop_shield({a: float(W[i0, j]) for j, a in enumerate(assets)}, current_drawdown=0.0)
        assert r["rows"][0]["cost"] == pytest.approx(sum(abs(v) for v in w0.values()) * 8e-4)
        moved += r["equity"] != rt.CAPITAL
    H = rt.load_package(str(bk.HYDRA_PKG))
    for name, mode in bk.HYDRA_RULES:  # as given: no shield, the engine's weights pass unchanged
        W = ev.weights_of(lambda mode=mode: H.make_hydra_3_engine(mode), px, assets)
        book = rt.replay(bk._no_shield(), W, px, assets, i0, len(px["days"]) - 1, 8.0)
        r = B["rules"][bk.key(name, bk.AS_GIVEN)]
        assert r["equity"] == book["rows"][-1]["equity"] and len(r["rows"]) == 29
        assert r["rows"][0]["cost"] == pytest.approx(float(np.abs(W[i0]).sum()) * 8e-4)
        assert r["next_weights"] == {a: float(W[-1, j]) for j, a in enumerate(assets) if W[-1, j]}
        moved += r["equity"] != rt.CAPITAL
    assert moved == 8  # the built market made every setting trade


def test_a_session_bitcoin_has_no_bar_of_its_own_for_waits_for_the_next_run():
    days, raw, raw_x = _market(btc_skip=(days_skip := _days(160)[125],))
    B = bk.build(raw, raw_x, today=days[126], start=days[120])
    assert B["last"] == days[124] and B["bitcoin_waiting"] == [days_skip] and B["sessions"] == 4
    assert days_skip in bk.report(B, "t")


def test_the_start_must_be_a_session_and_must_have_passed():
    days, raw, raw_x = _market()
    with pytest.raises(SystemExit):
        bk.build(raw, raw_x, today=days[130], start="2026-03-07")  # a Saturday
    with pytest.raises(SystemExit):
        bk.build(raw, raw_x, today=days[100], start=days[120])     # the start is still ahead


def test_the_report_labels_the_record_and_never_adds_the_settings():
    days, raw, raw_x = _market()
    text = bk.report(bk.build(raw, raw_x, today=days[130], start=days[120]), "2026-03-02 00:41 UTC")
    assert "NEVER TRADED" in text and "never added together" in text and "short sale" in text
    assert sum(line.startswith(("| SOVEREIGN-TITAN-MAX", "| TITAN-ULTRA", "| SEC-TSMOM-4", "| HYDRA-3-"))
               for line in text.splitlines()) == 8
    assert "Total" not in text and "total" not in text


def test_main_writes_the_report_the_book_and_the_equity_file(tmp_path):
    days, raw, raw_x = _market()
    (tmp_path / "h").mkdir()
    (tmp_path / "x").mkdir()
    for a, s in raw.items():
        (tmp_path / "h" / f"{a}.json").write_text(json.dumps(s))
    (tmp_path / "x" / "BTC-USD.json").write_text(json.dumps(raw_x["BTC-USD"]))
    now = dt.datetime(2026, 9, 1, 0, 41, tzinfo=dt.timezone.utc)
    assert bk.main([str(tmp_path / "h"), str(tmp_path / "x"), str(tmp_path / "out"), "--today", days[125],
                    "--start", days[120]], now=now) == 0
    book = json.loads((tmp_path / "out" / "book.json").read_text())
    assert book["sessions"] == 4 and book["generated"] == "2026-09-01 00:41 UTC"
    rows = (tmp_path / "out" / "equity.csv").read_text().splitlines()
    assert rows[0].startswith("day,") and len(rows) == 1 + 1 + 4 and rows[1].startswith(days[120])
    assert "sessions booked: 4" in (tmp_path / "out" / "REPORT.md").read_text()


def test_the_report_names_the_markets_as_the_package_s_own_mt5_map_does():
    M = rt.load_package(str(bk.PKG))
    assert bk.SYMBOL == M.DEFAULT_MT5_SYMBOL_MAP
    days, raw, raw_x = _market()
    text = bk.report(bk.build(raw, raw_x, today=days[130], start=days[120]), "t")
    assert "BTCUSD" in text and "IBIT -" not in text and "IBIT +" not in text
