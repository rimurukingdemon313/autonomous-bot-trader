# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $196,948.53، المحقّق -$3,352.65، غير المحقّق +$301.18، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -3.87% من رأس ماله الورقي، 529 صفقة مسكّرة، الرابح منها 102. المطابقة: كل الأرقام تطابقت من مصدرين. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-28 22:43 UTC · perf-1.0.1 · cycles so far: 198

## 1. TRND-1: the trend desk's paper account

**Reconciled: 34 of 34 checks hold.** Each compares two routes to the same figure.

Last session: 2026-12-23 21:00 UTC. Paper only: no real money.

| | |
|---|---|
| Initial capital | $200,000.00 |
| Equity now | $196,948.53 |
| **Realized** P&L (closed trades, after every cost) | -$3,352.65 from -$3,319.88 gross |
| **Unrealized** P&L (open trades at the last close: a valuation, not a profit) | +$301.18 |
| Net after all costs (realized plus unrealized) | -$3,051.47 (-1.526%) |
| Open positions | 2 |
| Closed trades | 2: 0 won, 2 lost |
| Win rate | 0.0% |
| Average win / average loss | undefined: no winning trade / -$1,676.33 |
| Profit factor | 0.00 |
| Maximum drawdown, session closes | $8,359.66 |
| Maximum drawdown, inside a day | $8,490.31 |
| Below the peak now | $4,340.57 |
| Gross exposure | $47,350.29, 0.24x the equity |
| Loss if every stop were hit from here | $2,839.36 (limit $8,000.00) |
| Losing days | 18 of 33 |

Trade statistics: sample **insufficient** (2 closed). A ratio over no closed trade does not exist and is not shown as zero.

### Open positions and where the risk sits

| Index | Units | Entry | Mark | Move | Unrealized | Notional | Share of gross | Stop | Loss at the stop from here |
|---|---|---|---|---|---|---|---|---|---|
| GER40 | 0.84 | 26,268.04 | 26,304.87 | 0.14% | +$33.12 | $23,657.48 | 50.0% | 24,727.28 | $1,418.82 |
| UK100 | 1.7 | 10,783.50 | 10,906.90 | 1.14% | +$268.06 | $23,692.81 | 50.0% | 10,252.96 | $1,420.54 |

Concentration: 2 positions, the largest 50.0% of the gross; by size that is 2.0 equal positions, and by risk it is **one**: four equity indices, all long: one risk factor held four times.

### Against a benchmark

| | Since the start | What it is |
|---|---|---|
| The desk | -$3,051.47 | realized plus unrealized, after costs |
| Cash | +$938.23 | 3.875% a year on the starting balance for 44.19 days |
| The same indices bought and held | n/a | after an exit, holding on needs the index's later closes: not in these files |
| The same positions at one times the account | n/a | not computable from these files |

### Month by month, against the $4,000 target (a target, never a quota)

| Month | Days | Net | Of $4,000 |
|---|---|---|---|
| 2026-11 | 16 | -$4,375.51 | -109.4% |
| 2026-12 | 17 | +$1,324.04 | 33.1% |

## 2. RADAR-1: the funding radar's paper ledger

**Reconciled: 24 of 24 checks hold.** Each compares two routes to the same figure.

Marks from 2026-10-07 20:00 UTC to 2026-12-28 22:00 UTC (82.08 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -7,685.8 | -3.8429% | -$3,842.92 |
| **Unrealized** (open positions at their marks, entry fills paid) | -57.0 | -0.0285% | -$28.49 |
| The book if every open position were closed now | -7,810.8 | -3.9054% | -$3,905.41 |

| | |
|---|---|
| Closed positions | 529: 102 won, 427 lost |
| Win rate | 19.3% |
| Average win / average loss | 101.3 bp / -42.2 bp |
| Profit factor | 0.57 |
| Mean net a position | -14.5 bp (t -3.33) |
| Open positions | 4 of 10 slots; on average 25.5% of the capital was deployed |
| Book P&L | -3.8714% |
| Book excess over cash (3.875%/yr on the capital in use) | -4.1269% |
| Annualised excess on the capital deployed | -72.2%/yr |
| The same with costs x1.5 / x2 | -152.5% / -232.7% |
| Maximum drawdown of the book (hourly marks) | 4.7451% |
| t of the daily excess | -3.40 |
| Best coin, and the book's excess without it | INIT: -5.1134% |

### Where it came from

Funding received **10,153 bp**, price moves between the legs **374 bp**, fills **-18,213 bp**: net **-7,686 bp**. A position earned 19.9 bp before costs and paid 34.4 bp: the costs are 1.73 times the gross. Half the positions were closed within 3.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 185 | 14 | -6,683 bp | -36.1 bp | -8.73 | 273 | -572 | 6,384 |
| 1 to 6 hours | 172 | 37 | -3,652 bp | -21.2 bp | -3.60 | 2,432 | -174 | 5,910 |
| 1 to 3 days | 44 | 14 | 275 bp | 6.3 bp | 0.44 | 1,578 | 202 | 1,505 |
| over 3 days | 7 | 3 | 884 bp | 126.2 bp | 0.94 | 1,066 | 68 | 250 |
| 6 to 24 hours | 121 | 34 | 1,490 bp | 12.3 bp | 0.99 | 4,805 | 850 | 4,164 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_decayed | 148 | 7 | -6,062 bp | -41.0 bp | -12.28 | 257 | -1,200 | 5,119 |
| spread_reversed | 277 | 54 | -5,293 bp | -19.1 bp | -5.48 | 4,282 | -36 | 9,540 |
| rebalance | 104 | 41 | 3,670 bp | 35.3 bp | 1.88 | 5,613 | 1,610 | 3,554 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 289 | 33 | -8,402 bp | -29.1 bp | -11.97 | 1,839 | -247 | 9,993 |
| 50 to 100%/yr | 116 | 27 | -1,605 bp | -13.8 bp | -1.80 | 2,146 | 200 | 3,951 |
| 100%/yr or more | 124 | 42 | 2,321 bp | 18.7 bp | 1.18 | 6,168 | 421 | 4,269 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 331 | 60 | -8,260 bp | -25.0 bp | -7.25 | 3,752 | -758 | 11,254 |
| short hyperliquid / long gate | 13 | 2 | -225 bp | -17.3 bp | -1.10 | 258 | 24 | 507 |
| short hyperliquid / long mexc | 13 | 3 | -140 bp | -10.8 bp | -0.61 | 351 | -61 | 429 |
| short dydx / long gate | 5 | 0 | -122 bp | -24.4 bp | -4.07 | 63 | 15 | 200 |
| short gate / long hyperliquid | 32 | 8 | -37 bp | -1.2 bp | -0.08 | 822 | 389 | 1,248 |
| short dydx / long mexc | 1 | 0 | -36 bp | -35.7 bp | n/a | 0 | -2 | 34 |
| short mexc / long hyperliquid | 15 | 1 | 475 bp | 31.6 bp | 0.40 | 817 | 153 | 495 |
| short gate / long mexc | 119 | 28 | 659 bp | 5.5 bp | 0.43 | 4,090 | 615 | 4,046 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| a first entry, or later | 163 | 26 | -4,804 bp | -29.5 bp | -9.40 | 1,467 | -623 | 5,649 |
| within 6 hours of the coin's previous exit | 366 | 76 | -2,881 bp | -7.9 bp | -1.28 | 8,686 | 997 | 12,564 |

71 coins were traded and 63 of them lost. The five worst and the five best:

| Coin | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| EVAA | 70 | 14 | -1,549 bp | -22.1 bp | -1.88 | 1,396 | -565 | 2,380 |
| AKE | 26 | 3 | -1,005 bp | -38.6 bp | -3.57 | 262 | -382 | 884 |
| SOXL | 22 | 1 | -755 bp | -34.3 bp | -10.62 | 135 | -142 | 748 |
| IRYS | 18 | 3 | -620 bp | -34.5 bp | -4.50 | 212 | -220 | 612 |
| TRUMP | 13 | 0 | -425 bp | -32.7 bp | -9.23 | 27 | 55 | 507 |
| INIT | 19 | 11 | 1,990 bp | 104.7 bp | 1.51 | 2,499 | 183 | 692 |
| IOST | 4 | 3 | 450 bp | 112.4 bp | 0.98 | 358 | 227 | 136 |
| ZETA | 5 | 3 | 369 bp | 73.8 bp | 0.79 | 165 | 373 | 169 |
| BTW | 58 | 17 | 360 bp | 6.2 bp | 0.30 | 2,047 | 285 | 1,972 |
| BULLA | 10 | 5 | 230 bp | 23.1 bp | 0.47 | 308 | 263 | 340 |

Concentration: the most traded coin (EVAA) is 13.1% of the positions; by count the book is 22.1 equal coins. Venue pairs: short mexc / long gate 332, short gate / long mexc 122, short gate / long hyperliquid 32, short mexc / long hyperliquid 15, short hyperliquid / long gate 13, short hyperliquid / long mexc 13, short dydx / long gate 5, short dydx / long mexc 1.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| PEPE | gate / mexc | 2026-12-28 18:00 UTC | 25.3%/yr | 1.1 | -7.0 | 17.0 | -23.0 bp | -40.0 bp |
| MAGMA | mexc / gate | 2026-12-28 19:00 UTC | 94.5%/yr | 2.9 | 22.4 | 17.0 | 8.2 bp | -8.8 bp |
| KORU | gate / mexc | 2026-12-28 21:00 UTC | 76.6%/yr | 0.4 | -4.9 | 17.0 | -21.5 bp | -38.5 bp |
| SOXS | gate / mexc | 2026-12-28 21:00 UTC | 25.9%/yr | 1.8 | -5.6 | 17.0 | -20.7 bp | -37.7 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 289 positions, mean -29.1 bp (t -11.97) against 3.0 bp for the rest (t of the difference -3.42); 9,263 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 1292 (2026-11-04 23:00 UTC to 2026-12-28 22:00 UTC); days archived: 54; added this cycle: none.

Fidelity: the replay of the original rules reproduces 352 of the radar's 352 real positions opened in these hours to the hundredth of a basis point (352 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-12-03 00:00 UTC; later part to 2026-12-28 23:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `original` | nothing: the registered rules | -1.7656% | 166 | -0.0849% | 188 | 184 | -0.09 | 0.0000% | n/a |
| `same-window` | trailing_entry_h=24 | -1.5897% | 174 | 0.7779% | 218 | 211 | 0.47 | 0.8628% | 0.58 |
| `thick-entry` | entry_trailing_apr=0.5, entry_now_apr=0.3 | -0.1074% | 66 | 1.0758% | 114 | 112 | 1.40 | 1.1607% | 3.25 |
| `patient-exit` | exit_now_apr=-1.0 | -1.4815% | 148 | 0.5273% | 161 | 157 | 0.64 | 0.6123% | 1.63 |
| `all-three` | trailing_entry_h=24, entry_trailing_apr=0.5, entry_now_apr=0.3, exit_now_apr=-1.0 | -0.2727% | 91 | 1.1075% | 121 | 118 | 1.77 | 1.1924% | 1.98 |

Candidate, chosen on the earlier part only: `thick-entry` (4 variants compared). **INCONCLUSIVE**: the later part holds 26 days and 112 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: enough days no, enough positions yes, excess over cash no, beats the original yes, costs x1.5 no, without best coin yes.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
