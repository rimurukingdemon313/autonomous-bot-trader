# Funding radar: live paper ledger

Updated **2026-12-31 08:00 UTC**, run 2022, version `radar-1.0.0`. State from: cache. Quotes this hour: 2329.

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

- days: 84.5
- run_coverage: 0.9966
- closed_positions: 549
- open_positions: 5
- utilisation: 0.2593
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -3.9112
- book_excess_pct: -4.1883
- ann_excess_deployed_pct: -69.991
- ann_excess_deployed_costs_x1.5_pct: -149.741
- ann_excess_deployed_costs_x2_pct: -229.491
- best_coin: INIT
- book_excess_without_best_coin_pct: -5.1748
- max_dd_pct: 4.7451
- t_excess_daily: -3.421

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| BTC | dydx | gate | 2026-12-30 09:00 | 27.5% | 3.1 | 3.6 | 20.0 | **-13.3** |
| MAGMA | mexc | gate | 2026-12-30 20:00 | 301.5% | 68.4 | 78.2 | 17.0 | **129.6** |
| STRK | hyperliquid | gate | 2026-12-30 21:00 | 25.3% | 5.0 | -19.2 | 19.5 | **-33.7** |
| SOXS | gate | mexc | 2026-12-31 05:00 | 48.4% | 0.7 | 5.0 | 17.0 | **-11.3** |
| RED | mexc | gate | 2026-12-31 08:00 | 159.0% | 0.0 | 0.0 | 17.0 | **-17.0** |

## Closed positions (549)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
| RED | mexc | gate | 0.1 | spread_reversed | -5.6 |
| SOXS | gate | mexc | 0.0 | spread_decayed | -41.2 |
| BANANA | gate | hyperliquid | 0.0 | spread_reversed | -49.1 |
| SOXS | gate | mexc | 0.0 | spread_decayed | -36.3 |
| SOXS | gate | mexc | 0.0 | spread_decayed | -26.1 |
| SOXL | gate | mexc | 0.0 | spread_decayed | -33.8 |
| BANANA | gate | hyperliquid | 0.2 | spread_reversed | -50.8 |
| PEPE | gate | mexc | 2.3 | spread_reversed | -14.4 |
| MAGMA | mexc | gate | 0.2 | rebalance | -16.7 |
| TAO | hyperliquid | gate | 0.1 | spread_reversed | -45.5 |
| MAGMA | mexc | gate | 0.6 | rebalance | 72.4 |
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

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| MAGMA | mexc | gate | 347.5% | 202.6% |
| RED | mexc | gate | 159.0% | 260.1% |
| STRK | hyperliquid | gate | 25.6% | 36.7% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
