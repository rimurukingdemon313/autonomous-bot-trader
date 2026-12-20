# Funding radar: live paper ledger

Updated **2026-12-20 03:00 UTC**, run 1753, version `radar-1.0.0`. State from: cache. Quotes this hour: 2355.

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

- days: 73.29
- run_coverage: 0.996
- closed_positions: 485
- open_positions: 3
- utilisation: 0.2666
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -4.7373
- book_excess_pct: -4.9696
- ann_excess_deployed_pct: -93.121
- ann_excess_deployed_costs_x1.5_pct: -171.774
- ann_excess_deployed_costs_x2_pct: -250.426
- best_coin: INIT
- book_excess_without_best_coin_pct: -5.2772
- max_dd_pct: 4.7451
- t_excess_daily: -5.137

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| INIT | gate | mexc | 2026-12-19 22:00 | 62.3% | 91.1 | -30.6 | 17.0 | **43.5** |
| BTW | gate | mexc | 2026-12-20 01:00 | 853.0% | 10.1 | -21.7 | 17.0 | **-28.6** |
| MMT | mexc | gate | 2026-12-20 03:00 | 25.9% | 0.0 | 0.0 | 17.0 | **-17.0** |

## Closed positions (485)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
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
| EDEN | mexc | gate | 0.0 | spread_reversed | -72.2 |
| EDEN | mexc | gate | 0.0 | spread_reversed | -7.6 |
| EDEN | mexc | gate | 0.0 | spread_reversed | -38.3 |
| EDEN | mexc | gate | 0.2 | spread_reversed | -7.4 |

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| BTW | gate | mexc | 841.6% | 375.3% |
| INIT | gate | hyperliquid | 232.4% | 1159.3% |
| MMT | mexc | gate | 25.9% | 101.1% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
