# Handoff for a new Claude session (state on 2026-12-26)

Read `claude/memory/MEMORY.md` and every memory file it lists first: they are the detailed notes. This page is the
short version.

## The owner and the rules
- Reply in Iraqi Arabic, gender-neutral. One report a day at 12:00 Baghdad (amounts per account, e.g. 102,916$, not
  profit or percent); otherwise message only on a fault. Claude does the work itself.
- Demo and paper only. No live trade and no money spent without the owner's explicit approval. Never raise risk after
  losses. Never promise profit.
- The repository is public: never write a login number or a password into any file, commit, log or message.
- **The owner never signs in to Windows (2026-12-23):** Claude does everything on the server; only what nobody else can do is asked for, as one step on the phone.
- Frozen files are never edited (list in `claude/memory/owner-standing-rules.md`). Data branches are written only by
  their workflows. Executor changes go to `main` with the full tests, a VERSION bump and every mutant killed, and the
  cloud session "تحسين بوت التداول الآلي" is told.
- **The bot's code is frozen** since 1.12.0 (2026-12-22), until the owner lifts it: a finding is reported, not coded.
  Demo #1 and #2 are never touched: no code, task, terminal or log-sync change.
- **No plan, no name of a firm in it and no summary of it goes to GitHub**, nor do notes named `*-private.md`: this branch is public and takes the
  other notes by itself every day.
- The owner talks in the VPS session's chat only. The two sessions share the branch `claude-mail`: read its README first.

## Accounts (priority order)
| # | Strategy / profile | Code | Folders |
|---|---|---|---|
| 4 (priority 1) | AEGIS_HYDRA_BLEND, preset `<profile>` 1.35x, stops -3.4% / -7.5%, since 2026-12-23 (before: `fp_phase1_balanced` 1.80x, -4.3% / -9.4%); initial 100,000 fixed 2026-12-18; trades since 2026-12-21; `--broker-sl on --day-start prague` | executor 1.12.0, `C:\trading_bot_fp1` detached at 7c6806f (`system/bots.txt` has the current one) | MT5 `C:\MT5_fp1` (portable), state `C:\trading_bot_fp1\live\accounts\fp1` |
| 2 (stopped 2026-12-23 by the owner's order; do not start it again) | AEGIS_SAFE `phase1` | executor 1.7.0, `C:\trading_bot_acc2` branch aegis-live at accc03c9 | MT5 `C:\MT5_ACCOUNT2` (portable), state `C:\MT5_ACCOUNT2\bot_logs` |
| 1 (stopped 2026-12-23 by the owner's order; do not start it again) | HYDRA_V2_SAFE | executor 1.1.0, `C:\trading_bot` branch vps-exness-demo at 92b1dba1 | MT5 `C:\Program Files\MetaTrader 5 EXNESS`, state `C:\trading_bot\logs` |
| 3 | deleted on 2026-12-19 at the owner's request: never recreate | | |

One account follows one strategy for good. Never pull `main` into `C:\trading_bot` or `C:\trading_bot_acc2`.

## Monitoring
- Session crons (texts in `claude/crons.md`): the hourly silent check `ClaudeBot\check_all.py` and the noon report
  `ClaudeBot\daily_report.py`. Crons last 30 days and die with the process: recreate them before they expire and after every restart.
- Account #4's bot and its MT5 run in the background (an S4U task, nobody signed in to Windows); the bot opens its MT5 itself, and runs at normal
  priority (4) since 2026-12-26, before everything else here. The older watchdog and no-logon fallback tasks were deleted that day. What an MT5 needs for that: the
  note `mt5-background.md`.
- After a restart `Claude_Remote_Watchdog` opens this conversation again and `start_claude.ps1` hands it a first message: make the timed jobs again if they are missing, look at the account.
  Proven by the planned restart of 2026-12-26 with nobody signed in: Windows up 06:28:44 UTC, Claude 06:34:05, account #4's bot and MT5 at its next run, 06:42:30, same positions and stops.
- The task `VPS_Backup` keeps this branch up to date (README, "How this backup is made"). `check_all.py` watches it.
- The task `VPS_Signal_Watch` (`ClaudeBot\signal_watch.py`, every 10 minutes) starts the two paper books on GitHub again when their prices
  arrive late. `check_all.py` watches it too. A price that never comes is not filled in by hand: the note `signal-watch.md` says why.

## Plans and pending work
- The plans are on the server only.
- How a new account is started is in Claude's private notes. The README on `main`
  explains `--lock-account`, `--live-account` and `symbols.txt`. An account that is not a demo is traded only after the owner
  has named it and said yes.
- Only when the owner asks: a daily loss that leaves withdrawals out, and a guard at -1.5% floating loss.
- The owner still has to archive the deleted account #3 at Exness (its demo positions are still open there).
