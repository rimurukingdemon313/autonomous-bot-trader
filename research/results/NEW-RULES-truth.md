# The owner's rules of 2026-12-08: the 19-year audit, and none is carried forward

**DESCRIPTIVE, RESEARCH ONLY.** These are read data, years these rules' designs have seen, so they can find a rule
false, never true. The rules are the owner's two handoffs of 2026-12-08, as received: HYDRA-MAX-ALPHA, TITAN-CRISIS-V2
and their 50/50 blend (`research/external/top2/`), and SOVEREIGN-APEX-ONE (`research/external/apex-one/`), each in a
safe and a pro mode. Source: `scripts/new_rules_truth.py` → `research/results/NEW-RULES-truth.json`, on the daily bars
fetched by `hydra-v2-data` on 2026-12-08 at 18:28 UTC.

## The decision

**None of the eight settings is carried forward.** So none gets a paper record or a sealed forward test, and nothing
in the bot changes. The rule was fixed on 2026-12-08 at 18:29 UTC, before any of their figures existed, and pushed in
a761ed6 before the audit ran (`research/external/top2/README.md`). A setting is carried only if:
- **G1:** it is net positive at 8, 16 and 24 bps;
- **G2:** it has a Sharpe ratio strictly above every base's;
- **G3:** it has at least as many clean 2020-2026 years on a firm's rules as every base.

All eight pass G1. Four pass G2. **None passes G3.** Each breaks a firm's 5% daily or 10% total rule in more calendar
years than the setting it builds on or claims to beat.

## One account, 2008-01-02 to 2026-11-27 ($200,000, bitcoin itself from 2014)

The bases are recomputed on the same bars, as they are followed. They match their own audits to the dollar
(`HYDRA-V2-truth.json`, `SOV3-truth.json`).

| Setting | Net, 8 bps | 16 bps | 24 bps | Sharpe | Worst fall (extremes) | Days past 5% (extremes) | Clean years 2020-2026 | Challenges passed | G1 | G2 | G3 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| *base:* HYDRA-V2-SAFE | +$1,996,924 | +$1,309,536 | +$837,173 | 1.135 | -16.9% | 2 | **7 of 7** | 85% | | | |
| *base:* HYDRA-V2-PRO | +$3,028,404 | +$1,895,596 | +$1,160,190 | 1.132 | -20.3% | 4 | 6 of 7 | 83% | | | |
| *base:* SOVEREIGN-TITAN-MAX (eval) | +$342,558 | +$254,763 | +$143,717 | 0.650 | -16.7% | 6 | 2 of 7 | 65% | | | |
| *base:* TITAN-ULTRA (eval) | +$307,370 | +$168,028 | +$115,602 | 0.608 | -18.7% | 9 | 2 of 7 | 64% | | | |
| HYDRA-MAX-ALPHA-SAFE | +$2,967,914 | +$2,046,420 | +$1,392,899 | 1.198 | -23.1% | 5 | 5 of 7 | 84% | pass | pass | **fail** |
| HYDRA-MAX-ALPHA-PRO | +$5,154,954 | +$3,428,674 | +$2,258,748 | 1.218 | -26.4% | 13 | 1 of 7 | 74% | pass | pass | **fail** |
| TITAN-CRISIS-V2-SAFE | +$2,409,606 | +$1,343,884 | +$713,301 | 0.857 | -38.8% | 14 | 1 of 7 | 68% | pass | pass | **fail** |
| TITAN-CRISIS-V2-PRO | +$2,067,102 | +$1,078,547 | +$520,967 | 0.774 | -42.8% | 28 | 0 of 7 | 65% | pass | pass | **fail** |
| COMBO-50/50-SAFE | +$2,786,355 | +$1,745,326 | +$1,067,116 | 1.070 | -29.4% | 7 | 3 of 7 | 74% | pass | **fail** | **fail** |
| COMBO-50/50-PRO | +$3,533,605 | +$2,164,108 | +$1,296,848 | 1.063 | -31.1% | 13 | 1 of 7 | 70% | pass | **fail** | **fail** |
| SOVEREIGN-APEX-ONE-SAFE | +$3,113,965 | +$1,721,195 | +$913,648 | 0.951 | -36.2% | 12 | 2 of 7 | 66% | pass | **fail** | **fail** |
| SOVEREIGN-APEX-ONE-PRO | +$4,517,088 | +$2,388,610 | +$1,220,367 | 0.930 | -40.6% | 36 | 0 of 7 | 65% | pass | **fail** | **fail** |

The challenges start on every 21st session since 2008: an 8% target, with the 5% daily and 10% total rules read on
the day's extremes. Bases: HYDRA-MAX-ALPHA against HYDRA-V2 in the same mode; TITAN-CRISIS-V2 against both TITANs;
COMBO and APEX-ONE against HYDRA-V2 in the same mode and both TITANs.

## Calendar years: a fresh $200,000 each January, 8 bps

The figures are net. `*` marks a year in which a firm's rule broke, on the closes or on the extremes.

| Setting | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 to 11-27 |
|---|---|---|---|---|---|---|---|
| *base:* HYDRA-V2-SAFE | +$128,214 | +$59,485 | -$2,632 | +$30,765 | +$7,138 | +$10,482 | +$26,291 |
| *base:* HYDRA-V2-PRO | +$158,892 | +$70,559 | -$3,725* | +$37,365 | +$5,233 | +$11,590 | +$31,473 |
| *base:* SOVEREIGN-TITAN-MAX (eval) | +$103,406* | +$23,854* | -$6,748* | -$4,423 | +$4,859 | +$18,674* | +$60,419* |
| *base:* TITAN-ULTRA (eval) | +$95,949* | +$18,082* | -$5,800* | -$7,110 | +$5,921 | +$13,208* | +$66,109* |
| HYDRA-MAX-ALPHA-SAFE | +$143,443 | +$70,740* | -$22,426* | +$38,459 | +$21,077 | +$30,559 | +$38,558 |
| HYDRA-MAX-ALPHA-PRO | +$181,950* | +$84,193* | -$26,648* | +$48,681 | +$23,179* | +$35,325* | +$46,639* |
| TITAN-CRISIS-V2-SAFE | +$155,665* | +$56,626* | -$34,708* | +$8,761* | -$8,660 | +$33,032* | +$76,251* |
| TITAN-CRISIS-V2-PRO | +$174,393* | +$44,680* | -$40,144* | -$2,105* | +$778* | +$26,378* | +$88,426* |
| COMBO-50/50-SAFE | +$150,432* | +$64,182* | -$27,881* | +$23,612 | +$6,051 | +$32,442 | +$57,329* |
| COMBO-50/50-PRO | +$179,887* | +$64,890* | -$32,274* | +$22,853 | +$12,513* | +$31,863* | +$67,836* |
| SOVEREIGN-APEX-ONE-SAFE | +$164,182* | +$61,213* | -$40,709* | +$25,007 | +$8,291 | +$32,430* | +$54,965* |
| SOVEREIGN-APEX-ONE-PRO | +$217,498* | +$74,267* | -$47,602* | +$26,131* | +$4,234* | +$37,265* | +$69,590* |

Most first breaches fall on days that also break the bases: 2020-06-11, 2021-01-11, 2022-03-09, 2025-04-09 and
2026-01-30. In 2022 every new setting also breaks the 10% total rule: for 10 to 65 sessions on the closes, and 11 to
67 on the extremes. HYDRA-V2-SAFE breaks nothing in any year, and HYDRA-V2-PRO breaks only 2022-03-09 on the extremes.
TITAN-CRISIS-V2 stays below 90% of its starting balance for 39 to 133 sessions of 2023 on the closes (51 to 156 on the
extremes).

## Why none is carried

- **HYDRA-MAX-ALPHA** has a better Sharpe ratio than HYDRA-V2 (1.198 and 1.218, against 1.135 and 1.132), and makes
  more because it holds more. The safe mode breaks a firm's rules in 2021 (the 5% daily rule on the extremes, from
  2021-02-23) and in 2022 (the 10% total rule, on 10 closing sessions). HYDRA-V2-SAFE breaks them in no year. The pro
  mode breaks them in six years of seven.
- **TITAN-CRISIS-V2** beats both TITANs' Sharpe ratios. Without their shield, it falls 39% to 43% from a peak on the
  extremes, and is clean in at most one year of seven. Its "crash harvester" loses $35,000 to $40,000 in 2022 alone.
- **COMBO 50/50 and SOVEREIGN-APEX-ONE** have Sharpe ratios below HYDRA-V2's (1.07, 1.06, 0.95, 0.93), and falls of
  29% to 41%.

## Where the money comes from

- **Long positions earn it; short sales give almost nothing back.** The held weights' returns sum to about +3.0 to
  +4.1 points from longs. Shorts give -0.06 to +0.25 in all, and the positive part is oil. Equity and gold shorts lose
  in every setting that makes them; silver and bitcoin shorts stay within ±0.1 points.
- **Bitcoin is the largest single source.** It gives 1.0 to 1.6 of those points. Without bitcoin, the accounts keep
  19% to 35% of their profit.
- **Much of it is size.** The weights sum to more than the equity on 28% to 77% of days, up to 1.98 times. The same
  sizes held always long make $1.8M to $3.8M, against the rules' $2.1M to $5.2M. For TITAN-CRISIS-V2, always long
  makes *more* than the rule ($2.6M and $2.2M, against $2.4M and $2.1M): its timing, shorts included, adds nothing to
  its size.
- **A day's delay keeps 80% to 96% of the profit.** The placebo (the same sizes with random signs) beats none of the
  settings (p = 0.001 for each), and the deflated Sharpe ratio is 0.80 to 0.996 against 100 trials. All of this is
  in-sample: it says the rules fit years that their authors had seen.

## The handoffs' own figures, as their tables were made

The tables were replayed on the first red team's five periods, from $200,000 at 8 bps, with IBIT itself from
2024-11-01 and data to 2026-11-20 (`claim_check` in the JSON).

| Setting | 2008-2013 | 2014-2019 | 2020-2024 | 2024-2025 | 2025-2026 |
|---|---|---|---|---|---|
| HYDRA-MAX-ALPHA-PRO | +$150,208 (printed +$13,089) | +$106,929 (+$55,042) | +$248,019 (+$140,595) | +$26,399 (+$4,835) | +$55,111 (+$27,550) |
| TITAN-CRISIS-V2-PRO | +$30,061 (printed +$65,876) | +$50,321 | +$106,000 | +$18,342 (+$9,722) | +$110,764 (+$80,302) |
| COMBO-50/50-PRO | +$87,941 (printed +$43,134) | +$80,419 (+$47,031) | +$175,680 (+$127,713) | +$23,352 (+$11,738) | +$82,838 (+$56,906) |
| SOVEREIGN-APEX-ONE-SAFE | +$98,914 (printed +$50,697) | +$82,112 (+$30,269) | +$154,584 (+$150,247) | +$23,388 (+$13,303) | +$70,961 (+$43,674) |
| SOVEREIGN-APEX-ONE-PRO | +$105,092 (printed +$65,700) | +$79,298 (+$34,880) | +$177,040 (+$174,057) | +$27,736 (+$15,643) | +$90,392 (+$51,416) |

**The printed figures are not reproduced.** Run as written on real daily bars, most periods make more than printed,
and TITAN-CRISIS-V2's 2008-2013 makes less. The tables' "0/0 breaches" for 2025-2026 does not survive either: in that
period every printed setting breaks the 5% daily rule on the extremes at least once (APEX-ONE PRO twice). Their figures
came from some other set-up than the code they ship. The
"`HV3-F`" the handoffs ask to leave untouched does not exist: HYDRA-V3 was dropped on 2026-12-02 without a forward
test.

## The record's sessions, replayed (not counted)

The owner asked to see the rules on the sessions the forward record is measuring, as if they were live. Each engine
sees only the bars up to each close, and is booked by the record's own accounting from the close of 2026-11-27
(`scripts/new_rules_replay.py` → `NEW-RULES-replay.json`). The same code and bars rebuild both existing records to the
cent. **These sessions had happened before the rules arrived, and the rules' author could have seen them.** So this
is a replay, shown beside the record, never added to it and never counted.

| Setting | 2026-11-30 to 2026-12-07 (6 sessions) | Worst fall (extremes) | A firm's rules |
|---|---|---|---|
| TITAN-CRISIS-V2-SAFE (replay) | +$10,602 | -2.83% | not broken |
| TITAN-CRISIS-V2-PRO (replay) | +$10,546 | -3.21% | not broken |
| SOVEREIGN-APEX-ONE-PRO (replay) | +$10,134 | -3.64% | not broken |
| SOVEREIGN-APEX-ONE-SAFE (replay) | +$9,937 | -2.86% | not broken |
| COMBO-50/50-SAFE (replay) | +$5,087 | -1.99% | not broken |
| COMBO-50/50-PRO (replay) | +$5,022 | -2.32% | not broken |
| HYDRA-MAX-ALPHA-SAFE (replay) | -$397 | -1.18% | not broken |
| HYDRA-MAX-ALPHA-PRO (replay) | -$485 | -1.46% | not broken |
| *the record:* TITAN-ULTRA (funded) | +$11,497 | -3.40% | not broken |
| *the record:* HYDRA-V2-SAFE | -$863 | -1.16% | not broken |

Six sessions say nothing about a rule. They mostly rewarded short sales, so the settings that sell short most did
best, as the record's TITANs did.

## What follows

Nothing is added to the forward record. The two handoffs stay in the repository as received, with this audit. If the
owner still wants any of them followed on paper, that is their decision to make. It would get its own record and
sealed test from the next session, and the record of the ten existing settings stays as it is.
