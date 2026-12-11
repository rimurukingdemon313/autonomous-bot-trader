# FUNDED-P — a funded-account paper track of TRND-1 · PAPER ONLY, NOT REAL MONEY

Updated 2026-12-11 23:58 UTC · funded-paper-1.1.2 · started 2026-11-09 · public daily closes · no broker

## ملخص بالعربي

- مسار نص الحجم: المرحلة الأولى (الهدف +10%)، الرصيد $198,094 (من $200,000: -1,906)، ماسك: GER40، UK100.
- مسار الحجم الكامل: المرحلة الأولى (الهدف +10%)، الرصيد $196,209 (من $200,000: -3,791)، ماسك: GER40، UK100.
- هالشهر القاعدة ماسكة: GER40، UK100. وبرّه: US500، NAS100.
- القرار الجاي: آخر يوم تداول بالشهر (2026-12-31)، بعد الإغلاق.
- حساب ورقي للقياس، مو فلوس حقيقية، والماضي مو وعد.

## The tracks

| Track | Status | Equity | Phase P&L | Target | Trading days | Held | Last close |
|---|---|---|---|---|---|---|---|
| HALF (50% of the balance when all four are held, stop 6% a day) | **PHASE 1** | $198,094.35 | -1,905.65 | $220,000 | 5 | GER40, UK100 | 2026-12-11 |
| FULL (100% of the balance when all four are held, no stop) | **PHASE 1** | $196,208.71 | -3,791.29 | $220,000 | 5 | GER40, UK100 | 2026-12-11 |

### HALF: events

- none yet

| Date | Phase | Equity | Day P&L |
|---|---|---|---|
| 2026-11-23 | 1 | $196,415.84 | +3,761.07 |
| 2026-11-24 | 1 | $195,446.12 | -969.72 |
| 2026-11-25 | 1 | $194,811.56 | -634.56 |
| 2026-11-26 | 1 | $195,768.47 | +956.91 |
| 2026-11-27 | 1 | $197,254.60 | +1,486.13 |
| 2026-11-30 | 1 | $197,658.77 | +404.17 |
| 2026-12-01 | 1 | $198,027.01 | +368.24 |
| 2026-12-02 | 1 | $198,585.65 | +558.64 |
| 2026-12-03 | 1 | $198,602.22 | +16.58 |
| 2026-12-04 | 1 | $198,817.25 | +215.03 |
| 2026-12-07 | 1 | $198,705.09 | -112.16 |
| 2026-12-08 | 1 | $198,608.58 | -96.51 |
| 2026-12-09 | 1 | $198,878.97 | +270.39 |
| 2026-12-10 | 1 | $198,292.89 | -586.08 |
| 2026-12-11 | 1 | $198,094.35 | -198.53 |

### FULL: events

- none yet

| Date | Phase | Equity | Day P&L |
|---|---|---|---|
| 2026-11-23 | 1 | $192,851.69 | +7,522.14 |
| 2026-11-24 | 1 | $190,912.24 | -1,939.45 |
| 2026-11-25 | 1 | $189,643.13 | -1,269.11 |
| 2026-11-26 | 1 | $191,556.94 | +1,913.82 |
| 2026-11-27 | 1 | $194,529.19 | +2,972.25 |
| 2026-11-30 | 1 | $195,337.54 | +808.35 |
| 2026-12-01 | 1 | $196,074.02 | +736.48 |
| 2026-12-02 | 1 | $197,191.29 | +1,117.27 |
| 2026-12-03 | 1 | $197,224.45 | +33.16 |
| 2026-12-04 | 1 | $197,654.50 | +430.06 |
| 2026-12-07 | 1 | $197,430.18 | -224.32 |
| 2026-12-08 | 1 | $197,237.16 | -193.02 |
| 2026-12-09 | 1 | $197,777.94 | +540.78 |
| 2026-12-10 | 1 | $196,605.77 | -1,172.17 |
| 2026-12-11 | 1 | $196,208.71 | -397.06 |

## This month's decisions (December 2026)

What the rule holds now, and at the latest close what a HALF position ($25,000) is and where its one-day stop sits for the next day. GER 40 and UK 100 are priced in euros and pounds: their units use the latest EUR/USD and GBP/USD rates (shown); the contract size of a lot is the broker's.

| Index | This month | Month-end close | Mean of ten month-ends | Latest close | HALF units | HALF stop |
|---|---|---|---|---|---|---|
| US500 | flat | 7,344.73 (2026-11-30) | 7,344.80 | 7,066.17 (2026-12-11) | 3.54 | 6,642.20 |
| NAS100 | flat | 27,065.43 (2026-11-30) | 28,035.18 | 26,312.85 (2026-12-11) | 0.95 | 24,734.07 |
| GER40 | **HOLD** | 25,373.68 (2026-11-30) | 25,063.56 | 25,605.05 (2026-12-10) | 0.90 at 1.0791 | 24,068.75 |
| UK100 | **HOLD** | 10,695.20 (2026-11-30) | 10,609.57 | 10,790.92 (2026-12-11) | 1.79 at 1.2918 | 10,143.46 |

## The rules

TRND-1's rule, unchanged, on the US 500, US Tech 100, GER 40 and UK 100: an index is held for a month if the last month-end close before it is above the mean of the ten month-end closes before it; never short. 0.05% each switch; no swap; no dividends. A day losing $10,000, or equity at $180,000, fails; +10% then +5% (each with at least 4 trading days) pass the two phases. Closes only; a close counts 30 minutes after its exchange closes. `scripts/funded_paper.py`, `docs/FUNDED_PAPER.md`.
