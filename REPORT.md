# TRINITY DESK · TRINITY-MASTER on paper · PAPER ONLY · NOT REAL MONEY · NOT VALIDATED

**بالعربي:** حساب ورقي بـ$200,000 يتداول بيه النظام قاعدة TRINITY-MASTER اللي بعثها المالك. القاعدة تجريبية ما انعتمدت، فمحرك المخاطر يحدد حجم كل صفقة بحد 0.25% من الرصيد. الرصيد الحالي $202,293، يعني من البداية $2,293. الماسكهم هسه: NAS100، US500. إعادة التوازن الجاية: 2027-01-05. هذا ورق، مو فلوس حقيقية.

**What this is.** The owner's TRINITY-MASTER (research/external/trinity/), traded on paper so its record starts now. It is **EXPERIMENTAL**: its 20-year figures come from a backtest on 288 dates its author chose, and on real daily prices they did not hold as stated (research/results/TRINITY-MASTER-redteam.json, docs/TRINITY.md). The risk engine sizes every position as it sizes any unvalidated rule: at most 0.25% of the starting balance lost at its stop. No DEMO, no live account, no real money.

| | |
|---|---|
| Account | TRINITY-PAPER-200K: $200,000 paper, from 2026-11-23 |
| Equity | $202,293 (P/L $2,293); balance $200,000 |
| Risk | ACTIVE (ACTIVE) |
| Rule | TRINITY-MASTER promoted for PAPER as EXPERIMENTAL on 2026-11-21 |
| Last session | 2026-12-21; next rebalance about 2027-01-05 |
| Updated | 2026-12-23T07:20:37.482710+00:00 |

## Positions

| Instrument | Qty | Entry | Last close | Stop | P/L | Notional |
|---|---|---|---|---|---|---|
| NAS100 | 0.6 | 25,729.33 | 27,897.17 | 24,905.17 | $1,301 | $16,738 |
| US500 | 2.18 | 6,893.81 | 7,348.91 | 6,672.87 | $992 | $16,021 |

## Rebalances (the last twelve)

| Day | Weights QQQ / SPY / GLD / DBC | Held after |
|---|---|---|
| 2026-11-23 | 0.000 / 0.000 / 0.000 / 0.000 | nothing |
| 2026-12-15 | 0.407 / 0.442 / 0.000 / 0.000 | NAS100, US500 |

## The design book: the package's weights at their own size (measured, never traded)

From 2026-11-23: equity $212,061 (P/L $12,061), worst fall at the lows -$4,069. A firm's 10% maximum loss: not reached; its 5% daily loss: not reached. This is what the package claims to do, measured on the four funds it was written for. It is kept apart from the account above and never added to it.

## Data problems

- DBC 2026-12-22: no close ({'o': 28.6200008392334, 'h': 28.809999465942383, 'l': 28.552000045776367, 'c': None, 'v': 1059321.0, 'adj': None})
- GLD 2026-12-22: no close ({'o': 329.20001220703125, 'h': 331.6700134277344, 'l': 328.3500061035156, 'c': None, 'v': 6348310.0, 'adj': None})
- QQQ 2026-12-22: no close ({'o': 670.1900024414062, 'h': 670.27001953125, 'l': 663.3599853515625, 'c': None, 'v': 37377062.0, 'adj': None})
- SPY 2026-12-22: no close ({'o': 728.9000244140625, 'h': 729.0499877929688, 'l': 724.5499877929688, 'c': None, 'v': 41289498.0, 'adj': None})
- TLT 2026-12-22: no close ({'o': 79.97000122070312, 'h': 80.0999984741211, 'l': 79.79010009765625, 'c': None, 'v': 22130315.0, 'adj': None})
- USO 2026-12-22: no close ({'o': 142.1300048828125, 'h': 143.0399932861328, 'l': 141.42999267578125, 'c': None, 'v': 2299734.0, 'adj': None})
- UUP 2026-12-22: no close ({'o': 29.690000534057617, 'h': 29.700000762939453, 'l': 29.639999389648438, 'c': None, 'v': 1555957.0, 'adj': None})
- ^GSPC 2026-12-22: no close ({'o': 7313.68017578125, 'h': 7322.5400390625, 'l': 7277.35986328125, 'c': None, 'v': 2678926000.0, 'adj': None})
- ^NDX 2026-12-22: no close ({'o': 27504.841796875, 'h': 27551.22265625, 'l': 27290.380859375, 'c': None, 'v': 1468391000.0, 'adj': None})
- ^VIX 2026-12-22: no close ({'o': 0.0, 'h': 0.0, 'l': 0.0, 'c': None, 'v': 0.0, 'adj': None})

## How it trades

- Every 15th trading day from the anchor, at the New York close: TRINITY-MASTER's weights from QQQ, SPY, GLD and DBC, the VIX, TLT and UUP read at the previous close. A weight above 1e-4 is held: NAS100, US500, XAUUSD, USOIL. The others are closed.
- Each entry is sized by the risk engine (0.25% of the starting balance at its stop for an unvalidated rule), with a stop 3.2% below the rebalance close. A stop hit leaves the instrument flat until the next rebalance.
- The hard gate checks every order and stop move and issues the only permit the paper broker accepts. Limits: $10,000 in a day (intraday lows included), $20,000 in all; a breach fails the account and closes everything.

Versions: agents agents-1.2.0, data data-1.0.0, decision decision-1.2.0, dual_ai dual-ai-1.21.0, edge_status edge-status-1.4.0, execution exec-1.9.0, experimental_ai experimental-ai-1.0.0, features feat-1.0.0, forward forward-1.3.0, forward_metrics forward-metrics-1.0.0, labels label-1.0.0, learning learning-1.2.0, llm_trader llm-trader-1.12.0, memory patterns-1.1.0, orchestrator orchestrator-1.27.0, prompt prompt-1.0.0, regime regime-1.0.0, review review-1.0.0, risk risk-1.17.0, risk_gate hard-gate-1.4.0, risk_profile hard-profile-1.3.0, taxonomy taxonomy-1.1.0, trend_desk trend-desk-1.2.0, trinity trinity-1.0.0, trinity_desk trinity-desk-1.0.0
