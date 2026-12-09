# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $196,554.22، المحقّق -$3,352.65، غير المحقّق -$93.13، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -4.50% من رأس ماله الورقي، 410 صفقة مسكّرة، الرابح منها 72. المطابقة: كل الأرقام تطابقت من مصدرين. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-09 05:55 UTC · perf-1.0.1 · cycles so far: 101

## 1. TRND-1: the trend desk's paper account

**Reconciled: 34 of 34 checks hold.** Each compares two routes to the same figure.

Last session: 2026-12-08 16:30 UTC. Paper only: no real money.

| | |
|---|---|
| Initial capital | $200,000.00 |
| Equity now | $196,554.22 |
| **Realized** P&L (closed trades, after every cost) | -$3,352.65 from -$3,319.88 gross |
| **Unrealized** P&L (open trades at the last close: a valuation, not a profit) | -$93.13 |
| Net after all costs (realized plus unrealized) | -$3,445.78 (-1.723%) |
| Open positions | 2 |
| Closed trades | 2: 0 won, 2 lost |
| Win rate | 0.0% |
| Average win / average loss | undefined: no winning trade / -$1,676.33 |
| Profit factor | 0.00 |
| Maximum drawdown, session closes | $8,359.66 |
| Maximum drawdown, inside a day | $8,490.31 |
| Below the peak now | $4,734.88 |
| Gross exposure | $47,589.16, 0.24x the equity |
| Loss if every stop were hit from here | $2,853.66 (limit $8,000.00) |
| Losing days | 13 of 22 |

Trade statistics: sample **insufficient** (2 closed). A ratio over no closed trade does not exist and is not shown as zero.

### Open positions and where the risk sits

| Index | Units | Entry | Mark | Move | Unrealized | Notional | Share of gross | Stop | Loss at the stop from here |
|---|---|---|---|---|---|---|---|---|---|
| GER40 | 0.84 | 26,268.04 | 25,758.24 | -1.94% | -$463.41 | $23,414.55 | 49.2% | 24,213.45 | $1,404.23 |
| UK100 | 1.7 | 10,783.50 | 10,951.24 | 1.56% | +$370.28 | $24,174.61 | 50.8% | 10,294.64 | $1,449.43 |

Concentration: 2 positions, the largest 50.8% of the gross; by size that is 2.0 equal positions, and by risk it is **one**: four equity indices, all long: one risk factor held four times.

### Against a benchmark

| | Since the start | What it is |
|---|---|---|
| The desk | -$3,445.78 | realized plus unrealized, after costs |
| Cash | +$615.75 | 3.875% a year on the starting balance for 29.00 days |
| The same indices bought and held | n/a | after an exit, holding on needs the index's later closes: not in these files |
| The same positions at one times the account | n/a | not computable from these files |

### Month by month, against the $4,000 target (a target, never a quota)

| Month | Days | Net | Of $4,000 |
|---|---|---|---|
| 2026-11 | 16 | -$4,375.51 | -109.4% |
| 2026-12 | 6 | +$929.73 | 23.2% |

## 2. RADAR-1: the funding radar's paper ledger

**Reconciled: 24 of 24 checks hold.** Each compares two routes to the same figure.

Marks from 2026-10-07 20:00 UTC to 2026-12-09 05:00 UTC (62.38 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -8,990.3 | -4.4952% | -$4,495.15 |
| **Unrealized** (open positions at their marks, entry fills paid) | 0.0 | 0.0000% | $0.00 |
| The book if every open position were closed now | -8,990.3 | -4.4952% | -$4,495.15 |

| | |
|---|---|
| Closed positions | 410: 72 won, 338 lost |
| Win rate | 17.6% |
| Average win / average loss | 75.0 bp / -42.6 bp |
| Profit factor | 0.38 |
| Mean net a position | -21.9 bp (t -6.07) |
| Open positions | 0 of 10 slots; on average 26.2% of the capital was deployed |
| Book P&L | -4.4952% |
| Book excess over cash (3.875%/yr on the capital in use) | -4.6685% |
| Annualised excess on the capital deployed | -104.4%/yr |
| The same with costs x1.5 / x2 | -183.2% / -262.0% |
| Maximum drawdown of the book (hourly marks) | 4.7451% |
| t of the daily excess | -5.31 |
| Best coin, and the book's excess without it | INIT: -5.0942% |

### Where it came from

Funding received **5,785 bp**, price moves between the legs **-678 bp**, fills **-14,098 bp**: net **-8,990 bp**. A position earned 12.5 bp before costs and paid 34.4 bp: the costs are 2.76 times the gross. Half the positions were closed within 3.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 139 | 9 | -5,241 bp | -37.7 bp | -7.48 | 152 | -594 | 4,800 |
| 1 to 6 hours | 140 | 26 | -3,427 bp | -24.5 bp | -3.74 | 1,787 | -417 | 4,797 |
| 6 to 24 hours | 91 | 22 | -728 bp | -8.0 bp | -1.15 | 2,220 | 183 | 3,131 |
| over 3 days | 5 | 2 | -38 bp | -7.7 bp | -0.71 | 168 | -31 | 176 |
| 1 to 3 days | 35 | 13 | 444 bp | 12.7 bp | 0.71 | 1,458 | 180 | 1,194 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_decayed | 123 | 4 | -5,311 bp | -43.2 bp | -11.16 | 216 | -1,267 | 4,259 |
| spread_reversed | 210 | 39 | -4,416 bp | -21.0 bp | -5.37 | 3,084 | -285 | 7,216 |
| rebalance | 77 | 29 | 737 bp | 9.6 bp | 0.68 | 2,485 | 874 | 2,623 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 238 | 29 | -6,912 bp | -29.0 bp | -10.22 | 1,564 | -259 | 8,217 |
| 50 to 100%/yr | 88 | 19 | -1,659 bp | -18.9 bp | -2.09 | 1,412 | -72 | 2,999 |
| 100%/yr or more | 84 | 24 | -419 bp | -5.0 bp | -0.40 | 2,809 | -346 | 2,882 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 275 | 51 | -7,144 bp | -26.0 bp | -6.52 | 3,021 | -814 | 9,350 |
| short gate / long mexc | 75 | 12 | -927 bp | -12.4 bp | -1.02 | 1,769 | -146 | 2,550 |
| short mexc / long hyperliquid | 11 | 0 | -304 bp | -27.6 bp | -4.70 | 48 | 11 | 363 |
| short gate / long hyperliquid | 24 | 4 | -275 bp | -11.5 bp | -1.04 | 339 | 322 | 936 |
| short hyperliquid / long mexc | 13 | 3 | -140 bp | -10.8 bp | -0.61 | 351 | -61 | 429 |
| short hyperliquid / long gate | 10 | 2 | -139 bp | -13.9 bp | -0.68 | 244 | 8 | 390 |
| short dydx / long gate | 2 | 0 | -62 bp | -31.0 bp | -3.84 | 14 | 4 | 80 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| within 6 hours of the coin's previous exit | 281 | 51 | -5,130 bp | -18.3 bp | -3.65 | 4,564 | -52 | 9,642 |
| a first entry, or later | 129 | 21 | -3,861 bp | -29.9 bp | -8.40 | 1,221 | -626 | 4,456 |

59 coins were traded and 52 of them lost. The five worst and the five best:

| Coin | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| BTW | 36 | 5 | -1,432 bp | -39.8 bp | -8.80 | 173 | -381 | 1,224 |
| EVAA | 57 | 14 | -1,135 bp | -19.9 bp | -1.38 | 1,350 | -548 | 1,938 |
| AKE | 26 | 3 | -1,005 bp | -38.6 bp | -3.57 | 262 | -382 | 884 |
| SOXL | 22 | 1 | -755 bp | -34.3 bp | -10.62 | 135 | -142 | 748 |
| IRYS | 18 | 3 | -620 bp | -34.5 bp | -4.50 | 212 | -220 | 612 |
| INIT | 8 | 5 | 861 bp | 107.6 bp | 1.50 | 1,020 | 132 | 291 |
| IOST | 4 | 3 | 450 bp | 112.4 bp | 0.98 | 358 | 227 | 136 |
| BULLA | 10 | 5 | 230 bp | 23.1 bp | 0.47 | 308 | 263 | 340 |
| ACE | 2 | 1 | 127 bp | 63.7 bp | 0.66 | 170 | 23 | 66 |
| RSR | 3 | 3 | 58 bp | 19.4 bp | 1.47 | 67 | 98 | 107 |

Concentration: the most traded coin (EVAA) is 13.9% of the positions; by count the book is 20.8 equal coins. Venue pairs: short mexc / long gate 275, short gate / long mexc 75, short gate / long hyperliquid 24, short hyperliquid / long mexc 13, short mexc / long hyperliquid 11, short hyperliquid / long gate 10, short dydx / long gate 2.

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 238 positions, mean -29.0 bp (t -10.22) against -12.1 bp for the rest (t of the difference -2.09); 4,037 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 817 (2026-11-04 23:00 UTC to 2026-12-09 03:00 UTC); days archived: 35; added this cycle: 2026-12-08.

Fidelity: the replay of the original rules reproduces 228 of the radar's 228 real positions opened in these hours to the hundredth of a basis point (228 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-11-23 00:00 UTC; later part to 2026-12-09 04:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `original` | nothing: the registered rules | -0.4885% | 80 | -1.8231% | 150 | 150 | -3.16 | 0.0000% | n/a |
| `same-window` | trailing_entry_h=24 | -0.7025% | 99 | -0.1391% | 142 | 141 | -0.09 | 1.6840% | 1.17 |
| `thick-entry` | entry_trailing_apr=0.5, entry_now_apr=0.3 | 0.0442% | 40 | -0.3934% | 64 | 64 | -1.16 | 1.4297% | 3.89 |
| `patient-exit` | exit_now_apr=-1.0 | -0.1969% | 71 | -1.6682% | 130 | 129 | -2.79 | 0.1549% | 1.77 |
| `all-three` | trailing_entry_h=24, entry_trailing_apr=0.5, entry_now_apr=0.3, exit_now_apr=-1.0 | 0.2181% | 47 | -0.3463% | 75 | 74 | -0.88 | 1.4768% | 4.24 |

Candidate, chosen on the earlier part only: `all-three` (4 variants compared). **INCONCLUSIVE**: the later part holds 17 days and 74 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: enough days no, enough positions yes, excess over cash no, beats the original yes, costs x1.5 no, without best coin no.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
