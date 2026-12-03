# Funding radar: live paper ledger

Updated **2026-12-03 13:00 UTC**, run 1355, version `radar-1.0.0`. State from: cache. Quotes this hour: 2389.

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

- days: 56.71
- run_coverage: 0.9949
- closed_positions: 350
- open_positions: 6
- utilisation: 0.2653
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -3.9779
- book_excess_pct: -4.1878
- ann_excess_deployed_pct: -102.102
- ann_excess_deployed_costs_x1.5_pct: -176.798
- ann_excess_deployed_costs_x2_pct: -251.495
- best_coin: INIT
- book_excess_without_best_coin_pct: -4.6136
- max_dd_pct: 3.9779
- t_excess_daily: -5.541

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| FIGHT | mexc | gate | 2026-12-01 23:00 | 148.2% | 72.9 | -11.8 | 17.0 | **44.1** |
| BTW | mexc | gate | 2026-12-03 10:00 | 32.6% | 2.8 | -12.0 | 17.0 | **-26.2** |
| PEPE | gate | mexc | 2026-12-03 11:00 | 25.8% | 1.2 | -7.3 | 17.0 | **-23.1** |
| RIVER | gate | mexc | 2026-12-03 12:00 | 83.2% | 0.3 | 6.6 | 17.0 | **-10.2** |
| EVAA | mexc | gate | 2026-12-03 13:00 | 182.8% | 0.0 | 0.0 | 17.0 | **-17.0** |
| MEME | gate | mexc | 2026-12-03 13:00 | 103.7% | 0.0 | 0.0 | 17.0 | **-17.0** |

## Closed positions (350)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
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
| TRUMP | gate | hyperliquid | 0.0 | spread_decayed | -42.1 |
| TRUMP | gate | hyperliquid | 0.0 | spread_decayed | -41.0 |

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| EVAA | mexc | gate | 182.8% | 138.2% |
| FIGHT | mexc | gate | 159.6% | 136.7% |
| MEME | gate | mexc | 103.7% | 193.6% |
| BTW | mexc | gate | 34.9% | 82.1% |
| PEPE | gate | mexc | 27.3% | 44.2% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
