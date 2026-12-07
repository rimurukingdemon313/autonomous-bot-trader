# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $196,752.49، المحقّق -$3,352.65، غير المحقّق +$105.15، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -4.20% من رأس ماله الورقي، 387 صفقة مسكّرة، الرابح منها 69. المطابقة: أكو رقم ما تطابق: شوف القسم المعلّم بالأسفل. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-07 11:17 UTC · perf-1.0.1 · cycles so far: 95

## PROBLEMS THIS CYCLE

- RADAR-1: the radar's report prints this closed_positions: expected 387, found 379.0
- RADAR-1: the radar's report prints this open_positions: expected 3, found 1.0
- RADAR-1: the radar's report prints this book_pnl_pct: expected -4.204, found -4.0987
- RADAR-1: the radar's report prints this book_excess_pct: expected -4.4001, found -4.2768
- RADAR-1: the radar's report prints this ann_excess_deployed_pct: expected -99.805, found -97.718
- RADAR-1: the radar's report prints this ann_excess_deployed_costs_x1.5_pct: expected -175.865, found -172.409
- RADAR-1: the radar's report prints this ann_excess_deployed_costs_x2_pct: expected -251.925, found -247.1
- RADAR-1: the radar's report prints this book_excess_without_best_coin_pct: expected -4.8258, found -4.7026
- RADAR-1: the radar's report prints this t_excess_daily: expected -5.312, found -5.184
- RADAR-1: the radar's report prints this days: expected 60.62, found 59.96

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

**NOT RECONCILED: 10 of 24 checks failed.**

- the radar's report prints this closed_positions: expected `387`, found `379.0`
- the radar's report prints this open_positions: expected `3`, found `1.0`
- the radar's report prints this book_pnl_pct: expected `-4.204`, found `-4.0987`
- the radar's report prints this book_excess_pct: expected `-4.4001`, found `-4.2768`
- the radar's report prints this ann_excess_deployed_pct: expected `-99.805`, found `-97.718`
- the radar's report prints this ann_excess_deployed_costs_x1.5_pct: expected `-175.865`, found `-172.409`
- the radar's report prints this ann_excess_deployed_costs_x2_pct: expected `-251.925`, found `-247.1`
- the radar's report prints this book_excess_without_best_coin_pct: expected `-4.8258`, found `-4.7026`
- the radar's report prints this t_excess_daily: expected `-5.312`, found `-5.184`
- the radar's report prints this days: expected `60.62`, found `59.96`

Marks from 2026-10-07 20:00 UTC to 2026-12-07 11:00 UTC (60.62 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -8,380.6 | -4.1903% | -$4,190.30 |
| **Unrealized** (open positions at their marks, entry fills paid) | -27.4 | -0.0137% | -$13.68 |
| The book if every open position were closed now | -8,458.5 | -4.2292% | -$4,229.23 |

| | |
|---|---|
| Closed positions | 387: 69 won, 318 lost |
| Win rate | 17.8% |
| Average win / average loss | 73.9 bp / -42.4 bp |
| Profit factor | 0.38 |
| Mean net a position | -21.7 bp (t -5.82) |
| Open positions | 3 of 10 slots; on average 26.7% of the capital was deployed |
| Book P&L | -4.2040% |
| Book excess over cash (3.875%/yr on the capital in use) | -4.4001% |
| Annualised excess on the capital deployed | -99.8%/yr |
| The same with costs x1.5 / x2 | -175.9% / -251.9% |
| Maximum drawdown of the book (hourly marks) | 4.5280% |
| t of the daily excess | -5.31 |
| Best coin, and the book's excess without it | INIT: -4.8258% |

### Where it came from

Funding received **5,704 bp**, price moves between the legs **-772 bp**, fills **-13,312 bp**: net **-8,381 bp**. A position earned 12.7 bp before costs and paid 34.4 bp: the costs are 2.70 times the gross. Half the positions were closed within 3.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 121 | 8 | -4,632 bp | -38.3 bp | -7.54 | 124 | -567 | 4,189 |
| 1 to 6 hours | 138 | 26 | -3,378 bp | -24.5 bp | -3.69 | 1,785 | -439 | 4,724 |
| 6 to 24 hours | 88 | 20 | -776 bp | -8.8 bp | -1.24 | 2,168 | 84 | 3,029 |
| over 3 days | 5 | 2 | -38 bp | -7.7 bp | -0.71 | 168 | -31 | 176 |
| 1 to 3 days | 35 | 13 | 444 bp | 12.7 bp | 0.71 | 1,458 | 180 | 1,194 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_decayed | 107 | 4 | -4,518 bp | -42.2 bp | -10.47 | 208 | -1,011 | 3,715 |
| spread_reversed | 205 | 38 | -4,348 bp | -21.2 bp | -5.31 | 3,036 | -342 | 7,042 |
| rebalance | 75 | 27 | 485 bp | 6.5 bp | 0.46 | 2,460 | 580 | 2,555 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 227 | 27 | -6,661 bp | -29.3 bp | -11.43 | 1,518 | -340 | 7,839 |
| 50 to 100%/yr | 86 | 18 | -1,659 bp | -19.3 bp | -2.09 | 1,388 | -116 | 2,931 |
| 100%/yr or more | 74 | 24 | -60 bp | -0.8 bp | -0.06 | 2,798 | -316 | 2,542 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 265 | 48 | -6,990 bp | -26.4 bp | -6.72 | 2,956 | -936 | 9,010 |
| short gate / long mexc | 65 | 12 | -568 bp | -8.7 bp | -0.62 | 1,758 | -116 | 2,210 |
| short gate / long hyperliquid | 24 | 4 | -275 bp | -11.5 bp | -1.04 | 339 | 322 | 936 |
| short mexc / long hyperliquid | 9 | 0 | -246 bp | -27.4 bp | -4.20 | 43 | 7 | 297 |
| short hyperliquid / long mexc | 13 | 3 | -140 bp | -10.8 bp | -0.61 | 351 | -61 | 429 |
| short hyperliquid / long gate | 10 | 2 | -139 bp | -13.9 bp | -0.68 | 244 | 8 | 390 |
| short dydx / long gate | 1 | 0 | -23 bp | -22.9 bp | n/a | 13 | 4 | 40 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| within 6 hours of the coin's previous exit | 262 | 49 | -4,788 bp | -18.3 bp | -3.47 | 4,509 | -300 | 8,997 |
| a first entry, or later | 125 | 20 | -3,593 bp | -28.7 bp | -8.85 | 1,195 | -473 | 4,315 |

56 coins were traded and 50 of them lost. The five worst and the five best:

| Coin | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| BTW | 31 | 5 | -1,227 bp | -39.6 bp | -7.88 | 171 | -344 | 1,054 |
| AKE | 26 | 3 | -1,005 bp | -38.6 bp | -3.57 | 262 | -382 | 884 |
| EVAA | 47 | 14 | -776 bp | -16.5 bp | -0.95 | 1,339 | -517 | 1,598 |
| SOXL | 22 | 1 | -755 bp | -34.3 bp | -10.62 | 135 | -142 | 748 |
| IRYS | 18 | 3 | -620 bp | -34.5 bp | -4.50 | 212 | -220 | 612 |
| INIT | 8 | 5 | 861 bp | 107.6 bp | 1.50 | 1,020 | 132 | 291 |
| IOST | 4 | 3 | 450 bp | 112.4 bp | 0.98 | 358 | 227 | 136 |
| BULLA | 10 | 5 | 230 bp | 23.1 bp | 0.47 | 308 | 263 | 340 |
| ACE | 2 | 1 | 127 bp | 63.7 bp | 0.66 | 170 | 23 | 66 |
| RSR | 3 | 3 | 58 bp | 19.4 bp | 1.47 | 67 | 98 | 107 |

Concentration: the most traded coin (EVAA) is 12.3% of the positions; by count the book is 22.4 equal coins. Venue pairs: short mexc / long gate 266, short gate / long mexc 66, short gate / long hyperliquid 24, short hyperliquid / long mexc 13, short hyperliquid / long gate 10, short mexc / long hyperliquid 10, short dydx / long gate 1.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| POWER | mexc / gate | 2026-12-06 22:00 UTC | 45.3%/yr | 19.2 | -3.5 | 17.0 | -1.3 bp | -18.3 bp |
| STRK | mexc / hyperliquid | 2026-12-07 10:00 UTC | 32.1%/yr | 0.5 | 7.0 | 16.5 | -9.0 bp | -25.5 bp |
| EVAA | gate / mexc | 2026-12-07 11:00 UTC | 1,807.9%/yr | 0.0 | 0.0 | 17.0 | -17.0 bp | -34.0 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 227 positions, mean -29.3 bp (t -11.43) against -10.7 bp for the rest (t of the difference -2.17); 4,222 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 777 (2026-11-04 23:00 UTC to 2026-12-07 11:00 UTC); days archived: 33; added this cycle: none.

Fidelity: the replay of the original rules reproduces 209 of the radar's 209 real positions opened in these hours to the hundredth of a basis point (209 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-11-22 00:00 UTC; later part to 2026-12-07 12:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `original` | nothing: the registered rules | -0.4067% | 72 | -1.7258% | 139 | 136 | -3.60 | 0.0000% | n/a |
| `same-window` | trailing_entry_h=24 | -0.6391% | 91 | -1.6656% | 141 | 137 | -4.00 | 0.0602% | 0.19 |
| `thick-entry` | entry_trailing_apr=0.5, entry_now_apr=0.3 | 0.0916% | 36 | -0.3429% | 58 | 57 | -1.04 | 1.3828% | 4.91 |
| `patient-exit` | exit_now_apr=-1.0 | -0.1491% | 64 | -1.5356% | 119 | 114 | -2.89 | 0.1902% | 2.24 |
| `all-three` | trailing_entry_h=24, entry_trailing_apr=0.5, entry_now_apr=0.3, exit_now_apr=-1.0 | 0.2428% | 42 | -0.5695% | 77 | 74 | -1.64 | 1.1563% | 6.83 |

Candidate, chosen on the earlier part only: `all-three` (4 variants compared). **INCONCLUSIVE**: the later part holds 16 days and 74 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: enough days no, enough positions yes, excess over cash no, beats the original yes, costs x1.5 no, without best coin no.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
