# Funding radar: live paper ledger

Updated **2026-12-13 18:00 UTC**, run 1600, version `radar-1.0.0`. State from: cache. Quotes this hour: 2387.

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

- days: 66.92
- run_coverage: 0.9956
- closed_positions: 446
- open_positions: 3
- utilisation: 0.2656
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -4.664
- book_excess_pct: -4.8775
- ann_excess_deployed_pct: -100.511
- ann_excess_deployed_costs_x1.5_pct: -180.084
- ann_excess_deployed_costs_x2_pct: -259.658
- best_coin: INIT
- book_excess_without_best_coin_pct: -5.3033
- max_dd_pct: 4.7451
- t_excess_daily: -5.374

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| EVAA | gate | mexc | 2026-12-12 20:00 | 31.2% | 20.5 | -9.9 | 17.0 | **-6.4** |
| BTW | gate | mexc | 2026-12-13 03:00 | 255.2% | 132.1 | 36.0 | 17.0 | **151.2** |
| POWER | mexc | gate | 2026-12-13 16:00 | 92.0% | 1.4 | -7.1 | 17.0 | **-22.7** |

## Closed positions (446)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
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
| EVAA | gate | mexc | 0.0 | spread_decayed | -25.0 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -52.0 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -27.7 |
| STRK | hyperliquid | gate | 0.0 | spread_reversed | -38.8 |
| EDEN | mexc | gate | 1.3 | rebalance | -9.5 |
| ETH | dydx | gate | 1.6 | spread_reversed | -13.1 |
| POWER | mexc | gate | 0.0 | rebalance | -58.2 |
| POWER | mexc | gate | 0.5 | rebalance | -17.4 |

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| BTW | gate | mexc | 402.0% | 723.2% |
| POWER | mexc | gate | 91.3% | 50.4% |
| EVAA | gate | mexc | 31.0% | 44.6% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
