# SOVEREIGN, second edition: the owner's handoff of 2026-11-28 on real daily bars

**RED TEAM, RESEARCH ONLY: a replay of the owner's own code (second edition) on real daily bars; it validates nothing.** The owner's own code (`research/external/sovereign/v2/sovereign_top3_suite.py`, unchanged) run on 5,175 daily bars of QQQ, SPY, IWM, GLD, SLV, USO and IBIT (2006-04-28 to 2026-11-20; the week after, to 2026-11-27, for the weights and the live week only), with `scripts/sovereign_v2_redteam.py`: the first red team's accounting (`scripts/sovereign_redteam.py`), imported and unchanged. The decision at a close earns the next day; 8 bps (and 16) for each unit of weight traded; the package's own shield; a prop firm's rules (5% of the day's starting equity, 10% of the starting balance) on the day's adverse extremes, every fund at its worst at once: a bound, not a path. IBIT from 2024-11-01, as the first edition said; the second names no date.

## The weights it prints for 2026-11-30 (V1)

| Rule | The replay, after the 2026-11-27 close | The handoff |
|---|---|---|
| SEC-TSMOM-4 (eval) | IBIT -0.2149, QQQ -0.1742, SLV -0.1080, SPY -0.0612, USO -0.2023 | (not printed) |
| SEC-TSMOM-4 (funded) | IBIT -0.2371, QQQ -0.1952, SLV -0.1140, SPY -0.0686, USO -0.2266 | IBIT -0.2371, QQQ -0.1952, SLV -0.1140, SPY -0.0686, USO -0.2266 |
| SOVEREIGN-TITAN-MAX (eval) | IBIT -0.2250, QQQ -0.1683, SLV -0.1080, USO -0.2013 | IBIT -0.2250, QQQ -0.1683, SLV -0.1080, USO -0.2013 |
| SOVEREIGN-TITAN-MAX (funded) | IBIT -0.2750, QQQ -0.2104, SLV -0.1320, USO -0.2516 | IBIT -0.2750, QQQ -0.2104, SLV -0.1320, USO -0.2516 |
| TITAN-ULTRA (eval) | IBIT -0.2250, IWM -0.0612, QQQ -0.1194, SLV -0.1080, SPY -0.0730, USO -0.1954 | (not printed) |
| TITAN-ULTRA (funded) | IBIT -0.2750, IWM -0.0809, QQQ -0.1577, SLV -0.1320, SPY -0.0964, USO -0.2582 | IBIT -0.2750, IWM -0.0809, QQQ -0.1577, SLV -0.1320, SPY -0.0964, USO -0.2582 |

Every weight the handoff prints is reproduced to the fourth decimal: the data and the engines are the ones its author ran. Every one is short.

## Its five regimes, each from $200,000 (V2)

| Rule | Regime | The handoff, 8 bps | Replay, 8 bps | 16 bps | One day late | Sharpe | Worst fall (extremes) | Worst day | Days the 5% rule breaks |
|---|---|---|---|---|---|---|---|---|---|
| SEC-TSMOM-4 (eval) | 2008-2013 |  | +2,492 | +3,518 | +24,219 | 0.06 | -15.3% | -3.5% | 0 |
| SEC-TSMOM-4 (eval) | 2014-2019 |  | -11,066 | -22,063 | -7,529 | -0.13 | -10.5% | -3.8% | 0 |
| SEC-TSMOM-4 (eval) | 2020-2024 |  | +73,875 | +61,340 | +71,427 | 0.69 | -15.2% | -5.4% | 1 |
| SEC-TSMOM-4 (eval) | 2024-2025 |  | -12,276 | -15,254 | -677 | -0.60 | -8.9% | -2.9% | 0 |
| SEC-TSMOM-4 (eval) | 2025-2026 |  | +38,167 | +28,686 | +25,412 | 1.23 | -8.7% | -3.6% | 1 |
| SEC-TSMOM-4 (funded) | 2008-2013 | +34,544 | +4,136 | -9,072 | +22,586 | 0.08 | -16.2% | -3.9% | 0 |
| SEC-TSMOM-4 (funded) | 2014-2019 | -13,702 | -12,263 | -20,344 | -5,603 | -0.18 | -11.7% | -4.3% | 0 |
| SEC-TSMOM-4 (funded) | 2020-2024 | +96,900 | +82,502 | +70,070 | +72,637 | 0.72 | -16.7% | -4.9% | 1 |
| SEC-TSMOM-4 (funded) | 2024-2025 | +12,836 | -13,448 | -14,912 | -7,927 | -0.64 | -9.2% | -3.1% | 0 |
| SEC-TSMOM-4 (funded) | 2025-2026 | +46,590 | +46,670 | +36,377 | +15,265 | 1.38 | -8.5% | -3.8% | 2 |
| SOVEREIGN-TITAN-MAX (eval) | 2008-2013 |  | +29,918 | +19,244 | +18,070 | 0.32 | -13.9% | -4.4% | 0 |
| SOVEREIGN-TITAN-MAX (eval) | 2014-2019 |  | +7,693 | -2,429 | +9,206 | 0.14 | -10.9% | -4.4% | 0 |
| SOVEREIGN-TITAN-MAX (eval) | 2020-2024 |  | +99,574 | +87,613 | +89,939 | 0.86 | -15.2% | -6.1% | 1 |
| SOVEREIGN-TITAN-MAX (eval) | 2024-2025 |  | +2,858 | -9,878 | +9,407 | 0.17 | -7.7% | -4.2% | 0 |
| SOVEREIGN-TITAN-MAX (eval) | 2025-2026 |  | +72,838 | +63,261 | +53,991 | 2.17 | -8.2% | -3.7% | 1 |
| SOVEREIGN-TITAN-MAX (funded) | 2008-2013 | +75,369 | -3,021 | -9,870 | -4,040 | 0.00 | -15.7% | -5.5% | 1 |
| SOVEREIGN-TITAN-MAX (funded) | 2014-2019 | +31,271 | +5,186 | -2,926 | +2,153 | 0.10 | -11.7% | -5.4% | 1 |
| SOVEREIGN-TITAN-MAX (funded) | 2020-2024 | +117,417 | +107,107 | +89,841 | +129,310 | 0.78 | -16.9% | -7.4% | 4 |
| SOVEREIGN-TITAN-MAX (funded) | 2024-2025 | +7,996 | -7,321 | -8,428 | -7,474 | -0.26 | -9.2% | -4.2% | 0 |
| SOVEREIGN-TITAN-MAX (funded) | 2025-2026 | +82,238 | +86,878 | +76,831 | +71,206 | 2.13 | -9.4% | -4.6% | 2 |
| TITAN-ULTRA (eval) | 2008-2013 |  | +19,345 | +1,175 | +20,437 | 0.24 | -15.5% | -4.8% | 2 |
| TITAN-ULTRA (eval) | 2014-2019 |  | +11,505 | +1,720 | +5,722 | 0.20 | -10.1% | -2.2% | 0 |
| TITAN-ULTRA (eval) | 2020-2024 |  | +89,199 | +43,016 | +87,315 | 0.75 | -14.6% | -5.7% | 2 |
| TITAN-ULTRA (eval) | 2024-2025 |  | +6,264 | -8,700 | +12,435 | 0.30 | -7.8% | -4.1% | 0 |
| TITAN-ULTRA (eval) | 2025-2026 |  | +75,944 | +71,544 | +77,587 | 2.32 | -8.9% | -3.9% | 1 |
| TITAN-ULTRA (funded) | 2008-2013 | +77,982 | -10,789 | -8,018 | +7,158 | -0.07 | -17.1% | -6.2% | 2 |
| TITAN-ULTRA (funded) | 2014-2019 | +31,503 | +5,695 | -9,124 | +4,532 | 0.11 | -10.8% | -2.7% | 0 |
| TITAN-ULTRA (funded) | 2020-2024 | +105,229 | +54,624 | +23,362 | +47,920 | 0.48 | -16.6% | -7.0% | 5 |
| TITAN-ULTRA (funded) | 2024-2025 | +6,425 | -5,652 | -8,324 | -6,006 | -0.22 | -9.3% | -4.1% | 0 |
| TITAN-ULTRA (funded) | 2025-2026 | +97,384 | +96,513 | +88,041 | +87,390 | 2.33 | -9.8% | -4.8% | 2 |

| Rule | Sum of the five, replay | The handoff's sum | 2025-2026, replay | The handoff's 2025-2026 |
|---|---|---|---|---|
| SEC-TSMOM-4 (eval) | +91,192 |  | +38,167 |  |
| SEC-TSMOM-4 (funded) | +107,598 | +177,168 | +46,670 | +46,590 |
| SOVEREIGN-TITAN-MAX (eval) | +212,881 | +268,354 | +72,838 | +65,504 |
| SOVEREIGN-TITAN-MAX (funded) | +188,829 | +314,291 | +86,878 | +82,238 |
| TITAN-ULTRA (eval) | +202,257 | +250,696 | +75,944 | +76,664 |
| TITAN-ULTRA (funded) | +140,390 | +318,525 | +96,513 | +97,384 |

The last year reproduces; the years before it do not. The first edition's own caveat 1 says why: before 2025 its series were bars of about 12 to 15 trading days, not daily bars, and the second edition reprints the first edition's regime figures for SOVEREIGN-TITAN-MAX and SEC-TSMOM-4 unchanged. The handoff's own table also shows its new PanicTrim lowering the 19-year sum it headlines (+$298,896 with it, +$314,291 without), while the code always applies it.

## One account, 2008-01-04 to 2026-11-20 (V3)

| Rule | Profit, 8 bps | t | 16 bps | Worst fall (extremes) | Worst day | Days the 5% rule breaks | First breach | Days at half size or less | With the live layer |
|---|---|---|---|---|---|---|---|---|---|
| SEC-TSMOM-4 (eval) | +55,907 | 1.07 | +11,309 | -16.5% | -5.4% | 1 | 2022-03-09 | 93.6% | +8,258, stopped from 2008-09-22 |
| SEC-TSMOM-4 (funded) | +66,841 | 1.18 | -844 | -18.0% | -3.9% | 0 | none | 93.8% | +10,377, stopped from 2008-09-22 |
| SOVEREIGN-TITAN-MAX (eval) | +93,757 | 1.40 | +60,896 | -15.2% | -6.1% | 1 | 2022-03-09 | 91.3% | +10,451, stopped from 2008-09-22 |
| SOVEREIGN-TITAN-MAX (funded) | +58,526 | 0.96 | +51,222 | -16.9% | -7.4% | 5 | 2008-10-13 | 94.0% | -335, stopped from 2008-03-25 |
| TITAN-ULTRA (eval) | +126,093 | 1.75 | +22,649 | -15.5% | -5.7% | 4 | 2008-10-13 | 89.0% | +6,616, stopped from 2008-09-22 |
| TITAN-ULTRA (funded) | +29,561 | 0.62 | +27,767 | -17.1% | -6.9% | 4 | 2008-09-18 | 96.7% | -5,344, stopped from 2008-03-24 |

No rule comes near t 3.0 over nineteen years. The package's own brake holds a continuous account at half size or less on 89% to 97% of days, as it did in the first edition, and its live layer stops every rule for good in 2008.

## The handoff's 187 challenge starts on the last 252 days (V4)

Each start runs to 2026-11-20: PASS at the first close at +8%, FAIL at the first breach before it.

| Rule | The firm's rules on closes | Its strict buffer (-4%/-8.5%) on closes | The firm's rules on the day's extremes | The handoff (closes / strict / median days) |
|---|---|---|---|---|
| SEC-TSMOM-4 (eval) | 124 pass, 0 fail, 63 open; median 43 days | 124 pass, 1 fail, 62 open; median 43 days | 76 pass, 48 fail, 63 open; median 42 days |  |
| SEC-TSMOM-4 (funded) | 147 pass, 0 fail, 40 open; median 40 days | 147 pass, 2 fail, 38 open; median 40 days | 82 pass, 69 fail, 36 open; median 25 days | 0 / 2 / 40 |
| SOVEREIGN-TITAN-MAX (eval) | 148 pass, 0 fail, 39 open; median 31 days | 148 pass, 1 fail, 38 open; median 31 days | 113 pass, 35 fail, 39 open; median 34 days | 0 / 1 / 26 |
| SOVEREIGN-TITAN-MAX (funded) | 162 pass, 0 fail, 25 open; median 25 days | 146 pass, 23 fail, 18 open; median 27 days | 124 pass, 38 fail, 25 open; median 23 days | 0 / 24 / 22 |
| TITAN-ULTRA (eval) | 157 pass, 0 fail, 30 open; median 32 days | 156 pass, 5 fail, 26 open; median 32 days | 131 pass, 26 fail, 30 open; median 33 days | 0 / 13 / 29 |
| TITAN-ULTRA (funded) | 158 pass, 0 fail, 29 open; median 28 days | 144 pass, 26 fail, 17 open; median 27 days | 122 pass, 36 fail, 29 open; median 22 days | 0 / 23 / 26 |

On closes the handoff's count reproduces: no start fails. On the day's extremes it does not, and every failure falls on one of two days: 2026-01-30, when silver fell 28.5% at the close and 34.5% at its low, and gold 10.3% and 13.1% (all the failures of the eval settings); and, in the funded settings, 2026-04-08, when oil fell 9.8% at the close and 14.5% at its low (22 of the TITAN rules' failures). SOVEREIGN-TITAN-MAX (eval) closed that day -3.74%, inside the strict buffer. Silver at its low cost it 3.73% on its own, and the other funds closed the day -0.64% for it: about -4.4%, with every fund at its worst at once -5.67%. In the funded setting the same day closed -4.57%, silver at its low cost 4.56% and the rest -0.79%: about -5.4%, past the firm's 5% even with the rest at their closes. Whether the eval account touched -5% depends on the minutes, which daily bars do not show. The 187 starts are one year, overlapping, not 187 trials.

## From every 21st day since 2008 (V5)

| Rule | A challenge, two years at most, on extremes | A funded year that breaks the firm's rules |
|---|---|---|
| SEC-TSMOM-4 (eval) | 94 pass, 47 fail, 74 open; median 66 days | 38 of 215 (17.7%) |
| SEC-TSMOM-4 (funded) | 89 pass, 54 fail, 72 open; median 57 days | 55 of 215 (25.6%) |
| SOVEREIGN-TITAN-MAX (eval) | 130 pass, 43 fail, 42 open; median 102 days | 42 of 215 (19.5%) |
| SOVEREIGN-TITAN-MAX (funded) | 126 pass, 64 fail, 25 open; median 86 days | 106 of 215 (49.3%) |
| TITAN-ULTRA (eval) | 145 pass, 25 fail, 45 open; median 115 days | 56 of 215 (26.0%) |
| TITAN-ULTRA (funded) | 124 pass, 62 fail, 29 open; median 90 days | 105 of 215 (48.8%) |

## What the edition changed (V6)

- The tranche "fix", SEC-TSMOM-4 (funded): the largest weight difference from the first edition over 5,175 days is 1.1e-16, rounding only. The first edition's ring already averaged the last five tranches; `tests/unit/test_sovereign_v2.py` shows both editions window-invariant.
- The tranche "fix", SOVEREIGN-TITAN-MAX (funded): the largest weight difference from the first edition over 5,175 days is 2.2e-16, rounding only. The first edition's ring already averaged the last five tranches; `tests/unit/test_sovereign_v2.py` shows both editions window-invariant.

| Rule | Days PanicTrim changed a weight | Profit with it | t | Profit without it | t |
|---|---|---|---|---|---|
| SOVEREIGN-TITAN-MAX (eval) | 89 | +93,757 | 1.40 | +91,913 | 1.41 |
| SOVEREIGN-TITAN-MAX (funded) | 89 | +58,526 | 0.96 | +107,082 | 1.46 |
| TITAN-ULTRA (eval) | 88 | +126,093 | 1.75 | +122,223 | 1.70 |
| TITAN-ULTRA (funded) | 88 | +29,561 | 0.62 | +20,143 | 0.47 |

PanicTrim was chosen after the squeeze of 2026-11-23 (the handoff says so); over the nineteen years before it, it helps no rule clearly, and costs SOVEREIGN-TITAN-MAX (funded) about $48,500 on one continuous account.

## The live week, 2026-11-23 to 2026-11-27 (V7)

| Rule | Already holding at the 11-20 close | From a fresh account | The handoff |
|---|---|---|---|
| SEC-TSMOM-4 (eval) | -5,947 | -6,076 |  |
| SEC-TSMOM-4 (funded) | -6,472 | -6,613 | -6,497 |
| SOVEREIGN-TITAN-MAX (eval) | -4,754 | -4,862 | -5,861 |
| SOVEREIGN-TITAN-MAX (funded) | -5,901 | -6,035 | -7,265 |
| TITAN-ULTRA (eval) | -5,249 | -5,361 |  |
| TITAN-ULTRA (funded) | -6,772 | -6,916 | -8,325 |

The sign and the size agree: every rule lost 2.4% to 3.5% in four sessions, most of it on Monday's rebound.

## The checklist (V0)

- No look-ahead in any rule (a close moved by half at day k changes no weight before k).
- Window invariance holds exactly (120 against 252 bars) on built markets and at 76 days of the real path.
- No weight above its cap; the shield's steps are as stated: at -5% 0.5, at -7.5% 0.25, at -8.5% 0.0, intraday -4% 0.0.
- The short guards are read on each day's tranche, not on the weight held: a short outlives the guard by up to four days. Days a short was held while the 90-day guard said no, 2008-2026:
  - SEC-TSMOM-4 (eval): GLD 485 of 1167, IWM 604 of 1076, QQQ 493 of 754, SLV 557 of 1657, SPY 350 of 478
  - SEC-TSMOM-4 (funded): GLD 485 of 1167, IWM 604 of 1076, QQQ 493 of 754, SLV 557 of 1657, SPY 348 of 476
  - SOVEREIGN-TITAN-MAX (eval): GLD 54 of 894, IWM 83 of 649, QQQ 61 of 367, SLV 149 of 1471, SPY 34 of 191
  - SOVEREIGN-TITAN-MAX (funded): GLD 54 of 894, IWM 83 of 649, QQQ 61 of 367, SLV 149 of 1471, SPY 34 of 191
  - TITAN-ULTRA (eval): GLD 49 of 872, IWM 86 of 676, QQQ 67 of 369, SLV 147 of 1464, SPY 39 of 211
  - TITAN-ULTRA (funded): GLD 49 of 872, IWM 86 of 676, QQQ 67 of 369, SLV 147 of 1464, SPY 39 of 211
  SEC-TSMOM-4 has no guard in its code.

## What follows

Nothing is registered and nothing is validated. The last year is real on closes, and the weights are the author's. Over 2008-2026, the last year included, no rule reaches t 2 on daily bars; a funded year breaks a firm's rules on the day's extremes in about half of the starts for the two TITAN rules in their funded settings, and in a fifth to a quarter for the rest; and by the handoff's own account its eval settings were chosen on the last year's 187 starts and its PanicTrim on the squeeze of 2026-11-23, the data they are scored on. The rules sell short (bitcoin included) and use leverage. No execution path is built for them.
