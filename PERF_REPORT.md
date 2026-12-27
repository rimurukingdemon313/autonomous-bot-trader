# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $196,948.53، المحقّق -$3,352.65، غير المحقّق +$301.18، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -3.81% من رأس ماله الورقي، 523 صفقة مسكّرة، الرابح منها 100. المطابقة: كل الأرقام تطابقت من مصدرين. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-27 16:17 UTC · perf-1.0.1 · cycles so far: 192

## 1. TRND-1: the trend desk's paper account

**Reconciled: 34 of 34 checks hold.** Each compares two routes to the same figure.

Last session: 2026-12-23 21:00 UTC. Paper only: no real money.

| | |
|---|---|
| Initial capital | $200,000.00 |
| Equity now | $196,948.53 |
| **Realized** P&L (closed trades, after every cost) | -$3,352.65 from -$3,319.88 gross |
| **Unrealized** P&L (open trades at the last close: a valuation, not a profit) | +$301.18 |
| Net after all costs (realized plus unrealized) | -$3,051.47 (-1.526%) |
| Open positions | 2 |
| Closed trades | 2: 0 won, 2 lost |
| Win rate | 0.0% |
| Average win / average loss | undefined: no winning trade / -$1,676.33 |
| Profit factor | 0.00 |
| Maximum drawdown, session closes | $8,359.66 |
| Maximum drawdown, inside a day | $8,490.31 |
| Below the peak now | $4,340.57 |
| Gross exposure | $47,350.29, 0.24x the equity |
| Loss if every stop were hit from here | $2,839.36 (limit $8,000.00) |
| Losing days | 18 of 33 |

Trade statistics: sample **insufficient** (2 closed). A ratio over no closed trade does not exist and is not shown as zero.

### Open positions and where the risk sits

| Index | Units | Entry | Mark | Move | Unrealized | Notional | Share of gross | Stop | Loss at the stop from here |
|---|---|---|---|---|---|---|---|---|---|
| GER40 | 0.84 | 26,268.04 | 26,304.87 | 0.14% | +$33.12 | $23,657.48 | 50.0% | 24,727.28 | $1,418.82 |
| UK100 | 1.7 | 10,783.50 | 10,906.90 | 1.14% | +$268.06 | $23,692.81 | 50.0% | 10,252.96 | $1,420.54 |

Concentration: 2 positions, the largest 50.0% of the gross; by size that is 2.0 equal positions, and by risk it is **one**: four equity indices, all long: one risk factor held four times.

### Against a benchmark

| | Since the start | What it is |
|---|---|---|
| The desk | -$3,051.47 | realized plus unrealized, after costs |
| Cash | +$938.23 | 3.875% a year on the starting balance for 44.19 days |
| The same indices bought and held | n/a | after an exit, holding on needs the index's later closes: not in these files |
| The same positions at one times the account | n/a | not computable from these files |

### Month by month, against the $4,000 target (a target, never a quota)

| Month | Days | Net | Of $4,000 |
|---|---|---|---|
| 2026-11 | 16 | -$4,375.51 | -109.4% |
| 2026-12 | 17 | +$1,324.04 | 33.1% |

## 2. RADAR-1: the funding radar's paper ledger

**Reconciled: 24 of 24 checks hold.** Each compares two routes to the same figure.

Marks from 2026-10-07 20:00 UTC to 2026-12-27 16:00 UTC (80.83 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -7,604.2 | -3.8021% | -$3,802.10 |
| **Unrealized** (open positions at their marks, entry fills paid) | -17.0 | -0.0085% | -$8.50 |
| The book if every open position were closed now | -7,638.2 | -3.8191% | -$3,819.10 |

| | |
|---|---|
| Closed positions | 523: 100 won, 423 lost |
| Win rate | 19.1% |
| Average win / average loss | 103.0 bp / -42.3 bp |
| Profit factor | 0.58 |
| Mean net a position | -14.5 bp (t -3.29) |
| Open positions | 1 of 10 slots; on average 25.7% of the capital was deployed |
| Book P&L | -3.8106% |
| Book excess over cash (3.875%/yr on the capital in use) | -4.0392% |
| Annualised excess on the capital deployed | -71.1%/yr |
| The same with costs x1.5 / x2 | -150.5% / -230.0% |
| Maximum drawdown of the book (hourly marks) | 4.7451% |
| t of the daily excess | -3.35 |
| Best coin, and the book's excess without it | INIT: -5.0257% |

### Where it came from

Funding received **10,118 bp**, price moves between the legs **287 bp**, fills **-18,009 bp**: net **-7,604 bp**. A position earned 19.9 bp before costs and paid 34.4 bp: the costs are 1.73 times the gross. Half the positions were closed within 3.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 183 | 14 | -6,614 bp | -36.1 bp | -8.64 | 273 | -571 | 6,316 |
| 1 to 6 hours | 169 | 36 | -3,621 bp | -21.4 bp | -3.57 | 2,408 | -221 | 5,808 |
| 1 to 3 days | 44 | 14 | 275 bp | 6.3 bp | 0.44 | 1,578 | 202 | 1,505 |
| over 3 days | 7 | 3 | 884 bp | 126.2 bp | 0.94 | 1,066 | 68 | 250 |
| 6 to 24 hours | 120 | 33 | 1,472 bp | 12.3 bp | 0.98 | 4,793 | 809 | 4,130 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_decayed | 147 | 7 | -6,026 bp | -41.0 bp | -12.21 | 257 | -1,198 | 5,085 |
| spread_reversed | 272 | 52 | -5,248 bp | -19.3 bp | -5.44 | 4,248 | -125 | 9,370 |
| rebalance | 104 | 41 | 3,670 bp | 35.3 bp | 1.88 | 5,613 | 1,610 | 3,554 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 289 | 33 | -8,402 bp | -29.1 bp | -11.97 | 1,839 | -247 | 9,993 |
| 50 to 100%/yr | 112 | 26 | -1,523 bp | -13.6 bp | -1.71 | 2,123 | 169 | 3,815 |
| 100%/yr or more | 122 | 41 | 2,320 bp | 19.0 bp | 1.18 | 6,156 | 365 | 4,201 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 326 | 59 | -8,167 bp | -25.1 bp | -7.17 | 3,731 | -814 | 11,084 |
| short hyperliquid / long gate | 13 | 2 | -225 bp | -17.3 bp | -1.10 | 258 | 24 | 507 |
| short hyperliquid / long mexc | 13 | 3 | -140 bp | -10.8 bp | -0.61 | 351 | -61 | 429 |
| short dydx / long gate | 5 | 0 | -122 bp | -24.4 bp | -4.07 | 63 | 15 | 200 |
| short gate / long hyperliquid | 32 | 8 | -37 bp | -1.2 bp | -0.08 | 822 | 389 | 1,248 |
| short dydx / long mexc | 1 | 0 | -36 bp | -35.7 bp | n/a | 0 | -2 | 34 |
| short mexc / long hyperliquid | 15 | 1 | 475 bp | 31.6 bp | 0.40 | 817 | 153 | 495 |
| short gate / long mexc | 118 | 27 | 648 bp | 5.5 bp | 0.43 | 4,077 | 583 | 4,012 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| a first entry, or later | 161 | 25 | -4,797 bp | -29.8 bp | -9.42 | 1,454 | -670 | 5,581 |
| within 6 hours of the coin's previous exit | 362 | 75 | -2,807 bp | -7.8 bp | -1.25 | 8,664 | 957 | 12,428 |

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
| BTW | 56 | 16 | 360 bp | 6.4 bp | 0.30 | 2,035 | 229 | 1,904 |
| BULLA | 10 | 5 | 230 bp | 23.1 bp | 0.47 | 308 | 263 | 340 |

Concentration: the most traded coin (EVAA) is 13.4% of the positions; by count the book is 21.9 equal coins. Venue pairs: short mexc / long gate 327, short gate / long mexc 118, short gate / long hyperliquid 32, short mexc / long hyperliquid 15, short hyperliquid / long gate 13, short hyperliquid / long mexc 13, short dydx / long gate 5, short dydx / long mexc 1.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| BIGTIME | mexc / gate | 2026-12-27 16:00 UTC | 58.2%/yr | 0.0 | 0.0 | 17.0 | -17.0 bp | -34.0 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 289 positions, mean -29.1 bp (t -11.97) against 3.4 bp for the rest (t of the difference -3.38); 9,386 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 1262 (2026-11-04 23:00 UTC to 2026-12-27 16:00 UTC); days archived: 53; added this cycle: none.

Fidelity: the replay of the original rules reproduces 343 of the radar's 343 real positions opened in these hours to the hundredth of a basis point (343 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-12-02 00:00 UTC; later part to 2026-12-27 17:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `original` | nothing: the registered rules | -1.5503% | 150 | -0.2380% | 195 | 194 | -0.25 | 0.0000% | n/a |
| `same-window` | trailing_entry_h=24 | -1.5205% | 163 | 0.7880% | 217 | 213 | 0.47 | 1.0260% | 0.69 |
| `thick-entry` | entry_trailing_apr=0.5, entry_now_apr=0.3 | -0.0958% | 58 | 1.1044% | 115 | 114 | 1.45 | 1.3424% | 3.45 |
| `patient-exit` | exit_now_apr=-1.0 | -1.2473% | 133 | 0.3490% | 168 | 167 | 0.40 | 0.5870% | 1.55 |
| `all-three` | trailing_entry_h=24, entry_trailing_apr=0.5, entry_now_apr=0.3, exit_now_apr=-1.0 | -0.1988% | 83 | 1.0883% | 122 | 120 | 1.73 | 1.3263% | 2.18 |

Candidate, chosen on the earlier part only: `thick-entry` (4 variants compared). **INCONCLUSIVE**: the later part holds 26 days and 114 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: enough days no, enough positions yes, excess over cash no, beats the original yes, costs x1.5 yes, without best coin yes.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
