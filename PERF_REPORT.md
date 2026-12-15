# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $195,790.55، المحقّق -$3,352.65، غير المحقّق -$856.79، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -4.54% من رأس ماله الورقي، 454 صفقة مسكّرة، الرابح منها 81. المطابقة: كل الأرقام تطابقت من مصدرين. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-15 14:17 UTC · perf-1.0.1 · cycles so far: 119

## 1. TRND-1: the trend desk's paper account

**Reconciled: 34 of 34 checks hold.** Each compares two routes to the same figure.

Last session: 2026-12-11 21:00 UTC. Paper only: no real money.

| | |
|---|---|
| Initial capital | $200,000.00 |
| Equity now | $195,790.55 |
| **Realized** P&L (closed trades, after every cost) | -$3,352.65 from -$3,319.88 gross |
| **Unrealized** P&L (open trades at the last close: a valuation, not a profit) | -$856.79 |
| Net after all costs (realized plus unrealized) | -$4,209.45 (-2.105%) |
| Open positions | 2 |
| Closed trades | 2: 0 won, 2 lost |
| Win rate | 0.0% |
| Average win / average loss | undefined: no winning trade / -$1,676.33 |
| Profit factor | 0.00 |
| Maximum drawdown, session closes | $8,359.66 |
| Maximum drawdown, inside a day | $8,490.31 |
| Below the peak now | $5,498.55 |
| Gross exposure | $47,100.63, 0.24x the equity |
| Loss if every stop were hit from here | $2,824.35 (limit $8,000.00) |
| Losing days | 15 of 25 |

Trade statistics: sample **insufficient** (2 closed). A ratio over no closed trade does not exist and is not shown as zero.

### Open positions and where the risk sits

| Index | Units | Entry | Mark | Move | Unrealized | Notional | Share of gross | Stop | Loss at the stop from here |
|---|---|---|---|---|---|---|---|---|---|
| GER40 | 0.84 | 26,268.04 | 25,314.85 | -3.63% | -$872.10 | $23,161.39 | 49.2% | 23,796.66 | $1,389.04 |
| UK100 | 1.7 | 10,783.50 | 10,790.40 | 0.06% | +$15.31 | $23,939.24 | 50.8% | 10,143.45 | $1,435.30 |

Concentration: 2 positions, the largest 50.8% of the gross; by size that is 2.0 equal positions, and by risk it is **one**: four equity indices, all long: one risk factor held four times.

### Against a benchmark

| | Since the start | What it is |
|---|---|---|
| The desk | -$4,209.45 | realized plus unrealized, after costs |
| Cash | +$683.43 | 3.875% a year on the starting balance for 32.19 days |
| The same indices bought and held | n/a | after an exit, holding on needs the index's later closes: not in these files |
| The same positions at one times the account | n/a | not computable from these files |

### Month by month, against the $4,000 target (a target, never a quota)

| Month | Days | Net | Of $4,000 |
|---|---|---|---|
| 2026-11 | 16 | -$4,375.51 | -109.4% |
| 2026-12 | 9 | +$166.06 | 4.2% |

## 2. RADAR-1: the funding radar's paper ledger

**Reconciled: 24 of 24 checks hold.** Each compares two routes to the same figure.

Marks from 2026-10-07 20:00 UTC to 2026-12-15 14:00 UTC (68.75 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -9,509.4 | -4.7547% | -$4,754.68 |
| **Unrealized** (open positions at their marks, entry fills paid) | 431.2 | 0.2156% | +$215.59 |
| The book if every open position were closed now | -9,114.7 | -4.5573% | -$4,557.33 |

| | |
|---|---|
| Closed positions | 454: 81 won, 373 lost |
| Win rate | 17.8% |
| Average win / average loss | 77.0 bp / -42.2 bp |
| Profit factor | 0.40 |
| Mean net a position | -20.9 bp (t -6.13) |
| Open positions | 2 of 10 slots; on average 26.5% of the capital was deployed |
| Book P&L | -4.5391% |
| Book excess over cash (3.875%/yr on the capital in use) | -4.7499% |
| Annualised excess on the capital deployed | -95.6%/yr |
| The same with costs x1.5 / x2 | -174.5% / -253.5% |
| Maximum drawdown of the book (hourly marks) | 4.7451% |
| t of the daily excess | -5.14 |
| Best coin, and the book's excess without it | INIT: -5.1757% |

### Where it came from

Funding received **6,685 bp**, price moves between the legs **-568 bp**, fills **-15,626 bp**: net **-9,509 bp**. A position earned 13.5 bp before costs and paid 34.4 bp: the costs are 2.55 times the gross. Half the positions were closed within 3.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 157 | 10 | -5,726 bp | -36.5 bp | -7.84 | 271 | -569 | 5,428 |
| 1 to 6 hours | 150 | 31 | -3,240 bp | -21.6 bp | -3.28 | 2,221 | -314 | 5,147 |
| 6 to 24 hours | 101 | 24 | -845 bp | -8.4 bp | -1.29 | 2,472 | 154 | 3,471 |
| over 3 days | 5 | 2 | -38 bp | -7.7 bp | -0.71 | 168 | -31 | 176 |
| 1 to 3 days | 41 | 14 | 340 bp | 8.3 bp | 0.54 | 1,553 | 191 | 1,404 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_decayed | 139 | 4 | -5,890 bp | -42.4 bp | -12.27 | 228 | -1,304 | 4,814 |
| spread_reversed | 225 | 43 | -4,503 bp | -20.0 bp | -5.25 | 3,562 | -318 | 7,747 |
| rebalance | 90 | 34 | 884 bp | 9.8 bp | 0.77 | 2,895 | 1,054 | 3,065 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 266 | 31 | -7,852 bp | -29.5 bp | -11.31 | 1,710 | -362 | 9,201 |
| 50 to 100%/yr | 102 | 25 | -1,295 bp | -12.7 bp | -1.46 | 1,874 | 305 | 3,475 |
| 100%/yr or more | 86 | 25 | -362 bp | -4.2 bp | -0.34 | 3,100 | -512 | 2,950 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 288 | 54 | -7,370 bp | -25.6 bp | -6.58 | 3,454 | -1,032 | 9,792 |
| short gate / long mexc | 99 | 18 | -997 bp | -10.1 bp | -1.01 | 2,214 | 155 | 3,366 |
| short gate / long hyperliquid | 26 | 4 | -342 bp | -13.2 bp | -1.29 | 341 | 331 | 1,014 |
| short mexc / long hyperliquid | 11 | 0 | -304 bp | -27.6 bp | -4.70 | 48 | 11 | 363 |
| short hyperliquid / long gate | 12 | 2 | -209 bp | -17.4 bp | -1.02 | 244 | 15 | 468 |
| short hyperliquid / long mexc | 13 | 3 | -140 bp | -10.8 bp | -0.61 | 351 | -61 | 429 |
| short dydx / long gate | 4 | 0 | -112 bp | -28.0 bp | -4.56 | 32 | 16 | 160 |
| short dydx / long mexc | 1 | 0 | -36 bp | -35.7 bp | n/a | 0 | -2 | 34 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| within 6 hours of the coin's previous exit | 312 | 60 | -5,087 bp | -16.3 bp | -3.46 | 5,349 | 270 | 10,706 |
| a first entry, or later | 142 | 21 | -4,423 bp | -31.1 bp | -9.32 | 1,336 | -838 | 4,920 |

62 coins were traded and 55 of them lost. The five worst and the five best:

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

Concentration: the most traded coin (EVAA) is 15.4% of the positions; by count the book is 19.9 equal coins. Venue pairs: short mexc / long gate 288, short gate / long mexc 100, short gate / long hyperliquid 26, short hyperliquid / long gate 13, short hyperliquid / long mexc 13, short mexc / long hyperliquid 11, short dydx / long gate 4, short dydx / long mexc 1.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| BTW | gate / mexc | 2026-12-13 03:00 UTC | 255.2%/yr | 417.9 | 49.8 | 17.0 | 450.7 bp | 433.7 bp |
| STRK | hyperliquid / gate | 2026-12-15 14:00 UTC | 25.9%/yr | 0.0 | 0.0 | 19.5 | -19.5 bp | -39.0 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 266 positions, mean -29.5 bp (t -11.31) against -8.8 bp for the rest (t of the difference -2.67); 5,508 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 972 (2026-11-04 23:00 UTC to 2026-12-15 14:00 UTC); days archived: 41; added this cycle: none.

Fidelity: the replay of the original rules reproduces 275 of the radar's 275 real positions opened in these hours to the hundredth of a basis point (275 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-11-26 00:00 UTC; later part to 2026-12-15 15:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `original` | nothing: the registered rules | -0.6618% | 97 | -1.8275% | 180 | 178 | -2.83 | 0.0000% | n/a |
| `same-window` | trailing_entry_h=24 | -0.8384% | 113 | -0.2058% | 179 | 175 | -0.13 | 1.6218% | 1.12 |
| `thick-entry` | entry_trailing_apr=0.5, entry_now_apr=0.3 | 0.0782% | 43 | -0.0835% | 83 | 82 | -0.19 | 1.7441% | 4.30 |
| `patient-exit` | exit_now_apr=-1.0 | -0.3738% | 88 | -1.6287% | 155 | 153 | -2.48 | 0.1988% | 2.03 |
| `all-three` | trailing_entry_h=24, entry_trailing_apr=0.5, entry_now_apr=0.3, exit_now_apr=-1.0 | 0.2329% | 52 | -0.4061% | 101 | 100 | -0.97 | 1.4214% | 3.40 |

Candidate, chosen on the earlier part only: `all-three` (4 variants compared). **INCONCLUSIVE**: the later part holds 20 days and 100 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: enough days no, enough positions yes, excess over cash no, beats the original yes, costs x1.5 no, without best coin no.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
