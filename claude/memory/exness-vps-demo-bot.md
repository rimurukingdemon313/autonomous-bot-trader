---
name: exness-vps-demo-bot
description: "Owner's Exness MT5 demo bots on this VPS (#4 priority, #2, #1; #3 deleted): folders, tasks, executor versions, checks and history up to 2026-12-22 (1.12.0 on #4)"
metadata:
  node_type: memory
  type: project
  originSessionId: 6aada66c-f0a7-426e-91e6-a251bf745b22
  modified: 2026-12-15T20:34:28.350Z
---

**2026-12-23, by the owner's order: Demo #1 and #2 are stopped** (nine tasks disabled, both MT5 closed, folders kept; 5 demo positions left open at the broker without a stop). Archive:
C:\Users\Administrator\archive\demo1_demo2_2026-12-23. What follows on #1 and #2 is history. **On 2026-12-26 every task named `Exness_*` and `Claude_NoLogon_Fallback_*` was deleted** by the owner's yes (XML in archive\tasks_deleted_2026-12-26).
**Since 2026-12-23 23:43 UTC #4 and its MT5 run in the background**, with nobody signed in ([[mt5-background]]); a stopped MT5 or bot: `Start-ScheduledTask FTMO_Demo_Bot_fp1` does both.


Repo `rimurukingdemon313/autonomous-bot-trader` cloned at C:\trading_bot (core.autocrlf=false locally; needed for hash tests). Local-only branch `vps-exness-demo` adds `vps/` (runner wrapping live/mt5_ftmo_executor.py v1.1.0 unchanged, symbol report, MT5 watchdog, task setup). `.env` holds EXNESS_LOGIN_SHA256 (hash only), EXNESS_SERVER=<broker-server>, BOT_STRATEGY. Logs in C:\trading_bot\logs (gitignored).

Demo started 2026-12-10 15:15 UTC on HYDRA_V2_SAFE (owner delegated the choice to me; state file locks it; initial balance $100,000). First order: sell 0.19 USOILm. Owner's goal ~$2,000/month on $100k is above what HYDRA-V2-SAFE earned in-sample since 2022 (~$480/month); told them honestly.

Scheduled tasks: Exness_Demo_Bot (15 min, ENABLED since 2026-12-10), Exness_MT5_Watchdog (5 min + logon), Exness_Symbol_Report (weekdays 10:45 Pacific). Python at C:\Program Files\Python311, MT5 at C:\Program Files\MetaTrader 5 EXNESS. VPS timezone is Pacific; executor works in UTC.

VPS hardening (2026-12-10, owner gave full control): Windows Update NoAutoRebootWithLoggedOnUsers=1, AUOptions=3, active hours 04-22; RDP disconnect/idle limits 0; High performance power plan, hibernate off. No auto-logon (needs owner's Windows password; their decision). Hourly health check via session CronCreate + PushNotification (vps/health_check.py), session-only, expires ~2027-01-09.

Account #2 (2026-12-11, owner asked): separate portable MT5 at C:\MT5_ACCOUNT2 (launched /portable; uninstall.exe renamed .disabled), server <broker-server>, creds in C:\MT5_ACCOUNT2\account2.env (outside any repo, ACL Administrator+SYSTEM; owner's explicit request). Target SEC-TSMOM-4 (funded) from sovereign-v2-book-data, but Exness lacks IWM (no Russell 2000) and TLT, so I stopped and the owner picked AEGIS_SAFE (2026-12-11). Runner vps/run_exness_demo_acc2.py (logs in with creds, checks login+server+DEMO, executor unchanged), state/logs in C:\MT5_ACCOUNT2\bot_logs (state locked AEGIS_SAFE, $100k, 2026-12-11). Algo enabled via Config\common.ini [Experts] Enabled=1. Tasks Exness_Demo_Bot_Acc2 (15 min at :07/:22/..) ENABLED, Exness_MT5_Watchdog_Acc2 (5 min + logon). Acc1 watchdog/health check now match terminal by full path (both are terminal64.exe). Hourly cron also runs vps/health_check_acc2.py. Read-only checker: C:\MT5_ACCOUNT2\acc2_symbol_check.py.

Account #3 "demo3" (2026-12-12, task from cloud session): TITAN_MAX_FUNDED via executor 1.2.0 from main (65b9b46) in a separate git worktree C:\trading_bot_main (so acc1/acc2 keep 1.1.0 in C:\trading_bot). MT5 copy at C:\MT5_demo3 (NOT portable; data dir %APPDATA%\MetaQuotes\Terminal\F9921224A6A7EE34AE05093DD67F38D2, Algo via its config\common.ini). Netting account. Password saved in MT5 itself (filled its Login dialog via Win32 messages; API login alone did NOT save it, a Login dialog then blocks IPC). Tasks FTMO_Demo_Bot_demo3 (15 min) and FTMO_Demo_Bot_Logs (hourly sync_logs to public vps-logs; push fails: no GitHub sign-in; repo config credential.interactive=never so it never hangs). Files in C:\trading_bot_main\live\accounts\demo3 (state locked 2026-12-12, $100k). Health: C:\MT5_demo3\health_check_demo3.py.

Claude persistence (2026-12-15, owner asked): C:\Users\Administrator\ClaudeBot\start_claude.ps1 resumes the owner's session (remote control on, auto mode); desktop icon "Claude Bot" and Startup-folder shortcut "Claude Bot (auto)" run it. Resuming restores the hourly crons. Reason: the VPS rebooted unexpectedly 2026-12-14 17:47-17:56 Pacific and, with no auto-logon, bots and checks stayed down 17.3 h until the owner's RDP logon. Auto-logon is still not set (needs the owner's Windows password).

Reporting preference (owner, 2026-12-15): no hourly messages; one report a day at 12:00 noon Baghdad (09:00 UTC, 01:00 Pacific standard time), and otherwise a message only when there is a fault. Session crons: hourly C:\Users\Administrator\ClaudeBot\check_all.py (silent when OK) and daily C:\Users\Administrator\ClaudeBot\daily_report.py. They replaced the three per-account hourly crons. Crons expire after 30 days and must be recreated; after US daylight saving starts (March) the daily one must move to 02:00 Pacific.

No-logon fallback (2026-12-15; owner said "do everything, I don't want to do anything"): tasks Claude_NoLogon_Fallback_1/_2/_3 (S4U, no stored password, every 5 min) run C:\Users\Administrator\ClaudeBot\nologon_fallback.py --account N. With nobody logged on they run the same watchdogs and bots in session 0; after a logon they close their own terminals and the normal tasks take over. One task per account is required (768 KB desktop heap per background task holds only one MT5). Tested by a forced two-round failover, not by a real reboot. Claude itself, its fault alerts and the noon report still need a Windows logon. If a bot command, strategy or account changes, update that script too.

Update 2026-12-16 (supersedes the Startup shortcut above): Windows Update restarted the VPS at 00:25 and 00:41 Pacific and ended the owner's session. Now: NoAutoUpdate=1 and updates paused to 2027-01-20, active hours 6-24, RDP limits 0 (registry backup in ClaudeBot\registry_backup_20261216). The owner must install updates by hand from time to time. Tasks Claude_Remote_Logon (at logon) and Claude_Remote_Watchdog (every 5 min, S4U, works with nobody logged on) run ClaudeBot\start_claude.ps1, which resumes this conversation from C:\trading_bot: the home folder asks the trust question at every start, so never start it there unattended.

Report format (owner, 2026-12-16): give the amount in each account (equity, e.g. 102,916$), not the profit or percent.

Account #2 profile (owner, 2026-12-16): AEGIS_SAFE now runs --profile phase1 (x1.60, -3.4% daily, -7.5% total, six markets) with executor 1.4.1 (TightGuard shield: x0.70 at -2.5%, x0.45 at -4.2%, x0.20 at -5.8%) from its own worktree C:\trading_bot_acc2 (branch aegis-profiles, made from origin/main); ACC2_PROFILE and ACC2_REPO are in C:\MT5_ACCOUNT2\account2.env. Accounts #1 (C:\trading_bot, 1.1.0) and #3 (C:\trading_bot_main, 1.2.0) must not be touched: never pull main in those folders.

Update 2026-12-16 evening (supersedes the 1.4.1 line for account #2): aegis-profiles was merged into main by the cloud session; C:\trading_bot_acc2 is on local branch aegis-live at main accc03c (executor 1.7.0): phase1 + TightGuard + target lock. At equity 108,200$ the bot closes everything and writes a "target" halt: phase 1 passed, not a fault; it never clears by itself. funded is now x0.80. Full suite (run in the cloud): 2435 passed, 0 failed. GitHub sign-in is saved on the VPS; vps-logs syncs hourly (account #3 only).

**Why:** owner's plan is paper → VPS demo (measure spread/swap/fills vs paper) → funded only on owner's decision.
**How to apply:** follow [[owner-standing-rules]]; executor changes belong on main through tests and must be told to the cloud session. See [[owner-strategies-overview]].

Owner priority (2026-12-17): account #2 (AEGIS_SAFE phase1) is the priority account: lead reports with it and treat its alerts first. Its hourly check warns at -2.5% daily / -5% total (stops -3.4% / -7.5%).
Owner (2026-12-17): "الحساب الثالث ما مهتم له اتركه" — no alerts for account #3's losses, stops or halt (filtered in ClaudeBot\check_all.py); only an outage (MT5/bot down) is still reported. It stays in the daily amounts table.
Owner decision (2026-12-17): account #2 switches to the new <firm> profile `<profile>` phase1 (50/50 AEGIS_SAFE+HYDRA_V2_SAFE, 3.00x, stops -4.3%/-9.4%) once the cloud session puts it on main and it is verified; until then it stays on AEGIS_SAFE phase1. Request sent to the cloud session 2026-12-17.
2026-12-17 21:30 UTC: cloud put the <firm> blend on main 5e33316 (executor 1.8.1): strategy AEGIS_HYDRA_BLEND, profiles fp_phase1 3.00x / fp_phase2 2.50x / fp_funded_fast 1.20x / fp_funded_safe 1.00x (numbers verified on the VPS, executor+sync tests pass; full suite 2480 passed in cloud, 50/50 mutants). Account #2 CANNOT switch (one account one strategy; refused even in --dry-run; do not edit/delete its state). Options put to owner: a new 4th Exness demo (portable MT5, folder like demo3, --account fp1; ~1 GB RAM free, 3 MT5 use ~160 MB) or reset #2 (closing positions; ends the AEGIS test). Cloud's risk view: 3.00x phase1 passes 53-65%, firm-limit breach 27-38%; both phases ~38-51% vs ~68-74% at 1.60x/1.30x. Account #2 still AEGIS_SAFE phase1 on accc03c. Awaiting owner's choice.
Owner decision 2026-12-18: option 1. New 4th Exness demo (100k) for AEGIS_HYDRA_BLEND; account #2 stays AEGIS_SAFE phase1, untouched. Owner rejects 3.00x for the paid challenge; asked the cloud for fp_phase1_balanced 1.80x / fp_phase2_balanced 1.30x (same ceiling/guard/PLock/stops) = future paid-challenge mode. Prepared: portable MT5 copy C:\MT5_fp1 (binaries only, from Program Files\MetaTrader 5 EXNESS), worktree C:\trading_bot_fp1 (detached at origin/main 5e33316), live/accounts/fp1/terminal.txt = C:\MT5_fp1\terminal64.exe + portable. Waiting for owner's login number + server; owner types the password in MT5 (save password ticked). Then: Algo on via Config\common.ini, dry-run only, no task/watchdog until owner says so.
Account #4 "fp1" set up 2026-12-18 (~13:00 UTC): Exness demo, server <broker-server>, hedge, leverage 1:200, balance 100,000, no positions. Portable MT5 C:\MT5_fp1 (needed Config\servers.dat + terminal.lic copied from Program Files\MetaTrader 5 EXNESS\Config, else it cannot find Exness servers and IPC times out; a blocking Login dialog also gives IPC timeout). Password saved in MT5 only (filled Login dialog via Win32, Save password ticked), in no file. Algo on via config\common.ini [Experts] Enabled=1 (backup common.ini.bak). Logs in by itself after restart. Six m-symbols tradable. Dry-run OK: fp_phase1 planned sell 0.32 BTCUSDm, sell 0.57 USOILm, vol ceiling cut 3.00x to 2.82x (pvol 0.51%). No state file yet, no scheduled task, no watchdog: owner decides; intended profile fp_phase1_balanced once the cloud adds it.
2026-12-18 ~13:20 UTC: cloud put the balanced pair on main b4248a6 (executor 1.9.0): fp_phase1_balanced 1.80x (PLock 1.50x from +6%), fp_phase2_balanced 1.30x (PLock 1.00x from +3.5%), rest as fp_phase1/2. Verified on the VPS and the executor+sync tests pass; the cloud's full suite: 2499 passed, 56/56 mutants. C:\trading_bot_fp1 moved to b4248a6 (detached). Dry-run fp_phase1_balanced on fp1: sell 0.2 BTCUSDm, sell 0.36 USOILm, ceiling keeps 1.80x (pvol 0.51%). Backtest balanced: both phases 71%/66% (2008-19/2020-26), firm breach 16%/20%, 6.6/4.2 months. Waiting for owner's go to make fp1 trade (needs a scheduled task + watchdog like demo3).

## Account #4 live on demo (2026-12-18, owner approved)
- Task FTMO_Demo_Bot_fp1 (15 min, pythonw, C:\trading_bot_fp1 @ b4248a61 1.9.0): --strategy AEGIS_HYDRA_BLEND --profile fp_phase1_balanced --account fp1. First run 19:57 UTC 12-18: initial_balance 100000 fixed.
- Watchdog task Exness_MT5_Watchdog_fp1 (5 min + at logon) -> C:\MT5_fp1\mt5_watchdog_fp1.py (starts /portable; MT5 logs in by itself).
- Health check C:\MT5_fp1\health_check_fp1.py (warn day -3% / total -6.5%; stops -4.3%/-9.4%; target halt shows "TARGET reached" = good news, not a fault). Added as ACC4 to check_all.py and daily_report.py (backups *.bak_before_fp1). Safe fix for ACC4: Start-ScheduledTask Exness_MT5_Watchdog_fp1 / FTMO_Demo_Bot_fp1.
- Reports: account #2 still leads; #4 added after.

## 2026-12-19: account #3 deleted, account #4 is the priority (owner: "حساب ثالث طفيه احذفه من عندك نهائي")
- Removed: tasks FTMO_Demo_Bot_demo3, FTMO_Demo_Bot_Logs (it synced only demo3 to vps-logs), Claude_NoLogon_Fallback_3;
  its terminal stopped; deleted C:\MT5_demo3, its %APPDATA% data dir F9921224..., and the worktrees C:\trading_bot_main
  (+ live\_vps_logs) via git worktree remove (logs were already on the vps-logs branch). The Exness demo account itself
  still exists at Exness with its open positions (SELL BTC/US500/USOIL/XAG); only the owner can archive it there.
- The repo is one .git at C:\trading_bot with worktrees C:\trading_bot_acc2 (#2) and C:\trading_bot_fp1 (#4): never
  delete C:\trading_bot.
- Priority now #4 > #2 > #1: check_all.py, daily_report.py and both crons list #4 first; ACC3 removed everywhere.
- No-logon fallback slot 3 became Claude_NoLogon_Fallback_4 (--account 4: MT5_fp1 watchdog + fp1 bot), tested both modes.
- Baseline of untouched files is now ClaudeBot\accounts_baseline.txt (#1, #2, #4; check: cd / && sha256sum -c it).
- Backtest of #4's profile from 2026-01-02 / 03-02 / 08-03 (+ every 2026 start): ClaudeBot\fp_backtest_2026\ (reuses the
  cloud's FP-BLEND sim; reproduces sim.json exactly). Data: shallow clone of branch hydra-v2-data.
- Finding for later (before funded): the executor has no withdrawal handling; a payout looks like a daily loss.

## 2026-12-21: account #4 on executor 1.10.0 with broker-side stops (owner's Task 1)
- C:\trading_bot_fp1 detached at e7b2c54 (main). Deployed by fetching from the work clone
  C:\Users\Administrator\work\abt_task1 with gc/maintenance off, then checkout --detach (never fetch GitHub there).
- Task FTMO_Demo_Bot_fp1 now ends with `--broker-sl on` (Set-ScheduledTask -Action, principal unchanged);
  ClaudeBot\nologon_fallback.py account 4 got the same flag (backup *.bak_before_1.10). The state also keeps
  broker_sl=true. Day start not set (prague); <firm>'s would be `--day-start utc+2`, only on the owner's word.
- First run 19:42 UTC: stops on all 3 positions (BTC 19.9%, oil 8.6%, NASDAQ 7.4% from the price; all together = the
  95,700 floor), retcode 10009. CSV gets STOPS rows; status words NO STOP, CLOSED / UNPROTECTED mean a fault.
- C:\MT5_fp1\health_check_fp1.py (backup *.bak_before_1.10) now flags UNPROTECTED / NO STOP in last_run and any
  position without an SL while broker_sl is on. accounts_baseline.txt: fp1 executor line updated to the new hash.
- The full suite on Windows needs PYTHONUTF8=1 (else ~98 cp1252 failures); one Windows-only failure remains
  (tests/integration/test_service.py, open npz rename). The cloud session "تحسين بوت التداول الآلي" was told.
- 2026-12-21 20:27 UTC (owner's order): account #4 moved to 1.10.1 (main dab058c, the cloud's fix: a stop request
  whose broker answer is lost is never resent; the positions are read back instead) and to `--day-start ny-close`
  (00:00 platform time = 22:00 UTC winter / 21:00 UTC US summer: <firm>' day per its help centre, the <firm>
  target too). Task args now end `--broker-sl on --day-start ny-close`; nologon_fallback.py account 4 the same.
  State: broker_sl true, day_start ny-close (journal "setting" prague -> ny-close). Baseline fp1 line updated again.
  At the 22:00 UTC roll oil/NASDAQ are in their daily break, so their stop moves may wait for the hourly redo (23:12).

## 2026-12-22: full check (owner: "تأكد من كل شي")
- All fine: check_all OK, baseline 16/16, 14 tasks, #4 on 1.10.1 with 3/3 broker stops (first ny-close roll 22:00 UTC;
  oil/NASDAQ stops refused as closed at 22:12, moved at the 23:12 redo). Every executor retries a closed market later.
- Account #2's "today %" also counts older floating loss: its day reference is the higher of balance and equity.
- Strategy records (Tue-Sat) usually publish first ~05:45-06:45 UTC, again ~10:00-11:00 and ~14:40-15:30 UTC.
- Server security (sign-in attempts, what protects it, what not to change): [[server-security-private]], a note that the public
  backup never takes.
- Heavy local test or mutation runs slow this VPS (fallback timeouts 18:20-19:35 UTC on 12-21): use the cloud for them.
- Logs and state had no off-site copy from 2026-12-19 to 2026-12-22; the automatic backup takes them now ([[vps-backup-github]]).

## 2026-12-22: account #4 on executor 1.11.0 (owner's order: audit points 1-6)
- C:\trading_bot_fp1 detached at 52f81d5 (main), installed 10:01 UTC, first scheduled run 10:12:31 UTC fine. It is this
  session's 0e7bdd8 plus three corrections by the cloud session (a quote of 0 crashed the kill switch, an unexpected
  error at one close stopped the others, a partly filled close was followed by the opposite opening). main then got one
  test-only commit from here (f8c4eb8). Checked here: 271 tests, 500 fuzzed accounts, 139/139 mutants; cloud: 2,603.
- Task arguments unchanged: still fp_phase1_balanced (target +8%); <profile> (+10%) exists but #4 was not switched to it.
- New files next to the state: ftmo_state.bak.json and ftmo_start.json (keeps the initial 100,000). BANKED in a status is
  normal (about 3 times a year: the whole book closed, winners first, and reopened at the next rebalance).
- Rollback: checkout dab058c in C:\trading_bot_fp1; the files from before are in ClaudeBot\fp1_before_1.11_2026-12-22.
- health_check_fp1.py version line and accounts_baseline.txt (#4's executor hash) updated; nothing of #1 or #2 touched.

## 2026-12-22 evening: account #4 on executor 1.12.0 (owner's order: second audit batch, then a freeze)
- main 7c6806f, on Demo #4 only since 18:47 UTC (C:\trading_bot_fp1 detached there); first scheduled run 18:57:31 UTC fine:
  4 positions, 4 stops. Task arguments unchanged; its ExecutionTimeLimit went from 30 to 14 minutes. #1 and #2 untouched.
- New files in live\accounts\fp1: ftmo_account.json (salted hash of the account's number: another account in that terminal is
  refused, no halt, goes on by itself), ftmo_run.lock (its time = when the last run began), ftmo_hang.txt (empty unless a
  run hung inside MT5). State keys: held, server_hours, stops_shut. If "seen before are not on the broker's list" never
  clears though the positions are really gone, take `held` out of ftmo_state.json.
- Weekends and holidays (Good Friday, 25 Dec, 1 Jan): from 16:30 UTC on the last day the stops share 3.5%, again in New York's
  last hour, then only move toward the price; back to 4.3% at the first run after 00:00 UTC of the first open day. The
  rebalance before it may be smaller ("before the closure" in the notes). Nothing is banked while the markets are shut.
- health_check_fp1.py asks for 1.12.0's files (backup .bak_before_1.12); accounts_baseline.txt has the new hash.
- Rollback: checkout 52f81d5 in C:\trading_bot_fp1; the files from before are in ClaudeBot\fp1_before_1.12_2026-12-22.
- Checked: here 2,742 tests (one known Windows-only failure), 217/217 mutants, 500 fuzzed accounts, 240 simulated ones; the
  cloud session's review found a real double-opening hole and 5 smaller things, all fixed before main.

## 2026-12-23: account #4 on another preset (owner's order)
- Since 11:31 UTC the task runs `--profile <profile> --broker-sl on --day-start prague`: 1.35x, stops -3.4% a day and -7.5% in all, target
  +8% as before. No code changed, initial balance still 100,000. #1 and #2 untouched.
- A new profile on the same trading day does not move the stops by itself, and the closed-balance guard then closes the whole book (seen on
  a copy with a pretend broker). So `stops_day` was set to null in ftmo_state.json and its copy between two runs, which is the
  bot's own mark for "stops still to be set": its next run moved all four stops to the new floor and closed nothing.
- Also changed: nologon_fallback.py (account 4), health_check_fp1.py (warns at -2.5% / -5%), daily_report.py, the noon cron.
- Back: the files from before are in ClaudeBot\fp1_before_profile_2026-12-23; use the same `stops_day` step.
- First rebalance on it: 2026-12-24 15:12 UTC, session 2026-12-23, 3 of 3 orders done, a stop at the broker on 5 of 5 positions (0.3 s after the one
  opening). Sizes are the weights x 1.35 x equity rounded down to a whole lot step: oil -0.22, bitcoin -0.13, USTEC +0.33 lots.
