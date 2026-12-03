# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $196,530.53، المحقّق -$3,352.65، غير المحقّق -$116.82، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -3.89% من رأس ماله الورقي، 347 صفقة مسكّرة، الرابح منها 59. المطابقة: كل الأرقام تطابقت من مصدرين. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-03 07:17 UTC · perf-1.0.1 · cycles so far: 79

## 1. TRND-1: the trend desk's paper account

**Reconciled: 34 of 34 checks hold.** Each compares two routes to the same figure.

Last session: 2026-12-02 21:00 UTC. Paper only: no real money.

| | |
|---|---|
| Initial capital | $200,000.00 |
| Equity now | $196,530.53 |
| **Realized** P&L (closed trades, after every cost) | -$3,352.65 from -$3,319.88 gross |
| **Unrealized** P&L (open trades at the last close: a valuation, not a profit) | -$116.82 |
| Net after all costs (realized plus unrealized) | -$3,469.47 (-1.735%) |
| Open positions | 2 |
| Closed trades | 2: 0 won, 2 lost |
| Win rate | 0.0% |
| Average win / average loss | undefined: no winning trade / -$1,676.33 |
| Profit factor | 0.00 |
| Maximum drawdown, session closes | $8,359.66 |
| Maximum drawdown, inside a day | $8,490.31 |
| Below the peak now | $4,758.57 |
| Gross exposure | $47,803.62, 0.24x the equity |
| Loss if every stop were hit from here | $2,866.53 (limit $8,000.00) |
| Losing days | 11 of 18 |

Trade statistics: sample **insufficient** (2 closed). A ratio over no closed trade does not exist and is not shown as zero.

### Open positions and where the risk sits

| Index | Units | Entry | Mark | Move | Unrealized | Notional | Share of gross | Stop | Loss at the stop from here |
|---|---|---|---|---|---|---|---|---|---|
| GER40 | 0.84 | 26,268.04 | 25,800.49 | -1.78% | -$427.42 | $23,585.94 | 49.3% | 24,253.17 | $1,414.51 |
| UK100 | 1.7 | 10,783.50 | 10,923.60 | 1.30% | +$310.60 | $24,217.68 | 50.7% | 10,268.65 | $1,452.03 |

Concentration: 2 positions, the largest 50.7% of the gross; by size that is 2.0 equal positions, and by risk it is **one**: four equity indices, all long: one risk factor held four times.

### Against a benchmark

| | Since the start | What it is |
|---|---|---|
| The desk | -$3,469.47 | realized plus unrealized, after costs |
| Cash | +$492.34 | 3.875% a year on the starting balance for 23.19 days |
| The same indices bought and held | n/a | after an exit, holding on needs the index's later closes: not in these files |
| The same positions at one times the account | n/a | not computable from these files |

### Month by month, against the $4,000 target (a target, never a quota)

| Month | Days | Net | Of $4,000 |
|---|---|---|---|
| 2026-11 | 16 | -$4,375.51 | -109.4% |
| 2026-12 | 2 | +$906.04 | 22.7% |

## 2. RADAR-1: the funding radar's paper ledger

**Reconciled: 24 of 24 checks hold.** Each compares two routes to the same figure.

Marks from 2026-10-07 20:00 UTC to 2026-12-03 07:00 UTC (56.46 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -7,793.4 | -3.8967% | -$3,896.70 |
| **Unrealized** (open positions at their marks, entry fills paid) | 5.1 | 0.0025% | +$2.53 |
| The book if every open position were closed now | -7,841.8 | -3.9209% | -$3,920.92 |

| | |
|---|---|
| Closed positions | 347: 59 won, 288 lost |
| Win rate | 17.0% |
| Average win / average loss | 67.3 bp / -40.8 bp |
| Profit factor | 0.34 |
| Mean net a position | -22.5 bp (t -6.44) |
| Open positions | 3 of 10 slots; on average 26.5% of the capital was deployed |
| Book P&L | -3.8942% |
| Book excess over cash (3.875%/yr on the capital in use) | -4.0790% |
| Annualised excess on the capital deployed | -100.0%/yr |
| The same with costs x1.5 / x2 | -173.8% / -247.7% |
| Maximum drawdown of the book (hourly marks) | 3.9090% |
| t of the daily excess | -5.44 |
| Best coin, and the book's excess without it | INIT: -4.5048% |

### Where it came from

Funding received **4,500 bp**, price moves between the legs **-348 bp**, fills **-11,945 bp**: net **-7,793 bp**. A position earned 12.0 bp before costs and paid 34.4 bp: the costs are 2.88 times the gross. Half the positions were closed within 3.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 110 | 6 | -3,993 bp | -36.3 bp | -8.51 | 39 | -216 | 3,816 |
| 1 to 6 hours | 120 | 22 | -3,315 bp | -27.6 bp | -4.89 | 1,227 | -433 | 4,109 |
| 6 to 24 hours | 81 | 19 | -875 bp | -10.8 bp | -1.51 | 1,763 | 148 | 2,786 |
| over 3 days | 5 | 2 | -38 bp | -7.7 bp | -0.71 | 168 | -31 | 176 |
| 1 to 3 days | 31 | 10 | 428 bp | 13.8 bp | 0.69 | 1,302 | 184 | 1,058 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_reversed | 180 | 33 | -4,114 bp | -22.9 bp | -5.38 | 2,453 | -382 | 6,185 |
| spread_decayed | 98 | 3 | -3,525 bp | -36.0 bp | -18.34 | 156 | -272 | 3,409 |
| rebalance | 69 | 23 | -154 bp | -2.2 bp | -0.17 | 1,890 | 306 | 2,351 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 213 | 26 | -6,249 bp | -29.3 bp | -10.80 | 1,439 | -328 | 7,360 |
| 50 to 100%/yr | 80 | 17 | -1,311 bp | -16.4 bp | -1.76 | 1,309 | 102 | 2,722 |
| 100%/yr or more | 54 | 16 | -234 bp | -4.3 bp | -0.31 | 1,752 | -123 | 1,863 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 253 | 45 | -6,012 bp | -23.8 bp | -6.32 | 2,722 | -133 | 8,602 |
| short gate / long mexc | 42 | 5 | -1,081 bp | -25.7 bp | -1.69 | 843 | -496 | 1,428 |
| short gate / long hyperliquid | 22 | 4 | -268 bp | -12.2 bp | -1.01 | 297 | 293 | 858 |
| short mexc / long hyperliquid | 7 | 0 | -194 bp | -27.6 bp | -3.28 | 41 | -4 | 231 |
| short hyperliquid / long gate | 10 | 2 | -139 bp | -13.9 bp | -0.68 | 244 | 8 | 390 |
| short hyperliquid / long mexc | 12 | 3 | -77 bp | -6.4 bp | -0.35 | 340 | -21 | 396 |
| short dydx / long gate | 1 | 0 | -23 bp | -22.9 bp | n/a | 13 | 4 | 40 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| within 6 hours of the coin's previous exit | 233 | 41 | -4,708 bp | -20.2 bp | -4.05 | 3,407 | -107 | 8,008 |
| a first entry, or later | 114 | 18 | -3,085 bp | -27.1 bp | -9.13 | 1,093 | -242 | 3,937 |

56 coins were traded and 50 of them lost. The five worst and the five best:

| Coin | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| BTW | 27 | 3 | -1,171 bp | -43.4 bp | -9.07 | 94 | -347 | 918 |
| AKE | 26 | 3 | -1,005 bp | -38.6 bp | -3.57 | 262 | -382 | 884 |
| EVAA | 33 | 8 | -835 bp | -25.3 bp | -3.19 | 403 | -116 | 1,122 |
| SOXL | 22 | 1 | -755 bp | -34.3 bp | -10.62 | 135 | -142 | 748 |
| IRYS | 18 | 3 | -620 bp | -34.5 bp | -4.50 | 212 | -220 | 612 |
| INIT | 8 | 5 | 861 bp | 107.6 bp | 1.50 | 1,020 | 132 | 291 |
| IOST | 4 | 3 | 450 bp | 112.4 bp | 0.98 | 358 | 227 | 136 |
| BULLA | 10 | 5 | 230 bp | 23.1 bp | 0.47 | 308 | 263 | 340 |
| ACE | 2 | 1 | 127 bp | 63.7 bp | 0.66 | 170 | 23 | 66 |
| RSR | 3 | 3 | 58 bp | 19.4 bp | 1.47 | 67 | 98 | 107 |

Concentration: the most traded coin (EVAA) is 9.4% of the positions; by count the book is 24.0 equal coins. Venue pairs: short mexc / long gate 254, short gate / long mexc 43, short gate / long hyperliquid 23, short hyperliquid / long mexc 12, short hyperliquid / long gate 10, short mexc / long hyperliquid 7, short dydx / long gate 1.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| FIGHT | mexc / gate | 2026-12-01 23:00 UTC | 148.2%/yr | 61.6 | -25.1 | 17.0 | 19.5 bp | 2.5 bp |
| TRUMP | gate / hyperliquid | 2026-12-03 02:00 UTC | 31.0%/yr | 2.0 | 20.1 | 19.5 | 2.6 bp | -16.9 bp |
| MEME | gate / mexc | 2026-12-03 07:00 UTC | 110.0%/yr | 0.0 | 0.0 | 17.0 | -17.0 bp | -34.0 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 213 positions, mean -29.3 bp (t -10.80) against -11.5 bp for the rest (t of the difference -2.14); 3,794 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 677 (2026-11-04 23:00 UTC to 2026-12-03 07:00 UTC); days archived: 29; added this cycle: none.

Fidelity: the replay of the original rules reproduces 169 of the radar's 169 real positions opened in these hours to the hundredth of a basis point (169 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-11-20 00:00 UTC; later part to 2026-12-03 08:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `original` | nothing: the registered rules | -0.3345% | 68 | -1.4754% | 103 | 100 | -4.47 | 0.0000% | n/a |
| `same-window` | trailing_entry_h=24 | -0.3547% | 79 | -1.2929% | 100 | 96 | -5.55 | 0.1826% | 0.67 |
| `thick-entry` | entry_trailing_apr=0.5, entry_now_apr=0.3 | 0.1423% | 33 | -0.2844% | 37 | 35 | -2.31 | 1.1911% | 4.17 |
| `patient-exit` | exit_now_apr=-1.0 | -0.0722% | 60 | -1.4501% | 92 | 88 | -4.01 | 0.0254% | 0.43 |
| `all-three` | trailing_entry_h=24, entry_trailing_apr=0.5, entry_now_apr=0.3, exit_now_apr=-1.0 | 0.2882% | 40 | -0.5620% | 54 | 50 | -2.94 | 0.9135% | 5.33 |

Candidate, chosen on the earlier part only: `all-three` (4 variants compared). **INCONCLUSIVE**: the later part holds 14 days and 50 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: enough days no, enough positions yes, excess over cash no, beats the original yes, costs x1.5 no, without best coin no.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
