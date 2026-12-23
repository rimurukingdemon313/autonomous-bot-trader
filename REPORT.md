# FUNDED-P — a funded-account paper track of TRND-1 · PAPER ONLY, NOT REAL MONEY

Updated 2026-12-23 07:23 UTC · funded-paper-1.1.2 · started 2026-11-09 · public daily closes · no broker

## ملخص بالعربي

- مسار نص الحجم: المرحلة الأولى (الهدف +10%)، الرصيد $198,202 (من $200,000: -1,798)، ماسك: GER40، UK100.
- مسار الحجم الكامل: المرحلة الأولى (الهدف +10%)، الرصيد $196,423 (من $200,000: -3,577)، ماسك: GER40، UK100.
- هالشهر القاعدة ماسكة: GER40، UK100. وبرّه: US500، NAS100.
- القرار الجاي: آخر يوم تداول بالشهر (2026-12-31)، بعد الإغلاق.
- حساب ورقي للقياس، مو فلوس حقيقية، والماضي مو وعد.

## The tracks

| Track | Status | Equity | Phase P&L | Target | Trading days | Held | Last close |
|---|---|---|---|---|---|---|---|
| HALF (50% of the balance when all four are held, stop 6% a day) | **PHASE 1** | $198,201.68 | -1,798.32 | $220,000 | 5 | GER40, UK100 | 2026-12-21 |
| FULL (100% of the balance when all four are held, no stop) | **PHASE 1** | $196,423.36 | -3,576.64 | $220,000 | 5 | GER40, UK100 | 2026-12-21 |

### HALF: events

- none yet

| Date | Phase | Equity | Day P&L |
|---|---|---|---|
| 2026-12-01 | 1 | $198,027.01 | +368.24 |
| 2026-12-02 | 1 | $198,585.65 | +558.64 |
| 2026-12-03 | 1 | $198,602.22 | +16.58 |
| 2026-12-04 | 1 | $198,817.25 | +215.03 |
| 2026-12-07 | 1 | $198,705.09 | -112.16 |
| 2026-12-08 | 1 | $198,608.58 | -96.51 |
| 2026-12-09 | 1 | $198,878.97 | +270.39 |
| 2026-12-10 | 1 | $198,292.89 | -586.08 |
| 2026-12-11 | 1 | $197,811.70 | -481.19 |
| 2026-12-14 | 1 | $197,776.97 | -34.73 |
| 2026-12-15 | 1 | $197,208.38 | -568.58 |
| 2026-12-16 | 1 | $196,636.47 | -571.91 |
| 2026-12-17 | 1 | $197,228.58 | +592.10 |
| 2026-12-18 | 1 | $197,724.73 | +496.15 |
| 2026-12-21 | 1 | $198,201.68 | +476.95 |

### FULL: events

- none yet

| Date | Phase | Equity | Day P&L |
|---|---|---|---|
| 2026-12-01 | 1 | $196,074.02 | +736.48 |
| 2026-12-02 | 1 | $197,191.29 | +1,117.27 |
| 2026-12-03 | 1 | $197,224.45 | +33.16 |
| 2026-12-04 | 1 | $197,654.50 | +430.06 |
| 2026-12-07 | 1 | $197,430.18 | -224.32 |
| 2026-12-08 | 1 | $197,237.16 | -193.02 |
| 2026-12-09 | 1 | $197,777.94 | +540.78 |
| 2026-12-10 | 1 | $196,605.77 | -1,172.17 |
| 2026-12-11 | 1 | $195,643.40 | -962.38 |
| 2026-12-14 | 1 | $195,573.94 | -69.46 |
| 2026-12-15 | 1 | $194,436.77 | -1,137.17 |
| 2026-12-16 | 1 | $193,292.94 | -1,143.83 |
| 2026-12-17 | 1 | $194,477.15 | +1,184.21 |
| 2026-12-18 | 1 | $195,469.46 | +992.31 |
| 2026-12-21 | 1 | $196,423.36 | +953.91 |

## This month's decisions (December 2026)

What the rule holds now, and at the latest close what a HALF position ($25,000) is and where its one-day stop sits for the next day. GER 40 and UK 100 are priced in euros and pounds: their units use the latest EUR/USD and GBP/USD rates (shown); the contract size of a lot is the broker's.

| Index | This month | Month-end close | Mean of ten month-ends | Latest close | HALF units | HALF stop |
|---|---|---|---|---|---|---|
| US500 | flat | 7,344.73 (2026-11-30) | 7,344.80 | 7,349.16 (2026-12-21) | 3.40 | 6,908.21 |
| NAS100 | flat | 27,065.43 (2026-11-30) | 28,035.18 | 27,897.92 (2026-12-21) | 0.90 | 26,224.04 |
| GER40 | **HOLD** | 25,373.68 (2026-11-30) | 25,063.56 | 25,786.97 (2026-12-21) | 0.91 at 1.0689 | 24,239.75 |
| UK100 | **HOLD** | 10,695.20 (2026-11-30) | 10,609.57 | 10,753.50 (2026-12-21) | 1.82 at 1.2772 | 10,108.29 |

## The rules

TRND-1's rule, unchanged, on the US 500, US Tech 100, GER 40 and UK 100: an index is held for a month if the last month-end close before it is above the mean of the ten month-end closes before it; never short. 0.05% each switch; no swap; no dividends. A day losing $10,000, or equity at $180,000, fails; +10% then +5% (each with at least 4 trading days) pass the two phases. Closes only; a close counts 30 minutes after its exchange closes. `scripts/funded_paper.py`, `docs/FUNDED_PAPER.md`.
