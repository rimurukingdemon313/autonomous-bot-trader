# Funding radar: live paper ledger

Updated **2026-12-03 14:00 UTC**, run 1356, version `radar-1.0.0`. State from: cache. Quotes this hour: 2389.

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

- days: 56.75
- run_coverage: 0.9949
- closed_positions: 352
- open_positions: 5
- utilisation: 0.2655
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -4.0056
- book_excess_pct: -4.2073
- ann_excess_deployed_pct: -102.406
- ann_excess_deployed_costs_x1.5_pct: -177.184
- ann_excess_deployed_costs_x2_pct: -251.963
- best_coin: INIT
- book_excess_without_best_coin_pct: -4.6331
- max_dd_pct: 4.0056
- t_excess_daily: -5.559

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| BTW | mexc | gate | 2026-12-03 10:00 | 32.6% | 3.7 | -25.5 | 17.0 | **-38.8** |
| PEPE | gate | mexc | 2026-12-03 11:00 | 25.8% | 1.8 | -8.6 | 17.0 | **-23.8** |
| EVAA | mexc | gate | 2026-12-03 13:00 | 182.8% | 1.1 | -10.8 | 17.0 | **-26.7** |
| MEME | gate | mexc | 2026-12-03 13:00 | 103.7% | 2.0 | 16.5 | 17.0 | **1.5** |
| FIGHT | mexc | gate | 2026-12-03 14:00 | 158.3% | 0.0 | 0.0 | 17.0 | **-17.0** |

## Closed positions (352)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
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
| FIGHT | mexc | gate | 0.2 | rebalance | -24.7 |

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| EVAA | mexc | gate | 182.7% | 54.9% |
| FIGHT | mexc | gate | 158.3% | 107.3% |
| MEME | gate | mexc | 106.0% | 153.5% |
| BTW | mexc | gate | 35.7% | 73.3% |
| PEPE | gate | mexc | 28.1% | 52.8% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
