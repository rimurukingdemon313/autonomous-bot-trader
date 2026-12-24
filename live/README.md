# MT5 demo executor (FTMO or Exness demo)

**بالعربي:** بوت يربط سجل ورقي واحد بحساب تجريبي (Demo) على MT5، سواء FTMO أو Exness. يقرا أوزان السجل الورقي من GitHub،
وينفّذها على الحساب التجريبي مرة وحدة لكل جلسة، ويسجّل السبريد والتبييت الحقيقيين حتى نقارن ويّا السجل الورقي.
يرفض أي حساب مو Demo. وإذا وصلت الخسارة 3.8% باليوم أو 8% كلياً، يسكّر كل الصفقات ويوقف.
وإذا انشغّل `--broker-sl on`، كل صفقة تنفتح ووقف خسارتها (Stop Loss) بداخل أمر الفتح نفسه، وإذا ما ظهر عند الوسيط خلال 45 ثانية
تنغلق. ويراقب الرصيد المغلق ويّا الإكوتي، لأن بعض الشركات تحسب الصفقات المغلقة بس. و`--day-start`
يحدد وكت بداية اليوم اللي يتصفّر بيه حد الخسارة اليومي (لحساب FundingPips: `ny-close`، لأن يومهم يبدي 00:00 بتوقيت
منصتهم، 22:00 UTC بالشتاء و21:00 UTC بالصيف، يعني قبل منتصف ليل براغ بساعة).
وقبل الويكند والعطل يقرّب الستوبات ويصغّر المراكز إذا لازم، لأن فجوة الافتتاح تطفر فوك الستوب. كل مجلد لحساب واحد
بس، وتشغيلة وحدة بنفس الوكت. والحساب اللي مو Demo ما ينفتح إلا إذا الأمر نفسه سمّاه بالرمز الخاص بيه (`--live-account`).

`live/mt5_ftmo_executor.py` follows **one** paper record's daily weights on an MT5 **demo** account, so that the
real spread, swap and commission can be measured against the paper record. It decides nothing about the market: the
paper record on GitHub is the only place a position size is decided, and this executor may only scale it down or
refuse.

Built from the owner's handoff, stored as received in
[research/external/ftmo-mt5/](../research/external/ftmo-mt5/FTMO_MT5_VPS_BOT_HANDOFF.md). Its file names, strategy
choice, demo lock, kill-switch levels, drawdown shield, symbol map and log are kept; what had to change is listed
below.

## What it does, every 15 minutes

1. **Demo, from two signals.** The trade server the terminal is logged in to must name a demo server (contain
   `demo` or `trial`, as FTMO's `FTMO-Demo...` and Exness's `Exness-MT5Trial...` do, and neither `live` nor `real`,
   so `Exness-MT5Real...` is refused), and the broker's own account record must say `ACCOUNT_TRADE_MODE_DEMO`.
   Checked when the run starts, after connecting, before orders are built and before every order is sent. Missing
   evidence stops the run; a contradiction also writes a halt that only a person can clear. A balance or an equity of
   0, which a terminal can show just after it starts, is no reading (1.12.0). An account that is not a demo is traded
   only when the run names it: see below.
2. **Kill switches**, tighter than FTMO's own 5% and 10%:
   - **daily**: equity at or below the day's reference less 3.8% of the initial balance closes every position on
     the account and stops for the rest of the FTMO day (it resets at midnight, Prague time, or when `--day-start`
     says). The reference is the highest of the day's first balance and equity, the previous day's last reading and
     both at the very moment the day began (1.12.0, below);
   - **total**: equity at or below 92% of the initial balance closes everything and stops until a person deletes
     `ftmo_halt.json`.

   A kill switch finishes (1.11.0): a close that is refused, gets no answer or cannot be checked does not keep the
   others open. It is asked again once the broker's list has been read again, up to five times and for two minutes in
   one run, and the next run goes on (`STILL OPEN` in the status). It does not wait for a file that cannot be
   written, and a limit reached between two orders of a rebalance closes everything in that same run. An account or
   a position list that cannot be read is asked for five times before a run gives up. A symbol with no price (a
   quote of 0) stays open alone until it has one, and an unexpected error at one close is noted, not passed on.
3. **Rebalance**, once per paper session, between **15:00 and 19:30 UTC, Monday to Friday** (inside the US session
   in winter and summer), once the record has booked the newest session. Target = equity x the record's weight x
   the shield (x0.5 from 5% below the initial balance, x0.25 from 7.5%). Lots are rounded toward less exposure;
   changes under $250 are left alone. Everything that closes goes first, the profits before the losses. A close that
   is refused, or a market held or wanted that has no quote, is tried again by the next runs of the window (1.11.0);
   an opening that is refused is not. A close filled in part is not done yet: the next run closes the rest before
   the other side is opened. An opening filled in part keeps its stop, the rest of its order is taken off the
   broker's book, and the next runs of the window ask for what is missing (1.12.0). Nothing is planned while an
   earlier order of the bot is still on that book, while the terminal is not connected, or while a position seen
   before is missing from the broker's list without a deal that closed it: a terminal that has just started can show
   an empty list, and the book would be opened twice. (If it is really gone, take `held` out of `ftmo_state.json`.)
   A record that goes back to an older session than the last one traded, because a close was withdrawn at its source,
   is not traded: positions are held until it has caught up (1.13.0).

| Strategy (`--strategy`) | Record read |
|---|---|
| `AEGIS_SAFE` (default), `AEGIS_PRO` | `aegis-book-data/book.json` |
| `HYDRA_V2_SAFE`, `HYDRA_V2_PRO` | `hydra-v2-book-data/book.json` |
| `TITAN_MAX_EVAL`, `TITAN_MAX_FUNDED`, `TITAN_ULTRA_EVAL`, `TITAN_ULTRA_FUNDED`, `SEC_TSMOM4_EVAL`, `SEC_TSMOM4_FUNDED`, `HYDRA3_PRO`, `HYDRA3_STRICT` | `sovereign-v2-book-data/book.json` (its weights already carry that record's own shield) |

**More than one account.** Each demo account runs its own bot with `--account NAME` (letters, digits, `-`, `_`):
its state, halt, journal and log live in `live/accounts/NAME/`, so its kill switches and its strategy lock are its
own, and `live/accounts/NAME/terminal.txt` (one line, the path of that account's `terminal64.exe`) names the MT5
it connects to. `setup_ftmo_vps.bat TITAN_MAX_FUNDED demo2 "C:\MT5 demo2\terminal64.exe"` sets one up with its own
scheduled task (`FTMO_Demo_Bot_demo2`); the hourly log sync copies every account, each in its own folder. A
terminal installed with `/portable` keeps its saved login in its own folder: add `portable` as a fourth argument
(it becomes a second line of `terminal.txt`), so a closed terminal is reopened in portable mode and logged in.

An unknown name is refused, never replaced by the default. One account follows one strategy: a run for another
strategy is refused after the kill switches, which it checks with the account's own profile, and it never
stores the profile it named (1.8.1).

**One folder, one account, one run (1.12.0).** The first run a folder accepts writes `ftmo_account.json`: a salted hash
of the account's number, never the number. From then on, a terminal that is logged in to any other account stops the
run before a position is read (a kill switch would close that account's trades), without a halt, so the bot goes on by
itself once the right account is back. A second folder of the same copy is refused an account that has one. And while
one run works on an account, a second one does nothing and says so: two at once would each open what the record asks
for. That lock is the system's own, so a run that dies lets go of it. A run ends itself after 13 minutes, also when it
hangs inside a call to MT5 (`ftmo_hang.txt` then says where), and one that still holds the account after 14 is not waited
for.

**An account that is not a demo (1.12.0, the owner, 2026-12-22).** Refused by default, whatever it is. A prop firm's
server name may hold neither `demo` nor `trial`, so a run can name one account:

1. `python live\mt5_ftmo_executor.py --account NAME --lock-account` gives the folder to the account the terminal is
   logged in to and prints its token, such as `real-3f9c...`: what the broker calls the account (`demo`, `contest` or
   `real`) and a fingerprint of its number and server. It sends nothing.
2. `--live-account TOKEN` on the bot's command trades that account and no other. The token is compared whole, at every
   point where the demo signals are; another number, server or kind of account is refused. Nothing keeps the flag: a
   run without it trades a demo only. An account that is a demo by both signals refuses it, so no demo's task carries it.
   Such an account opens its whole book or nothing (1.13.0): with no symbol for one of the book's markets, even one the
   blend holds at zero today, or while the firm has one disabled, nothing is opened or added to and the run says which
   one. What only reduces another market is still sent; a position in the missing one stays, with its stop. `--dry-run`
   says it beforehand.

`ALLOW_LIVE_ACCOUNT` stays `False`, and the build still refuses to run if it is edited. The status of such a run begins
with `LIVE ACCOUNT, not a demo`.

**AEGIS_SAFE profiles (1.4.0).** `--profile phase1|phase2|funded`, or the one word in that account's
`profile.txt` (`live/accounts/NAME/profile.txt`, or `live/profile.txt` for the first account), sets an AEGIS_SAFE
account's fixed size and its own protections. Other strategies refuse a profile, and an unknown word is refused.

| profile | weights | drawdown throttle (from the initial balance) | daily stop | total stop | target lock |
|---|---|---|---|---|---|
| phase1 | 1.60x | TightGuard: 0.70x at -2.5%, 0.45x at -4.2%, 0.20x at -5.8% | -3.4% | -7.5% | +8% |
| phase2 | 1.35x | TightGuard: 0.70x at -2.5%, 0.45x at -4.2%, 0.20x at -5.8% | -3.4% | -7.5% | +5% |
| funded | 0.80x | 0.75x at -4.0%, 0.50x at -5.5%, 0.25x at -7.5% | -3.4% | -7.5% | none |

TightGuard (1.6.0, the owner's, first written on the VPS session's `aegis-profiles` branch) replaced phase1's and
phase2's first throttle (0.65x at -5.0%, 0.35x at -6.8%); it only scales down earlier and further. An account
keeps its profile: a run that names none (a lost `profile.txt`, a forgotten `--profile`) uses the one stored in
its state, never the looser default stops, and naming another profile switches it, journaled; the stops on the broker's
server then move to its floor in that same run, before the closed balance is judged by them (1.13.0). An unknown stored
profile stops the run. The funded profile trades at 0.80x since 1.7.0 (the owner, 2026-12-16): in the twelve-month
bootstrap of `research/results/AEGIS-CHALLENGE` it lost the account in 3% of years against 8-11% at 1.00x, for a
median return about 1-2 points lower. A profile always trades TLT and IWM at zero and never moves their weight
elsewhere. The multiplier is chosen by the
operator for the whole phase; the account's results can only throttle or stop it, never raise it.

**Target lock (1.5.0).** In phase1 and phase2 the bot checks the target on every run (every 15 minutes, inside the
rebalance window or not). Once equity reaches the initial balance plus the target plus 0.2% (room for the cost of
closing), it closes every position on the account, writes a `target` halt and stops: a reached target is never given
back, and the closed balance shows it. The halt never clears by itself. The next phase is a new account (a new
folder, a fresh state); clearing the halt on the same state only fires the lock again. A firm's minimum number of
trading days is not checked by the bot: read the firm's rules before buying.

Why these numbers and not others: `research/results/AEGIS-CHALLENGE/README.md`.

**FundingPips blend (1.8.0).** `--strategy AEGIS_HYDRA_BLEND --profile fp_phase1|fp_phase2|fp_phase1_balanced|`
`fp_phase2_balanced|fp_funded_fast|fp_funded_safe` (or the profile's word in `profile.txt`): the owner's FundingPips 2-Step Standard family (2026-12-17; the firm's
own limits are 5% a day and 10% static). Its weights are half AEGIS_SAFE's and half HYDRA_V2_SAFE's record weights,
on QQQ, SPY, GLD, SLV, USO and bitcoin; TLT and IWM are zero and never moved onto another market. Both records are
read: if they have booked different sessions, or either is not fresh, nothing is traded and positions are held. The
blend trades only under one of its own profiles; the AEGIS_SAFE profiles are refused with it, and its profiles
with any other strategy.

| profile | multiplier | PLock (latched) | drawdown guard (from the initial balance) | daily stop | total stop | target lock |
|---|---|---|---|---|---|---|
| fp_phase1 | 3.00x | 1.50x from +6.0% | 0.75x at -3.2%, 0.55x at -5.2%, 0.35x at -7.2% | -4.3% | -9.4% | +8% (at +8.2%) |
| fp_phase2 | 2.50x | 1.30x from +3.5% | 0.75x at -3.2%, 0.55x at -5.2%, 0.35x at -7.2% | -4.3% | -9.4% | +5% (at +5.2%) |
| fp_phase1_balanced | 1.80x | 1.50x from +6.0% | 0.75x at -3.2%, 0.55x at -5.2%, 0.35x at -7.2% | -4.3% | -9.4% | +8% (at +8.2%) |
| fp_phase2_balanced | 1.30x | 1.00x from +3.5% | 0.75x at -3.2%, 0.55x at -5.2%, 0.35x at -7.2% | -4.3% | -9.4% | +5% (at +5.2%) |
| cti_phase1 | 1.80x | 1.50x from +6.0% | 0.75x at -3.2%, 0.55x at -5.2%, 0.35x at -7.2% | -4.3% | -9.4% | +10% (at +10.2%) |
| cti_phase2 | 1.30x | 1.00x from +3.5% | 0.75x at -3.2%, 0.55x at -5.2%, 0.35x at -7.2% | -4.3% | -9.4% | +5% (at +5.2%) |
| fp_funded_fast | 1.20x | none | 0.65x at -5.0%, 0.45x at -7.0% | -4.3% | -9.4% | none |
| fp_funded_safe | 1.00x | none | 0.65x at -5.0%, 0.45x at -7.0% | -4.3% | -9.4% | none |
| bf_phase1 | 1.35x | 1.10x from +6.0% | TightGuard: 0.70x at -2.5%, 0.45x at -4.2%, 0.20x at -5.8% | -3.4% | -7.5% | +8% (at +8.2%) |
| bf_phase2 | 1.05x | 0.80x from +3.5% | TightGuard | -3.4% | -7.5% | +5% (at +5.2%) |
| bf_funded | 0.80x | none | TightGuard | -3.4% | -7.5% | none |

The balanced pair (1.9.0, the owner, 2026-12-18) is meant for a paid challenge, after a demo run: each is its
phase's profile with a lower multiplier and a PLock size below that multiplier (1.30x would have locked
fp_phase2_balanced at its own size, doing nothing); everything else is that profile's, by construction.

The CTI pair (1.11.0, the owner, 2026-12-22) is the balanced pair with City Traders Imperium's 2-Step targets, 10% then
5%: under an 8% target the bot would stop, and call the phase passed, two points short. The other firms' profiles are
unchanged.

The `bf_` profiles (1.12.0, the owner, 2026-12-22) are a preset for BrightFunded's 2-Step, whose limits are 4% a day and
8% static. No account uses them unless `--profile` names one.

**A firm's preset brings its settings (1.12.0).** Under `cti_phase1` and `cti_phase2` an account that has none of its own
gets `--broker-sl on` and `--day-start ny-close,utc+2`; under the `bf_` profiles, `--broker-sl on` and `prague`. A run
that names a setting decides, and what the account has stored is kept. An account that begins on a default nobody named
says so in its status (`ON DEFAULTS NOBODY NAMED`).

The multiplier only ever comes down from the profile's own:

- **PLock** latches on the first run (every 15 minutes) that sees equity at or above its level, journaled, and holds
  for the rest of the phase: falling back below the level never restores the larger size, which would raise risk
  after a loss. The lower size is traded from the next rebalance.
- **The volatility ceiling** (every fp profile, the funded ones included, since it can only lower the size): at each
  rebalance, pvol is the standard deviation (n-1) of the last 20 daily returns of the base blend, that is the
  weights about to be held, before any multiplier, applied to the account's own MT5 daily closes (D1, read from
  position 1, so the bar still forming is never used) on the days all of its markets have a completed bar. If
  multiplier x pvol is above 1.45%, the multiplier becomes 1.45% / pvol. It measures the position about to be held,
  not the different one held a month ago. With fewer than 20 such returns, a market with no symbol, or bars that
  cannot be read or end more than a week ago (1.12.0), the multiplier is at most 1.00x, and the log's notes say why.
  MT5 loads daily history on demand:
  if a dry run says the bars cannot be read, open a D1 chart of each symbol once.
- The drawdown guard and the stops then apply as for the other profiles.

A blend's paper columns in the CSV stay empty: no single paper record matches it. One account follows one strategy,
so an account started with AEGIS_SAFE refuses the blend: a challenge is a fresh demo account in its own folder.

What these numbers did on history (in-sample, both strategies were designed after seeing those years):
`research/results/FP-BLEND/README.md`.

**Broker-side stops (1.10.0, the owner, 2026-12-21).** `--broker-sl on` gives every open position on the account,
the bot's and any other, a stop loss held on the broker's server, as City Traders Imperium requires within 60 seconds
of each trade. Off by default. The account keeps the setting like its profile: a run that does not name it keeps the
stored one, `--broker-sl off` turns it off, a run for another strategy never changes it, and a change is journaled.

- **Where.** Position i's stop sits d_i = k x vol_i from the price it would close at (the bid for a long, the ask
  for a short), vol_i being its symbol's daily volatility (the standard deviation of its last 20 daily returns, from
  the account's own D1 closes). k is chosen so that if every stop were reached together, the account would land on
  the nearer of today's floor and the total floor, never below them (a price gap can still jump a stop). Without 20
  returns for every symbol, every position gets the same distance. No stop is further than 50% of the price or
  nearer than the broker's stop level; each is rounded to the tick toward the price.
- **When.** Inside the opening order itself (1.11.0), so a position is never without its stop, not even after a lost
  answer or a power cut. The stops already there first make room for the new ones. Before anything else is sent, the
  new position is looked for on the broker's list with its stop, every second for up to 45 seconds from its order;
  the journal (`opened`) and the log's `orders` keep both times (`answered`, `stop_seen`, `stop_after_s`). A position
  found without a stop on any run, inside the rebalance window or not, one opened by hand included, gets one the same
  way. Every stop moves to its level around each rebalance and on the first run of each trading day; one within 1% of
  its distance stays. A refresh that leaves a stop where it was (a market in its daily break, or closed) is done
  again an hour later.
- **A position the broker shows without a stop** (it took the order but not the stop inside it) gets a request of its
  own. An unanswered request is not repeated blindly: the list is read again, and only while it still shows no stop is
  a new one sent. A stop refused three times, or still missing after 45 seconds, closes the position (`NO STOP, CLOSED`
  in the status and the log), and nothing more is opened in that session. A position left without a stop, because its
  market is closed, its price cannot be read or its close failed, is named `UNPROTECTED`.
- **An order the broker refuses because of its stop** (10016) opens nothing and is never sent again without one; the
  next runs of the window try it again.
- **A request to move a stop whose answer is lost** (no reply, or a timeout, a processing error or no connection:
  10008, 10011, 10012, 10031) is not sent again: the broker's list is read, and whatever stop it shows stays until the
  next run. The journal records it as `stop_unknown`.
- **The cost.** One position's stop can be reached on its own while the account is still above its floor: that
  position is closed, and the next rebalance opens it again if the record still holds it. The kill switches are
  unchanged and still close everything at the floor.

**Before a weekend or a holiday (1.12.0, the audit of 2026-12-22).** An opening gap jumps a stop. So, with `--broker-sl on`,
around a closure (a weekend, Good Friday, Christmas and New Year's Day):

- the stops share 3.5% of the initial balance instead of 4.3% (the same part of any other profile's daily stop),
  measured from the higher of the balance and the equity the closure is entered with; the last day's own floor holds as
  well. They move from 16:30 UTC on that day, and once more in its last hour, when the markets can still take them.
  Until the closure is over a stop only moves toward the price, so bitcoin's, which trades on, never costs more than was
  counted on the last evening;
- the last rebalance keeps the book small enough for a bad gap to end above the kill floor: 2.2 times each position's
  value x its market's daily volatility, all of them against the book. The worst weekend since 2008 took 2.1 times that
  sum by one count (6 May 2019) and 2.3 by another (5 August 2024); a book cut to fit then loses 4.5%, still inside a
  firm's 5%. The next rebalance sizes the book as usual;
- the closed balance is held against the floor of the day after the closure as well, while profits can still be banked;
- a market that is shut is asked once a day, not every hour.

Two replays of phase 1 (in-sample, overlapping starts) say what this is worth. On daily bars of 2008-2026, with every
market at its worst of the day at the same time, 0.2% and 3.5% of the starts (2008-2019 and 2020-2026) crossed a firm's 5%
in a day or 10% in all on equity without these rules, and none did with them; the 10% target was reached as often (83.8%
and 77.8% without, 83.6% and 81.4% with). In a replay of this file's own code on 108 monthly starts of 2008-2025 they
changed no result: no start crossed a firm's line with them or without. There they cut the size before 6 to 11% of the
closures and cost about $360 a year on a funded $100,000. They are insurance against a gap worse than any in those years.

**The closed balance (1.11.0, the audit of 2026-12-22).** Some firms count their limits on closed trades: City Traders
Imperium's own pages say its 5% and 10% are measured on the balance, not on open profit or loss. Equity can then be
well while the closed balance is not, because losses get closed while profits stay open. Three rules keep it inside:

- a reduction closes the most profitable ticket first, and every closing sends the profits before the losses;
- the closed balance has its own floors, as far below the day's first closed balance and the initial balance as the
  kill switches are;
- before each rebalance, and on every run, the lowest it could go is worked out: every losing position closed at its
  stop (at its price now, between rebalances, when it has none), every winner still open. If that is more than 0.3%
  of the initial balance past the floor (0.4% between rebalances), the whole book is closed, the winners first and
  the losers only once no winner is left, and the next rebalance opens it again at the record's sizes (`BANK` in the
  log, `BANKED` in the status; no halt is written). From then on the closed balance is the equity.

Replayed on 2008-2026 daily bars with the balanced pair and the broker stops (in-sample, overlapping starts), about 8%
and 13% of phase 1 attempts (2008-2019 and 2020-2026) would have broken a firm's limits on the closed balance without
these rules, and under 1% with them, for about two banked books a year. A second replay ran this file's own code on
72 monthly starts of phase 1, without swap, with looks inside each day and in the nightly break: 6 of the 72 broke
the closed balance without the rules and 1 with them (the opening gap of 24 August 2015), for about three banked
books a year. The case it left open, bitcoin's stops alone on a weekend while the winners' markets are shut, is what the
rules before a closure (above) are for. While the winners' markets are shut nothing is banked: over a closure, and for
the hour a market in its nightly break is given to take its new stop.

**The trading day's start (1.10.0).** `--day-start` says when the account's day begins, which is when the daily
stop's reference resets and a daily halt expires: `prague` (midnight in Prague, CET or CEST: the default, as FTMO
counts), `ny-close` (17:00 in New York, which is midnight on a broker server at GMT+2, GMT+3 while New York is on
summer time) or a fixed offset all year, `utc+H`, `utc-H` or `utc+H:MM` (`utc+2` for "00:00 GMT+2"). The account
keeps it like its profile; an unknown value is refused, never replaced by Prague's.

**Several day starts (1.12.0).** `--day-start ny-close,utc+2` follows both: each has its own reference, the higher floor
counts at every moment, and a daily halt lasts until both have passed. In winter they are one moment. From mid-March to
early November they are an hour apart (21:00 and 22:00 UTC), and a firm that writes "00:00 GMT+2" may mean either: with
both, neither reading can be broken. CTI's preset uses it.

**The moment the day begins (1.12.0).** The firm counts from the balance and equity of that moment; a run comes up to 15
minutes later, or hours later if the server was down. The first run of a day therefore works both out again from the
broker's own records: every deal since is taken back, and every position is priced at the last one-minute close before
that moment. It is believed only when the same sum for the last reading before the day began gives what was read then,
and it can only raise the reference. The journal keeps it (`day_start`), or says why it could not be told (`unknown`):
the readings on both sides then count alone, as before.

A FundingPips account runs with `--day-start ny-close`. FundingPips' help centre puts its daily loss reset at 00:00
platform time, UTC+2 in winter and UTC+3 in summer: 22:00 and 21:00 UTC, an hour before Prague's midnight all year.
Under `prague` the bot would judge that hour against the previous day's reference and start its own day an hour late.
`ny-close` follows the US summer-time dates; in the weeks where the US and EU dates differ, the countdown on the
firm's dashboard is the authority.

**Symbols.** Each market takes the first name the account has and may trade: FTMO's (`US100.cash`, `US500.cash`,
`US2000.cash`, `XAUUSD`, `XAGUSD`, `USOIL.cash`, `BTCUSD`), then Exness Standard's (`USTECm`/`NAS100m`, `US500m`,
`US2000m`, `XAUUSDm`, `XAGUSDm`, `USOILm`, `BTCUSDm`), then other firms' (`US100`, `NDX100`, `SP500`, and `XTIUSD` for oil,
as City Traders Imperium lists it; 1.12.0; and `XAU/USD`, `XAG/USD`, `WTI/USD`, `BTC/USD`, 1.13.0). A market with no such symbol (TLT everywhere; US2000 where absent) is skipped
and named in the log and, when the record wants it, in the status (`NOT TRADED`); its weight is never moved onto another
market.

A broker with names of its own needs no change of code (1.12.0): put `symbols.txt` in the account's folder, one market a
line, such as `USO=XTIUSD.r` or `QQQ=USTEC.r`. A market named there has that symbol only. **Before a new account's first
trade, run `--dry-run` inside the window and read its notes:** a market it names as `not traded: no such symbol` is not
in the book (a demo goes on without it, any other account does not trade at all).

## Install on the Windows VPS

1. The broker's own MT5 (FTMO's, or Exness's from the Exness site), logged in to the **demo** account with *Save
   password* ticked, **Algo Trading** on.
2. 64-bit Python 3.11 from python.org, with *Add python.exe to PATH* ticked. Only the `MetaTrader5` package is
   needed: the bot reads the record's weights rather than recomputing them, so yfinance, pandas and numpy are not.
3. Git for Windows, then `git clone https://github.com/rimurukingdemon313/autonomous-bot-trader` (a ZIP download
   works too, but then the logs cannot be synced).
4. Double-click `live\setup_ftmo_vps.bat` (or run it with a strategy name, e.g. `setup_ftmo_vps.bat HYDRA_V2_SAFE`).
   It installs the `MetaTrader5` package, schedules the bot every 15 minutes, schedules the hourly log sync (when
   Git is there; GitHub may ask to sign in once, in a browser), and runs a **dry run** that reads the account and the
   record, prints the plan, and sends nothing.
5. Close the Remote Desktop window; do not sign out (the tasks run while the user is logged on).

**Keeping MT5 open.** Each 15-minute run connects with `MetaTrader5.initialize()`, which starts the terminal if it
was closed; the saved password logs it back in. After a VPS restart, one Remote Desktop login starts the tasks again.
With more than one MT5 installed, run the bot with `--terminal "C:\...\terminal64.exe"` to name the right one.

**Logs on GitHub.** `live/sync_logs.py` copies the files below (never a password or an account number) to the
`vps-logs` branch, in its own worktree (`live/_vps_logs`), and pushes that branch only: main and the paper records
are never touched. The repository is public, so the logs are public.

Stop it: `schtasks /Delete /TN "FTMO_Demo_Bot" /F`. Try it by hand: `python live\mt5_ftmo_executor.py --dry-run`.

## Files it writes next to itself (never committed)

| File | What |
|---|---|
| `ftmo_demo_log.csv` | one row per rebalance, kill, banked book (`BANK`) or change of broker stops (`STOPS`): balance, equity, scale, each order's bid, ask, spread, fill, slippage and latency, swap and commission paid so far, the paper record's equity and both returns since the demo started |
| `ftmo_journal.jsonl` | every intent (written before its order), result, unknown outcome and reconciliation, every broker stop sent and its answer, and every change of profile or setting, each with the time it was written (`utc`), append-only |
| `ftmo_state.json`, `ftmo_state.bak.json` | the initial balance, the day's reference and first closed balance, the session last executed, the account's profile and settings (broker stops, day start). The second is a copy: each is flushed to the disk before it takes the old one's place, so a power cut leaves one of them whole, and a damaged or missing state is taken from the copy (`state_restored` in the journal) |
| `ftmo_start.json` | the account's first run, written once: its initial balance and strategy. With both files above gone, the initial balance still comes from here, never from the account a second time: after a loss that would move the total floor below the firm's. Only deleting all three starts an account over |
| `ftmo_account.json` | whose folder this is (1.12.0): a salted hash of the account's number. Never synced to GitHub. Deleting it gives the folder to the account of the next run |
| `ftmo_run.lock` | held by the run that is working (1.12.0); its time is when that run began |
| `ftmo_hang.txt` | empty, unless a run hung inside MT5 and was ended (1.12.0): then where it hung |
| `ftmo_halt.json` | present = halted. A daily halt expires when the account's next trading day starts (Prague midnight unless `--day-start` says otherwise); a total or demo-check halt stays until a person deletes it |
| `ftmo_last_run.txt` | the last run's time and status, to see that it is alive |

## What changed from the handoff, and why

| The handoff | What would happen | This build |
|---|---|---|
| imports `strategies.sovereign_aegis` and `strategies.hydra_v2` | there is no `strategies` package at the repository root: the bot stops at its first line | reads the paper record's own published weights: the demo holds exactly the record's positions, and the strategy is computed in one place only |
| daily stop measured from the equity at the first run of each UTC day | run once a day, the day starts at every run, so the daily loss is always 0% and the stop can never fire | FTMO's Prague day, a reference that carries the previous day's last reading, and a check every 15 minutes |
| `positions_get() or []` | an unreadable position list is taken as empty, and a full second set of positions is opened | an unreadable list stops the run |
| `order_send` results never read | a rejected or lost order is logged as done | every result is read; an unknown outcome stops the run, is never resent, and is settled from the broker's own records; each intent is saved before its order |
| reductions sent as opposite orders without a ticket | on a hedging account (how prop-firm MT5 accounts run) that opens a second, opposite position instead of reducing, and both pay swap | a reduction closes part of the position by its ticket |
| `schtasks /ST 22:15`, Monday to Friday | Task Scheduler reads the VPS's local time, not UTC; and in winter 22:00-23:00 UTC is the CME futures' daily break, which CFDs on indices, oil and metals are priced from | runs every 15 minutes; rebalances only 15:00-19:30 UTC |
| the setup's "dry verification" runs the real bot | it trades at install time, whatever the hour | `--dry-run` sends nothing and writes nothing |
| an unknown `BOT_STRATEGY` silently becomes AEGIS | a typo trades a strategy nobody chose | refused |
| TLT falls back to `US10Y.cash` or `TNOTE` | a 10-year note future is traded as if it were a 20-year bond fund | no stand-in: a missing TLT is skipped and reported |
| demo checked once, from `trade_mode` only | one signal, at one point | two signals at four points |
| spread, swap paid and the gap to the paper record promised | the code logged none of them | all logged (above) |
| `ALLOW_LIVE_ACCOUNT = True` unlocks live | an edited constant trades real money | this build refuses to run if it is ever True; an account that is not a demo is traded only by a run that names it (`--live-account`) |

## What this is not

A demo measures execution: real spreads, swap, commission and fills, against the paper record. It is not a
validation of any strategy; none has passed its forward test (judged on or after 2027-12-02). The demo enters about
18 hours after the paper close it follows (the next US session), so its day-by-day results differ from the record's;
compare them over weeks. Nothing here touches the paper records or their sealed tests.
