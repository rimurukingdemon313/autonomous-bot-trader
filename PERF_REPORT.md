# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $196,752.49، المحقّق -$3,352.65، غير المحقّق +$105.15، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -4.18% من رأس ماله الورقي، 373 صفقة مسكّرة، الرابح منها 66. المطابقة: كل الأرقام تطابقت من مصدرين. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-06 00:16 UTC · perf-1.0.1 · cycles so far: 88

## 1. TRND-1: the trend desk's paper account

**Reconciled: 34 of 34 checks hold.** Each compares two routes to the same figure.

Last session: 2026-12-04 21:00 UTC. Paper only: no real money.

| | |
|---|---|
| Initial capital | $200,000.00 |
| Equity now | $196,752.49 |
| **Realized** P&L (closed trades, after every cost) | -$3,352.65 from -$3,319.88 gross |
| **Unrealized** P&L (open trades at the last close: a valuation, not a profit) | +$105.15 |
| Net after all costs (realized plus unrealized) | -$3,247.51 (-1.624%) |
| Open positions | 2 |
| Closed trades | 2: 0 won, 2 lost |
| Win rate | 0.0% |
| Average win / average loss | undefined: no winning trade / -$1,676.33 |
| Profit factor | 0.00 |
| Maximum drawdown, session closes | $8,359.66 |
| Maximum drawdown, inside a day | $8,490.31 |
| Below the peak now | $4,536.61 |
| Gross exposure | $47,896.03, 0.24x the equity |
| Loss if every stop were hit from here | $2,872.08 (limit $8,000.00) |
| Losing days | 11 of 20 |

Trade statistics: sample **insufficient** (2 closed). A ratio over no closed trade does not exist and is not shown as zero.

### Open positions and where the risk sits

| Index | Units | Entry | Mark | Move | Unrealized | Notional | Share of gross | Stop | Loss at the stop from here |
|---|---|---|---|---|---|---|---|---|---|
| GER40 | 0.84 | 26,268.04 | 25,916.30 | -1.34% | -$320.40 | $23,607.28 | 49.3% | 24,362.03 | $1,415.79 |
| UK100 | 1.7 | 10,783.50 | 10,975.80 | 1.78% | +$425.55 | $24,288.75 | 50.7% | 10,317.72 | $1,456.29 |

Concentration: 2 positions, the largest 50.7% of the gross; by size that is 2.0 equal positions, and by risk it is **one**: four equity indices, all long: one risk factor held four times.

### Against a benchmark

| | Since the start | What it is |
|---|---|---|
| The desk | -$3,247.51 | realized plus unrealized, after costs |
| Cash | +$534.80 | 3.875% a year on the starting balance for 25.19 days |
| The same indices bought and held | n/a | after an exit, holding on needs the index's later closes: not in these files |
| The same positions at one times the account | n/a | not computable from these files |

### Month by month, against the $4,000 target (a target, never a quota)

| Month | Days | Net | Of $4,000 |
|---|---|---|---|
| 2026-11 | 16 | -$4,375.51 | -109.4% |
| 2026-12 | 4 | +$1,128.00 | 28.2% |

## 2. RADAR-1: the funding radar's paper ledger

**Reconciled: 24 of 24 checks hold.** Each compares two routes to the same figure.

Marks from 2026-10-07 20:00 UTC to 2026-12-05 23:00 UTC (59.12 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -8,375.9 | -4.1880% | -$4,187.96 |
| **Unrealized** (open positions at their marks, entry fills paid) | 12.8 | 0.0064% | +$6.41 |
| The book if every open position were closed now | -8,450.6 | -4.2253% | -$4,225.30 |

| | |
|---|---|
| Closed positions | 373: 66 won, 307 lost |
| Win rate | 17.7% |
| Average win / average loss | 73.5 bp / -43.1 bp |
| Profit factor | 0.37 |
| Mean net a position | -22.5 bp (t -5.91) |
| Open positions | 5 of 10 slots; on average 26.8% of the capital was deployed |
| Book P&L | -4.1816% |
| Book excess over cash (3.875%/yr on the capital in use) | -4.3926% |
| Annualised excess on the capital deployed | -101.7%/yr |
| The same with costs x1.5 / x2 | -177.0% / -252.3% |
| Maximum drawdown of the book (hourly marks) | 4.5280% |
| t of the daily excess | -5.38 |
| Best coin, and the book's excess without it | INIT: -4.8184% |

### Where it came from

Funding received **5,293 bp**, price moves between the legs **-836 bp**, fills **-12,833 bp**: net **-8,376 bp**. A position earned 11.9 bp before costs and paid 34.4 bp: the costs are 2.88 times the gross. Half the positions were closed within 3.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 115 | 7 | -4,492 bp | -39.1 bp | -7.36 | 121 | -627 | 3,986 |
| 1 to 6 hours | 136 | 26 | -3,344 bp | -24.6 bp | -3.65 | 1,785 | -472 | 4,657 |
| 6 to 24 hours | 83 | 19 | -931 bp | -11.2 bp | -1.60 | 1,792 | 130 | 2,854 |
| over 3 days | 5 | 2 | -38 bp | -7.7 bp | -0.71 | 168 | -31 | 176 |
| 1 to 3 days | 34 | 12 | 429 bp | 12.6 bp | 0.69 | 1,427 | 162 | 1,160 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_reversed | 196 | 36 | -4,457 bp | -22.7 bp | -5.72 | 2,635 | -358 | 6,733 |
| spread_decayed | 103 | 3 | -4,430 bp | -43.0 bp | -10.42 | 207 | -1,058 | 3,579 |
| rebalance | 74 | 27 | 511 bp | 6.9 bp | 0.48 | 2,452 | 580 | 2,521 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 221 | 27 | -6,466 bp | -29.3 bp | -11.13 | 1,504 | -333 | 7,637 |
| 50 to 100%/yr | 82 | 17 | -1,642 bp | -20.0 bp | -2.07 | 1,309 | -161 | 2,790 |
| 100%/yr or more | 70 | 22 | -268 bp | -3.8 bp | -0.26 | 2,480 | -342 | 2,406 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 261 | 47 | -6,906 bp | -26.5 bp | -6.66 | 2,917 | -950 | 8,874 |
| short gate / long mexc | 58 | 10 | -704 bp | -12.1 bp | -0.80 | 1,429 | -161 | 1,972 |
| short gate / long hyperliquid | 23 | 4 | -270 bp | -11.8 bp | -1.02 | 299 | 328 | 897 |
| short mexc / long hyperliquid | 7 | 0 | -194 bp | -27.6 bp | -3.28 | 41 | -4 | 231 |
| short hyperliquid / long mexc | 13 | 3 | -140 bp | -10.8 bp | -0.61 | 351 | -61 | 429 |
| short hyperliquid / long gate | 10 | 2 | -139 bp | -13.9 bp | -0.68 | 244 | 8 | 390 |
| short dydx / long gate | 1 | 0 | -23 bp | -22.9 bp | n/a | 13 | 4 | 40 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| within 6 hours of the coin's previous exit | 254 | 47 | -4,940 bp | -19.4 bp | -3.64 | 4,148 | -362 | 8,726 |
| a first entry, or later | 119 | 19 | -3,436 bp | -28.9 bp | -8.56 | 1,146 | -475 | 4,107 |

56 coins were traded and 50 of them lost. The five worst and the five best:

| Coin | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| BTW | 28 | 4 | -1,170 bp | -41.8 bp | -8.57 | 140 | -358 | 952 |
| AKE | 26 | 3 | -1,005 bp | -38.6 bp | -3.57 | 262 | -382 | 884 |
| EVAA | 43 | 12 | -984 bp | -22.9 bp | -1.26 | 1,021 | -543 | 1,462 |
| SOXL | 22 | 1 | -755 bp | -34.3 bp | -10.62 | 135 | -142 | 748 |
| IRYS | 18 | 3 | -620 bp | -34.5 bp | -4.50 | 212 | -220 | 612 |
| INIT | 8 | 5 | 861 bp | 107.6 bp | 1.50 | 1,020 | 132 | 291 |
| IOST | 4 | 3 | 450 bp | 112.4 bp | 0.98 | 358 | 227 | 136 |
| BULLA | 10 | 5 | 230 bp | 23.1 bp | 0.47 | 308 | 263 | 340 |
| ACE | 2 | 1 | 127 bp | 63.7 bp | 0.66 | 170 | 23 | 66 |
| RSR | 3 | 3 | 58 bp | 19.4 bp | 1.47 | 67 | 98 | 107 |

Concentration: the most traded coin (EVAA) is 11.6% of the positions; by count the book is 22.8 equal coins. Venue pairs: short mexc / long gate 263, short gate / long mexc 60, short gate / long hyperliquid 24, short hyperliquid / long mexc 13, short hyperliquid / long gate 10, short mexc / long hyperliquid 7, short dydx / long gate 1.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| BTW | mexc / gate | 2026-12-04 20:00 UTC | 62.1%/yr | 31.1 | 17.6 | 17.0 | 31.6 bp | 14.6 bp |
| WLFI | gate / hyperliquid | 2026-12-05 12:00 UTC | 50.0%/yr | 21.6 | 5.0 | 19.5 | 7.1 bp | -12.4 bp |
| PEPE | gate / mexc | 2026-12-05 13:00 UTC | 27.7%/yr | 6.4 | 5.5 | 17.0 | -5.1 bp | -22.1 bp |
| UAI | mexc / gate | 2026-12-05 16:00 UTC | 54.7%/yr | 4.4 | 8.8 | 17.0 | -3.8 bp | -20.8 bp |
| EVAA | gate / mexc | 2026-12-05 23:00 UTC | 1,958.9%/yr | 0.0 | 0.0 | 17.0 | -17.0 bp | -34.0 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 221 positions, mean -29.3 bp (t -11.13) against -12.6 bp for the rest (t of the difference -1.89); 3,689 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 737 (2026-11-04 23:00 UTC to 2026-12-05 19:00 UTC); days archived: 31; added this cycle: none.

Fidelity: the replay of the original rules reproduces 192 of the radar's 196 real positions opened in these hours to the hundredth of a basis point (196 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-11-21 00:00 UTC; later part to 2026-12-05 20:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `original` | nothing: the registered rules | -0.3759% | 70 | -1.7415% | 128 | 124 | -3.94 | 0.0000% | n/a |
| `same-window` | trailing_entry_h=24 | -0.4423% | 84 | -1.8188% | 134 | 128 | -4.50 | -0.0773% | -0.23 |
| `thick-entry` | entry_trailing_apr=0.5, entry_now_apr=0.3 | 0.0964% | 36 | -0.4313% | 53 | 50 | -1.42 | 1.3102% | 4.70 |
| `patient-exit` | exit_now_apr=-1.0 | -0.1183% | 62 | -1.6184% | 112 | 107 | -3.34 | 0.1232% | 1.56 |
| `all-three` | trailing_entry_h=24, entry_trailing_apr=0.5, entry_now_apr=0.3, exit_now_apr=-1.0 | 0.2629% | 41 | -0.6760% | 74 | 69 | -2.16 | 1.0655% | 6.23 |

Candidate, chosen on the earlier part only: `all-three` (4 variants compared). **INCONCLUSIVE**: the later part holds 15 days and 69 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: enough days no, enough positions yes, excess over cash no, beats the original yes, costs x1.5 no, without best coin no.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
