# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $196,247.98، المحقّق -$3,352.65، غير المحقّق -$399.37، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -4.57% من رأس ماله الورقي، 430 صفقة مسكّرة، الرابح منها 76. المطابقة: كل الأرقام تطابقت من مصدرين. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-11 23:44 UTC · perf-1.0.1 · cycles so far: 109

## 1. TRND-1: the trend desk's paper account

**Reconciled: 34 of 34 checks hold.** Each compares two routes to the same figure.

Last session: 2026-12-10 21:00 UTC. Paper only: no real money.

| | |
|---|---|
| Initial capital | $200,000.00 |
| Equity now | $196,247.98 |
| **Realized** P&L (closed trades, after every cost) | -$3,352.65 from -$3,319.88 gross |
| **Unrealized** P&L (open trades at the last close: a valuation, not a profit) | -$399.37 |
| Net after all costs (realized plus unrealized) | -$3,752.02 (-1.876%) |
| Open positions | 2 |
| Closed trades | 2: 0 won, 2 lost |
| Win rate | 0.0% |
| Average win / average loss | undefined: no winning trade / -$1,676.33 |
| Profit factor | 0.00 |
| Maximum drawdown, session closes | $8,359.66 |
| Maximum drawdown, inside a day | $8,490.31 |
| Below the peak now | $5,041.12 |
| Gross exposure | $47,438.32, 0.24x the equity |
| Loss if every stop were hit from here | $2,844.62 (limit $8,000.00) |
| Losing days | 14 of 24 |

Trade statistics: sample **insufficient** (2 closed). A ratio over no closed trade does not exist and is not shown as zero.

### Open positions and where the risk sits

| Index | Units | Entry | Mark | Move | Unrealized | Notional | Share of gross | Stop | Loss at the stop from here |
|---|---|---|---|---|---|---|---|---|---|
| GER40 | 0.84 | 26,268.04 | 25,604.30 | -2.53% | -$605.82 | $23,370.22 | 49.3% | 24,068.75 | $1,401.57 |
| UK100 | 1.7 | 10,783.50 | 10,876.80 | 0.87% | +$206.45 | $24,068.10 | 50.7% | 10,224.66 | $1,443.05 |

Concentration: 2 positions, the largest 50.7% of the gross; by size that is 2.0 equal positions, and by risk it is **one**: four equity indices, all long: one risk factor held four times.

### Against a benchmark

| | Since the start | What it is |
|---|---|---|
| The desk | -$3,752.02 | realized plus unrealized, after costs |
| Cash | +$662.20 | 3.875% a year on the starting balance for 31.19 days |
| The same indices bought and held | n/a | after an exit, holding on needs the index's later closes: not in these files |
| The same positions at one times the account | n/a | not computable from these files |

### Month by month, against the $4,000 target (a target, never a quota)

| Month | Days | Net | Of $4,000 |
|---|---|---|---|
| 2026-11 | 16 | -$4,375.51 | -109.4% |
| 2026-12 | 8 | +$623.49 | 15.6% |

## 2. RADAR-1: the funding radar's paper ledger

**Reconciled: 24 of 24 checks hold.** Each compares two routes to the same figure.

Marks from 2026-10-07 20:00 UTC to 2026-12-11 23:00 UTC (65.12 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -9,119.5 | -4.5598% | -$4,559.75 |
| **Unrealized** (open positions at their marks, entry fills paid) | -25.9 | -0.0130% | -$12.96 |
| The book if every open position were closed now | -9,213.4 | -4.6067% | -$4,606.71 |

| | |
|---|---|
| Closed positions | 430: 76 won, 354 lost |
| Win rate | 17.7% |
| Average win / average loss | 77.6 bp / -42.4 bp |
| Profit factor | 0.39 |
| Mean net a position | -21.2 bp (t -5.97) |
| Open positions | 4 of 10 slots; on average 26.3% of the capital was deployed |
| Book P&L | -4.5727% |
| Book excess over cash (3.875%/yr on the capital in use) | -4.7876% |
| Annualised excess on the capital deployed | -102.6%/yr |
| The same with costs x1.5 / x2 | -182.6% / -262.6% |
| Maximum drawdown of the book (hourly marks) | 4.7451% |
| t of the daily excess | -5.27 |
| Best coin, and the book's excess without it | INIT: -5.2134% |

### Where it came from

Funding received **6,044 bp**, price moves between the legs **-363 bp**, fills **-14,800 bp**: net **-9,120 bp**. A position earned 13.2 bp before costs and paid 34.4 bp: the costs are 2.61 times the gross. Half the positions were closed within 3.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 149 | 9 | -5,586 bp | -37.5 bp | -7.94 | 160 | -595 | 5,151 |
| 1 to 6 hours | 145 | 29 | -3,131 bp | -21.6 bp | -3.18 | 1,956 | -114 | 4,972 |
| 6 to 24 hours | 94 | 23 | -786 bp | -8.4 bp | -1.23 | 2,272 | 176 | 3,233 |
| over 3 days | 5 | 2 | -38 bp | -7.7 bp | -0.71 | 168 | -31 | 176 |
| 1 to 3 days | 37 | 13 | 422 bp | 11.4 bp | 0.68 | 1,488 | 202 | 1,268 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_decayed | 131 | 4 | -5,558 bp | -42.4 bp | -11.60 | 222 | -1,244 | 4,537 |
| spread_reversed | 214 | 40 | -4,356 bp | -20.4 bp | -5.19 | 3,108 | -96 | 7,368 |
| rebalance | 85 | 32 | 795 bp | 9.4 bp | 0.70 | 2,713 | 977 | 2,895 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 253 | 30 | -7,420 bp | -29.3 bp | -10.74 | 1,633 | -304 | 8,749 |
| 50 to 100%/yr | 93 | 22 | -1,281 bp | -13.8 bp | -1.48 | 1,601 | 287 | 3,169 |
| 100%/yr or more | 84 | 24 | -419 bp | -5.0 bp | -0.40 | 2,809 | -346 | 2,882 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 280 | 52 | -7,318 bp | -26.1 bp | -6.64 | 3,077 | -874 | 9,520 |
| short gate / long mexc | 86 | 15 | -762 bp | -8.9 bp | -0.78 | 1,952 | 209 | 2,924 |
| short mexc / long hyperliquid | 11 | 0 | -304 bp | -27.6 bp | -4.70 | 48 | 11 | 363 |
| short gate / long hyperliquid | 24 | 4 | -275 bp | -11.5 bp | -1.04 | 339 | 322 | 936 |
| short hyperliquid / long gate | 12 | 2 | -209 bp | -17.4 bp | -1.02 | 244 | 15 | 468 |
| short hyperliquid / long mexc | 13 | 3 | -140 bp | -10.8 bp | -0.61 | 351 | -61 | 429 |
| short dydx / long gate | 4 | 0 | -112 bp | -28.0 bp | -4.56 | 32 | 16 | 160 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| within 6 hours of the coin's previous exit | 294 | 55 | -4,920 bp | -16.7 bp | -3.40 | 4,749 | 420 | 10,089 |
| a first entry, or later | 136 | 21 | -4,200 bp | -30.9 bp | -8.88 | 1,295 | -783 | 4,711 |

60 coins were traded and 53 of them lost. The five worst and the five best:

| Coin | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| BTW | 38 | 6 | -1,471 bp | -38.7 bp | -7.93 | 200 | -378 | 1,292 |
| EVAA | 64 | 14 | -1,346 bp | -21.0 bp | -1.64 | 1,357 | -527 | 2,176 |
| AKE | 26 | 3 | -1,005 bp | -38.6 bp | -3.57 | 262 | -382 | 884 |
| SOXL | 22 | 1 | -755 bp | -34.3 bp | -10.62 | 135 | -142 | 748 |
| IRYS | 18 | 3 | -620 bp | -34.5 bp | -4.50 | 212 | -220 | 612 |
| INIT | 8 | 5 | 861 bp | 107.6 bp | 1.50 | 1,020 | 132 | 291 |
| IOST | 4 | 3 | 450 bp | 112.4 bp | 0.98 | 358 | 227 | 136 |
| ZETA | 5 | 3 | 369 bp | 73.8 bp | 0.79 | 165 | 373 | 169 |
| BULLA | 10 | 5 | 230 bp | 23.1 bp | 0.47 | 308 | 263 | 340 |
| ACE | 2 | 1 | 127 bp | 63.7 bp | 0.66 | 170 | 23 | 66 |

Concentration: the most traded coin (EVAA) is 15.0% of the positions; by count the book is 20.1 equal coins. Venue pairs: short mexc / long gate 282, short gate / long mexc 88, short gate / long hyperliquid 24, short hyperliquid / long mexc 13, short hyperliquid / long gate 12, short mexc / long hyperliquid 11, short dydx / long gate 4.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| BTW | gate / mexc | 2026-12-11 09:00 UTC | 82.4%/yr | 54.6 | -64.4 | 17.0 | -26.8 bp | -43.8 bp |
| POWER | mexc / gate | 2026-12-11 11:00 UTC | 89.2%/yr | 2.2 | 34.4 | 17.0 | 19.6 bp | 2.6 bp |
| AT | mexc / gate | 2026-12-11 14:00 UTC | 38.9%/yr | 2.8 | 12.5 | 17.0 | -1.7 bp | -18.7 bp |
| EVAA | gate / mexc | 2026-12-11 23:00 UTC | 41.0%/yr | 0.0 | 0.0 | 17.0 | -17.0 bp | -34.0 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 253 positions, mean -29.3 bp (t -10.74) against -9.6 bp for the rest (t of the difference -2.43); 4,990 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 882 (2026-11-04 23:00 UTC to 2026-12-11 20:00 UTC); days archived: 37; added this cycle: none.

Fidelity: the replay of the original rules reproduces 245 of the radar's 249 real positions opened in these hours to the hundredth of a basis point (249 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-11-24 00:00 UTC; later part to 2026-12-11 21:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `original` | nothing: the registered rules | -0.5020% | 85 | -1.9580% | 166 | 162 | -3.32 | 0.0000% | n/a |
| `same-window` | trailing_entry_h=24 | -0.7210% | 104 | -0.3221% | 164 | 159 | -0.20 | 1.6359% | 1.13 |
| `thick-entry` | entry_trailing_apr=0.5, entry_now_apr=0.3 | 0.0704% | 43 | -0.2630% | 71 | 69 | -0.64 | 1.6950% | 4.52 |
| `patient-exit` | exit_now_apr=-1.0 | -0.1936% | 76 | -1.7869% | 145 | 139 | -2.94 | 0.1710% | 1.93 |
| `all-three` | trailing_entry_h=24, entry_trailing_apr=0.5, entry_now_apr=0.3, exit_now_apr=-1.0 | 0.2470% | 50 | -0.5103% | 91 | 86 | -1.28 | 1.4477% | 3.86 |

Candidate, chosen on the earlier part only: `all-three` (4 variants compared). **INCONCLUSIVE**: the later part holds 18 days and 86 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: enough days no, enough positions yes, excess over cash no, beats the original yes, costs x1.5 no, without best coin no.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
