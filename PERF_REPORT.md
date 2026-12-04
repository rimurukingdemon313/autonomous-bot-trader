# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $196,546.66، المحقّق -$3,352.65، غير المحقّق -$116.48، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -4.27% من رأس ماله الورقي، 360 صفقة مسكّرة، الرابح منها 61. المطابقة: أكو رقم ما تطابق: شوف القسم المعلّم بالأسفل. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-04 04:33 UTC · perf-1.0.1 · cycles so far: 80

## PROBLEMS THIS CYCLE

- TRND-1: the ledger's open P&L is the last session's open P&L: expected -116.48, found -100.69
- TRND-1: equity is the start plus realized plus unrealized: expected 196530.87, found 196546.66
- TRND-1: the state file's equity is the last session's: expected 196546.66, found 196530.87
- TRND-1: the state file's P&L is equity less the start: expected -3453.34, found -3469.13
- TRND-1: the open positions' notional is the last session's gross exposure: expected 47702.39, found 47718.17

## 1. TRND-1: the trend desk's paper account

**NOT RECONCILED: 5 of 34 checks failed.**

- the ledger's open P&L is the last session's open P&L: expected `-116.48`, found `-100.69`
- equity is the start plus realized plus unrealized: expected `196530.87`, found `196546.66`
- the state file's equity is the last session's: expected `196546.66`, found `196530.87`
- the state file's P&L is equity less the start: expected `-3453.34`, found `-3469.13`
- the open positions' notional is the last session's gross exposure: expected `47702.39`, found `47718.17`

Last session: 2026-12-03 21:00 UTC. Paper only: no real money.

| | |
|---|---|
| Initial capital | $200,000.00 |
| Equity now | $196,546.66 |
| **Realized** P&L (closed trades, after every cost) | -$3,352.65 from -$3,319.88 gross |
| **Unrealized** P&L (open trades at the last close: a valuation, not a profit) | -$116.48 |
| Net after all costs (realized plus unrealized) | -$3,453.34 (-1.727%) |
| Open positions | 2 |
| Closed trades | 2: 0 won, 2 lost |
| Win rate | 0.0% |
| Average win / average loss | undefined: no winning trade / -$1,676.33 |
| Profit factor | 0.00 |
| Maximum drawdown, session closes | $8,359.66 |
| Maximum drawdown, inside a day | $8,490.31 |
| Below the peak now | $4,742.44 |
| Gross exposure | $47,702.39, 0.24x the equity |
| Loss if every stop were hit from here | $2,845.61 (limit $8,000.00) |
| Losing days | 11 of 19 |

Trade statistics: sample **insufficient** (2 closed). A ratio over no closed trade does not exist and is not shown as zero.

### Open positions and where the risk sits

| Index | Units | Entry | Mark | Move | Unrealized | Notional | Share of gross | Stop | Loss at the stop from here |
|---|---|---|---|---|---|---|---|---|---|
| GER40 | 0.84 | 26,268.04 | 25,800.49 | -1.78% | -$426.46 | $23,532.93 | 49.3% | 24,263.92 | $1,401.52 |
| UK100 | 1.7 | 10,783.50 | 10,923.60 | 1.30% | +$309.98 | $24,169.46 | 50.7% | 10,270.93 | $1,444.09 |

Concentration: 2 positions, the largest 50.7% of the gross; by size that is 2.0 equal positions, and by risk it is **one**: four equity indices, all long: one risk factor held four times.

### Against a benchmark

| | Since the start | What it is |
|---|---|---|
| The desk | -$3,453.34 | realized plus unrealized, after costs |
| Cash | +$513.57 | 3.875% a year on the starting balance for 24.19 days |
| The same indices bought and held | n/a | after an exit, holding on needs the index's later closes: not in these files |
| The same positions at one times the account | n/a | not computable from these files |

### Month by month, against the $4,000 target (a target, never a quota)

| Month | Days | Net | Of $4,000 |
|---|---|---|---|
| 2026-11 | 16 | -$4,375.51 | -109.4% |
| 2026-12 | 3 | +$922.17 | 23.1% |

## 2. RADAR-1: the funding radar's paper ledger

**Reconciled: 24 of 24 checks hold.** Each compares two routes to the same figure.

Marks from 2026-10-07 20:00 UTC to 2026-12-04 04:00 UTC (57.33 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -8,466.8 | -4.2334% | -$4,233.38 |
| **Unrealized** (open positions at their marks, entry fills paid) | -68.6 | -0.0343% | -$34.31 |
| The book if every open position were closed now | -8,586.4 | -4.2932% | -$4,293.19 |

| | |
|---|---|
| Closed positions | 360: 61 won, 299 lost |
| Win rate | 16.9% |
| Average win / average loss | 65.8 bp / -41.7 bp |
| Profit factor | 0.32 |
| Mean net a position | -23.5 bp (t -6.84) |
| Open positions | 3 of 10 slots; on average 26.7% of the capital was deployed |
| Book P&L | -4.2677% |
| Book excess over cash (3.875%/yr on the capital in use) | -4.4548% |
| Annualised excess on the capital deployed | -106.8%/yr |
| The same with costs x1.5 / x2 | -181.7% / -256.6% |
| Maximum drawdown of the book (hourly marks) | 4.2677% |
| t of the daily excess | -5.58 |
| Best coin, and the book's excess without it | INIT: -4.8806% |

### Where it came from

Funding received **4,660 bp**, price moves between the legs **-736 bp**, fills **-12,391 bp**: net **-8,467 bp**. A position earned 10.9 bp before costs and paid 34.4 bp: the costs are 3.16 times the gross. Half the positions were closed within 3.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 112 | 6 | -4,166 bp | -37.2 bp | -8.69 | 64 | -346 | 3,884 |
| 1 to 6 hours | 130 | 23 | -3,858 bp | -29.7 bp | -5.41 | 1,288 | -693 | 4,453 |
| 6 to 24 hours | 81 | 19 | -875 bp | -10.8 bp | -1.51 | 1,763 | 148 | 2,786 |
| over 3 days | 5 | 2 | -38 bp | -7.7 bp | -0.71 | 168 | -31 | 176 |
| 1 to 3 days | 32 | 11 | 470 bp | 14.7 bp | 0.76 | 1,376 | 186 | 1,092 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_reversed | 189 | 34 | -4,429 bp | -23.4 bp | -5.77 | 2,469 | -403 | 6,495 |
| spread_decayed | 101 | 3 | -3,926 bp | -38.9 bp | -13.23 | 226 | -641 | 3,511 |
| rebalance | 70 | 24 | -112 bp | -1.6 bp | -0.12 | 1,965 | 308 | 2,385 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 216 | 26 | -6,338 bp | -29.3 bp | -10.93 | 1,443 | -314 | 7,467 |
| 50 to 100%/yr | 81 | 17 | -1,353 bp | -16.7 bp | -1.81 | 1,309 | 94 | 2,756 |
| 100%/yr or more | 63 | 18 | -775 bp | -12.3 bp | -0.97 | 1,908 | -515 | 2,168 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 257 | 46 | -6,370 bp | -24.8 bp | -6.47 | 2,867 | -499 | 8,738 |
| short gate / long mexc | 49 | 6 | -1,331 bp | -27.2 bp | -2.08 | 846 | -511 | 1,666 |
| short gate / long hyperliquid | 23 | 4 | -270 bp | -11.8 bp | -1.02 | 299 | 328 | 897 |
| short mexc / long hyperliquid | 7 | 0 | -194 bp | -27.6 bp | -3.28 | 41 | -4 | 231 |
| short hyperliquid / long mexc | 13 | 3 | -140 bp | -10.8 bp | -0.61 | 351 | -61 | 429 |
| short hyperliquid / long gate | 10 | 2 | -139 bp | -13.9 bp | -0.68 | 244 | 8 | 390 |
| short dydx / long gate | 1 | 0 | -23 bp | -22.9 bp | n/a | 13 | 4 | 40 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| within 6 hours of the coin's previous exit | 244 | 43 | -5,093 bp | -20.9 bp | -4.35 | 3,566 | -273 | 8,386 |
| a first entry, or later | 116 | 18 | -3,374 bp | -29.1 bp | -8.43 | 1,094 | -463 | 4,005 |

56 coins were traded and 50 of them lost. The five worst and the five best:

| Coin | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| EVAA | 36 | 8 | -1,235 bp | -34.3 bp | -3.49 | 473 | -484 | 1,224 |
| BTW | 27 | 3 | -1,171 bp | -43.4 bp | -9.07 | 94 | -347 | 918 |
| AKE | 26 | 3 | -1,005 bp | -38.6 bp | -3.57 | 262 | -382 | 884 |
| SOXL | 22 | 1 | -755 bp | -34.3 bp | -10.62 | 135 | -142 | 748 |
| IRYS | 18 | 3 | -620 bp | -34.5 bp | -4.50 | 212 | -220 | 612 |
| INIT | 8 | 5 | 861 bp | 107.6 bp | 1.50 | 1,020 | 132 | 291 |
| IOST | 4 | 3 | 450 bp | 112.4 bp | 0.98 | 358 | 227 | 136 |
| BULLA | 10 | 5 | 230 bp | 23.1 bp | 0.47 | 308 | 263 | 340 |
| ACE | 2 | 1 | 127 bp | 63.7 bp | 0.66 | 170 | 23 | 66 |
| RSR | 3 | 3 | 58 bp | 19.4 bp | 1.47 | 67 | 98 | 107 |

Concentration: the most traded coin (EVAA) is 9.9% of the positions; by count the book is 24.0 equal coins. Venue pairs: short mexc / long gate 259, short gate / long mexc 50, short gate / long hyperliquid 23, short hyperliquid / long mexc 13, short hyperliquid / long gate 10, short mexc / long hyperliquid 7, short dydx / long gate 1.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| BTW | mexc / gate | 2026-12-03 10:00 UTC | 32.6%/yr | 22.1 | -20.1 | 17.0 | -15.0 bp | -32.0 bp |
| FIGHT | mexc / gate | 2026-12-03 14:00 UTC | 158.3%/yr | 19.7 | -33.7 | 17.0 | -31.0 bp | -48.0 bp |
| PEPE | gate / mexc | 2026-12-03 18:00 UTC | 28.2%/yr | 0.1 | -5.8 | 17.0 | -22.7 bp | -39.7 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 216 positions, mean -29.3 bp (t -10.93) against -14.8 bp for the rest (t of the difference -1.82); 3,146 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 697 (2026-11-04 23:00 UTC to 2026-12-04 03:00 UTC); days archived: 30; added this cycle: 2026-12-03.

Fidelity: the replay of the original rules reproduces 178 of the radar's 182 real positions opened in these hours to the hundredth of a basis point (182 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-11-21 00:00 UTC; later part to 2026-12-04 04:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `original` | nothing: the registered rules | -0.3759% | 70 | -1.4540% | 114 | 110 | -2.54 | 0.0000% | n/a |
| `same-window` | trailing_entry_h=24 | -0.4423% | 84 | -1.7026% | 109 | 104 | -4.39 | -0.2486% | -0.48 |
| `thick-entry` | entry_trailing_apr=0.5, entry_now_apr=0.3 | 0.0964% | 36 | -0.1614% | 42 | 40 | -0.38 | 1.2926% | 4.83 |
| `patient-exit` | exit_now_apr=-1.0 | -0.1183% | 62 | -1.4063% | 101 | 97 | -2.38 | 0.0477% | 0.81 |
| `all-three` | trailing_entry_h=24, entry_trailing_apr=0.5, entry_now_apr=0.3, exit_now_apr=-1.0 | 0.2629% | 41 | -0.9005% | 61 | 59 | -3.26 | 0.5535% | 1.08 |

Candidate, chosen on the earlier part only: `all-three` (4 variants compared). **INCONCLUSIVE**: the later part holds 14 days and 59 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: enough days no, enough positions yes, excess over cash no, beats the original no, costs x1.5 no, without best coin no.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
