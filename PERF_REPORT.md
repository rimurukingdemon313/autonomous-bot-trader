# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $195,564.39، المحقّق -$2,660.70، غير المحقّق -$1,774.92، الصفقات المسكّرة 1. رادار RADAR-1: دفتره -3.26% من رأس ماله الورقي، 301 صفقة مسكّرة، الرابح منها 51. المطابقة: كل الأرقام تطابقت من مصدرين. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-11-30 13:59 UTC · perf-1.0.1 · cycles so far: 73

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

Marks from 2026-10-07 20:00 UTC to 2026-11-30 13:00 UTC (53.71 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -6,445.3 | -3.2227% | -$3,222.67 |
| **Unrealized** (open positions at their marks, entry fills paid) | -67.7 | -0.0338% | -$33.84 |
| The book if every open position were closed now | -6,615.0 | -3.3075% | -$3,307.51 |

| | |
|---|---|
| Closed positions | 301: 51 won, 250 lost |
| Win rate | 16.9% |
| Average win / average loss | 70.8 bp / -40.2 bp |
| Profit factor | 0.36 |
| Mean net a position | -21.4 bp (t -5.53) |
| Open positions | 6 of 10 slots; on average 25.4% of the capital was deployed |
| Book P&L | -3.2565% |
| Book excess over cash (3.875%/yr on the capital in use) | -3.4517% |
| Annualised excess on the capital deployed | -92.8%/yr |
| The same with costs x1.5 / x2 | -163.6% / -234.4% |
| Maximum drawdown of the book (hourly marks) | 3.2565% |
| t of the daily excess | -5.03 |
| Best coin, and the book's excess without it | INIT: -3.8774% |

### Where it came from

Funding received **3,906 bp**, price moves between the legs **-21 bp**, fills **-10,330 bp**: net **-6,445 bp**. A position earned 12.9 bp before costs and paid 34.3 bp: the costs are 2.66 times the gross. Half the positions were closed within 3.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 to 6 hours | 108 | 18 | -3,258 bp | -30.2 bp | -5.14 | 933 | -500 | 3,692 |
| 1 hour or less | 92 | 5 | -3,170 bp | -34.5 bp | -6.96 | 45 | -49 | 3,166 |
| 6 to 24 hours | 67 | 16 | -506 bp | -7.6 bp | -0.92 | 1,480 | 320 | 2,306 |
| over 3 days | 5 | 2 | -38 bp | -7.7 bp | -0.71 | 168 | -31 | 176 |
| 1 to 3 days | 29 | 10 | 528 bp | 18.2 bp | 0.86 | 1,280 | 238 | 990 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_reversed | 155 | 28 | -3,423 bp | -22.1 bp | -4.81 | 2,101 | -205 | 5,319 |
| spread_decayed | 85 | 3 | -2,976 bp | -35.0 bp | -16.28 | 142 | -186 | 2,932 |
| rebalance | 61 | 20 | -47 bp | -0.8 bp | -0.05 | 1,663 | 370 | 2,079 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 190 | 25 | -5,336 bp | -28.1 bp | -9.58 | 1,321 | -123 | 6,534 |
| 50 to 100%/yr | 69 | 15 | -856 bp | -12.4 bp | -1.17 | 1,104 | 389 | 2,349 |
| 100%/yr or more | 42 | 11 | -254 bp | -6.0 bp | -0.35 | 1,481 | -287 | 1,447 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 227 | 39 | -5,331 bp | -23.5 bp | -5.77 | 2,371 | 16 | 7,718 |
| short gate / long mexc | 37 | 5 | -797 bp | -21.5 bp | -1.26 | 831 | -370 | 1,258 |
| short hyperliquid / long gate | 8 | 1 | -215 bp | -26.9 bp | -2.73 | 56 | 41 | 312 |
| short mexc / long hyperliquid | 5 | 0 | -138 bp | -27.5 bp | -2.91 | 22 | 5 | 165 |
| short dydx / long gate | 1 | 0 | -23 bp | -22.9 bp | n/a | 13 | 4 | 40 |
| short hyperliquid / long mexc | 10 | 2 | -3 bp | -0.3 bp | -0.02 | 333 | -6 | 330 |
| short gate / long hyperliquid | 13 | 4 | 61 bp | 4.7 bp | 0.25 | 280 | 288 | 507 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| within 6 hours of the coin's previous exit | 195 | 34 | -3,576 bp | -18.3 bp | -3.20 | 2,830 | 267 | 6,674 |
| a first entry, or later | 106 | 17 | -2,869 bp | -27.1 bp | -8.58 | 1,076 | -288 | 3,656 |

53 coins were traded and 47 of them lost. The five worst and the five best:

| Coin | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| AKE | 26 | 3 | -1,005 bp | -38.6 bp | -3.57 | 262 | -382 | 884 |
| BTW | 21 | 3 | -890 bp | -42.4 bp | -7.45 | 66 | -242 | 714 |
| SOXL | 21 | 1 | -725 bp | -34.5 bp | -10.21 | 134 | -145 | 714 |
| EVAA | 26 | 6 | -636 bp | -24.5 bp | -3.46 | 222 | 26 | 884 |
| IRYS | 18 | 3 | -620 bp | -34.5 bp | -4.50 | 212 | -220 | 612 |
| INIT | 8 | 5 | 861 bp | 107.6 bp | 1.50 | 1,020 | 132 | 291 |
| IOST | 4 | 3 | 450 bp | 112.4 bp | 0.98 | 358 | 227 | 136 |
| BULLA | 10 | 5 | 230 bp | 23.1 bp | 0.47 | 308 | 263 | 340 |
| ACE | 2 | 1 | 127 bp | 63.7 bp | 0.66 | 170 | 23 | 66 |
| RSR | 3 | 3 | 58 bp | 19.4 bp | 1.47 | 67 | 98 | 107 |

Concentration: the most traded coin (EVAA) is 8.8% of the positions; by count the book is 22.6 equal coins. Venue pairs: short mexc / long gate 232, short gate / long mexc 38, short gate / long hyperliquid 13, short hyperliquid / long mexc 10, short hyperliquid / long gate 8, short mexc / long hyperliquid 5, short dydx / long gate 1.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| EVAA | mexc / gate | 2026-11-30 02:00 UTC | 34.9%/yr | 12.6 | 14.6 | 17.0 | 10.2 bp | -6.8 bp |
| SOXS | gate / mexc | 2026-11-30 02:00 UTC | 28.6%/yr | 6.0 | -5.2 | 17.0 | -16.2 bp | -33.2 bp |
| BTW | mexc / gate | 2026-11-30 03:00 UTC | 28.2%/yr | 4.0 | -17.0 | 17.0 | -30.1 bp | -47.1 bp |
| SOXL | mexc / gate | 2026-11-30 04:00 UTC | 25.3%/yr | 1.3 | -2.6 | 17.0 | -18.3 bp | -35.3 bp |
| WLFI | mexc / gate | 2026-11-30 06:00 UTC | 25.9%/yr | 5.2 | 15.4 | 17.0 | 3.6 bp | -13.4 bp |
| FIGHT | mexc / gate | 2026-11-30 13:00 UTC | 76.2%/yr | 0.0 | 0.0 | 17.0 | -17.0 bp | -34.0 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 190 positions, mean -28.1 bp (t -9.58) against -10.0 bp for the rest (t of the difference -1.88); 3,436 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 607 (2026-11-04 23:00 UTC to 2026-11-30 09:00 UTC); days archived: 26; added this cycle: none.

Fidelity: the replay of the original rules reproduces 119 of the radar's 124 real positions opened in these hours to the hundredth of a basis point (124 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-11-19 00:00 UTC; later part to 2026-11-30 10:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `all-three` | entry_now_apr=0.3, entry_trailing_apr=0.5, exit_now_apr=-1.0, trailing_entry_h=24 | 0.2894% | 36 | -0.2051% | 32 | 29 | -2.02 | 0.6295% | 5.65 |
| `original` | nothing: the registered rules | -0.2687% | 64 | -0.8345% | 62 | 57 | -5.42 | 0.0000% | n/a |
| `patient-exit` | exit_now_apr=-1.0 | -0.0136% | 56 | -0.7886% | 56 | 51 | -4.65 | 0.0459% | 0.80 |
| `same-window` | trailing_entry_h=24 | -0.3177% | 75 | -0.8252% | 68 | 63 | -4.03 | 0.0093% | 0.04 |
| `thick-entry` | entry_now_apr=0.3, entry_trailing_apr=0.5 | 0.1423% | 33 | -0.0962% | 12 | 12 | -1.25 | 0.7383% | 4.40 |

Candidate, chosen on the earlier part only: `all-three` (4 variants compared). **INCONCLUSIVE**: the later part holds 12 days and 29 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: beats the original yes, costs x1.5 no, enough days no, enough positions no, excess over cash no, without best coin no.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
