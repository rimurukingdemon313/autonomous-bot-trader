# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $197,200.45، المحقّق -$3,352.65، غير المحقّق +$553.11، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -3.81% من رأس ماله الورقي، 541 صفقة مسكّرة، الرابح منها 105. المطابقة: كل الأرقام تطابقت من مصدرين. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-31 00:30 UTC · perf-1.0.1 · cycles so far: 209

## 1. TRND-1: the trend desk's paper account

**Reconciled: 34 of 34 checks hold.** Each compares two routes to the same figure.

Last session: 2026-12-29 21:00 UTC. Paper only: no real money.

| | |
|---|---|
| Initial capital | $200,000.00 |
| Equity now | $197,200.45 |
| **Realized** P&L (closed trades, after every cost) | -$3,352.65 from -$3,319.88 gross |
| **Unrealized** P&L (open trades at the last close: a valuation, not a profit) | +$553.11 |
| Net after all costs (realized plus unrealized) | -$2,799.55 (-1.400%) |
| Open positions | 2 |
| Closed trades | 2: 0 won, 2 lost |
| Win rate | 0.0% |
| Average win / average loss | undefined: no winning trade / -$1,676.33 |
| Profit factor | 0.00 |
| Maximum drawdown, session closes | $8,359.66 |
| Maximum drawdown, inside a day | $8,490.31 |
| Below the peak now | $4,088.65 |
| Gross exposure | $47,598.36, 0.24x the equity |
| Loss if every stop were hit from here | $2,854.25 (limit $8,000.00) |
| Losing days | 18 of 36 |

Trade statistics: sample **insufficient** (2 closed). A ratio over no closed trade does not exist and is not shown as zero.

### Open positions and where the risk sits

| Index | Units | Entry | Mark | Move | Unrealized | Notional | Share of gross | Stop | Loss at the stop from here |
|---|---|---|---|---|---|---|---|---|---|
| GER40 | 0.84 | 26,268.04 | 26,492.89 | 0.86% | +$202.07 | $23,808.23 | 50.0% | 24,904.02 | $1,427.86 |
| UK100 | 1.7 | 10,783.50 | 10,945.00 | 1.50% | +$351.04 | $23,790.13 | 50.0% | 10,288.77 | $1,426.39 |

Concentration: 2 positions, the largest 50.0% of the gross; by size that is 2.0 equal positions, and by risk it is **one**: four equity indices, all long: one risk factor held four times.

### Against a benchmark

| | Since the start | What it is |
|---|---|---|
| The desk | -$2,799.55 | realized plus unrealized, after costs |
| Cash | +$1,065.62 | 3.875% a year on the starting balance for 50.19 days |
| The same indices bought and held | n/a | after an exit, holding on needs the index's later closes: not in these files |
| The same positions at one times the account | n/a | not computable from these files |

### Month by month, against the $4,000 target (a target, never a quota)

| Month | Days | Net | Of $4,000 |
|---|---|---|---|
| 2026-11 | 16 | -$4,375.51 | -109.4% |
| 2026-12 | 20 | +$1,575.96 | 39.4% |

## 2. RADAR-1: the funding radar's paper ledger

**Reconciled: 24 of 24 checks hold.** Each compares two routes to the same figure.

Marks from 2026-10-07 20:00 UTC to 2026-12-31 00:00 UTC (84.17 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -7,619.4 | -3.8097% | -$3,809.71 |
| **Unrealized** (open positions at their marks, entry fills paid) | -6.0 | -0.0030% | -$2.98 |
| The book if every open position were closed now | -7,718.4 | -3.8592% | -$3,859.18 |

| | |
|---|---|
| Closed positions | 541: 105 won, 436 lost |
| Win rate | 19.4% |
| Average win / average loss | 101.4 bp / -41.9 bp |
| Profit factor | 0.58 |
| Mean net a position | -14.1 bp (t -3.28) |
| Open positions | 5 of 10 slots; on average 25.8% of the capital was deployed |
| Book P&L | -3.8127% |
| Book excess over cash (3.875%/yr on the capital in use) | -4.0894% |
| Annualised excess on the capital deployed | -68.8%/yr |
| The same with costs x1.5 / x2 | -148.0% / -227.2% |
| Maximum drawdown of the book (hourly marks) | 4.7451% |
| t of the daily excess | -3.34 |
| Best coin, and the book's excess without it | INIT: -5.0759% |

### Where it came from

Funding received **10,508 bp**, price moves between the legs **499 bp**, fills **-18,626 bp**: net **-7,619 bp**. A position earned 20.3 bp before costs and paid 34.4 bp: the costs are 1.69 times the gross. Half the positions were closed within 3.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 187 | 15 | -6,515 bp | -34.8 bp | -8.17 | 272 | -336 | 6,452 |
| 1 to 6 hours | 176 | 37 | -3,768 bp | -21.4 bp | -3.71 | 2,481 | -197 | 6,051 |
| 1 to 3 days | 45 | 14 | 258 bp | 5.7 bp | 0.41 | 1,603 | 193 | 1,539 |
| over 3 days | 7 | 3 | 884 bp | 126.2 bp | 0.94 | 1,066 | 68 | 250 |
| 6 to 24 hours | 126 | 36 | 1,522 bp | 12.1 bp | 1.01 | 5,086 | 770 | 4,334 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_decayed | 150 | 7 | -6,115 bp | -40.8 bp | -12.37 | 284 | -1,211 | 5,187 |
| spread_reversed | 283 | 56 | -5,170 bp | -18.3 bp | -5.21 | 4,394 | 184 | 9,749 |
| rebalance | 108 | 42 | 3,666 bp | 33.9 bp | 1.87 | 5,830 | 1,526 | 3,690 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 293 | 33 | -8,503 bp | -29.0 bp | -12.10 | 1,876 | -245 | 10,134 |
| 50 to 100%/yr | 119 | 28 | -1,622 bp | -13.6 bp | -1.81 | 2,261 | 170 | 4,053 |
| 100%/yr or more | 129 | 44 | 2,505 bp | 19.4 bp | 1.27 | 6,371 | 574 | 4,439 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 338 | 62 | -8,099 bp | -24.0 bp | -6.96 | 3,978 | -586 | 11,492 |
| short hyperliquid / long gate | 14 | 2 | -271 bp | -19.3 bp | -1.32 | 259 | 16 | 546 |
| short hyperliquid / long mexc | 13 | 3 | -140 bp | -10.8 bp | -0.61 | 351 | -61 | 429 |
| short dydx / long gate | 5 | 0 | -122 bp | -24.4 bp | -4.07 | 63 | 15 | 200 |
| short gate / long hyperliquid | 32 | 8 | -37 bp | -1.2 bp | -0.08 | 822 | 389 | 1,248 |
| short dydx / long mexc | 1 | 0 | -36 bp | -35.7 bp | n/a | 0 | -2 | 34 |
| short mexc / long hyperliquid | 15 | 1 | 475 bp | 31.6 bp | 0.40 | 817 | 153 | 495 |
| short gate / long mexc | 123 | 29 | 610 bp | 5.0 bp | 0.40 | 4,218 | 575 | 4,182 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| a first entry, or later | 168 | 26 | -4,927 bp | -29.3 bp | -9.62 | 1,519 | -622 | 5,824 |
| within 6 hours of the coin's previous exit | 373 | 79 | -2,692 bp | -7.2 bp | -1.19 | 8,989 | 1,120 | 12,802 |

73 coins were traded and 64 of them lost. The five worst and the five best:

| Coin | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| EVAA | 70 | 14 | -1,549 bp | -22.1 bp | -1.88 | 1,396 | -565 | 2,380 |
| AKE | 26 | 3 | -1,005 bp | -38.6 bp | -3.57 | 262 | -382 | 884 |
| SOXL | 23 | 1 | -790 bp | -34.4 bp | -11.13 | 136 | -145 | 782 |
| IRYS | 18 | 3 | -620 bp | -34.5 bp | -4.50 | 212 | -220 | 612 |
| TRUMP | 13 | 0 | -425 bp | -32.7 bp | -9.23 | 27 | 55 | 507 |
| INIT | 19 | 11 | 1,990 bp | 104.7 bp | 1.51 | 2,499 | 183 | 692 |
| IOST | 4 | 3 | 450 bp | 112.4 bp | 0.98 | 358 | 227 | 136 |
| ZETA | 5 | 3 | 369 bp | 73.8 bp | 0.79 | 165 | 373 | 169 |
| BTW | 58 | 17 | 360 bp | 6.2 bp | 0.30 | 2,047 | 285 | 1,972 |
| BULLA | 10 | 5 | 230 bp | 23.1 bp | 0.47 | 308 | 263 | 340 |

Concentration: the most traded coin (EVAA) is 12.8% of the positions; by count the book is 23.0 equal coins. Venue pairs: short mexc / long gate 339, short gate / long mexc 124, short gate / long hyperliquid 33, short hyperliquid / long gate 15, short mexc / long hyperliquid 15, short hyperliquid / long mexc 13, short dydx / long gate 6, short dydx / long mexc 1.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| PEPE | gate / mexc | 2026-12-28 18:00 UTC | 25.3%/yr | 10.9 | 5.0 | 17.0 | -1.1 bp | -18.1 bp |
| BTC | dydx / gate | 2026-12-30 09:00 UTC | 27.5%/yr | 2.3 | 5.8 | 20.0 | -11.9 bp | -31.9 bp |
| MAGMA | mexc / gate | 2026-12-30 20:00 UTC | 301.5%/yr | 44.8 | 35.4 | 17.0 | 63.2 bp | 46.2 bp |
| BANANA | gate / hyperliquid | 2026-12-30 21:00 UTC | 26.3%/yr | 5.0 | -27.7 | 19.5 | -42.2 bp | -61.7 bp |
| STRK | hyperliquid / gate | 2026-12-30 21:00 UTC | 25.3%/yr | 1.4 | 4.2 | 19.5 | -13.9 bp | -33.4 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 293 positions, mean -29.0 bp (t -12.10) against 3.6 bp for the rest (t of the difference -3.57); 9,547 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 1342 (2026-11-04 23:00 UTC to 2026-12-31 00:00 UTC); days archived: 57; added this cycle: 2026-12-30.

Fidelity: the replay of the original rules reproduces 365 of the radar's 365 real positions opened in these hours to the hundredth of a basis point (365 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-12-04 00:00 UTC; later part to 2026-12-31 01:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `original` | nothing: the registered rules | -2.1139% | 182 | 0.3134% | 185 | 180 | 0.37 | 0.0000% | n/a |
| `same-window` | trailing_entry_h=24 | -1.9972% | 190 | 1.4582% | 218 | 214 | 0.90 | 1.1449% | 0.77 |
| `thick-entry` | entry_trailing_apr=0.5, entry_now_apr=0.3 | -0.3622% | 76 | 1.4316% | 112 | 111 | 2.03 | 1.1182% | 3.10 |
| `patient-exit` | exit_now_apr=-1.0 | -1.8161% | 161 | 0.9437% | 160 | 155 | 1.26 | 0.6303% | 1.67 |
| `all-three` | trailing_entry_h=24, entry_trailing_apr=0.5, entry_now_apr=0.3, exit_now_apr=-1.0 | -0.5119% | 101 | 1.6754% | 126 | 122 | 2.62 | 1.3620% | 2.10 |

Candidate, chosen on the earlier part only: `thick-entry` (4 variants compared). **INCONCLUSIVE**: the later part holds 28 days and 111 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: enough days no, enough positions yes, excess over cash no, beats the original yes, costs x1.5 yes, without best coin yes.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
