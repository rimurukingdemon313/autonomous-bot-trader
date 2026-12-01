# Funding radar: live paper ledger

Updated **2026-12-01 21:00 UTC**, run 1315, version `radar-1.0.0`. State from: cache. Quotes this hour: 2387.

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

- days: 55.04
- run_coverage: 0.9947
- closed_positions: 321
- open_positions: 5
- utilisation: 0.2599
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -3.5723
- book_excess_pct: -3.7672
- ann_excess_deployed_pct: -96.577
- ann_excess_deployed_costs_x1.5_pct: -168.353
- ann_excess_deployed_costs_x2_pct: -240.129
- best_coin: INIT
- book_excess_without_best_coin_pct: -4.1929
- max_dd_pct: 3.5986
- t_excess_daily: -5.222

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| BTW | mexc | gate | 2026-12-01 07:00 | 37.9% | 9.8 | 3.0 | 17.0 | **-4.2** |
| EVAA | mexc | gate | 2026-12-01 15:00 | 90.5% | 23.0 | 10.9 | 17.0 | **16.9** |
| WLFI | mexc | gate | 2026-12-01 17:00 | 84.2% | 2.4 | 20.1 | 17.0 | **5.5** |
| FIGHT | mexc | gate | 2026-12-01 19:00 | 141.8% | 1.0 | -15.5 | 17.0 | **-31.5** |
| TRUMP | gate | hyperliquid | 2026-12-01 21:00 | 28.7% | 0.0 | 0.0 | 19.5 | **-19.5** |

## Closed positions (321)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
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
| WLFI | mexc | hyperliquid | 0.2 | spread_reversed | -36.3 |
| BTW | mexc | gate | 0.9 | rebalance | -69.3 |
| EVAA | mexc | gate | 0.0 | spread_reversed | -62.9 |
| EVAA | mexc | gate | 0.1 | rebalance | 44.8 |
| SOXL | mexc | gate | 0.2 | spread_reversed | -46.3 |
| EVAA | mexc | gate | 0.1 | rebalance | -17.6 |
| WLFI | gate | hyperliquid | 0.1 | spread_reversed | -22.1 |
| EVAA | mexc | gate | 0.0 | spread_reversed | -91.4 |

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| FIGHT | mexc | gate | 143.9% | 155.0% |
| EVAA | mexc | gate | 113.6% | 375.7% |
| WLFI | mexc | gate | 86.8% | 99.1% |
| TRUMP | gate | hyperliquid | 28.7% | 89.9% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
