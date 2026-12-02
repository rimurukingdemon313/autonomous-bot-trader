# Paper systems: the performance audit and the optimization cycle

**PAPER ONLY · NOT REAL MONEY · NOTHING HERE IS A PROFIT CLAIM.** Written by the performance cycle on GitHub's runner (`scripts/perf_cycle.py`), with no person in the loop. It reads the paper systems' own ledgers, recomputes every figure by a second route, and changes neither system.

**بالعربي:** مكتب TRND-1: الرصيد $195,998.39، المحقّق -$3,352.65، غير المحقّق -$648.96، الصفقات المسكّرة 2. رادار RADAR-1: دفتره -3.66% من رأس ماله الورقي، 328 صفقة مسكّرة، الرابح منها 55. المطابقة: كل الأرقام تطابقت من مصدرين. تجربة التحسين: غير حاسمة لأن العيّنة صغيرة. المنافسين المسجّلين: 0. النظام الأصلي ما انلمس.

Updated 2026-12-02 03:03 UTC · perf-1.0.1 · cycles so far: 76

## 1. TRND-1: the trend desk's paper account

**Reconciled: 34 of 34 checks hold.** Each compares two routes to the same figure.

Last session: 2026-12-01 16:30 UTC. Paper only: no real money.

| | |
|---|---|
| Initial capital | $200,000.00 |
| Equity now | $195,998.39 |
| **Realized** P&L (closed trades, after every cost) | -$3,352.65 from -$3,319.88 gross |
| **Unrealized** P&L (open trades at the last close: a valuation, not a profit) | -$648.96 |
| Net after all costs (realized plus unrealized) | -$4,001.61 (-2.001%) |
| Open positions | 2 |
| Closed trades | 2: 0 won, 2 lost |
| Win rate | 0.0% |
| Average win / average loss | undefined: no winning trade / -$1,676.33 |
| Profit factor | 0.00 |
| Maximum drawdown, session closes | $8,359.66 |
| Maximum drawdown, inside a day | $8,490.31 |
| Below the peak now | $5,290.71 |
| Gross exposure | $47,483.89, 0.24x the equity |
| Loss if every stop were hit from here | $2,847.33 (limit $8,000.00) |
| Losing days | 11 of 17 |

Trade statistics: sample **insufficient** (2 closed). A ratio over no closed trade does not exist and is not shown as zero.

### Open positions and where the risk sits

| Index | Units | Entry | Mark | Move | Unrealized | Notional | Share of gross | Stop | Loss at the stop from here |
|---|---|---|---|---|---|---|---|---|---|
| GER40 | 0.84 | 26,268.04 | 25,558.05 | -2.70% | -$652.05 | $23,472.36 | 49.4% | 24,025.27 | $1,407.70 |
| UK100 | 1.7 | 10,783.50 | 10,784.89 | 0.01% | +$3.09 | $24,011.53 | 50.6% | 10,138.27 | $1,439.64 |

Concentration: 2 positions, the largest 50.6% of the gross; by size that is 2.0 equal positions, and by risk it is **one**: four equity indices, all long: one risk factor held four times.

### Against a benchmark

| | Since the start | What it is |
|---|---|---|
| The desk | -$4,001.61 | realized plus unrealized, after costs |
| Cash | +$467.12 | 3.875% a year on the starting balance for 22.00 days |
| The same indices bought and held | n/a | after an exit, holding on needs the index's later closes: not in these files |
| The same positions at one times the account | n/a | not computable from these files |

### Month by month, against the $4,000 target (a target, never a quota)

| Month | Days | Net | Of $4,000 |
|---|---|---|---|
| 2026-11 | 16 | -$4,375.51 | -109.4% |
| 2026-12 | 1 | +$373.90 | 9.3% |

## 2. RADAR-1: the funding radar's paper ledger

**Reconciled: 24 of 24 checks hold.** Each compares two routes to the same figure.

Marks from 2026-10-07 20:00 UTC to 2026-12-02 02:00 UTC (55.25 days). Paper only: no order is ever sent. Its preregistered single look is on 2026-12-06 and is read as registered, whatever this audit says.

Capital: ten slots of 2N: 20N. The radar has no cash account; N is not a dollar amount. P&L is in basis points (bp) of one leg's notional; 2,000 bp summed over positions is 1% of the book.

| | In bp of N | In % of the book | On a $100,000 book (illustration) |
|---|---|---|---|
| **Realized** (closed positions, after every fill) | -7,301.2 | -3.6506% | -$3,650.61 |
| **Unrealized** (open positions at their marks, entry fills paid) | -19.5 | -0.0098% | -$9.75 |
| The book if every open position were closed now | -7,391.2 | -3.6956% | -$3,695.61 |

| | |
|---|---|
| Closed positions | 328: 55 won, 273 lost |
| Win rate | 16.8% |
| Average win / average loss | 67.3 bp / -40.3 bp |
| Profit factor | 0.34 |
| Mean net a position | -22.3 bp (t -6.18) |
| Open positions | 4 of 10 slots; on average 26.1% of the capital was deployed |
| Book P&L | -3.6604% |
| Book excess over cash (3.875%/yr on the capital in use) | -3.8480% |
| Annualised excess on the capital deployed | -97.9%/yr |
| The same with costs x1.5 / x2 | -170.5% / -243.2% |
| Maximum drawdown of the book (hourly marks) | 3.6732% |
| t of the daily excess | -5.21 |
| Best coin, and the book's excess without it | INIT: -4.2737% |

### Where it came from

Funding received **4,126 bp**, price moves between the legs **-145 bp**, fills **-11,282 bp**: net **-7,301 bp**. A position earned 12.1 bp before costs and paid 34.4 bp: the costs are 2.83 times the gross. Half the positions were closed within 4.0 hours.

| Held for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| 1 hour or less | 103 | 5 | -3,627 bp | -35.2 bp | -7.93 | 49 | -102 | 3,574 |
| 1 to 6 hours | 112 | 19 | -3,292 bp | -29.4 bp | -5.17 | 981 | -445 | 3,828 |
| 6 to 24 hours | 77 | 19 | -772 bp | -10.0 bp | -1.33 | 1,626 | 249 | 2,646 |
| over 3 days | 5 | 2 | -38 bp | -7.7 bp | -0.71 | 168 | -31 | 176 |
| 1 to 3 days | 31 | 10 | 428 bp | 13.8 bp | 0.69 | 1,302 | 184 | 1,058 |

| Closed for | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| spread_reversed | 168 | 30 | -3,873 bp | -23.1 bp | -5.32 | 2,186 | -295 | 5,765 |
| spread_decayed | 93 | 3 | -3,263 bp | -35.1 bp | -17.76 | 155 | -183 | 3,234 |
| rebalance | 67 | 22 | -165 bp | -2.5 bp | -0.18 | 1,785 | 333 | 2,283 |

| Known at the entry: entry spread | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| under 50%/yr | 207 | 26 | -5,962 bp | -28.8 bp | -10.37 | 1,425 | -241 | 7,146 |
| 50 to 100%/yr | 74 | 17 | -1,005 bp | -13.6 bp | -1.37 | 1,179 | 336 | 2,519 |
| 100%/yr or more | 47 | 12 | -334 bp | -7.1 bp | -0.47 | 1,522 | -240 | 1,617 |

| Known at the entry: venue pair | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| short mexc / long gate | 244 | 43 | -5,831 bp | -23.9 bp | -6.19 | 2,579 | -113 | 8,296 |
| short gate / long mexc | 39 | 5 | -854 bp | -21.9 bp | -1.35 | 838 | -367 | 1,326 |
| short hyperliquid / long gate | 8 | 1 | -215 bp | -26.9 bp | -2.73 | 56 | 41 | 312 |
| short mexc / long hyperliquid | 6 | 0 | -190 bp | -31.7 bp | -3.61 | 22 | -14 | 198 |
| short gate / long hyperliquid | 20 | 4 | -185 bp | -9.3 bp | -0.71 | 285 | 310 | 780 |
| short dydx / long gate | 1 | 0 | -23 bp | -22.9 bp | n/a | 13 | 4 | 40 |
| short hyperliquid / long mexc | 10 | 2 | -3 bp | -0.3 bp | -0.02 | 333 | -6 | 330 |

| Known at the entry: time since the coin's previous position | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| within 6 hours of the coin's previous exit | 217 | 38 | -4,271 bp | -19.7 bp | -3.77 | 3,037 | 138 | 7,446 |
| a first entry, or later | 111 | 17 | -3,030 bp | -27.3 bp | -9.03 | 1,088 | -283 | 3,836 |

55 coins were traded and 49 of them lost. The five worst and the five best:

| Coin | Positions | Won | Sum | Mean | t | Funding | Price | Costs |
|---|---|---|---|---|---|---|---|---|
| AKE | 26 | 3 | -1,005 bp | -38.6 bp | -3.57 | 262 | -382 | 884 |
| BTW | 23 | 3 | -967 bp | -42.1 bp | -7.97 | 92 | -278 | 782 |
| EVAA | 29 | 6 | -876 bp | -30.2 bp | -3.80 | 281 | -171 | 986 |
| SOXL | 22 | 1 | -755 bp | -34.3 bp | -10.62 | 135 | -142 | 748 |
| IRYS | 18 | 3 | -620 bp | -34.5 bp | -4.50 | 212 | -220 | 612 |
| INIT | 8 | 5 | 861 bp | 107.6 bp | 1.50 | 1,020 | 132 | 291 |
| IOST | 4 | 3 | 450 bp | 112.4 bp | 0.98 | 358 | 227 | 136 |
| BULLA | 10 | 5 | 230 bp | 23.1 bp | 0.47 | 308 | 263 | 340 |
| ACE | 2 | 1 | 127 bp | 63.7 bp | 0.66 | 170 | 23 | 66 |
| RSR | 3 | 3 | 58 bp | 19.4 bp | 1.47 | 67 | 98 | 107 |

Concentration: the most traded coin (EVAA) is 9.0% of the positions; by count the book is 24.0 equal coins. Venue pairs: short mexc / long gate 247, short gate / long mexc 39, short gate / long hyperliquid 21, short hyperliquid / long mexc 10, short hyperliquid / long gate 8, short mexc / long hyperliquid 6, short dydx / long gate 1.

| Open now | Short / long | Opened | Entry spread | Funding | Price | Fills paid | Net at the marks | Net if closed now |
|---|---|---|---|---|---|---|---|---|
| EVAA | mexc / gate | 2026-12-01 15:00 UTC | 90.5%/yr | 45.4 | 14.7 | 17.0 | 43.2 bp | 26.2 bp |
| WLFI | mexc / gate | 2026-12-01 17:00 UTC | 84.2%/yr | 10.1 | -6.4 | 17.0 | -13.3 bp | -30.3 bp |
| FIGHT | mexc / gate | 2026-12-01 23:00 UTC | 148.2%/yr | 8.3 | -21.1 | 17.0 | -29.8 bp | -46.8 bp |
| TRUMP | gate / hyperliquid | 2026-12-02 02:00 UTC | 28.5%/yr | 0.0 | 0.0 | 19.5 | -19.5 bp | -39.0 bp |

## 3. The weakness, the hypothesis and the experiment

**Largest weakness** (a class known when a position is opened, measured against the rest of the book): entry spread, *under 50%/yr*: 207 positions, mean -28.8 bp (t -10.37) against -11.1 bp for the rest (t of the difference -1.99); 3,672 bp lost beyond what the rest would have.

**Hypothesis.** Positions opened on a trailing spread under 50%/yr do not earn their round trip. Asking twice the spread at the entry removes them; whether the entries that remain earn more than cash is what the replay measures.

**Tested by** the declared variant `thick-entry` in the replay below.

### The replay: the radar's frozen rules and the declared variants on the same stored quotes

Stored hours in hand: 647 (2026-11-04 23:00 UTC to 2026-12-02 01:00 UTC); days archived: 28; added this cycle: 2026-12-01.

Fidelity: the replay of the original rules reproduces 145 of the radar's 150 real positions opened in these hours to the hundredth of a basis point (150 matched by entry). Differences: 0 only in the real ledger, 2 only in the replay; 2 of them on a coin the radar already held when the replay began (AKE, IDOL, SOL, SOXL, UAI). The replay is taken as faithful.

Earlier part 2026-11-07 22:00 UTC to 2026-11-20 00:00 UTC; later part to 2026-12-02 02:00 UTC. Excess over cash in % of the book.

| Variant | What changes | Earlier: excess | positions | Later: excess | positions | closed | t (daily) | Later, less the original | its t |
|---|---|---|---|---|---|---|---|---|---|
| `original` | nothing: the registered rules | -0.3345% | 68 | -1.2485% | 84 | 79 | -4.01 | 0.0000% | n/a |
| `same-window` | trailing_entry_h=24 | -0.3547% | 79 | -1.1647% | 84 | 80 | -4.68 | 0.0837% | 0.36 |
| `thick-entry` | entry_trailing_apr=0.5, entry_now_apr=0.3 | 0.1423% | 33 | -0.2550% | 25 | 22 | -2.09 | 0.9934% | 3.90 |
| `patient-exit` | exit_now_apr=-1.0 | -0.0722% | 60 | -1.2077% | 75 | 70 | -3.60 | 0.0408% | 0.75 |
| `all-three` | trailing_entry_h=24, entry_trailing_apr=0.5, entry_now_apr=0.3, exit_now_apr=-1.0 | 0.2882% | 40 | -0.4952% | 43 | 39 | -2.65 | 0.7533% | 4.89 |

Candidate, chosen on the earlier part only: `all-three` (4 variants compared). **INCONCLUSIVE**: the later part holds 13 days and 39 closed positions: 30 and 30 are needed before anything is judged.

Gates on the later part: enough days no, enough positions yes, excess over cash no, beats the original yes, costs x1.5 no, without best coin no.

A variant is proposed as a registered challenger only when every gate holds. A proposal is a request for a preregistered forward test, never a replacement of the original.

### Registered challengers, judged forward

None is registered. RADX-1, the diagnosis these variants came from, failed as registered (one of its two parts did not hold on the later positions), and by its own rule no challenger follows from it. One is registered only after a variant passes the gates above.


## 4. What is not claimed

- An unrealized gain is a valuation at the last close. It is not profit until the trade is closed.
- A variant that loses less than the original has not been shown to earn anything.
- No figure here is a backtest, and none is added to a research result.
