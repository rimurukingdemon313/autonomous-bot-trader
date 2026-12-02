# Funding radar: live paper ledger

Updated **2026-12-02 22:00 UTC**, run 1340, version `radar-1.0.0`. State from: cache. Quotes this hour: 2398.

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

- days: 56.08
- run_coverage: 0.9948
- closed_positions: 340
- open_positions: 5
- utilisation: 0.2637
- rf_apr_pct_declared: 3.875
- book_pnl_pct: -3.909
- book_excess_pct: -4.11
- ann_excess_deployed_pct: -101.935
- ann_excess_deployed_costs_x1.5_pct: -175.584
- ann_excess_deployed_costs_x2_pct: -249.233
- best_coin: INIT
- book_excess_without_best_coin_pct: -4.5357
- max_dd_pct: 3.909
- t_excess_daily: -5.365

## Open positions

| Coin | Short | Long | Opened | Entry spread APR | Funding bp | Basis bp | Cost bp | Net bp |
|---|---|---|---|---|---|---|---|---|
| FIGHT | mexc | gate | 2026-12-01 23:00 | 148.2% | 42.5 | -27.0 | 17.0 | **-1.6** |
| TRUMP | gate | hyperliquid | 2026-12-02 03:00 | 28.9% | 11.2 | 12.8 | 19.5 | **4.5** |
| WLFI | mexc | hyperliquid | 2026-12-02 11:00 | 62.2% | 10.8 | -35.7 | 16.5 | **-41.3** |
| MEME | hyperliquid | gate | 2026-12-02 21:00 | 457.3% | 22.1 | -19.8 | 19.5 | **-17.2** |
| EVAA | mexc | gate | 2026-12-02 21:00 | 203.3% | 1.9 | 14.0 | 17.0 | **-1.0** |

## Closed positions (340)

| Coin | Short | Long | Days | Reason | Net bp |
|---|---|---|---|---|---|
| BTW | mexc | gate | 0.0 | spread_decayed | -60.3 |
| MEME | gate | mexc | 0.0 | spread_reversed | -113.1 |
| MEME | hyperliquid | gate | 0.1 | spread_reversed | -75.1 |
| EVAA | mexc | gate | 0.2 | spread_reversed | -11.7 |
| BTW | mexc | gate | 0.0 | spread_decayed | -46.0 |
| MEME | hyperliquid | mexc | 0.0 | spread_reversed | 10.1 |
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

## Top opportunities this hour (passing the entry rule)

| Coin | Short | Long | 72 h spread APR | Now APR |
|---|---|---|---|---|
| MEME | hyperliquid | mexc | 569.9% | 3289.4% |
| EVAA | mexc | gate | 205.0% | 200.0% |
| FIGHT | mexc | gate | 180.1% | 175.4% |
| TRUMP | gate | hyperliquid | 34.1% | 46.6% |

Rules and success criteria: `research/preregistrations/RADAR-1.md` on main.
