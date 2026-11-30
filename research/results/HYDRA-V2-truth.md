# HYDRA-V2 through the truth audit · DESCRIPTIVE, RESEARCH ONLY

`scripts/hydra_v2_truth.py` → `HYDRA-V2-truth.json`, at 8 bps unless stated.
- **The data.** The seven markets are the same files as `SOV3-truth.md`'s, and TLT's own adjusted bars were fetched
  on 2026-11-30 on GitHub's runner through the frozen fetcher (branch `hydra-v2-data`). The run covers 2008-01-02
  to 2026-11-27, with bitcoin itself from 2014-09-17.
- **The rule.** HYDRA-V2's code has no shield, and it runs as given.
- **The comparison.** HYDRA-3-STRICT's figures are quoted from `SOV3-truth.json` and `HYDRA-yearly.json`, on the
  same days.

**In-sample by construction.** HYDRA-V2 was designed after its author read `SOV3-truth.md`, and it removes the short
side that lost money in this very sample. These numbers can find it false; they cannot find it true. The deflated
Sharpe ratio counts the versions tried, not the fact that this one was rewritten after reading these results, so it
overstates.

## What it found

1. **Removing the losing shorts did what the sample says it would.** The short side turns from -0.11 points to
   +0.26, almost all of it short oil. The worst fall drops from 30% to 17% (safe), and the days breaking 5% drop
   from 7 to 2. The challenge pass rate rises from 72% to 85%. The 2020-2026 years are all clean (safe) or 6 of 7
   (pro), against 4 of 7.
2. **TLT adds nothing.** Without it the Sharpe ratio is 1.20 against 1.14 (safe), and the profit is within 5%. The
   gain comes from going to cash, not from the bonds.
3. **Bitcoin is still the largest single source**, at +0.81 points (safe). Without it the profit is +$809k, at a
   Sharpe ratio of 0.85.
4. **It now beats being always long at its own sizes**, +$2.00M against +$1.14M, because it holds cash in
   downtrends instead of shorts.
5. **Costs and delay.** It keeps 66% of its profit at 16 bps, 42% at 24 bps, and 99% one session late.
6. **Its weights for the next session are almost all cash.** It holds oil short and a little TLT long; equities,
   metals and bitcoin are in downtrends and stand at zero.

## What it means

On the years it was designed on, it is the best of everything tested here. That is what a rule rewritten after
reading its own audit should look like, and it is not evidence. Its test can only be forward.

## The tables

| | HYDRA-V2-SAFE | HYDRA-V2-PRO | HYDRA-3-STRICT (reference) |
|---|---|---|---|
| Net profit, one account 2008-2026, 8 bps | +$1,996,927 | +$3,028,408 | +$1,406,296 |
| At 16 / 24 bps | +$1,309,538 / +$837,175 | +$1,895,598 / +$1,160,192 | +$858,616 / +$497,632 |
| Sharpe ratio | 1.14 | 1.13 | 0.81 |
| Deflated Sharpe, 15 / 100 trials | 0.999 / 0.991 | 0.999 / 0.990 | 0.964 / 0.833 (13 / 100) |
| Worst fall at the extremes | -16.9% | -20.3% | -29.9% |
| Days breaking 5% at the extremes | 2 | 4 | 7 |
| One session late (kept) | +$1,979,158 (99%) | +$2,993,319 (99%) | +$1,324,585 (94%) |
| Without bitcoin | +$809,444 (Sharpe 0.85) | +$1,079,036 (Sharpe 0.84) | +$506,576 |
| Without TLT | +$1,905,564 (Sharpe 1.20) | +$2,901,430 (Sharpe 1.19) | no TLT |
| Always long at its own sizes | +$1,136,568 (Sharpe 0.93) | +$1,591,328 (Sharpe 0.93) | +$1,723,825 (Sharpe 0.80) |
| Random directions beating it (of 1,000) | 0 | 0 | 0 |
| Long side / short side (points) | +2.65 / +0.26 | +3.09 / +0.30 | +2.83 / -0.11 |
| Challenges from every 21st session: pass / fail / open | 191 / 27 / 8 of 226 | 187 / 31 / 8 of 226 | 163 / 63 / 0 of 226 |
| Best 10 days' share of the profit | 12% | 12% | 17% |

| Year (fresh $200,000) | HYDRA-V2-SAFE | HYDRA-V2-PRO | HYDRA-3-STRICT |
|---|---|---|---|
| 2020 | +$128,214 | +$158,892 | +$122,203 |
| 2021 | +$59,485 | +$70,559 | +$66,717 |
| 2022 | -$2,632 | -$3,725 (breaks: 2022-03-09) | -$26,603 |
| 2023 | +$30,765 | +$37,365 | +$6,762 |
| 2024 | +$7,138 | +$5,233 | +$2,890 |
| 2025 | +$10,482 | +$11,590 | +$20,996 |
| 2026 | +$26,291 | +$31,473 | +$52,225 |
| **Sum, 8 bps** | **+$259,743** | **+$311,388** | +$245,189 |
| Sum, 16 bps | +$225,499 | +$270,814 | +$207,677 |
| 2022-2025, 8 bps | +$45,753 | +$50,463 | +$4,044 |
| **Years clean on the closes and the extremes** | **7 of 7** | **6 of 7** | 4 of 7 |

- **HYDRA-V2-PRO** for the session after 2026-11-27: TLT +0.0442, USOIL -0.1786; everything else in cash.
- **HYDRA-V2-SAFE** for the session after 2026-11-27: TLT +0.0360, USOIL -0.1426; everything else in cash.
