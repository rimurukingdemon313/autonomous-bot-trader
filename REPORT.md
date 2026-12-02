# Funding radar: live paper ledger

Updated **2026-12-02 17:00 UTC**, run 1335, version `radar-1.0.0`. State from: cache. Quotes this hour: 2398.

**PAPER ONLY.** No order is ever sent. Every number is computed from public live quotes. Positions are short the perpetual on the venue paying more funding and long it on the other, on the same coin. Costs are each venue's taker fee plus 5 bp per fill.

| Venue | Status |
|---|---|
| hyperliquid | ok |
| gate | ok |
| mexc | ok |
| dydx | ok |

## Forward test RADAR-1

**WAIT**: the single look is on 2026-12-06 20:00 UTC

## Performance (paper; capital = 2N per slot x 10 slots; excess = net P&L minus cash on 2N while open)

- days: 55.88
- run_coverage: 0.9948
- closed_positions: 334
- open_positions: 6
- utilisation: 0.2628
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -3.7679
- book_excess_pct: -3.9747
- ann_excess_deployed_pct: -99.311
- ann_excess_deployed_costs_x1.5_pct: -172.382
- ann_excess_deployed_costs_x2_pct: -245.452
- best_coin: INIT
- book_excess_without_best_coin_pct: -4.4005
- max_dd_pct: 3.7975
- t_excess_daily: -5.356

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| FIGHT | mexc | gate | 2026-12-01 23:00 | 148.2% | 35.0 | -31.5 | 17.0 | **-13.4** |
| TRUMP | gate | hyperliquid | 2026-12-02 03:00 | 28.9% | 9.0 | 13.0 | 19.5 | **2.4** |
| WLFI | mexc | hyperliquid | 2026-12-02 11:00 | 62.2% | 5.8 | -3.8 | 16.5 | **-14.5** |
| EVAA | mexc | gate | 2026-12-02 16:00 | 206.6% | 2.2 | 3.5 | 17.0 | **-11.3** |
| MEME | hyperliquid | mexc | 2026-12-02 17:00 | 533.2% | 0.0 | 0.0 | 16.5 | **-16.5** |
| BTW | mexc | gate | 2026-12-02 17:00 | 34.6% | 0.0 | 0.0 | 17.0 | **-17.0** |

## Closed positions (334)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
| EVAA | mexc | gate | 0.2 | rebalance | 67.9 |
| BTW | mexc | gate | 0.0 | spread_decayed | -77.0 |
| BTW | mexc | gate | 0.0 | spread_decayed | -20.8 |
| EVAA | mexc | gate | 0.9 | rebalance | -57.2 |
| WLFI | mexc | gate | 0.8 | spread_reversed | -18.7 |
| TRUMP | gate | hyperliquid | 0.0 | spread_decayed | -58.4 |
| TRUMP | gate | hyperliquid | 0.0 | spread_decayed | -30.4 |
| BTW | mexc | gate | 0.8 | spread_reversed | -23.5 |
| TRUMP | gate | hyperliquid | 0.0 | spread_decayed | -40.8 |
| EUL | mexc | gate | 0.1 | spread_reversed | -1.5 |
| TRUMP | gate | hyperliquid | 0.0 | spread_decayed | -26.5 |
| FIGHT | mexc | gate | 0.2 | rebalance | -24.7 |
| TRUMP | gate | hyperliquid | 0.0 | spread_decayed | -42.1 |
| TRUMP | gate | hyperliquid | 0.0 | spread_decayed | -41.0 |
| TRUMP | gate | hyperliquid | 0.0 | spread_decayed | -29.8 |
| EUL | mexc | gate | 0.2 | spread_reversed | 4.4 |
| FIGHT | mexc | gate | 0.5 | rebalance | 40.2 |
| WLFI | mexc | gate | 0.4 | spread_reversed | -28.2 |
| EUL | mexc | gate | 0.0 | spread_reversed | -64.6 |
| EVAA | mexc | gate | 0.5 | rebalance | -88.6 |
| EUL | mexc | gate | 0.0 | spread_reversed | -56.1 |
| TRUMP | gate | hyperliquid | 0.0 | spread_reversed | -35.5 |
| EUL | mexc | gate | 0.0 | spread_reversed | -38.6 |
| RIVER | gate | mexc | 0.1 | spread_reversed | -11.4 |
| SOXS | gate | mexc | 1.2 | spread_decayed | -46.1 |
| FIGHT | mexc | gate | 0.8 | rebalance | 11.8 |
| WLFI | mexc | hyperliquid | 0.0 | spread_reversed | -52.3 |
| BTW | mexc | gate | 1.1 | rebalance | -53.7 |
| EVAA | mexc | gate | 0.4 | rebalance | -3.3 |
| WLFI | mexc | gate | 0.4 | spread_reversed | 29.8 |

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| MEME | hyperliquid | mexc | 533.2% | 193.6% |
| EVAA | mexc | gate | 206.7% | 138.9% |
| FIGHT | mexc | gate | 187.9% | 109.9% |
| WLFI | mexc | hyperliquid | 65.6% | 85.3% |
| BTW | mexc | gate | 34.6% | 25.4% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
