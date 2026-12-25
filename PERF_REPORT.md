# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $196,948.53، المحقّق -$3,352.65، غير المحقّق +$301.18، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -3.77% من رأس ماله الورقي، 517 صفقة مسكّرة، الرابح منها 99. المطابقة: كل الأرقام تطابقت من مصدرين. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-25 09:17 UTC · perf-1.0.1 · cycles so far: 177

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

Marks from 2026-10-07 20:00 UTC to 2026-12-25 09:00 UTC (78.54 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -7,521.9 | -3.7609% | -$3,760.94 |
| **Unrealized** (open positions at their marks, entry fills paid) | -20.9 | -0.0104% | -$10.44 |
| The book if every open position were closed now | -7,579.8 | -3.7899% | -$3,789.88 |

| | |
|---|---|
| Closed positions | 517: 99 won, 418 lost |
| Win rate | 19.1% |
| Average win / average loss | 103.4 bp / -42.5 bp |
| Profit factor | 0.58 |
| Mean net a position | -14.5 bp (t -3.26) |
| Open positions | 2 of 10 slots; on average 26.1% of the capital was deployed |
| Book P&L | -3.7714% |
| Book excess over cash (3.875%/yr on the capital in use) | -4.0069% |
| Annualised excess on the capital deployed | -71.5%/yr |
| The same with costs x1.5 / x2 | -151.3% / -231.1% |
| Maximum drawdown of the book (hourly marks) | 4.7451% |
| t of the daily excess | -3.32 |
| Best coin, and the book's excess without it | INIT: -4.9934% |

### Where it came from

Funding received **10,079 bp**, price moves between the legs **198 bp**, fills **-17,799 bp**: net **-7,522 bp**. A position earned 19.9 bp before costs and paid 34.4 bp: the costs are 1.73 times the gross. Half the positions were closed within 3.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 180 | 13 | -6,598 bp | -36.7 bp | -8.70 | 273 | -657 | 6,214 |
| 1 to 6 hours | 168 | 36 | -3,588 bp | -21.4 bp | -3.54 | 2,406 | -220 | 5,774 |
| 1 to 3 days | 43 | 14 | 299 bp | 7.0 bp | 0.47 | 1,572 | 198 | 1,471 |
| over 3 days | 6 | 3 | 894 bp | 148.9 bp | 0.95 | 1,035 | 69 | 210 |
| 6 to 24 hours | 120 | 33 | 1,472 bp | 12.3 bp | 0.98 | 4,793 | 809 | 4,130 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_decayed | 147 | 7 | -6,026 bp | -41.0 bp | -12.21 | 257 | -1,198 | 5,085 |
| spread_reversed | 266 | 51 | -5,165 bp | -19.4 bp | -5.37 | 4,209 | -214 | 9,160 |
| rebalance | 104 | 41 | 3,670 bp | 35.3 bp | 1.88 | 5,613 | 1,610 | 3,554 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 287 | 33 | -8,368 bp | -29.2 bp | -11.93 | 1,802 | -250 | 9,919 |
| 50 to 100%/yr | 109 | 26 | -1,409 bp | -12.9 bp | -1.58 | 2,122 | 182 | 3,713 |
| 100%/yr or more | 121 | 40 | 2,255 bp | 18.6 bp | 1.14 | 6,156 | 266 | 4,167 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 322 | 59 | -8,029 bp | -24.9 bp | -7.05 | 3,723 | -804 | 10,948 |
| short hyperliquid / long gate | 13 | 2 | -225 bp | -17.3 bp | -1.10 | 258 | 24 | 507 |
| short hyperliquid / long mexc | 13 | 3 | -140 bp | -10.8 bp | -0.61 | 351 | -61 | 429 |
| short dydx / long gate | 4 | 0 | -112 bp | -28.0 bp | -4.56 | 32 | 16 | 160 |
| short gate / long hyperliquid | 32 | 8 | -37 bp | -1.2 bp | -0.08 | 822 | 389 | 1,248 |
| short dydx / long mexc | 1 | 0 | -36 bp | -35.7 bp | n/a | 0 | -2 | 34 |
| short mexc / long hyperliquid | 15 | 1 | 475 bp | 31.6 bp | 0.40 | 817 | 153 | 495 |
| short gate / long mexc | 117 | 26 | 582 bp | 5.0 bp | 0.38 | 4,077 | 484 | 3,978 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| a first entry, or later | 157 | 24 | -4,796 bp | -30.5 bp | -9.60 | 1,415 | -772 | 5,439 |
| within 6 hours of the coin's previous exit | 360 | 75 | -2,726 bp | -7.6 bp | -1.22 | 8,664 | 970 | 12,360 |

68 coins were traded and 60 of them lost. The five worst and the five best:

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
| BTW | 55 | 15 | 294 bp | 5.4 bp | 0.25 | 2,035 | 130 | 1,870 |
| BULLA | 10 | 5 | 230 bp | 23.1 bp | 0.47 | 308 | 263 | 340 |

Concentration: the most traded coin (EVAA) is 13.5% of the positions; by count the book is 21.8 equal coins. Venue pairs: short mexc / long gate 323, short gate / long mexc 117, short gate / long hyperliquid 32, short mexc / long hyperliquid 15, short hyperliquid / long gate 13, short hyperliquid / long mexc 13, short dydx / long gate 5, short dydx / long mexc 1.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| BTC | dydx / gate | 2026-12-23 00:00 UTC | 27.0%/yr | 26.1 | -7.8 | 20.0 | -1.7 bp | -21.7 bp |
| WLD | mexc / gate | 2026-12-25 03:00 UTC | 25.7%/yr | 1.7 | -3.8 | 17.0 | -19.2 bp | -36.2 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 287 positions, mean -29.2 bp (t -11.93) against 3.7 bp for the rest (t of the difference -3.37); 9,423 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 1207 (2026-11-04 23:00 UTC to 2026-12-25 09:00 UTC); days archived: 51; added this cycle: 2026-12-24.

Fidelity: the replay of the original rules reproduces 338 of the radar's 338 real positions opened in these hours to the hundredth of a basis point (338 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-12-01 00:00 UTC; later part to 2026-12-25 10:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `original` | nothing: the registered rules | -1.2736% | 130 | -0.4725% | 210 | 208 | -0.49 | 0.0000% | n/a |
| `same-window` | trailing_entry_h=24 | -1.3279% | 148 | 0.6874% | 221 | 218 | 0.41 | 1.1600% | 0.78 |
| `thick-entry` | entry_trailing_apr=0.5, entry_now_apr=0.3 | 0.0089% | 48 | 1.0327% | 120 | 120 | 1.34 | 1.5052% | 3.76 |
| `patient-exit` | exit_now_apr=-1.0 | -0.9637% | 115 | 0.1338% | 182 | 180 | 0.15 | 0.6063% | 1.62 |
| `all-three` | trailing_entry_h=24, entry_trailing_apr=0.5, entry_now_apr=0.3, exit_now_apr=-1.0 | -0.0358% | 71 | 1.0016% | 128 | 126 | 1.54 | 1.4741% | 2.45 |

Candidate, chosen on the earlier part only: `thick-entry` (4 variants compared). **INCONCLUSIVE**: the later part holds 25 days and 120 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: enough days no, enough positions yes, excess over cash no, beats the original yes, costs x1.5 no, without best coin yes.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
