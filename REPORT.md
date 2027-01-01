# TREND DESK · TRND-1 traded by the system itself · PAPER ONLY · NOT REAL MONEY

**بالعربي:** هذا حساب ورقي بـ$200,000 يتداول بيه النظام قاعدة TRND-1 وحده، من غير ما أحد يدخل صفقة بإيده. الرصيد الحالي (مع الصفقات المفتوحة) $197,289، يعني الربح أو الخسارة من البداية -$2,711. الحساب شغّال. الماسكهم هسه: GER40، UK100. كل مؤشر ماسكه عليه وقف تحت آخر إغلاق بـ6%، ويتحرك كل مساء. هذا ورق، مو فلوس حقيقية، والماضي ما يضمن المستقبل.

| | |
|---|---|
| Account | TRND1-PAPER-200K: $200,000 paper, from 2026-11-09 |
| Equity | $197,289 (P/L -$2,711); balance $196,647 |
| Today | reference $197,222 on 2026-12-30; the day may lose $10,000 at most |
| Risk | ACTIVE (ACTIVE) |
| Rule | TRND-1: VALIDATED/HEALTHY (2 promoted rule(s)) |
| Last session | 2026-12-30T21:00:00+00:00 |
| Updated | 2027-01-01T08:14:43.658256+00:00 |

## Positions

| Index | Units | Entry | Last close | Stop | P/L | Notional |
|---|---|---|---|---|---|---|
| GER40 | 0.84 | 26,268.04 | 26,584.31 | 24,989.96 | $284 | $23,840 |
| UK100 | 1.7 | 10,783.50 | 10,948.10 | 10,291.68 | $358 | $23,782 |

## The rule now

| Index | For | Decision | Month-end close | Ten-month mean | Latest close | Its stop if held |
|---|---|---|---|---|---|---|
| US500 | 2027-01 | **flat** | 7,265.61 (2026-12-31) | 7,383.48 | 7,265.61 (2026-12-31) | 6,829.67 |
| NAS100 | 2027-01 | **flat** | 27,264.36 (2026-12-31) | 28,265.61 | 27,264.36 (2026-12-31) | 25,628.50 |
| GER40 | 2026-12 | **HOLD** | 25,373.68 (2026-11-30) | 25,063.56 | 26,585.06 (2026-12-30) | 24,989.96 |
| UK100 | 2027-01 | **HOLD** | 10,960.30 (2026-12-31) | 10,614.54 | 10,960.30 (2026-12-31) | 10,302.68 |

## Closed trades

| Index | Opened | Closed | Entry | Exit | Why | P/L | R |
|---|---|---|---|---|---|---|---|
| NAS100 | 2026-11-09 | 2026-11-20 | 27,908.47 | 24,925.93 | STOP | -$2,661 | -1.78 |
| US500 | 2026-11-09 | 2026-11-30 | 7,550.29 | 7,344.38 | RULE | -$692 | -0.46 |

Stops moved: 89. Refused or unknown: 2.

## How it trades

- TRND-1: an index is held for a month if its month-end close is above the mean of its ten month-end closes; otherwise nothing is held. Long or flat, never short.
- The switch is at the close of the month's last weekday (the next close, if that day is a holiday).
- Each entry is sized by the risk engine: at most $1,500 lost at its stop, all costs included. The hard gate checks every order and every stop move and issues the only permit the paper broker accepts.
- The stop is 6% below each close and moves after every close. After it is hit, the index stays flat until the next month-end decision.
- Limits: $10,000 in a day (each session's intraday low included), $20,000 in all. A breach fails the account and closes every position, as a firm would.

Versions: agents agents-1.2.0, data data-1.0.0, decision decision-1.2.0, dual_ai dual-ai-1.21.0, edge_status edge-status-1.4.0, execution exec-1.9.0, experimental_ai experimental-ai-1.0.0, features feat-1.0.0, forward forward-1.3.0, forward_metrics forward-metrics-1.0.0, labels label-1.0.0, learning learning-1.2.0, llm_trader llm-trader-1.12.0, memory patterns-1.1.0, orchestrator orchestrator-1.27.0, prompt prompt-1.0.0, regime regime-1.0.0, review review-1.0.0, risk risk-1.17.0, risk_gate hard-gate-1.4.0, risk_profile hard-profile-1.3.0, taxonomy taxonomy-1.1.0, trend_desk trend-desk-1.2.0, trinity trinity-1.0.0, trinity_desk trinity-desk-1.0.0
