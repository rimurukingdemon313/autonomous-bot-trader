# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $195,790.55، المحقّق -$3,352.65، غير المحقّق -$856.79، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -4.60% من رأس ماله الورقي، 447 صفقة مسكّرة، الرابح منها 80. المطابقة: كل الأرقام تطابقت من مصدرين. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-14 14:31 UTC · perf-1.0.1 · cycles so far: 116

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

Marks from 2026-10-07 20:00 UTC to 2026-12-14 14:00 UTC (67.75 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -9,455.3 | -4.7277% | -$4,727.67 |
| **Unrealized** (open positions at their marks, entry fills paid) | 257.3 | 0.1287% | +$128.67 |
| The book if every open position were closed now | -9,249.0 | -4.6245% | -$4,624.50 |

| | |
|---|---|
| Closed positions | 447: 80 won, 367 lost |
| Win rate | 17.9% |
| Average win / average loss | 76.0 bp / -42.3 bp |
| Profit factor | 0.39 |
| Mean net a position | -21.2 bp (t -6.14) |
| Open positions | 3 of 10 slots; on average 26.6% of the capital was deployed |
| Book P&L | -4.5990% |
| Book excess over cash (3.875%/yr on the capital in use) | -4.8148% |
| Annualised excess on the capital deployed | -98.0%/yr |
| The same with costs x1.5 / x2 | -176.8% / -255.6% |
| Maximum drawdown of the book (hourly marks) | 4.7451% |
| t of the daily excess | -5.25 |
| Best coin, and the book's excess without it | INIT: -5.2406% |

### Where it came from

Funding received **6,354 bp**, price moves between the legs **-431 bp**, fills **-15,378 bp**: net **-9,455 bp**. A position earned 13.2 bp before costs and paid 34.4 bp: the costs are 2.60 times the gross. Half the positions were closed within 3.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 155 | 9 | -5,852 bp | -37.8 bp | -8.32 | 163 | -660 | 5,355 |
| 1 to 6 hours | 148 | 31 | -3,135 bp | -21.2 bp | -3.18 | 2,020 | -81 | 5,074 |
| 6 to 24 hours | 99 | 24 | -803 bp | -8.1 bp | -1.23 | 2,452 | 148 | 3,403 |
| over 3 days | 5 | 2 | -38 bp | -7.7 bp | -0.71 | 168 | -31 | 176 |
| 1 to 3 days | 40 | 14 | 373 bp | 9.3 bp | 0.59 | 1,550 | 192 | 1,370 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_decayed | 137 | 4 | -5,824 bp | -42.5 bp | -12.14 | 225 | -1,308 | 4,741 |
| spread_reversed | 221 | 43 | -4,356 bp | -19.7 bp | -5.09 | 3,341 | -91 | 7,606 |
| rebalance | 89 | 33 | 725 bp | 8.1 bp | 0.64 | 2,788 | 968 | 3,031 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 263 | 31 | -7,758 bp | -29.5 bp | -11.17 | 1,696 | -364 | 9,089 |
| 50 to 100%/yr | 99 | 24 | -1,408 bp | -14.2 bp | -1.62 | 1,757 | 208 | 3,373 |
| 100%/yr or more | 85 | 25 | -290 bp | -3.4 bp | -0.28 | 2,901 | -275 | 2,916 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 283 | 53 | -7,383 bp | -26.1 bp | -6.69 | 3,125 | -886 | 9,622 |
| short gate / long mexc | 99 | 18 | -997 bp | -10.1 bp | -1.01 | 2,214 | 155 | 3,366 |
| short mexc / long hyperliquid | 11 | 0 | -304 bp | -27.6 bp | -4.70 | 48 | 11 | 363 |
| short gate / long hyperliquid | 24 | 4 | -275 bp | -11.5 bp | -1.04 | 339 | 322 | 936 |
| short hyperliquid / long gate | 12 | 2 | -209 bp | -17.4 bp | -1.02 | 244 | 15 | 468 |
| short hyperliquid / long mexc | 13 | 3 | -140 bp | -10.8 bp | -0.61 | 351 | -61 | 429 |
| short dydx / long gate | 4 | 0 | -112 bp | -28.0 bp | -4.56 | 32 | 16 | 160 |
| short dydx / long mexc | 1 | 0 | -36 bp | -35.7 bp | n/a | 0 | -2 | 34 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| within 6 hours of the coin's previous exit | 308 | 59 | -5,108 bp | -16.6 bp | -3.50 | 5,039 | 418 | 10,565 |
| a first entry, or later | 139 | 21 | -4,347 bp | -31.3 bp | -9.16 | 1,315 | -848 | 4,813 |

61 coins were traded and 54 of them lost. The five worst and the five best:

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

Concentration: the most traded coin (EVAA) is 15.6% of the positions; by count the book is 19.5 equal coins. Venue pairs: short mexc / long gate 285, short gate / long mexc 100, short gate / long hyperliquid 24, short hyperliquid / long mexc 13, short hyperliquid / long gate 12, short mexc / long hyperliquid 11, short dydx / long gate 4, short dydx / long mexc 1.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| BTW | gate / mexc | 2026-12-13 03:00 UTC | 255.2%/yr | 276.2 | 37.6 | 17.0 | 296.8 bp | 279.8 bp |
| POWER | mexc / gate | 2026-12-13 16:00 UTC | 92.0%/yr | 2.8 | -10.4 | 17.0 | -24.7 bp | -41.7 bp |
| EWY | mexc / gate | 2026-12-14 11:00 UTC | 89.5%/yr | 5.7 | -3.5 | 17.0 | -14.8 bp | -31.8 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 263 positions, mean -29.5 bp (t -11.17) against -9.2 bp for the rest (t of the difference -2.58); 5,331 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 947 (2026-11-04 23:00 UTC to 2026-12-14 13:00 UTC); days archived: 40; added this cycle: 2026-12-13.

Fidelity: the replay of the original rules reproduces 266 of the radar's 269 real positions opened in these hours to the hundredth of a basis point (269 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-11-26 00:00 UTC; later part to 2026-12-14 14:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `original` | nothing: the registered rules | -0.6618% | 97 | -1.8968% | 174 | 171 | -3.04 | 0.0000% | n/a |
| `same-window` | trailing_entry_h=24 | -0.8384% | 113 | -0.1742% | 172 | 167 | -0.11 | 1.7226% | 1.19 |
| `thick-entry` | entry_trailing_apr=0.5, entry_now_apr=0.3 | 0.0782% | 43 | -0.2105% | 81 | 78 | -0.50 | 1.6863% | 4.16 |
| `patient-exit` | exit_now_apr=-1.0 | -0.3738% | 88 | -1.6679% | 149 | 146 | -2.60 | 0.2288% | 2.65 |
| `all-three` | trailing_entry_h=24, entry_trailing_apr=0.5, entry_now_apr=0.3, exit_now_apr=-1.0 | 0.2329% | 52 | -0.4028% | 97 | 93 | -0.97 | 1.4940% | 3.84 |

Candidate, chosen on the earlier part only: `all-three` (4 variants compared). **INCONCLUSIVE**: the later part holds 19 days and 93 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: enough days no, enough positions yes, excess over cash no, beats the original yes, costs x1.5 no, without best coin no.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
