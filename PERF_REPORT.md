# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $195,711.51، المحقّق -$3,352.65، غير المحقّق -$935.83، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -4.28% من رأس ماله الورقي، 490 صفقة مسكّرة، الرابح منها 88. المطابقة: كل الأرقام تطابقت من مصدرين. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-21 10:17 UTC · perf-1.0.1 · cycles so far: 154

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

Marks from 2026-10-07 20:00 UTC to 2026-12-21 10:00 UTC (74.58 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -8,989.2 | -4.4946% | -$4,494.60 |
| **Unrealized** (open positions at their marks, entry fills paid) | 431.8 | 0.2159% | +$215.90 |
| The book if every open position were closed now | -8,610.9 | -4.3054% | -$4,305.45 |

| | |
|---|---|
| Closed positions | 490: 88 won, 402 lost |
| Win rate | 18.0% |
| Average win / average loss | 88.9 bp / -41.8 bp |
| Profit factor | 0.47 |
| Mean net a position | -18.3 bp (t -4.73) |
| Open positions | 3 of 10 slots; on average 26.6% of the capital was deployed |
| Book P&L | -4.2787% |
| Book excess over cash (3.875%/yr on the capital in use) | -4.5152% |
| Annualised excess on the capital deployed | -83.4%/yr |
| The same with costs x1.5 / x2 | -161.8% / -240.2% |
| Maximum drawdown of the book (hourly marks) | 4.7451% |
| t of the daily excess | -4.32 |
| Best coin, and the book's excess without it | INIT: -4.8913% |

### Where it came from

Funding received **8,204 bp**, price moves between the legs **-335 bp**, fills **-16,858 bp**: net **-8,989 bp**. A position earned 16.1 bp before costs and paid 34.4 bp: the costs are 2.14 times the gross. Half the positions were closed within 3.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 172 | 11 | -6,352 bp | -36.9 bp | -8.51 | 263 | -678 | 5,937 |
| 1 to 6 hours | 159 | 34 | -3,331 bp | -20.9 bp | -3.35 | 2,283 | -156 | 5,458 |
| 6 to 24 hours | 110 | 26 | -499 bp | -4.5 bp | -0.61 | 3,051 | 232 | 3,782 |
| 1 to 3 days | 43 | 14 | 299 bp | 7.0 bp | 0.47 | 1,572 | 198 | 1,471 |
| over 3 days | 6 | 3 | 894 bp | 148.9 bp | 0.95 | 1,035 | 69 | 210 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_decayed | 142 | 5 | -5,922 bp | -41.7 bp | -12.20 | 245 | -1,252 | 4,915 |
| spread_reversed | 252 | 46 | -5,370 bp | -21.3 bp | -6.10 | 3,652 | -348 | 8,674 |
| rebalance | 96 | 37 | 2,303 bp | 24.0 bp | 1.50 | 4,307 | 1,265 | 3,269 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 281 | 32 | -8,226 bp | -29.3 bp | -11.77 | 1,790 | -301 | 9,715 |
| 50 to 100%/yr | 109 | 26 | -1,409 bp | -12.9 bp | -1.58 | 2,122 | 182 | 3,713 |
| 100%/yr or more | 100 | 30 | 645 bp | 6.5 bp | 0.43 | 4,292 | -216 | 3,430 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 312 | 57 | -7,880 bp | -25.3 bp | -6.99 | 3,516 | -789 | 10,608 |
| short mexc / long hyperliquid | 13 | 0 | -483 bp | -37.2 bp | -3.27 | 48 | -102 | 429 |
| short gate / long hyperliquid | 27 | 4 | -400 bp | -14.8 bp | -1.49 | 356 | 298 | 1,053 |
| short hyperliquid / long gate | 13 | 2 | -225 bp | -17.3 bp | -1.10 | 258 | 24 | 507 |
| short hyperliquid / long mexc | 13 | 3 | -140 bp | -10.8 bp | -0.61 | 351 | -61 | 429 |
| short dydx / long gate | 4 | 0 | -112 bp | -28.0 bp | -4.56 | 32 | 16 | 160 |
| short dydx / long mexc | 1 | 0 | -36 bp | -35.7 bp | n/a | 0 | -2 | 34 |
| short gate / long mexc | 107 | 22 | 287 bp | 2.7 bp | 0.20 | 3,643 | 282 | 3,638 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| a first entry, or later | 150 | 22 | -4,632 bp | -30.9 bp | -9.62 | 1,391 | -827 | 5,196 |
| within 6 hours of the coin's previous exit | 340 | 66 | -4,357 bp | -12.8 bp | -2.38 | 6,813 | 492 | 11,662 |

65 coins were traded and 58 of them lost. The five worst and the five best:

| Coin | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| EVAA | 70 | 14 | -1,549 bp | -22.1 bp | -1.88 | 1,396 | -565 | 2,380 |
| AKE | 26 | 3 | -1,005 bp | -38.6 bp | -3.57 | 262 | -382 | 884 |
| SOXL | 22 | 1 | -755 bp | -34.3 bp | -10.62 | 135 | -142 | 748 |
| IRYS | 18 | 3 | -620 bp | -34.5 bp | -4.50 | 212 | -220 | 612 |
| TRUMP | 13 | 0 | -425 bp | -32.7 bp | -9.23 | 27 | 55 | 507 |
| INIT | 12 | 6 | 669 bp | 55.8 bp | 1.04 | 1,263 | -163 | 431 |
| IOST | 4 | 3 | 450 bp | 112.4 bp | 0.98 | 358 | 227 | 136 |
| ZETA | 5 | 3 | 369 bp | 73.8 bp | 0.79 | 165 | 373 | 169 |
| BULLA | 10 | 5 | 230 bp | 23.1 bp | 0.47 | 308 | 263 | 340 |
| ACE | 2 | 1 | 127 bp | 63.7 bp | 0.66 | 170 | 23 | 66 |

Concentration: the most traded coin (EVAA) is 14.2% of the positions; by count the book is 21.6 equal coins. Venue pairs: short mexc / long gate 313, short gate / long mexc 108, short gate / long hyperliquid 28, short hyperliquid / long gate 13, short hyperliquid / long mexc 13, short mexc / long hyperliquid 13, short dydx / long gate 4, short dydx / long mexc 1.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| INIT | gate / hyperliquid | 2026-12-20 18:00 UTC | 416.7%/yr | 184.4 | -48.9 | 19.5 | 115.9 bp | 96.4 bp |
| SKYAI | mexc / gate | 2026-12-20 22:00 UTC | 25.5%/yr | 2.7 | -0.9 | 17.0 | -15.2 bp | -32.2 bp |
| BTW | gate / mexc | 2026-12-21 02:00 UTC | 1,122.0%/yr | 127.0 | 221.1 | 17.0 | 331.1 bp | 314.1 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 281 positions, mean -29.3 bp (t -11.77) against -3.7 bp for the rest (t of the difference -2.94); 7,199 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 1112 (2026-11-04 23:00 UTC to 2026-12-21 10:00 UTC); days archived: 47; added this cycle: none.

Fidelity: the replay of the original rules reproduces 312 of the radar's 312 real positions opened in these hours to the hundredth of a basis point (312 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-11-29 00:00 UTC; later part to 2026-12-21 11:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `original` | nothing: the registered rules | -0.8422% | 109 | -1.4038% | 205 | 202 | -1.72 | 0.0000% | n/a |
| `same-window` | trailing_entry_h=24 | -1.0102% | 131 | 0.0422% | 210 | 205 | 0.03 | 1.4460% | 0.99 |
| `thick-entry` | entry_trailing_apr=0.5, entry_now_apr=0.3 | 0.0461% | 45 | 0.4177% | 104 | 102 | 0.71 | 1.8215% | 4.29 |
| `patient-exit` | exit_now_apr=-1.0 | -0.5161% | 98 | -0.9194% | 177 | 174 | -1.17 | 0.4844% | 1.32 |
| `all-three` | trailing_entry_h=24, entry_trailing_apr=0.5, entry_now_apr=0.3, exit_now_apr=-1.0 | 0.1645% | 60 | 0.3167% | 122 | 119 | 0.58 | 1.7206% | 3.07 |

Candidate, chosen on the earlier part only: `all-three` (4 variants compared). **INCONCLUSIVE**: the later part holds 23 days and 119 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: enough days no, enough positions yes, excess over cash no, beats the original yes, costs x1.5 no, without best coin no.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
