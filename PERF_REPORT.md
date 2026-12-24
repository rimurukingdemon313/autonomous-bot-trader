# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $196,146.72، المحقّق -$3,352.65، غير المحقّق -$500.63، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -3.65% من رأس ماله الورقي، 513 صفقة مسكّرة، الرابح منها 98. المطابقة: كل الأرقام تطابقت من مصدرين. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-24 01:34 UTC · perf-1.0.1 · cycles so far: 169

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

Marks from 2026-10-07 20:00 UTC to 2026-12-24 01:00 UTC (77.21 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -7,510.0 | -3.7550% | -$3,754.99 |
| **Unrealized** (open positions at their marks, entry fills paid) | 218.7 | 0.1093% | +$109.34 |
| The book if every open position were closed now | -7,328.3 | -3.6641% | -$3,664.14 |

| | |
|---|---|
| Closed positions | 513: 98 won, 415 lost |
| Win rate | 19.1% |
| Average win / average loss | 103.2 bp / -42.5 bp |
| Profit factor | 0.57 |
| Mean net a position | -14.6 bp (t -3.26) |
| Open positions | 2 of 10 slots; on average 26.3% of the capital was deployed |
| Book P&L | -3.6456% |
| Book excess over cash (3.875%/yr on the capital in use) | -3.8791% |
| Annualised excess on the capital deployed | -69.9%/yr |
| The same with costs x1.5 / x2 | -149.9% / -229.8% |
| Maximum drawdown of the book (hourly marks) | 4.7451% |
| t of the daily excess | -3.20 |
| Best coin, and the book's excess without it | INIT: -4.8656% |

### Where it came from

Funding received **9,888 bp**, price moves between the legs **266 bp**, fills **-17,663 bp**: net **-7,510 bp**. A position earned 19.8 bp before costs and paid 34.4 bp: the costs are 1.74 times the gross. Half the positions were closed within 3.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 179 | 13 | -6,525 bp | -36.5 bp | -8.61 | 276 | -621 | 6,180 |
| 1 to 6 hours | 166 | 36 | -3,527 bp | -21.2 bp | -3.48 | 2,350 | -170 | 5,706 |
| 1 to 3 days | 43 | 14 | 299 bp | 7.0 bp | 0.47 | 1,572 | 198 | 1,471 |
| over 3 days | 6 | 3 | 894 bp | 148.9 bp | 0.95 | 1,035 | 69 | 210 |
| 6 to 24 hours | 119 | 32 | 1,349 bp | 11.3 bp | 0.90 | 4,655 | 790 | 4,096 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_decayed | 147 | 7 | -6,026 bp | -41.0 bp | -12.21 | 257 | -1,198 | 5,085 |
| spread_reversed | 262 | 50 | -5,153 bp | -19.7 bp | -5.43 | 4,017 | -147 | 9,024 |
| rebalance | 104 | 41 | 3,670 bp | 35.3 bp | 1.88 | 5,613 | 1,610 | 3,554 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 287 | 33 | -8,368 bp | -29.2 bp | -11.93 | 1,802 | -250 | 9,919 |
| 50 to 100%/yr | 109 | 26 | -1,409 bp | -12.9 bp | -1.58 | 2,122 | 182 | 3,713 |
| 100%/yr or more | 117 | 39 | 2,267 bp | 19.4 bp | 1.15 | 5,964 | 333 | 4,031 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 319 | 58 | -8,091 bp | -25.4 bp | -7.17 | 3,528 | -772 | 10,846 |
| short hyperliquid / long gate | 13 | 2 | -225 bp | -17.3 bp | -1.10 | 258 | 24 | 507 |
| short hyperliquid / long mexc | 13 | 3 | -140 bp | -10.8 bp | -0.61 | 351 | -61 | 429 |
| short dydx / long gate | 4 | 0 | -112 bp | -28.0 bp | -4.56 | 32 | 16 | 160 |
| short gate / long hyperliquid | 32 | 8 | -37 bp | -1.2 bp | -0.08 | 822 | 389 | 1,248 |
| short dydx / long mexc | 1 | 0 | -36 bp | -35.7 bp | n/a | 0 | -2 | 34 |
| short mexc / long hyperliquid | 15 | 1 | 475 bp | 31.6 bp | 0.40 | 817 | 153 | 495 |
| short gate / long mexc | 116 | 26 | 656 bp | 5.7 bp | 0.43 | 4,080 | 520 | 3,944 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| a first entry, or later | 156 | 24 | -4,722 bp | -30.3 bp | -9.48 | 1,418 | -736 | 5,405 |
| within 6 hours of the coin's previous exit | 357 | 74 | -2,788 bp | -7.8 bp | -1.25 | 8,469 | 1,001 | 12,258 |

68 coins were traded and 60 of them lost. The five worst and the five best:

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
| BTW | 54 | 15 | 368 bp | 6.8 bp | 0.31 | 2,038 | 166 | 1,836 |
| BULLA | 10 | 5 | 230 bp | 23.1 bp | 0.47 | 308 | 263 | 340 |

Concentration: the most traded coin (EVAA) is 13.6% of the positions; by count the book is 21.6 equal coins. Venue pairs: short mexc / long gate 320, short gate / long mexc 116, short gate / long hyperliquid 32, short mexc / long hyperliquid 15, short hyperliquid / long gate 13, short hyperliquid / long mexc 13, short dydx / long gate 5, short dydx / long mexc 1.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| BTC | dydx / gate | 2026-12-23 00:00 UTC | 27.0%/yr | 13.9 | 5.2 | 20.0 | -0.9 bp | -20.9 bp |
| DIA | mexc / gate | 2026-12-23 18:00 UTC | 184.4%/yr | 131.7 | 104.9 | 17.0 | 219.6 bp | 202.6 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 287 positions, mean -29.2 bp (t -11.93) against 3.8 bp for the rest (t of the difference -3.33); 9,457 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 1172 (2026-11-04 23:00 UTC to 2026-12-23 22:00 UTC); days archived: 49; added this cycle: none.

Fidelity: the replay of the original rules reproduces 332 of the radar's 334 real positions opened in these hours to the hundredth of a basis point (334 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-11-30 00:00 UTC; later part to 2026-12-23 23:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `original` | nothing: the registered rules | -1.0230% | 119 | -0.6791% | 217 | 215 | -0.68 | 0.0000% | n/a |
| `same-window` | trailing_entry_h=24 | -1.1526% | 138 | 0.5768% | 227 | 223 | 0.34 | 1.2559% | 0.85 |
| `thick-entry` | entry_trailing_apr=0.5, entry_now_apr=0.3 | 0.0461% | 45 | 1.0319% | 120 | 119 | 1.35 | 1.7110% | 4.08 |
| `patient-exit` | exit_now_apr=-1.0 | -0.6975% | 106 | -0.1205% | 188 | 186 | -0.13 | 0.5586% | 1.49 |
| `all-three` | trailing_entry_h=24, entry_trailing_apr=0.5, entry_now_apr=0.3, exit_now_apr=-1.0 | 0.0720% | 66 | 0.9082% | 130 | 128 | 1.39 | 1.5873% | 2.63 |

Candidate, chosen on the earlier part only: `all-three` (4 variants compared). **INCONCLUSIVE**: the later part holds 24 days and 128 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: enough days no, enough positions yes, excess over cash no, beats the original no, costs x1.5 no, without best coin no.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
