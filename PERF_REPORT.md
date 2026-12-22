# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $195,711.51، المحقّق -$3,352.65، غير المحقّق -$935.83، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -3.94% من رأس ماله الورقي، 496 صفقة مسكّرة، الرابح منها 91. المطابقة: كل الأرقام تطابقت من مصدرين. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-22 01:17 UTC · perf-1.0.1 · cycles so far: 158

## 1. TRND-1: the trend desk's paper account

**Reconciled: 34 of 34 checks hold.** Each compares two routes to the same figure.

Last session: 2026-12-18 21:00 UTC. Paper only: no real money.

| | |
|---|---|
| Initial capital | $200,000.00 |
| Equity now | $195,711.51 |
| **Realized** P&L (closed trades, after every cost) | -$3,352.65 from -$3,319.88 gross |
| **Unrealized** P&L (open trades at the last close: a valuation, not a profit) | -$935.83 |
| Net after all costs (realized plus unrealized) | -$4,288.49 (-2.144%) |
| Open positions | 2 |
| Closed trades | 2: 0 won, 2 lost |
| Win rate | 0.0% |
| Average win / average loss | undefined: no winning trade / -$1,676.33 |
| Profit factor | 0.00 |
| Maximum drawdown, session closes | $8,359.66 |
| Maximum drawdown, inside a day | $8,490.31 |
| Below the peak now | $5,577.59 |
| Gross exposure | $46,003.81, 0.24x the equity |
| Loss if every stop were hit from here | $2,758.58 (limit $8,000.00) |
| Losing days | 18 of 30 |

Trade statistics: sample **insufficient** (2 closed). A ratio over no closed trade does not exist and is not shown as zero.

### Open positions and where the risk sits

| Index | Units | Entry | Mark | Move | Unrealized | Notional | Share of gross | Stop | Loss at the stop from here |
|---|---|---|---|---|---|---|---|---|---|
| GER40 | 0.84 | 26,268.04 | 25,464.13 | -3.06% | -$720.64 | $22,826.57 | 49.6% | 23,936.99 | $1,368.96 |
| UK100 | 1.7 | 10,783.50 | 10,684.30 | -0.92% | -$215.19 | $23,177.24 | 50.4% | 10,043.71 | $1,389.62 |

Concentration: 2 positions, the largest 50.4% of the gross; by size that is 2.0 equal positions, and by risk it is **one**: four equity indices, all long: one risk factor held four times.

### Against a benchmark

| | Since the start | What it is |
|---|---|---|
| The desk | -$4,288.49 | realized plus unrealized, after costs |
| Cash | +$832.06 | 3.875% a year on the starting balance for 39.19 days |
| The same indices bought and held | n/a | after an exit, holding on needs the index's later closes: not in these files |
| The same positions at one times the account | n/a | not computable from these files |

### Month by month, against the $4,000 target (a target, never a quota)

| Month | Days | Net | Of $4,000 |
|---|---|---|---|
| 2026-11 | 16 | -$4,375.51 | -109.4% |
| 2026-12 | 14 | +$87.02 | 2.2% |

## 2. RADAR-1: the funding radar's paper ledger

**Reconciled: 24 of 24 checks hold.** Each compares two routes to the same figure.

Marks from 2026-10-07 20:00 UTC to 2026-12-22 01:00 UTC (75.21 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -8,450.2 | -4.2251% | -$4,225.11 |
| **Unrealized** (open positions at their marks, entry fills paid) | 573.6 | 0.2868% | +$286.78 |
| The book if every open position were closed now | -7,910.1 | -3.9551% | -$3,955.08 |

| | |
|---|---|
| Closed positions | 496: 91 won, 405 lost |
| Win rate | 18.3% |
| Average win / average loss | 93.2 bp / -41.8 bp |
| Profit factor | 0.50 |
| Mean net a position | -17.0 bp (t -4.32) |
| Open positions | 2 of 10 slots; on average 26.4% of the capital was deployed |
| Book P&L | -3.9383% |
| Book excess over cash (3.875%/yr on the capital in use) | -4.1656% |
| Annualised excess on the capital deployed | -76.7%/yr |
| The same with costs x1.5 / x2 | -155.5% / -234.4% |
| Maximum drawdown of the book (hourly marks) | 4.7451% |
| t of the daily excess | -3.70 |
| Best coin, and the book's excess without it | INIT: -4.9183% |

### Where it came from

Funding received **8,699 bp**, price moves between the legs **-77 bp**, fills **-17,072 bp**: net **-8,450 bp**. A position earned 17.4 bp before costs and paid 34.4 bp: the costs are 1.98 times the gross. Half the positions were closed within 3.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 173 | 11 | -6,416 bp | -37.1 bp | -8.59 | 263 | -708 | 5,971 |
| 1 to 6 hours | 161 | 35 | -3,262 bp | -20.3 bp | -3.27 | 2,304 | -35 | 5,531 |
| 6 to 24 hours | 113 | 28 | 34 bp | 0.3 bp | 0.04 | 3,524 | 399 | 3,889 |
| 1 to 3 days | 43 | 14 | 299 bp | 7.0 bp | 0.47 | 1,572 | 198 | 1,471 |
| over 3 days | 6 | 3 | 894 bp | 148.9 bp | 0.95 | 1,035 | 69 | 210 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_decayed | 142 | 5 | -5,922 bp | -41.7 bp | -12.20 | 245 | -1,252 | 4,915 |
| spread_reversed | 254 | 46 | -5,446 bp | -21.4 bp | -6.17 | 3,653 | -357 | 8,742 |
| rebalance | 100 | 40 | 2,918 bp | 29.2 bp | 1.84 | 4,801 | 1,532 | 3,415 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 283 | 32 | -8,277 bp | -29.2 bp | -11.84 | 1,794 | -287 | 9,783 |
| 50 to 100%/yr | 109 | 26 | -1,409 bp | -12.9 bp | -1.58 | 2,122 | 182 | 3,713 |
| 100%/yr or more | 104 | 33 | 1,236 bp | 11.9 bp | 0.79 | 4,784 | 28 | 3,576 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 314 | 57 | -7,932 bp | -25.3 bp | -7.04 | 3,520 | -775 | 10,676 |
| short mexc / long hyperliquid | 13 | 0 | -483 bp | -37.2 bp | -3.27 | 48 | -102 | 429 |
| short hyperliquid / long gate | 13 | 2 | -225 bp | -17.3 bp | -1.10 | 258 | 24 | 507 |
| short hyperliquid / long mexc | 13 | 3 | -140 bp | -10.8 bp | -0.61 | 351 | -61 | 429 |
| short gate / long hyperliquid | 29 | 6 | -115 bp | -4.0 bp | -0.32 | 591 | 425 | 1,131 |
| short dydx / long gate | 4 | 0 | -112 bp | -28.0 bp | -4.56 | 32 | 16 | 160 |
| short dydx / long mexc | 1 | 0 | -36 bp | -35.7 bp | n/a | 0 | -2 | 34 |
| short gate / long mexc | 109 | 23 | 592 bp | 5.4 bp | 0.39 | 3,900 | 398 | 3,706 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| a first entry, or later | 153 | 23 | -4,602 bp | -30.1 bp | -9.30 | 1,415 | -714 | 5,303 |
| within 6 hours of the coin's previous exit | 343 | 68 | -3,848 bp | -11.2 bp | -2.04 | 7,284 | 637 | 11,769 |

66 coins were traded and 58 of them lost. The five worst and the five best:

| Coin | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| EVAA | 70 | 14 | -1,549 bp | -22.1 bp | -1.88 | 1,396 | -565 | 2,380 |
| AKE | 26 | 3 | -1,005 bp | -38.6 bp | -3.57 | 262 | -382 | 884 |
| SOXL | 22 | 1 | -755 bp | -34.3 bp | -10.62 | 135 | -142 | 748 |
| IRYS | 18 | 3 | -620 bp | -34.5 bp | -4.50 | 212 | -220 | 612 |
| TRUMP | 13 | 0 | -425 bp | -32.7 bp | -9.23 | 27 | 55 | 507 |
| INIT | 14 | 8 | 954 bp | 68.1 bp | 1.45 | 1,498 | -35 | 509 |
| IOST | 4 | 3 | 450 bp | 112.4 bp | 0.98 | 358 | 227 | 136 |
| ZETA | 5 | 3 | 369 bp | 73.8 bp | 0.79 | 165 | 373 | 169 |
| BTW | 47 | 12 | 304 bp | 6.5 bp | 0.26 | 1,858 | 44 | 1,598 |
| BULLA | 10 | 5 | 230 bp | 23.1 bp | 0.47 | 308 | 263 | 340 |

Concentration: the most traded coin (EVAA) is 14.1% of the positions; by count the book is 21.8 equal coins. Venue pairs: short mexc / long gate 315, short gate / long mexc 109, short gate / long hyperliquid 29, short mexc / long hyperliquid 14, short hyperliquid / long gate 13, short hyperliquid / long mexc 13, short dydx / long gate 4, short dydx / long mexc 1.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| HOME | mexc / gate | 2026-12-21 21:00 UTC | 26.1%/yr | 1.9 | 6.8 | 17.0 | -8.3 bp | -25.3 bp |
| INIT | mexc / hyperliquid | 2026-12-21 22:00 UTC | 416.2%/yr | 87.8 | 510.5 | 16.5 | 581.8 bp | 565.3 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 283 positions, mean -29.2 bp (t -11.84) against -0.8 bp for the rest (t of the difference -3.23); 8,046 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 1127 (2026-11-04 23:00 UTC to 2026-12-22 01:00 UTC); days archived: 48; added this cycle: 2026-12-21.

Fidelity: the replay of the original rules reproduces 317 of the radar's 317 real positions opened in these hours to the hundredth of a basis point (317 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-11-30 00:00 UTC; later part to 2026-12-22 02:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `original` | nothing: the registered rules | -1.0230% | 119 | -0.8836% | 200 | 198 | -0.97 | 0.0000% | n/a |
| `same-window` | trailing_entry_h=24 | -1.1526% | 138 | 0.4052% | 210 | 206 | 0.24 | 1.2888% | 0.87 |
| `thick-entry` | entry_trailing_apr=0.5, entry_now_apr=0.3 | 0.0461% | 45 | 0.7798% | 107 | 106 | 1.15 | 1.6634% | 4.00 |
| `patient-exit` | exit_now_apr=-1.0 | -0.6975% | 106 | -0.4007% | 174 | 172 | -0.46 | 0.4829% | 1.31 |
| `all-three` | trailing_entry_h=24, entry_trailing_apr=0.5, entry_now_apr=0.3, exit_now_apr=-1.0 | 0.0720% | 66 | 0.6722% | 119 | 118 | 1.15 | 1.5558% | 2.63 |

Candidate, chosen on the earlier part only: `all-three` (4 variants compared). **INCONCLUSIVE**: the later part holds 23 days and 118 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: enough days no, enough positions yes, excess over cash no, beats the original no, costs x1.5 no, without best coin no.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
