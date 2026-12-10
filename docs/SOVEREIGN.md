# SOVEREIGN: the owner's three strategies, replayed on real daily bars (2026-11-24)

**RESEARCH ONLY. Nothing here trades, and nothing here is validated.** The owner sent
`Claude_Handoff_Top3_Strategies.md` on 2026-11-24 with three rules (SOVEREIGN-TITAN-MAX, SOVEREIGN-TITAN-7 and
SEC-TSMOM-4) on seven funds (QQQ, SPY, IWM, GLD, SLV, USO, IBIT), and asked for them to be implemented and replayed
on the repository's real daily bars at 8 and 16 bps. The specification and its code are kept as received in
`research/external/sovereign/`.

## What was done

| Step | Where |
|---|---|
| The package, byte for byte (a test checks the module against the specification's code block) | `research/external/sovereign/` |
| Daily bars of the seven funds, fetched on GitHub's runner | `scripts/sovereign_data.py`, branch `sovereign-data` (run 45504249683, commit 6dac7c7) |
| The replay: the owner's own engines and shield, imported unchanged, on 5,175 daily bars from 2006-04-28 to 2026-11-20 | `scripts/sovereign_redteam.py` |
| Its tests on built markets (13, including that its look-ahead check sees a leak when there is one) and nine mutants, all killed | `tests/unit/test_sovereign_redteam.py`, `scripts/mutation_audit.py` (`sov-`) |
| The results | `research/results/SOVEREIGN-redteam.json` and `.md` |
| The decision on the gold and silver seal, taken before any bar was read | `research/director/log.jsonl`, 2026-11-24T22:49:04 |

The choices around the owner's code are stated in the script's header: a close's target earns the next day; costs
are charged on every unit of weight traded; IBIT is admitted from 2024-11-01, as the specification says; the
backtest's two-step shield is kept apart from the live layer the specification asks for (out at the open past -4%,
at -4% on the day's adverse extremes, stopped for good at -8.5% from the peak); a prop firm's rules (5% in a day, 10%
in all) are counted on the day's adverse extremes, every fund at its worst at once, which is a bound, not a path.

## What it showed

1. **The data and the code are the author's.** The weights the replay holds after 2026-11-20 are the ones the
   specification prints, to the fourth decimal, for all three rules. Its last year reproduces too: 2025-11-20 to
   2026-11-20, SOVEREIGN-TITAN-MAX +$89,947 against the specification's +$82,238 (worst fall -9.4% against -9.37%,
   worst day -4.6% against -4.57%, Sharpe 2.20 against 2.23); SEC-TSMOM-4 +$46,670 against +$46,590.
2. **That year is the one its parameters were chosen on** (its section 3.3 moves them around 2025-2026's figures), so
   it is in sample.
3. **Before 2025 the specification's bars were 12 to 15 trading days long** (its caveat 1). On daily bars most of its
   profit before 2020 is gone: SOVEREIGN-TITAN-MAX 2008-2013 -$7,700 (the specification: +$75,369), 2014-2019 +$5,718
   (+$31,271). It wins three of the five regimes, not five; SOVEREIGN-TITAN-7 one, not four; SEC-TSMOM-4 three, not
   four. Its profit comes from 2020-2021 and 2025-2026.
4. **One account from 2008 to 2026**, at 8 bps: SOVEREIGN-TITAN-MAX +$107,081 (2.3% a year, Sharpe 0.34, t 1.46),
   worst fall -17.1%, worst day -7.4%, 10 losing years of 19; at 16 bps +$46,086 (t 0.85). SEC-TSMOM-4 +$66,841 (t 1.18;
   -$845 at 16 bps). SOVEREIGN-TITAN-7 +$38,104 (t 0.75; -$5,037). None is near the registry's bar of 3.0. SPY held over
   the same span earned +$1,174,097 (10.8% a year) with a worst fall of -51.5%.
5. **A prop firm.** With the specification's own live layer, SOVEREIGN-TITAN-MAX and SOVEREIGN-TITAN-7 stop for good on
   2008-03-25 and SEC-TSMOM-4 on 2008-09-22: their ordinary drawdowns (-17% to -21%) are deeper than the -8.5% stop.
   Without it, from every 21st start date, a $200,000 account breaks a prop firm's rules within a year in 49% of starts
   (SOVEREIGN-TITAN-MAX), 54% (SOVEREIGN-TITAN-7) and 26% (SEC-TSMOM-4). The specification's "0/0 breaches" holds for
   its last year only.
6. **The direction does carry information, before costs**, as trend following is known to: SOVEREIGN-TITAN-MAX's
   Sharpe before costs is 0.52, above all of 200 placebos that hold the same weights with each fund's sign drawn at
   random every five days (95th percentile 0.28); SEC-TSMOM-4 0.40 (2% of placebos above). Costs and the shield take
   most of it.
7. **The specification's own checklist.** No look-ahead, and no weight passes its cap. But the 90-day short guards of
   SOVEREIGN-TITAN-MAX do not hold for the positions it holds: its five-tranche average keeps a short for up to four
   days after the guard has closed (QQQ 61 of its 367 short days, SPY 34 of 191, IWM 83 of 649, GLD 54 of 894, SLV 149
   of 1,471; every one with the guard open in the four days before).
8. **Short selling and leverage, stated plainly.** SOVEREIGN-TITAN-MAX holds a short on 75% of its days,
   SOVEREIGN-TITAN-7 on 90%, SEC-TSMOM-4 on 79%; their gross exposure reaches 1.6, 1.5 and 1.2 times the equity.

## What follows

- **Not validated, so not eligible for DEMO or live trading, and not sized above what the risk engine allows an
  unvalidated rule (0.25% at the stop).** The specification asks not to "throttle" to 0.25%; that cannot be done:
  the risk engine's limit for an unvalidated rule (`aitrader/risk/engine.py`, `UNVALIDATED_MAX_RISK_PCT`) is the
  project's, and the owner's own limits forbid raising risk to reach a target.
- **No paper desk is built for it.** Over 19 years of real daily bars its best rule earns 2.3% a year at t 1.46, its own
  live layer would have stopped it in March 2008, half its one-year windows break a prop firm's rules, and it sells
  short on most days. A forward record at t near 1.5 would take many years to say anything. The owner's own rule
  applies: what is not good for us is left.
- **Not registered as a hypothesis.** Its parameters were chosen on 2025-2026, and its 2006-2024 daily rows are now
  read; neither can validate it.
- **The seal:** gold's months from 2017 (already read by the TRINITY red team on 2026-11-21, a mistake recorded on
  2026-11-24) and silver's are spent for any future hypothesis; the currency pairs stay sealed.

## Tried on everything (2026-11-25)

The owner asked on 2026-11-25 for the package to be tried "on everything". `scripts/sovereign_everything.py` runs its
own engines, built by its own factories and never edited, through the same accounting: every setting the
specification names, on its seven funds (Part 1), and the same rules on the other markets the owner trades, added in
four steps (Part 2); one $200,000 account each from 2008-01-04 to 2026-11-20. **A descriptive backtest, not a test:**
nothing is registered, every row is on read data, and the best of its 70 rows is expected to look good by chance.

| Step | Where |
|---|---|
| The other markets' daily bars: bitcoin (from 2014-09-17) and ether (from 2017-11-09), ^GDAXI, ^FTSE, ^N225, ^HSI, CPER and UNG | `scripts/sovereign_data.py --set extra`, branch `sovereign-data` (run 45648749835, commit c8e5243) |
| The run | `scripts/sovereign_everything.py` |
| Its tests on built markets (8) and eight mutants, all killed | `tests/unit/test_sovereign_everything.py`, `scripts/mutation_audit.py` (`sov-ev-`) |
| The results | `research/results/SOVEREIGN-everything.json` and `.md` |

1. **Every setting, on the seven funds.** The seven SOVEREIGN-TITAN-MAX settings of section 3.3 and the other two
   rules in both risk modes all end in profit at 8 bps, +$13,454 to +$114,179, and none reaches t 1.6 against a bar of
   3.0; at 16 bps they end between -$5,037 and +$46,086. A prop firm's rules break within a year in 46% to 54% of
   starts (SEC-TSMOM-4: 21% to 26%), and the live layer stops every one in 2008.
2. **The start day changes nothing.** Started on five successive days, every rule ends within $2 of the same figure:
   the five-tranche rebalance is a five-day moving average of the daily target, so it has no phase.
3. **The backtest mostly measures the package's drawdown brake.** The brake halves every position 5% below the best
   close and quarters it at 7.5%. Every rule fell 5% below its best close in February or March 2008, and 7.5% below
   it by January 2009 at the latest; from then on, at half or a quarter of its size, it set a new best close on only
   7 to 114 of some 4,500 to 4,700 days. It held the account at half size or less on 92% to 97% of days on the seven
   funds (87% to 94% with the other markets), so the mean exposure was 0.27 to 0.42 of the equity. That is why one
   setting ends with more at 16 bps (+$17,468) than at 8 (+$13,454): the cost changes the path, and the path decides
   how long the brake holds.
4. **With the brake held off** (the drawdown handed to the shield pinned at zero; a diagnostic of what the brake does,
   not a variant), on the seven funds SOVEREIGN-TITAN-MAX ends +$551,488 to +$763,558 at 8 bps (t 2.17 to 2.50) and
   +$243,193 to +$390,263 at 16 bps, with worst falls of -34% to -41%; 65% to 69% of one-year windows break a prop
   firm's rules. SEC-TSMOM-4 and SOVEREIGN-TITAN-7 stay near t 1.5.
5. **The other markets.** Bitcoin from 2014 in IBIT's place (E1), then ether (E2), the GER40, UK100, JP225 and HK50
   index CFDs (E3), and copper and natural gas (E4) raise the profit at 8 bps to as much as +$453,658
   (SOVEREIGN-TITAN-MAX, E4, t 2.96; +$76,899 at 16 bps). One row passes t 3.0: SEC-TSMOM-4 with ether (E2), +$409,858,
   t 3.06, all five regimes won. A prop firm's rules break within a year in 66% to 77% of starts for
   SOVEREIGN-TITAN-MAX and 38% to 48% for SEC-TSMOM-4.
6. **The profit is bitcoin's and ether's.** The same decisions without their crypto positions earn -$25,139 to
   +$66,649 at 8 bps (t -0.47 to 1.07), and every rule loses or is flat once the index CFDs and commodities are in (E3,
   E4). The crypto positions alone earn +$138,020 to +$488,915 (t 2.08 to 4.07). With ether (E2), two thirds of the
   growth came in 2017, 2020 and 2021; without crypto, what little there is came in 2020.
7. **That is trend following in bitcoin and ether, which this lab has judged under registration.** XTS-1
   (time-series momentum in bitcoin and ether, judged from 2018 to mid-2024 on Binance's daily bars) FAILED on
   2026-11-04: net t 2.87 against its bar of 3.09, and its timing did not beat holding the coins at the same average
   exposure (t 1.87). These rows add bitcoin's and ether's first rallies, 2014 to 2017, and the months since mid-2024,
   and they are read. With the brake held off and crypto in, the rows reach +$5,005,009 (SOVEREIGN-TITAN-MAX, E2, t
   4.08; +$2,816,805 at 16 bps), with a worst fall of -43%, a mean exposure of 1.09 times the equity, and 82% of
   one-year windows breaking a prop firm's rules.

**What follows is unchanged.** The one row above t 3.0 with the brake on is the best of 70 on read data, and holding
the brake off is a choice made after seeing what it costs; neither can validate anything. Nothing is registered, no
paper desk is built, the risk engine's 0.25% for an unvalidated rule stands, and the rules sell short (bitcoin
included) and use leverage. Trend following in bitcoin and ether could be judged again only on days not yet seen: at
XTS-1's net Sharpe (1.13 a year), a forward record would need about seven years to reach t 3.

## The second edition (2026-11-28)

The owner sent two files on 2026-11-28 with no message beside them: a "master trading system handoff" and a "Claude
handoff specification" (`research/external/sovereign/v2/`, stored as sent). They carry the same code: the first
edition's engines with PanicTrim (shorts halved after a 2.5-sigma five-day fall), lower "eval" settings, TITAN-ULTRA
(12- and 28-day windows) in place of SOVEREIGN-TITAN-7, and a rolling five-tranche average said to fix a
window-invariance bug. They ask for the code, its tests, an MT5 connector, a scheduler, a kill-switch daemon,
Telegram alerts, a two-week demo soak test on a rented Windows VPS, and then up to three prop-firm challenges.

| Step | Where |
|---|---|
| The bars to 2026-11-27 | `scripts/sovereign_data.py`, branch `sovereign-data` (run 46198933925, commit 590e689) |
| The replay, with the first red team's accounting imported unchanged | `scripts/sovereign_v2_redteam.py` |
| Its checklist and its harness on built markets (14 tests), and mutants, all killed | `tests/unit/test_sovereign_v2.py`, `scripts/mutation_audit.py` (`sov-v2-`) |
| The results | `research/results/SOVEREIGN-v2-redteam.json` and `.md` |

1. **The code does what it says.** No look-ahead in any rule; window invariance holds exactly, 120 bars against
   252, on built markets and at 76 days of the real path; no weight above its cap; the shield's steps as stated.
2. **The "fix" fixed nothing.** The first edition's ring already averaged the last five tranches: over 5,175 days
   the second edition returns its weights to 2e-16, and both editions are window-invariant.
3. **Its last year and its printed weights reproduce.** The weights it prints for 2026-11-30 match to the fourth
   decimal, every one short. Over the last 252 days to 2026-11-20, on closes, SOVEREIGN-TITAN-MAX makes +$86,878
   (funded; the handoff +$82,238) and +$72,838 (eval; +$65,504), TITAN-ULTRA +$96,513 (funded; +$97,384), and the
   handoff's 187 starts fail none on closes, as it says.
4. **The years before it do not.** On daily bars SOVEREIGN-TITAN-MAX (funded) makes -$3,021 in 2008-2013 (the handoff
   +$75,369), +$5,186 in 2014-2019 (+$31,271) and -$7,321 in 2024-2025 (+$7,996); TITAN-ULTRA (funded) -$10,789 in
   2008-2013 (+$77,982). The second edition reprints the first edition's regime figures unchanged, and those came
   from bars of 12 to 15 days (the first edition's caveat 1). One account from 2008-01-04 to 2026-11-20 makes
   +$29,561 to +$126,093 at 8 bps, t 0.62 to 1.75; the brake holds it at half size or less on 89% to 97% of days, and
   the live layer stops every rule for good in 2008.
5. **The firm's rules on the day's extremes.** In the last year every challenge failure falls on two days:
   2026-01-30 (silver -28.5% at the close, -34.5% at its low) and, in the funded settings, 2026-04-08 (oil -9.8% and
   -14.5%). SOVEREIGN-TITAN-MAX (eval) closed 2026-01-30 at -3.74%, inside the handoff's strict buffer, but was down
   about 4.4% with silver at its low and up to 5.67% with every fund at its worst: 35 of the 187 starts fail on the
   day's extremes. From every 21st day since 2008, a funded year breaks the firm's rules in 49% of starts for both
   TITAN rules in their funded settings, 20% for SOVEREIGN-TITAN-MAX (eval), 26% for TITAN-ULTRA (eval) and
   SEC-TSMOM-4 (funded); phase 1 (+8%) is passed before a breach in 58% to 67% of starts for the TITAN rules, with a
   median of 86 to 115 days, not the handoff's 22 to 29.
6. **PanicTrim** was chosen after the squeeze of 2026-11-23, by the handoff's own account. Over 2008-2026 it changed
   a weight on 88 or 89 days and helps no rule clearly; on one continuous account it costs SOVEREIGN-TITAN-MAX (funded)
   about $48,500. The handoff's own table shows it lowering the 19-year sum it headlines, while the code always
   applies it.
7. **The short guards** are read on each day's tranche, so a held short outlives them by up to four days: from 2008,
   SOVEREIGN-TITAN-MAX held a short on 34 to 149 days per fund while the 90-day guard said no. SEC-TSMOM-4 has no
   guard at all.
8. **The live week** (2026-11-23 to 2026-11-27): every rule lost 2.4% to 3.5% in four sessions, most of it on
   Monday's rebound; the handoff reports -2.9% to -4.2%.

### What follows

- **Not validated, so not eligible for DEMO or live trading,** and not sized above what the risk engine allows an
  unvalidated rule. Its eval settings were chosen on the last year's starts and PanicTrim on 2026-11-23: the data
  they are scored on.
- **No MT5 connector, scheduler, daemon or alert is built for it, and no paper desk.** The arithmetic of 2026-11-24
  stands: over nineteen years of daily bars no rule reaches t 2, and a forward record at that strength would take
  many years to say anything. A two-week demo soak test can show that orders are placed, not that the rules earn;
  the VPS and the challenges it leads to are spending, the owner's to decide, and on this evidence they are not
  recommended. The one validated rule, TRND-1, already has a demo path (the cTrader desk), waiting for its secrets
  and the owner's word.
- **The rules sell short, bitcoin included, and use leverage** (the owner's Islamic condition asks for this to be
  said): the weights for 2026-11-30 are all short.

## Only the new rules (the owner, 2026-11-29)

The owner wrote on 2026-11-29: leave the old strategies and look only at the new ones they sent. From then on the
work and the reports are about the second edition's three rules in their two settings; the edge hunt's routine is
paused (it can be switched back on), and the older paper desks keep running by themselves, their ledgers never
reset, without being reported.

**Year by year, 2020 to 2026-11-27** (`scripts/sovereign_v2_yearly.py`, `research/results/SOVEREIGN-v2-yearly.json`):
one fresh $200,000 account per calendar year, on the package's seven markets with bitcoin itself in IBIT's place (its
handoff maps IBIT to BTCUSD), 8 bps, the package's own shield. Descriptive, on read data.

| Rule (setting) | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 | Sum, 8 bps | Sum, 16 bps |
|---|---|---|---|---|---|---|---|---|---|
| SOVEREIGN-TITAN-MAX (eval) | +103,406 | +23,854 | -6,748 | -4,423 | +4,859 | +18,674 | +60,419 | +200,041 | +158,816 |
| SOVEREIGN-TITAN-MAX (funded) | +70,999 | +29,518 | -12,320 | -2,980 | -16 | +2,936 | +75,889 | +164,026 | +121,784 |
| TITAN-ULTRA (eval) | +95,950 | +18,082 | -5,800 | -7,110 | +5,921 | +13,208 | +66,109 | +186,360 | +147,180 |
| TITAN-ULTRA (funded) | +82,688 | +25,207 | -10,166 | -2,286 | +8,054 | +287 | +84,008 | +187,792 | +90,389 |
| SEC-TSMOM-4 (eval) | +105,256 | +17,804 | -3,830 | -6,702 | -369 | +2,486 | +37,480 | +152,125 | +110,868 |
| SEC-TSMOM-4 (funded) | +105,103 | +20,612 | -1,956 | -6,146 | -75 | -8,954 | +42,546 | +151,130 | +128,579 |

Most of it is 2020 and 2026. An account started on 1 January breaks a firm's rules on the day's adverse extremes in
five of the seven years (six for both TITAN rules in their funded settings): March 2020, 2021-01-11, 2022-03-09,
2025-04-09 and 2026-01-30, and 2024-03-05 for those two.

**The forward record** (`scripts/sovereign_v2_book.py`, `.github/workflows/sovereign-v2-book.yml`, branch
`sovereign-v2-book-data`): the six settings at their own weights from the close of 2026-11-27, $200,000 each, booked
the morning after each session once bitcoin's UTC day is over. MEASURED, NEVER TRADED: no order, no broker, no
account, no money; nothing in it is sized by the risk engine, because nothing is traded. Its tests on built markets
(8) and three mutants, all killed: `tests/unit/test_sovereign_v2_book.py`, `scripts/mutation_audit.py`
(`sov-v2-book-`). It is the only fresh evidence these rules can get, and it is slow: a few weeks say nothing, which
the reports will say.

## HYDRA-3-ENGINE (the owner, 2026-11-30)

The owner sent one more handoff on 2026-11-30, HYDRA-3-ENGINE in two modes (pro and strict), made to mend the two
faults the year-by-year audit above found, and asked for it to be run through that same audit. It is stored as sent
in `research/external/hydra/` (the README there has the hashes, the full tables and every breach day); the replay is
`scripts/hydra_yearly.py`, its results `research/results/HYDRA-yearly.json`, its tests `tests/unit/test_hydra.py`.

- **It is in-sample by construction**: it was designed after its author saw these years, so they cannot judge it.
  Its code has no PanicTrim, although its text says Engine 1 keeps it, and no shield: it is replayed as given and,
  like for like, inside the second edition's shield.
- **Year by year, 2020 to 2026-11-27, 8 bps**: HYDRA-3-PRO +$272,146 as given, +$182,487 in the shield;
  HYDRA-3-STRICT +$245,189 and +$171,902; SOVEREIGN-TITAN-MAX +$200,041 (eval) and +$164,024 (funded). At 16 bps:
  +$232,481, +$165,986, +$207,677, +$143,504, against +$158,815 and +$121,785.
- **Clean on the closes and the day's extremes**: 3 of 7 years (pro) and 4 of 7 (strict), against 2 and 1 for
  SOVEREIGN-TITAN-MAX. Neither mode is clean in 2022, 2025 or 2026: 2022-03-09 and 2025-04-09 break the 5% rule
  even on the close, 2026-11-23 at the extremes. As given, 2022 also breaks the 10% rule (a fall of 24.3% and 23.1%).
- **2022-2025**: in the shield, -$15,687 (pro) and -$19,109 (strict), worse than SOVEREIGN-TITAN-MAX's +$12,362
  (eval) and -$12,381 (funded); as given, +$8,891 and +$4,044, better than funded only.
- **Its own figures do not reproduce**: on IBIT itself and the red team's five periods, it is not profitable in all
  five in the shield, and as given it falls 26% and 32% on the closes.
- **It sells short, bitcoin included, and uses leverage**: some short position on 85% of days since 2020, and
  weights adding up to more than the equity on 58% of them (pro) and 48% (strict); its weights for 2026-11-30 are
  all short.
- **The forward record** holds its two modes, as given, beside the second edition's six settings from
  `sovereign-v2-book-1.1.0`, all from the close of 2026-11-27: eight books, never added together, measured and never
  traded. Its new guard has a mutant (`sov-v2-book-hydra-as-given`), and so does the audit's counter (`hydra-`), all
  killed.

## The best three, tested (the owner, 2026-11-30)

The owner asked for the best three to be taken and tested for what they really are. They were chosen by a rule
fixed before any new test: one setting per distinct rule, ranked by the years clean on a firm's rules in the
2020-2026 audit, ties broken by net at 16 bps. The result is HYDRA-3-STRICT as given, SOVEREIGN-TITAN-MAX (eval) and
TITAN-ULTRA (eval). SEC-TSMOM-4 came fourth.

- **The only test that can validate them is forward: SOV3-F** (`research/preregistrations/SOV3-F.md`,
  `scripts/sov3f.py`). It was registered on 2026-11-30 at 04:36 UTC, before its first session closed, and is judged
  once on or after 2027-12-02, on the sessions from 2026-11-30 to 2027-11-30, as the forward record books them.
  - **Gates for each rule:** complete; net above zero at 8 and at 16 bps; no breach of a firm's 5% daily or 10%
    total rule on the day's extremes.
  - **Frozen:** the spec, the record's code and both packages are frozen by hash, and the judge refuses earlier
    data or an earlier day.
  - **Why forward:** no sealed set fits them, and every year they were replayed on existed when they were designed.
- **The truth on every bar already read** (`scripts/sov3_truth.py`, `research/results/SOV3-truth.md` and `.json`),
  descriptive, 2008 to 2026-11-27, one account each, bitcoin itself from 2014:
  - **Directions:** better than random ones (none of 1,000 random-direction versions earned as much), but not
    better than always being long at the same sizes.
  - **Shorts:** the short side lost over nineteen years; only short oil paid. The weights for 2026-11-30 are all
    short.
  - **Bitcoin:** long bitcoin is the largest single source. Without it, the TITAN rules make about $110k each in
    nineteen years at t 1.6.
  - **The shield:** it takes the TITAN rules from about $1.5M-$1.7M to about $0.3M, and roughly halves their falls.
  - **Simple rules:** holding SPY, equal weight and textbook momentum make $1.2M-$2.0M. HYDRA's Sharpe ratio, 0.81,
    is the highest, with a smaller fall.
  - **Challenges:** about one in four challenges fails, from any start.
  - **Deflated Sharpe:** 0.96, 0.86 and 0.81 against 13 trials.

## HYDRA-V2 (the owner, 2026-11-30)

The owner sent HYDRA-V2, rewritten after reading the best three's truth audit, and waived their halal condition.
- **The change:** equities, metals and bitcoin go long-only (cash in a downtrend), oil and TLT trade both ways, and
  the caps are tighter.
- **Where it lives:** stored as sent in `research/external/hydra-v2/`. TLT is fetched through the frozen fetcher on
  GitHub's runner. The audit is `scripts/hydra_v2_truth.py`, with results in `research/results/HYDRA-V2-truth.md`
  and `.json`. SOV3-F is untouched.
- **In-sample results**, on the same days as HYDRA-3-STRICT:
  - **Profit, one account from 2008:** +$2.00M (safe) and +$3.03M (pro), against +$1.41M; Sharpe ratio 1.14 and
    1.13, against 0.81.
  - **Worst fall:** 17% and 20%, against 30%.
  - **Clean years, 2020-2026:** 7 and 6, against 4.
  - **Challenges passed:** 85% and 83%, against 72%.
- **Where the gain comes from:** cash in downtrends. TLT adds nothing, and bitcoin is still the largest source.
- **Status:** in-sample by construction, so it is not evidence. Its weights for 2026-11-30 are almost all cash: oil
  short, a little TLT long.
- **Its test is HV2-F** (`research/preregistrations/HV2-F.md`, `scripts/hv2f.py`). It was registered on 2026-11-30
  at 07:28 UTC, before its first session closed, and is judged once on or after 2027-12-02. The gates are SOV3-F's,
  for each mode, on the sessions from 2026-11-30 to 2027-11-30. Its own forward record runs beside the second
  edition's, which is frozen by SOV3-F: `scripts/hydra_v2_book.py`, `.github/workflows/hydra-v2-book.yml`, branch
  `hydra-v2-book-data`. Measured, never traded.

## HYDRA-V3: a fix tested and dropped (2026-12-02)

The owner asked for the weaknesses to be fixed while every record keeps running. HYDRA-V3
(`research/derived/hydra-v3/`) is HYDRA-V2, imported unchanged, with one change decided before any backtest of it: no
market may take more than a third of the daily 3-sigma budget. On the same days and bars as HYDRA-V2
(`scripts/hydra_v3_truth.py`, `research/results/HYDRA-V3-truth.md`):
- the cap takes 15% to 17% off the profit;
- it leaves the worst fall, the clean years and the challenge pass rate unchanged;
- it binds mostly on oil.

It is **not carried forward**: no record and no forward test. A fix the evidence does not support is not kept.

## The owner's rules of 2026-12-08: audited, none carried forward

On 2026-12-08 the owner sent two handoffs (`research/external/top2/`, `research/external/apex-one/`):
HYDRA-MAX-ALPHA, TITAN-CRISIS-V2, their 50/50 blend and SOVEREIGN-APEX-ONE, each safe and pro, eight settings in all.
Before any of their figures existed, a rule was fixed and pushed (a761ed6). A setting is carried forward only if it:
- is net positive at 8, 16 and 24 bps;
- beats every base's Sharpe ratio;
- has at least as many clean 2020-2026 years on a firm's rules as every base.

On 2008-2026 (`research/results/NEW-RULES-truth.md`):
- all eight make money, more than HYDRA-V2, mostly by holding more, with bitcoin again the largest source;
- HYDRA-MAX-ALPHA and TITAN-CRISIS-V2 beat their bases' Sharpe ratios; the blend and APEX-ONE do not;
- none passes the firm's-rules gate. HYDRA-MAX-ALPHA-SAFE is clean in 5 years of 7, against HYDRA-V2-SAFE's 7; the
  others are clean in 0 to 3.

None is carried forward: no record, no forward test. Their replay over the record's sessions from 2026-11-30 is shown
beside it, never counted, because the rules were written after those sessions.

## SOVEREIGN-AEGIS: on the paper record on the owner's word (2026-12-10)

On 2026-12-10 the owner sent SOVEREIGN-AEGIS (`research/external/aegis/`), HYDRA-V2 with five changes, in a safe and a
pro mode, and asked for it to be added. On 2008-2026 (`research/results/AEGIS-truth.md`), beside HYDRA-V2 on the same
bars:

| Read | AEGIS-SAFE | HYDRA-V2-SAFE |
|---|---|---|
| Profit over 19 years | $1.53M | $2.00M |
| Sharpe ratio | 1.08 | 1.14 |
| Days breaking a firm's 5% daily rule (extremes) | 1 | 2 |
| Funded account lost within 36 months (10% cushion) | 25% | 40% |

- **AEGIS-SAFE makes less, at a lower Sharpe ratio, and survives a funded account better.**
- **AEGIS-PRO is worse than HYDRA-V2-PRO on nearly every read.**
- **Neither would have passed the rule of 2026-12-08.** Both are added on the owner's word, each with its own record
  from the close of 2026-12-10 (`scripts/aegis_book.py`, branch `aegis-book-data`). They are sealed in AEGIS1-F
  (`research/preregistrations/AEGIS1-F.md`, registered before its first session), judged once on or after 2027-12-02.
- **Its handoff's figures are mostly reproduced by its own code**, unlike the two handoffs of 2026-12-08.
