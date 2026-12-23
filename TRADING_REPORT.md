# Trend desk: paper-trading performance

**PAPER TRADING · NOT REAL MONEY · NOT A BACKTEST.** TRND-1 traded by the system itself, forward from 2026-11-09, with simulated fills on each index's real daily close. Backtest and validated out-of-sample results are listed at the end and are never added to these figures.

**بالعربي:** هذا تقرير التداول الورقي وحده: فلوس مو حقيقية، ومو باكتيست، وما بيه ولا رقم من البحث. الرصيد هسه $196,146.72، يعني من البداية -$3,853.28. آخر يوم (2026-12-21) طلع +$435.21. بهالتشغيل صارت 4 مشكلة، مكتوبة تحت. الجلسة اللي بياناتها ناقصة ما تنطبق، وتنتظر لحد ما توصل كاملة. الصفقات المسكّرة: 2 (ربحت 0، خسرت 2). أكبر نزول من القمة: $8,490.31. الـ$4,000 بالشهر هدف مو إلزام: النظام ما يزيد المخاطرة ولا يفتح صفقة حتى يوصله.

Updated 2026-12-23 07:13 UTC · sessions run: 61 · recorded: 61 · last: 2026-12-21 · desk-ledger-1.1.0

**Problems this run.** A session whose data is incomplete is not applied, and nothing is filled in for it: it waits, with every session after it, for the first run that reads it complete, and is then applied in order.

- US500 2026-12-22: a price is missing, not finite or not positive ((7313.68017578125, 7322.5400390625, 7277.35986328125, nan)): nothing from 2026-12-22 on is used
- NAS100 2026-12-22: a price is missing, not finite or not positive ((27504.841796875, 27551.22265625, 27290.380859375, nan)): nothing from 2026-12-22 on is used
- GER40 2026-12-22: a price is missing, not finite or not positive ((25971.279296875, 26069.0, 25842.73046875, nan)): nothing from 2026-12-22 on is used
- UK100 2026-12-22: a price is missing, not finite or not positive ((10754.01953125, 10832.009765625, 10753.740234375, nan)): nothing from 2026-12-22 on is used

## Daily

Each session day's closing equity less the day before's. The newest is first; every day is in equity.csv.

| Day | Equity at the close | Net | Return | Worst fall in the day | Trades opened | Closed: won / lost |
|---|---|---|---|---|---|---|
| 2026-12-21 | $196,146.72 | +$435.21 | +0.22% | $17.78 | 0 | 0 / 0 |
| 2026-12-18 | $195,711.51 | +$462.01 | +0.24% | $41.51 | 0 | 0 / 0 |
| 2026-12-17 | $195,249.50 | +$534.30 | +0.27% | $17.78 | 0 | 0 / 0 |
| 2026-12-16 | $194,715.20 | -$517.85 | -0.27% | $628.38 | 0 | 0 / 0 |
| 2026-12-15 | $195,233.05 | -$533.52 | -0.27% | $634.38 | 0 | 0 / 0 |
| 2026-12-14 | $195,766.57 | -$23.98 | -0.01% | $117.94 | 0 | 0 / 0 |
| 2026-12-11 | $195,790.55 | -$457.43 | -0.23% | $1,141.89 | 0 | 0 / 0 |
| 2026-12-10 | $196,247.98 | -$560.37 | -0.28% | $592.85 | 0 | 0 / 0 |
| 2026-12-09 | $196,808.35 | +$254.22 | +0.13% | $17.78 | 0 | 0 / 0 |
| 2026-12-08 | $196,554.13 | -$92.02 | -0.05% | $226.50 | 0 | 0 / 0 |
| 2026-12-07 | $196,646.15 | -$106.34 | -0.05% | $185.96 | 0 | 0 / 0 |
| 2026-12-04 | $196,752.49 | +$205.83 | +0.10% | $162.53 | 0 | 0 / 0 |
| 2026-12-03 | $196,546.66 | +$16.13 | +0.01% | $137.98 | 0 | 0 / 0 |
| 2026-12-02 | $196,530.53 | +$532.11 | +0.27% | $17.78 | 0 | 0 / 0 |
| 2026-12-01 | $195,998.42 | +$373.93 | +0.19% | $17.75 | 0 | 0 / 0 |
| 2026-11-30 | $195,624.49 | +$60.10 | +0.03% | $135.97 | 0 | 0 / 1 |
| 2026-11-27 | $195,564.39 | +$779.60 | +0.40% | $0.00 | 0 | 0 / 0 |
| 2026-11-26 | $194,784.79 | +$867.50 | +0.45% | $0.00 | 0 | 0 / 0 |
| 2026-11-25 | $193,917.29 | -$427.94 | -0.22% | $1,159.65 | 0 | 0 / 0 |
| 2026-11-24 | $194,345.23 | -$442.74 | -0.23% | $685.29 | 0 | 0 / 0 |
| 2026-11-23 | $194,787.97 | +$1,858.53 | +0.96% | $0.00 | 0 | 0 / 0 |
| 2026-11-20 | $192,929.44 | -$3,126.68 | -1.59% | $3,257.33 | 0 | 0 / 1 |
| 2026-11-19 | $196,056.12 | -$1,486.89 | -0.75% | $1,572.16 | 0 | 0 / 0 |
| 2026-11-18 | $197,543.01 | -$548.50 | -0.28% | $956.26 | 0 | 0 / 0 |
| 2026-11-17 | $198,091.51 | -$1,365.11 | -0.68% | $1,956.11 | 0 | 0 / 0 |
| 2026-11-16 | $199,456.62 | -$1,326.39 | -0.66% | $1,469.30 | 0 | 0 / 0 |
| 2026-11-13 | $200,783.01 | -$342.69 | -0.17% | $953.75 | 0 | 0 / 0 |
| 2026-11-12 | $201,125.70 | -$0.99 | -0.00% | $655.48 | 0 | 0 / 0 |
| 2026-11-11 | $201,126.69 | +$1,372.76 | +0.69% | $0.00 | 0 | 0 / 0 |
| 2026-11-10 | $199,753.93 | -$238.67 | -0.12% | $738.11 | 0 | 0 / 0 |

## Cumulative (since 2026-11-09)

| | |
|---|---|
| Starting equity | $200,000.00 |
| Equity now | $196,146.72: -$3,853.28 (-1.93%) |
| Realized net P&L (closed trades) | -$3,352.65, from -$3,319.88 gross |
| Unrealized P&L (open trades, at the last close) | -$500.63 |
| Closed trades | 2: 0 won, 2 lost |
| Open trades | 2 |
| Costs paid on closed trades | spread $2.96 · commission $28.98 · slippage $0.83 · financing $0.00 (swap-free) |
| Open exposure | $46,627.51 notional, 0.24x the equity |
| Maximum drawdown (intraday lows included) | $8,490.31 (4.22% of the peak) |
| Below the peak now | $5,142.38 |
| Losing days / weeks / months | 18 of 31 · 3 of 7 · 1 of 2 |

## Monthly dashboard

The $4,000 a month is a target, never a quota: the desk does not trade more, or larger, to reach it (CLAUDE.md rule 8). A month in progress is marked so.

| Month | Starting equity | Ending equity | Net | Return | Max drawdown | Trades won / lost | Of $4,000 |
|---|---|---|---|---|---|---|---|
| 2026-11 | $200,000.00 | $195,624.49 | -$4,375.51 | -2.19% | $8,490.31 (4.22%) | 0 / 2 | -109.4% |
| 2026-12 (in progress) | $195,624.49 | $196,146.72 | +$522.23 | +0.27% | $2,203.68 (1.12%) | 0 / 0 | 13.1% |

## Every losing day, week and month

- **Days:** 2026-11-09 -$7.40, 2026-11-10 -$238.67, 2026-11-12 -$0.99, 2026-11-13 -$342.69, 2026-11-16 -$1,326.39, 2026-11-17 -$1,365.11, 2026-11-18 -$548.50, 2026-11-19 -$1,486.89, 2026-11-20 -$3,126.68, 2026-11-24 -$442.74, 2026-11-25 -$427.94, 2026-12-07 -$106.34, 2026-12-08 -$92.02, 2026-12-10 -$560.37, 2026-12-11 -$457.43, 2026-12-14 -$23.98, 2026-12-15 -$533.52, 2026-12-16 -$517.85
- **Weeks:** 2026-W47 -$7,853.57, 2026-W50 -$961.94, 2026-W51 -$79.04
- **Months:** 2026-11 -$4,375.51

## Every trade: the permanent ledger, never reset, nothing excluded

| # | Status | Instrument | Side | Opened | Closed | Entry | Exit or mark | Lots | Notional at entry | Leverage at entry | Gross | Spread | Commission | Slippage | Financing | Net | Exit | Signal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CLOSED | NAS100 | LONG | 2026-11-09 21:00 UTC | 2026-11-20 21:00 UTC | 27,908.47 | 24,925.93 | 0.89 | $24,837.12 | 0.124x | -$2,652.95 | $1.33 | $6.23 | $0.18 | $0.00 | **-$2,660.70** | STOP | TRND-1 BUY for 2026-11: the 2026-10-30 month-end close 28,384.85 was above the mean of its last ten month-end closes, 27,883.88 |
| 2 | CLOSED | US500 | LONG | 2026-11-09 21:00 UTC | 2026-11-30 21:00 UTC | 7,550.29 | 7,344.38 | 3.25 | $24,536.49 | 0.123x | -$666.93 | $1.62 | $22.75 | $0.65 | $0.00 | **-$691.96** | RULE | TRND-1 BUY for 2026-11: the 2026-10-30 month-end close 7,580.07 was above the mean of its last ten month-end closes, 7,304.23 |
| 3 | OPEN | GER40 | LONG | 2026-11-09 16:30 UTC | — | 26,268.04 | 25,786.22 | 0.84 | $24,773.82 | 0.124x | open -$434.30 | | | | | | | TRND-1 BUY for 2026-11: the 2026-10-30 month-end close 25,818.21 was above the mean of its last ten month-end closes, 24,980.08 |
| 4 | OPEN | UK100 | LONG | 2026-11-09 16:30 UTC | — | 10,783.50 | 10,753.00 | 1.70 | $24,665.05 | 0.123x | open -$66.33 | | | | | | | TRND-1 BUY for 2026-11: the 2026-10-30 month-end close 10,729.80 was above the mean of its last ten month-end closes, 10,562.40 |

An open trade is marked at the last close's bid, so the spread and the slippage at its entry are already in its P&L; its commission is charged, and its costs itemized, when it closes. Each closed trade's gross less its costs equals its net, as the paper broker booked it.

## Risk limits in force (never raised after a loss)

| | |
|---|---|
| Per trade | at most $1,500 lost at its stop, all costs included (0.75% of the starting balance); a fixed amount, never raised after a win or a loss |
| All open trades | at most $8,000 at their stops together (4.0%) |
| Daily loss limit | $10,000 from the day's reference, each session's intraday lows included (5.0%) |
| Weekly loss limit | 10.0% from the week's opening equity |
| Maximum loss | $20,000 (10.0%): equity at $180,000 fails the account and closes everything |
| Positions | at most 4, one per index; long or flat, never short; leverage at most 1x |
| NO TRADE | an index whose rule says flat is not held; nothing is traded to meet a target |

## Kept apart: never added to the paper figures

| Kind | What it is | Result | Where |
|---|---|---|---|
| Paper trading (this report) | TRND-1 traded forward by the system, simulated fills on real closes | above | trend-desk-data |
| Backtest (descriptive, not a test) | The desk's own code at its own sizing, replayed on 2004-2026 bars already judged | +3.4% a year on average; 6 losing years of 22; worst year -6.78%; worst fall $28,038 | research/results/TREND-DESK-replay.json |
| Validated out-of-sample | TRND-1's sealed holdout: the four indices at equal weight and fully invested, 2021-01..2026-09 | +0.785% a month on the invested book (not on the desk's smaller sizing) | research/knowledge/TRND-1-H.json |
