# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $194,715.20، المحقّق -$3,352.65، غير المحقّق -$1,932.14، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -4.51% من رأس ماله الورقي، 469 صفقة مسكّرة، الرابح منها 83. المطابقة: كل الأرقام تطابقت من مصدرين. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-18 02:17 UTC · perf-1.0.1 · cycles so far: 131

## 1. TRND-1: the trend desk's paper account

**Reconciled: 34 of 34 checks hold.** Each compares two routes to the same figure.

Last session: 2026-12-16 21:00 UTC. Paper only: no real money.

| | |
|---|---|
| Initial capital | $200,000.00 |
| Equity now | $194,715.20 |
| **Realized** P&L (closed trades, after every cost) | -$3,352.65 from -$3,319.88 gross |
| **Unrealized** P&L (open trades at the last close: a valuation, not a profit) | -$1,932.14 |
| Net after all costs (realized plus unrealized) | -$5,284.80 (-2.642%) |
| Open positions | 2 |
| Closed trades | 2: 0 won, 2 lost |
| Win rate | 0.0% |
| Average win / average loss | undefined: no winning trade / -$1,676.33 |
| Profit factor | 0.00 |
| Maximum drawdown, session closes | $8,359.66 |
| Maximum drawdown, inside a day | $8,490.31 |
| Below the peak now | $6,573.90 |
| Gross exposure | $45,326.76, 0.23x the equity |
| Loss if every stop were hit from here | $2,717.93 (limit $8,000.00) |
| Losing days | 18 of 28 |

Trade statistics: sample **insufficient** (2 closed). A ratio over no closed trade does not exist and is not shown as zero.

### Open positions and where the risk sits

| Index | Units | Entry | Mark | Move | Unrealized | Notional | Share of gross | Stop | Loss at the stop from here |
|---|---|---|---|---|---|---|---|---|---|
| GER40 | 0.84 | 26,268.04 | 24,822.62 | -5.50% | -$1,304.39 | $22,400.68 | 49.4% | 23,333.97 | $1,343.40 |
| UK100 | 1.7 | 10,783.50 | 10,496.10 | -2.67% | -$627.75 | $22,926.08 | 50.6% | 9,866.81 | $1,374.52 |

Concentration: 2 positions, the largest 50.6% of the gross; by size that is 2.0 equal positions, and by risk it is **one**: four equity indices, all long: one risk factor held four times.

### Against a benchmark

| | Since the start | What it is |
|---|---|---|
| The desk | -$5,284.80 | realized plus unrealized, after costs |
| Cash | +$789.60 | 3.875% a year on the starting balance for 37.19 days |
| The same indices bought and held | n/a | after an exit, holding on needs the index's later closes: not in these files |
| The same positions at one times the account | n/a | not computable from these files |

### Month by month, against the $4,000 target (a target, never a quota)

| Month | Days | Net | Of $4,000 |
|---|---|---|---|
| 2026-11 | 16 | -$4,375.51 | -109.4% |
| 2026-12 | 12 | -$909.29 | -22.7% |

## 2. RADAR-1: the funding radar's paper ledger

**Reconciled: 24 of 24 checks hold.** Each compares two routes to the same figure.

Marks from 2026-10-07 20:00 UTC to 2026-12-18 02:00 UTC (71.25 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -9,833.6 | -4.9168% | -$4,916.79 |
| **Unrealized** (open positions at their marks, entry fills paid) | 815.0 | 0.4075% | +$407.48 |
| The book if every open position were closed now | -9,069.1 | -4.5346% | -$4,534.56 |

| | |
|---|---|
| Closed positions | 469: 83 won, 386 lost |
| Win rate | 17.7% |
| Average win / average loss | 75.7 bp / -41.8 bp |
| Profit factor | 0.39 |
| Mean net a position | -21.0 bp (t -6.32) |
| Open positions | 3 of 10 slots; on average 26.7% of the capital was deployed |
| Book P&L | -4.5093% |
| Book excess over cash (3.875%/yr on the capital in use) | -4.7357% |
| Annualised excess on the capital deployed | -91.2%/yr |
| The same with costs x1.5 / x2 | -169.5% / -247.7% |
| Maximum drawdown of the book (hourly marks) | 4.7451% |
| t of the daily excess | -4.97 |
| Best coin, and the book's excess without it | INIT: -5.1615% |

### Where it came from

Funding received **6,732 bp**, price moves between the legs **-424 bp**, fills **-16,141 bp**: net **-9,834 bp**. A position earned 13.4 bp before costs and paid 34.4 bp: the costs are 2.56 times the gross. Half the positions were closed within 3.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 164 | 11 | -5,964 bp | -36.4 bp | -8.13 | 266 | -565 | 5,666 |
| 1 to 6 hours | 153 | 32 | -3,239 bp | -21.2 bp | -3.28 | 2,230 | -220 | 5,249 |
| 6 to 24 hours | 106 | 24 | -932 bp | -8.8 bp | -1.42 | 2,514 | 200 | 3,646 |
| over 3 days | 5 | 2 | -38 bp | -7.7 bp | -0.71 | 168 | -31 | 176 |
| 1 to 3 days | 41 | 14 | 340 bp | 8.3 bp | 0.54 | 1,553 | 191 | 1,404 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_decayed | 140 | 4 | -5,930 bp | -42.4 bp | -12.35 | 228 | -1,310 | 4,848 |
| spread_reversed | 236 | 45 | -4,733 bp | -20.1 bp | -5.49 | 3,599 | -206 | 8,126 |
| rebalance | 93 | 34 | 830 bp | 8.9 bp | 0.72 | 2,905 | 1,092 | 3,167 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 270 | 31 | -7,923 bp | -29.3 bp | -11.40 | 1,734 | -315 | 9,342 |
| 50 to 100%/yr | 105 | 25 | -1,406 bp | -13.4 bp | -1.59 | 1,894 | 277 | 3,577 |
| 100%/yr or more | 94 | 27 | -504 bp | -5.4 bp | -0.48 | 3,104 | -386 | 3,222 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 302 | 56 | -7,678 bp | -25.4 bp | -6.82 | 3,488 | -897 | 10,268 |
| short gate / long mexc | 99 | 18 | -997 bp | -10.1 bp | -1.01 | 2,214 | 155 | 3,366 |
| short gate / long hyperliquid | 26 | 4 | -342 bp | -13.2 bp | -1.29 | 341 | 331 | 1,014 |
| short mexc / long hyperliquid | 11 | 0 | -304 bp | -27.6 bp | -4.70 | 48 | 11 | 363 |
| short hyperliquid / long gate | 13 | 2 | -225 bp | -17.3 bp | -1.10 | 258 | 24 | 507 |
| short hyperliquid / long mexc | 13 | 3 | -140 bp | -10.8 bp | -0.61 | 351 | -61 | 429 |
| short dydx / long gate | 4 | 0 | -112 bp | -28.0 bp | -4.56 | 32 | 16 | 160 |
| short dydx / long mexc | 1 | 0 | -36 bp | -35.7 bp | n/a | 0 | -2 | 34 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| within 6 hours of the coin's previous exit | 324 | 62 | -5,324 bp | -16.4 bp | -3.61 | 5,375 | 415 | 11,114 |
| a first entry, or later | 145 | 21 | -4,510 bp | -31.1 bp | -9.47 | 1,357 | -840 | 5,027 |

63 coins were traded and 56 of them lost. The five worst and the five best:

| Coin | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| EVAA | 70 | 14 | -1,549 bp | -22.1 bp | -1.88 | 1,396 | -565 | 2,380 |
| BTW | 41 | 8 | -1,368 bp | -33.4 bp | -5.29 | 415 | -389 | 1,394 |
| AKE | 26 | 3 | -1,005 bp | -38.6 bp | -3.57 | 262 | -382 | 884 |
| SOXL | 22 | 1 | -755 bp | -34.3 bp | -10.62 | 135 | -142 | 748 |
| IRYS | 18 | 3 | -620 bp | -34.5 bp | -4.50 | 212 | -220 | 612 |
| INIT | 8 | 5 | 861 bp | 107.6 bp | 1.50 | 1,020 | 132 | 291 |
| IOST | 4 | 3 | 450 bp | 112.4 bp | 0.98 | 358 | 227 | 136 |
| ZETA | 5 | 3 | 369 bp | 73.8 bp | 0.79 | 165 | 373 | 169 |
| BULLA | 10 | 5 | 230 bp | 23.1 bp | 0.47 | 308 | 263 | 340 |
| ACE | 2 | 1 | 127 bp | 63.7 bp | 0.66 | 170 | 23 | 66 |

Concentration: the most traded coin (EVAA) is 14.8% of the positions; by count the book is 20.8 equal coins. Venue pairs: short mexc / long gate 303, short gate / long mexc 100, short gate / long hyperliquid 26, short hyperliquid / long gate 13, short hyperliquid / long mexc 13, short mexc / long hyperliquid 12, short dydx / long gate 4, short dydx / long mexc 1.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| BTW | gate / mexc | 2026-12-13 03:00 UTC | 255.2%/yr | 710.2 | 127.8 | 17.0 | 820.9 bp | 803.9 bp |
| LIT | mexc / hyperliquid | 2026-12-16 12:00 UTC | 33.1%/yr | 10.5 | -5.6 | 16.5 | -11.6 bp | -28.1 bp |
| POWER | mexc / gate | 2026-12-17 10:00 UTC | 37.5%/yr | 2.9 | 19.7 | 17.0 | 5.6 bp | -11.4 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 270 positions, mean -29.3 bp (t -11.40) against -9.6 bp for the rest (t of the difference -2.67); 5,331 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 1032 (2026-11-04 23:00 UTC to 2026-12-18 02:00 UTC); days archived: 44; added this cycle: 2026-12-17.

Fidelity: the replay of the original rules reproduces 291 of the radar's 291 real positions opened in these hours to the hundredth of a basis point (291 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-11-28 00:00 UTC; later part to 2026-12-18 03:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `original` | nothing: the registered rules | -0.7533% | 103 | -1.7148% | 190 | 187 | -2.50 | 0.0000% | n/a |
| `same-window` | trailing_entry_h=24 | -0.9389% | 122 | -0.1350% | 190 | 184 | -0.08 | 1.5798% | 1.09 |
| `thick-entry` | entry_trailing_apr=0.5, entry_now_apr=0.3 | 0.0461% | 45 | 0.0332% | 91 | 90 | 0.07 | 1.7481% | 4.22 |
| `patient-exit` | exit_now_apr=-1.0 | -0.4460% | 94 | -1.4879% | 164 | 161 | -2.18 | 0.2269% | 1.81 |
| `all-three` | trailing_entry_h=24, entry_trailing_apr=0.5, entry_now_apr=0.3, exit_now_apr=-1.0 | 0.1903% | 58 | -0.2793% | 108 | 107 | -0.64 | 1.4355% | 3.30 |

Candidate, chosen on the earlier part only: `all-three` (4 variants compared). **INCONCLUSIVE**: the later part holds 21 days and 107 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: enough days no, enough positions yes, excess over cash no, beats the original yes, costs x1.5 no, without best coin no.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
