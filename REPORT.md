# Funding radar: live paper ledger

Updated **2026-12-11 05:00 UTC**, run 1539, version `radar-1.0.0`. State from: cache. Quotes this hour: 2384.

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

- days: 64.38
- run_coverage: 0.9955
- closed_positions: 415
- open_positions: 4
- utilisation: 0.2611
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -4.3492
- book_excess_pct: -4.5625
- ann_excess_deployed_pct: -99.447
- ann_excess_deployed_costs_x1.5_pct: -177.968
- ann_excess_deployed_costs_x2_pct: -256.49
- best_coin: INIT
- book_excess_without_best_coin_pct: -4.9883
- max_dd_pct: 4.7451
- t_excess_daily: -5.082

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| ETH | dydx | gate | 2026-12-09 21:00 | 25.8% | 17.2 | 4.8 | 20.0 | **2.0** |
| EDEN | mexc | gate | 2026-12-10 04:00 | 45.0% | 9.6 | 30.3 | 17.0 | **22.9** |
| POWER | mexc | gate | 2026-12-10 22:00 | 70.8% | 18.7 | 10.9 | 17.0 | **12.6** |
| BTW | gate | mexc | 2026-12-11 03:00 | 69.1% | 1.6 | 22.5 | 17.0 | **7.1** |

## Closed positions (415)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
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
| EVAA | gate | mexc | 0.0 | spread_decayed | -9.2 |
| STRK | mexc | hyperliquid | 0.2 | spread_reversed | -9.7 |
| POWER | mexc | gate | 0.8 | spread_reversed | 48.0 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -36.4 |
| BTW | mexc | gate | 0.0 | spread_decayed | -60.8 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -50.4 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -66.9 |
| EVAA | gate | mexc | 0.0 | spread_decayed | -12.8 |
| BTW | mexc | gate | 0.0 | spread_decayed | -70.7 |

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| POWER | mexc | gate | 85.2% | 201.7% |
| BTW | gate | mexc | 69.5% | 64.3% |
| EDEN | mexc | gate | 44.7% | 52.4% |
| ETH | dydx | mexc | 38.0% | 33.4% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
