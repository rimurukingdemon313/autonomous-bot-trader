# Funding radar: live paper ledger

Updated **2026-12-03 05:00 UTC**, run 1347, version `radar-1.0.0`. State from: cache. Quotes this hour: 2398.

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

- days: 56.37
- run_coverage: 0.9948
- closed_positions: 344
- open_positions: 5
- utilisation: 0.2648
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -3.8446
- book_excess_pct: -4.0456
- ann_excess_deployed_pct: -99.382
- ann_excess_deployed_costs_x1.5_pct: -173.189
- ann_excess_deployed_costs_x2_pct: -246.995
- best_coin: INIT
- book_excess_without_best_coin_pct: -4.4714
- max_dd_pct: 3.909
- t_excess_daily: -5.349

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| FIGHT | mexc | gate | 2026-12-01 23:00 | 148.2% | 58.0 | -39.8 | 17.0 | **1.2** |
| WLFI | mexc | hyperliquid | 2026-12-02 11:00 | 62.2% | 18.5 | 10.5 | 16.5 | **12.6** |
| TRUMP | gate | hyperliquid | 2026-12-03 02:00 | 31.0% | 1.2 | 18.8 | 19.5 | **0.5** |
| RIVER | gate | mexc | 2026-12-03 03:00 | 80.3% | 4.4 | -13.1 | 17.0 | **-25.7** |
| MEME | hyperliquid | mexc | 2026-12-03 05:00 | 778.6% | 0.0 | 0.0 | 16.5 | **-16.5** |

## Closed positions (344)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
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
| TRUMP | gate | hyperliquid | 0.0 | spread_decayed | -42.1 |
| TRUMP | gate | hyperliquid | 0.0 | spread_decayed | -41.0 |
| TRUMP | gate | hyperliquid | 0.0 | spread_decayed | -29.8 |
| EUL | mexc | gate | 0.2 | spread_reversed | 4.4 |
| FIGHT | mexc | gate | 0.5 | rebalance | 40.2 |
| WLFI | mexc | gate | 0.4 | spread_reversed | -28.2 |
| EUL | mexc | gate | 0.0 | spread_reversed | -64.6 |
| EVAA | mexc | gate | 0.5 | rebalance | -88.6 |

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| MEME | hyperliquid | mexc | 778.6% | 960.1% |
| FIGHT | mexc | gate | 167.9% | 182.2% |
| RIVER | gate | mexc | 85.0% | 149.8% |
| TRUMP | gate | hyperliquid | 30.2% | 36.5% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
