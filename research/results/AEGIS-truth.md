# SOVEREIGN-AEGIS: the 19-year audit, beside HYDRA-V2

**DESCRIPTIVE, RESEARCH ONLY.** These are read data, years AEGIS's design has seen: they can find the rule false,
never true. The rule is the owner's handoff of 2026-12-10, as received (`research/external/aegis/`). Source:
`scripts/aegis_truth.py` → `research/results/AEGIS-truth.json`, on the daily bars fetched by `hydra-v2-data` on
2026-12-10 at 09:13 UTC. HYDRA-V2, the rule it is built on, and HYDRA-V3 are recomputed on the same bars and days.

## What it found

- **AEGIS-SAFE trades some profit for survival.**
  - It makes less than HYDRA-V2-SAFE: $1.53M against $2.00M over 19 years, at a Sharpe ratio of 1.08 against 1.14.
  - It breaks a firm's 5% daily rule on the extremes on one day in 19 years, against two. The flash crash of
    2010-05-06 no longer breaks it; 2018-02-05 still does.
  - A funded $100,000 account is lost within 36 months in 25% of starts, against 40%, if no profit is withdrawn until
    it holds a 10% cushion.
  - It passes FTMO's two steps more often (79% against 75%), but more slowly (224 sessions against 206).
- **AEGIS-PRO is worse than HYDRA-V2-PRO on nearly every read.** It has five days past 5% against four, clean years
  in 4 of 7 against 6, a lower Sharpe ratio and lower payouts.
- **By the rule that judged the owner's rules of 2026-12-08, neither mode would have been carried.** Both fall short
  of HYDRA-V2's Sharpe ratio, and PRO also of its clean years. **Both modes join the paper record on the owner's
  word** of 2026-12-10, sealed in AEGIS1-F (`research/preregistrations/AEGIS1-F.md`).

## One account, 2008-01-02 to 2026-11-27 ($200,000, bitcoin itself from 2014, TLT)

| Setting | Net, 8 bps | 16 bps | 24 bps | Sharpe | Worst fall (extremes) | Days past 5% (extremes) | Clean years 2020-2026 |
|---|---|---|---|---|---|---|---|
| SOVEREIGN-AEGIS-SAFE | +$1,532,507 | +$944,076 | +$555,458 | 1.084 | -18.4% | 2018-02-05 | 7 of 7 |
| HYDRA-V2-SAFE | +$1,996,925 | +$1,309,537 | +$837,174 | 1.135 | -16.9% | 2010-05-06, 2018-02-05 | 7 of 7 |
| HYDRA-V3-SAFE | +$1,703,201 | +$1,107,970 | +$698,857 | 1.120 | -16.9% | 2010-05-06, 2018-02-05 | 7 of 7 |
| SOVEREIGN-AEGIS-PRO | +$2,335,034 | +$1,352,634 | +$750,868 | 1.081 | -21.9% | 2018-02-05, 2020-06-11, 2020-09-03, 2022-03-09, 2024-08-05 | 4 of 7 |
| HYDRA-V2-PRO | +$3,028,406 | +$1,895,597 | +$1,160,191 | 1.132 | -20.3% | 2008-12-31, 2010-05-06, 2018-02-05, 2022-03-09 | 6 of 7 |
| HYDRA-V3-PRO | +$2,526,198 | +$1,569,467 | +$948,418 | 1.114 | -20.4% | 2010-05-06, 2018-02-05, 2022-03-09 | 6 of 7 |

The bases match their own audits to the dollar. Other reads for AEGIS:
- A day's delay keeps 96% (SAFE) and 95% (PRO) of the profit.
- The placebo (the same sizes with random signs) beats neither mode (p = 0.001).
- The deflated Sharpe ratio is 0.983 and 0.982 against 100 trials.
- Without bitcoin, it keeps $602,147 and $820,034; without TLT, $1,510,998 and $2,319,991.
- Always long at the same sizes makes $1,056,549 and $1,557,959.
- It holds some short on 82% of days, and its weights reach 1.65 and 1.93 times the equity.

## What the owner's plan needs

These reads run from every start since 2008. The firm's two rules are counted on the day's extremes. A funded account
pays out 80% of the profit above its cushion at each month end and is set back to that level; it is lost at the first
breach.

| Setting | Challenge, 8% (every 21st start) | FTMO two steps: passed | median sessions | Funded, 10% cushion: lost in 12 / 36 months | paid a month | No cushion: lost in 12 / 36 months | paid a month |
|---|---|---|---|---|---|---|---|
| SOVEREIGN-AEGIS-SAFE | 88% | 79% | 224 | 10% / 25% | $683 | 12% / 45% | $784 |
| HYDRA-V2-SAFE | 85% | 75% | 206 | 16% / 40% | $724 | 19% / 68% | $775 |
| HYDRA-V3-SAFE | 84% | 74% | 208 | 15% / 39% | $695 | 16% / 52% | $804 |
| SOVEREIGN-AEGIS-PRO | 83% | 73% | 190 | 31% / 57% | $552 | 39% / 74% | $647 |
| HYDRA-V2-PRO | 83% | 74% | 172 | 29% / 60% | $799 | 41% / 86% | $580 |
| HYDRA-V3-PRO | 83% | 73% | 173 | 24% / 60% | $771 | 34% / 86% | $566 |

## The handoff's own table, as it was made (2008-01-02 to 2026-12-09)

Unlike the handoffs of 2026-12-08, **this one's figures are mostly reproduced**. On the same window, the code gives:

| Setting | Net, 8 bps (printed / replay) | Sharpe, halves (printed / replay) | Days past 5% | Clean years, 19 (7) | Without bitcoin | Last two weeks on $100,000 |
|---|---|---|---|---|---|---|
| SOVEREIGN-AEGIS-SAFE | +$1,537,832 / +$1,551,318 | 0.88, 1.25 / 0.88, 1.26 | 1 / 1 | 18 (7) / 18 (7) | +$663,742 / +$598,459 | +$801 / +$801 |
| SOVEREIGN-AEGIS-PRO | +$2,346,245 / +$2,370,230 | 0.89, 1.24 / 0.89, 1.25 | 5 / 5 | 16 (5) / 15 (4) | +$919,501 / +$814,199 | +$1,033 / +$1,033 |
| HYDRA-V2-SAFE | +$1,988,800 / +$1,985,296 | 1.14 / 0.86, 1.36 | 2 / 2 | 18 (7) / 17 (7) | +$837,648 / +$804,100 | -$912 / -$774 |
| HYDRA-V2-PRO | +$3,012,634 / +$3,007,251 | 1.13 / 0.87, 1.35 | 4 / 4 | 14 (6) / 15 (6) | +$1,113,317 / +$1,070,654 | -$1,131 / -$960 |

Its weights at the close of 2026-12-09 also match the handoff's: bitcoin -0.0823 (the crisis short), TLT +0.1515, the
Russell 2000 +0.0179, oil -0.1656. Three things are not reproduced:
- its "monthly challenge" column, whose definition the handoff does not give;
- its HYDRA-V3, which is a different rule from this repository's (a 0.75% per-market cap, not a third of the 3-sigma
  budget);
- its claim of "two upgrades only" (`research/external/aegis/README.md` lists the five changes).

The split-half Sharpe ratios it cites as out-of-sample evidence are not that: both halves were seen when the rule was
written.
