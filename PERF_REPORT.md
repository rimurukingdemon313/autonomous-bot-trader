# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $196,752.49، المحقّق -$3,352.65، غير المحقّق +$105.15، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -4.10% من رأس ماله الورقي، 380 صفقة مسكّرة، الرابح منها 68. المطابقة: أكو رقم ما تطابق: شوف القسم المعلّم بالأسفل. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-07 00:24 UTC · perf-1.0.1 · cycles so far: 93

## PROBLEMS THIS CYCLE

- RADAR-1: the radar's report prints this closed_positions: expected 380, found 379.0
- RADAR-1: the radar's report prints this book_pnl_pct: expected -4.1041, found -4.0987
- RADAR-1: the radar's report prints this book_excess_pct: expected -4.2825, found -4.2768
- RADAR-1: the radar's report prints this ann_excess_deployed_pct: expected -97.668, found -97.718
- RADAR-1: the radar's report prints this ann_excess_deployed_costs_x1.5_pct: expected -172.417, found -172.409
- RADAR-1: the radar's report prints this ann_excess_deployed_costs_x2_pct: expected -247.165, found -247.1
- RADAR-1: the radar's report prints this book_excess_without_best_coin_pct: expected -4.7082, found -4.7026
- RADAR-1: the radar's report prints this t_excess_daily: expected -5.176, found -5.184
- RADAR-1: the radar's report prints this days: expected 60.17, found 59.96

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

**NOT RECONCILED: 9 of 24 checks failed.**

- the radar's report prints this closed_positions: expected `380`, found `379.0`
- the radar's report prints this book_pnl_pct: expected `-4.1041`, found `-4.0987`
- the radar's report prints this book_excess_pct: expected `-4.2825`, found `-4.2768`
- the radar's report prints this ann_excess_deployed_pct: expected `-97.668`, found `-97.718`
- the radar's report prints this ann_excess_deployed_costs_x1.5_pct: expected `-172.417`, found `-172.409`
- the radar's report prints this ann_excess_deployed_costs_x2_pct: expected `-247.165`, found `-247.1`
- the radar's report prints this book_excess_without_best_coin_pct: expected `-4.7082`, found `-4.7026`
- the radar's report prints this t_excess_daily: expected `-5.176`, found `-5.184`
- the radar's report prints this days: expected `60.17`, found `59.96`

Marks from 2026-10-07 20:00 UTC to 2026-12-07 00:00 UTC (60.17 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -8,207.7 | -4.1038% | -$4,103.84 |
| **Unrealized** (open positions at their marks, entry fills paid) | -0.4 | -0.0002% | -$0.22 |
| The book if every open position were closed now | -8,225.1 | -4.1126% | -$4,112.56 |

| | |
|---|---|
| Closed positions | 380: 68 won, 312 lost |
| Win rate | 17.9% |
| Average win / average loss | 74.9 bp / -42.6 bp |
| Profit factor | 0.38 |
| Mean net a position | -21.6 bp (t -5.71) |
| Open positions | 1 of 10 slots; on average 26.7% of the capital was deployed |
| Book P&L | -4.1041% |
| Book excess over cash (3.875%/yr on the capital in use) | -4.2825% |
| Annualised excess on the capital deployed | -97.7%/yr |
| The same with costs x1.5 / x2 | -172.4% / -247.2% |
| Maximum drawdown of the book (hourly marks) | 4.5280% |
| t of the daily excess | -5.18 |
| Best coin, and the book's excess without it | INIT: -4.7082% |

### Where it came from

Funding received **5,700 bp**, price moves between the legs **-832 bp**, fills **-13,076 bp**: net **-8,208 bp**. A position earned 12.8 bp before costs and paid 34.4 bp: the costs are 2.69 times the gross. Half the positions were closed within 4.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 115 | 7 | -4,492 bp | -39.1 bp | -7.36 | 121 | -627 | 3,986 |
| 1 to 6 hours | 137 | 26 | -3,345 bp | -24.4 bp | -3.65 | 1,785 | -439 | 4,691 |
| 6 to 24 hours | 88 | 20 | -776 bp | -8.8 bp | -1.24 | 2,168 | 84 | 3,029 |
| over 3 days | 5 | 2 | -38 bp | -7.7 bp | -0.71 | 168 | -31 | 176 |
| 1 to 3 days | 35 | 13 | 444 bp | 12.7 bp | 0.71 | 1,458 | 180 | 1,194 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_decayed | 103 | 3 | -4,430 bp | -43.0 bp | -10.42 | 207 | -1,058 | 3,579 |
| spread_reversed | 202 | 38 | -4,262 bp | -21.1 bp | -5.21 | 3,034 | -354 | 6,942 |
| rebalance | 75 | 27 | 485 bp | 6.5 bp | 0.46 | 2,460 | 580 | 2,555 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 223 | 27 | -6,505 bp | -29.2 bp | -11.20 | 1,515 | -316 | 7,705 |
| 50 to 100%/yr | 86 | 18 | -1,659 bp | -19.3 bp | -2.09 | 1,388 | -116 | 2,931 |
| 100%/yr or more | 71 | 23 | -43 bp | -0.6 bp | -0.04 | 2,796 | -400 | 2,440 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 264 | 48 | -6,919 bp | -26.2 bp | -6.66 | 2,956 | -899 | 8,976 |
| short gate / long mexc | 61 | 11 | -519 bp | -8.5 bp | -0.57 | 1,757 | -201 | 2,074 |
| short gate / long hyperliquid | 24 | 4 | -275 bp | -11.5 bp | -1.04 | 339 | 322 | 936 |
| short mexc / long hyperliquid | 7 | 0 | -194 bp | -27.6 bp | -3.28 | 41 | -4 | 231 |
| short hyperliquid / long mexc | 13 | 3 | -140 bp | -10.8 bp | -0.61 | 351 | -61 | 429 |
| short hyperliquid / long gate | 10 | 2 | -139 bp | -13.9 bp | -0.68 | 244 | 8 | 390 |
| short dydx / long gate | 1 | 0 | -23 bp | -22.9 bp | n/a | 13 | 4 | 40 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| within 6 hours of the coin's previous exit | 259 | 49 | -4,741 bp | -18.3 bp | -3.44 | 4,506 | -351 | 8,896 |
| a first entry, or later | 121 | 19 | -3,466 bp | -28.6 bp | -8.62 | 1,194 | -480 | 4,180 |

56 coins were traded and 50 of them lost. The five worst and the five best:

| Coin | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| BTW | 30 | 5 | -1,156 bp | -38.6 bp | -7.58 | 171 | -308 | 1,020 |
| AKE | 26 | 3 | -1,005 bp | -38.6 bp | -3.57 | 262 | -382 | 884 |
| EVAA | 44 | 13 | -760 bp | -17.3 bp | -0.93 | 1,338 | -601 | 1,496 |
| SOXL | 22 | 1 | -755 bp | -34.3 bp | -10.62 | 135 | -142 | 748 |
| IRYS | 18 | 3 | -620 bp | -34.5 bp | -4.50 | 212 | -220 | 612 |
| INIT | 8 | 5 | 861 bp | 107.6 bp | 1.50 | 1,020 | 132 | 291 |
| IOST | 4 | 3 | 450 bp | 112.4 bp | 0.98 | 358 | 227 | 136 |
| BULLA | 10 | 5 | 230 bp | 23.1 bp | 0.47 | 308 | 263 | 340 |
| ACE | 2 | 1 | 127 bp | 63.7 bp | 0.66 | 170 | 23 | 66 |
| RSR | 3 | 3 | 58 bp | 19.4 bp | 1.47 | 67 | 98 | 107 |

Concentration: the most traded coin (EVAA) is 11.5% of the positions; by count the book is 22.9 equal coins. Venue pairs: short mexc / long gate 265, short gate / long mexc 61, short gate / long hyperliquid 24, short hyperliquid / long mexc 13, short hyperliquid / long gate 10, short mexc / long hyperliquid 7, short dydx / long gate 1.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| POWER | mexc / gate | 2026-12-06 22:00 UTC | 45.3%/yr | 4.4 | 12.2 | 17.0 | -0.4 bp | -17.4 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 223 positions, mean -29.2 bp (t -11.20) against -10.8 bp for the rest (t of the difference -2.10); 4,087 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 762 (2026-11-04 23:00 UTC to 2026-12-06 20:00 UTC); days archived: 32; added this cycle: none.

Fidelity: the replay of the original rules reproduces 198 of the radar's 199 real positions opened in these hours to the hundredth of a basis point (199 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-11-22 00:00 UTC; later part to 2026-12-06 21:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `original` | nothing: the registered rules | -0.4067% | 72 | -1.6180% | 129 | 128 | -3.36 | 0.0000% | n/a |
| `same-window` | trailing_entry_h=24 | -0.6391% | 91 | -1.6245% | 137 | 131 | -3.94 | -0.0065% | -0.02 |
| `thick-entry` | entry_trailing_apr=0.5, entry_now_apr=0.3 | 0.0916% | 36 | -0.3243% | 54 | 54 | -0.98 | 1.2937% | 4.57 |
| `patient-exit` | exit_now_apr=-1.0 | -0.1491% | 64 | -1.4657% | 111 | 109 | -2.75 | 0.1523% | 1.89 |
| `all-three` | trailing_entry_h=24, entry_trailing_apr=0.5, entry_now_apr=0.3, exit_now_apr=-1.0 | 0.2428% | 42 | -0.5524% | 75 | 73 | -1.59 | 1.0656% | 6.25 |

Candidate, chosen on the earlier part only: `all-three` (4 variants compared). **INCONCLUSIVE**: the later part holds 15 days and 73 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: enough days no, enough positions yes, excess over cash no, beats the original yes, costs x1.5 no, without best coin no.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
