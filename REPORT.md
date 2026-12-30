# Funding radar: live paper ledger

Updated **2026-12-30 14:00 UTC**, run 2004, version `radar-1.0.0`. State from: cache. Quotes this hour: 2330.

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

- days: 83.75
- run_coverage: 0.9965
- closed_positions: 538
- open_positions: 3
- utilisation: 0.2577
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -3.7686
- book_excess_pct: -4.0241
- ann_excess_deployed_pct: -68.237
- ann_excess_deployed_costs_x1.5_pct: -147.202
- ann_excess_deployed_costs_x2_pct: -226.167
- best_coin: INIT
- book_excess_without_best_coin_pct: -5.0106
- max_dd_pct: 4.7451
- t_excess_daily: -3.294

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| PEPE | gate | mexc | 2026-12-28 18:00 | 25.3% | 8.9 | -7.1 | 17.0 | **-15.2** |
| MAGMA | mexc | gate | 2026-12-30 02:00 | 197.8% | 79.3 | 63.6 | 17.0 | **125.9** |
| BTC | dydx | gate | 2026-12-30 09:00 | 27.5% | 1.5 | 0.2 | 20.0 | **-18.3** |

## Closed positions (538)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
| SOXS | gate | mexc | 1.3 | spread_decayed | -17.5 |
| SOXL | gate | mexc | 1.0 | spread_decayed | -35.2 |
| MAGMA | mexc | gate | 0.3 | rebalance | -38.7 |
| SKYAI | mexc | gate | 0.2 | spread_reversed | -3.4 |
| KORU | gate | mexc | 0.8 | spread_reversed | 54.3 |
| MAGMA | mexc | gate | 0.0 | spread_reversed | 185.4 |
| MAGMA | mexc | gate | 0.0 | spread_reversed | -17.6 |
| MAGMA | mexc | gate | 0.7 | rebalance | -21.0 |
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

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| MAGMA | mexc | gate | 258.1% | 321.7% |
| BTC | dydx | gate | 27.9% | 22.3% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
