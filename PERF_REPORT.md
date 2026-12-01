# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $195,564.39، المحقّق -$2,660.70، غير المحقّق -$1,774.92، الصفقات المسكّرة 1. رادار RADAR-1: دفتره -3.37% من رأس ماله الورقي، 307 صفقة مسكّرة، الرابح منها 52. المطابقة: كل الأرقام تطابقت من مصدرين. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-01 05:17 UTC · perf-1.0.1 · cycles so far: 74

## 1. TRND-1: the trend desk's paper account

**Reconciled: 37 of 37 checks hold.** Each compares two routes to the same figure.

Last session: 2026-11-27 21:00 UTC. Paper only: no real money.

| | |
|---|---|
| Initial capital | $200,000.00 |
| Equity now | $195,564.39 |
| **Realized** P&L (closed trades, after every cost) | -$2,660.70 from -$2,652.95 gross |
| **Unrealized** P&L (open trades at the last close: a valuation, not a profit) | -$1,774.92 |
| Net after all costs (realized plus unrealized) | -$4,435.61 (-2.218%) |
| Open positions | 3 |
| Closed trades | 1: 0 won, 1 lost |
| Win rate | 0.0% |
| Average win / average loss | undefined: no winning trade / -$2,660.70 |
| Profit factor | 0.00 |
| Maximum drawdown, session closes | $8,359.66 |
| Maximum drawdown, inside a day | $8,490.31 |
| Below the peak now | $5,724.71 |
| Gross exposure | $71,007.93, 0.36x the equity |
| Loss if every stop were hit from here | $4,258.02 (limit $8,000.00) |
| Losing days | 11 of 15 |

Trade statistics: sample **insufficient** (1 closed). A ratio over no closed trade does not exist and is not shown as zero.

### Open positions and where the risk sits

| Index | Units | Entry | Mark | Move | Unrealized | Notional | Share of gross | Stop | Loss at the stop from here |
|---|---|---|---|---|---|---|---|---|---|
| GER40 | 0.84 | 26,268.04 | 25,440.49 | -3.15% | -$762.58 | $23,443.08 | 33.0% | 23,914.77 | $1,405.93 |
| UK100 | 1.7 | 10,783.50 | 10,698.30 | -0.79% | -$189.93 | $23,848.82 | 33.6% | 10,056.87 | $1,429.89 |
| US500 | 3.25 | 7,550.29 | 7,297.24 | -3.35% | -$822.41 | $23,716.03 | 33.4% | 6,859.64 | $1,422.20 |

Concentration: 3 positions, the largest 33.6% of the gross; by size that is 3.0 equal positions, and by risk it is **one**: four equity indices, all long: one risk factor held four times.

### Against a benchmark

| | Since the start | What it is |
|---|---|---|
| The desk | -$4,435.61 | realized plus unrealized, after costs |
| Cash | +$386.17 | 3.875% a year on the starting balance for 18.19 days |
| The same indices bought and held | n/a | after an exit, holding on needs the index's later closes: not in these files |
| The same positions at one times the account | n/a | not computable from these files |

### Month by month, against the $4,000 target (a target, never a quota)

| Month | Days | Net | Of $4,000 |
|---|---|---|---|
| 2026-11 | 15 | -$4,435.61 | -110.9% |

## 2. RADAR-1: the funding radar's paper ledger

**Reconciled: 24 of 24 checks hold.** Each compares two routes to the same figure.

Marks from 2026-10-07 20:00 UTC to 2026-12-01 05:00 UTC (54.38 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -6,675.9 | -3.3379% | -$3,337.94 |
| **Unrealized** (open positions at their marks, entry fills paid) | -62.9 | -0.0314% | -$31.45 |
| The book if every open position were closed now | -6,806.3 | -3.4031% | -$3,403.14 |

| | |
|---|---|
| Closed positions | 307: 52 won, 255 lost |
| Win rate | 16.9% |
| Average win / average loss | 70.1 bp / -40.5 bp |
| Profit factor | 0.35 |
| Mean net a position | -21.7 bp (t -5.68) |
| Open positions | 4 of 10 slots; on average 25.7% of the capital was deployed |
| Book P&L | -3.3694% |
| Book excess over cash (3.875%/yr on the capital in use) | -3.5509% |
| Annualised excess on the capital deployed | -93.1%/yr |
| The same with costs x1.5 / x2 | -163.0% / -233.0% |
| Maximum drawdown of the book (hourly marks) | 3.4014% |
| t of the daily excess | -5.01 |
| Best coin, and the book's excess without it | INIT: -3.9767% |

### Where it came from

Funding received **3,984 bp**, price moves between the legs **-126 bp**, fills **-10,534 bp**: net **-6,676 bp**. A position earned 12.6 bp before costs and paid 34.3 bp: the costs are 2.73 times the gross. Half the positions were closed within 4.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 to 6 hours | 108 | 18 | -3,258 bp | -30.2 bp | -5.14 | 933 | -500 | 3,692 |
| 1 hour or less | 92 | 5 | -3,170 bp | -34.5 bp | -6.96 | 45 | -49 | 3,166 |
| 6 to 24 hours | 72 | 17 | -683 bp | -9.5 bp | -1.20 | 1,542 | 250 | 2,476 |
| over 3 days | 5 | 2 | -38 bp | -7.7 bp | -0.71 | 168 | -31 | 176 |
| 1 to 3 days | 30 | 10 | 474 bp | 15.8 bp | 0.77 | 1,296 | 202 | 1,024 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_reversed | 158 | 29 | -3,566 bp | -22.6 bp | -4.92 | 2,130 | -276 | 5,421 |
| spread_decayed | 86 | 3 | -3,006 bp | -35.0 bp | -16.44 | 143 | -183 | 2,966 |
| rebalance | 63 | 20 | -104 bp | -1.6 bp | -0.12 | 1,711 | 332 | 2,147 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 196 | 26 | -5,566 bp | -28.4 bp | -9.70 | 1,400 | -228 | 6,738 |
| 50 to 100%/yr | 69 | 15 | -856 bp | -12.4 bp | -1.17 | 1,104 | 389 | 2,349 |
| 100%/yr or more | 42 | 11 | -254 bp | -6.0 bp | -0.35 | 1,481 | -287 | 1,447 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 233 | 40 | -5,561 bp | -23.9 bp | -5.95 | 2,450 | -89 | 7,922 |
| short gate / long mexc | 37 | 5 | -797 bp | -21.5 bp | -1.26 | 831 | -370 | 1,258 |
| short hyperliquid / long gate | 8 | 1 | -215 bp | -26.9 bp | -2.73 | 56 | 41 | 312 |
| short mexc / long hyperliquid | 5 | 0 | -138 bp | -27.5 bp | -2.91 | 22 | 5 | 165 |
| short dydx / long gate | 1 | 0 | -23 bp | -22.9 bp | n/a | 13 | 4 | 40 |
| short hyperliquid / long mexc | 10 | 2 | -3 bp | -0.3 bp | -0.02 | 333 | -6 | 330 |
| short gate / long hyperliquid | 13 | 4 | 61 bp | 4.7 bp | 0.25 | 280 | 288 | 507 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| within 6 hours of the coin's previous exit | 201 | 35 | -3,807 bp | -18.9 bp | -3.38 | 2,909 | 162 | 6,878 |
| a first entry, or later | 106 | 17 | -2,869 bp | -27.1 bp | -8.58 | 1,076 | -288 | 3,656 |

53 coins were traded and 47 of them lost. The five worst and the five best:

| Coin | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| AKE | 26 | 3 | -1,005 bp | -38.6 bp | -3.57 | 262 | -382 | 884 |
| BTW | 22 | 3 | -944 bp | -42.9 bp | -7.87 | 83 | -278 | 748 |
| EVAA | 28 | 6 | -788 bp | -28.1 bp | -3.54 | 266 | -101 | 952 |
| SOXL | 22 | 1 | -755 bp | -34.3 bp | -10.62 | 135 | -142 | 748 |
| IRYS | 18 | 3 | -620 bp | -34.5 bp | -4.50 | 212 | -220 | 612 |
| INIT | 8 | 5 | 861 bp | 107.6 bp | 1.50 | 1,020 | 132 | 291 |
| IOST | 4 | 3 | 450 bp | 112.4 bp | 0.98 | 358 | 227 | 136 |
| BULLA | 10 | 5 | 230 bp | 23.1 bp | 0.47 | 308 | 263 | 340 |
| ACE | 2 | 1 | 127 bp | 63.7 bp | 0.66 | 170 | 23 | 66 |
| RSR | 3 | 3 | 58 bp | 19.4 bp | 1.47 | 67 | 98 | 107 |

Concentration: the most traded coin (EVAA) is 9.3% of the positions; by count the book is 22.4 equal coins. Venue pairs: short mexc / long gate 235, short gate / long mexc 38, short gate / long hyperliquid 13, short hyperliquid / long mexc 10, short hyperliquid / long gate 8, short mexc / long hyperliquid 6, short dydx / long gate 1.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| SOXS | gate / mexc | 2026-11-30 02:00 UTC | 28.6%/yr | 6.3 | -8.5 | 17.0 | -19.2 bp | -36.2 bp |
| FIGHT | mexc / gate | 2026-11-30 13:00 UTC | 76.2%/yr | 37.5 | -0.5 | 17.0 | 19.9 bp | 2.9 bp |
| EVAA | mexc / gate | 2026-12-01 04:00 UTC | 78.2%/yr | 2.1 | -32.2 | 17.0 | -47.1 bp | -64.1 bp |
| WLFI | mexc / hyperliquid | 2026-12-01 05:00 UTC | 40.8%/yr | 0.0 | 0.0 | 16.5 | -16.5 bp | -33.0 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 196 positions, mean -28.4 bp (t -9.70) against -10.0 bp for the rest (t of the difference -1.91); 3,606 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 627 (2026-11-04 23:00 UTC to 2026-12-01 05:00 UTC); days archived: 27; added this cycle: 2026-11-30.

Fidelity: the replay of the original rules reproduces 130 of the radar's 130 real positions opened in these hours to the hundredth of a basis point (130 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-11-19 00:00 UTC; later part to 2026-12-01 06:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `original` | nothing: the registered rules | -0.2687% | 64 | -1.0061% | 68 | 64 | -4.00 | 0.0000% | n/a |
| `same-window` | trailing_entry_h=24 | -0.3177% | 75 | -1.0114% | 75 | 71 | -4.47 | -0.0053% | -0.02 |
| `thick-entry` | entry_trailing_apr=0.5, entry_now_apr=0.3 | 0.1423% | 33 | -0.1192% | 15 | 13 | -1.40 | 0.8869% | 3.81 |
| `patient-exit` | exit_now_apr=-1.0 | -0.0136% | 56 | -0.9537% | 61 | 57 | -3.51 | 0.0524% | 0.98 |
| `all-three` | trailing_entry_h=24, entry_trailing_apr=0.5, entry_now_apr=0.3, exit_now_apr=-1.0 | 0.2894% | 36 | -0.3235% | 36 | 34 | -2.43 | 0.6826% | 4.59 |

Candidate, chosen on the earlier part only: `all-three` (4 variants compared). **INCONCLUSIVE**: the later part holds 13 days and 34 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: enough days no, enough positions yes, excess over cash no, beats the original yes, costs x1.5 no, without best coin no.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
