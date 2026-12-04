# Funding radar: live paper ledger

Updated **2026-12-04 02:00 UTC**, run 1368, version `radar-1.0.0`. State from: cache. Quotes this hour: 2392.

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

- days: 57.25
- run_coverage: 0.9949
- closed_positions: 359
- open_positions: 4
- utilisation: 0.2664
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -4.2515
- book_excess_pct: -4.4467
- ann_excess_deployed_pct: -106.867
- ann_excess_deployed_costs_x1.5_pct: -181.928
- ann_excess_deployed_costs_x2_pct: -256.989
- best_coin: INIT
- book_excess_without_best_coin_pct: -4.8725
- max_dd_pct: 4.265
- t_excess_daily: -5.556

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| BTW | mexc | gate | 2026-12-03 10:00 | 32.6% | 19.5 | 4.3 | 17.0 | **6.8** |
| FIGHT | mexc | gate | 2026-12-03 14:00 | 158.3% | 15.5 | -27.6 | 17.0 | **-29.1** |
| PEPE | gate | mexc | 2026-12-03 18:00 | 28.2% | 0.3 | -6.5 | 17.0 | **-23.2** |
| EVAA | mexc | gate | 2026-12-04 02:00 | 134.5% | 0.0 | 0.0 | 17.0 | **-17.0** |

## Closed positions (359)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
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
| BTW | mexc | gate | 0.0 | spread_decayed | -77.0 |
| BTW | mexc | gate | 0.0 | spread_decayed | -20.8 |
| EVAA | mexc | gate | 0.9 | rebalance | -57.2 |
| WLFI | mexc | gate | 0.8 | spread_reversed | -18.7 |

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| FIGHT | mexc | gate | 142.6% | 130.6% |
| EVAA | mexc | gate | 134.5% | 1019.2% |
| BTW | mexc | gate | 44.3% | 170.5% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
