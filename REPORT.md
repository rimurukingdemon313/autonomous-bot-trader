# Funding radar: live paper ledger

Updated **2026-12-11 22:00 UTC**, run 1556, version `radar-1.0.0`. State from: cache. Quotes this hour: 2387.

**PAPER ONLY.** No order is ever sent. Every number is computed from public live quotes. Positions are short the perpetual on the venue paying more funding and long it on the other, on the same coin. Costs are each venue's taker fee plus 5 bp per fill.

| Venue | Status |
|---|---|
| hyperliquid | ok |
| gate | ok |
| mexc | ok |
| dydx | ok |

## Forward test RADAR-1

**FAILED** at the look of 2026-12-06 20:00 UTC, gates {'ann_excess_deployed': False, 't_excess_daily': False, 'costs_x1.5': False, 'without_best_coin': False, 'max_dd': True, 'run_coverage': True} (frozen in RADAR-1-look*.json)

## Performance (paper; capital = 2N per slot x 10 slots; excess = net P&L minus cash on 2N while open)

- days: 65.08
- run_coverage: 0.9955
- closed_positions: 428
- open_positions: 5
- utilisation: 0.2625
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -4.5868
- book_excess_pct: -4.8114
- ann_excess_deployed_pct: -103.203
- ann_excess_deployed_costs_x1.5_pct: -183.113
- ann_excess_deployed_costs_x2_pct: -263.024
- best_coin: INIT
- book_excess_without_best_coin_pct: -5.2372
- max_dd_pct: 4.7451
- t_excess_daily: -5.271

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| BTW | gate | mexc | 2026-12-11 09:00 | 82.4% | 50.1 | -109.6 | 17.0 | **-76.5** |
| POWER | mexc | gate | 2026-12-11 11:00 | 89.2% | 2.2 | 36.1 | 17.0 | **21.3** |
| AT | mexc | gate | 2026-12-11 14:00 | 38.9% | 2.1 | 14.2 | 17.0 | **-0.7** |
| EVAA | gate | mexc | 2026-12-11 22:00 | 40.0% | 0.0 | 0.0 | 17.0 | **-17.0** |
| ETH | dydx | gate | 2026-12-11 22:00 | 35.2% | 0.0 | 0.0 | 20.0 | **-20.0** |

## Closed positions (428)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
| EVAA | gate | mexc | 0.0 | spread_decayed | -50.0 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -10.3 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -44.0 |
| STRK | hyperliquid | gate | 0.1 | spread_reversed | -31.3 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -25.0 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -52.0 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -27.7 |
| STRK | hyperliquid | gate | 0.0 | spread_reversed | -38.8 |
| EDEN | mexc | gate | 1.3 | rebalance | -9.5 |
| ETH | dydx | gate | 1.6 | spread_reversed | -13.1 |
| POWER | mexc | gate | 0.0 | rebalance | -58.2 |
| POWER | mexc | gate | 0.5 | rebalance | -17.4 |
| BTW | gate | mexc | 0.2 | rebalance | 39.7 |
| BTW | gate | mexc | 0.5 | rebalance | -78.2 |
| EDEN | mexc | gate | 0.5 | rebalance | 38.1 |
| ZETA | gate | mexc | 0.1 | spread_reversed | 143.0 |
| EDEN | mexc | gate | 0.2 | rebalance | -126.8 |
| ZETA | gate | mexc | 0.1 | rebalance | 271.1 |
| ZETA | mexc | gate | 0.0 | spread_decayed | -229.0 |
| POWER | mexc | gate | 0.7 | spread_reversed | -19.8 |
| ZETA | mexc | gate | 0.0 | rebalance | 231.5 |
| ZETA | mexc | hyperliquid | 0.0 | spread_reversed | -47.8 |
| ETH | dydx | gate | 0.1 | spread_reversed | -39.1 |
| POWER | mexc | gate | 0.4 | rebalance | 20.1 |
| BTW | mexc | gate | 0.0 | spread_decayed | -69.6 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -16.0 |
| BTW | mexc | gate | 0.0 | spread_decayed | -15.1 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -35.4 |
| BTW | mexc | gate | 0.0 | spread_decayed | -37.7 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -39.4 |

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| BTW | gate | mexc | 136.7% | 408.2% |
| AT | mexc | gate | 41.4% | 76.0% |
| EVAA | gate | mexc | 40.0% | 94.1% |
| ETH | dydx | gate | 35.2% | 22.6% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
