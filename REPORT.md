# Funding radar: live paper ledger

Updated **2026-11-30 07:00 UTC**, run 1277, version `radar-1.0.0`. State from: cache. Quotes this hour: 2384.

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

- days: 53.46
- run_coverage: 0.9945
- closed_positions: 300
- open_positions: 5
- utilisation: 0.2527
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -3.1809
- book_excess_pct: -3.3661
- ann_excess_deployed_pct: -91.403
- ann_excess_deployed_costs_x1.5_pct: -162.453
- ann_excess_deployed_costs_x2_pct: -233.502
- best_coin: INIT
- book_excess_without_best_coin_pct: -3.7918
- max_dd_pct: 3.2287
- t_excess_daily: -4.94

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| EVAA | mexc | gate | 2026-11-30 02:00 | 34.9% | 7.1 | 58.4 | 17.0 | **48.5** |
| SOXS | gate | mexc | 2026-11-30 02:00 | 28.6% | 4.4 | -5.0 | 17.0 | **-17.6** |
| BTW | mexc | gate | 2026-11-30 03:00 | 28.2% | 2.4 | -6.5 | 17.0 | **-21.2** |
| SOXL | mexc | gate | 2026-11-30 04:00 | 25.3% | 1.2 | 2.6 | 17.0 | **-13.2** |
| WLFI | mexc | gate | 2026-11-30 06:00 | 25.9% | 1.3 | 21.6 | 17.0 | **5.8** |

## Closed positions (300)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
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
| SNXX | mexc | gate | 0.8 | spread_reversed | -31.2 |
| SOXS | gate | mexc | 0.9 | spread_reversed | -6.9 |
| EVAA | mexc | gate | 1.3 | rebalance | 49.4 |
| SOXS | gate | mexc | 0.0 | spread_decayed | -41.0 |

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| EVAA | mexc | gate | 44.2% | 170.9% |
| SOXS | gate | mexc | 30.9% | 60.2% |
| BTW | mexc | gate | 30.5% | 38.1% |
| WLFI | mexc | gate | 26.7% | 83.1% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
