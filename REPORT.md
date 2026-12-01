# Funding radar: live paper ledger

Updated **2026-12-01 07:00 UTC**, run 1301, version `radar-1.0.0`. State from: cache. Quotes this hour: 2384.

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

- days: 54.46
- run_coverage: 0.9946
- closed_positions: 309
- open_positions: 6
- utilisation: 0.2576
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -3.4043
- book_excess_pct: -3.6035
- ann_excess_deployed_pct: -94.23
- ann_excess_deployed_costs_x1.5_pct: -164.865
- ann_excess_deployed_costs_x2_pct: -235.501
- best_coin: INIT
- book_excess_without_best_coin_pct: -4.0293
- max_dd_pct: 3.4043
- t_excess_daily: -5.08

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| SOXS | gate | mexc | 2026-11-30 02:00 | 28.6% | 6.3 | -14.6 | 17.0 | **-25.4** |
| EVAA | mexc | gate | 2026-12-01 04:00 | 78.2% | 6.0 | -5.9 | 17.0 | **-16.9** |
| RIVER | gate | mexc | 2026-12-01 06:00 | 80.3% | 1.5 | -6.1 | 17.0 | **-21.6** |
| WLFI | mexc | gate | 2026-12-01 06:00 | 40.7% | 0.5 | 22.1 | 17.0 | **5.6** |
| FIGHT | mexc | gate | 2026-12-01 07:00 | 126.9% | 0.0 | 0.0 | 17.0 | **-17.0** |
| BTW | mexc | gate | 2026-12-01 07:00 | 37.9% | 0.0 | 0.0 | 17.0 | **-17.0** |

## Closed positions (309)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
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
| BULLA | mexc | gate | 0.6 | spread_reversed | 33.4 |
| EVAA | mexc | gate | 0.1 | spread_reversed | -29.2 |

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| FIGHT | mexc | gate | 126.9% | 141.3% |
| EVAA | mexc | gate | 85.3% | 152.0% |
| RIVER | gate | mexc | 81.2% | 64.8% |
| WLFI | mexc | gate | 55.0% | 58.8% |
| BTW | mexc | gate | 37.9% | 66.2% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
