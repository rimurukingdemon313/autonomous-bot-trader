# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $196,546.66، المحقّق -$3,352.65، غير المحقّق -$100.73، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -4.26% من رأس ماله الورقي، 368 صفقة مسكّرة، الرابح منها 64. المطابقة: أكو رقم ما تطابق: شوف القسم المعلّم بالأسفل. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-04 23:17 UTC · perf-1.0.1 · cycles so far: 84

## PROBLEMS THIS CYCLE

- TRND-1: the ledger's open P&L is the last session's open P&L: expected -100.73, found -100.69
- TRND-1: equity is the start plus realized plus unrealized: expected 196546.62, found 196546.66
- TRND-1: the state file's equity is the last session's: expected 196546.66, found 196546.62
- TRND-1: the state file's P&L is equity less the start: expected -3453.34, found -3453.38

## 1. TRND-1: the trend desk's paper account

**NOT RECONCILED: 4 of 34 checks failed.**

- the ledger's open P&L is the last session's open P&L: expected `-100.73`, found `-100.69`
- equity is the start plus realized plus unrealized: expected `196546.62`, found `196546.66`
- the state file's equity is the last session's: expected `196546.66`, found `196546.62`
- the state file's P&L is equity less the start: expected `-3453.34`, found `-3453.38`

Last session: 2026-12-03 21:00 UTC. Paper only: no real money.

| | |
|---|---|
| Initial capital | $200,000.00 |
| Equity now | $196,546.66 |
| **Realized** P&L (closed trades, after every cost) | -$3,352.65 from -$3,319.88 gross |
| **Unrealized** P&L (open trades at the last close: a valuation, not a profit) | -$100.73 |
| Net after all costs (realized plus unrealized) | -$3,453.34 (-1.727%) |
| Open positions | 2 |
| Closed trades | 2: 0 won, 2 lost |
| Win rate | 0.0% |
| Average win / average loss | undefined: no winning trade / -$1,676.33 |
| Profit factor | 0.00 |
| Maximum drawdown, session closes | $8,359.66 |
| Maximum drawdown, inside a day | $8,490.31 |
| Below the peak now | $4,742.44 |
| Gross exposure | $47,718.13, 0.24x the equity |
| Loss if every stop were hit from here | $2,861.36 (limit $8,000.00) |
| Losing days | 11 of 19 |

Trade statistics: sample **insufficient** (2 closed). A ratio over no closed trade does not exist and is not shown as zero.

### Open positions and where the risk sits

| Index | Units | Entry | Mark | Move | Unrealized | Notional | Share of gross | Stop | Loss at the stop from here |
|---|---|---|---|---|---|---|---|---|---|
| GER40 | 0.84 | 26,268.04 | 25,811.93 | -1.74% | -$416.02 | $23,543.36 | 49.3% | 24,263.92 | $1,411.96 |
| UK100 | 1.7 | 10,783.50 | 10,926.00 | 1.32% | +$315.29 | $24,174.77 | 50.7% | 10,270.93 | $1,449.40 |

Concentration: 2 positions, the largest 50.7% of the gross; by size that is 2.0 equal positions, and by risk it is **one**: four equity indices, all long: one risk factor held four times.

### Against a benchmark

| | Since the start | What it is |
|---|---|---|
| The desk | -$3,453.34 | realized plus unrealized, after costs |
| Cash | +$513.57 | 3.875% a year on the starting balance for 24.19 days |
| The same indices bought and held | n/a | after an exit, holding on needs the index's later closes: not in these files |
| The same positions at one times the account | n/a | not computable from these files |

### Month by month, against the $4,000 target (a target, never a quota)

| Month | Days | Net | Of $4,000 |
|---|---|---|---|
| 2026-11 | 16 | -$4,375.51 | -109.4% |
| 2026-12 | 3 | +$922.17 | 23.1% |

## 2. RADAR-1: the funding radar's paper ledger

**Reconciled: 24 of 24 checks hold.** Each compares two routes to the same figure.

Marks from 2026-10-07 20:00 UTC to 2026-12-04 23:00 UTC (58.12 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -8,544.9 | -4.2725% | -$4,272.45 |
| **Unrealized** (open positions at their marks, entry fills paid) | 17.2 | 0.0086% | +$8.59 |
| The book if every open position were closed now | -8,561.7 | -4.2809% | -$4,280.87 |

| | |
|---|---|
| Closed positions | 368: 64 won, 304 lost |
| Win rate | 17.4% |
| Average win / average loss | 71.6 bp / -43.2 bp |
| Profit factor | 0.35 |
| Mean net a position | -23.2 bp (t -6.12) |
| Open positions | 2 of 10 slots; on average 26.7% of the capital was deployed |
| Book P&L | -4.2639% |
| Book excess over cash (3.875%/yr on the capital in use) | -4.4450% |
| Annualised excess on the capital deployed | -105.0%/yr |
| The same with costs x1.5 / x2 | -180.1% / -255.3% |
| Maximum drawdown of the book (hourly marks) | 4.5280% |
| t of the daily excess | -5.58 |
| Best coin, and the book's excess without it | INIT: -4.8707% |

### Where it came from

Funding received **5,110 bp**, price moves between the legs **-992 bp**, fills **-12,663 bp**: net **-8,545 bp**. A position earned 11.2 bp before costs and paid 34.4 bp: the costs are 3.07 times the gross. Half the positions were closed within 3.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 114 | 6 | -4,670 bp | -41.0 bp | -8.20 | 45 | -763 | 3,952 |
| 1 to 6 hours | 134 | 25 | -3,400 bp | -25.4 bp | -3.75 | 1,688 | -498 | 4,589 |
| 6 to 24 hours | 82 | 19 | -908 bp | -11.1 bp | -1.56 | 1,787 | 125 | 2,820 |
| over 3 days | 5 | 2 | -38 bp | -7.7 bp | -0.71 | 168 | -31 | 176 |
| 1 to 3 days | 33 | 12 | 472 bp | 14.3 bp | 0.76 | 1,422 | 175 | 1,126 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_reversed | 192 | 35 | -4,448 bp | -23.2 bp | -5.78 | 2,528 | -378 | 6,597 |
| spread_decayed | 103 | 3 | -4,430 bp | -43.0 bp | -10.42 | 207 | -1,058 | 3,579 |
| rebalance | 73 | 26 | 333 bp | 4.6 bp | 0.32 | 2,376 | 444 | 2,487 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 218 | 27 | -6,361 bp | -29.2 bp | -10.96 | 1,494 | -320 | 7,535 |
| 50 to 100%/yr | 82 | 17 | -1,642 bp | -20.0 bp | -2.07 | 1,309 | -161 | 2,790 |
| 100%/yr or more | 68 | 20 | -542 bp | -8.0 bp | -0.55 | 2,307 | -511 | 2,338 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 261 | 47 | -6,906 bp | -26.5 bp | -6.66 | 2,917 | -950 | 8,874 |
| short gate / long mexc | 53 | 8 | -873 bp | -16.5 bp | -1.03 | 1,246 | -317 | 1,802 |
| short gate / long hyperliquid | 23 | 4 | -270 bp | -11.8 bp | -1.02 | 299 | 328 | 897 |
| short mexc / long hyperliquid | 7 | 0 | -194 bp | -27.6 bp | -3.28 | 41 | -4 | 231 |
| short hyperliquid / long mexc | 13 | 3 | -140 bp | -10.8 bp | -0.61 | 351 | -61 | 429 |
| short hyperliquid / long gate | 10 | 2 | -139 bp | -13.9 bp | -0.68 | 244 | 8 | 390 |
| short dydx / long gate | 1 | 0 | -23 bp | -22.9 bp | n/a | 13 | 4 | 40 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| within 6 hours of the coin's previous exit | 250 | 45 | -5,149 bp | -20.6 bp | -3.85 | 3,965 | -524 | 8,590 |
| a first entry, or later | 118 | 19 | -3,396 bp | -28.8 bp | -8.47 | 1,145 | -468 | 4,073 |

56 coins were traded and 50 of them lost. The five worst and the five best:

| Coin | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| EVAA | 41 | 10 | -1,258 bp | -30.7 bp | -1.69 | 848 | -712 | 1,394 |
| BTW | 28 | 4 | -1,170 bp | -41.8 bp | -8.57 | 140 | -358 | 952 |
| AKE | 26 | 3 | -1,005 bp | -38.6 bp | -3.57 | 262 | -382 | 884 |
| SOXL | 22 | 1 | -755 bp | -34.3 bp | -10.62 | 135 | -142 | 748 |
| IRYS | 18 | 3 | -620 bp | -34.5 bp | -4.50 | 212 | -220 | 612 |
| INIT | 8 | 5 | 861 bp | 107.6 bp | 1.50 | 1,020 | 132 | 291 |
| IOST | 4 | 3 | 450 bp | 112.4 bp | 0.98 | 358 | 227 | 136 |
| BULLA | 10 | 5 | 230 bp | 23.1 bp | 0.47 | 308 | 263 | 340 |
| ACE | 2 | 1 | 127 bp | 63.7 bp | 0.66 | 170 | 23 | 66 |
| RSR | 3 | 3 | 58 bp | 19.4 bp | 1.47 | 67 | 98 | 107 |

Concentration: the most traded coin (EVAA) is 11.1% of the positions; by count the book is 23.1 equal coins. Venue pairs: short mexc / long gate 262, short gate / long mexc 54, short gate / long hyperliquid 23, short hyperliquid / long mexc 13, short hyperliquid / long gate 10, short mexc / long hyperliquid 7, short dydx / long gate 1.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| PEPE | gate / mexc | 2026-12-03 18:00 UTC | 28.2%/yr | 4.5 | 12.6 | 17.0 | 0.1 bp | -16.9 bp |
| BTW | mexc / gate | 2026-12-04 20:00 UTC | 62.1%/yr | 7.2 | 26.9 | 17.0 | 17.1 bp | 0.1 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 218 positions, mean -29.2 bp (t -10.96) against -14.6 bp for the rest (t of the difference -1.65); 3,187 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 717 (2026-11-04 23:00 UTC to 2026-12-04 23:00 UTC); days archived: 30; added this cycle: none.

Fidelity: the replay of the original rules reproduces 189 of the radar's 189 real positions opened in these hours to the hundredth of a basis point (189 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-11-21 00:00 UTC; later part to 2026-12-05 00:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `original` | nothing: the registered rules | -0.3759% | 70 | -1.8097% | 121 | 119 | -4.57 | 0.0000% | n/a |
| `same-window` | trailing_entry_h=24 | -0.4423% | 84 | -1.7686% | 120 | 117 | -4.44 | 0.0411% | 0.13 |
| `thick-entry` | entry_trailing_apr=0.5, entry_now_apr=0.3 | 0.0964% | 36 | -0.5354% | 48 | 47 | -1.99 | 1.2743% | 4.65 |
| `patient-exit` | exit_now_apr=-1.0 | -0.1183% | 62 | -1.7310% | 108 | 104 | -4.08 | 0.0787% | 1.14 |
| `all-three` | trailing_entry_h=24, entry_trailing_apr=0.5, entry_now_apr=0.3, exit_now_apr=-1.0 | 0.2629% | 41 | -0.7718% | 69 | 66 | -2.80 | 1.0379% | 6.29 |

Candidate, chosen on the earlier part only: `all-three` (4 variants compared). **INCONCLUSIVE**: the later part holds 14 days and 66 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: enough days no, enough positions yes, excess over cash no, beats the original yes, costs x1.5 no, without best coin no.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
