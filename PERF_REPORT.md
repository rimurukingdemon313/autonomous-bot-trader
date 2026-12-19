# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $195,711.51، المحقّق -$3,352.65، غير المحقّق -$935.83، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -4.58% من رأس ماله الورقي، 478 صفقة مسكّرة، الرابح منها 84. المطابقة: كل الأرقام تطابقت من مصدرين. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-19 18:17 UTC · perf-1.0.1 · cycles so far: 142

## 1. TRND-1: the trend desk's paper account

**Reconciled: 34 of 34 checks hold.** Each compares two routes to the same figure.

Last session: 2026-12-18 21:00 UTC. Paper only: no real money.

| | |
|---|---|
| Initial capital | $200,000.00 |
| Equity now | $195,711.51 |
| **Realized** P&L (closed trades, after every cost) | -$3,352.65 from -$3,319.88 gross |
| **Unrealized** P&L (open trades at the last close: a valuation, not a profit) | -$935.83 |
| Net after all costs (realized plus unrealized) | -$4,288.49 (-2.144%) |
| Open positions | 2 |
| Closed trades | 2: 0 won, 2 lost |
| Win rate | 0.0% |
| Average win / average loss | undefined: no winning trade / -$1,676.33 |
| Profit factor | 0.00 |
| Maximum drawdown, session closes | $8,359.66 |
| Maximum drawdown, inside a day | $8,490.31 |
| Below the peak now | $5,577.59 |
| Gross exposure | $46,003.81, 0.24x the equity |
| Loss if every stop were hit from here | $2,758.58 (limit $8,000.00) |
| Losing days | 18 of 30 |

Trade statistics: sample **insufficient** (2 closed). A ratio over no closed trade does not exist and is not shown as zero.

### Open positions and where the risk sits

| Index | Units | Entry | Mark | Move | Unrealized | Notional | Share of gross | Stop | Loss at the stop from here |
|---|---|---|---|---|---|---|---|---|---|
| GER40 | 0.84 | 26,268.04 | 25,464.13 | -3.06% | -$720.64 | $22,826.57 | 49.6% | 23,936.99 | $1,368.96 |
| UK100 | 1.7 | 10,783.50 | 10,684.30 | -0.92% | -$215.19 | $23,177.24 | 50.4% | 10,043.71 | $1,389.62 |

Concentration: 2 positions, the largest 50.4% of the gross; by size that is 2.0 equal positions, and by risk it is **one**: four equity indices, all long: one risk factor held four times.

### Against a benchmark

| | Since the start | What it is |
|---|---|---|
| The desk | -$4,288.49 | realized plus unrealized, after costs |
| Cash | +$832.06 | 3.875% a year on the starting balance for 39.19 days |
| The same indices bought and held | n/a | after an exit, holding on needs the index's later closes: not in these files |
| The same positions at one times the account | n/a | not computable from these files |

### Month by month, against the $4,000 target (a target, never a quota)

| Month | Days | Net | Of $4,000 |
|---|---|---|---|
| 2026-11 | 16 | -$4,375.51 | -109.4% |
| 2026-12 | 14 | +$87.02 | 2.2% |

## 2. RADAR-1: the funding radar's paper ledger

**Reconciled: 24 of 24 checks hold.** Each compares two routes to the same figure.

Marks from 2026-10-07 20:00 UTC to 2026-12-19 18:00 UTC (72.92 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -10,043.2 | -5.0216% | -$5,021.58 |
| **Unrealized** (open positions at their marks, entry fills paid) | 879.7 | 0.4398% | +$439.84 |
| The book if every open position were closed now | -9,234.0 | -4.6170% | -$4,616.99 |

| | |
|---|---|
| Closed positions | 478: 84 won, 394 lost |
| Win rate | 17.6% |
| Average win / average loss | 75.1 bp / -41.5 bp |
| Profit factor | 0.39 |
| Mean net a position | -21.0 bp (t -6.45) |
| Open positions | 4 of 10 slots; on average 26.7% of the capital was deployed |
| Book P&L | -4.5817% |
| Book excess over cash (3.875%/yr on the capital in use) | -4.8231% |
| Annualised excess on the capital deployed | -90.7%/yr |
| The same with costs x1.5 / x2 | -168.7% / -246.6% |
| Maximum drawdown of the book (hourly marks) | 4.7451% |
| t of the daily excess | -5.04 |
| Best coin, and the book's excess without it | INIT: -5.2068% |

### Where it came from

Funding received **6,789 bp**, price moves between the legs **-386 bp**, fills **-16,446 bp**: net **-10,043 bp**. A position earned 13.4 bp before costs and paid 34.4 bp: the costs are 2.57 times the gross. Half the positions were closed within 3.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 166 | 11 | -5,993 bp | -36.1 bp | -8.16 | 275 | -534 | 5,734 |
| 1 to 6 hours | 157 | 33 | -3,315 bp | -21.1 bp | -3.35 | 2,258 | -187 | 5,385 |
| 6 to 24 hours | 107 | 24 | -996 bp | -9.3 bp | -1.51 | 2,516 | 168 | 3,680 |
| over 3 days | 5 | 2 | -38 bp | -7.7 bp | -0.71 | 168 | -31 | 176 |
| 1 to 3 days | 43 | 14 | 299 bp | 7.0 bp | 0.47 | 1,572 | 198 | 1,471 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_decayed | 142 | 5 | -5,922 bp | -41.7 bp | -12.20 | 245 | -1,252 | 4,915 |
| spread_reversed | 243 | 45 | -4,950 bp | -20.4 bp | -5.73 | 3,639 | -226 | 8,364 |
| rebalance | 93 | 34 | 830 bp | 8.9 bp | 0.72 | 2,905 | 1,092 | 3,167 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 278 | 32 | -8,126 bp | -29.2 bp | -11.63 | 1,790 | -302 | 9,613 |
| 50 to 100%/yr | 106 | 25 | -1,413 bp | -13.3 bp | -1.59 | 1,895 | 303 | 3,611 |
| 100%/yr or more | 94 | 27 | -504 bp | -5.4 bp | -0.48 | 3,104 | -386 | 3,222 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 308 | 57 | -7,759 bp | -25.2 bp | -6.89 | 3,516 | -802 | 10,472 |
| short gate / long mexc | 101 | 18 | -1,106 bp | -11.0 bp | -1.11 | 2,230 | 97 | 3,434 |
| short gate / long hyperliquid | 26 | 4 | -342 bp | -13.2 bp | -1.29 | 341 | 331 | 1,014 |
| short mexc / long hyperliquid | 12 | 0 | -323 bp | -26.9 bp | -4.99 | 61 | 12 | 396 |
| short hyperliquid / long gate | 13 | 2 | -225 bp | -17.3 bp | -1.10 | 258 | 24 | 507 |
| short hyperliquid / long mexc | 13 | 3 | -140 bp | -10.8 bp | -0.61 | 351 | -61 | 429 |
| short dydx / long gate | 4 | 0 | -112 bp | -28.0 bp | -4.56 | 32 | 16 | 160 |
| short dydx / long mexc | 1 | 0 | -36 bp | -35.7 bp | n/a | 0 | -2 | 34 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| within 6 hours of the coin's previous exit | 329 | 62 | -5,432 bp | -16.5 bp | -3.68 | 5,398 | 453 | 11,284 |
| a first entry, or later | 149 | 22 | -4,611 bp | -30.9 bp | -9.58 | 1,390 | -839 | 5,162 |

65 coins were traded and 58 of them lost. The five worst and the five best:

| Coin | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| EVAA | 70 | 14 | -1,549 bp | -22.1 bp | -1.88 | 1,396 | -565 | 2,380 |
| BTW | 41 | 8 | -1,368 bp | -33.4 bp | -5.29 | 415 | -389 | 1,394 |
| AKE | 26 | 3 | -1,005 bp | -38.6 bp | -3.57 | 262 | -382 | 884 |
| SOXL | 22 | 1 | -755 bp | -34.3 bp | -10.62 | 135 | -142 | 748 |
| IRYS | 18 | 3 | -620 bp | -34.5 bp | -4.50 | 212 | -220 | 612 |
| INIT | 9 | 5 | 816 bp | 90.7 bp | 1.38 | 1,036 | 106 | 325 |
| IOST | 4 | 3 | 450 bp | 112.4 bp | 0.98 | 358 | 227 | 136 |
| ZETA | 5 | 3 | 369 bp | 73.8 bp | 0.79 | 165 | 373 | 169 |
| BULLA | 10 | 5 | 230 bp | 23.1 bp | 0.47 | 308 | 263 | 340 |
| ACE | 2 | 1 | 127 bp | 63.7 bp | 0.66 | 170 | 23 | 66 |

Concentration: the most traded coin (EVAA) is 14.5% of the positions; by count the book is 21.5 equal coins. Venue pairs: short mexc / long gate 309, short gate / long mexc 103, short gate / long hyperliquid 27, short hyperliquid / long gate 13, short hyperliquid / long mexc 13, short mexc / long hyperliquid 12, short dydx / long gate 4, short dydx / long mexc 1.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| BTW | gate / mexc | 2026-12-13 03:00 UTC | 255.2%/yr | 854.2 | 95.3 | 17.0 | 932.5 bp | 915.5 bp |
| LISTA | gate / mexc | 2026-12-19 12:00 UTC | 36.4%/yr | 0.6 | 0.1 | 17.0 | -16.3 bp | -33.3 bp |
| INIT | gate / hyperliquid | 2026-12-19 18:00 UTC | 206.6%/yr | 0.0 | 0.0 | 19.5 | -19.5 bp | -39.0 bp |
| O | mexc / gate | 2026-12-19 18:00 UTC | 52.2%/yr | 0.0 | 0.0 | 17.0 | -17.0 bp | -34.0 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 278 positions, mean -29.2 bp (t -11.63) against -9.6 bp for the rest (t of the difference -2.68); 5,461 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 1072 (2026-11-04 23:00 UTC to 2026-12-19 18:00 UTC); days archived: 45; added this cycle: none.

Fidelity: the replay of the original rules reproduces 301 of the radar's 301 real positions opened in these hours to the hundredth of a basis point (301 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-11-28 00:00 UTC; later part to 2026-12-19 19:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `original` | nothing: the registered rules | -0.7533% | 103 | -1.7922% | 200 | 196 | -2.60 | 0.0000% | n/a |
| `same-window` | trailing_entry_h=24 | -0.9389% | 122 | -0.3006% | 204 | 199 | -0.19 | 1.4916% | 1.02 |
| `thick-entry` | entry_trailing_apr=0.5, entry_now_apr=0.3 | 0.0461% | 45 | 0.0683% | 96 | 93 | 0.14 | 1.8605% | 4.50 |
| `patient-exit` | exit_now_apr=-1.0 | -0.4460% | 94 | -1.4932% | 172 | 168 | -2.18 | 0.2990% | 2.08 |
| `all-three` | trailing_entry_h=24, entry_trailing_apr=0.5, entry_now_apr=0.3, exit_now_apr=-1.0 | 0.1903% | 58 | -0.2222% | 116 | 112 | -0.50 | 1.5700% | 3.59 |

Candidate, chosen on the earlier part only: `all-three` (4 variants compared). **INCONCLUSIVE**: the later part holds 22 days and 112 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: enough days no, enough positions yes, excess over cash no, beats the original yes, costs x1.5 no, without best coin no.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
