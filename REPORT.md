# Funding radar: live paper ledger

Updated **2026-12-02 07:00 UTC**, run 1325, version `radar-1.0.0`. State from: cache. Quotes this hour: 2387.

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

- days: 55.46
- run_coverage: 0.9947
- closed_positions: 329
- open_positions: 4
- utilisation: 0.2614
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -3.6699
- book_excess_pct: -3.8584
- ann_excess_deployed_pct: -97.574
- ann_excess_deployed_costs_x1.5_pct: -170.038
- ann_excess_deployed_costs_x2_pct: -242.503
- best_coin: INIT
- book_excess_without_best_coin_pct: -4.2842
- max_dd_pct: 3.716
- t_excess_daily: -5.231

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| EVAA | mexc | gate | 2026-12-01 15:00 | 90.5% | 54.8 | 28.9 | 17.0 | **66.7** |
| WLFI | mexc | gate | 2026-12-01 17:00 | 84.2% | 17.7 | 6.9 | 17.0 | **7.6** |
| FIGHT | mexc | gate | 2026-12-01 23:00 | 148.2% | 18.1 | -43.4 | 17.0 | **-42.4** |
| TRUMP | gate | hyperliquid | 2026-12-02 03:00 | 28.9% | 4.1 | 3.2 | 19.5 | **-12.2** |

## Closed positions (329)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
| TRUMP | gate | hyperliquid | 0.0 | spread_decayed | -58.4 |
| TRUMP | gate | hyperliquid | 0.0 | spread_decayed | -30.4 |
| BTW | mexc | gate | 0.8 | spread_reversed | -23.5 |
| TRUMP | gate | hyperliquid | 0.0 | spread_decayed | -40.8 |
| EUL | mexc | gate | 0.1 | spread_reversed | -1.5 |
| TRUMP | gate | hyperliquid | 0.0 | spread_decayed | -26.5 |
| FIGHT | mexc | gate | 0.2 | rebalance | -24.7 |
| TRUMP | gate | hyperliquid | 0.0 | spread_decayed | -42.1 |
| TRUMP | gate | hyperliquid | 0.0 | spread_decayed | -41.0 |
| TRUMP | gate | hyperliquid | 0.0 | spread_decayed | -29.8 |
| EUL | mexc | gate | 0.2 | spread_reversed | 4.4 |
| FIGHT | mexc | gate | 0.5 | rebalance | 40.2 |
| WLFI | mexc | gate | 0.4 | spread_reversed | -28.2 |
| EUL | mexc | gate | 0.0 | spread_reversed | -64.6 |
| EVAA | mexc | gate | 0.5 | rebalance | -88.6 |
| EUL | mexc | gate | 0.0 | spread_reversed | -56.1 |
| TRUMP | gate | hyperliquid | 0.0 | spread_reversed | -35.5 |
| EUL | mexc | gate | 0.0 | spread_reversed | -38.6 |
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

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| FIGHT | mexc | gate | 170.7% | 179.4% |
| EVAA | mexc | gate | 144.8% | 152.8% |
| WLFI | mexc | gate | 106.7% | 96.5% |
| TRUMP | gate | hyperliquid | 32.1% | 94.2% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
