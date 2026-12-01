# Funding radar: live paper ledger

Updated **2026-12-01 08:00 UTC**, run 1302, version `radar-1.0.0`. State from: cache. Quotes this hour: 2384.

**PAPER ONLY.** No order is ever sent. Every number is computed from public live quotes. Positions are short the perpetual on the venue paying more funding and long it on the other, on the same coin. Costs are each venue's taker fee plus 5 bp per fill.

| Venue | Status |
|---|---|
| hyperliquid | ok |
| gate | ok |
| mexc | ok |
| dydx | ok |

## Forward test RADAR-1

**WAIT**: the single look is on 2026-12-06 20:00 UTC

## Performance (paper; capital = 2N per slot x 10 slots; excess = net P&L minus cash on 2N while open)

- days: 54.5
- run_coverage: 0.9947
- closed_positions: 311
- open_positions: 4
- utilisation: 0.2578
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -3.4803
- book_excess_pct: -3.6628
- ann_excess_deployed_pct: -95.607
- ann_excess_deployed_costs_x1.5_pct: -166.116
- ann_excess_deployed_costs_x2_pct: -236.626
- best_coin: INIT
- book_excess_without_best_coin_pct: -4.0885
- max_dd_pct: 3.4803
- t_excess_daily: -5.182

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| EVAA | mexc | gate | 2026-12-01 04:00 | 78.2% | 7.7 | -65.1 | 17.0 | **-74.5** |
| WLFI | mexc | gate | 2026-12-01 06:00 | 40.7% | 1.6 | 22.1 | 17.0 | **6.7** |
| FIGHT | mexc | gate | 2026-12-01 07:00 | 126.9% | 1.6 | 2.6 | 17.0 | **-12.8** |
| BTW | mexc | gate | 2026-12-01 07:00 | 37.9% | 2.2 | -91.3 | 17.0 | **-106.1** |

## Closed positions (311)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
| RIVER | gate | mexc | 0.1 | spread_reversed | -11.4 |
| SOXS | gate | mexc | 1.2 | spread_decayed | -46.1 |
| FIGHT | mexc | gate | 0.8 | rebalance | 11.8 |
| WLFI | mexc | hyperliquid | 0.0 | spread_reversed | -52.3 |
| BTW | mexc | gate | 1.1 | rebalance | -53.7 |
| EVAA | mexc | gate | 0.4 | rebalance | -3.3 |
| WLFI | mexc | gate | 0.4 | spread_reversed | 29.8 |
| SOXL | mexc | gate | 0.7 | spread_decayed | -30.2 |
| WLFI | mexc | gate | 0.5 | spread_reversed | -25.6 |
| EVAA | mexc | gate | 0.6 | spread_reversed | -147.7 |
| FIGHT | mexc | gate | 0.1 | rebalance | -81.3 |
| WLFI | mexc | hyperliquid | 0.0 | spread_reversed | -56.7 |
| WLFI | mexc | hyperliquid | 0.2 | spread_reversed | -36.3 |
| BTW | mexc | gate | 0.9 | rebalance | -69.3 |
| EVAA | mexc | gate | 0.0 | spread_reversed | -62.9 |
| EVAA | mexc | gate | 0.1 | rebalance | 44.8 |
| SOXL | mexc | gate | 0.2 | spread_reversed | -46.3 |
| EVAA | mexc | gate | 0.1 | rebalance | -17.6 |
| WLFI | gate | hyperliquid | 0.1 | spread_reversed | -22.1 |
| EVAA | mexc | gate | 0.0 | spread_reversed | -91.4 |
| EVAA | mexc | gate | 0.1 | rebalance | -27.1 |
| WLFI | gate | hyperliquid | 0.2 | spread_reversed | -29.7 |
| WLFI | gate | mexc | 0.2 | spread_reversed | -37.7 |
| EVAA | mexc | gate | 0.5 | rebalance | -43.1 |
| SOXS | gate | mexc | 1.5 | spread_decayed | -18.8 |
| EVAA | mexc | gate | 0.4 | rebalance | -27.9 |
| WLFI | gate | mexc | 0.1 | spread_reversed | -53.7 |
| WLFI | gate | mexc | 0.1 | spread_reversed | 2.1 |
| WLFI | mexc | hyperliquid | 0.0 | spread_decayed | -2.5 |
| EVAA | mexc | gate | 0.2 | rebalance | -51.3 |

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| FIGHT | mexc | gate | 128.8% | 136.9% |
| EVAA | mexc | gate | 85.7% | 133.8% |
| WLFI | mexc | gate | 74.3% | 148.2% |
| BTW | mexc | gate | 41.8% | 314.4% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
