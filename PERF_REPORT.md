# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $195,232.96، المحقّق -$3,352.65، غير المحقّق -$882.57، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -4.56% من رأس ماله الورقي، 462 صفقة مسكّرة، الرابح منها 83. المطابقة: أكو رقم ما تطابق: شوف القسم المعلّم بالأسفل. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-16 10:17 UTC · perf-1.0.1 · cycles so far: 121

## PROBLEMS THIS CYCLE

- TRND-1: the ledger's open P&L is the last session's open P&L: expected -882.57, found -1414.38
- TRND-1: equity is the start plus realized plus unrealized: expected 195764.78, found 195232.96
- TRND-1: the state file's equity is the last session's: expected 195232.96, found 195764.77
- TRND-1: the state file's P&L is equity less the start: expected -4767.04, found -4235.23
- TRND-1: the open positions' notional is the last session's gross exposure: expected 46594.32, found 46062.52
- TRND-1: leverage is gross exposure over equity: expected 0.2387, found 0.2359

## 1. TRND-1: the trend desk's paper account

**NOT RECONCILED: 6 of 34 checks failed.**

- the ledger's open P&L is the last session's open P&L: expected `-882.57`, found `-1414.38`
- equity is the start plus realized plus unrealized: expected `195764.78`, found `195232.96`
- the state file's equity is the last session's: expected `195232.96`, found `195764.77`
- the state file's P&L is equity less the start: expected `-4767.04`, found `-4235.23`
- the open positions' notional is the last session's gross exposure: expected `46594.32`, found `46062.52`
- leverage is gross exposure over equity: expected `0.2387`, found `0.2359`

Last session: 2026-12-15 16:30 UTC. Paper only: no real money.

| | |
|---|---|
| Initial capital | $200,000.00 |
| Equity now | $195,232.96 |
| **Realized** P&L (closed trades, after every cost) | -$3,352.65 from -$3,319.88 gross |
| **Unrealized** P&L (open trades at the last close: a valuation, not a profit) | -$882.57 |
| Net after all costs (realized plus unrealized) | -$4,767.04 (-2.384%) |
| Open positions | 2 |
| Closed trades | 2: 0 won, 2 lost |
| Win rate | 0.0% |
| Average win / average loss | undefined: no winning trade / -$1,676.33 |
| Profit factor | 0.00 |
| Maximum drawdown, session closes | $8,359.66 |
| Maximum drawdown, inside a day | $8,490.31 |
| Below the peak now | $6,056.14 |
| Gross exposure | $46,594.32, 0.24x the equity |
| Loss if every stop were hit from here | $3,293.89 (limit $8,000.00) |
| Losing days | 17 of 27 |

Trade statistics: sample **insufficient** (2 closed). A ratio over no closed trade does not exist and is not shown as zero.

### Open positions and where the risk sits

| Index | Units | Entry | Mark | Move | Unrealized | Notional | Share of gross | Stop | Loss at the stop from here |
|---|---|---|---|---|---|---|---|---|---|
| GER40 | 0.84 | 26,268.04 | 25,357.57 | -3.47% | -$824.82 | $22,972.28 | 49.3% | 23,633.26 | $1,562.11 |
| UK100 | 1.7 | 10,783.50 | 10,757.20 | -0.24% | -$57.75 | $23,622.04 | 50.7% | 9,968.57 | $1,731.78 |

Concentration: 2 positions, the largest 50.7% of the gross; by size that is 2.0 equal positions, and by risk it is **one**: four equity indices, all long: one risk factor held four times.

### Against a benchmark

| | Since the start | What it is |
|---|---|---|
| The desk | -$4,767.04 | realized plus unrealized, after costs |
| Cash | +$764.38 | 3.875% a year on the starting balance for 36.00 days |
| The same indices bought and held | n/a | after an exit, holding on needs the index's later closes: not in these files |
| The same positions at one times the account | n/a | not computable from these files |

### Month by month, against the $4,000 target (a target, never a quota)

| Month | Days | Net | Of $4,000 |
|---|---|---|---|
| 2026-11 | 16 | -$4,375.51 | -109.4% |
| 2026-12 | 11 | -$391.53 | -9.8% |

## 2. RADAR-1: the funding radar's paper ledger

**Reconciled: 24 of 24 checks hold.** Each compares two routes to the same figure.

Marks from 2026-10-07 20:00 UTC to 2026-12-16 10:00 UTC (69.58 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -9,672.4 | -4.8362% | -$4,836.22 |
| **Unrealized** (open positions at their marks, entry fills paid) | 553.1 | 0.2765% | +$276.55 |
| The book if every open position were closed now | -9,172.8 | -4.5864% | -$4,586.42 |

| | |
|---|---|
| Closed positions | 462: 83 won, 379 lost |
| Win rate | 18.0% |
| Average win / average loss | 75.7 bp / -42.1 bp |
| Profit factor | 0.39 |
| Mean net a position | -20.9 bp (t -6.22) |
| Open positions | 3 of 10 slots; on average 26.5% of the capital was deployed |
| Book P&L | -4.5597% |
| Book excess over cash (3.875%/yr on the capital in use) | -4.7815% |
| Annualised excess on the capital deployed | -95.0%/yr |
| The same with costs x1.5 / x2 | -174.5% / -253.9% |
| Maximum drawdown of the book (hourly marks) | 4.7451% |
| t of the daily excess | -5.12 |
| Best coin, and the book's excess without it | INIT: -5.2073% |

### Where it came from

Funding received **6,688 bp**, price moves between the legs **-463 bp**, fills **-15,898 bp**: net **-9,672 bp**. A position earned 13.5 bp before costs and paid 34.4 bp: the costs are 2.55 times the gross. Half the positions were closed within 3.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 163 | 11 | -5,924 bp | -36.3 bp | -8.07 | 266 | -558 | 5,632 |
| 1 to 6 hours | 152 | 32 | -3,205 bp | -21.1 bp | -3.24 | 2,229 | -219 | 5,215 |
| 6 to 24 hours | 101 | 24 | -845 bp | -8.4 bp | -1.29 | 2,472 | 154 | 3,471 |
| over 3 days | 5 | 2 | -38 bp | -7.7 bp | -0.71 | 168 | -31 | 176 |
| 1 to 3 days | 41 | 14 | 340 bp | 8.3 bp | 0.54 | 1,553 | 191 | 1,404 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_decayed | 139 | 4 | -5,890 bp | -42.4 bp | -12.27 | 228 | -1,304 | 4,814 |
| spread_reversed | 233 | 45 | -4,666 bp | -20.0 bp | -5.41 | 3,565 | -212 | 8,019 |
| rebalance | 90 | 34 | 884 bp | 9.8 bp | 0.77 | 2,895 | 1,054 | 3,065 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 266 | 31 | -7,852 bp | -29.5 bp | -11.31 | 1,710 | -362 | 9,201 |
| 50 to 100%/yr | 103 | 25 | -1,356 bp | -13.2 bp | -1.53 | 1,874 | 279 | 3,509 |
| 100%/yr or more | 93 | 27 | -464 bp | -5.0 bp | -0.44 | 3,104 | -380 | 3,188 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 296 | 56 | -7,533 bp | -25.4 bp | -6.70 | 3,458 | -927 | 10,064 |
| short gate / long mexc | 99 | 18 | -997 bp | -10.1 bp | -1.01 | 2,214 | 155 | 3,366 |
| short gate / long hyperliquid | 26 | 4 | -342 bp | -13.2 bp | -1.29 | 341 | 331 | 1,014 |
| short mexc / long hyperliquid | 11 | 0 | -304 bp | -27.6 bp | -4.70 | 48 | 11 | 363 |
| short hyperliquid / long gate | 12 | 2 | -209 bp | -17.4 bp | -1.02 | 244 | 15 | 468 |
| short hyperliquid / long mexc | 13 | 3 | -140 bp | -10.8 bp | -0.61 | 351 | -61 | 429 |
| short dydx / long gate | 4 | 0 | -112 bp | -28.0 bp | -4.56 | 32 | 16 | 160 |
| short dydx / long mexc | 1 | 0 | -36 bp | -35.7 bp | n/a | 0 | -2 | 34 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| within 6 hours of the coin's previous exit | 319 | 62 | -5,189 bp | -16.3 bp | -3.52 | 5,353 | 402 | 10,944 |
| a first entry, or later | 143 | 21 | -4,483 bp | -31.4 bp | -9.43 | 1,336 | -865 | 4,954 |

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

Concentration: the most traded coin (EVAA) is 15.1% of the positions; by count the book is 20.4 equal coins. Venue pairs: short mexc / long gate 297, short gate / long mexc 100, short gate / long hyperliquid 26, short hyperliquid / long gate 13, short hyperliquid / long mexc 13, short mexc / long hyperliquid 11, short dydx / long gate 4, short dydx / long mexc 1.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| BTW | gate / mexc | 2026-12-13 03:00 UTC | 255.2%/yr | 496.9 | 75.1 | 17.0 | 555.0 bp | 538.0 bp |
| STRK | hyperliquid / gate | 2026-12-15 14:00 UTC | 25.9%/yr | 13.4 | 11.3 | 19.5 | 5.2 bp | -14.3 bp |
| FRAX | mexc / gate | 2026-12-16 08:00 UTC | 78.1%/yr | 2.6 | 7.2 | 17.0 | -7.1 bp | -24.1 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 266 positions, mean -29.5 bp (t -11.31) against -9.3 bp for the rest (t of the difference -2.70); 5,382 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 992 (2026-11-04 23:00 UTC to 2026-12-16 10:00 UTC); days archived: 42; added this cycle: none.

Fidelity: the replay of the original rules reproduces 284 of the radar's 284 real positions opened in these hours to the hundredth of a basis point (284 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-11-27 00:00 UTC; later part to 2026-12-16 11:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `original` | nothing: the registered rules | -0.6765% | 97 | -1.8359% | 189 | 186 | -2.81 | 0.0000% | n/a |
| `same-window` | trailing_entry_h=24 | -0.8515% | 117 | -0.2326% | 184 | 181 | -0.14 | 1.6033% | 1.10 |
| `thick-entry` | entry_trailing_apr=0.5, entry_now_apr=0.3 | 0.0782% | 43 | -0.0876% | 91 | 89 | -0.19 | 1.7483% | 4.33 |
| `patient-exit` | exit_now_apr=-1.0 | -0.3843% | 88 | -1.6213% | 163 | 160 | -2.46 | 0.2146% | 1.87 |
| `all-three` | trailing_entry_h=24, entry_trailing_apr=0.5, entry_now_apr=0.3, exit_now_apr=-1.0 | 0.2068% | 55 | -0.3853% | 107 | 104 | -0.92 | 1.4506% | 3.41 |

Candidate, chosen on the earlier part only: `all-three` (4 variants compared). **INCONCLUSIVE**: the later part holds 20 days and 104 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: enough days no, enough positions yes, excess over cash no, beats the original yes, costs x1.5 no, without best coin no.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
