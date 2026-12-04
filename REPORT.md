# Funding radar: live paper ledger

Updated **2026-12-04 21:00 UTC**, run 1387, version `radar-1.0.0`. State from: cache. Quotes this hour: 2384.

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

- days: 58.04
- run_coverage: 0.995
- closed_positions: 367
- open_positions: 3
- utilisation: 0.267
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -4.3858
- book_excess_pct: -4.5751
- ann_excess_deployed_pct: -108.202
- ann_excess_deployed_costs_x1.5_pct: -183.474
- ann_excess_deployed_costs_x2_pct: -258.747
- best_coin: INIT
- book_excess_without_best_coin_pct: -5.0009
- max_dd_pct: 4.528
- t_excess_daily: -5.669

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| PEPE | gate | mexc | 2026-12-03 18:00 | 28.2% | 4.3 | -6.5 | 17.0 | **-19.2** |
| EVAA | gate | mexc | 2026-12-04 20:00 | 1112.4% | 11.7 | -168.5 | 17.0 | **-173.8** |
| BTW | mexc | gate | 2026-12-04 20:00 | 62.1% | 3.8 | 18.0 | 17.0 | **4.7** |

## Closed positions (367)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
| EVAA | gate | mexc | 0.1 | rebalance | -81.5 |
| BTW | mexc | gate | 1.4 | rebalance | 1.2 |
| KORU | gate | mexc | 0.2 | spread_reversed | -24.1 |
| EVAA | gate | mexc | 0.1 | rebalance | 525.3 |
| EVAA | mexc | gate | 0.0 | spread_decayed | -289.0 |
| FIGHT | mexc | gate | 0.8 | spread_reversed | -32.8 |
| EVAA | mexc | gate | 0.0 | spread_decayed | -215.5 |
| EVAA | mexc | gate | 0.1 | spread_decayed | -26.4 |
| EVAA | mexc | gate | 0.0 | spread_decayed | -134.1 |
| MEME | gate | mexc | 0.1 | spread_reversed | -38.5 |
| RIVER | gate | mexc | 0.0 | spread_reversed | -38.7 |
| MEME | gate | mexc | 0.1 | spread_reversed | -36.8 |
| EVAA | mexc | gate | 0.2 | spread_decayed | -240.1 |
| PEPE | gate | mexc | 0.2 | spread_reversed | -48.0 |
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

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| EVAA | gate | mexc | 1142.3% | 1721.7% |
| BTW | mexc | gate | 65.6% | 250.4% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
