# FUNDED-P — a funded-account paper track of TRND-1 · PAPER ONLY, NOT REAL MONEY

Updated 2027-01-01 02:47 UTC · funded-paper-1.1.2 · started 2026-11-09 · public daily closes · no broker

## ملخص بالعربي

- مسار نص الحجم: المرحلة الأولى (الهدف +10%)، الرصيد $199,445 (من $200,000: -555)، ماسك: GER40، UK100.
- مسار الحجم الكامل: المرحلة الأولى (الهدف +10%)، الرصيد $198,910 (من $200,000: -1,090)، ماسك: GER40، UK100.
- هالشهر القاعدة ماسكة: GER40، UK100. وبرّه: US500، NAS100.
- القرار الجاي: آخر يوم تداول بالشهر (2027-01-29)، بعد الإغلاق.
- حساب ورقي للقياس، مو فلوس حقيقية، والماضي مو وعد.

## The tracks

| Track | Status | Equity | Phase P&L | Target | Trading days | Held | Last close |
|---|---|---|---|---|---|---|---|
| HALF (50% of the balance when all four are held, stop 6% a day) | **PHASE 1** | $199,444.92 | -555.08 | $220,000 | 5 | GER40, UK100 | 2026-12-31 |
| FULL (100% of the balance when all four are held, no stop) | **PHASE 1** | $198,909.83 | -1,090.17 | $220,000 | 5 | GER40, UK100 | 2026-12-31 |

### HALF: events

- none yet

| Date | Phase | Equity | Day P&L |
|---|---|---|---|
| 2026-12-10 | 1 | $198,292.89 | -586.08 |
| 2026-12-11 | 1 | $197,811.70 | -481.19 |
| 2026-12-14 | 1 | $197,776.97 | -34.73 |
| 2026-12-15 | 1 | $197,208.38 | -568.58 |
| 2026-12-16 | 1 | $196,636.47 | -571.91 |
| 2026-12-17 | 1 | $197,228.58 | +592.10 |
| 2026-12-18 | 1 | $197,724.73 | +496.15 |
| 2026-12-21 | 1 | $198,201.68 | +476.95 |
| 2026-12-22 | 1 | $198,463.42 | +261.74 |
| 2026-12-23 | 1 | $199,059.10 | +595.68 |
| 2026-12-24 | 1 | $199,129.23 | +70.13 |
| 2026-12-28 | 1 | $199,270.80 | +141.57 |
| 2026-12-29 | 1 | $199,324.86 | +54.05 |
| 2026-12-30 | 1 | $199,418.20 | +93.35 |
| 2026-12-31 | 1 | $199,444.92 | +26.72 |

### FULL: events

- none yet

| Date | Phase | Equity | Day P&L |
|---|---|---|---|
| 2026-12-10 | 1 | $196,605.77 | -1,172.17 |
| 2026-12-11 | 1 | $195,643.40 | -962.38 |
| 2026-12-14 | 1 | $195,573.94 | -69.46 |
| 2026-12-15 | 1 | $194,436.77 | -1,137.17 |
| 2026-12-16 | 1 | $193,292.94 | -1,143.83 |
| 2026-12-17 | 1 | $194,477.15 | +1,184.21 |
| 2026-12-18 | 1 | $195,469.46 | +992.31 |
| 2026-12-21 | 1 | $196,423.36 | +953.91 |
| 2026-12-22 | 1 | $196,946.85 | +523.48 |
| 2026-12-23 | 1 | $198,138.20 | +1,191.35 |
| 2026-12-24 | 1 | $198,278.47 | +140.27 |
| 2026-12-28 | 1 | $198,561.60 | +283.14 |
| 2026-12-29 | 1 | $198,669.71 | +108.11 |
| 2026-12-30 | 1 | $198,856.40 | +186.69 |
| 2026-12-31 | 1 | $198,909.83 | +53.43 |

## This month's decisions (January 2027)

What the rule holds now, and at the latest close what a HALF position ($25,000) is and where its one-day stop sits for the next day. GER 40 and UK 100 are priced in euros and pounds: their units use the latest EUR/USD and GBP/USD rates (shown); the contract size of a lot is the broker's.

| Index | This month | Month-end close | Mean of ten month-ends | Latest close | HALF units | HALF stop |
|---|---|---|---|---|---|---|
| US500 | flat | 7,265.61 (2026-12-31) | 7,383.48 | 7,265.61 (2026-12-31) | 3.44 | 6,829.67 |
| NAS100 | flat | 27,264.36 (2026-12-31) | 28,265.61 | 27,264.36 (2026-12-31) | 0.92 | 25,628.50 |
| GER40 | **HOLD** | 26,585.06 (2026-12-30) | 25,193.64 | 26,585.06 (2026-12-30) | 0.89 at 1.0597 | 24,989.96 |
| UK100 | **HOLD** | 10,960.30 (2026-12-31) | 10,614.54 | 10,960.30 (2026-12-31) | 1.80 at 1.2701 | 10,302.68 |

## The rules

TRND-1's rule, unchanged, on the US 500, US Tech 100, GER 40 and UK 100: an index is held for a month if the last month-end close before it is above the mean of the ten month-end closes before it; never short. 0.05% each switch; no swap; no dividends. A day losing $10,000, or equity at $180,000, fails; +10% then +5% (each with at least 4 trading days) pass the two phases. Closes only; a close counts 30 minutes after its exchange closes. `scripts/funded_paper.py`, `docs/FUNDED_PAPER.md`.
