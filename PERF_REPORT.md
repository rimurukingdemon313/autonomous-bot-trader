# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $196,752.49، المحقّق -$3,352.65، غير المحقّق +$105.15، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -4.75% من رأس ماله الورقي، 405 صفقة مسكّرة، الرابح منها 71. المطابقة: كل الأرقام تطابقت من مصدرين. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-08 04:29 UTC · perf-1.0.1 · cycles so far: 98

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

Marks from 2026-10-07 20:00 UTC to 2026-12-08 04:00 UTC (61.33 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -8,886.2 | -4.4431% | -$4,443.08 |
| **Unrealized** (open positions at their marks, entry fills paid) | -604.0 | -0.3020% | -$301.99 |
| The book if every open position were closed now | -9,527.2 | -4.7636% | -$4,763.57 |

| | |
|---|---|
| Closed positions | 405: 71 won, 334 lost |
| Win rate | 17.5% |
| Average win / average loss | 72.8 bp / -42.1 bp |
| Profit factor | 0.37 |
| Mean net a position | -21.9 bp (t -6.15) |
| Open positions | 2 of 10 slots; on average 26.6% of the capital was deployed |
| Book P&L | -4.7451% |
| Book excess over cash (3.875%/yr on the capital in use) | -4.9360% |
| Annualised excess on the capital deployed | -110.9%/yr |
| The same with costs x1.5 / x2 | -189.6% / -268.2% |
| Maximum drawdown of the book (hourly marks) | 4.7451% |
| t of the daily excess | -5.49 |
| Best coin, and the book's excess without it | INIT: -5.3618% |

### Where it came from

Funding received **5,754 bp**, price moves between the legs **-718 bp**, fills **-13,923 bp**: net **-8,886 bp**. A position earned 12.4 bp before costs and paid 34.4 bp: the costs are 2.76 times the gross. Half the positions were closed within 3.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 136 | 8 | -5,196 bp | -38.2 bp | -8.41 | 138 | -635 | 4,699 |
| 1 to 6 hours | 139 | 26 | -3,388 bp | -24.4 bp | -3.70 | 1,787 | -417 | 4,757 |
| 6 to 24 hours | 90 | 22 | -708 bp | -7.9 bp | -1.12 | 2,204 | 184 | 3,097 |
| over 3 days | 5 | 2 | -38 bp | -7.7 bp | -0.71 | 168 | -31 | 176 |
| 1 to 3 days | 35 | 13 | 444 bp | 12.7 bp | 0.71 | 1,458 | 180 | 1,194 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_decayed | 122 | 4 | -5,082 bp | -41.7 bp | -11.62 | 222 | -1,078 | 4,225 |
| spread_reversed | 207 | 39 | -4,310 bp | -20.8 bp | -5.24 | 3,065 | -265 | 7,109 |
| rebalance | 76 | 28 | 505 bp | 6.6 bp | 0.48 | 2,468 | 626 | 2,589 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 234 | 28 | -6,828 bp | -29.2 bp | -11.56 | 1,549 | -300 | 8,076 |
| 50 to 100%/yr | 87 | 19 | -1,639 bp | -18.8 bp | -2.06 | 1,397 | -71 | 2,965 |
| 100%/yr or more | 84 | 24 | -419 bp | -5.0 bp | -0.40 | 2,809 | -346 | 2,882 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 272 | 50 | -7,127 bp | -26.2 bp | -6.82 | 2,994 | -873 | 9,248 |
| short gate / long mexc | 75 | 12 | -927 bp | -12.4 bp | -1.02 | 1,769 | -146 | 2,550 |
| short gate / long hyperliquid | 24 | 4 | -275 bp | -11.5 bp | -1.04 | 339 | 322 | 936 |
| short mexc / long hyperliquid | 10 | 0 | -256 bp | -25.6 bp | -4.20 | 45 | 29 | 330 |
| short hyperliquid / long mexc | 13 | 3 | -140 bp | -10.8 bp | -0.61 | 351 | -61 | 429 |
| short hyperliquid / long gate | 10 | 2 | -139 bp | -13.9 bp | -0.68 | 244 | 8 | 390 |
| short dydx / long gate | 1 | 0 | -23 bp | -22.9 bp | n/a | 13 | 4 | 40 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| within 6 hours of the coin's previous exit | 279 | 50 | -5,341 bp | -19.1 bp | -3.86 | 4,532 | -299 | 9,574 |
| a first entry, or later | 126 | 21 | -3,545 bp | -28.1 bp | -8.58 | 1,222 | -418 | 4,349 |

57 coins were traded and 50 of them lost. The five worst and the five best:

| Coin | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| BTW | 36 | 5 | -1,432 bp | -39.8 bp | -8.80 | 173 | -381 | 1,224 |
| EVAA | 57 | 14 | -1,135 bp | -19.9 bp | -1.38 | 1,350 | -548 | 1,938 |
| AKE | 26 | 3 | -1,005 bp | -38.6 bp | -3.57 | 262 | -382 | 884 |
| SOXL | 22 | 1 | -755 bp | -34.3 bp | -10.62 | 135 | -142 | 748 |
| IRYS | 18 | 3 | -620 bp | -34.5 bp | -4.50 | 212 | -220 | 612 |
| INIT | 8 | 5 | 861 bp | 107.6 bp | 1.50 | 1,020 | 132 | 291 |
| IOST | 4 | 3 | 450 bp | 112.4 bp | 0.98 | 358 | 227 | 136 |
| BULLA | 10 | 5 | 230 bp | 23.1 bp | 0.47 | 308 | 263 | 340 |
| ACE | 2 | 1 | 127 bp | 63.7 bp | 0.66 | 170 | 23 | 66 |
| POWER | 2 | 2 | 68 bp | 34.0 bp | 2.44 | 36 | 100 | 68 |

Concentration: the most traded coin (EVAA) is 14.0% of the positions; by count the book is 20.5 equal coins. Venue pairs: short mexc / long gate 273, short gate / long mexc 75, short gate / long hyperliquid 24, short hyperliquid / long mexc 13, short hyperliquid / long gate 10, short mexc / long hyperliquid 10, short dydx / long gate 2.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| POWER | mexc / gate | 2026-12-08 02:00 UTC | 86.5%/yr | 2.3 | -569.3 | 17.0 | -584.0 bp | -601.0 bp |
| ETH | dydx / gate | 2026-12-08 04:00 UTC | 25.4%/yr | 0.0 | 0.0 | 20.0 | -20.0 bp | -40.0 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 234 positions, mean -29.2 bp (t -11.56) against -12.0 bp for the rest (t of the difference -2.12); 4,011 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 792 (2026-11-04 23:00 UTC to 2026-12-08 02:00 UTC); days archived: 34; added this cycle: none.

Fidelity: the replay of the original rules reproduces 224 of the radar's 225 real positions opened in these hours to the hundredth of a basis point (225 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-11-23 00:00 UTC; later part to 2026-12-08 03:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `all-three` | entry_now_apr=0.3, entry_trailing_apr=0.5, exit_now_apr=-1.0, trailing_entry_h=24 | 0.2181% | 47 | -0.5107% | 73 | 71 | -1.45 | 1.3824% | 3.92 |
| `original` | nothing: the registered rules | -0.4885% | 80 | -1.8931% | 147 | 146 | -3.46 | 0.0000% | n/a |
| `patient-exit` | exit_now_apr=-1.0 | -0.1969% | 71 | -1.7381% | 127 | 123 | -3.03 | 0.1549% | 1.78 |
| `same-window` | trailing_entry_h=24 | -0.7025% | 99 | -1.5767% | 135 | 132 | -3.64 | 0.3164% | 0.70 |
| `thick-entry` | entry_now_apr=0.3, entry_trailing_apr=0.5 | 0.0442% | 40 | -0.3913% | 64 | 63 | -1.15 | 1.5018% | 4.57 |

Candidate, chosen on the earlier part only: `all-three` (4 variants compared). **INCONCLUSIVE**: the later part holds 16 days and 71 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: beats the original yes, costs x1.5 no, enough days no, enough positions yes, excess over cash no, without best coin no.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
