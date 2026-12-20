# Funding radar: live paper ledger

Updated **2026-12-20 22:00 UTC**, run 1772, version `radar-1.0.0`. State from: cache. Quotes this hour: 2340.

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

- days: 74.08
- run_coverage: 0.9961
- closed_positions: 489
- open_positions: 3
- utilisation: 0.2656
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -4.4838
- book_excess_pct: -4.7188
- ann_excess_deployed_pct: -87.82
- ann_excess_deployed_costs_x1.5_pct: -166.594
- ann_excess_deployed_costs_x2_pct: -245.368
- best_coin: INIT
- book_excess_without_best_coin_pct: -5.0667
- max_dd_pct: 4.7451
- t_excess_daily: -4.673

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| INIT | gate | hyperliquid | 2026-12-20 18:00 | 416.7% | 54.2 | 23.7 | 19.5 | **58.4** |
| BTW | gate | mexc | 2026-12-20 19:00 | 1177.3% | 8.8 | 29.9 | 17.0 | **21.7** |
| SKYAI | mexc | gate | 2026-12-20 22:00 | 25.5% | 0.0 | 0.0 | 17.0 | **-17.0** |

## Closed positions (489)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
| BTW | gate | mexc | 0.0 | spread_reversed | -78.1 |
| INIT | gate | mexc | 0.8 | rebalance | 70.1 |
| BTW | gate | mexc | 0.4 | rebalance | 471.5 |
| MMT | mexc | gate | 0.0 | spread_reversed | -21.7 |
| O | mexc | gate | 0.0 | spread_reversed | -33.7 |
| O | mexc | gate | 0.0 | spread_reversed | -23.3 |
| INIT | mexc | hyperliquid | 0.0 | spread_reversed | -159.7 |
| INIT | gate | hyperliquid | 0.1 | spread_reversed | -57.6 |
| LISTA | gate | mexc | 0.3 | spread_reversed | -44.2 |
| O | mexc | gate | 0.0 | spread_reversed | -42.9 |
| BTW | gate | mexc | 6.7 | rebalance | 932.0 |
| INIT | gate | mexc | 0.2 | spread_reversed | -44.7 |
| O | mexc | gate | 0.0 | spread_reversed | -6.9 |
| O | mexc | gate | 0.2 | spread_reversed | -19.8 |
| LISTA | gate | mexc | 0.3 | spread_reversed | -64.5 |
| O | mexc | gate | 0.1 | spread_reversed | -38.4 |
| O | mexc | gate | 0.0 | spread_reversed | -21.5 |
| LIT | mexc | hyperliquid | 2.7 | spread_decayed | -19.4 |
| O | mexc | gate | 0.2 | spread_decayed | 27.3 |
| POWER | mexc | gate | 1.2 | spread_reversed | -21.7 |
| FRAX | mexc | gate | 0.5 | spread_reversed | -18.9 |
| POWER | mexc | gate | 0.2 | rebalance | -33.8 |
| POWER | mexc | gate | 0.3 | rebalance | -10.8 |
| POWER | mexc | gate | 0.3 | rebalance | -9.7 |
| FRAX | mexc | gate | 0.4 | spread_reversed | -31.1 |
| EDEN | mexc | gate | 0.0 | spread_decayed | -40.3 |
| STRK | hyperliquid | gate | 1.0 | spread_reversed | -16.5 |
| EDEN | mexc | gate | 0.0 | spread_reversed | -22.1 |
| EDEN | mexc | gate | 0.0 | spread_reversed | 3.0 |
| FRAX | mexc | gate | 0.0 | spread_reversed | -60.7 |

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| BTW | gate | mexc | 1165.6% | 272.9% |
| INIT | gate | mexc | 399.0% | 932.6% |
| SKYAI | mexc | gate | 25.5% | 19.7% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
