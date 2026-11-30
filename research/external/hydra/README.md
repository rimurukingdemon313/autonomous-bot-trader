# The owner's HYDRA-3-ENGINE, as received (2026-11-30)

The owner uploaded one file in the session on 2026-11-30 (about 01:49 UTC), a "Claude handoff" for HYDRA-3-ENGINE,
with no message beside it. It describes one rule in two modes, HYDRA-3-PRO (`mode="pro"`) and HYDRA-3-STRICT
(`mode="strict"`), made to mend the two faults this repository's year-by-year audit of the second edition found
(`research/results/SOVEREIGN-v2-yearly.json`): weak years from 2022 to 2025, and a firm's 5% daily rule broken on
the day's adverse extremes in five of seven years. Its verification task asks for both modes through that same audit,
reported side by side. **Nothing here is edited.** The file names no person.

| File | As received | sha256 |
|---|---|---|
| `HYDRA_3_ENGINE_SPEC.md` | `Claude_Hydra_3engine_Spec.md` | `a080403ff7b8bb4af342b19fcbd4ed5561cf1995654a3a83e2dc8438c67d2c0c` |
| `hydra_3_engine.py` | the file's only code block, byte for byte | `2022033ebbc387ec4cdf0e4612c8e05b5565586f9c9d6e08c264604e8fe402ce` |

`tests/unit/test_hydra.py` checks both hashes and that the module is the code block.

## Status

- **EXPERIMENTAL, NOT VALIDATED.** The handoff calls its figures "verified"; they are its author's own backtest, they
  are not verified here, and the replay below does not reproduce them. No preregistered test on unread data has
  judged HYDRA, so it is not eligible for DEMO or live trading, and nothing here sizes it.
- **In-sample by construction.** HYDRA was designed after its author saw this audit's 2020-2026 results: its
  objective quotes the audit's own breach days. Those seven years cannot judge it, whatever they show. The only clean
  evidence it can get is the forward record below.
- **Where the code differs from its own text.** The text says Engine 1 keeps the second edition's PanicTrim; the code
  has none. The code also has no prop shield, no strategy registry and no live entry point. The replay runs it as
  given and, for a like-for-like comparison, inside the second edition's shield, which SOVEREIGN-TITAN-MAX runs under
  in the same audit.
- **Short selling and leverage, stated plainly** (the owner's Islamic condition asks for both to be said). From 2020
  to 2026-11-27 HYDRA holds some short position on 85% of days in both modes, and bitcoin short on 46%. Its weights
  add up to more than the equity on 1,005 of 1,736 days in the pro mode (at most 1.60 times, on 2024-01-03) and on 833
  in the strict mode (at most 1.53 times). Its weights for Monday 2026-11-30 are all short: pro BTCUSD -0.1776,
  US2000 -0.0715, NAS100 -0.3250, XAGUSD -0.0789, USOIL -0.1822 (0.84 times the equity); strict -0.1400, -0.0700,
  -0.2915, -0.0700, -0.1782 (0.75 times).
- **Execution.** No MT5 connector, VPS, demo or challenge is built or bought for it. Its two modes, as given, join
  the second edition's six settings in the forward paper record (`scripts/sovereign_v2_book.py` from 1.1.0, branch
  `sovereign-v2-book-data`), from the close of 2026-11-27: measured, never traded.

## The audit it asked for

`scripts/hydra_yearly.py` → `research/results/HYDRA-yearly.json`: one fresh $200,000 account per calendar year from
2020 to 2026-11-27, the seven markets with bitcoin itself in IBIT's place, the red team's accounting
(`scripts/sovereign_redteam.py`) unchanged, at 8 and 16 bps. A prop firm's two rules (5% of the day's starting
equity, 10% of the starting balance) are counted on the day's closes and on its adverse extremes, every market at its
worst at once: a bound, not a path. SOVEREIGN-TITAN-MAX is recomputed beside it with the same counter; it matches the
2026-11-29 table year by year to the dollar (the sums below add unrounded figures, so they can differ from that
table's by a dollar or two).

Net profit, 8 bps:

| Year | PRO as given | PRO in the shield | STRICT as given | STRICT in the shield | TITAN-MAX eval | TITAN-MAX funded |
|---|---|---|---|---|---|---|
| 2020 | +135,012 | +105,464 | +122,203 | +96,445 | +103,406 | +70,999 |
| 2021 | +70,920 | +44,050 | +66,717 | +49,216 | +23,854 | +29,518 |
| 2022 | -27,096 | -8,909 | -26,603 | -11,655 | -6,748 | -12,320 |
| 2023 | +9,255 | -8,017 | +6,762 | -9,796 | -4,423 | -2,980 |
| 2024 | +3,349 | +10,017 | +2,890 | +8,048 | +4,859 | -16 |
| 2025 | +23,383 | -8,778 | +20,996 | -5,705 | +18,674 | +2,936 |
| 2026 to 11-27 | +57,322 | +48,660 | +52,225 | +45,350 | +60,419 | +75,889 |
| **Sum, 8 bps** | **+272,146** | **+182,487** | **+245,189** | **+171,902** | **+200,041** | **+164,024** |
| Sum, 16 bps | +232,481 | +165,986 | +207,677 | +143,504 | +158,815 | +121,785 |
| 2022-2025, 8 bps | +8,891 | -15,687 | +4,044 | -19,109 | +12,362 | -12,381 |
| Years clean on the closes | 5 of 7 | 5 of 7 | 5 of 7 | 5 of 7 | 5 of 7 | 4 of 7 |
| **Years clean on the closes and the extremes** | **3 of 7** | **3 of 7** | **4 of 7** | **4 of 7** | 2 of 7 | 1 of 7 |

- **Clean years.** HYDRA-3-PRO is clean on both readings in 2020, 2023 and 2024; HYDRA-3-STRICT in 2020, 2021, 2023
  and 2024. Neither is clean in 2022, 2025 or 2026.
- **The days that break the 5% daily rule** (8 bps, in the shield; as given, the same days within 0.05 points): 2022-03-09 (pro -6.74%
  at the close, -8.26% at the extremes; strict -6.40%, -7.87%) and 2025-04-09 (pro -6.78%, -8.22%; strict -6.22%,
  -7.59%) break it even on the close; 2026-11-23 breaks it at the extremes (pro -6.10%, strict -5.39%), and in the pro
  mode so do 2021-01-11, 2021-02-23 and 2021-03-18 (-5.96%, -5.34%, -5.22%). Silver's 2026-01-30 no longer breaks it.
- **The 10% rule.** As given, 2022's worst fall from its peak is 24.3% (pro) and 23.1% (strict) at the extremes, and
  the account closes below $180,000 on 24 and 21 days: a funded account would have been closed. In the shield the
  rule holds every year.
- **2022-2025 against SOVEREIGN-TITAN-MAX.** In the same shield it is worse than both TITAN-MAX settings. As given it
  is better than TITAN-MAX funded and worse than TITAN-MAX eval, at the cost of the 2022 fall above.

## The handoff's own figures, checked as they were made

Its section 1 prints HYDRA-3-PRO's five periods (2008-2026, $200,000 each, 8 bps). Replayed on IBIT itself (from
2024-11-01, as the first red team does), the red team's five periods to 2026-11-20 (`claim_check_regimes` in the same
JSON):

| Period | The handoff, PRO | PRO as given | PRO in the shield | Max fall on the closes, as given |
|---|---|---|---|---|
| 2008-2013 | +53,787 | +59,726 | +1,262 | -25.9% |
| 2014-2019 | +38,135 | +57,095 | +16,349 | -15.5% |
| 2020-2024 | +118,023 | +131,628 | +104,568 | -32.3% |
| 2024-2025 | +6,039 | +15,676 | -9,912 | -7.1% |
| 2025-2026 | +53,859 | +77,611 | +61,396 | -9.7% |

Neither run reproduces them. In the shield it is not "5/5 regimes profitable". As given it is, with falls of 26% and
32% that a firm's 10% rule does not survive. For 2025-2026 the handoff prints "Br 0/0": HYDRA-3-PRO breaks the 5%
rule at the extremes once in both runs, on 2026-04-08 (-5.14%); HYDRA-3-STRICT does not.
