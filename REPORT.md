# TRINITY DESK · TRINITY-MASTER on paper · PAPER ONLY · NOT REAL MONEY · NOT VALIDATED

**بالعربي:** حساب ورقي بـ$200,000 يتداول بيه النظام قاعدة TRINITY-MASTER اللي بعثها المالك. القاعدة تجريبية ما انعتمدت، فمحرك المخاطر يحدد حجم كل صفقة بحد 0.25% من الرصيد. الرصيد الحالي $200,000، يعني من البداية $0. ما ماسك شي هسه. إعادة التوازن الجاية: 2026-12-15. هذا ورق، مو فلوس حقيقية.

**What this is.** The owner's TRINITY-MASTER (research/external/trinity/), traded on paper so its record starts now. It is **EXPERIMENTAL**: its 20-year figures come from a backtest on 288 dates its author chose, and on real daily prices they did not hold as stated (research/results/TRINITY-MASTER-redteam.json, docs/TRINITY.md). The risk engine sizes every position as it sizes any unvalidated rule: at most 0.25% of the starting balance lost at its stop. No DEMO, no live account, no real money.

| | |
|---|---|
| Account | TRINITY-PAPER-200K: $200,000 paper, from 2026-11-23 |
| Equity | $200,000 (P/L $0); balance $200,000 |
| Risk | ACTIVE (ACTIVE) |
| Rule | TRINITY-MASTER promoted for PAPER as EXPERIMENTAL on 2026-11-21 |
| Last session | 2026-12-03; next rebalance about 2026-12-15 |
| Updated | 2026-12-04T02:02:50.507233+00:00 |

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

- CL=F 2026-12-03: no close ({'o': 84.38999938964844, 'h': 84.58000183105469, 'l': 84.23999786376953, 'c': None, 'v': 4387.0, 'adj': None})
- DBC 2026-12-03: no close ({'o': 29.959999084472656, 'h': 30.104999542236328, 'l': 29.934999465942383, 'c': None, 'v': 742927.0, 'adj': None})
- GC=F 2026-12-03: no close ({'o': 3759.10009765625, 'h': 3778.699951171875, 'l': 3750.89990234375, 'c': None, 'v': 12251.0, 'adj': None})
- GLD 2026-12-03: no close ({'o': 343.57000732421875, 'h': 345.489990234375, 'l': 342.29998779296875, 'c': None, 'v': 13850930.0, 'adj': None})
- QQQ 2026-12-03: no close ({'o': 663.5599975585938, 'h': 675.469970703125, 'l': 663.4199829101562, 'c': None, 'v': 38002096.0, 'adj': None})
- SPY 2026-12-03: no close ({'o': 733.0999755859375, 'h': 740.7349853515625, 'l': 732.97998046875, 'c': None, 'v': 35735299.0, 'adj': None})
- TLT 2026-12-03: no close ({'o': 80.0199966430664, 'h': 80.08999633789062, 'l': 79.62000274658203, 'c': None, 'v': 24145665.0, 'adj': None})
- USO 2026-12-03: no close ({'o': 141.50999450683594, 'h': 143.2949981689453, 'l': 140.0800018310547, 'c': None, 'v': 2678941.0, 'adj': None})
- UUP 2026-12-03: no close ({'o': 30.020000457763672, 'h': 30.040000915527344, 'l': 29.989999771118164, 'c': None, 'v': 1344198.0, 'adj': None})

## How it trades

- Every 15th trading day from the anchor, at the New York close: TRINITY-MASTER's weights from QQQ, SPY, GLD and DBC, the VIX, TLT and UUP read at the previous close. A weight above 1e-4 is held: NAS100, US500, XAUUSD, USOIL. The others are closed.
- Each entry is sized by the risk engine (0.25% of the starting balance at its stop for an unvalidated rule), with a stop 3.2% below the rebalance close. A stop hit leaves the instrument flat until the next rebalance.
- The hard gate checks every order and stop move and issues the only permit the paper broker accepts. Limits: $10,000 in a day (intraday lows included), $20,000 in all; a breach fails the account and closes everything.

Versions: agents agents-1.2.0, data data-1.0.0, decision decision-1.2.0, dual_ai dual-ai-1.21.0, edge_status edge-status-1.4.0, execution exec-1.9.0, experimental_ai experimental-ai-1.0.0, features feat-1.0.0, forward forward-1.3.0, forward_metrics forward-metrics-1.0.0, labels label-1.0.0, learning learning-1.2.0, llm_trader llm-trader-1.12.0, memory patterns-1.1.0, orchestrator orchestrator-1.27.0, prompt prompt-1.0.0, regime regime-1.0.0, review review-1.0.0, risk risk-1.17.0, risk_gate hard-gate-1.4.0, risk_profile hard-profile-1.3.0, taxonomy taxonomy-1.1.0, trend_desk trend-desk-1.2.0, trinity trinity-1.0.0, trinity_desk trinity-desk-1.0.0
