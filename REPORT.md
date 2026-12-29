# Funding radar: live paper ledger

Updated **2026-12-29 04:00 UTC**, run 1970, version `radar-1.0.0`. State from: cache. Quotes this hour: 2329.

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

- days: 82.33
- run_coverage: 0.9965
- closed_positions: 530
- open_positions: 5
- utilisation: 0.2553
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -3.8662
- book_excess_pct: -4.1311
- ann_excess_deployed_pct: -71.96
- ann_excess_deployed_costs_x1.5_pct: -152.161
- ann_excess_deployed_costs_x2_pct: -232.363
- best_coin: INIT
- book_excess_without_best_coin_pct: -5.1176
- max_dd_pct: 4.7451
- t_excess_daily: -3.391

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| PEPE | gate | mexc | 2026-12-28 18:00 | 25.3% | 2.5 | 0.5 | 17.0 | **-14.0** |
| MAGMA | mexc | gate | 2026-12-28 19:00 | 94.5% | 11.1 | 0.1 | 17.0 | **-5.8** |
| SOXS | gate | mexc | 2026-12-28 21:00 | 25.9% | 22.6 | -2.7 | 17.0 | **2.9** |
| KORU | gate | mexc | 2026-12-29 01:00 | 99.0% | 71.0 | -16.4 | 17.0 | **37.6** |
| SOXL | gate | mexc | 2026-12-29 04:00 | 25.6% | 0.0 | 0.0 | 17.0 | **-17.0** |

## Closed positions (530)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
| KORU | gate | mexc | 0.1 | spread_reversed | -50.1 |
| KORU | gate | mexc | 0.2 | spread_reversed | 10.9 |
| BTW | mexc | gate | 0.4 | spread_reversed | 18.6 |
| BTW | mexc | gate | 0.1 | spread_reversed | -18.2 |
| BIGTIME | mexc | gate | 0.0 | spread_decayed | -36.0 |
| BIGTIME | mexc | gate | 0.0 | spread_reversed | -33.2 |
| BIGTIME | mexc | gate | 0.2 | spread_reversed | -23.8 |
| BIGTIME | mexc | gate | 0.0 | spread_reversed | -45.1 |
| BIGTIME | mexc | gate | 0.0 | spread_reversed | -36.0 |
| BIGTIME | mexc | gate | 0.1 | spread_reversed | -32.9 |
| BTC | dydx | gate | 4.0 | spread_reversed | -9.9 |
| WLD | mexc | gate | 1.2 | spread_reversed | -24.0 |
| BTW | gate | mexc | 0.0 | spread_reversed | 65.5 |
| BTW | gate | mexc | 0.0 | spread_reversed | -73.6 |
| DIA | mexc | gate | 0.2 | spread_reversed | -30.5 |
| DIA | mexc | gate | 0.1 | spread_reversed | -30.8 |
| DIA | mexc | gate | 0.3 | spread_reversed | 123.0 |
| DIA | mexc | gate | 0.0 | spread_reversed | -68.4 |
| INIT | gate | hyperliquid | 0.0 | spread_reversed | 63.3 |
| BTW | gate | mexc | 0.5 | spread_reversed | 222.6 |
| INIT | mexc | hyperliquid | 0.7 | rebalance | 1127.0 |
| BTW | gate | mexc | 0.0 | spread_decayed | -78.0 |
| BTW | gate | mexc | 0.0 | spread_decayed | 16.1 |
| BTW | gate | mexc | 0.0 | spread_decayed | -39.2 |
| BTW | gate | mexc | 0.0 | spread_decayed | -2.9 |
| HOME | mexc | gate | 0.3 | spread_reversed | -69.9 |
| INIT | gate | hyperliquid | 0.3 | spread_reversed | 200.5 |
| BTW | gate | mexc | 0.1 | spread_decayed | 0.2 |
| BTW | gate | mexc | 0.1 | spread_reversed | -55.0 |
| SKYAI | mexc | gate | 0.2 | rebalance | -20.3 |

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| MAGMA | mexc | gate | 106.6% | 72.8% |
| SOXS | gate | mexc | 53.6% | 204.5% |
| SOXL | gate | mexc | 25.6% | 88.3% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
