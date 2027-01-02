# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $197,288.52، المحقّق -$3,352.65، غير المحقّق +$641.17، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -4.08% من رأس ماله الورقي، 561 صفقة مسكّرة، الرابح منها 107. المطابقة: كل الأرقام تطابقت من مصدرين. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2027-01-02 06:47 UTC · perf-1.0.1 · cycles so far: 220

## 1. TRND-1: the trend desk's paper account

**Reconciled: 34 of 34 checks hold.** Each compares two routes to the same figure.

Last session: 2026-12-30 21:00 UTC. Paper only: no real money.

| | |
|---|---|
| Initial capital | $200,000.00 |
| Equity now | $197,288.52 |
| **Realized** P&L (closed trades, after every cost) | -$3,352.65 from -$3,319.88 gross |
| **Unrealized** P&L (open trades at the last close: a valuation, not a profit) | +$641.17 |
| Net after all costs (realized plus unrealized) | -$2,711.48 (-1.356%) |
| Open positions | 2 |
| Closed trades | 2: 0 won, 2 lost |
| Win rate | 0.0% |
| Average win / average loss | undefined: no winning trade / -$1,676.33 |
| Profit factor | 0.00 |
| Maximum drawdown, session closes | $8,359.66 |
| Maximum drawdown, inside a day | $8,490.31 |
| Below the peak now | $4,000.58 |
| Gross exposure | $47,621.86, 0.24x the equity |
| Loss if every stop were hit from here | $2,855.66 (limit $8,000.00) |
| Losing days | 18 of 37 |

Trade statistics: sample **insufficient** (2 closed). A ratio over no closed trade does not exist and is not shown as zero.

### Open positions and where the risk sits

| Index | Units | Entry | Mark | Move | Unrealized | Notional | Share of gross | Stop | Loss at the stop from here |
|---|---|---|---|---|---|---|---|---|---|
| GER40 | 0.84 | 26,268.04 | 26,584.31 | 1.20% | +$283.62 | $23,839.89 | 50.1% | 24,989.96 | $1,429.76 |
| UK100 | 1.7 | 10,783.50 | 10,948.10 | 1.53% | +$357.55 | $23,781.97 | 49.9% | 10,291.68 | $1,425.91 |

Concentration: 2 positions, the largest 50.1% of the gross; by size that is 2.0 equal positions, and by risk it is **one**: four equity indices, all long: one risk factor held four times.

### Against a benchmark

| | Since the start | What it is |
|---|---|---|
| The desk | -$2,711.48 | realized plus unrealized, after costs |
| Cash | +$1,086.86 | 3.875% a year on the starting balance for 51.19 days |
| The same indices bought and held | n/a | after an exit, holding on needs the index's later closes: not in these files |
| The same positions at one times the account | n/a | not computable from these files |

### Month by month, against the $4,000 target (a target, never a quota)

| Month | Days | Net | Of $4,000 |
|---|---|---|---|
| 2026-11 | 16 | -$4,375.51 | -109.4% |
| 2026-12 | 21 | +$1,664.03 | 41.6% |

## 2. RADAR-1: the funding radar's paper ledger

**Reconciled: 24 of 24 checks hold.** Each compares two routes to the same figure.

Marks from 2026-10-07 20:00 UTC to 2027-01-02 06:00 UTC (86.42 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -8,133.8 | -4.0669% | -$4,066.91 |
| **Unrealized** (open positions at their marks, entry fills paid) | -35.5 | -0.0178% | -$17.76 |
| The book if every open position were closed now | -8,242.3 | -4.1212% | -$4,121.17 |

| | |
|---|---|
| Closed positions | 561: 107 won, 454 lost |
| Win rate | 19.1% |
| Average win / average loss | 100.3 bp / -41.6 bp |
| Profit factor | 0.57 |
| Mean net a position | -14.5 bp (t -3.49) |
| Open positions | 4 of 10 slots; on average 26.1% of the capital was deployed |
| Book P&L | -4.0847% |
| Book excess over cash (3.875%/yr on the capital in use) | -4.3597% |
| Annualised excess on the capital deployed | -70.8%/yr |
| The same with costs x1.5 / x2 | -149.9% / -229.0% |
| Maximum drawdown of the book (hourly marks) | 4.7451% |
| t of the daily excess | -3.56 |
| Best coin, and the book's excess without it | INIT: -5.3462% |

### Where it came from

Funding received **10,729 bp**, price moves between the legs **464 bp**, fills **-19,327 bp**: net **-8,134 bp**. A position earned 20.0 bp before costs and paid 34.5 bp: the costs are 1.73 times the gross. Half the positions were closed within 3.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 198 | 15 | -6,898 bp | -34.8 bp | -8.63 | 278 | -344 | 6,831 |
| 1 to 6 hours | 180 | 37 | -3,919 bp | -21.8 bp | -3.86 | 2,506 | -227 | 6,197 |
| 1 to 3 days | 48 | 14 | 188 bp | 3.9 bp | 0.30 | 1,621 | 214 | 1,647 |
| over 3 days | 7 | 3 | 884 bp | 126.2 bp | 0.94 | 1,066 | 68 | 250 |
| 6 to 24 hours | 128 | 38 | 1,611 bp | 12.6 bp | 1.07 | 5,259 | 754 | 4,402 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_decayed | 160 | 7 | -6,460 bp | -40.4 bp | -12.99 | 290 | -1,223 | 5,527 |
| spread_reversed | 293 | 58 | -5,340 bp | -18.2 bp | -5.34 | 4,609 | 161 | 10,110 |
| rebalance | 108 | 42 | 3,666 bp | 33.9 bp | 1.87 | 5,830 | 1,526 | 3,690 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 303 | 34 | -8,732 bp | -28.8 bp | -12.24 | 1,981 | -218 | 10,495 |
| 50 to 100%/yr | 120 | 28 | -1,648 bp | -13.7 bp | -1.84 | 2,262 | 178 | 4,087 |
| 100%/yr or more | 138 | 45 | 2,247 bp | 16.3 bp | 1.13 | 6,487 | 505 | 4,745 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 348 | 64 | -8,269 bp | -23.8 bp | -7.06 | 4,175 | -612 | 11,832 |
| short hyperliquid / long gate | 15 | 2 | -308 bp | -20.6 bp | -1.50 | 259 | 17 | 585 |
| short dydx / long gate | 6 | 0 | -152 bp | -25.3 bp | -5.09 | 67 | 21 | 240 |
| short hyperliquid / long mexc | 13 | 3 | -140 bp | -10.8 bp | -0.61 | 351 | -61 | 429 |
| short gate / long hyperliquid | 34 | 8 | -137 bp | -4.0 bp | -0.30 | 827 | 362 | 1,326 |
| short dydx / long mexc | 1 | 0 | -36 bp | -35.7 bp | n/a | 0 | -2 | 34 |
| short gate / long mexc | 129 | 29 | 433 bp | 3.4 bp | 0.28 | 4,233 | 586 | 4,386 |
| short mexc / long hyperliquid | 15 | 1 | 475 bp | 31.6 bp | 0.40 | 817 | 153 | 495 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| a first entry, or later | 177 | 27 | -5,093 bp | -28.8 bp | -9.65 | 1,639 | -586 | 6,146 |
| within 6 hours of the coin's previous exit | 384 | 80 | -3,041 bp | -7.9 bp | -1.35 | 9,090 | 1,050 | 13,181 |

76 coins were traded and 68 of them lost. The five worst and the five best:

| Coin | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| EVAA | 70 | 14 | -1,549 bp | -22.1 bp | -1.88 | 1,396 | -565 | 2,380 |
| AKE | 26 | 3 | -1,005 bp | -38.6 bp | -3.57 | 262 | -382 | 884 |
| SOXL | 24 | 1 | -824 bp | -34.3 bp | -11.61 | 136 | -145 | 816 |
| IRYS | 18 | 3 | -620 bp | -34.5 bp | -4.50 | 212 | -220 | 612 |
| TRUMP | 13 | 0 | -425 bp | -32.7 bp | -9.23 | 27 | 55 | 507 |
| INIT | 19 | 11 | 1,990 bp | 104.7 bp | 1.51 | 2,499 | 183 | 692 |
| IOST | 4 | 3 | 450 bp | 112.4 bp | 0.98 | 358 | 227 | 136 |
| BTW | 59 | 18 | 449 bp | 7.6 bp | 0.37 | 2,127 | 328 | 2,006 |
| ZETA | 5 | 3 | 369 bp | 73.8 bp | 0.79 | 165 | 373 | 169 |
| BULLA | 10 | 5 | 230 bp | 23.1 bp | 0.47 | 308 | 263 | 340 |

Concentration: the most traded coin (EVAA) is 12.4% of the positions; by count the book is 23.6 equal coins. Venue pairs: short mexc / long gate 350, short gate / long mexc 129, short gate / long hyperliquid 34, short hyperliquid / long gate 17, short mexc / long hyperliquid 15, short hyperliquid / long mexc 13, short dydx / long gate 6, short dydx / long mexc 1.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| STRK | hyperliquid / gate | 2026-12-30 21:00 UTC | 25.3%/yr | 19.2 | 3.3 | 19.5 | 3.0 bp | -16.5 bp |
| BTW | mexc / gate | 2027-01-01 17:00 UTC | 465.2%/yr | 25.4 | -51.2 | 17.0 | -42.8 bp | -59.8 bp |
| MAGMA | mexc / gate | 2027-01-01 19:00 UTC | 328.9%/yr | 4.8 | 28.1 | 17.0 | 15.9 bp | -1.1 bp |
| FARTCOIN | hyperliquid / gate | 2027-01-02 01:00 UTC | 25.4%/yr | 0.4 | 7.4 | 19.5 | -11.6 bp | -31.1 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 303 positions, mean -28.8 bp (t -12.24) against 2.3 bp for the rest (t of the difference -3.54); 9,436 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 1392 (2026-11-04 23:00 UTC to 2027-01-02 02:00 UTC); days archived: 59; added this cycle: 2027-01-01.

Fidelity: the replay of the original rules reproduces 380 of the radar's 384 real positions opened in these hours to the hundredth of a basis point (384 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-12-05 00:00 UTC; later part to 2027-01-02 03:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `original` | nothing: the registered rules | -2.1857% | 191 | 0.1166% | 195 | 191 | 0.14 | 0.0000% | n/a |
| `same-window` | trailing_entry_h=24 | -2.2109% | 204 | 1.4940% | 221 | 215 | 0.92 | 1.3774% | 0.93 |
| `thick-entry` | entry_trailing_apr=0.5, entry_now_apr=0.3 | -0.4390% | 84 | 1.4385% | 114 | 112 | 2.05 | 1.3219% | 3.64 |
| `patient-exit` | exit_now_apr=-1.0 | -1.8493% | 170 | 0.8009% | 167 | 162 | 1.05 | 0.6843% | 1.81 |
| `all-three` | trailing_entry_h=24, entry_trailing_apr=0.5, entry_now_apr=0.3, exit_now_apr=-1.0 | -0.5089% | 110 | 1.6536% | 124 | 122 | 2.51 | 1.5370% | 2.34 |

Candidate, chosen on the earlier part only: `thick-entry` (4 variants compared). **INCONCLUSIVE**: the later part holds 29 days and 112 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: enough days no, enough positions yes, excess over cash no, beats the original yes, costs x1.5 yes, without best coin yes.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
