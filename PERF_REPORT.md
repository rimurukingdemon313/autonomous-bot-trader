# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $197,015.50، المحقّق -$3,352.65، غير المحقّق +$368.15، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -3.86% من رأس ماله الورقي، 530 صفقة مسكّرة، الرابح منها 102. المطابقة: كل الأرقام تطابقت من مصدرين. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-29 08:17 UTC · perf-1.0.1 · cycles so far: 201

## 1. TRND-1: the trend desk's paper account

**Reconciled: 34 of 34 checks hold.** Each compares two routes to the same figure.

Last session: 2026-12-24 21:00 UTC. Paper only: no real money.

| | |
|---|---|
| Initial capital | $200,000.00 |
| Equity now | $197,015.50 |
| **Realized** P&L (closed trades, after every cost) | -$3,352.65 from -$3,319.88 gross |
| **Unrealized** P&L (open trades at the last close: a valuation, not a profit) | +$368.15 |
| Net after all costs (realized plus unrealized) | -$2,984.50 (-1.492%) |
| Open positions | 2 |
| Closed trades | 2: 0 won, 2 lost |
| Win rate | 0.0% |
| Average win / average loss | undefined: no winning trade / -$1,676.33 |
| Profit factor | 0.00 |
| Maximum drawdown, session closes | $8,359.66 |
| Maximum drawdown, inside a day | $8,490.31 |
| Below the peak now | $4,273.60 |
| Gross exposure | $47,445.11, 0.24x the equity |
| Loss if every stop were hit from here | $2,845.05 (limit $8,000.00) |
| Losing days | 18 of 34 |

Trade statistics: sample **insufficient** (2 closed). A ratio over no closed trade does not exist and is not shown as zero.

### Open positions and where the risk sits

| Index | Units | Entry | Mark | Move | Unrealized | Notional | Share of gross | Stop | Loss at the stop from here |
|---|---|---|---|---|---|---|---|---|---|
| GER40 | 0.84 | 26,268.04 | 26,304.87 | 0.14% | +$33.11 | $23,649.38 | 49.8% | 24,727.28 | $1,418.33 |
| UK100 | 1.7 | 10,783.50 | 10,937.50 | 1.43% | +$335.04 | $23,795.73 | 50.2% | 10,281.72 | $1,426.72 |

Concentration: 2 positions, the largest 50.2% of the gross; by size that is 2.0 equal positions, and by risk it is **one**: four equity indices, all long: one risk factor held four times.

### Against a benchmark

| | Since the start | What it is |
|---|---|---|
| The desk | -$2,984.50 | realized plus unrealized, after costs |
| Cash | +$959.46 | 3.875% a year on the starting balance for 45.19 days |
| The same indices bought and held | n/a | after an exit, holding on needs the index's later closes: not in these files |
| The same positions at one times the account | n/a | not computable from these files |

### Month by month, against the $4,000 target (a target, never a quota)

| Month | Days | Net | Of $4,000 |
|---|---|---|---|
| 2026-11 | 16 | -$4,375.51 | -109.4% |
| 2026-12 | 18 | +$1,391.01 | 34.8% |

## 2. RADAR-1: the funding radar's paper ledger

**Reconciled: 24 of 24 checks hold.** Each compares two routes to the same figure.

Marks from 2026-10-07 20:00 UTC to 2026-12-29 08:00 UTC (82.50 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -7,736.0 | -3.8680% | -$3,867.99 |
| **Unrealized** (open positions at their marks, entry fills paid) | 24.4 | 0.0122% | +$12.18 |
| The book if every open position were closed now | -7,796.6 | -3.8983% | -$3,898.31 |

| | |
|---|---|
| Closed positions | 530: 102 won, 428 lost |
| Win rate | 19.2% |
| Average win / average loss | 101.3 bp / -42.2 bp |
| Profit factor | 0.57 |
| Mean net a position | -14.6 bp (t -3.35) |
| Open positions | 5 of 10 slots; on average 25.6% of the capital was deployed |
| Book P&L | -3.8558% |
| Book excess over cash (3.875%/yr on the capital in use) | -4.1216% |
| Annualised excess on the capital deployed | -71.5%/yr |
| The same with costs x1.5 / x2 | -151.4% / -231.3% |
| Maximum drawdown of the book (hourly marks) | 4.7451% |
| t of the daily excess | -3.38 |
| Best coin, and the book's excess without it | INIT: -5.1081% |

### Where it came from

Funding received **10,153 bp**, price moves between the legs **358 bp**, fills **-18,247 bp**: net **-7,736 bp**. A position earned 19.8 bp before costs and paid 34.4 bp: the costs are 1.74 times the gross. Half the positions were closed within 3.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 185 | 14 | -6,683 bp | -36.1 bp | -8.73 | 273 | -572 | 6,384 |
| 1 to 6 hours | 173 | 37 | -3,702 bp | -21.4 bp | -3.65 | 2,432 | -190 | 5,944 |
| 1 to 3 days | 44 | 14 | 275 bp | 6.3 bp | 0.44 | 1,578 | 202 | 1,505 |
| over 3 days | 7 | 3 | 884 bp | 126.2 bp | 0.94 | 1,066 | 68 | 250 |
| 6 to 24 hours | 121 | 34 | 1,490 bp | 12.3 bp | 0.99 | 4,805 | 850 | 4,164 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_decayed | 148 | 7 | -6,062 bp | -41.0 bp | -12.28 | 257 | -1,200 | 5,119 |
| spread_reversed | 278 | 54 | -5,343 bp | -19.2 bp | -5.52 | 4,283 | -52 | 9,574 |
| rebalance | 104 | 41 | 3,670 bp | 35.3 bp | 1.88 | 5,613 | 1,610 | 3,554 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 289 | 33 | -8,402 bp | -29.1 bp | -11.97 | 1,839 | -247 | 9,993 |
| 50 to 100%/yr | 117 | 27 | -1,655 bp | -14.1 bp | -1.85 | 2,146 | 184 | 3,985 |
| 100%/yr or more | 124 | 42 | 2,321 bp | 18.7 bp | 1.18 | 6,168 | 421 | 4,269 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 331 | 60 | -8,260 bp | -25.0 bp | -7.25 | 3,752 | -758 | 11,254 |
| short hyperliquid / long gate | 13 | 2 | -225 bp | -17.3 bp | -1.10 | 258 | 24 | 507 |
| short hyperliquid / long mexc | 13 | 3 | -140 bp | -10.8 bp | -0.61 | 351 | -61 | 429 |
| short dydx / long gate | 5 | 0 | -122 bp | -24.4 bp | -4.07 | 63 | 15 | 200 |
| short gate / long hyperliquid | 32 | 8 | -37 bp | -1.2 bp | -0.08 | 822 | 389 | 1,248 |
| short dydx / long mexc | 1 | 0 | -36 bp | -35.7 bp | n/a | 0 | -2 | 34 |
| short mexc / long hyperliquid | 15 | 1 | 475 bp | 31.6 bp | 0.40 | 817 | 153 | 495 |
| short gate / long mexc | 120 | 28 | 609 bp | 5.1 bp | 0.40 | 4,090 | 599 | 4,080 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| a first entry, or later | 163 | 26 | -4,804 bp | -29.5 bp | -9.40 | 1,467 | -623 | 5,649 |
| within 6 hours of the coin's previous exit | 367 | 76 | -2,932 bp | -8.0 bp | -1.31 | 8,686 | 981 | 12,598 |

71 coins were traded and 63 of them lost. The five worst and the five best:

| Coin | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| EVAA | 70 | 14 | -1,549 bp | -22.1 bp | -1.88 | 1,396 | -565 | 2,380 |
| AKE | 26 | 3 | -1,005 bp | -38.6 bp | -3.57 | 262 | -382 | 884 |
| SOXL | 22 | 1 | -755 bp | -34.3 bp | -10.62 | 135 | -142 | 748 |
| IRYS | 18 | 3 | -620 bp | -34.5 bp | -4.50 | 212 | -220 | 612 |
| TRUMP | 13 | 0 | -425 bp | -32.7 bp | -9.23 | 27 | 55 | 507 |
| INIT | 19 | 11 | 1,990 bp | 104.7 bp | 1.51 | 2,499 | 183 | 692 |
| IOST | 4 | 3 | 450 bp | 112.4 bp | 0.98 | 358 | 227 | 136 |
| ZETA | 5 | 3 | 369 bp | 73.8 bp | 0.79 | 165 | 373 | 169 |
| BTW | 58 | 17 | 360 bp | 6.2 bp | 0.30 | 2,047 | 285 | 1,972 |
| BULLA | 10 | 5 | 230 bp | 23.1 bp | 0.47 | 308 | 263 | 340 |

Concentration: the most traded coin (EVAA) is 13.1% of the positions; by count the book is 22.2 equal coins. Venue pairs: short mexc / long gate 332, short gate / long mexc 124, short gate / long hyperliquid 32, short mexc / long hyperliquid 15, short hyperliquid / long gate 13, short hyperliquid / long mexc 13, short dydx / long gate 5, short dydx / long mexc 1.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| PEPE | gate / mexc | 2026-12-28 18:00 UTC | 25.3%/yr | 3.3 | -6.5 | 17.0 | -20.2 bp | -37.2 bp |
| MAGMA | mexc / gate | 2026-12-28 19:00 UTC | 94.5%/yr | 13.2 | -4.2 | 17.0 | -8.1 bp | -25.1 bp |
| SOXS | gate / mexc | 2026-12-28 21:00 UTC | 25.9%/yr | 25.1 | -10.9 | 17.0 | -2.8 bp | -19.8 bp |
| KORU | gate / mexc | 2026-12-29 01:00 UTC | 99.0%/yr | 101.0 | -10.3 | 17.0 | 73.6 bp | 56.6 bp |
| SOXL | gate / mexc | 2026-12-29 04:00 UTC | 25.6%/yr | 1.3 | -2.5 | 17.0 | -18.2 bp | -35.2 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 289 positions, mean -29.1 bp (t -11.97) against 2.8 bp for the rest (t of the difference -3.41); 9,200 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 1302 (2026-11-04 23:00 UTC to 2026-12-29 08:00 UTC); days archived: 55; added this cycle: none.

Fidelity: the replay of the original rules reproduces 354 of the radar's 354 real positions opened in these hours to the hundredth of a basis point (354 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-12-03 00:00 UTC; later part to 2026-12-29 09:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `original` | nothing: the registered rules | -1.7656% | 166 | -0.0712% | 190 | 185 | -0.08 | 0.0000% | n/a |
| `same-window` | trailing_entry_h=24 | -1.5897% | 174 | 1.0145% | 220 | 212 | 0.60 | 1.0857% | 0.73 |
| `thick-entry` | entry_trailing_apr=0.5, entry_now_apr=0.3 | -0.1074% | 66 | 1.0792% | 116 | 113 | 1.41 | 1.1504% | 3.19 |
| `patient-exit` | exit_now_apr=-1.0 | -1.4815% | 148 | 0.5519% | 163 | 158 | 0.67 | 0.6231% | 1.66 |
| `all-three` | trailing_entry_h=24, entry_trailing_apr=0.5, entry_now_apr=0.3, exit_now_apr=-1.0 | -0.2727% | 91 | 1.3466% | 124 | 119 | 2.04 | 1.4177% | 2.26 |

Candidate, chosen on the earlier part only: `thick-entry` (4 variants compared). **INCONCLUSIVE**: the later part holds 27 days and 113 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: enough days no, enough positions yes, excess over cash no, beats the original yes, costs x1.5 no, without best coin yes.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
