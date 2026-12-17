# Funding radar: live paper ledger

Updated **2026-12-17 11:00 UTC**, run 1689, version `radar-1.0.0`. State from: cache. Quotes this hour: 2389.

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

- days: 70.62
- run_coverage: 0.9959
- closed_positions: 468
- open_positions: 4
- utilisation: 0.2665
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -4.5815
- book_excess_pct: -4.8144
- ann_excess_deployed_pct: -93.699
- ann_excess_deployed_costs_x1.5_pct: -172.726
- ann_excess_deployed_costs_x2_pct: -251.753
- best_coin: INIT
- book_excess_without_best_coin_pct: -5.2401
- max_dd_pct: 4.7451
- t_excess_daily: -5.098

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| BTW | gate | mexc | 2026-12-13 03:00 | 255.2% | 617.7 | 86.4 | 17.0 | **687.1** |
| LIT | mexc | hyperliquid | 2026-12-16 12:00 | 33.1% | 8.4 | -4.7 | 16.5 | **-12.8** |
| FRAX | mexc | gate | 2026-12-17 00:00 | 79.4% | 12.2 | -0.7 | 17.0 | **-5.5** |
| POWER | mexc | gate | 2026-12-17 10:00 | 37.5% | 0.4 | -0.6 | 17.0 | **-17.2** |

## Closed positions (468)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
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
| EDEN | mexc | gate | 0.1 | spread_reversed | 42.2 |
| EDEN | mexc | gate | 0.1 | spread_reversed | -71.8 |
| TRUMP | gate | hyperliquid | 0.0 | spread_decayed | -33.3 |
| EDEN | mexc | gate | 0.0 | rebalance | 159.1 |
| TRUMP | gate | hyperliquid | 0.2 | spread_reversed | -33.9 |
| EDEN | mexc | gate | 0.4 | spread_reversed | -27.7 |
| EWY | mexc | gate | 0.4 | spread_reversed | -14.2 |
| POWER | mexc | gate | 1.1 | spread_decayed | -32.3 |
| EVAA | gate | mexc | 1.2 | rebalance | -5.3 |
| POWER | mexc | gate | 0.4 | rebalance | -21.9 |
| RIVER | gate | mexc | 0.0 | spread_decayed | -44.8 |
| AT | mexc | gate | 1.8 | rebalance | -67.1 |
| POWER | mexc | gate | 1.7 | rebalance | 23.5 |
| BTW | gate | mexc | 0.5 | spread_reversed | 129.1 |
| RIVER | gate | mexc | 0.3 | spread_reversed | -57.2 |
| EVAA | gate | mexc | 0.5 | spread_reversed | -12.1 |
| RIVER | gate | mexc | 0.2 | spread_reversed | 2.7 |

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| BTW | gate | mexc | 451.1% | 497.7% |
| LIT | mexc | hyperliquid | 42.3% | 31.8% |
| POWER | mexc | gate | 38.1% | 43.6% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
