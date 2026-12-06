# Funding radar: live paper ledger

Updated **2026-12-06 06:00 UTC**, run 1420, version `radar-1.0.0`. State from: cache. Quotes this hour: 2375.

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

- days: 59.42
- run_coverage: 0.9951
- closed_positions: 375
- open_positions: 5
- utilisation: 0.2683
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -3.8732
- book_excess_pct: -4.0854
- ann_excess_deployed_pct: -93.957
- ann_excess_deployed_costs_x1.5_pct: -169.138
- ann_excess_deployed_costs_x2_pct: -244.319
- best_coin: INIT
- book_excess_without_best_coin_pct: -4.5112
- max_dd_pct: 4.528
- t_excess_daily: -4.521

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| WLFI | gate | hyperliquid | 2026-12-05 12:00 | 50.0% | 37.3 | -8.7 | 19.5 | **9.1** |
| UAI | mexc | gate | 2026-12-05 16:00 | 54.7% | 6.9 | 13.2 | 17.0 | **3.1** |
| EVAA | gate | mexc | 2026-12-05 23:00 | 1958.9% | 183.8 | 505.6 | 17.0 | **672.4** |
| BTW | mexc | gate | 2026-12-06 03:00 | 97.6% | 0.0 | -11.7 | 17.0 | **-28.7** |
| PEPE | gate | mexc | 2026-12-06 06:00 | 25.5% | 0.0 | 0.0 | 17.0 | **-17.0** |

## Closed positions (375)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
| PEPE | gate | mexc | 0.5 | spread_reversed | -24.3 |
| BTW | mexc | gate | 1.2 | spread_reversed | 14.9 |
| EVAA | gate | mexc | 0.2 | spread_reversed | 95.7 |
| PEPE | gate | mexc | 0.3 | spread_reversed | -23.2 |
| EVAA | gate | mexc | 0.0 | rebalance | 178.2 |
| KORU | gate | mexc | 0.2 | spread_reversed | -39.4 |
| PEPE | gate | mexc | 1.2 | spread_reversed | -42.3 |
| EVAA | gate | mexc | 0.1 | spread_reversed | 38.3 |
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

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| PEPE | gate | mexc | 25.5% | 20.7% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
