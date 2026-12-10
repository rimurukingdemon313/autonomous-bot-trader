# Funding radar: live paper ledger

Updated **2026-12-10 19:00 UTC**, run 1529, version `radar-1.0.0`. State from: cache. Quotes this hour: 2384.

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

- days: 63.96
- run_coverage: 0.9954
- closed_positions: 414
- open_positions: 3
- utilisation: 0.2604
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -4.349
- book_excess_pct: -4.5522
- ann_excess_deployed_pct: -100.143
- ann_excess_deployed_costs_x1.5_pct: -179.021
- ann_excess_deployed_costs_x2_pct: -257.898
- best_coin: INIT
- book_excess_without_best_coin_pct: -4.9779
- max_dd_pct: 4.7451
- t_excess_daily: -5.094

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| ETH | dydx | gate | 2026-12-09 21:00 | 25.8% | 14.6 | 4.1 | 20.0 | **-1.3** |
| EDEN | mexc | gate | 2026-12-10 04:00 | 45.0% | 7.5 | 17.5 | 17.0 | **8.0** |
| BTW | gate | mexc | 2026-12-10 15:00 | 46.5% | 3.4 | -26.2 | 17.0 | **-39.9** |

## Closed positions (414)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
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
| EVAA | gate | mexc | 0.0 | spread_decayed | -13.5 |

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| BTW | gate | mexc | 51.3% | 97.6% |
| ETH | dydx | gate | 40.2% | 15.0% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
