"""AEGIS1-F (research/preregistrations/AEGIS1-F.md): the owner's SOVEREIGN-AEGIS followed forward, both modes as
given, judged once. On records built so the answer is known: the two are the modes of its own record, nothing is registered once
the first forward session has begun or judged before the last one is final, each gate fails alone, and the registered design is
the code and the spec in the repository."""

import json
from datetime import datetime, timezone
from pathlib import Path

import pytest

from scripts import aegis1f
from scripts import aegis_book as ab

ROOT = Path(__file__).resolve().parents[2]
CAP = 200_000.0


def _record(days, nets, first_failure=None, last=None, waiting=()):
    rules = {}
    for k in aegis1f.THREE:
        eq, rows = CAP, []
        for d, n in zip(days, nets):
            rows.append({"day": d, "start": eq, "equity": eq + n, "worst_eq": eq + min(n, 0.0)})
            eq += n
        rules[k] = {"rows": rows, "net_since_start": eq - CAP, "worst_fall_intraday": -0.01,
                    "firm": {"first_failure": first_failure}}
    return {"capital": CAP, "start": "2026-12-10", "last": last or days[-1], "waiting": list(waiting),
            "rules": rules}


DAYS = ["2026-12-10", "2026-12-11", "2026-12-14", "2027-06-01", "2027-11-30", "2027-12-01"]
FWD = DAYS[1:5]


def test_the_two_are_the_modes_of_its_own_record_and_its_code_is_frozen():
    assert aegis1f.THREE == tuple(n for n, _ in ab.MODES) and len(aegis1f.THREE) == aegis1f.TESTS == 2
    for f in ("scripts/aegis_book.py", "scripts/hydra_v2_book.py", "scripts/hydra_v2_data.py",
              "research/external/aegis/strategies/sovereign_aegis.py", "scripts/aegis1f.py", "scripts/sovereign_data.py"):
        assert f in aegis1f.CODE


def test_a_clean_year_passes_and_each_gate_fails_alone():
    good = _record(FWD, [500.0, -200.0, 900.0, 100.0])
    res = aegis1f.result(good, good, DAYS, {"2026-12-10": 100.0, "2027-11-30": 110.0})
    assert res["verdict"] == "PASSED" and res["passed"] == list(aegis1f.THREE)
    r = res["rules"][aegis1f.THREE[0]]
    assert r["months"] == {"2026-12": 300.0, "2027-06": 900.0, "2027-11": 100.0}
    assert abs(sum(r["months"].values()) - r["net_8bp"]) < 1e-9 and abs(res["holding_spy_return"] - 0.10) < 1e-12
    cases = {"complete": (_record(FWD[:2] + FWD[3:], [500.0, -200.0, 100.0]), None),   # a session missing
             "net_8bp": (_record(FWD, [-500.0, 100.0, 100.0, 100.0]), good),
             "net_16bp": (good, _record(FWD, [100.0, -200.0, -100.0, 100.0])),
             "firm_rules": (_record(FWD, [500.0, -200.0, 900.0, 100.0], first_failure="2027-06-01"), None)}
    for gate, (b8, b16) in cases.items():
        res = aegis1f.result(b8, b16 or b8, DAYS)
        failed = res["rules"][aegis1f.THREE[1]]["failed_gates"]
        assert failed == [gate] and res["verdict"] == "FAILED", (gate, failed)


def test_the_last_session_must_be_final_with_bitcoin_s_and_tlt_s_own_bars():
    short = _record(FWD[:3], [500.0, -200.0, 900.0])
    assert aegis1f.result(short, short, DAYS)["rules"][aegis1f.THREE[-1]]["failed_gates"] == ["complete"]
    waiting = _record(FWD, [500.0, -200.0, 900.0, 100.0], waiting=("2027-12-01",))
    assert aegis1f.result(waiting, waiting, DAYS)["verdict"] == "FAILED"


def test_nothing_is_judged_before_the_last_session_is_final():
    with pytest.raises(SystemExit, match="before 2027-12-02"):
        aegis1f.main(["judge", "nowhere", "nowhere", "nowhere"], now=datetime(2027, 12, 1, 23, 59, tzinfo=timezone.utc))


def test_nothing_is_registered_once_the_first_forward_session_has_begun():
    with pytest.raises(SystemExit, match="too late"):
        aegis1f.main(["preregister"], now=datetime(2026, 12, 11, 0, 0, tzinfo=timezone.utc))
    assert str(aegis1f.FORWARD[0]) > ab.START  # the first judged session comes after the record's start


def test_the_registered_design_is_the_code_and_the_spec_in_the_repository():
    trials = [json.loads(line) for line in (ROOT / "research" / "registry.jsonl").read_text().splitlines()
              if '"AEGIS1-F"' in line]
    reg = [t for t in trials if t.get("id") == "AEGIS1-F"]
    assert reg, "AEGIS1-F is not registered"
    frozen = json.loads(aegis1f.SPEC.read_text())
    assert frozen["sha256"] == aegis1f.spec_sha(aegis1f.spec()) and frozen["code_sha256"] == aegis1f.code_hash()
    assert frozen["sha256"] in (ROOT / aegis1f.DOC).read_text()
    assert frozen["sha256"] in json.dumps(reg) and frozen["code_sha256"] in json.dumps(reg)
