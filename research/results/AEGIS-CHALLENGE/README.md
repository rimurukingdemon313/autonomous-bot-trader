# AEGIS_SAFE through a two-step challenge: what a size overlay can and cannot do

2026-12-16. The owner asked for AEGIS_SAFE set up to be "the strongest, the safest and the fastest" way through a
two-step prop challenge (+8%, then +5%). Paper research on daily bars. **Not a promise of any result.**

## What was allowed to change

AEGIS_SAFE's weights are frozen (sealed test AEGIS1-F); nothing here touches them. Only a scalar overlay on the six
markets a prop account actually has (TLT and IWM always zero):

- a size multiplier per phase, m1 (phase 1) and m2 (phase 2);
- a drawdown throttle, one of three families: **T0** none; **T1** the owner's steps (0.65x at -5.0%, 0.35x at -6.8%
  of the initial balance); **T2** linear to the firm floor, `clip((E - 0.92)/0.08, 0, 1)`.

Fixed throughout: daily stop at -3.4% of the initial balance (left at the open on a gap, otherwise at the stop, 15 bp
slippage either way); own total stop -7.5%; firm limits 4% daily / 8% total measured on the day's adverse extremes
(all markets at their worst together: a pessimistic bound); 8 bp per unit traded; one-day execution delay; a phase
passes at a close at or above its target; 36-month horizon, no time limit from the firm.

## The book underneath (1x, net of 8 bp)

| | return / year | volatility | Sharpe | turnover / year | worst adverse day |
|---|---|---|---|---|---|
| 2008-2019 | 9.8% | 9.3% | 1.06 | x17.2 | -4.2% |
| 2020-2026 | 13.5% | 10.4% | 1.30 | x20.1 | -4.7% |

## The rule, written down before any result

Select on 2008-2019 only (stationary block bootstrap, mean block 63 days, 4,000 paths a phase): the overlay with the
fewest expected months to a funded account, restarts included, `(E[T1] + P1 E[T2]) / (P1 P2)`, among those with
`P1 P2 >= 80%`; if none qualifies, the one with the highest `P1 P2`. Check on 2020-2026 with no re-selection. Grid:
m in {1.0, 1.2, 1.35, 1.6, 1.8, 2.0, 2.4} for each phase, T0/T1/T2 shared by both phases (147 overlays).

## Result

**No overlay reached 80% on 2008-2019.** The rule's fallback picks T2 1.0/1.0: 80% (87% on 2020-2026), but about 26
months to a funded account and 1 attempt in 10 stalls near the floor at almost no size. Nothing is simultaneously
the fastest and the safest: the overlay only chooses a point on one curve, and the curve is set by the book's
Sharpe. The textbook barrier formula with the table above gives phase-1 pass rates (84% at 1x, 73% at 1.6x)
close to the simulation's (83%, 70%).

The curve, chosen on 2008-2019 (the fastest overlay for each minimum pass rate) and checked on 2020-2026.
"P" is the chance of passing both phases in one attempt; "months" the expected months to funded with restarts;
"if passed" the median months when an attempt passes:

| minimum P | overlay | 2008-19 bootstrap | 2020-26 bootstrap | 2008-19 history | 2020-26 history |
|---|---|---|---|---|---|
| 45% | T0 2.0/2.0 | 45%, 8.2 mo (3.3 if passed) | 39%, 6.4 | 51%, 10.0 | 38%, 8.1 |
| 55% | T0 1.6/1.35 | 55%, 11.1 (5.1) | 56%, 8.2 | 59%, 13.8 | 52%, 14.0 |
| 60% | T0 1.6/1.0 | 60%, 12.6 (6.7) | 62%, 9.1 | 62%, 17.2 | 54%, 16.3 |
| 65% | T0 1.2/1.0 | 65%, 15.4 (8.5) | 75%, 10.8 | 65%, 21.4 | 61%, 19.9 |
| 70% | T0 1.0/1.0 | 72%, 17.7 (10.3) | 80%, 12.5 | 67%, 27.6 | 61%, 22.8 |

"History" is every start day on consecutive real days, cut at the end of its period, so its slow overlays look
slower than they are.

- **The throttles add nothing measurable.** T1 is within a point of T0 everywhere; T2 turns stops into stalls.
- **The owner's profiles (T1 1.6/1.35) are on the curve:** 55% / 57% (bootstrap 2008-19 / 2020-26), 11.5 / 8.7
  months to funded with restarts, about 1.8 attempts bought on average.
- Most failures are drawdowns to the own -7.5% stop (16% of phase-1 attempts even at 1x). At 1x no attempt breaks a
  firm limit; from 1.2x, 5-7% of phase-1 attempts do (overnight gaps through the 4% daily limit), 10% at 2x, 24% at
  2.4x.

## Two more single tests, each declared before it ran, both rejected

- **F63**: half size while the book's own trailing 63-day net return is at or below zero. Rule: adopt only if faster
  at 4 of 5 pass-rate floors in both periods. It was slower at 0 of 5 in every period.
- **A 2% no-trade band** per market. Rule: adopt only if the owner's overlay gains at least 2 points in both
  periods. 2008-19: no gain (and 0.5 months slower); 2020-26: +2. Turnover fell only from x17.2 to x16.1.

## Sensitivity (bootstrap, overlay T1)

| | A 2.0/2.0 | B 1.6/1.35 (now) | C 1.6/1.0 | D 1.0/1.0 |
|---|---|---|---|---|
| delay 1, 8 bp, 2008-19 / 2020-26 | 44% / 40% | 55% / 57% | 60% / 63% | 73% / 80% |
| delay 2, 8 bp | 40% / 38% | 54% / 54% | 59% / 62% | 72% / 82% |
| delay 1, 16 bp | 33% / 22% | 46% / 47% | 51% / 53% | 65% / 73% |
| delay 1, 4 bp | 49% / 43% | 59% / 61% | 64% / 67% | 77% / 84% |

Cost matters more than delay: 8 to 16 bp costs about 9 points of pass rate. Swaps are not modelled; the demo
account's daily spread and swap log is what measures them.

## The funded profile over twelve months (bootstrap, owner's funded throttle)

| size | account lost within 12 months, 2008-19 / 2020-26 | median 12-month return, 2008-19 / 2020-26 |
|---|---|---|
| 0.8x | 3% / 3% | +6.8% / +9.7% |
| 1.0x | 11% / 8% | +8.0% / +11.7% |
| 1.2x | 24% / 16% | +8.0% / +12.3% |

Above 1x the median return stops rising while the chance of losing the account doubles.

## What changed in the bot

- 1.5.0, the target lock: a challenge profile closes everything and stops once its target is reached, so a reached
  target is never given back.
- 1.6.0, the owner's TightGuard for phase1 and phase2 (from the VPS session's branch), measured below.
- 1.7.0, the owner's funded size, 0.80x, after the twelve-month table above.

Multipliers 1.60x (phase1) and 1.35x (phase2) stay the owner's.

## TightGuard, measured after the owner chose it

0.70x at -2.5%, 0.45x at -4.2%, 0.20x at -5.8% of the initial balance, against the first throttle (0.65x at -5.0%,
0.35x at -6.8%), both with 1.60x / 1.35x, bootstrap, 8 bp, one-day delay (`tightguard.py`,
`tightguard_durations.py`):

| | pass phase 1 | pass phase 2 | both | months to funded with restarts | failed attempts last (mean) |
|---|---|---|---|---|---|
| first throttle, 2008-19 | 69% | 80% | 55% | 11.5 | 4.0 / 4.2 months |
| TightGuard, 2008-19 | 74% | 84% | 61% | 16.6 | 8.8 / 10.5 months |
| first throttle, 2020-26 | 70% | 81% | 57% | 8.7 | 3.1 / 3.8 months |
| TightGuard, 2020-26 | 74% | 86% | 64% | 14.4 | 9.1 / 12.7 months |

TightGuard passes about 6 points more attempts and buys fewer challenges (1.6 against 1.8 on average), but an attempt
that is going to fail grinds on at 0.20x for about a year instead of four months, and passes take about a month
longer. The same pass rate came faster on the curve above (phase 2 at 1.0x with the first throttle: 60% / 63%,
13.1 / 9.5 months). It is a choice between fewer purchases and less time, not a free gain.

## Limits

- AEGIS was written after its author had seen all of these years, so neither period is out of sample for the
  strategy itself; the 2008-19 / 2020-26 split only keeps this overlay choice honest.
- Bootstrap paths reuse history; rolling starts overlap heavily. The effective sample is far smaller than the counts.
- The daily-loss definition (here 4% of the initial balance below the day's start) and any minimum number of trading
  days must be read from the firm's own rules before buying.
- The scalar simulator reproduces the exact vector simulator on the owner's profiles (`check.py`: 75% / 68% phase-1
  pass, the same counts within one start).

## Reproduce

From this folder, with the `fetched/` bars of hydra-v2-data (to 2026-12-09):

```
python3 series.py <bars> series.npz
python3 sim.py series.npz grid.json 1 8
python3 sim.py series.npz grid_f63.json 1 8 F63,T0
python3 select.py grid.json && python3 frontier.py grid.json
python3 band.py <bars> && python3 sens.py series.npz && python3 sens.py series_band.npz
python3 funded.py && python3 check.py
```
