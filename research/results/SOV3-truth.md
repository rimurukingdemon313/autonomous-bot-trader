# The truth of the owner's three best new rules · DESCRIPTIVE, RESEARCH ONLY

`scripts/sov3_truth.py` → `SOV3-truth.json`. One $200,000 account from 2008-01-02 to 2026-11-27 on the seven
markets, with bitcoin itself in IBIT's place from 2014-09-17 (no bitcoin before then). The red team's accounting is
unchanged, at 8 bps unless stated. Each rule runs as the forward record runs it: HYDRA-3-STRICT as given with no
shield, SOVEREIGN-TITAN-MAX and TITAN-ULTRA in their eval settings inside their package's shield.

**It can find a rule false, never true.** Every year here existed when the rules were designed. Their only test is
SOV3-F (`research/preregistrations/SOV3-F.md`), on sessions from 2026-11-30, judged once after 2027-11-30.

**The three** were chosen by a rule fixed before any of this was computed: one setting per distinct rule, ranked by
the years clean on a firm's rules in the 2020-2026 audit, ties broken by net at 16 bps. SEC-TSMOM-4 came fourth.

## What it found

1. **Their directions beat random ones, but not being long.** None of 1,000 versions with each market's direction
   drawn at random (in blocks of 21 sessions, at the rule's own sizes) earned as much as any of the three. Always
   long at the same sizes, though, earns more than HYDRA-3-STRICT and SOVEREIGN-TITAN-MAX: +$1.72M and +$0.49M,
   against +$1.41M and +$0.34M, at the same or a better Sharpe ratio. TITAN-ULTRA's directions add $21k. The
   timing cuts the falls (HYDRA: -30% against -41%), not the risk-adjusted return.
2. **The shorts lose.** Over the nineteen years the long side earns +2.83, +1.29 and +1.30 points of return, and
   the short side -0.11, -0.02 and -0.09. Only short oil pays. Every weight the three hold for 2026-11-30 is short.
3. **Bitcoin is the largest single source.** Long bitcoin earns +0.90, +0.73 and +0.72 points. Without it, the two
   TITAN rules make +$113k and +$109k in nineteen years at t 1.6, which cannot be told from nothing. HYDRA makes
   +$507k at t 2.4.
4. **The shield costs most of the TITAN rules' growth.** Without it they make +$1.66M and +$1.48M, with falls of 36%
   and 38%. With it they make +$343k and +$307k, with falls of 17% and 19%, and they still break the 5% rule on 6
   and 9 days.
5. **Simple rules do about as well.** Holding SPY makes +$1.20M (Sharpe 0.62, a fall of 53%), the seven at equal
   weight +$2.03M (0.76, 45%) and textbook momentum +$1.28M (0.57, 45%). HYDRA's Sharpe ratio of 0.81 is the
   highest, with a smaller fall. The TITAN rules' ratios sit below equal weight.
6. **Costs and delay.** At 16 bps HYDRA keeps 61% of its profit and at 24 bps 35%. SOVEREIGN-TITAN-MAX keeps 74% and
   42%, TITAN-ULTRA 55% and 38%. One session late they lose 6%, 24% and 17%. Trading at the next open instead of the
   close (with no shield) changes little for the first two and costs TITAN-ULTRA 13%.
7. **Challenges.** Each start is a fresh challenge with an 8% target, 5% daily and 10% total on the extremes, run up
   to two years. Started on every 21st session since 2008, they pass 72%, 65% and 64% of the time and fail 28%, 26%
   and 23%: about one in four fails.
8. **Concentration.** HYDRA's best ten days are 17% of its profit, the TITAN rules' 38%. Without 2020 and 2026 the
   three make +$589k, +$260k and +$172k.
9. **Deflated for the trials behind them.** Against 13 trials (the settings seen from their source, a floor) and
   against 100, the deflated Sharpe ratios are 0.96 and 0.83, 0.86 and 0.61, 0.81 and 0.53. Only HYDRA clears 0.95,
   and only against 13.

## What it means

In-sample, HYDRA-3-STRICT is the strongest of the three. Most of it comes from being long bitcoin and the
Nasdaq-100, with a trend filter that cuts the worst falls. The TITAN rules, without bitcoin, show nothing that
chance would not. The side all three hold now, short, has been the losing side over nineteen years. Nothing here
validates any of them; SOV3-F can.

## The tables

| | HYDRA-3-STRICT | TITAN-MAX eval | TITAN-ULTRA eval |
|---|---|---|---|
| Net profit, one account, 8 bps | +$1,406,296 | +$342,560 | +$307,372 |
| Sharpe ratio (t on daily returns) | 0.81 (3.51) | 0.65 (2.83) | 0.61 (2.64) |
| Worst fall, closes / extremes | -29.4% / -29.9% | -16.6% / -16.7% | -18.6% / -18.7% |
| Days breaking 5% at the extremes | 7 | 6 | 9 |
| Random directions beating it (of 1,000) | 0 | 0 | 0 |
| Always long at its own sizes | +$1,723,825 (Sharpe 0.80) | +$493,491 (Sharpe 0.76) | +$286,544 (Sharpe 0.59) |
| Without bitcoin | +$506,576 (t 2.42) | +$112,913 (t 1.57) | +$109,028 (t 1.61) |
| Without the shield | +$1,406,296 (fall -29.9%) | +$1,657,511 (fall -35.8%) | +$1,477,167 (fall -38.0%) |
| Long side / short side (points) | +2.83 / -0.11 | +1.29 / -0.02 | +1.30 / -0.09 |
| Bitcoin long (points) | +0.90 | +0.73 | +0.72 |
| Short oil (points) | +0.25 | +0.09 | +0.09 |
| Best 10 days' share of the profit | 17% | 38% | 38% |
| Without its best 10 days | +$790,165 | +$179,617 | +$153,385 |
| Without 2020 and 2026 | +$589,177 | +$259,558 | +$171,898 |
| At 16 / 24 bps | +$858,616 / +$497,632 | +$254,765 / +$143,718 | +$168,029 / +$115,602 |
| One day late | +$1,324,585 | +$258,701 | +$256,310 |
| No shield: at the close / at the next open | +$1,407,081 / +$1,420,133 | +$1,658,367 / +$1,655,762 | +$1,478,123 / +$1,291,655 |
| Challenges from every 21st session: pass / fail / open | 163 / 63 / 0 of 226 | 147 / 58 / 21 of 226 | 145 / 53 / 28 of 226 |
| Deflated Sharpe, 13 / 100 trials | 0.96 / 0.83 | 0.86 / 0.61 | 0.81 / 0.53 |

| Benchmark, same days, 8 bps | Net profit | Sharpe (t) | Worst fall, extremes |
|---|---|---|---|
| Holding SPY | +$1,201,055 | 0.62 (2.70) | -53.0% |
| The seven markets at equal weight | +$2,026,750 | 0.76 (3.32) | -45.4% |
| Textbook time-series momentum | +$1,279,479 | 0.57 (2.48) | -44.8% |

| Year | HYDRA-3-STRICT | TITAN-MAX eval | TITAN-ULTRA eval |
|---|---|---|---|
| 2008 | +34.4% | +22.2% | +14.7% |
| 2009 | +0.7% | -4.9% | -1.7% |
| 2010 | -9.0% | -1.6% | -1.6% |
| 2011 | -13.4% | -3.0% | -4.4% |
| 2012 | +5.0% | +2.1% | +1.7% |
| 2013 | +16.6% | +3.0% | +2.5% |
| 2014 | +15.9% | +3.7% | +1.9% |
| 2015 | +5.1% | +3.5% | +3.3% |
| 2016 | +12.8% | +2.0% | +2.6% |
| 2017 | +54.1% | +47.3% | +31.7% |
| 2018 | +3.0% | +0.9% | +2.1% |
| 2019 | +3.0% | +10.5% | +11.7% |
| 2020 | +61.2% | +12.5% | +26.1% |
| 2021 | +33.5% | +12.0% | +9.1% |
| 2022 | -13.2% | -5.9% | -8.4% |
| 2023 | +3.4% | +1.1% | +0.0% |
| 2024 | +1.5% | -0.8% | +0.5% |
| 2025 | +10.6% | +3.6% | +3.3% |
| 2026 | +26.2% | +5.0% | +8.2% |

Years: each calendar year's return in the one account.
