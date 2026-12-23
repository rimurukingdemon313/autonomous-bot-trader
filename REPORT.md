# Funding radar: live paper ledger

Updated **2026-12-23 02:00 UTC**, run 1824, version `radar-1.0.0`. State from: cache. Quotes this hour: 2336.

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

- days: 76.25
- run_coverage: 0.9962
- closed_positions: 509
- open_positions: 3
- utilisation: 0.2638
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -4.1485
- book_excess_pct: -4.3881
- ann_excess_deployed_pct: -79.867
- ann_excess_deployed_costs_x1.5_pct: -160.086
- ann_excess_deployed_costs_x2_pct: -240.306
- best_coin: INIT
- book_excess_without_best_coin_pct: -5.0393
- max_dd_pct: 4.7451
- t_excess_daily: -3.945

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| INIT | mexc | hyperliquid | 2026-12-22 15:00 | 294.3% | 415.3 | 137.0 | 16.5 | **535.7** |
| BTW | gate | mexc | 2026-12-23 00:00 | 1066.3% | 4.0 | 49.6 | 17.0 | **36.6** |
| BTC | dydx | gate | 2026-12-23 00:00 | 27.0% | 2.0 | 3.1 | 20.0 | **-14.8** |

## Closed positions (509)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
| BTW | gate | mexc | 0.0 | spread_decayed | -78.0 |
| BTW | gate | mexc | 0.0 | spread_decayed | 16.1 |
| BTW | gate | mexc | 0.0 | spread_decayed | -39.2 |
| BTW | gate | mexc | 0.0 | spread_decayed | -2.9 |
| HOME | mexc | gate | 0.3 | spread_reversed | -69.9 |
| INIT | gate | hyperliquid | 0.3 | spread_reversed | 200.5 |
| BTW | gate | mexc | 0.1 | spread_decayed | 0.2 |
| BTW | gate | mexc | 0.1 | spread_reversed | -55.0 |
| SKYAI | mexc | gate | 0.2 | rebalance | -20.3 |
| INIT | gate | hyperliquid | 0.1 | rebalance | -185.8 |
| HOME | mexc | gate | 0.1 | spread_reversed | -4.2 |
| INIT | mexc | hyperliquid | 0.3 | rebalance | -169.3 |
| HOME | mexc | gate | 0.3 | spread_reversed | 3.5 |
| SKYAI | mexc | gate | 0.2 | spread_reversed | -12.3 |
| INIT | gate | hyperliquid | 0.1 | rebalance | 81.4 |
| BTW | gate | mexc | 0.0 | spread_reversed | -63.5 |
| INIT | gate | hyperliquid | 0.8 | rebalance | 203.3 |
| BTW | gate | mexc | 0.4 | rebalance | 369.0 |
| SKYAI | mexc | gate | 0.5 | rebalance | -38.9 |
| BTW | gate | mexc | 0.2 | spread_reversed | 41.6 |
| BTW | gate | mexc | 0.0 | spread_reversed | -78.1 |
| INIT | gate | mexc | 0.8 | rebalance | 70.1 |
| BTW | gate | mexc | 0.4 | rebalance | 471.5 |
| MMT | mexc | gate | 0.0 | spread_reversed | -21.7 |
| O | mexc | gate | 0.0 | spread_reversed | -33.7 |
| O | mexc | gate | 0.0 | spread_reversed | -23.3 |
| INIT | mexc | hyperliquid | 0.0 | spread_reversed | -159.7 |
| INIT | gate | hyperliquid | 0.1 | spread_reversed | -57.6 |
| LISTA | gate | mexc | 0.3 | spread_reversed | -44.2 |
| O | mexc | gate | 0.0 | spread_reversed | -42.9 |

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| INIT | gate | hyperliquid | 1690.9% | 1663.8% |
| BTW | gate | mexc | 1058.3% | 431.0% |
| BTC | dydx | gate | 29.0% | 51.5% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
