# RADAR-1: the verdict

**FAILED, as registered.** This is the single look, at day 60 (2026-12-06 20:00 UTC). The look file is
`RADAR-1-look1.json` on `radar-data`, the preregistration is `research/preregistrations/RADAR-1.md`, and the code
sha256 `d6690e181dbcd6a5e131a88b9b2b7912807429f8b6ea57a1e2dd1551e6112763` is unchanged since registration. Label:
**NO ROBUST EDGE FOUND**. It was paper only: no order was ever sent.

| Gate | Threshold | At the look | |
|---|---|---|---|
| Annualised excess over cash on the capital deployed | ≥ 10%/yr | -97.66%/yr | fail |
| t-statistic of the book's daily excess | ≥ 2.0 | -5.18 | fail |
| Excess on deployed capital, costs × 1.5 | > 0 | -172.33%/yr | fail |
| Book excess without the best coin (INIT) | > 0 | -4.70% | fail |
| Max drawdown (hourly marks, total capital) | ≤ 10% | 4.53% | pass |
| Hourly runs present | ≥ 90% | 99.51% | pass |

379 positions had closed (30 were needed), so there is no extension. Over 60.0 days the book lost 4.10% of its total
capital, 4.28% after cash, at 26.7% utilisation.

**Why it failed.** The gaps were real, but too brief to pay for crossing them. Summed over the 379 closed positions
(in basis points of one leg's notional), funding earned +5,695, the legs' prices -846 and costs -13,042, for a net of
-8,193. The median position was held 3 hours (the mean was 10), and earned 2.8 bp of funding against 34.0 bp of costs.
The spread that met the entry rule had reversed (201) or decayed (103) by the exit, or a leg had moved 25% (75).

**How the look was recorded.** At 2026-12-06 20:00 UTC, its first run past the look date, the runner computed this
look. It then crashed while saving it: `json.dumps` raised `TypeError`, because the run_coverage gate is a numpy
bool. Every later hour failed the same way. So the runner wrote no look file, its REPORT.md stopped at 19:00, and the
paper audit flagged the stale report from 2026-12-07 00:23 UTC.

The registered code was not touched, because the hash above freezes it. The look was recomputed with that code
unchanged: `radar_run.load_state`, `core.performance` (with rf 0.03875, as `radar.yml` passes it) and
`core.forward_verdict`. The input was the ledger the runner committed at that very run (`radar-data` 1649077, run
1434, marks to 20:00 UTC). Only the encoding differs: each gate is written as a JSON boolean. The file went to
`radar-data` as `RADAR-1-look1.json` (e5e4a09), with a `recovered` field saying all this, and
`python scripts/radar_judge.py verdict` then recorded it. With the file in place, the runner reads the look back each
hour instead of computing it again.

**What follows.** There is no second stage: the real-fills stage needs PROMISING first, and a second RADAR-1 is
forbidden. The radar keeps running on its own as a paper desk, and its ledger is never reset.
