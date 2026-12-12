# Funding radar: live paper ledger

Updated **2026-12-12 10:00 UTC**, run 1568, version `radar-1.0.0`. State from: cache. Quotes this hour: 2387.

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

- days: 65.58
- run_coverage: 0.9956
- closed_positions: 437
- open_positions: 5
- utilisation: 0.2633
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -4.6924
- book_excess_pct: -4.9175
- ann_excess_deployed_pct: -104.355
- ann_excess_deployed_costs_x1.5_pct: -185.037
- ann_excess_deployed_costs_x2_pct: -265.718
- best_coin: INIT
- book_excess_without_best_coin_pct: -5.3433
- max_dd_pct: 4.7451
- t_excess_daily: -5.398

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| POWER | mexc | gate | 2026-12-11 11:00 | 89.2% | 7.7 | 24.3 | 17.0 | **15.0** |
| AT | mexc | gate | 2026-12-11 14:00 | 38.9% | 11.4 | 23.2 | 17.0 | **17.5** |
| EVAA | gate | mexc | 2026-12-12 08:00 | 28.3% | 0.7 | 5.5 | 17.0 | **-10.8** |
| BTW | gate | mexc | 2026-12-12 09:00 | 83.3% | 18.3 | 22.0 | 17.0 | **23.3** |
| RIVER | gate | mexc | 2026-12-12 09:00 | 47.7% | 1.2 | 17.0 | 17.0 | **1.2** |

## Closed positions (437)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
| EVAA | gate | mexc | 0.0 | spread_decayed | -35.2 |
| RIVER | gate | mexc | 0.1 | spread_reversed | -35.2 |
| BTW | gate | mexc | 0.8 | spread_reversed | -55.5 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -67.1 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -40.5 |
| ETH | dydx | mexc | 0.0 | spread_decayed | -35.7 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -42.5 |
| ETH | dydx | gate | 0.0 | spread_decayed | -37.1 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -1.8 |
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

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| BTW | gate | mexc | 96.6% | 983.7% |
| AT | mexc | gate | 51.6% | 104.1% |
| RIVER | gate | mexc | 50.1% | 122.4% |
| EVAA | gate | mexc | 25.6% | 20.9% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
