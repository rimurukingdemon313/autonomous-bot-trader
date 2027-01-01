# Funding radar: live paper ledger

Updated **2027-01-01 07:00 UTC**, run 2045, version `radar-1.0.0`. State from: cache. Quotes this hour: 2328.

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

- days: 85.46
- run_coverage: 0.9966
- closed_positions: 552
- open_positions: 4
- utilisation: 0.2597
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -3.9577
- book_excess_pct: -4.2279
- ann_excess_deployed_pct: -69.735
- ann_excess_deployed_costs_x1.5_pct: -148.73
- ann_excess_deployed_costs_x2_pct: -227.724
- best_coin: INIT
- book_excess_without_best_coin_pct: -5.2144
- max_dd_pct: 4.7451
- t_excess_daily: -3.449

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| STRK | hyperliquid | gate | 2026-12-30 21:00 | 25.3% | 11.7 | 0.8 | 19.5 | **-6.9** |
| SOXS | gate | mexc | 2026-12-31 05:00 | 48.4% | 3.3 | 0.0 | 17.0 | **-13.7** |
| BTW | mexc | gate | 2027-01-01 00:00 | 34.3% | 43.6 | 15.9 | 17.0 | **42.5** |
| MAGMA | mexc | gate | 2027-01-01 07:00 | 348.1% | 0.0 | 0.0 | 17.0 | **-17.0** |

## Closed positions (552)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
| MAGMA | mexc | gate | 0.8 | spread_reversed | 0.0 |
| BTC | dydx | gate | 1.2 | spread_reversed | -29.7 |
| RED | mexc | gate | 0.0 | spread_reversed | -14.0 |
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

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| MAGMA | mexc | gate | 348.1% | 17.3% |
| BTW | mexc | gate | 193.5% | 470.2% |
| STRK | hyperliquid | gate | 34.7% | 26.8% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
