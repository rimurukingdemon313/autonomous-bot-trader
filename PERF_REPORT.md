# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $196,146.72، المحقّق -$3,352.65، غير المحقّق -$500.63، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -4.15% من رأس ماله الورقي، 509 صفقة مسكّرة، الرابح منها 95. المطابقة: كل الأرقام تطابقت من مصدرين. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-23 02:17 UTC · perf-1.0.1 · cycles so far: 164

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

Marks from 2026-10-07 20:00 UTC to 2026-12-23 02:00 UTC (76.25 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -8,854.4 | -4.4272% | -$4,427.21 |
| **Unrealized** (open positions at their marks, entry fills paid) | 557.5 | 0.2788% | +$278.75 |
| The book if every open position were closed now | -8,350.4 | -4.1752% | -$4,175.20 |

| | |
|---|---|
| Closed positions | 509: 95 won, 414 lost |
| Win rate | 18.7% |
| Average win / average loss | 91.6 bp / -42.4 bp |
| Profit factor | 0.50 |
| Mean net a position | -17.4 bp (t -4.47) |
| Open positions | 3 of 10 slots; on average 26.4% of the capital was deployed |
| Book P&L | -4.1485% |
| Book excess over cash (3.875%/yr on the capital in use) | -4.3881% |
| Annualised excess on the capital deployed | -79.9%/yr |
| The same with costs x1.5 / x2 | -160.1% / -240.3% |
| Maximum drawdown of the book (hourly marks) | 4.7451% |
| t of the daily excess | -3.94 |
| Best coin, and the book's excess without it | INIT: -5.0393% |

### Where it came from

Funding received **9,086 bp**, price moves between the legs **-418 bp**, fills **-17,523 bp**: net **-8,854 bp**. A position earned 17.0 bp before costs and paid 34.4 bp: the costs are 2.02 times the gross. Half the positions were closed within 3.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 177 | 12 | -6,520 bp | -36.8 bp | -8.69 | 274 | -687 | 6,107 |
| 1 to 6 hours | 166 | 36 | -3,527 bp | -21.2 bp | -3.48 | 2,350 | -170 | 5,706 |
| 6 to 24 hours | 117 | 30 | -1 bp | -0.0 bp | -0.00 | 3,856 | 172 | 4,029 |
| 1 to 3 days | 43 | 14 | 299 bp | 7.0 bp | 0.47 | 1,572 | 198 | 1,471 |
| over 3 days | 6 | 3 | 894 bp | 148.9 bp | 0.95 | 1,035 | 69 | 210 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_decayed | 147 | 7 | -6,026 bp | -41.0 bp | -12.21 | 257 | -1,198 | 5,085 |
| spread_reversed | 259 | 48 | -5,371 bp | -20.7 bp | -5.89 | 3,849 | -303 | 8,917 |
| rebalance | 103 | 40 | 2,542 bp | 24.7 bp | 1.57 | 4,981 | 1,083 | 3,521 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 287 | 33 | -8,368 bp | -29.2 bp | -11.93 | 1,802 | -250 | 9,919 |
| 50 to 100%/yr | 109 | 26 | -1,409 bp | -12.9 bp | -1.58 | 2,122 | 182 | 3,713 |
| 100%/yr or more | 113 | 36 | 922 bp | 8.2 bp | 0.58 | 5,163 | -350 | 3,891 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 318 | 58 | -8,022 bp | -25.2 bp | -7.11 | 3,528 | -738 | 10,812 |
| short mexc / long hyperliquid | 14 | 0 | -652 bp | -46.6 bp | -3.30 | 184 | -375 | 462 |
| short hyperliquid / long gate | 13 | 2 | -225 bp | -17.3 bp | -1.10 | 258 | 24 | 507 |
| short hyperliquid / long mexc | 13 | 3 | -140 bp | -10.8 bp | -0.61 | 351 | -61 | 429 |
| short dydx / long gate | 4 | 0 | -112 bp | -28.0 bp | -4.56 | 32 | 16 | 160 |
| short gate / long hyperliquid | 31 | 7 | -100 bp | -3.2 bp | -0.22 | 820 | 289 | 1,209 |
| short dydx / long mexc | 1 | 0 | -36 bp | -35.7 bp | n/a | 0 | -2 | 34 |
| short gate / long mexc | 115 | 25 | 434 bp | 3.8 bp | 0.29 | 3,914 | 430 | 3,910 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| a first entry, or later | 155 | 24 | -4,654 bp | -30.0 bp | -9.37 | 1,418 | -701 | 5,371 |
| within 6 hours of the coin's previous exit | 354 | 71 | -4,200 bp | -11.9 bp | -2.20 | 7,668 | 284 | 12,152 |

67 coins were traded and 59 of them lost. The five worst and the five best:

| Coin | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| EVAA | 70 | 14 | -1,549 bp | -22.1 bp | -1.88 | 1,396 | -565 | 2,380 |
| AKE | 26 | 3 | -1,005 bp | -38.6 bp | -3.57 | 262 | -382 | 884 |
| SOXL | 22 | 1 | -755 bp | -34.3 bp | -10.62 | 135 | -142 | 748 |
| IRYS | 18 | 3 | -620 bp | -34.5 bp | -4.50 | 212 | -220 | 612 |
| TRUMP | 13 | 0 | -425 bp | -32.7 bp | -9.23 | 27 | 55 | 507 |
| INIT | 17 | 9 | 799 bp | 47.0 bp | 1.06 | 1,864 | -445 | 620 |
| IOST | 4 | 3 | 450 bp | 112.4 bp | 0.98 | 358 | 227 | 136 |
| ZETA | 5 | 3 | 369 bp | 73.8 bp | 0.79 | 165 | 373 | 169 |
| BULLA | 10 | 5 | 230 bp | 23.1 bp | 0.47 | 308 | 263 | 340 |
| BTW | 53 | 14 | 146 bp | 2.7 bp | 0.12 | 1,872 | 76 | 1,802 |

Concentration: the most traded coin (EVAA) is 13.7% of the positions; by count the book is 21.5 equal coins. Venue pairs: short mexc / long gate 318, short gate / long mexc 116, short gate / long hyperliquid 31, short mexc / long hyperliquid 15, short hyperliquid / long gate 13, short hyperliquid / long mexc 13, short dydx / long gate 5, short dydx / long mexc 1.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| INIT | mexc / hyperliquid | 2026-12-22 15:00 UTC | 294.3%/yr | 415.3 | 137.0 | 16.5 | 535.7 bp | 519.2 bp |
| BTW | gate / mexc | 2026-12-23 00:00 UTC | 1,066.3%/yr | 4.0 | 49.6 | 17.0 | 36.6 bp | 19.6 bp |
| BTC | dydx / gate | 2026-12-23 00:00 UTC | 27.0%/yr | 2.0 | 3.1 | 20.0 | -14.8 bp | -34.8 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 287 positions, mean -29.2 bp (t -11.93) against -2.2 bp for the rest (t of the difference -3.13); 7,738 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 1152 (2026-11-04 23:00 UTC to 2026-12-23 02:00 UTC); days archived: 49; added this cycle: 2026-12-22.

Fidelity: the replay of the original rules reproduces 331 of the radar's 331 real positions opened in these hours to the hundredth of a basis point (331 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-11-30 00:00 UTC; later part to 2026-12-23 03:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `original` | nothing: the registered rules | -1.0230% | 119 | -1.0961% | 214 | 211 | -1.23 | 0.0000% | n/a |
| `same-window` | trailing_entry_h=24 | -1.1526% | 138 | 0.1703% | 223 | 218 | 0.10 | 1.2663% | 0.85 |
| `thick-entry` | entry_trailing_apr=0.5, entry_now_apr=0.3 | 0.0461% | 45 | 0.6168% | 117 | 115 | 0.93 | 1.7129% | 4.09 |
| `patient-exit` | exit_now_apr=-1.0 | -0.6975% | 106 | -0.5253% | 185 | 181 | -0.62 | 0.5708% | 1.53 |
| `all-three` | trailing_entry_h=24, entry_trailing_apr=0.5, entry_now_apr=0.3, exit_now_apr=-1.0 | 0.0720% | 66 | 0.5255% | 126 | 123 | 0.93 | 1.6215% | 2.71 |

Candidate, chosen on the earlier part only: `all-three` (4 variants compared). **INCONCLUSIVE**: the later part holds 24 days and 123 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: enough days no, enough positions yes, excess over cash no, beats the original no, costs x1.5 no, without best coin no.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
