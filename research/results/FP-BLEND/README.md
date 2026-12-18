# The FundingPips blend on history (measured, not validated)

The owner's FundingPips 2-Step Standard family (2026-12-17, relayed by the VPS session), as the demo executor
trades it from 1.8.0 (`live/README.md`, `AEGIS_HYDRA_BLEND` with the `fp_*` profiles): half AEGIS_SAFE's and half
HYDRA_V2_SAFE's weights on QQQ, SPY, GLD, SLV, USO and bitcoin (TLT and IWM zero); 3.00x in phase 1 with PLock
to 1.50x from +6%, 2.50x in phase 2 with PLock to 1.30x from +3.5%; the volatility ceiling (multiplier x 20-day
pvol at most 1.45% a day); the guard 0.75x / 0.55x / 0.35x at -3.2% / -5.2% / -7.2%; stops at -4.3% a day and
-9.4% in total; the target lock at +8.2% and +5.2%. From 1.9.0 also the owner's balanced pair (2026-12-18), meant
for a paid challenge: `fp_phase1_balanced` 1.80x with PLock to 1.50x from +6%, `fp_phase2_balanced` 1.30x with PLock
to 1.00x from +3.5%, everything else as in its phase's profile. Its two PLock sizes (the owner asked for sizes below
the bases) were set in the executor before this replay was run, not chosen from it.

**In-sample.** AEGIS and HYDRA-V2 were both designed after their authors had seen 2008-2026, so every rate here is
likely better than what a new period would give. This measures how the profile's rules behave on the past; it
proves nothing about the future.

## How

- `series.py`: the blend's daily book from the repository's own strategy code (`aegis_book.PKG`,
  `hydra_v2_book.PKG`) on the fetched daily bars to 2026-12-09: decided at close t-1, held from close t to close
  t+1 (one session late, as the executor trades); 8 bp of turnover; each day's worst point from the day's high or
  low on each market's side; the ex-ante pvol the executor computes (the held weights on the last 20 completed
  close-to-close returns).
- `sim.py`: every trading day from 2008 is a challenge start (paths overlap, so they are not independent). Each day
  k = min(multiplier or the PLock one, 1.45% / pvol) x guard(equity). A day whose worst point is 5% of the initial
  balance or more below the day's starting equity, or 10% below the initial balance, counts as a **firm breach**,
  even though the bot's -4.3% stop, checked every 15 minutes, would catch a slow fall first; a gap or a fast move
  goes through it, and daily bars cannot tell the two apart. A day past -4.3% but not -5% is counted as stopped at
  -4.3% less 0.15%. PLock and the target are checked on closes only. ETF closes stand in for the CFDs; swap is not
  counted.

## Phase 1 (+8%)

| multiplier | 2008-2019 passed | firm breach | own -9.4% stop | median sessions to pass | 2020-2026 passed | firm breach | own stop | median sessions |
|---|---|---|---|---|---|---|---|---|
| **3.00x (fp_phase1)** | 65.1% | 26.9% | 8.0% | 37 | 53.5% | 38.2% | 8.2% | 25 |
| 2.50x | 67.3% | 23.9% | 8.7% | 43 | 56.8% | 32.4% | 10.8% | 29 |
| 2.00x | 75.3% | 15.6% | 9.1% | 56 | 62.8% | 28.4% | 8.8% | 39 |
| **1.80x (fp_phase1_balanced)** | 76.9% | 15.1% | 8.0% | 66 | 70.9% | 18.1% | 11.0% | 44 |
| 1.80x without PLock | 75.0% | 16.7% | 8.3% | 62 | 68.6% | 20.5% | 11.0% | 42 |
| 1.60x | 81.8% | 10.7% | 7.6% | 86 | 74.5% | 15.5% | 10.0% | 49 |
| 1.00x (no PLock) | 98.4% | 0.0% | 1.6% | 184 | 96.1% | 1.6% | 2.3% | 106 |

All with the same PLock (1.50x from +6%), ceiling, guard and stops, except the 1.00x row and the one marked
without PLock. Rates are over the
starts that finished; in 2020-2026 a few dozen starts were still running when the data ended.

## Phase 2 (+5%)

| multiplier | 2008-2019 passed | firm breach | own stop | median sessions | 2020-2026 passed | firm breach | own stop | median sessions |
|---|---|---|---|---|---|---|---|---|
| **2.50x (fp_phase2)** | 78.2% | 14.2% | 7.6% | 30 | 70.7% | 20.3% | 9.0% | 20 |
| **1.30x (fp_phase2_balanced, PLock to 1.00x from +3.5%)** | 92.8% | 1.5% | 5.7% | 73 | 92.5% | 2.1% | 5.3% | 45 |
| 1.30x without PLock | 90.5% | 3.2% | 6.2% | 61 | 90.9% | 3.4% | 5.7% | 42 |

Both phases at the owner's numbers, multiplying the two rates as if independent: about 51% (2008-2019) and 38%
(2020-2026), against about 74% and 68% for 1.60x then 1.30x.

The balanced pair, the same way: both phases passed in about 71% (2008-2019) and 66% (2020-2026); a firm breach in
one of the two phases in about 16% and 20%; the bot's own -9.4% stop in the rest (about 12% and 15%). The median
sessions to pass are 66 + 73 (about 6.6 months of trading days) and 44 + 45 (about 4.2 months); the sum of two medians
is only a rough guide to the whole. PLock's part in it: without PLock, 1.80x passed phase 1 in 75.0% and 68.6% with
more breaches (16.7% and 20.5%), a few sessions sooner; 1.30x passed phase 2 in 90.5% and 90.9%.

## Bad days

Days per year whose worst point went past the firm's 5%, at the start of a challenge (equity at the initial
balance), with the ceiling applied:

| multiplier | 2008-2019 | 2020-2026 | worst single day |
|---|---|---|---|
| 1.00x | 0 | 0 | -4.4% / -4.7% |
| 1.30x | 0.25 | 0.29 | -5.8% / -6.1% |
| 1.80x (mean after the ceiling: 1.78x / 1.77x) | 0.58 | 1.16 | -8.0% / -8.4% |
| 2.00x | 0.75 | 2.2 | -8.5% / -8.8% |
| 3.00x (mean after the ceiling: 2.62x / 2.48x) | 2.5 | 5.9 | -11.6% / -8.8% |

The ceiling lowers the size after volatility has risen, not before: a shock out of a calm month meets the full
3.00x.

`sim.json` holds every figure above; `series.out` the 1x book's own summary.
