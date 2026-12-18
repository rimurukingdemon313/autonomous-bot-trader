# TRINITY DESK · TRINITY-MASTER on paper · PAPER ONLY · NOT REAL MONEY · NOT VALIDATED

**بالعربي:** حساب ورقي بـ$200,000 يتداول بيه النظام قاعدة TRINITY-MASTER اللي بعثها المالك. القاعدة تجريبية ما انعتمدت، فمحرك المخاطر يحدد حجم كل صفقة بحد 0.25% من الرصيد. الرصيد الحالي $200,488، يعني من البداية $488. الماسكهم هسه: NAS100، US500. إعادة التوازن الجاية: 2027-01-05. هذا ورق، مو فلوس حقيقية.

**What this is.** The owner's TRINITY-MASTER (research/external/trinity/), traded on paper so its record starts now. It is **EXPERIMENTAL**: its 20-year figures come from a backtest on 288 dates its author chose, and on real daily prices they did not hold as stated (research/results/TRINITY-MASTER-redteam.json, docs/TRINITY.md). The risk engine sizes every position as it sizes any unvalidated rule: at most 0.25% of the starting balance lost at its stop. No DEMO, no live account, no real money.

| | |
|---|---|
| Account | TRINITY-PAPER-200K: $200,000 paper, from 2026-11-23 |
| Equity | $200,488 (P/L $488); balance $200,000 |
| Risk | ACTIVE (ACTIVE) |
| Rule | TRINITY-MASTER promoted for PAPER as EXPERIMENTAL on 2026-11-21 |
| Last session | 2026-12-16; next rebalance about 2027-01-05 |
| Updated | 2026-12-18T01:47:52.726436+00:00 |

## Positions

| Instrument | Qty | Entry | Last close | Stop | P/L | Notional |
|---|---|---|---|---|---|---|
| NAS100 | 0.6 | 25,729.33 | 26,251.93 | 24,905.17 | $314 | $15,751 |
| US500 | 2.18 | 6,893.81 | 6,973.83 | 6,672.87 | $174 | $15,203 |

## Rebalances (the last twelve)

| Day | Weights QQQ / SPY / GLD / DBC | Held after |
|---|---|---|
| 2026-11-23 | 0.000 / 0.000 / 0.000 / 0.000 | nothing |
| 2026-12-15 | 0.407 / 0.442 / 0.000 / 0.000 | NAS100, US500 |

## The design book: the package's weights at their own size (measured, never traded)

From 2026-11-23: equity $202,450 (P/L $2,450), worst fall at the lows -$2,521. A firm's 10% maximum loss: not reached; its 5% daily loss: not reached. This is what the package claims to do, measured on the four funds it was written for. It is kept apart from the account above and never added to it.

## Data problems

- CL=F 2026-12-17: no close ({'o': 78.69000244140625, 'h': 80.66999816894531, 'l': 80.30999755859375, 'c': None, 'v': 4840.0, 'adj': None})
- DBC 2026-12-17: no close ({'o': 28.950000762939453, 'h': 29.204999923706055, 'l': 28.93000030517578, 'c': None, 'v': 605917.0, 'adj': None})
- GC=F 2026-12-17: no close ({'o': 3675.699951171875, 'h': 3727.199951171875, 'l': 3704.39990234375, 'c': None, 'v': 8320.0, 'adj': None})
- GLD 2026-12-17: no close ({'o': 335.739990234375, 'h': 340.5, 'l': 335.2250061035156, 'c': None, 'v': 7484725.0, 'adj': None})
- QQQ 2026-12-17: no close ({'o': 650.7319946289062, 'h': 667.6799926757812, 'l': 650.1900024414062, 'c': None, 'v': 58032734.0, 'adj': None})
- SPY 2026-12-17: no close ({'o': 704.9099731445312, 'h': 719.239990234375, 'l': 704.8699951171875, 'c': None, 'v': 74581650.0, 'adj': None})
- TLT 2026-12-17: no close ({'o': 80.91500091552734, 'h': 80.9800033569336, 'l': 80.56500244140625, 'c': None, 'v': 52474343.0, 'adj': None})
- USO 2026-12-17: no close ({'o': 135.83999633789062, 'h': 137.39999389648438, 'l': 135.36000061035156, 'c': None, 'v': 1850578.0, 'adj': None})
- UUP 2026-12-17: no close ({'o': 30.420000076293945, 'h': 30.460100173950195, 'l': 30.329999923706055, 'c': None, 'v': 3545502.0, 'adj': None})

## How it trades

- Every 15th trading day from the anchor, at the New York close: TRINITY-MASTER's weights from QQQ, SPY, GLD and DBC, the VIX, TLT and UUP read at the previous close. A weight above 1e-4 is held: NAS100, US500, XAUUSD, USOIL. The others are closed.
- Each entry is sized by the risk engine (0.25% of the starting balance at its stop for an unvalidated rule), with a stop 3.2% below the rebalance close. A stop hit leaves the instrument flat until the next rebalance.
- The hard gate checks every order and stop move and issues the only permit the paper broker accepts. Limits: $10,000 in a day (intraday lows included), $20,000 in all; a breach fails the account and closes everything.

Versions: agents agents-1.2.0, data data-1.0.0, decision decision-1.2.0, dual_ai dual-ai-1.21.0, edge_status edge-status-1.4.0, execution exec-1.9.0, experimental_ai experimental-ai-1.0.0, features feat-1.0.0, forward forward-1.3.0, forward_metrics forward-metrics-1.0.0, labels label-1.0.0, learning learning-1.2.0, llm_trader llm-trader-1.12.0, memory patterns-1.1.0, orchestrator orchestrator-1.27.0, prompt prompt-1.0.0, regime regime-1.0.0, review review-1.0.0, risk risk-1.17.0, risk_gate hard-gate-1.4.0, risk_profile hard-profile-1.3.0, taxonomy taxonomy-1.1.0, trend_desk trend-desk-1.2.0, trinity trinity-1.0.0, trinity_desk trinity-desk-1.0.0
