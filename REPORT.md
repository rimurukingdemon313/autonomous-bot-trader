# Funding radar: live paper ledger

Updated **2026-12-02 10:00 UTC**, run 1328, version `radar-1.0.0`. State from: cache. Quotes this hour: 2394.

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

- days: 55.58
- run_coverage: 0.9948
- closed_positions: 329
- open_positions: 4
- utilisation: 0.2617
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -3.7486
- book_excess_pct: -3.9376
- ann_excess_deployed_pct: -99.233
- ann_excess_deployed_costs_x1.5_pct: -171.448
- ann_excess_deployed_costs_x2_pct: -243.662
- best_coin: INIT
- book_excess_without_best_coin_pct: -4.3634
- max_dd_pct: 3.7486
- t_excess_daily: -5.338

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| EVAA | mexc | gate | 2026-12-01 15:00 | 90.5% | 71.0 | -116.6 | 17.0 | **-62.6** |
| WLFI | mexc | gate | 2026-12-01 17:00 | 84.2% | 21.2 | 7.2 | 17.0 | **11.4** |
| FIGHT | mexc | gate | 2026-12-01 23:00 | 148.2% | 24.4 | -89.1 | 17.0 | **-81.7** |
| TRUMP | gate | hyperliquid | 2026-12-02 03:00 | 28.9% | 5.3 | 9.5 | 19.5 | **-4.7** |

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
| FIGHT | mexc | gate | 178.5% | 185.9% |
| EVAA | mexc | gate | 167.4% | 581.9% |
| TRUMP | gate | hyperliquid | 32.7% | 29.0% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
