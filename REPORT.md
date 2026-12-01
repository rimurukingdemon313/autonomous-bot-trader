# Funding radar: live paper ledger

Updated **2026-12-01 19:00 UTC**, run 1313, version `radar-1.0.0`. State from: cache. Quotes this hour: 2387.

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

- days: 54.96
- run_coverage: 0.9947
- closed_positions: 318
- open_positions: 6
- utilisation: 0.2596
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -3.568
- book_excess_pct: -3.771
- ann_excess_deployed_pct: -96.986
- ann_excess_deployed_costs_x1.5_pct: -168.493
- ann_excess_deployed_costs_x2_pct: -239.999
- best_coin: INIT
- book_excess_without_best_coin_pct: -4.1967
- max_dd_pct: 3.5986
- t_excess_daily: -5.222

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| BTW | mexc | gate | 2026-12-01 07:00 | 37.9% | 9.7 | -19.1 | 17.0 | **-26.4** |
| EVAA | mexc | gate | 2026-12-01 15:00 | 90.5% | 13.7 | -23.2 | 17.0 | **-26.5** |
| EUL | mexc | gate | 2026-12-01 16:00 | 95.0% | 12.7 | 12.2 | 17.0 | **7.8** |
| WLFI | mexc | gate | 2026-12-01 17:00 | 84.2% | 1.0 | 6.9 | 17.0 | **-9.1** |
| FIGHT | mexc | gate | 2026-12-01 19:00 | 141.8% | 0.0 | 0.0 | 17.0 | **-17.0** |
| TRUMP | gate | hyperliquid | 2026-12-01 19:00 | 28.8% | 0.0 | 0.0 | 19.5 | **-19.5** |

## Closed positions (318)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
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

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| FIGHT | mexc | gate | 141.8% | 25.3% |
| EUL | mexc | gate | 113.4% | 956.6% |
| EVAA | mexc | gate | 106.0% | 439.4% |
| WLFI | mexc | gate | 85.2% | 46.8% |
| BTW | mexc | gate | 47.5% | 17.3% |
| TRUMP | gate | hyperliquid | 28.8% | 25.7% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
