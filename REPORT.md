# Funding radar: live paper ledger

Updated **2026-12-25 08:00 UTC**, run 1878, version `radar-1.0.0`. State from: cache. Quotes this hour: 2330.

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

- days: 78.5
- run_coverage: 0.9963
- closed_positions: 516
- open_positions: 3
- utilisation: 0.2611
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -3.7388
- book_excess_pct: -3.9827
- ann_excess_deployed_pct: -71.143
- ann_excess_deployed_costs_x1.5_pct: -150.959
- ann_excess_deployed_costs_x2_pct: -230.775
- best_coin: INIT
- book_excess_without_best_coin_pct: -4.9692
- max_dd_pct: 4.7451
- t_excess_daily: -3.291

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| BTC | dydx | gate | 2026-12-23 00:00 | 27.0% | 25.9 | 1.3 | 20.0 | **7.2** |
| WLD | mexc | gate | 2026-12-25 03:00 | 25.7% | 1.4 | -3.8 | 17.0 | **-19.4** |
| BTW | gate | mexc | 2026-12-25 08:00 | 1400.2% | 0.0 | 0.0 | 17.0 | **-17.0** |

## Closed positions (516)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
| DIA | mexc | gate | 0.2 | spread_reversed | -30.5 |
| DIA | mexc | gate | 0.1 | spread_reversed | -30.8 |
| DIA | mexc | gate | 0.3 | spread_reversed | 123.0 |
| DIA | mexc | gate | 0.0 | spread_reversed | -68.4 |
| INIT | gate | hyperliquid | 0.0 | spread_reversed | 63.3 |
| BTW | gate | mexc | 0.5 | spread_reversed | 222.6 |
| INIT | mexc | hyperliquid | 0.7 | rebalance | 1127.0 |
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

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| BTW | gate | mexc | 1400.2% | 78.3% |
| WLD | mexc | gate | 26.7% | 26.6% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
