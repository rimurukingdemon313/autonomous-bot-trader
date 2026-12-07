# Funding radar: live paper ledger

Updated **2026-12-07 19:00 UTC**, run 1457, version `radar-1.0.0`. State from: cache. Quotes this hour: 2385.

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

- days: 60.96
- run_coverage: 0.9952
- closed_positions: 398
- open_positions: 3
- utilisation: 0.2664
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -4.3521
- book_excess_pct: -4.5493
- ann_excess_deployed_pct: -102.632
- ann_excess_deployed_costs_x1.5_pct: -180.39
- ann_excess_deployed_costs_x2_pct: -258.149
- best_coin: INIT
- book_excess_without_best_coin_pct: -4.9751
- max_dd_pct: 4.528
- t_excess_daily: -5.368

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| POWER | mexc | gate | 2026-12-07 17:00 | 77.0% | 5.3 | 34.7 | 17.0 | **23.0** |
| EVAA | gate | mexc | 2026-12-07 19:00 | 1013.1% | 0.0 | 0.0 | 17.0 | **-17.0** |
| BTW | mexc | gate | 2026-12-07 19:00 | 34.7% | 0.0 | 0.0 | 17.0 | **-17.0** |

## Closed positions (398)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
| EVAA | gate | mexc | 0.0 | spread_decayed | -46.9 |
| BTW | mexc | gate | 0.0 | spread_decayed | -21.8 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -36.0 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -22.3 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -9.2 |
| STRK | mexc | hyperliquid | 0.2 | spread_reversed | -9.7 |
| POWER | mexc | gate | 0.8 | spread_reversed | 48.0 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -36.4 |
| BTW | mexc | gate | 0.0 | spread_decayed | -60.8 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -50.4 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -66.9 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -12.8 |
| BTW | mexc | gate | 0.0 | spread_decayed | -70.7 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -13.5 |
| PEPE | gate | mexc | 0.0 | spread_reversed | -32.6 |
| STRK | mexc | hyperliquid | 0.0 | spread_reversed | -20.2 |
| EVAA | gate | mexc | 0.0 | spread_decayed | 9.5 |
| STRK | mexc | hyperliquid | 0.1 | spread_reversed | -32.7 |
| PEPE | gate | mexc | 0.8 | spread_reversed | -14.8 |
| UAI | mexc | gate | 0.9 | rebalance | -26.1 |
| EVAA | gate | mexc | 0.4 | spread_reversed | 224.4 |
| WLFI | gate | hyperliquid | 0.8 | spread_reversed | -4.5 |
| BTW | mexc | gate | 0.2 | spread_reversed | -1.4 |
| PEPE | gate | mexc | 0.5 | spread_reversed | -24.3 |
| BTW | mexc | gate | 1.2 | spread_reversed | 14.9 |
| EVAA | gate | mexc | 0.2 | spread_reversed | 95.7 |
| PEPE | gate | mexc | 0.3 | spread_reversed | -23.2 |
| EVAA | gate | mexc | 0.0 | rebalance | 178.2 |
| KORU | gate | mexc | 0.2 | spread_reversed | -39.4 |
| PEPE | gate | mexc | 1.2 | spread_reversed | -42.3 |

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| EVAA | gate | mexc | 1013.1% | 137.3% |
| POWER | mexc | gate | 82.5% | 158.1% |
| BTW | mexc | gate | 34.7% | 15.7% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
