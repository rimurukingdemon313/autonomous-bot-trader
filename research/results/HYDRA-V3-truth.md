# HYDRA-V3 through the truth audit · DESCRIPTIVE, RESEARCH ONLY

HYDRA-V3 is HYDRA-V2 with one change, decided and committed (08825d5) before this audit was run: no market may take
more than a third of the daily 3-sigma budget. `scripts/hydra_v3_truth.py` → `HYDRA-V3-truth.json` runs it on the
same days and bars as `HYDRA-V2-truth.md`, so every difference below is the cap's alone. The years were seen in
HYDRA-V2's design: this audit can find the change harmful, never prove it useful.

## What it found

- **The cap costs profit and buys no safety.** It takes 15% (safe) and 17% (pro) off the profit of one account from
  2008, and the Sharpe ratio dips (1.12 against 1.14, 1.11 against 1.13). Everything the cap was meant to improve is
  unchanged: the worst fall (16.9% and 20.4%), the clean years (7 and 6 of 7) and the challenge pass rate (84% and
  83%). The pro mode breaks 5% on 3 days instead of 4.
- **It cuts oil above all.** It binds on 490 days for oil, 171 to 180 for bitcoin and 105 for the Nasdaq. Oil is also
  where it costs most: over these years HYDRA-V2's oil positions, long and short, were among its best.
- **Its weights for the next session are HYDRA-V2's.** At today's volatility the cap does not bind.

## The decision

HYDRA-V3 is **not carried forward**: no paper record and no forward test. A forward slot for a variant this close to
HYDRA-V2, which its own audit finds no better, would only add one more chance of a lucky pass. HYDRA-V2 and every
other record keep running, untouched. The negative result stays here, with its code and its tests.

## The tables

| | V3-SAFE | V2-SAFE | V3-PRO | V2-PRO |
|---|---|---|---|---|
| Net profit, one account 2008-2026, 8 bps | +$1,703,201 | +$1,996,927 | +$2,526,199 | +$3,028,408 |
| At 16 bps | +$1,107,970 | +$1,309,538 | +$1,569,467 | +$1,895,598 |
| Sharpe ratio | 1.12 | 1.14 | 1.11 | 1.13 |
| Worst fall at the extremes | -16.9% | -16.9% | -20.4% | -20.3% |
| Days breaking 5% at the extremes | 2 | 2 | 3 | 4 |
| Challenges: pass / fail / open (of 226) | 190 / 27 / 9 | 191 / 27 / 8 | 187 / 31 / 8 | 187 / 31 / 8 |
| 2020-2026, fresh account each year: sum | +$239,901 | +$259,743 | +$286,454 | +$311,388 |
| Years clean on the closes and the extremes | 7 of 7 | 7 of 7 | 6 of 7 | 6 of 7 |

| Year | V3-SAFE | V2-SAFE | V3-PRO | V2-PRO |
|---|---|---|---|---|
| 2020 | +$113,373 | +$128,214 | +$139,714 | +$158,892 |
| 2021 | +$58,471 | +$59,485 | +$69,681 | +$70,559 |
| 2022 | -$1,524 | -$2,632 | -$2,271 | -$3,725 |
| 2023 | +$30,766 | +$30,765 | +$37,370 | +$37,365 |
| 2024 | +$7,033 | +$7,138 | +$5,132 | +$5,233 |
| 2025 | +$10,536 | +$10,482 | +$11,588 | +$11,590 |
| 2026 | +$21,247 | +$26,291 | +$25,242 | +$31,473 |
