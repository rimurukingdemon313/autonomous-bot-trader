# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $196,146.72، المحقّق -$3,352.65، غير المحقّق -$500.63، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -4.27% من رأس ماله الورقي، 507 صفقة مسكّرة، الرابح منها 94. المطابقة: كل الأرقام تطابقت من مصدرين. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-22 19:28 UTC · perf-1.0.1 · cycles so far: 162

## 1. TRND-1: the trend desk's paper account

**Reconciled: 34 of 34 checks hold.** Each compares two routes to the same figure.

Last session: 2026-12-21 21:00 UTC. Paper only: no real money.

| | |
|---|---|
| Initial capital | $200,000.00 |
| Equity now | $196,146.72 |
| **Realized** P&L (closed trades, after every cost) | -$3,352.65 from -$3,319.88 gross |
| **Unrealized** P&L (open trades at the last close: a valuation, not a profit) | -$500.63 |
| Net after all costs (realized plus unrealized) | -$3,853.28 (-1.927%) |
| Open positions | 2 |
| Closed trades | 2: 0 won, 2 lost |
| Win rate | 0.0% |
| Average win / average loss | undefined: no winning trade / -$1,676.33 |
| Profit factor | 0.00 |
| Maximum drawdown, session closes | $8,359.66 |
| Maximum drawdown, inside a day | $8,490.31 |
| Below the peak now | $5,142.38 |
| Gross exposure | $46,627.51, 0.24x the equity |
| Loss if every stop were hit from here | $2,796.00 (limit $8,000.00) |
| Losing days | 18 of 31 |

Trade statistics: sample **insufficient** (2 closed). A ratio over no closed trade does not exist and is not shown as zero.

### Open positions and where the risk sits

| Index | Units | Entry | Mark | Move | Unrealized | Notional | Share of gross | Stop | Loss at the stop from here |
|---|---|---|---|---|---|---|---|---|---|
| GER40 | 0.84 | 26,268.04 | 25,786.22 | -1.83% | -$434.30 | $23,243.05 | 49.8% | 24,239.75 | $1,393.95 |
| UK100 | 1.7 | 10,783.50 | 10,753.00 | -0.28% | -$66.33 | $23,384.46 | 50.2% | 10,108.29 | $1,402.05 |

Concentration: 2 positions, the largest 50.2% of the gross; by size that is 2.0 equal positions, and by risk it is **one**: four equity indices, all long: one risk factor held four times.

### Against a benchmark

| | Since the start | What it is |
|---|---|---|
| The desk | -$3,853.28 | realized plus unrealized, after costs |
| Cash | +$895.76 | 3.875% a year on the starting balance for 42.19 days |
| The same indices bought and held | n/a | after an exit, holding on needs the index's later closes: not in these files |
| The same positions at one times the account | n/a | not computable from these files |

### Month by month, against the $4,000 target (a target, never a quota)

| Month | Days | Net | Of $4,000 |
|---|---|---|---|
| 2026-11 | 16 | -$4,375.51 | -109.4% |
| 2026-12 | 15 | +$522.23 | 13.1% |

## 2. RADAR-1: the funding radar's paper ledger

**Reconciled: 24 of 24 checks hold.** Each compares two routes to the same figure.

Marks from 2026-10-07 20:00 UTC to 2026-12-22 19:00 UTC (75.96 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -8,792.5 | -4.3963% | -$4,396.27 |
| **Unrealized** (open positions at their marks, entry fills paid) | 251.3 | 0.1257% | +$125.66 |
| The book if every open position were closed now | -8,574.7 | -4.2874% | -$4,287.36 |

| | |
|---|---|
| Closed positions | 507: 94 won, 413 lost |
| Win rate | 18.5% |
| Average win / average loss | 92.4 bp / -42.3 bp |
| Profit factor | 0.50 |
| Mean net a position | -17.3 bp (t -4.44) |
| Open positions | 2 of 10 slots; on average 26.4% of the capital was deployed |
| Book P&L | -4.2706% |
| Book excess over cash (3.875%/yr on the capital in use) | -4.4997% |
| Annualised excess on the capital deployed | -82.1%/yr |
| The same with costs x1.5 / x2 | -162.1% / -242.0% |
| Maximum drawdown of the book (hourly marks) | 4.7451% |
| t of the daily excess | -4.03 |
| Best coin, and the book's excess without it | INIT: -5.0175% |

### Where it came from

Funding received **9,080 bp**, price moves between the legs **-418 bp**, fills **-17,455 bp**: net **-8,792 bp**. A position earned 17.1 bp before costs and paid 34.4 bp: the costs are 2.02 times the gross. Half the positions were closed within 3.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 175 | 11 | -6,458 bp | -36.9 bp | -8.64 | 268 | -687 | 6,039 |
| 1 to 6 hours | 166 | 36 | -3,527 bp | -21.2 bp | -3.48 | 2,350 | -170 | 5,706 |
| 6 to 24 hours | 117 | 30 | -1 bp | -0.0 bp | -0.00 | 3,856 | 172 | 4,029 |
| 1 to 3 days | 43 | 14 | 299 bp | 7.0 bp | 0.47 | 1,572 | 198 | 1,471 |
| over 3 days | 6 | 3 | 894 bp | 148.9 bp | 0.95 | 1,035 | 69 | 210 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_decayed | 145 | 6 | -5,964 bp | -41.1 bp | -12.20 | 251 | -1,198 | 5,017 |
| spread_reversed | 259 | 48 | -5,371 bp | -20.7 bp | -5.89 | 3,849 | -303 | 8,917 |
| rebalance | 103 | 40 | 2,542 bp | 24.7 bp | 1.57 | 4,981 | 1,083 | 3,521 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 287 | 33 | -8,368 bp | -29.2 bp | -11.93 | 1,802 | -250 | 9,919 |
| 50 to 100%/yr | 109 | 26 | -1,409 bp | -12.9 bp | -1.58 | 2,122 | 182 | 3,713 |
| 100%/yr or more | 111 | 35 | 984 bp | 8.9 bp | 0.62 | 5,157 | -350 | 3,823 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 318 | 58 | -8,022 bp | -25.2 bp | -7.11 | 3,528 | -738 | 10,812 |
| short mexc / long hyperliquid | 14 | 0 | -652 bp | -46.6 bp | -3.30 | 184 | -375 | 462 |
| short hyperliquid / long gate | 13 | 2 | -225 bp | -17.3 bp | -1.10 | 258 | 24 | 507 |
| short hyperliquid / long mexc | 13 | 3 | -140 bp | -10.8 bp | -0.61 | 351 | -61 | 429 |
| short dydx / long gate | 4 | 0 | -112 bp | -28.0 bp | -4.56 | 32 | 16 | 160 |
| short gate / long hyperliquid | 31 | 7 | -100 bp | -3.2 bp | -0.22 | 820 | 289 | 1,209 |
| short dydx / long mexc | 1 | 0 | -36 bp | -35.7 bp | n/a | 0 | -2 | 34 |
| short gate / long mexc | 113 | 24 | 495 bp | 4.4 bp | 0.33 | 3,908 | 430 | 3,842 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| a first entry, or later | 155 | 24 | -4,654 bp | -30.0 bp | -9.37 | 1,418 | -701 | 5,371 |
| within 6 hours of the coin's previous exit | 352 | 70 | -4,139 bp | -11.8 bp | -2.17 | 7,662 | 283 | 12,084 |

67 coins were traded and 59 of them lost. The five worst and the five best:

| Coin | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| EVAA | 70 | 14 | -1,549 bp | -22.1 bp | -1.88 | 1,396 | -565 | 2,380 |
| AKE | 26 | 3 | -1,005 bp | -38.6 bp | -3.57 | 262 | -382 | 884 |
| SOXL | 22 | 1 | -755 bp | -34.3 bp | -10.62 | 135 | -142 | 748 |
| IRYS | 18 | 3 | -620 bp | -34.5 bp | -4.50 | 212 | -220 | 612 |
| TRUMP | 13 | 0 | -425 bp | -32.7 bp | -9.23 | 27 | 55 | 507 |
| INIT | 17 | 9 | 799 bp | 47.0 bp | 1.06 | 1,864 | -445 | 620 |
| IOST | 4 | 3 | 450 bp | 112.4 bp | 0.98 | 358 | 227 | 136 |
| ZETA | 5 | 3 | 369 bp | 73.8 bp | 0.79 | 165 | 373 | 169 |
| BULLA | 10 | 5 | 230 bp | 23.1 bp | 0.47 | 308 | 263 | 340 |
| BTW | 51 | 13 | 207 bp | 4.1 bp | 0.18 | 1,866 | 76 | 1,734 |

Concentration: the most traded coin (EVAA) is 13.8% of the positions; by count the book is 21.6 equal coins. Venue pairs: short mexc / long gate 318, short gate / long mexc 114, short gate / long hyperliquid 31, short mexc / long hyperliquid 15, short hyperliquid / long gate 13, short hyperliquid / long mexc 13, short dydx / long gate 4, short dydx / long mexc 1.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| INIT | mexc / hyperliquid | 2026-12-22 15:00 UTC | 294.3%/yr | 137.2 | 147.6 | 16.5 | 268.3 bp | 251.8 bp |
| BTW | gate / mexc | 2026-12-22 19:00 UTC | 1,507.2%/yr | 0.0 | 0.0 | 17.0 | -17.0 bp | -34.0 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 287 positions, mean -29.2 bp (t -11.93) against -1.9 bp for the rest (t of the difference -3.14); 7,813 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 1142 (2026-11-04 23:00 UTC to 2026-12-22 16:00 UTC); days archived: 48; added this cycle: none.

Fidelity: the replay of the original rules reproduces 324 of the radar's 326 real positions opened in these hours to the hundredth of a basis point (326 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-11-30 00:00 UTC; later part to 2026-12-22 17:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `all-three` | entry_now_apr=0.3, entry_trailing_apr=0.5, exit_now_apr=-1.0, trailing_entry_h=24 | 0.0720% | 66 | 0.2505% | 126 | 123 | 0.40 | 1.5811% | 2.68 |
| `original` | nothing: the registered rules | -1.0230% | 119 | -1.3306% | 209 | 207 | -1.43 | 0.0000% | n/a |
| `patient-exit` | exit_now_apr=-1.0 | -0.6975% | 106 | -0.7660% | 180 | 177 | -0.87 | 0.5646% | 1.52 |
| `same-window` | trailing_entry_h=24 | -1.1526% | 138 | -0.0617% | 219 | 216 | -0.04 | 1.2689% | 0.86 |
| `thick-entry` | entry_now_apr=0.3, entry_trailing_apr=0.5 | 0.0461% | 45 | 0.3748% | 113 | 111 | 0.52 | 1.7054% | 4.12 |

Candidate, chosen on the earlier part only: `all-three` (4 variants compared). **INCONCLUSIVE**: the later part holds 23 days and 123 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: beats the original no, costs x1.5 no, enough days no, enough positions yes, excess over cash no, without best coin no.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
