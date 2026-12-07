# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $196,752.49، المحقّق -$3,352.65، غير المحقّق +$105.15، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -4.23% من رأس ماله الورقي، 388 صفقة مسكّرة، الرابح منها 69. المطابقة: كل الأرقام تطابقت من مصدرين. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-07 13:50 UTC · perf-1.0.1 · cycles so far: 96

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

**Reconciled: 24 of 24 checks hold.** Each compares two routes to the same figure.

Marks from 2026-10-07 20:00 UTC to 2026-12-07 13:00 UTC (60.71 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -8,447.5 | -4.2238% | -$4,223.77 |
| **Unrealized** (open positions at their marks, entry fills paid) | -5.3 | -0.0027% | -$2.66 |
| The book if every open position were closed now | -8,520.3 | -4.2602% | -$4,260.18 |

| | |
|---|---|
| Closed positions | 388: 69 won, 319 lost |
| Win rate | 17.8% |
| Average win / average loss | 73.9 bp / -42.5 bp |
| Profit factor | 0.38 |
| Mean net a position | -21.8 bp (t -5.86) |
| Open positions | 4 of 10 slots; on average 26.7% of the capital was deployed |
| Book P&L | -4.2264% |
| Book excess over cash (3.875%/yr on the capital in use) | -4.4312% |
| Annualised excess on the capital deployed | -100.4%/yr |
| The same with costs x1.5 / x2 | -176.7% / -253.1% |
| Maximum drawdown of the book (hourly marks) | 4.5280% |
| t of the daily excess | -5.33 |
| Best coin, and the book's excess without it | INIT: -4.8570% |

### Where it came from

Funding received **5,704 bp**, price moves between the legs **-805 bp**, fills **-13,346 bp**: net **-8,448 bp**. A position earned 12.6 bp before costs and paid 34.4 bp: the costs are 2.72 times the gross. Half the positions were closed within 3.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 122 | 8 | -4,699 bp | -38.5 bp | -7.64 | 124 | -600 | 4,223 |
| 1 to 6 hours | 138 | 26 | -3,378 bp | -24.5 bp | -3.69 | 1,785 | -439 | 4,724 |
| 6 to 24 hours | 88 | 20 | -776 bp | -8.8 bp | -1.24 | 2,168 | 84 | 3,029 |
| over 3 days | 5 | 2 | -38 bp | -7.7 bp | -0.71 | 168 | -31 | 176 |
| 1 to 3 days | 35 | 13 | 444 bp | 12.7 bp | 0.71 | 1,458 | 180 | 1,194 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_decayed | 108 | 4 | -4,585 bp | -42.5 bp | -10.61 | 208 | -1,044 | 3,749 |
| spread_reversed | 205 | 38 | -4,348 bp | -21.2 bp | -5.31 | 3,036 | -342 | 7,042 |
| rebalance | 75 | 27 | 485 bp | 6.5 bp | 0.46 | 2,460 | 580 | 2,555 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 227 | 27 | -6,661 bp | -29.3 bp | -11.43 | 1,518 | -340 | 7,839 |
| 50 to 100%/yr | 86 | 18 | -1,659 bp | -19.3 bp | -2.09 | 1,388 | -116 | 2,931 |
| 100%/yr or more | 75 | 24 | -127 bp | -1.7 bp | -0.12 | 2,798 | -349 | 2,576 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 265 | 48 | -6,990 bp | -26.4 bp | -6.72 | 2,956 | -936 | 9,010 |
| short gate / long mexc | 66 | 12 | -635 bp | -9.6 bp | -0.70 | 1,758 | -149 | 2,244 |
| short gate / long hyperliquid | 24 | 4 | -275 bp | -11.5 bp | -1.04 | 339 | 322 | 936 |
| short mexc / long hyperliquid | 9 | 0 | -246 bp | -27.4 bp | -4.20 | 43 | 7 | 297 |
| short hyperliquid / long mexc | 13 | 3 | -140 bp | -10.8 bp | -0.61 | 351 | -61 | 429 |
| short hyperliquid / long gate | 10 | 2 | -139 bp | -13.9 bp | -0.68 | 244 | 8 | 390 |
| short dydx / long gate | 1 | 0 | -23 bp | -22.9 bp | n/a | 13 | 4 | 40 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| within 6 hours of the coin's previous exit | 263 | 49 | -4,855 bp | -18.5 bp | -3.52 | 4,509 | -333 | 9,031 |
| a first entry, or later | 125 | 20 | -3,593 bp | -28.7 bp | -8.85 | 1,195 | -473 | 4,315 |

56 coins were traded and 50 of them lost. The five worst and the five best:

| Coin | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| BTW | 31 | 5 | -1,227 bp | -39.6 bp | -7.88 | 171 | -344 | 1,054 |
| AKE | 26 | 3 | -1,005 bp | -38.6 bp | -3.57 | 262 | -382 | 884 |
| EVAA | 48 | 14 | -843 bp | -17.6 bp | -1.03 | 1,339 | -550 | 1,632 |
| SOXL | 22 | 1 | -755 bp | -34.3 bp | -10.62 | 135 | -142 | 748 |
| IRYS | 18 | 3 | -620 bp | -34.5 bp | -4.50 | 212 | -220 | 612 |
| INIT | 8 | 5 | 861 bp | 107.6 bp | 1.50 | 1,020 | 132 | 291 |
| IOST | 4 | 3 | 450 bp | 112.4 bp | 0.98 | 358 | 227 | 136 |
| BULLA | 10 | 5 | 230 bp | 23.1 bp | 0.47 | 308 | 263 | 340 |
| ACE | 2 | 1 | 127 bp | 63.7 bp | 0.66 | 170 | 23 | 66 |
| RSR | 3 | 3 | 58 bp | 19.4 bp | 1.47 | 67 | 98 | 107 |

Concentration: the most traded coin (EVAA) is 12.5% of the positions; by count the book is 22.1 equal coins. Venue pairs: short mexc / long gate 267, short gate / long mexc 67, short gate / long hyperliquid 24, short hyperliquid / long mexc 13, short hyperliquid / long gate 10, short mexc / long hyperliquid 10, short dydx / long gate 1.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| POWER | mexc / gate | 2026-12-06 22:00 UTC | 45.3%/yr | 22.5 | 37.4 | 17.0 | 42.8 bp | 25.8 bp |
| STRK | mexc / hyperliquid | 2026-12-07 10:00 UTC | 32.1%/yr | 1.1 | 1.3 | 16.5 | -14.1 bp | -30.6 bp |
| EVAA | gate / mexc | 2026-12-07 13:00 UTC | 1,504.4%/yr | 0.0 | 0.0 | 17.0 | -17.0 bp | -34.0 bp |
| BTW | mexc / gate | 2026-12-07 13:00 UTC | 43.9%/yr | 0.0 | 0.0 | 17.0 | -17.0 bp | -34.0 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 227 positions, mean -29.3 bp (t -11.43) against -11.1 bp for the rest (t of the difference -2.14); 4,143 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 777 (2026-11-04 23:00 UTC to 2026-12-07 11:00 UTC); days archived: 33; added this cycle: none.

Fidelity: the replay of the original rules reproduces 206 of the radar's 209 real positions opened in these hours to the hundredth of a basis point (209 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-11-22 00:00 UTC; later part to 2026-12-07 12:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `all-three` | entry_now_apr=0.3, entry_trailing_apr=0.5, exit_now_apr=-1.0, trailing_entry_h=24 | 0.2428% | 42 | -0.5695% | 77 | 74 | -1.64 | 1.1563% | 6.83 |
| `original` | nothing: the registered rules | -0.4067% | 72 | -1.7258% | 139 | 136 | -3.60 | 0.0000% | n/a |
| `patient-exit` | exit_now_apr=-1.0 | -0.1491% | 64 | -1.5356% | 119 | 114 | -2.89 | 0.1902% | 2.24 |
| `same-window` | trailing_entry_h=24 | -0.6391% | 91 | -1.6656% | 141 | 137 | -4.00 | 0.0602% | 0.19 |
| `thick-entry` | entry_now_apr=0.3, entry_trailing_apr=0.5 | 0.0916% | 36 | -0.3429% | 58 | 57 | -1.04 | 1.3828% | 4.91 |

Candidate, chosen on the earlier part only: `all-three` (4 variants compared). **INCONCLUSIVE**: the later part holds 16 days and 74 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: beats the original yes, costs x1.5 no, enough days no, enough positions yes, excess over cash no, without best coin no.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
