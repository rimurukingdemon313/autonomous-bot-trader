"""HYDRA-V2's audit (scripts/hydra_v2_truth.py), on data built so the answer is known: TLT joins the seven markets on
their own days with its own adjusted bars, a missing TLT bar is flagged and never invented, a market taken out is
the only one that changes, calendar years split on their first session, and HYDRA-3-STRICT's figures are quoted from
the committed audit, not recomputed."""

import json

import numpy as np

from scripts import hydra_v2_truth as hv
from scripts import sovereign_everything as ev

DAYS = [f"2026-01-{d:02d}" for d in range(5, 31) if d % 7 not in (3, 4)]


def _bars(days, base, adj=1.0):
    return {d: {"o": base + i, "h": base + i + 1, "l": base + i - 1, "c": base + i + 0.5, "v": 1.0,
                "adj": (base + i + 0.5) * adj} for i, d in enumerate(days)}


def _write(tmp_path, tlt_days):
    for folder in ("history", "history_extra", "history_tlt"):
        (tmp_path / folder).mkdir()
    for k, a in enumerate(ev.CORE):
        (tmp_path / "history" / f"{a}.json").write_text(json.dumps(_bars(DAYS, 100 + 10 * k)))
    (tmp_path / "history_extra" / "BTC-USD.json").write_text(json.dumps(_bars(DAYS, 50_000)))
    (tmp_path / "history_tlt" / "TLT.json").write_text(json.dumps(_bars(tlt_days, 90, adj=0.9)))


def test_tlt_joins_the_seven_on_their_own_days_with_its_adjusted_bars(tmp_path):
    _write(tmp_path, DAYS)
    px, assets = hv.panel(tmp_path / "history", tmp_path / "history_extra", tmp_path / "history_tlt", DAYS[-1])
    assert assets == list(ev.CORE) + ["IBIT", "TLT"] and px["days"] == DAYS
    assert np.allclose(px["c"]["TLT"], [(90 + i + 0.5) * 0.9 for i in range(len(DAYS))])
    assert all(px["live"]["TLT"])


def test_a_missing_tlt_bar_is_flagged_and_never_invented(tmp_path):
    _write(tmp_path, DAYS[:5] + DAYS[6:])
    px, _ = hv.panel(tmp_path / "history", tmp_path / "history_extra", tmp_path / "history_tlt", DAYS[-1])
    assert not px["live"]["TLT"][5] and px["c"]["TLT"][5] == px["c"]["TLT"][4]  # the last bar, held, flagged


def test_a_market_taken_out_is_the_only_one_that_changes():
    W = np.arange(24, dtype=float).reshape(3, 8) - 10
    assets = list(ev.CORE) + ["IBIT", "TLT"]
    out = hv.without(W, assets, "TLT")
    assert np.all(out[:, 7] == 0.0) and np.array_equal(out[:, :7], W[:, :7])


def test_calendar_years_split_on_their_first_session():
    days = ["2019-12-30", "2019-12-31", "2020-01-02", "2020-12-31", "2021-01-04", "2021-06-01"]
    assert hv.calendar_years(days) == {"2020": (1, 3), "2021": (3, 5)}


def test_hydra_3_strict_is_quoted_from_the_committed_audit():
    ref = hv.reference()
    assert round(ref["profit"]) == 1_406_296 and ref["clean_years_on_both"] == 4
    assert round(ref["years_8bp"]["2022"]) == -26_603 and ref["challenges"]["PASS"] == 163
