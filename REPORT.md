# Funding radar: live paper ledger

Updated **2026-12-06 01:00 UTC**, run 1415, version `radar-1.0.0`. State from: cache. Quotes this hour: 2375.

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

- days: 59.21
- run_coverage: 0.9951
- closed_positions: 375
- open_positions: 3
- utilisation: 0.2678
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -4.2054
- book_excess_pct: -4.3998
- ann_excess_deployed_pct: -101.668
- ann_excess_deployed_costs_x1.5_pct: -176.813
- ann_excess_deployed_costs_x2_pct: -251.958
- best_coin: INIT
- book_excess_without_best_coin_pct: -4.8256
- max_dd_pct: 4.528
- t_excess_daily: -5.397

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| WLFI | gate | hyperliquid | 2026-12-05 12:00 | 50.0% | 24.9 | -86.7 | 19.5 | **-81.3** |
| UAI | mexc | gate | 2026-12-05 16:00 | 54.7% | 5.1 | -13.2 | 17.0 | **-25.1** |
| EVAA | gate | mexc | 2026-12-05 23:00 | 1958.9% | 15.7 | 82.2 | 17.0 | **80.9** |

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
| EVAA | gate | mexc | 1991.3% | 1212.2% |
| UAI | mexc | gate | 58.1% | 22.3% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
