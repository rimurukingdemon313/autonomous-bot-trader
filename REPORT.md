# Funding radar: live paper ledger

Updated **2026-12-16 13:00 UTC**, run 1667, version `radar-1.0.0`. State from: cache. Quotes this hour: 2390.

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

- days: 69.71
- run_coverage: 0.9958
- closed_positions: 464
- open_positions: 4
- utilisation: 0.2653
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -4.5841
- book_excess_pct: -4.8135
- ann_excess_deployed_pct: -95.334
- ann_excess_deployed_costs_x1.5_pct: -175.081
- ann_excess_deployed_costs_x2_pct: -254.828
- best_coin: INIT
- book_excess_without_best_coin_pct: -5.2393
- max_dd_pct: 4.7451
- t_excess_daily: -5.14

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| BTW | gate | mexc | 2026-12-13 03:00 | 255.2% | 504.1 | 74.2 | 17.0 | **561.3** |
| FRAX | mexc | gate | 2026-12-16 08:00 | 78.1% | 5.3 | 7.1 | 17.0 | **-4.6** |
| POWER | mexc | gate | 2026-12-16 11:00 | 33.7% | 3.4 | 42.8 | 17.0 | **29.2** |
| LIT | mexc | hyperliquid | 2026-12-16 12:00 | 33.1% | 0.4 | -8.8 | 16.5 | **-24.9** |

## Closed positions (464)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
| EDEN | mexc | gate | 0.0 | spread_decayed | -40.3 |
| STRK | hyperliquid | gate | 1.0 | spread_reversed | -16.5 |
| EDEN | mexc | gate | 0.0 | spread_reversed | -22.1 |
| EDEN | mexc | gate | 0.0 | spread_reversed | 3.0 |
| FRAX | mexc | gate | 0.0 | spread_reversed | -60.7 |
| EDEN | mexc | gate | 0.0 | spread_reversed | -72.2 |
| EDEN | mexc | gate | 0.0 | spread_reversed | -7.6 |
| EDEN | mexc | gate | 0.0 | spread_reversed | -38.3 |
| EDEN | mexc | gate | 0.2 | spread_reversed | -7.4 |
| EDEN | mexc | gate | 0.1 | spread_reversed | 42.2 |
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

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| BTW | gate | mexc | 503.2% | 227.1% |
| FRAX | mexc | gate | 84.6% | 53.3% |
| POWER | mexc | gate | 35.8% | 122.7% |
| LIT | mexc | hyperliquid | 33.8% | 46.3% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
