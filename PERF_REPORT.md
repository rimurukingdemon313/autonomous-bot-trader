# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $196,554.13، المحقّق -$3,352.65، غير المحقّق -$93.22، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -4.34% من رأس ماله الورقي، 413 صفقة مسكّرة، الرابح منها 74. المطابقة: كل الأرقام تطابقت من مصدرين. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-09 21:22 UTC · perf-1.0.1 · cycles so far: 103

## 1. TRND-1: the trend desk's paper account

**Reconciled: 34 of 34 checks hold.** Each compares two routes to the same figure.

Last session: 2026-12-08 21:00 UTC. Paper only: no real money.

| | |
|---|---|
| Initial capital | $200,000.00 |
| Equity now | $196,554.13 |
| **Realized** P&L (closed trades, after every cost) | -$3,352.65 from -$3,319.88 gross |
| **Unrealized** P&L (open trades at the last close: a valuation, not a profit) | -$93.22 |
| Net after all costs (realized plus unrealized) | -$3,445.87 (-1.723%) |
| Open positions | 2 |
| Closed trades | 2: 0 won, 2 lost |
| Win rate | 0.0% |
| Average win / average loss | undefined: no winning trade / -$1,676.33 |
| Profit factor | 0.00 |
| Maximum drawdown, session closes | $8,359.66 |
| Maximum drawdown, inside a day | $8,490.31 |
| Below the peak now | $4,734.97 |
| Gross exposure | $47,589.07, 0.24x the equity |
| Loss if every stop were hit from here | $2,853.57 (limit $8,000.00) |
| Losing days | 13 of 22 |

Trade statistics: sample **insufficient** (2 closed). A ratio over no closed trade does not exist and is not shown as zero.

### Open positions and where the risk sits

| Index | Units | Entry | Mark | Move | Unrealized | Notional | Share of gross | Stop | Loss at the stop from here |
|---|---|---|---|---|---|---|---|---|---|
| GER40 | 0.84 | 26,268.04 | 25,758.24 | -1.94% | -$463.41 | $23,414.55 | 49.2% | 24,213.45 | $1,404.23 |
| UK100 | 1.7 | 10,783.50 | 10,951.20 | 1.56% | +$370.19 | $24,174.52 | 50.8% | 10,294.64 | $1,449.34 |

Concentration: 2 positions, the largest 50.8% of the gross; by size that is 2.0 equal positions, and by risk it is **one**: four equity indices, all long: one risk factor held four times.

### Against a benchmark

| | Since the start | What it is |
|---|---|---|
| The desk | -$3,445.87 | realized plus unrealized, after costs |
| Cash | +$619.73 | 3.875% a year on the starting balance for 29.19 days |
| The same indices bought and held | n/a | after an exit, holding on needs the index's later closes: not in these files |
| The same positions at one times the account | n/a | not computable from these files |

### Month by month, against the $4,000 target (a target, never a quota)

| Month | Days | Net | Of $4,000 |
|---|---|---|---|
| 2026-11 | 16 | -$4,375.51 | -109.4% |
| 2026-12 | 6 | +$929.64 | 23.2% |

## 2. RADAR-1: the funding radar's paper ledger

**Reconciled: 24 of 24 checks hold.** Each compares two routes to the same figure.

Marks from 2026-10-07 20:00 UTC to 2026-12-09 21:00 UTC (63.04 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -8,703.0 | -4.3515% | -$4,351.51 |
| **Unrealized** (open positions at their marks, entry fills paid) | 22.2 | 0.0111% | +$11.12 |
| The book if every open position were closed now | -8,717.8 | -4.3589% | -$4,358.89 |

| | |
|---|---|
| Closed positions | 413: 74 won, 339 lost |
| Win rate | 17.9% |
| Average win / average loss | 78.6 bp / -42.8 bp |
| Profit factor | 0.40 |
| Mean net a position | -21.1 bp (t -5.71) |
| Open positions | 2 of 10 slots; on average 26.1% of the capital was deployed |
| Book P&L | -4.3404% |
| Book excess over cash (3.875%/yr on the capital in use) | -4.5331% |
| Annualised excess on the capital deployed | -100.8%/yr |
| The same with costs x1.5 / x2 | -180.2% / -259.6% |
| Maximum drawdown of the book (hourly marks) | 4.7451% |
| t of the daily excess | -5.10 |
| Best coin, and the book's excess without it | INIT: -4.9589% |

### Where it came from

Funding received **5,944 bp**, price moves between the legs **-447 bp**, fills **-14,200 bp**: net **-8,703 bp**. A position earned 13.3 bp before costs and paid 34.4 bp: the costs are 2.58 times the gross. Half the positions were closed within 3.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 139 | 9 | -5,241 bp | -37.7 bp | -7.48 | 152 | -594 | 4,800 |
| 1 to 6 hours | 143 | 28 | -3,139 bp | -22.0 bp | -3.20 | 1,946 | -186 | 4,899 |
| 6 to 24 hours | 91 | 22 | -728 bp | -8.0 bp | -1.15 | 2,220 | 183 | 3,131 |
| over 3 days | 5 | 2 | -38 bp | -7.7 bp | -0.71 | 168 | -31 | 176 |
| 1 to 3 days | 35 | 13 | 444 bp | 12.7 bp | 0.71 | 1,458 | 180 | 1,194 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_decayed | 123 | 4 | -5,311 bp | -43.2 bp | -11.16 | 216 | -1,267 | 4,259 |
| spread_reversed | 211 | 40 | -4,273 bp | -20.3 bp | -5.10 | 3,089 | -112 | 7,250 |
| rebalance | 79 | 30 | 881 bp | 11.2 bp | 0.78 | 2,639 | 933 | 2,691 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 239 | 29 | -7,039 bp | -29.5 bp | -10.30 | 1,573 | -361 | 8,251 |
| 50 to 100%/yr | 90 | 21 | -1,245 bp | -13.8 bp | -1.45 | 1,562 | 260 | 3,067 |
| 100%/yr or more | 84 | 24 | -419 bp | -5.0 bp | -0.40 | 2,809 | -346 | 2,882 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 276 | 51 | -7,271 bp | -26.3 bp | -6.61 | 3,029 | -916 | 9,384 |
| short gate / long mexc | 77 | 14 | -513 bp | -6.7 bp | -0.53 | 1,919 | 186 | 2,618 |
| short mexc / long hyperliquid | 11 | 0 | -304 bp | -27.6 bp | -4.70 | 48 | 11 | 363 |
| short gate / long hyperliquid | 24 | 4 | -275 bp | -11.5 bp | -1.04 | 339 | 322 | 936 |
| short hyperliquid / long mexc | 13 | 3 | -140 bp | -10.8 bp | -0.61 | 351 | -61 | 429 |
| short hyperliquid / long gate | 10 | 2 | -139 bp | -13.9 bp | -0.68 | 244 | 8 | 390 |
| short dydx / long gate | 2 | 0 | -62 bp | -31.0 bp | -3.84 | 14 | 4 | 80 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| within 6 hours of the coin's previous exit | 283 | 53 | -4,716 bp | -16.7 bp | -3.27 | 4,714 | 280 | 9,710 |
| a first entry, or later | 130 | 21 | -3,987 bp | -30.7 bp | -8.49 | 1,229 | -727 | 4,490 |

60 coins were traded and 52 of them lost. The five worst and the five best:

| Coin | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| BTW | 36 | 5 | -1,432 bp | -39.8 bp | -8.80 | 173 | -381 | 1,224 |
| EVAA | 57 | 14 | -1,135 bp | -19.9 bp | -1.38 | 1,350 | -548 | 1,938 |
| AKE | 26 | 3 | -1,005 bp | -38.6 bp | -3.57 | 262 | -382 | 884 |
| SOXL | 22 | 1 | -755 bp | -34.3 bp | -10.62 | 135 | -142 | 748 |
| IRYS | 18 | 3 | -620 bp | -34.5 bp | -4.50 | 212 | -220 | 612 |
| INIT | 8 | 5 | 861 bp | 107.6 bp | 1.50 | 1,020 | 132 | 291 |
| IOST | 4 | 3 | 450 bp | 112.4 bp | 0.98 | 358 | 227 | 136 |
| ZETA | 5 | 3 | 369 bp | 73.8 bp | 0.79 | 165 | 373 | 169 |
| BULLA | 10 | 5 | 230 bp | 23.1 bp | 0.47 | 308 | 263 | 340 |
| ACE | 2 | 1 | 127 bp | 63.7 bp | 0.66 | 170 | 23 | 66 |

Concentration: the most traded coin (EVAA) is 13.7% of the positions; by count the book is 21.2 equal coins. Venue pairs: short mexc / long gate 277, short gate / long mexc 77, short gate / long hyperliquid 24, short hyperliquid / long mexc 13, short mexc / long hyperliquid 11, short hyperliquid / long gate 10, short dydx / long gate 3.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| EDEN | mexc / gate | 2026-12-09 11:00 UTC | 43.6%/yr | 6.4 | 52.8 | 17.0 | 42.2 bp | 25.2 bp |
| ETH | dydx / gate | 2026-12-09 21:00 UTC | 25.8%/yr | 0.0 | 0.0 | 20.0 | -20.0 bp | -40.0 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 239 positions, mean -29.5 bp (t -10.30) against -9.6 bp for the rest (t of the difference -2.41); 4,753 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 832 (2026-11-04 23:00 UTC to 2026-12-09 18:00 UTC); days archived: 35; added this cycle: none.

Fidelity: the replay of the original rules reproduces 232 of the radar's 233 real positions opened in these hours to the hundredth of a basis point (233 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-11-23 00:00 UTC; later part to 2026-12-09 19:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `original` | nothing: the registered rules | -0.4885% | 80 | -1.7664% | 155 | 154 | -2.99 | 0.0000% | n/a |
| `same-window` | trailing_entry_h=24 | -0.7025% | 99 | -0.1015% | 148 | 147 | -0.06 | 1.6648% | 1.16 |
| `thick-entry` | entry_trailing_apr=0.5, entry_now_apr=0.3 | 0.0442% | 40 | -0.1782% | 67 | 66 | -0.43 | 1.5882% | 4.37 |
| `patient-exit` | exit_now_apr=-1.0 | -0.1969% | 71 | -1.6046% | 135 | 133 | -2.62 | 0.1618% | 1.87 |
| `all-three` | trailing_entry_h=24, entry_trailing_apr=0.5, entry_now_apr=0.3, exit_now_apr=-1.0 | 0.2181% | 47 | -0.3360% | 80 | 79 | -0.85 | 1.4304% | 3.96 |

Candidate, chosen on the earlier part only: `all-three` (4 variants compared). **INCONCLUSIVE**: the later part holds 17 days and 79 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: enough days no, enough positions yes, excess over cash no, beats the original yes, costs x1.5 no, without best coin no.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
