"""AEGIS1-F: the owner's SOVEREIGN-AEGIS followed forward on its own paper record, both modes as given, judged once
(research/preregistrations/AEGIS1-F.md).

SOVEREIGN-AEGIS (research/external/aegis/) arrived on 2026-12-10, written after its author had seen every year it has
been replayed on (research/results/AEGIS-truth.md). The owner asked that day for it to join the paper record. AEGIS1-F
fixes now how it will be read on sessions that have not happened yet, 2026-12-11 to 2027-11-30, as its record
(scripts/aegis_book.py) books them. Nothing here trades, sizes or changes the bot.

    python scripts/aegis1f.py spec          # freeze the design (reads no data)
    python scripts/aegis1f.py preregister   # register AEGIS1-F in research/registry.jsonl, before 2026-12-11 begins
    python scripts/aegis1f.py judge <history_dir> <history_extra_dir> <history_tlt_dir>
        # once, on or after 2027-12-02, on data fetched on or after that day (scripts/sovereign_data.py and
        # scripts/hydra_v2_data.py, on GitHub's runner, as the record's workflow fetches them)

Each command refuses to run if this code, the record's code, the package or the spec changed since registration.
"""

from __future__ import annotations

import hashlib
import json
import sys
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from aitrader.research.registry import Holdout, Registry, Trial, Use, Verdict  # noqa: E402
from scripts import aegis_book as ab  # noqa: E402
from scripts import hydra_v2_book as hb  # noqa: E402
from scripts import sovereign_redteam as rt  # noqa: E402
from scripts import sovereign_v2_redteam as v2rt  # noqa: E402

R = ROOT / "research"
PID = "AEGIS1-F"
DOC = "research/preregistrations/AEGIS1-F.md"
SPEC = R / "specs" / "AEGIS1-F.json"
OUT = R / "knowledge"
CODE = ("scripts/aegis1f.py", "scripts/aegis_book.py", "research/external/aegis/strategies/sovereign_aegis.py",
        "scripts/hydra_v2_book.py", "scripts/hydra_v2_data.py", "scripts/sovereign_v2_book.py",
        "scripts/sovereign_redteam.py", "scripts/sovereign_everything.py", "scripts/sovereign_data.py",
        "scripts/sovereign_v2_redteam.py", "scripts/trinity_data.py")
THREE = tuple(name for name, _ in ab.MODES)  # its two modes, as given
FORWARD = (date(2026, 12, 11), date(2027, 11, 30))  # the first and the last session judged, both included
BOOK_TODAY = "2027-12-01"  # the record books every final session before this UTC day: the last is 2027-11-30
JUDGE_FROM = date(2027, 12, 2)
UNIVERSE = "aegis-forward"
COSTS = (8.0, 16.0)
TESTS = 2  # one for each mode

GATES = {
    "complete": "every session of SPY's own data from 2026-12-11 to 2027-11-30 is booked, the last one with "
                "bitcoin's and TLT's own bars",
    "net_8bp": "net profit over those sessions > 0 at 8 bps",
    "net_16bp": "net profit over those sessions > 0 at 16 bps",
    "firm_rules": "no session breaks a firm's 5% daily rule or its 10% total rule on the day's adverse extremes, "
                  "at 8 bps",
}


def code_hash() -> str:
    h = hashlib.sha256()
    for p in CODE:
        h.update((ROOT / p).read_bytes())
    return h.hexdigest()


def spec_sha(s: dict) -> str:
    return hashlib.sha256(json.dumps(s, sort_keys=True).encode()).hexdigest()


def spec() -> dict:
    return {"program": PID, "of": list(THREE),
            "question": "does SOVEREIGN-AEGIS, unchanged, in each of its two modes, earn a positive net return at 8 "
                        "and at 16 bps without breaking a prop firm's 5% daily or 10% total rule on the day's adverse "
                        "extremes, over the sessions from 2026-12-11 to 2027-11-30, which did not exist when it was "
                        "designed?",
            "choice": "both modes of the owner's handoff of 2026-12-10, as given (research/external/aegis/), added to "
                      "the paper record on the owner's word that day; written after its author had seen every year "
                      "it has been replayed on (research/results/AEGIS-truth.md)",
            "record": f"scripts/aegis_book.py ({ab.VERSION}), unchanged: from the close of {ab.START}, $200,000 "
                      "each, the weights decided at a close earn the next session, a cost for each unit of weight "
                      "traded (the entry included), no shield (AEGIS has none), the seven SOVEREIGN markets with "
                      "bitcoin itself in IBIT's place and TLT, a session booked once its UTC day is over and bitcoin "
                      "and TLT have their own bars for it",
            "forward": [str(d) for d in FORWARD], "book_today": BOOK_TODAY, "judge_from": str(JUDGE_FROM),
            "costs_bp": list(COSTS), "gates": GATES, "tests": TESTS,
            "verdict": "a mode PASSES only if it passes every gate; the trial is PASSED if at least one mode "
                       "passes, and the result names which",
            "t": "no t gate: one year cannot show significance. The check is whether the rule, unchanged, still "
                 "earns after costs and stays inside a firm's rules on sessions nobody could have looked at",
            "reported_never_gates": ["a challenge from the first session: 8% target, 5% daily and 10% total on the "
                                     "extremes", "holding SPY over the same sessions", "each month's net",
                                     "the worst fall on the extremes"],
            "after": {"PASSED": "reported as a forward pass of that mode: the first evidence for it on sessions "
                                "nobody had seen. One year proves no edge; it changes nothing in the bot, and any "
                                "demo or challenge stays the owner's decision",
                      "FAILED": "reported as it is; the mode leaves the owner's list unless they decide otherwise"}}


def _dump(x) -> str:
    return json.dumps(x, indent=1, sort_keys=True, default=str) + "\n"


def _write(name: str, body: dict) -> dict:
    body = json.loads(json.dumps(body, sort_keys=True, default=str))
    body["sha256"] = hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{name}.json").write_text(_dump(body))
    return body


def _not_before(now: datetime, what: str) -> None:
    if now.date() < JUDGE_FROM:
        raise SystemExit(f"nothing is {what} before {JUDGE_FROM}: the forward sessions are not complete")


# ── the result ───────────────────────────────────────────────────────────

def books(hist: Path, hist_x: Path, hist_tlt: Path) -> tuple[dict, dict, list[str], dict]:
    """The record's own books, unchanged, at 8 bps and at 16 bps, and SPY's own sessions and closes."""
    raw, raw_x, tlt = hb.load(hist, hist_x, hist_tlt)
    b8 = ab.build(raw, raw_x, tlt, BOOK_TODAY)
    keep = ab.COST_BP
    try:
        ab.COST_BP = COSTS[1]
        b16 = ab.build(raw, raw_x, tlt, BOOK_TODAY)
    finally:
        ab.COST_BP = keep
    if (b8["cost_bp"], b16["cost_bp"]) != COSTS:
        raise SystemExit("the books were not built at the registered costs")
    spy = rt.panel({"SPY": raw["SPY"]}, ["SPY"], last="9999-12-31")
    return b8, b16, spy["days"], dict(zip(spy["days"], spy["c"]["SPY"]))


def result(b8: dict, b16: dict, spy_days: list[str], spy_close: dict | None = None) -> dict:
    want = [d for d in spy_days if str(FORWARD[0]) <= d <= str(FORWARD[1])]
    out = {}
    for k in THREE:
        r8, r16 = b8["rules"][k], b16["rules"][k]
        days = [r["day"] for r in r8["rows"]]
        ok = {"complete": bool(want) and days == want and b8["last"] == str(FORWARD[1]) and not b8["waiting"],
              "net_8bp": r8["net_since_start"] > 0,
              "net_16bp": r16["net_since_start"] > 0,
              "firm_rules": r8["firm"] is not None and r8["firm"]["first_failure"] is None}
        months: dict[str, float] = {}
        for r in r8["rows"]:  # each session's net is its close against its own start: they add up to the month's
            months[r["day"][:7]] = months.get(r["day"][:7], 0.0) + (r["equity"] - r["start"])
        out[k] = {"sessions": len(days), "net_8bp": r8["net_since_start"], "net_16bp": r16["net_since_start"],
                  "worst_fall_intraday": r8["worst_fall_intraday"], "firm": r8["firm"],
                  "challenge": v2rt.challenge({"rows": r8["rows"], "capital": b8["capital"]}, target=0.08,
                                              daily=0.05, total=0.10, extremes=True) if r8["rows"] else None,
                  "months": months, "gates": ok, "failed_gates": [g for g, v in ok.items() if not v],
                  "verdict": "PASSED" if all(ok.values()) else "FAILED"}
    spy = None
    if spy_close and b8["start"] in spy_close and str(FORWARD[1]) in spy_close:
        spy = spy_close[str(FORWARD[1])] / spy_close[b8["start"]] - 1.0
    passed = [k for k in THREE if out[k]["verdict"] == "PASSED"]
    return {"rules": out, "passed": passed, "holding_spy_return": spy, "verdict": "PASSED" if passed else "FAILED"}


# ── the commands ─────────────────────────────────────────────────────────

def _registry() -> Registry:
    return Registry.load(R / "registry.jsonl", Holdout.load(R / "holdout.json"))


def cmd_spec() -> None:
    reg = _registry()
    if any(t.id == PID for t in reg.trials):
        raise SystemExit(f"{PID} is registered; its spec is frozen")
    s = spec()
    SPEC.parent.mkdir(parents=True, exist_ok=True)
    SPEC.write_text(_dump({"spec": s, "sha256": spec_sha(s), "code_sha256": code_hash()}))
    print(spec_sha(s))


def cmd_preregister(now: datetime) -> None:
    if now.date() >= FORWARD[0]:
        raise SystemExit("too late: the first forward session has begun, so part of it could have been seen")
    reg = _registry()
    frozen = json.loads(SPEC.read_text())
    if spec_sha(spec()) != frozen["sha256"] or code_hash() != frozen["code_sha256"]:
        raise SystemExit("the spec or the code changed since `spec`")
    if frozen["sha256"] not in (ROOT / DOC).read_text():
        raise SystemExit(f"{DOC} must quote the spec sha256 {frozen['sha256']}")
    reg.register(Trial(id=PID, registered=now, title="AEGIS1-F: the owner's SOVEREIGN-AEGIS forward, both modes, "
                                                     "2026-12-11..2027-11-30",
                       hypothesis=spec()["question"],
                       uses=(Use(UNIVERSE, FORWARD[0], date(2027, 12, 1), "judge"),),
                       tests=TESTS, configurations=TESTS, preregistration=DOC,
                       design={"spec_sha256": frozen["sha256"], "code_sha256": frozen["code_sha256"],
                               "judge_from": str(JUDGE_FROM), "of": list(THREE)}))
    print("registered", PID)


def cmd_judge(now: datetime, hist: Path, hist_x: Path, hist_tlt: Path) -> None:
    _not_before(now, "judged")
    reg = _registry()
    trial = reg.get(PID)
    frozen = json.loads(SPEC.read_text())
    if trial.design.get("spec_sha256") != frozen["sha256"] or frozen["code_sha256"] != code_hash():
        raise SystemExit("the spec or the code differs from what was preregistered")
    if reg.verdict_of(PID) is not None:
        raise SystemExit(f"{PID} already has a verdict")
    manifests = {}
    for name, d in (("core", hist), ("extra", hist_x), ("tlt", hist_tlt)):
        m = json.loads((d / "manifest.json").read_text())
        if datetime.fromisoformat(m["retrieved"]).date() < JUDGE_FROM:
            raise SystemExit(f"the {name} data were fetched before the forward sessions were complete")
        manifests[name] = {"retrieved": m["retrieved"], "version": m.get("version")}
    b8, b16, spy_days, spy_close = books(hist, hist_x, hist_tlt)
    res = result(b8, b16, spy_days, spy_close)
    body = _write(PID, {"program": PID, **res, "forward": [str(d) for d in FORWARD], "book_version": b8["version"],
                        "spec_sha256": frozen["sha256"], "code_sha256": frozen["code_sha256"], "data": manifests})
    reg.record_verdict(Verdict(PID, now, body["verdict"], {"artifact": f"research/knowledge/{PID}.json",
                                                           "artifact_sha256": body["sha256"]}))
    print(body["verdict"], "passed:", res["passed"],
          {k: (round(r["net_8bp"], 2), r["failed_gates"]) for k, r in res["rules"].items()})


def main(argv: list[str], now: datetime | None = None) -> int:
    now = now or datetime.now(timezone.utc)
    cmd = argv[0] if argv else ""
    if cmd == "spec":
        cmd_spec()
    elif cmd == "preregister":
        cmd_preregister(now)
    elif cmd == "judge" and len(argv) == 4:
        cmd_judge(now, Path(argv[1]), Path(argv[2]), Path(argv[3]))
    elif cmd == "hash":
        print(code_hash())
    else:
        raise SystemExit(__doc__)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
