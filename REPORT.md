# Funding radar: live paper ledger

Updated **2026-12-15 15:00 UTC**, run 1645, version `radar-1.0.0`. State from: cache. Quotes this hour: 2390.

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

- days: 68.79
- run_coverage: 0.9958
- closed_positions: 454
- open_positions: 3
- utilisation: 0.2647
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -4.5512
- book_excess_pct: -4.7707
- ann_excess_deployed_pct: -95.939
- ann_excess_deployed_costs_x1.5_pct: -175.037
- ann_excess_deployed_costs_x2_pct: -254.136
- best_coin: INIT
- book_excess_without_best_coin_pct: -5.1964
- max_dd_pct: 4.7451
- t_excess_daily: -5.158

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| BTW | gate | mexc | 2026-12-13 03:00 | 255.2% | 423.2 | 43.2 | 17.0 | **449.5** |
| STRK | hyperliquid | gate | 2026-12-15 14:00 | 25.9% | 0.7 | -6.8 | 19.5 | **-25.6** |
| EDEN | mexc | gate | 2026-12-15 15:00 | 486.6% | 0.0 | 0.0 | 17.0 | **-17.0** |

## Closed positions (454)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
| EDEN | mexc | gate | 0.1 | spread_reversed | -71.8 |
| TRUMP | gate | hyperliquid | 0.0 | spread_decayed | -33.3 |
| EDEN | mexc | gate | 0.0 | rebalance | 159.1 |
| TRUMP | gate | hyperliquid | 0.2 | spread_reversed | -33.9 |
| EDEN | mexc | gate | 0.4 | spread_reversed | -27.7 |
| EWY | mexc | gate | 0.4 | spread_reversed | -14.2 |
| POWER | mexc | gate | 1.1 | spread_decayed | -32.3 |
| EVAA | gate | mexc | 1.2 | rebalance | -5.3 |
| POWER | mexc | gate | 0.4 | rebalance | -21.9 |
| RIVER | gate | mexc | 0.0 | spread_decayed | -44.8 |
| AT | mexc | gate | 1.8 | rebalance | -67.1 |
| POWER | mexc | gate | 1.7 | rebalance | 23.5 |
| BTW | gate | mexc | 0.5 | spread_reversed | 129.1 |
| RIVER | gate | mexc | 0.3 | spread_reversed | -57.2 |
| EVAA | gate | mexc | 0.5 | spread_reversed | -12.1 |
| RIVER | gate | mexc | 0.2 | spread_reversed | 2.7 |
| BTW | gate | mexc | 0.1 | spread_reversed | 28.8 |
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

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| BTW | gate | mexc | 596.1% | 403.0% |
| EDEN | mexc | gate | 486.6% | 201.9% |
| STRK | hyperliquid | gate | 26.3% | 39.5% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
