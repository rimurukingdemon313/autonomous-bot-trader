# Funding radar: live paper ledger

Updated **2026-12-03 15:00 UTC**, run 1357, version `radar-1.0.0`. State from: cache. Quotes this hour: 2392.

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

- days: 56.79
- run_coverage: 0.9949
- closed_positions: 353
- open_positions: 4
- utilisation: 0.2656
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -3.9828
- book_excess_pct: -4.1762
- ann_excess_deployed_pct: -101.508
- ann_excess_deployed_costs_x1.5_pct: -176.183
- ann_excess_deployed_costs_x2_pct: -250.858
- best_coin: INIT
- book_excess_without_best_coin_pct: -4.602
- max_dd_pct: 4.0056
- t_excess_daily: -5.545

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| BTW | mexc | gate | 2026-12-03 10:00 | 32.6% | 4.6 | -13.1 | 17.0 | **-25.4** |
| PEPE | gate | mexc | 2026-12-03 11:00 | 25.8% | 2.4 | 8.7 | 17.0 | **-5.9** |
| EVAA | mexc | gate | 2026-12-03 13:00 | 182.8% | 1.8 | 29.8 | 17.0 | **14.6** |
| FIGHT | mexc | gate | 2026-12-03 14:00 | 158.3% | 1.1 | -28.7 | 17.0 | **-44.6** |

## Closed positions (353)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
| MEME | gate | mexc | 0.1 | spread_reversed | 2.1 |
| RIVER | gate | mexc | 0.1 | spread_reversed | -42.2 |
| FIGHT | mexc | gate | 1.6 | rebalance | 42.3 |
| MEME | hyperliquid | mexc | 0.1 | spread_reversed | -62.4 |
| MEME | gate | mexc | 0.1 | spread_reversed | -47.8 |
| TRUMP | gate | hyperliquid | 0.2 | spread_reversed | -2.8 |
| MEME | hyperliquid | mexc | 0.1 | spread_reversed | -84.2 |
| RIVER | gate | mexc | 0.1 | spread_reversed | -44.4 |
| WLFI | mexc | hyperliquid | 0.8 | spread_reversed | -3.5 |
| MEME | gate | mexc | 0.1 | spread_reversed | -69.4 |
| EVAA | mexc | gate | 0.2 | spread_reversed | 42.4 |
| MEME | hyperliquid | gate | 0.2 | spread_reversed | 151.3 |
| TRUMP | gate | hyperliquid | 0.9 | spread_reversed | -24.2 |
| BTW | mexc | gate | 0.0 | spread_decayed | -60.3 |
| MEME | gate | mexc | 0.0 | spread_reversed | -113.1 |
| MEME | hyperliquid | gate | 0.1 | spread_reversed | -75.1 |
| EVAA | mexc | gate | 0.2 | spread_reversed | -11.7 |
| BTW | mexc | gate | 0.0 | spread_decayed | -46.0 |
| MEME | hyperliquid | mexc | 0.0 | spread_reversed | 10.1 |
| EVAA | mexc | gate | 0.2 | rebalance | 67.9 |
| BTW | mexc | gate | 0.0 | spread_decayed | -77.0 |
| BTW | mexc | gate | 0.0 | spread_decayed | -20.8 |
| EVAA | mexc | gate | 0.9 | rebalance | -57.2 |
| WLFI | mexc | gate | 0.8 | spread_reversed | -18.7 |
| TRUMP | gate | hyperliquid | 0.0 | spread_decayed | -58.4 |
| TRUMP | gate | hyperliquid | 0.0 | spread_decayed | -30.4 |
| BTW | mexc | gate | 0.8 | spread_reversed | -23.5 |
| TRUMP | gate | hyperliquid | 0.0 | spread_decayed | -40.8 |
| EUL | mexc | gate | 0.1 | spread_reversed | -1.5 |
| TRUMP | gate | hyperliquid | 0.0 | spread_decayed | -26.5 |

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| EVAA | mexc | gate | 182.2% | 60.5% |
| FIGHT | mexc | gate | 156.4% | 91.3% |
| BTW | mexc | gate | 36.6% | 99.0% |
| PEPE | gate | mexc | 28.8% | 52.2% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
