# Funding radar: live paper ledger

Updated **2026-12-01 01:00 UTC**, run 1295, version `radar-1.0.0`. State from: cache. Quotes this hour: 2384.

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

- days: 54.21
- run_coverage: 0.9946
- closed_positions: 304
- open_positions: 5
- utilisation: 0.2566
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -3.3292
- book_excess_pct: -3.5187
- ann_excess_deployed_pct: -92.786
- ann_excess_deployed_costs_x1.5_pct: -162.679
- ann_excess_deployed_costs_x2_pct: -232.572
- best_coin: INIT
- book_excess_without_best_coin_pct: -3.9445
- max_dd_pct: 3.4014
- t_excess_daily: -4.92

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| SOXS | gate | mexc | 2026-11-30 02:00 | 28.6% | 6.3 | -10.7 | 17.0 | **-21.5** |
| BTW | mexc | gate | 2026-11-30 03:00 | 28.2% | 11.5 | -31.4 | 17.0 | **-36.9** |
| FIGHT | mexc | gate | 2026-11-30 13:00 | 76.2% | 27.9 | 91.0 | 17.0 | **101.9** |
| WLFI | mexc | gate | 2026-11-30 18:00 | 29.9% | 10.4 | -31.2 | 17.0 | **-37.8** |
| EVAA | mexc | gate | 2026-11-30 19:00 | 39.1% | 24.8 | -23.2 | 17.0 | **-15.4** |

## Closed positions (304)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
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
| BULLA | mexc | gate | 0.6 | spread_reversed | 33.4 |
| EVAA | mexc | gate | 0.1 | spread_reversed | -29.2 |
| INIT | gate | mexc | 0.7 | rebalance | -55.7 |
| EVAA | mexc | gate | 0.1 | rebalance | -22.7 |
| EVAA | mexc | gate | 1.9 | rebalance | -38.5 |
| BULLA | mexc | gate | 0.1 | rebalance | -70.3 |
| SOXL | mexc | gate | 1.3 | spread_reversed | -61.0 |

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| FIGHT | mexc | gate | 111.6% | 284.9% |
| EVAA | mexc | gate | 70.6% | 254.8% |
| WLFI | mexc | hyperliquid | 49.5% | 60.7% |
| BTW | mexc | gate | 34.0% | 113.7% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
