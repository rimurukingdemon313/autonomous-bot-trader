# Funding radar: live paper ledger

Updated **2026-12-02 09:00 UTC**, run 1327, version `radar-1.0.0`. State from: cache. Quotes this hour: 2394.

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

- days: 55.54
- run_coverage: 0.9948
- closed_positions: 329
- open_positions: 4
- utilisation: 0.2616
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -3.7003
- book_excess_pct: -3.8891
- ann_excess_deployed_pct: -98.124
- ann_excess_deployed_costs_x1.5_pct: -170.421
- ann_excess_deployed_costs_x2_pct: -242.719
- best_coin: INIT
- book_excess_without_best_coin_pct: -4.3149
- max_dd_pct: 3.716
- t_excess_daily: -5.28

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| EVAA | mexc | gate | 2026-12-01 15:00 | 90.5% | 64.7 | -13.2 | 17.0 | **34.5** |
| WLFI | mexc | gate | 2026-12-01 17:00 | 84.2% | 20.6 | -19.2 | 17.0 | **-15.6** |
| FIGHT | mexc | gate | 2026-12-01 23:00 | 148.2% | 22.2 | -65.7 | 17.0 | **-60.5** |
| TRUMP | gate | hyperliquid | 2026-12-02 03:00 | 28.9% | 4.9 | 15.2 | 19.5 | **0.6** |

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
| FIGHT | mexc | gate | 176.3% | 194.8% |
| EVAA | mexc | gate | 159.4% | 512.4% |
| WLFI | mexc | gate | 105.0% | 113.2% |
| TRUMP | gate | hyperliquid | 32.2% | 43.6% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
