# SOV3-F: the owner's three best new rules followed forward, judged once (preregistration)

**Written, frozen and registered on 2026-11-30, before the first of its sessions closes.** It is judged once, on or
after 2027-12-02.

| | |
|---|---|
| Frozen spec | `research/specs/SOV3-F.json` |
| Spec sha256 | `9914c176445f0643f1cc2e306fd6a938a7fd38138f4f73f69d279d0fdfadca0c` |
| Code | `scripts/sov3f.py`, with the forward record's own code (`scripts/sovereign_v2_book.py` 1.1.0 and the red team's `sovereign_redteam.py`, `sovereign_everything.py`, `sovereign_data.py`, `sovereign_v2_redteam.py`) and the two packages as received (`research/external/sovereign/v2/sovereign_top3_suite.py`, `research/external/hydra/hydra_3_engine.py`). Their joint sha256 is `fc090e7762bbb319499bc7bad0a3330ebfa5563955a6f217b01d2713cd730e85`. Every command refuses to run if any of them or the spec changes |
| Run | Nothing runs now. On or after 2027-12-02, fetch the daily bars with `scripts/sovereign_data.py` on GitHub's runner, as the record's workflow does, then `judge` once. Both checks refuse earlier data or an earlier day |
| Tests charged | 3, one for each rule |
| Threshold | No t gate (below) |

## Why this question

- **Every year these rules have been replayed on existed when they were designed.** The second edition's figures
  were chosen on 2008-2026, and HYDRA was designed after its author saw this repository's 2020-2026 audit. No
  backtest here can judge them.
- **No sealed set fits them.** The fx-majors holdout has no market they trade. The multi-asset ETF holdout from 2021
  was read by the SOVEREIGN red teams. The equity-index holdout belongs to RC-EQ, and these rules have not earned
  it: none reaches t 2 over nineteen years of daily bars.
- **Sessions that do not exist yet** are the only evidence nobody can have looked at. SOV3-F fixes now how they will
  be read, so that no later result can be chosen after the fact. It changes nothing in the bot.

## The three, and how they were chosen

Chosen by a rule fixed before any new test: one setting per distinct rule among the eight of the forward record.
They are ranked by the years clean on a firm's rules, on both the closes and the day's extremes, in
`research/results/HYDRA-yearly.json` (2020-2026, 8 bps), with ties broken by the seven years' net at 16 bps.

| Rule (setting) | Clean years | Net 2020-2026, 16 bps |
|---|---|---|
| HYDRA-3-STRICT (as given, no shield) | 4 of 7 | +$207,677 |
| SOVEREIGN-TITAN-MAX (eval) | 2 of 7 | +$158,815 |
| TITAN-ULTRA (eval) | 2 of 7 | +$147,180 |
| *left out:* SEC-TSMOM-4 (its best setting, funded) | 2 of 7 | +$128,579 |

## The sessions

| Role | Sessions |
|---|---|
| Judged | 2026-11-30 → 2027-11-30, every session of SPY's own data, both ends included |
| Warm-up only | the closes up to 2026-11-27 feed the first decisions; no return before 2026-11-30 is used |

The books are the forward record's own (`scripts/sovereign_v2_book.py`, unchanged). Each starts at $200,000 from the
close of 2026-11-27. The weights decided at a close earn the next session, and every unit of weight traded is
charged (the entry included). Each package keeps its own shield (HYDRA has none), and bitcoin itself stands in IBIT's
place. A session is booked once its UTC day is over.

## Gates (all required, for each rule)

| Gate | |
|---|---|
| complete | every session of SPY's own data from 2026-11-30 to 2027-11-30 is booked, the last one with bitcoin's own bar |
| net, 8 bps | net profit over those sessions > 0 |
| net, 16 bps | net profit > 0 with the cost doubled |
| a firm's rules | no session breaks the 5% daily rule (of the day's starting equity) or the 10% total rule (of the starting balance) on the day's adverse extremes, at 8 bps |

A rule passes only if it passes every gate. The trial is PASSED if at least one rule passes, and the result names
which.

**No t gate.** One year cannot show significance. The check is whether each rule, unchanged, still earns after costs
and stays inside a firm's rules, on sessions nobody could have looked at. A pass is not proof of an edge.

**Reported, never gates:** a challenge from the first session (8% target, 5% daily and 10% total on the extremes),
holding SPY over the same sessions, each month's net, and the worst fall on the extremes.

## After the result

- **PASSED.** Reported as a forward pass of that rule, the first evidence for it on sessions nobody had seen. One
  year proves no edge. It changes nothing in the bot, and any demo or challenge stays the owner's decision.
- **FAILED.** Reported as it is. The rule leaves the owner's list unless they decide otherwise.

## Known before freezing

- The three sell short, bitcoin included, and their weights can add up to more than the equity. Their weights for
  2026-11-30 are all short.
- The forward record is recomputed whole on every run. A change to its code after today voids this test: the judge
  refuses to run, and the test says so (`tests/unit/test_sov3f.py`).
- One judge, once. The record is public on the branch `sovereign-v2-book-data` as it grows. Reading it does not
  change the gates, which cannot be moved.
