# Funding radar: live paper ledger

Updated **2026-12-04 12:00 UTC**, run 1378, version `radar-1.0.0`. State from: cache. Quotes this hour: 2384.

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

- days: 57.67
- run_coverage: 0.9949
- closed_positions: 363
- open_positions: 4
- utilisation: 0.2669
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -4.1307
- book_excess_pct: -4.3274
- ann_excess_deployed_pct: -103.068
- ann_excess_deployed_costs_x1.5_pct: -178.265
- ann_excess_deployed_costs_x2_pct: -253.462
- best_coin: INIT
- book_excess_without_best_coin_pct: -4.7532
- max_dd_pct: 4.528
- t_excess_daily: -5.326

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| BTW | mexc | gate | 2026-12-03 10:00 | 32.6% | 33.8 | -27.5 | 17.0 | **-10.6** |
| PEPE | gate | mexc | 2026-12-03 18:00 | 28.2% | 1.3 | -5.1 | 17.0 | **-20.8** |
| EVAA | gate | mexc | 2026-12-04 10:00 | 137.3% | 215.4 | 593.6 | 17.0 | **792.0** |
| KORU | gate | mexc | 2026-12-04 11:00 | 29.2% | 3.2 | -4.1 | 17.0 | **-18.0** |

## Closed positions (363)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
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
| EVAA | mexc | gate | 0.2 | spread_reversed | -11.7 |
| BTW | mexc | gate | 0.0 | spread_decayed | -46.0 |
| MEME | hyperliquid | mexc | 0.0 | spread_reversed | 10.1 |
| EVAA | mexc | gate | 0.2 | rebalance | 67.9 |

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| KORU | gate | mexc | 32.0% | 198.5% |
| PEPE | gate | mexc | 30.1% | 36.5% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
