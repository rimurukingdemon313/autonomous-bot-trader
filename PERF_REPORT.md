# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $195,790.55، المحقّق -$3,352.65، غير المحقّق -$856.79، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -4.65% من رأس ماله الورقي، 443 صفقة مسكّرة، الرابح منها 80. المطابقة: كل الأرقام تطابقت من مصدرين. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-13 07:17 UTC · perf-1.0.1 · cycles so far: 113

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

Marks from 2026-10-07 20:00 UTC to 2026-12-13 07:00 UTC (66.46 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -9,316.2 | -4.6581% | -$4,658.10 |
| **Unrealized** (open positions at their marks, entry fills paid) | 18.0 | 0.0090% | +$8.99 |
| The book if every open position were closed now | -9,366.2 | -4.6831% | -$4,683.11 |

| | |
|---|---|
| Closed positions | 443: 80 won, 363 lost |
| Win rate | 18.1% |
| Average win / average loss | 76.0 bp / -42.4 bp |
| Profit factor | 0.39 |
| Mean net a position | -21.0 bp (t -6.05) |
| Open positions | 4 of 10 slots; on average 26.5% of the capital was deployed |
| Book P&L | -4.6491% |
| Book excess over cash (3.875%/yr on the capital in use) | -4.8696% |
| Annualised excess on the capital deployed | -101.2%/yr |
| The same with costs x1.5 / x2 | -181.1% / -260.9% |
| Maximum drawdown of the book (hourly marks) | 4.7451% |
| t of the daily excess | -5.35 |
| Best coin, and the book's excess without it | INIT: -5.2954% |

### Where it came from

Funding received **6,297 bp**, price moves between the legs **-372 bp**, fills **-15,242 bp**: net **-9,316 bp**. A position earned 13.4 bp before costs and paid 34.4 bp: the costs are 2.57 times the gross. Half the positions were closed within 3.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 154 | 9 | -5,807 bp | -37.7 bp | -8.25 | 163 | -649 | 5,321 |
| 1 to 6 hours | 148 | 31 | -3,135 bp | -21.2 bp | -3.18 | 2,020 | -81 | 5,074 |
| 6 to 24 hours | 98 | 24 | -781 bp | -8.0 bp | -1.19 | 2,440 | 148 | 3,369 |
| over 3 days | 5 | 2 | -38 bp | -7.7 bp | -0.71 | 168 | -31 | 176 |
| 1 to 3 days | 38 | 14 | 445 bp | 11.7 bp | 0.71 | 1,506 | 241 | 1,302 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_decayed | 136 | 4 | -5,779 bp | -42.5 bp | -12.04 | 225 | -1,297 | 4,707 |
| spread_reversed | 221 | 43 | -4,356 bp | -19.7 bp | -5.09 | 3,341 | -91 | 7,606 |
| rebalance | 86 | 33 | 819 bp | 9.5 bp | 0.72 | 2,731 | 1,017 | 2,929 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 261 | 31 | -7,685 bp | -29.4 bp | -11.09 | 1,652 | -316 | 9,021 |
| 50 to 100%/yr | 97 | 24 | -1,341 bp | -13.8 bp | -1.55 | 1,745 | 219 | 3,305 |
| 100%/yr or more | 85 | 25 | -290 bp | -3.4 bp | -0.28 | 2,901 | -275 | 2,916 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 281 | 53 | -7,294 bp | -26.0 bp | -6.61 | 3,095 | -835 | 9,554 |
| short gate / long mexc | 97 | 18 | -947 bp | -9.8 bp | -0.96 | 2,188 | 163 | 3,298 |
| short mexc / long hyperliquid | 11 | 0 | -304 bp | -27.6 bp | -4.70 | 48 | 11 | 363 |
| short gate / long hyperliquid | 24 | 4 | -275 bp | -11.5 bp | -1.04 | 339 | 322 | 936 |
| short hyperliquid / long gate | 12 | 2 | -209 bp | -17.4 bp | -1.02 | 244 | 15 | 468 |
| short hyperliquid / long mexc | 13 | 3 | -140 bp | -10.8 bp | -0.61 | 351 | -61 | 429 |
| short dydx / long gate | 4 | 0 | -112 bp | -28.0 bp | -4.56 | 32 | 16 | 160 |
| short dydx / long mexc | 1 | 0 | -36 bp | -35.7 bp | n/a | 0 | -2 | 34 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| within 6 hours of the coin's previous exit | 306 | 59 | -5,081 bp | -16.6 bp | -3.48 | 5,001 | 415 | 10,497 |
| a first entry, or later | 137 | 21 | -4,235 bp | -30.9 bp | -8.96 | 1,297 | -786 | 4,745 |

60 coins were traded and 53 of them lost. The five worst and the five best:

| Coin | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| EVAA | 69 | 14 | -1,543 bp | -22.4 bp | -1.87 | 1,370 | -567 | 2,346 |
| BTW | 41 | 8 | -1,368 bp | -33.4 bp | -5.29 | 415 | -389 | 1,394 |
| AKE | 26 | 3 | -1,005 bp | -38.6 bp | -3.57 | 262 | -382 | 884 |
| SOXL | 22 | 1 | -755 bp | -34.3 bp | -10.62 | 135 | -142 | 748 |
| IRYS | 18 | 3 | -620 bp | -34.5 bp | -4.50 | 212 | -220 | 612 |
| INIT | 8 | 5 | 861 bp | 107.6 bp | 1.50 | 1,020 | 132 | 291 |
| IOST | 4 | 3 | 450 bp | 112.4 bp | 0.98 | 358 | 227 | 136 |
| ZETA | 5 | 3 | 369 bp | 73.8 bp | 0.79 | 165 | 373 | 169 |
| BULLA | 10 | 5 | 230 bp | 23.1 bp | 0.47 | 308 | 263 | 340 |
| ACE | 2 | 1 | 127 bp | 63.7 bp | 0.66 | 170 | 23 | 66 |

Concentration: the most traded coin (EVAA) is 15.7% of the positions; by count the book is 19.3 equal coins. Venue pairs: short mexc / long gate 283, short gate / long mexc 99, short gate / long hyperliquid 24, short hyperliquid / long mexc 13, short hyperliquid / long gate 12, short mexc / long hyperliquid 11, short dydx / long gate 4, short dydx / long mexc 1.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| AT | mexc / gate | 2026-12-11 14:00 UTC | 38.9%/yr | 16.2 | 9.7 | 17.0 | 8.9 bp | -8.1 bp |
| EVAA | gate / mexc | 2026-12-12 20:00 UTC | 31.2%/yr | 14.4 | -9.4 | 17.0 | -12.1 bp | -29.1 bp |
| BTW | gate / mexc | 2026-12-13 03:00 UTC | 255.2%/yr | 21.5 | 35.7 | 17.0 | 40.2 bp | 23.2 bp |
| POWER | mexc / gate | 2026-12-13 06:00 UTC | 84.1%/yr | 2.2 | -4.3 | 17.0 | -19.0 bp | -36.0 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 261 positions, mean -29.4 bp (t -11.09) against -9.0 bp for the rest (t of the difference -2.58); 5,346 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 917 (2026-11-04 23:00 UTC to 2026-12-13 07:00 UTC); days archived: 39; added this cycle: none.

Fidelity: the replay of the original rules reproduces 266 of the radar's 266 real positions opened in these hours to the hundredth of a basis point (266 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-11-25 00:00 UTC; later part to 2026-12-13 08:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `original` | nothing: the registered rules | -0.5855% | 91 | -2.0077% | 177 | 173 | -3.31 | 0.0000% | n/a |
| `same-window` | trailing_entry_h=24 | -0.7412% | 106 | -0.3339% | 174 | 169 | -0.21 | 1.6738% | 1.16 |
| `thick-entry` | entry_trailing_apr=0.5, entry_now_apr=0.3 | 0.0782% | 43 | -0.2463% | 78 | 75 | -0.59 | 1.7614% | 4.46 |
| `patient-exit` | exit_now_apr=-1.0 | -0.2992% | 82 | -1.7838% | 153 | 148 | -2.84 | 0.2239% | 2.69 |
| `all-three` | trailing_entry_h=24, entry_trailing_apr=0.5, entry_now_apr=0.3, exit_now_apr=-1.0 | 0.2410% | 51 | -0.4606% | 96 | 91 | -1.13 | 1.5471% | 4.04 |

Candidate, chosen on the earlier part only: `all-three` (4 variants compared). **INCONCLUSIVE**: the later part holds 19 days and 91 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: enough days no, enough positions yes, excess over cash no, beats the original yes, costs x1.5 no, without best coin no.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
