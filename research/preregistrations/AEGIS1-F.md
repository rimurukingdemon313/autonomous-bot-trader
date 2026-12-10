# AEGIS1-F: the owner's SOVEREIGN-AEGIS followed forward, judged once (preregistration)

**Written, frozen and registered on 2026-12-10, before the first of its sessions begins.** It is judged once, on or
after 2027-12-02.

| | |
|---|---|
| Frozen spec | `research/specs/AEGIS1-F.json` |
| Spec sha256 | `678af22f09252b8badb15c41c50cd92721ef358d7e56404bef6e1478ac138c52` |
| Code | `scripts/aegis1f.py`, the record's own code (`scripts/aegis_book.py` 1.0.0, with the panel and loader of `scripts/hydra_v2_book.py`), the red team's `sovereign_redteam.py`, `sovereign_everything.py`, `sovereign_data.py`, `sovereign_v2_redteam.py`, `sovereign_v2_book.py`, the fetchers `hydra_v2_data.py` and `trinity_data.py`, and the package as received (`research/external/aegis/strategies/sovereign_aegis.py`). Their joint sha256 is `102ea9e1485f04d7fdc9c4bffcdb14d74ce41eb7d3138437683cbd5b26e99fda`. Every command refuses to run if any of them or the spec changes |
| Run | Nothing runs now. On or after 2027-12-02, fetch the daily bars with `scripts/sovereign_data.py` and `scripts/hydra_v2_data.py` on GitHub's runner, as the record's workflow does, then `judge` once. Both checks refuse earlier data or an earlier day |
| Tests charged | 2, one for each mode |
| Threshold | No t gate (below) |

## Why this question

- **The rule was written after its author had seen every year it can be replayed on.** Its audit
  (`research/results/AEGIS-truth.md`) can find it false, never true.
- **The owner asked on 2026-12-10 for it to join the paper record.** By the rule that judged the owner's rules of
  2026-12-08, neither mode would have been carried: both fall short of HYDRA-V2's Sharpe ratio. Its safe mode, though,
  broke a firm's 5% daily rule on one day in 19 years against HYDRA-V2-SAFE's two, and lost a funded account less
  often. The record will show whether that holds on sessions nobody has seen.
- **Sessions that do not exist yet** are the only evidence nobody can have looked at. AEGIS1-F fixes now how they will
  be read, so that no later result can be chosen after the fact. It changes nothing in the bot.

## The sessions

| Role | Sessions |
|---|---|
| Judged | 2026-12-11 → 2027-11-30, every session of SPY's own data, both ends included |
| Warm-up only | the closes up to 2026-12-10 feed the first decisions; no return before 2026-12-11 is used |

The books are the record's own (`scripts/aegis_book.py`, unchanged). Each starts at $200,000 from the close of
2026-12-10, the session on which the rule arrived. The weights decided at a close earn the next session, and every unit
of weight traded is charged, the entry included. There is no shield, because AEGIS has none. Bitcoin itself stands in
IBIT's place, and TLT is the ETF's own bars. A session is booked once its UTC day is over and bitcoin and TLT have their
own bars for it.

## Gates (all required, for each mode)

| Gate | |
|---|---|
| complete | every session of SPY's own data from 2026-12-11 to 2027-11-30 is booked, the last one with bitcoin's and TLT's own bars |
| net, 8 bps | net profit over those sessions > 0 |
| net, 16 bps | net profit > 0 with the cost doubled |
| a firm's rules | no session breaks the 5% daily rule (of the day's starting equity) or the 10% total rule (of the starting balance) on the day's adverse extremes, at 8 bps |

A mode passes only if it passes every gate. The trial is PASSED if at least one mode passes, and the result names
which.

**No t gate.** One year cannot show significance. The check is whether each mode, unchanged, still earns after costs and
stays inside a firm's rules, on sessions nobody could have looked at. A pass is not proof of an edge.

**Reported, never gates:** a challenge from the first session (8% target, 5% daily and 10% total on the extremes),
holding SPY over the same sessions, each month's net, and the worst fall on the extremes.

## After the result

- **PASSED.** Reported as a forward pass of that mode, the first evidence for it on sessions nobody had seen. One year
  proves no edge. It changes nothing in the bot, and any demo or challenge stays the owner's decision.
- **FAILED.** Reported as it is. The mode leaves the owner's list unless they decide otherwise.

## Known before freezing

- Bitcoin may be sold short in a confirmed fall, oil and TLT in any downtrend, and the weights can add up to more than
  the equity (up to 1.65 times in SAFE, 1.93 in PRO, over 2008-2026).
- The record is recomputed whole on every run. A change to its code after today voids this test: the judge refuses to
  run, and the test says so (`tests/unit/test_aegis1f.py`).
- One judge, once. The record is public on the branch `aegis-book-data` as it grows. Reading it does not change the
  gates, which cannot be moved.
