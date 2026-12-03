# Funding radar: live paper ledger

Updated **2026-12-03 19:00 UTC**, run 1361, version `radar-1.0.0`. State from: cache. Quotes this hour: 2392.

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

- days: 56.96
- run_coverage: 0.9949
- closed_positions: 355
- open_positions: 4
- utilisation: 0.2658
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -4.1506
- book_excess_pct: -4.3447
- ann_excess_deployed_pct: -105.194
- ann_excess_deployed_costs_x1.5_pct: -179.992
- ann_excess_deployed_costs_x2_pct: -254.79
- best_coin: INIT
- book_excess_without_best_coin_pct: -4.7704
- max_dd_pct: 4.1506
- t_excess_daily: -5.531

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| BTW | mexc | gate | 2026-12-03 10:00 | 32.6% | 8.7 | -23.9 | 17.0 | **-32.1** |
| FIGHT | mexc | gate | 2026-12-03 14:00 | 158.3% | 5.1 | -29.8 | 17.0 | **-41.7** |
| PEPE | gate | mexc | 2026-12-03 18:00 | 28.2% | 0.2 | -1.2 | 17.0 | **-18.1** |
| MEME | gate | mexc | 2026-12-03 19:00 | 115.8% | 0.0 | 0.0 | 17.0 | **-17.0** |

## Closed positions (355)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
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
| BTW | mexc | gate | 0.0 | spread_decayed | -77.0 |
| BTW | mexc | gate | 0.0 | spread_decayed | -20.8 |
| EVAA | mexc | gate | 0.9 | rebalance | -57.2 |
| WLFI | mexc | gate | 0.8 | spread_reversed | -18.7 |
| TRUMP | gate | hyperliquid | 0.0 | spread_decayed | -58.4 |
| TRUMP | gate | hyperliquid | 0.0 | spread_decayed | -30.4 |
| BTW | mexc | gate | 0.8 | spread_reversed | -23.5 |
| TRUMP | gate | hyperliquid | 0.0 | spread_decayed | -40.8 |

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| FIGHT | mexc | gate | 154.4% | 139.6% |
| MEME | gate | mexc | 115.8% | 297.8% |
| BTW | mexc | gate | 37.9% | 108.7% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
