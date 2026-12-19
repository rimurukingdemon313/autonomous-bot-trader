# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $195,249.50، المحقّق -$3,352.65، غير المحقّق -$1,397.85، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -4.55% من رأس ماله الورقي، 473 صفقة مسكّرة، الرابح منها 84. المطابقة: كل الأرقام تطابقت من مصدرين. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-19 05:28 UTC · perf-1.0.1 · cycles so far: 138

## 1. TRND-1: the trend desk's paper account

**Reconciled: 34 of 34 checks hold.** Each compares two routes to the same figure.

Last session: 2026-12-17 21:00 UTC. Paper only: no real money.

| | |
|---|---|
| Initial capital | $200,000.00 |
| Equity now | $195,249.50 |
| **Realized** P&L (closed trades, after every cost) | -$3,352.65 from -$3,319.88 gross |
| **Unrealized** P&L (open trades at the last close: a valuation, not a profit) | -$1,397.85 |
| Net after all costs (realized plus unrealized) | -$4,750.50 (-2.375%) |
| Open positions | 2 |
| Closed trades | 2: 0 won, 2 lost |
| Win rate | 0.0% |
| Average win / average loss | undefined: no winning trade / -$1,676.33 |
| Profit factor | 0.00 |
| Maximum drawdown, session closes | $8,359.66 |
| Maximum drawdown, inside a day | $8,490.31 |
| Below the peak now | $6,039.60 |
| Gross exposure | $45,882.76, 0.23x the equity |
| Loss if every stop were hit from here | $2,751.31 (limit $8,000.00) |
| Losing days | 18 of 29 |

Trade statistics: sample **insufficient** (2 closed). A ratio over no closed trade does not exist and is not shown as zero.

### Open positions and where the risk sits

| Index | Units | Entry | Mark | Move | Unrealized | Notional | Share of gross | Stop | Loss at the stop from here |
|---|---|---|---|---|---|---|---|---|---|
| GER40 | 0.84 | 26,268.04 | 25,174.76 | -4.16% | -$988.12 | $22,753.17 | 49.6% | 23,664.98 | $1,364.55 |
| UK100 | 1.7 | 10,783.50 | 10,595.80 | -1.74% | -$409.73 | $23,129.59 | 50.4% | 9,960.52 | $1,386.75 |

Concentration: 2 positions, the largest 50.4% of the gross; by size that is 2.0 equal positions, and by risk it is **one**: four equity indices, all long: one risk factor held four times.

### Against a benchmark

| | Since the start | What it is |
|---|---|---|
| The desk | -$4,750.50 | realized plus unrealized, after costs |
| Cash | +$810.83 | 3.875% a year on the starting balance for 38.19 days |
| The same indices bought and held | n/a | after an exit, holding on needs the index's later closes: not in these files |
| The same positions at one times the account | n/a | not computable from these files |

### Month by month, against the $4,000 target (a target, never a quota)

| Month | Days | Net | Of $4,000 |
|---|---|---|---|
| 2026-11 | 16 | -$4,375.51 | -109.4% |
| 2026-12 | 13 | -$374.99 | -9.4% |

## 2. RADAR-1: the funding radar's paper ledger

**Reconciled: 24 of 24 checks hold.** Each compares two routes to the same figure.

Marks from 2026-10-07 20:00 UTC to 2026-12-19 05:00 UTC (72.38 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -9,869.0 | -4.9345% | -$4,934.49 |
| **Unrealized** (open positions at their marks, entry fills paid) | 775.1 | 0.3875% | +$387.54 |
| The book if every open position were closed now | -9,144.9 | -4.5724% | -$4,572.44 |

| | |
|---|---|
| Closed positions | 473: 84 won, 389 lost |
| Win rate | 17.8% |
| Average win / average loss | 75.1 bp / -41.6 bp |
| Profit factor | 0.39 |
| Mean net a position | -20.9 bp (t -6.34) |
| Open positions | 3 of 10 slots; on average 26.7% of the capital was deployed |
| Book P&L | -4.5469% |
| Book excess over cash (3.875%/yr on the capital in use) | -4.7771% |
| Annualised excess on the capital deployed | -90.5%/yr |
| The same with costs x1.5 / x2 | -168.0% / -245.5% |
| Maximum drawdown of the book (hourly marks) | 4.7451% |
| t of the daily excess | -5.00 |
| Best coin, and the book's excess without it | INIT: -5.2028% |

### Where it came from

Funding received **6,763 bp**, price moves between the legs **-356 bp**, fills **-16,276 bp**: net **-9,869 bp**. A position earned 13.5 bp before costs and paid 34.4 bp: the costs are 2.54 times the gross. Half the positions were closed within 3.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 165 | 11 | -5,986 bp | -36.3 bp | -8.16 | 274 | -560 | 5,700 |
| 1 to 6 hours | 154 | 33 | -3,212 bp | -20.9 bp | -3.24 | 2,234 | -163 | 5,283 |
| 6 to 24 hours | 106 | 24 | -932 bp | -8.8 bp | -1.42 | 2,514 | 200 | 3,646 |
| over 3 days | 5 | 2 | -38 bp | -7.7 bp | -0.71 | 168 | -31 | 176 |
| 1 to 3 days | 43 | 14 | 299 bp | 7.0 bp | 0.47 | 1,572 | 198 | 1,471 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_decayed | 142 | 5 | -5,922 bp | -41.7 bp | -12.20 | 245 | -1,252 | 4,915 |
| spread_reversed | 238 | 45 | -4,776 bp | -20.1 bp | -5.54 | 3,613 | -195 | 8,194 |
| rebalance | 93 | 34 | 830 bp | 8.9 bp | 0.72 | 2,905 | 1,092 | 3,167 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 274 | 32 | -7,958 bp | -29.0 bp | -11.41 | 1,765 | -246 | 9,477 |
| 50 to 100%/yr | 105 | 25 | -1,406 bp | -13.4 bp | -1.59 | 1,894 | 277 | 3,577 |
| 100%/yr or more | 94 | 27 | -504 bp | -5.4 bp | -0.48 | 3,104 | -386 | 3,222 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 305 | 57 | -7,694 bp | -25.2 bp | -6.83 | 3,506 | -830 | 10,370 |
| short gate / long mexc | 99 | 18 | -997 bp | -10.1 bp | -1.01 | 2,214 | 155 | 3,366 |
| short gate / long hyperliquid | 26 | 4 | -342 bp | -13.2 bp | -1.29 | 341 | 331 | 1,014 |
| short mexc / long hyperliquid | 12 | 0 | -323 bp | -26.9 bp | -4.99 | 61 | 12 | 396 |
| short hyperliquid / long gate | 13 | 2 | -225 bp | -17.3 bp | -1.10 | 258 | 24 | 507 |
| short hyperliquid / long mexc | 13 | 3 | -140 bp | -10.8 bp | -0.61 | 351 | -61 | 429 |
| short dydx / long gate | 4 | 0 | -112 bp | -28.0 bp | -4.56 | 32 | 16 | 160 |
| short dydx / long mexc | 1 | 0 | -36 bp | -35.7 bp | n/a | 0 | -2 | 34 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| within 6 hours of the coin's previous exit | 326 | 62 | -5,367 bp | -16.5 bp | -3.64 | 5,389 | 426 | 11,182 |
| a first entry, or later | 147 | 22 | -4,502 bp | -30.6 bp | -9.38 | 1,374 | -781 | 5,094 |

64 coins were traded and 56 of them lost. The five worst and the five best:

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

Concentration: the most traded coin (EVAA) is 14.7% of the positions; by count the book is 21.1 equal coins. Venue pairs: short mexc / long gate 306, short gate / long mexc 101, short gate / long hyperliquid 26, short hyperliquid / long gate 13, short hyperliquid / long mexc 13, short mexc / long hyperliquid 12, short dydx / long gate 4, short dydx / long mexc 1.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| BTW | gate / mexc | 2026-12-13 03:00 UTC | 255.2%/yr | 786.3 | 74.3 | 17.0 | 843.7 bp | 826.7 bp |
| LISTA | gate / mexc | 2026-12-19 00:00 UTC | 36.9%/yr | 1.3 | -35.9 | 17.0 | -51.6 bp | -68.6 bp |
| O | mexc / gate | 2026-12-19 05:00 UTC | 41.0%/yr | 0.0 | 0.0 | 17.0 | -17.0 bp | -34.0 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 274 positions, mean -29.0 bp (t -11.41) against -9.6 bp for the rest (t of the difference -2.64); 5,328 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 1057 (2026-11-04 23:00 UTC to 2026-12-19 03:00 UTC); days archived: 45; added this cycle: 2026-12-18.

Fidelity: the replay of the original rules reproduces 290 of the radar's 294 real positions opened in these hours to the hundredth of a basis point (294 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-11-28 00:00 UTC; later part to 2026-12-19 04:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `original` | nothing: the registered rules | -0.7533% | 103 | -1.7353% | 193 | 189 | -2.51 | 0.0000% | n/a |
| `same-window` | trailing_entry_h=24 | -0.9389% | 122 | -0.2471% | 196 | 192 | -0.15 | 1.4882% | 1.02 |
| `thick-entry` | entry_trailing_apr=0.5, entry_now_apr=0.3 | 0.0461% | 45 | 0.0368% | 92 | 91 | 0.08 | 1.7721% | 4.24 |
| `patient-exit` | exit_now_apr=-1.0 | -0.4460% | 94 | -1.5225% | 167 | 163 | -2.22 | 0.2128% | 1.67 |
| `all-three` | trailing_entry_h=24, entry_trailing_apr=0.5, entry_now_apr=0.3, exit_now_apr=-1.0 | 0.1903% | 58 | -0.2989% | 112 | 109 | -0.68 | 1.4364% | 3.26 |

Candidate, chosen on the earlier part only: `all-three` (4 variants compared). **INCONCLUSIVE**: the later part holds 22 days and 109 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: enough days no, enough positions yes, excess over cash no, beats the original yes, costs x1.5 no, without best coin no.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
