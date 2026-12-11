# Funding radar: live paper ledger

Updated **2026-12-11 19:00 UTC**, run 1553, version `radar-1.0.0`. State from: cache. Quotes this hour: 2387.

**PAPER ONLY.** No order is ever sent. Every number is computed from public live quotes. Positions are short the perpetual on the venue paying more funding and long it on the other, on the same coin. Costs are each venue's taker fee plus 5 bp per fill.

| Venue | Status |
|---|---|
| hyperliquid | ok |
| gate | ok |
| mexc | ok |
| dydx | ok |

## Forward test RADAR-1

**FAILED** at the look of 2026-12-06 20:00 UTC, gates {'ann_excess_deployed': False, 't_excess_daily': False, 'costs_x1.5': False, 'without_best_coin': False, 'max_dd': True, 'run_coverage': True} (frozen in RADAR-1-look*.json)

## Performance (paper; capital = 2N per slot x 10 slots; excess = net P&L minus cash on 2N while open)

- days: 64.96
- run_coverage: 0.9955
- closed_positions: 424
- open_positions: 5
- utilisation: 0.2622
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -4.485
- book_excess_pct: -4.7088
- ann_excess_deployed_pct: -101.324
- ann_excess_deployed_costs_x1.5_pct: -180.726
- ann_excess_deployed_costs_x2_pct: -260.127
- best_coin: INIT
- book_excess_without_best_coin_pct: -5.1346
- max_dd_pct: 4.7451
- t_excess_daily: -5.237

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| BTW | gate | mexc | 2026-12-11 09:00 | 82.4% | 33.2 | -23.9 | 17.0 | **-7.7** |
| POWER | mexc | gate | 2026-12-11 11:00 | 89.2% | 2.2 | 41.0 | 17.0 | **26.2** |
| AT | mexc | gate | 2026-12-11 14:00 | 38.9% | 0.9 | 11.4 | 17.0 | **-4.7** |
| STRK | hyperliquid | gate | 2026-12-11 18:00 | 26.9% | 0.2 | -2.5 | 19.5 | **-21.7** |
| EVAA | gate | mexc | 2026-12-11 19:00 | 38.4% | 0.0 | 0.0 | 17.0 | **-17.0** |

## Closed positions (424)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
| EVAA | gate | mexc | 0.0 | spread_decayed | -25.0 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -52.0 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -27.7 |
| STRK | hyperliquid | gate | 0.0 | spread_reversed | -38.8 |
| EDEN | mexc | gate | 1.3 | rebalance | -9.5 |
| ETH | dydx | gate | 1.6 | spread_reversed | -13.1 |
| POWER | mexc | gate | 0.0 | rebalance | -58.2 |
| POWER | mexc | gate | 0.5 | rebalance | -17.4 |
| BTW | gate | mexc | 0.2 | rebalance | 39.7 |
| BTW | gate | mexc | 0.5 | rebalance | -78.2 |
| EDEN | mexc | gate | 0.5 | rebalance | 38.1 |
| ZETA | gate | mexc | 0.1 | spread_reversed | 143.0 |
| EDEN | mexc | gate | 0.2 | rebalance | -126.8 |
| ZETA | gate | mexc | 0.1 | rebalance | 271.1 |
| ZETA | mexc | gate | 0.0 | spread_decayed | -229.0 |
| POWER | mexc | gate | 0.7 | spread_reversed | -19.8 |
| ZETA | mexc | gate | 0.0 | rebalance | 231.5 |
| ZETA | mexc | hyperliquid | 0.0 | spread_reversed | -47.8 |
| ETH | dydx | gate | 0.1 | spread_reversed | -39.1 |
| POWER | mexc | gate | 0.4 | rebalance | 20.1 |
| BTW | mexc | gate | 0.0 | spread_decayed | -69.6 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -16.0 |
| BTW | mexc | gate | 0.0 | spread_decayed | -15.1 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -35.4 |
| BTW | mexc | gate | 0.0 | spread_decayed | -37.7 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -39.4 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -46.9 |
| BTW | mexc | gate | 0.0 | spread_decayed | -21.8 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -36.0 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -22.3 |

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| BTW | gate | mexc | 117.3% | 382.5% |
| EVAA | gate | mexc | 38.4% | 64.2% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
