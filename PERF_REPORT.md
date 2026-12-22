# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $196,146.72، المحقّق -$3,352.65، غير المحقّق -$500.63، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -4.34% من رأس ماله الورقي، 502 صفقة مسكّرة، الرابح منها 92. المطابقة: كل الأرقام تطابقت من مصدرين. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-22 10:30 UTC · perf-1.0.1 · cycles so far: 160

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

Marks from 2026-10-07 20:00 UTC to 2026-12-22 10:00 UTC (75.58 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -8,881.3 | -4.4406% | -$4,440.64 |
| **Unrealized** (open positions at their marks, entry fills paid) | 198.7 | 0.0994% | +$99.36 |
| The book if every open position were closed now | -8,736.1 | -4.3680% | -$4,368.02 |

| | |
|---|---|
| Closed positions | 502: 92 won, 410 lost |
| Win rate | 18.3% |
| Average win / average loss | 92.2 bp / -42.3 bp |
| Profit factor | 0.49 |
| Mean net a position | -17.7 bp (t -4.51) |
| Open positions | 3 of 10 slots; on average 26.4% of the capital was deployed |
| Book P&L | -4.3413% |
| Book excess over cash (3.875%/yr on the capital in use) | -4.5795% |
| Annualised excess on the capital deployed | -83.9%/yr |
| The same with costs x1.5 / x2 | -163.6% / -243.2% |
| Maximum drawdown of the book (hourly marks) | 4.7451% |
| t of the daily excess | -4.05 |
| Best coin, and the book's excess without it | INIT: -4.9763% |

### Where it came from

Funding received **8,883 bp**, price moves between the legs **-484 bp**, fills **-17,280 bp**: net **-8,881 bp**. A position earned 16.7 bp before costs and paid 34.4 bp: the costs are 2.06 times the gross. Half the positions were closed within 3.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 173 | 11 | -6,416 bp | -37.1 bp | -8.59 | 263 | -708 | 5,971 |
| 1 to 6 hours | 165 | 35 | -3,527 bp | -21.4 bp | -3.48 | 2,348 | -203 | 5,672 |
| 6 to 24 hours | 115 | 29 | -132 bp | -1.1 bp | -0.14 | 3,664 | 160 | 3,956 |
| 1 to 3 days | 43 | 14 | 299 bp | 7.0 bp | 0.47 | 1,572 | 198 | 1,471 |
| over 3 days | 6 | 3 | 894 bp | 148.9 bp | 0.95 | 1,035 | 69 | 210 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_decayed | 142 | 5 | -5,922 bp | -41.7 bp | -12.20 | 245 | -1,252 | 4,915 |
| spread_reversed | 257 | 47 | -5,502 bp | -21.4 bp | -6.23 | 3,657 | -315 | 8,844 |
| rebalance | 103 | 40 | 2,542 bp | 24.7 bp | 1.57 | 4,981 | 1,083 | 3,521 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 286 | 33 | -8,298 bp | -29.0 bp | -11.85 | 1,799 | -211 | 9,885 |
| 50 to 100%/yr | 109 | 26 | -1,409 bp | -12.9 bp | -1.58 | 2,122 | 182 | 3,713 |
| 100%/yr or more | 107 | 33 | 825 bp | 7.7 bp | 0.52 | 4,962 | -455 | 3,682 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 317 | 58 | -7,952 bp | -25.1 bp | -7.05 | 3,525 | -699 | 10,778 |
| short mexc / long hyperliquid | 14 | 0 | -652 bp | -46.6 bp | -3.30 | 184 | -375 | 462 |
| short gate / long hyperliquid | 30 | 6 | -301 bp | -10.0 bp | -0.75 | 632 | 238 | 1,170 |
| short hyperliquid / long gate | 13 | 2 | -225 bp | -17.3 bp | -1.10 | 258 | 24 | 507 |
| short hyperliquid / long mexc | 13 | 3 | -140 bp | -10.8 bp | -0.61 | 351 | -61 | 429 |
| short dydx / long gate | 4 | 0 | -112 bp | -28.0 bp | -4.56 | 32 | 16 | 160 |
| short dydx / long mexc | 1 | 0 | -36 bp | -35.7 bp | n/a | 0 | -2 | 34 |
| short gate / long mexc | 110 | 23 | 537 bp | 4.9 bp | 0.36 | 3,901 | 376 | 3,740 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| a first entry, or later | 155 | 24 | -4,654 bp | -30.0 bp | -9.37 | 1,418 | -701 | 5,371 |
| within 6 hours of the coin's previous exit | 347 | 68 | -4,227 bp | -12.2 bp | -2.23 | 7,464 | 217 | 11,909 |

67 coins were traded and 59 of them lost. The five worst and the five best:

| Coin | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| EVAA | 70 | 14 | -1,549 bp | -22.1 bp | -1.88 | 1,396 | -565 | 2,380 |
| AKE | 26 | 3 | -1,005 bp | -38.6 bp | -3.57 | 262 | -382 | 884 |
| SOXL | 22 | 1 | -755 bp | -34.3 bp | -10.62 | 135 | -142 | 748 |
| IRYS | 18 | 3 | -620 bp | -34.5 bp | -4.50 | 212 | -220 | 612 |
| TRUMP | 13 | 0 | -425 bp | -32.7 bp | -9.23 | 27 | 55 | 507 |
| INIT | 16 | 8 | 599 bp | 37.4 bp | 0.81 | 1,676 | -496 | 581 |
| IOST | 4 | 3 | 450 bp | 112.4 bp | 0.98 | 358 | 227 | 136 |
| ZETA | 5 | 3 | 369 bp | 73.8 bp | 0.79 | 165 | 373 | 169 |
| BTW | 48 | 12 | 249 bp | 5.2 bp | 0.21 | 1,859 | 22 | 1,632 |
| BULLA | 10 | 5 | 230 bp | 23.1 bp | 0.47 | 308 | 263 | 340 |

Concentration: the most traded coin (EVAA) is 13.9% of the positions; by count the book is 21.9 equal coins. Venue pairs: short mexc / long gate 318, short gate / long mexc 111, short gate / long hyperliquid 31, short mexc / long hyperliquid 14, short hyperliquid / long gate 13, short hyperliquid / long mexc 13, short dydx / long gate 4, short dydx / long mexc 1.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| INIT | gate / hyperliquid | 2026-12-22 08:00 UTC | 1,105.9%/yr | 34.5 | 213.9 | 19.5 | 228.8 bp | 209.3 bp |
| HOME | mexc / gate | 2026-12-22 09:00 UTC | 28.2%/yr | 0.8 | 3.1 | 17.0 | -13.1 bp | -30.1 bp |
| BTW | gate / mexc | 2026-12-22 10:00 UTC | 1,581.0%/yr | 0.0 | 0.0 | 17.0 | -17.0 bp | -34.0 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 286 positions, mean -29.0 bp (t -11.85) against -2.7 bp for the rest (t of the difference -3.00); 7,525 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 1132 (2026-11-04 23:00 UTC to 2026-12-22 06:00 UTC); days archived: 48; added this cycle: none.

Fidelity: the replay of the original rules reproduces 317 of the radar's 320 real positions opened in these hours to the hundredth of a basis point (320 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-11-30 00:00 UTC; later part to 2026-12-22 07:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `original` | nothing: the registered rules | -1.0230% | 119 | -1.2688% | 203 | 200 | -1.39 | 0.0000% | n/a |
| `same-window` | trailing_entry_h=24 | -1.1526% | 138 | 0.0186% | 213 | 209 | 0.01 | 1.2874% | 0.87 |
| `thick-entry` | entry_trailing_apr=0.5, entry_now_apr=0.3 | 0.0461% | 45 | 0.3943% | 108 | 107 | 0.56 | 1.6631% | 4.00 |
| `patient-exit` | exit_now_apr=-1.0 | -0.6975% | 106 | -0.7541% | 176 | 173 | -0.86 | 0.5147% | 1.40 |
| `all-three` | trailing_entry_h=24, entry_trailing_apr=0.5, entry_now_apr=0.3, exit_now_apr=-1.0 | 0.0720% | 66 | 0.2867% | 120 | 119 | 0.47 | 1.5555% | 2.63 |

Candidate, chosen on the earlier part only: `all-three` (4 variants compared). **INCONCLUSIVE**: the later part holds 23 days and 119 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: enough days no, enough positions yes, excess over cash no, beats the original no, costs x1.5 no, without best coin no.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
