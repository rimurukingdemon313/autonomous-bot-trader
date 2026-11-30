"""HV2-F (research/preregistrations/HV2-F.md): the owner's HYDRA-V2 followed forward, both modes as given, judged
once. On records built so the answer is known: the two are the modes of its own record, nothing is registered after
the first forward session or judged before the last one is final, each gate fails alone, and the registered design is
the code and the spec in the repository."""

import json
from datetime import datetime, timezone
from pathlib import Path

import pytest

from scripts import hv2f
from scripts import hydra_v2_book as hb

ROOT = Path(__file__).resolve().parents[2]
CAP = 200_000.0


def _record(days, nets, first_failure=None, last=None, waiting=()):
    rules = {}
    for k in hv2f.THREE:
        eq, rows = CAP, []
        for d, n in zip(days, nets):
            rows.append({"day": d, "start": eq, "equity": eq + n, "worst_eq": eq + min(n, 0.0)})
            eq += n
        rules[k] = {"rows": rows, "net_since_start": eq - CAP, "worst_fall_intraday": -0.01,
                    "firm": {"first_failure": first_failure}}
    return {"capital": CAP, "start": "2026-11-27", "last": last or days[-1], "waiting": list(waiting),
            "rules": rules}


DAYS = ["2026-11-27", "2026-11-30", "2026-12-01", "2027-06-01", "2027-11-30", "2027-12-01"]
FWD = DAYS[1:5]


def test_the_two_are_the_modes_of_its_own_record_and_its_code_is_frozen():
    assert hv2f.THREE == tuple(n for n, _ in hb.MODES) and len(hv2f.THREE) == hv2f.TESTS == 2
    for f in ("scripts/hydra_v2_book.py", "scripts/hydra_v2_data.py", "research/external/hydra-v2/hydra_v2.py",
              "scripts/hv2f.py", "scripts/sovereign_data.py"):
        assert f in hv2f.CODE


def test_a_clean_year_passes_and_each_gate_fails_alone():
    good = _record(FWD, [500.0, -200.0, 900.0, 100.0])
    res = hv2f.result(good, good, DAYS, {"2026-11-27": 100.0, "2027-11-30": 110.0})
    assert res["verdict"] == "PASSED" and res["passed"] == list(hv2f.THREE)
    r = res["rules"][hv2f.THREE[0]]
    assert r["months"] == {"2026-11": 500.0, "2026-12": -200.0, "2027-06": 900.0, "2027-11": 100.0}
    assert abs(sum(r["months"].values()) - r["net_8bp"]) < 1e-9 and abs(res["holding_spy_return"] - 0.10) < 1e-12
    cases = {"complete": (_record(FWD[:2] + FWD[3:], [500.0, -200.0, 100.0]), None),   # a session missing
             "net_8bp": (_record(FWD, [-500.0, 100.0, 100.0, 100.0]), good),
             "net_16bp": (good, _record(FWD, [100.0, -200.0, -100.0, 100.0])),
             "firm_rules": (_record(FWD, [500.0, -200.0, 900.0, 100.0], first_failure="2027-06-01"), None)}
    for gate, (b8, b16) in cases.items():
        res = hv2f.result(b8, b16 or b8, DAYS)
        failed = res["rules"][hv2f.THREE[1]]["failed_gates"]
        assert failed == [gate] and res["verdict"] == "FAILED", (gate, failed)


def test_the_last_session_must_be_final_with_bitcoin_s_and_tlt_s_own_bars():
    short = _record(FWD[:3], [500.0, -200.0, 900.0])
    assert hv2f.result(short, short, DAYS)["rules"][hv2f.THREE[-1]]["failed_gates"] == ["complete"]
    waiting = _record(FWD, [500.0, -200.0, 900.0, 100.0], waiting=("2027-12-01",))
    assert hv2f.result(waiting, waiting, DAYS)["verdict"] == "FAILED"


def test_nothing_is_judged_before_the_last_session_is_final():
    with pytest.raises(SystemExit, match="before 2027-12-02"):
        hv2f.main(["judge", "nowhere", "nowhere", "nowhere"], now=datetime(2027, 12, 1, 23, 59, tzinfo=timezone.utc))


def test_nothing_is_registered_once_the_first_forward_session_is_over():
    with pytest.raises(SystemExit, match="too late"):
        hv2f.main(["preregister"], now=datetime(2026, 12, 1, 0, 1, tzinfo=timezone.utc))


def test_the_registered_design_is_the_code_and_the_spec_in_the_repository():
    trials = [json.loads(line) for line in (ROOT / "research" / "registry.jsonl").read_text().splitlines()
              if '"HV2-F"' in line]
    reg = [t for t in trials if t.get("id") == "HV2-F"]
    assert reg, "HV2-F is not registered"
    frozen = json.loads(hv2f.SPEC.read_text())
    assert frozen["sha256"] == hv2f.spec_sha(hv2f.spec()) and frozen["code_sha256"] == hv2f.code_hash()
    assert frozen["sha256"] in (ROOT / hv2f.DOC).read_text()
    assert frozen["sha256"] in json.dumps(reg) and frozen["code_sha256"] in json.dumps(reg)
