# Funding radar: live paper ledger

Updated **2026-12-19 18:00 UTC**, run 1744, version `radar-1.0.0`. State from: cache. Quotes this hour: 2355.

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

- days: 72.92
- run_coverage: 0.996
- closed_positions: 478
- open_positions: 4
- utilisation: 0.2671
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -4.5817
- book_excess_pct: -4.8231
- ann_excess_deployed_pct: -90.685
- ann_excess_deployed_costs_x1.5_pct: -168.654
- ann_excess_deployed_costs_x2_pct: -246.622
- best_coin: INIT
- book_excess_without_best_coin_pct: -5.2068
- max_dd_pct: 4.7451
- t_excess_daily: -5.04

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| BTW | gate | mexc | 2026-12-13 03:00 | 255.2% | 854.2 | 95.3 | 17.0 | **932.5** |
| LISTA | gate | mexc | 2026-12-19 12:00 | 36.4% | 0.6 | 0.1 | 17.0 | **-16.3** |
| INIT | gate | hyperliquid | 2026-12-19 18:00 | 206.6% | 0.0 | 0.0 | 19.5 | **-19.5** |
| O | mexc | gate | 2026-12-19 18:00 | 52.2% | 0.0 | 0.0 | 17.0 | **-17.0** |

## Closed positions (478)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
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
| EDEN | mexc | gate | 0.1 | spread_reversed | 42.2 |
| EDEN | mexc | gate | 0.1 | spread_reversed | -71.8 |
| TRUMP | gate | hyperliquid | 0.0 | spread_decayed | -33.3 |
| EDEN | mexc | gate | 0.0 | rebalance | 159.1 |
| TRUMP | gate | hyperliquid | 0.2 | spread_reversed | -33.9 |
| EDEN | mexc | gate | 0.4 | spread_reversed | -27.7 |
| EWY | mexc | gate | 0.4 | spread_reversed | -14.2 |

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| INIT | gate | hyperliquid | 206.6% | 1962.4% |
| O | mexc | gate | 52.2% | 326.7% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
