# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $195,564.39، المحقّق -$2,660.70، غير المحقّق -$1,774.92، الصفقات المسكّرة 1. رادار RADAR-1: دفتره -3.12% من رأس ماله الورقي، 295 صفقة مسكّرة، الرابح منها 50. المطابقة: كل الأرقام تطابقت من مصدرين. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-11-29 23:17 UTC · perf-1.0.1 · cycles so far: 70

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

Marks from 2026-10-07 20:00 UTC to 2026-11-29 23:00 UTC (53.12 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -6,183.5 | -3.0918% | -$3,091.77 |
| **Unrealized** (open positions at their marks, entry fills paid) | -64.0 | -0.0320% | -$32.00 |
| The book if every open position were closed now | -6,298.0 | -3.1490% | -$3,149.02 |

| | |
|---|---|
| Closed positions | 295: 50 won, 245 lost |
| Win rate | 16.9% |
| Average win / average loss | 71.4 bp / -39.8 bp |
| Profit factor | 0.37 |
| Mean net a position | -21.0 bp (t -5.33) |
| Open positions | 3 of 10 slots; on average 25.2% of the capital was deployed |
| Book P&L | -3.1238% |
| Book excess over cash (3.875%/yr on the capital in use) | -3.2905% |
| Annualised excess on the capital deployed | -90.1%/yr |
| The same with costs x1.5 / x2 | -160.1% / -230.2% |
| Maximum drawdown of the book (hourly marks) | 3.1313% |
| t of the daily excess | -4.85 |
| Best coin, and the book's excess without it | INIT: -3.7163% |

### Where it came from

Funding received **3,884 bp**, price moves between the legs **61 bp**, fills **-10,128 bp**: net **-6,184 bp**. A position earned 13.4 bp before costs and paid 34.3 bp: the costs are 2.57 times the gross. Half the positions were closed within 4.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 to 6 hours | 105 | 17 | -3,186 bp | -30.3 bp | -5.07 | 916 | -511 | 3,591 |
| 1 hour or less | 90 | 5 | -3,050 bp | -33.9 bp | -6.72 | 45 | 4 | 3,099 |
| 6 to 24 hours | 66 | 16 | -437 bp | -6.6 bp | -0.80 | 1,474 | 360 | 2,272 |
| over 3 days | 5 | 2 | -38 bp | -7.7 bp | -0.71 | 168 | -31 | 176 |
| 1 to 3 days | 29 | 10 | 528 bp | 18.2 bp | 0.86 | 1,280 | 238 | 990 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_reversed | 152 | 28 | -3,267 bp | -21.5 bp | -4.60 | 2,095 | -142 | 5,219 |
| spread_decayed | 85 | 3 | -2,976 bp | -35.0 bp | -16.28 | 142 | -186 | 2,932 |
| rebalance | 58 | 19 | 59 bp | 1.0 bp | 0.07 | 1,647 | 389 | 1,977 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 185 | 24 | -5,155 bp | -27.9 bp | -9.39 | 1,305 | -94 | 6,366 |
| 50 to 100%/yr | 68 | 15 | -775 bp | -11.4 bp | -1.07 | 1,098 | 442 | 2,315 |
| 100%/yr or more | 42 | 11 | -254 bp | -6.0 bp | -0.35 | 1,481 | -287 | 1,447 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 223 | 38 | -5,162 bp | -23.1 bp | -5.62 | 2,355 | 65 | 7,582 |
| short gate / long mexc | 37 | 5 | -797 bp | -21.5 bp | -1.26 | 831 | -370 | 1,258 |
| short hyperliquid / long gate | 8 | 1 | -215 bp | -26.9 bp | -2.73 | 56 | 41 | 312 |
| short mexc / long hyperliquid | 3 | 0 | -45 bp | -14.9 bp | -1.85 | 16 | 39 | 99 |
| short dydx / long gate | 1 | 0 | -23 bp | -22.9 bp | n/a | 13 | 4 | 40 |
| short hyperliquid / long mexc | 10 | 2 | -3 bp | -0.3 bp | -0.02 | 333 | -6 | 330 |
| short gate / long hyperliquid | 13 | 4 | 61 bp | 4.7 bp | 0.25 | 280 | 288 | 507 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| within 6 hours of the coin's previous exit | 191 | 33 | -3,465 bp | -18.1 bp | -3.11 | 2,820 | 255 | 6,540 |
| a first entry, or later | 104 | 17 | -2,718 bp | -26.1 bp | -8.31 | 1,064 | -194 | 3,588 |

52 coins were traded and 46 of them lost. The five worst and the five best:

| Coin | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| AKE | 26 | 3 | -1,005 bp | -38.6 bp | -3.57 | 262 | -382 | 884 |
| BTW | 20 | 3 | -821 bp | -41.0 bp | -7.06 | 61 | -202 | 680 |
| SOXL | 21 | 1 | -725 bp | -34.5 bp | -10.21 | 134 | -145 | 714 |
| IRYS | 18 | 3 | -620 bp | -34.5 bp | -4.50 | 212 | -220 | 612 |
| EVAA | 24 | 5 | -618 bp | -25.8 bp | -3.74 | 218 | -20 | 816 |
| INIT | 8 | 5 | 861 bp | 107.6 bp | 1.50 | 1,020 | 132 | 291 |
| IOST | 4 | 3 | 450 bp | 112.4 bp | 0.98 | 358 | 227 | 136 |
| BULLA | 10 | 5 | 230 bp | 23.1 bp | 0.47 | 308 | 263 | 340 |
| ACE | 2 | 1 | 127 bp | 63.7 bp | 0.66 | 170 | 23 | 66 |
| RSR | 3 | 3 | 58 bp | 19.4 bp | 1.47 | 67 | 98 | 107 |

Concentration: the most traded coin (AKE) is 8.7% of the positions; by count the book is 22.6 equal coins. Venue pairs: short mexc / long gate 225, short gate / long mexc 37, short gate / long hyperliquid 13, short hyperliquid / long mexc 10, short hyperliquid / long gate 8, short mexc / long hyperliquid 4, short dydx / long gate 1.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| BTW | mexc / gate | 2026-11-29 04:00 UTC | 25.1%/yr | 4.5 | -7.5 | 17.0 | -20.0 bp | -37.0 bp |
| EVAA | mexc / gate | 2026-11-29 21:00 UTC | 30.6%/yr | 2.5 | -6.0 | 17.0 | -20.5 bp | -37.5 bp |
| WLFI | mexc / hyperliquid | 2026-11-29 21:00 UTC | 26.3%/yr | 3.0 | -10.0 | 16.5 | -23.5 bp | -40.0 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 185 positions, mean -27.9 bp (t -9.39) against -9.3 bp for the rest (t of the difference -1.91); 3,425 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 597 (2026-11-04 23:00 UTC to 2026-11-29 23:00 UTC); days archived: 25; added this cycle: none.

Fidelity: the replay of the original rules reproduces 117 of the radar's 117 real positions opened in these hours to the hundredth of a basis point (117 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-11-18 00:00 UTC; later part to 2026-11-30 00:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `original` | nothing: the registered rules | 0.0120% | 48 | -1.0350% | 71 | 68 | -3.95 | 0.0000% | n/a |
| `same-window` | trailing_entry_h=24 | -0.2052% | 68 | -0.9475% | 70 | 67 | -4.99 | 0.0875% | 0.33 |
| `thick-entry` | entry_trailing_apr=0.5, entry_now_apr=0.3 | 0.2075% | 30 | -0.1615% | 15 | 15 | -1.70 | 0.8735% | 3.83 |
| `patient-exit` | exit_now_apr=-1.0 | 0.2255% | 40 | -0.9230% | 66 | 62 | -3.82 | 0.1119% | 1.87 |
| `all-three` | trailing_entry_h=24, entry_trailing_apr=0.5, entry_now_apr=0.3, exit_now_apr=-1.0 | 0.3494% | 32 | -0.2774% | 34 | 32 | -2.66 | 0.7575% | 3.79 |

Candidate, chosen on the earlier part only: `all-three` (4 variants compared). **INCONCLUSIVE**: the later part holds 12 days and 32 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: enough days no, enough positions yes, excess over cash no, beats the original yes, costs x1.5 no, without best coin no.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
