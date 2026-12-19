# TREND DESK · TRND-1 traded by the system itself · PAPER ONLY · NOT REAL MONEY

**بالعربي:** هذا حساب ورقي بـ$200,000 يتداول بيه النظام قاعدة TRND-1 وحده، من غير ما أحد يدخل صفقة بإيده. الرصيد الحالي (مع الصفقات المفتوحة) $195,250، يعني الربح أو الخسارة من البداية -$4,750. الحساب شغّال. الماسكهم هسه: GER40، UK100. كل مؤشر ماسكه عليه وقف تحت آخر إغلاق بـ6%، ويتحرك كل مساء. هذا ورق، مو فلوس حقيقية، والماضي ما يضمن المستقبل.

| | |
|---|---|
| Account | TRND1-PAPER-200K: $200,000 paper, from 2026-11-09 |
| Equity | $195,250 (P/L -$4,750); balance $196,647 |
| Today | reference $196,647 on 2026-12-17; the day may lose $10,000 at most |
| Risk | ACTIVE (ACTIVE) |
| Rule | TRND-1: VALIDATED/HEALTHY (2 promoted rule(s)) |
| Last session | 2026-12-17T21:00:00+00:00 |
| Updated | 2026-12-19T01:40:19.025557+00:00 |

## Positions

| Index | Units | Entry | Last close | Stop | P/L | Notional |
|---|---|---|---|---|---|---|
| GER40 | 0.84 | 26,268.04 | 25,174.76 | 23,664.98 | -$988 | $22,753 |
| UK100 | 1.7 | 10,783.50 | 10,595.80 | 9,960.52 | -$410 | $23,130 |

## The rule now

| Index | For | Decision | Month-end close | Ten-month mean | Latest close | Its stop if held |
|---|---|---|---|---|---|---|
| US500 | 2026-12 | **flat** | 7,344.73 (2026-11-30) | 7,344.80 | 7,301.33 (2026-12-18) | 6,863.25 |
| NAS100 | 2026-12 | **flat** | 27,065.43 (2026-11-30) | 28,035.18 | 27,826.76 (2026-12-18) | 26,157.16 |
| GER40 | 2026-12 | **HOLD** | 25,373.68 (2026-11-30) | 25,063.56 | 25,175.51 (2026-12-17) | 23,664.98 |
| UK100 | 2026-12 | **HOLD** | 10,695.20 (2026-11-30) | 10,609.57 | 10,596.30 (2026-12-17) | 9,960.52 |

## Closed trades

| Index | Opened | Closed | Entry | Exit | Why | P/L | R |
|---|---|---|---|---|---|---|---|
| NAS100 | 2026-11-09 | 2026-11-20 | 27,908.47 | 24,925.93 | STOP | -$2,661 | -1.78 |
| US500 | 2026-11-09 | 2026-11-30 | 7,550.29 | 7,344.38 | RULE | -$692 | -0.46 |

Stops moved: 75. Refused or unknown: 2.

## Data problems

- GER40 2026-12-18: a price is missing, not finite or not positive ((25159.48046875, 25483.4609375, 25156.2890625, nan)): nothing from 2026-12-18 on is used
- UK100 2026-12-18: a price is missing, not finite or not positive ((10595.3203125, 10712.58984375, 10588.3701171875, nan)): nothing from 2026-12-18 on is used

## How it trades

- TRND-1: an index is held for a month if its month-end close is above the mean of its ten month-end closes; otherwise nothing is held. Long or flat, never short.
- The switch is at the close of the month's last weekday (the next close, if that day is a holiday).
- Each entry is sized by the risk engine: at most $1,500 lost at its stop, all costs included. The hard gate checks every order and every stop move and issues the only permit the paper broker accepts.
- The stop is 6% below each close and moves after every close. After it is hit, the index stays flat until the next month-end decision.
- Limits: $10,000 in a day (each session's intraday low included), $20,000 in all. A breach fails the account and closes every position, as a firm would.

Versions: agents agents-1.2.0, data data-1.0.0, decision decision-1.2.0, dual_ai dual-ai-1.21.0, edge_status edge-status-1.4.0, execution exec-1.9.0, experimental_ai experimental-ai-1.0.0, features feat-1.0.0, forward forward-1.3.0, forward_metrics forward-metrics-1.0.0, labels label-1.0.0, learning learning-1.2.0, llm_trader llm-trader-1.12.0, memory patterns-1.1.0, orchestrator orchestrator-1.27.0, prompt prompt-1.0.0, regime regime-1.0.0, review review-1.0.0, risk risk-1.17.0, risk_gate hard-gate-1.4.0, risk_profile hard-profile-1.3.0, taxonomy taxonomy-1.1.0, trend_desk trend-desk-1.2.0, trinity trinity-1.0.0, trinity_desk trinity-desk-1.0.0
