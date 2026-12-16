# TRINITY DESK · TRINITY-MASTER on paper · PAPER ONLY · NOT REAL MONEY · NOT VALIDATED

**بالعربي:** حساب ورقي بـ$200,000 يتداول بيه النظام قاعدة TRINITY-MASTER اللي بعثها المالك. القاعدة تجريبية ما انعتمدت، فمحرك المخاطر يحدد حجم كل صفقة بحد 0.25% من الرصيد. الرصيد الحالي $200,000، يعني من البداية $0. ما ماسك شي هسه. إعادة التوازن الجاية: 2026-12-15. هذا ورق، مو فلوس حقيقية.

**What this is.** The owner's TRINITY-MASTER (research/external/trinity/), traded on paper so its record starts now. It is **EXPERIMENTAL**: its 20-year figures come from a backtest on 288 dates its author chose, and on real daily prices they did not hold as stated (research/results/TRINITY-MASTER-redteam.json, docs/TRINITY.md). The risk engine sizes every position as it sizes any unvalidated rule: at most 0.25% of the starting balance lost at its stop. No DEMO, no live account, no real money.

| | |
|---|---|
| Account | TRINITY-PAPER-200K: $200,000 paper, from 2026-11-23 |
| Equity | $200,000 (P/L $0); balance $200,000 |
| Risk | ACTIVE (ACTIVE) |
| Rule | TRINITY-MASTER promoted for PAPER as EXPERIMENTAL on 2026-11-21 |
| Last session | 2026-12-14; next rebalance about 2026-12-15 |
| Updated | 2026-12-16T09:58:17.677772+00:00 |

## Positions

| Instrument | Qty | Entry | Last close | Stop | P/L | Notional |
|---|---|---|---|---|---|---|
| none | | | | | | |

## Rebalances (the last twelve)

| Day | Weights QQQ / SPY / GLD / DBC | Held after |
|---|---|---|
| 2026-11-23 | 0.000 / 0.000 / 0.000 / 0.000 | nothing |

## The design book: the package's weights at their own size (measured, never traded)

From 2026-11-23: equity $200,000 (P/L $0), worst fall at the lows $0. A firm's 10% maximum loss: not reached; its 5% daily loss: not reached. This is what the package claims to do, measured on the four funds it was written for. It is kept apart from the account above and never added to it.

## Data problems

- DBC 2026-12-15: no close ({'o': 28.520000457763672, 'h': 28.625, 'l': 28.34000015258789, 'c': None, 'v': 649378.0, 'adj': None})
- GLD 2026-12-15: no close ({'o': 337.44000244140625, 'h': 341.32000732421875, 'l': 336.8900146484375, 'c': None, 'v': 6445974.0, 'adj': None})
- QQQ 2026-12-15: no close ({'o': 637.4299926757812, 'h': 639.22998046875, 'l': 626.3499755859375, 'c': None, 'v': 41433752.0, 'adj': None})
- SPY 2026-12-15: no close ({'o': 701.1500244140625, 'h': 701.8800048828125, 'l': 688.4500122070312, 'c': None, 'v': 74816897.0, 'adj': None})
- TLT 2026-12-15: no close ({'o': 82.1050033569336, 'h': 82.36000061035156, 'l': 81.93499755859375, 'c': None, 'v': 32250374.0, 'adj': None})
- USO 2026-12-15: no close ({'o': 128.44000244140625, 'h': 129.1699981689453, 'l': 126.91000366210938, 'c': None, 'v': 2269797.0, 'adj': None})
- UUP 2026-12-15: no close ({'o': 30.329999923706055, 'h': 30.329999923706055, 'l': 30.239999771118164, 'c': None, 'v': 1937332.0, 'adj': None})
- ^GSPC 2026-12-15: no close ({'o': 7019.080078125, 'h': 7025.14013671875, 'l': 6893.31982421875, 'c': None, 'v': 3542142000.0, 'adj': None})
- ^NDX 2026-12-15: no close ({'o': 26196.82421875, 'h': 26245.01953125, 'l': 25725.859375, 'c': None, 'v': 1553178000.0, 'adj': None})

## How it trades

- Every 15th trading day from the anchor, at the New York close: TRINITY-MASTER's weights from QQQ, SPY, GLD and DBC, the VIX, TLT and UUP read at the previous close. A weight above 1e-4 is held: NAS100, US500, XAUUSD, USOIL. The others are closed.
- Each entry is sized by the risk engine (0.25% of the starting balance at its stop for an unvalidated rule), with a stop 3.2% below the rebalance close. A stop hit leaves the instrument flat until the next rebalance.
- The hard gate checks every order and stop move and issues the only permit the paper broker accepts. Limits: $10,000 in a day (intraday lows included), $20,000 in all; a breach fails the account and closes everything.

Versions: agents agents-1.2.0, data data-1.0.0, decision decision-1.2.0, dual_ai dual-ai-1.21.0, edge_status edge-status-1.4.0, execution exec-1.9.0, experimental_ai experimental-ai-1.0.0, features feat-1.0.0, forward forward-1.3.0, forward_metrics forward-metrics-1.0.0, labels label-1.0.0, learning learning-1.2.0, llm_trader llm-trader-1.12.0, memory patterns-1.1.0, orchestrator orchestrator-1.27.0, prompt prompt-1.0.0, regime regime-1.0.0, review review-1.0.0, risk risk-1.17.0, risk_gate hard-gate-1.4.0, risk_profile hard-profile-1.3.0, taxonomy taxonomy-1.1.0, trend_desk trend-desk-1.2.0, trinity trinity-1.0.0, trinity_desk trinity-desk-1.0.0
