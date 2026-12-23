# REBUILD: the Exness demo VPS from scratch (snapshot of 2026-12-19)

**بالعربي:** هذا الدليل يرجّع السيرفر من الصفر: شنو يشغّل كل حساب، والمهام المجدولة وأوقاتها، والكومِت مال كل فولدر،
والترتيب. ملفات الحالة لازم ترجع قبل أول تشغيل للبوت، وكلمات السر يكتبها المالك على السيرفر بس، أبداً مو بالشات ولا بـ git.

This file is public. It holds no login, password, broker server name, e-mail address or owner's name; in the copies
next to it the broker server name is masked as `<broker-server>`.

The backup is on two branches:
- **`vps-logs`, this folder `backup/2026-12-19/`:** this guide, the 14 scheduled tasks as XML (`tasks/`)
  and each account's state files (`acc4_fp1/`, `acc2/`, `acc1/`).
- **`vps-backup`** (see its `README.md`): the owner-side scripts (`ClaudeBot/`: hourly check, daily report, no-logon
  fallback, Claude start script), account #1's 5 local commits as patches, the MT5 helper scripts, `pip freeze`, the
  Windows settings, and Claude's memory and cron prompts.

## 1. Which folder runs which account
| # | Code folder, commit | Executor | Strategy / profile | Started by | MT5 | State folder (copy here) |
|---|---|---|---|---|---|---|
| **4** (priority 1) | `C:\trading_bot_fp1`, detached at `b4248a6119c001a6047cd1735d83bb74e53b976d` (= `main` on GitHub on 2026-12-19) | 1.9.0 | `AEGIS_HYDRA_BLEND` / `fp_phase1_balanced`: 1.80x, PLock 1.50x from +6%, target +8%, stops -4.3% a day / -9.4% in all | task `FTMO_Demo_Bot_fp1` runs the executor itself with `--account fp1` | `C:\MT5_fp1` (portable), named in the account's `terminal.txt`; login saved in that MT5 | `C:\trading_bot_fp1\live\accounts\fp1` (`acc4_fp1/`) |
| **2** | `C:\trading_bot_acc2`, local branch `aegis-live` at `accc03c962e83aedbbe7eda3e20886985649db3a` (in `main`'s history) | 1.7.0 | `AEGIS_SAFE` / `phase1` | task `Exness_Demo_Bot_Acc2` runs `C:\trading_bot\vps\run_exness_demo_acc2.py`: it reads `C:\MT5_ACCOUNT2\account2.env`, logs the terminal in and runs the executor from `C:\trading_bot_acc2` | `C:\MT5_ACCOUNT2` (portable) | `C:\MT5_ACCOUNT2\bot_logs` (`acc2/`) |
| **1** | `C:\trading_bot`, local branch `vps-exness-demo` at `92b1dba1eb879a7945f11ba28ae7326f122b2f5b`: `ac373685` (in `main`'s history) plus 5 local commits (the `vps\` runners, watchdogs and health checks), which are on GitHub only as patches on `vps-backup` | 1.1.0 | `HYDRA_V2_SAFE` (`BOT_STRATEGY` in `C:\trading_bot\.env`) | task `Exness_Demo_Bot` runs `C:\trading_bot\vps\run_exness_demo.py`: it reads `C:\trading_bot\.env` and refuses any account but the one whose login hash and server it names | `C:\Program Files\MetaTrader 5 EXNESS` (installed, not portable; its data folder is `%APPDATA%\MetaQuotes\Terminal\53785E099C927DB68A545C249CDBCE06`) | `C:\trading_bot\logs` (`acc1/`) |

Accounts #1 and #2 both use the scripts in `C:\trading_bot\vps`. Account #3 was deleted on 2026-12-19 at the owner's
request: never rebuild it (`accounts/demo3/` on this branch is its old log sync).

## 2. Scheduled tasks (XML in `tasks/`)
Times are the old VPS's clock (US Pacific). The three bots start at different minutes so they never run together; each
executor keeps to its own window, 15:00-19:30 UTC Monday to Friday, and checks its kill switches on every run.

| Task | For | Trigger | Runs |
|---|---|---|---|
| `FTMO_Demo_Bot_fp1` | #4 bot | every 15 min (:12, :27, :42, :57) | `pythonw C:\trading_bot_fp1\live\mt5_ftmo_executor.py --strategy AEGIS_HYDRA_BLEND --profile fp_phase1_balanced --account fp1`, in `C:\trading_bot_fp1` |
| `Exness_MT5_Watchdog_fp1` | #4 MT5 | every 5 min, and at logon | `pythonw C:\MT5_fp1\mt5_watchdog_fp1.py` (starts the terminal if it is down) |
| `Claude_NoLogon_Fallback_4` | #4 | every 5 min, S4U | `pythonw C:\Users\Administrator\ClaudeBot\nologon_fallback.py --account 4` |
| `Exness_Demo_Bot_Acc2` | #2 bot | every 15 min (:07, :22, :37, :52) | `pythonw C:\trading_bot\vps\run_exness_demo_acc2.py`, in `C:\trading_bot\vps` |
| `Exness_MT5_Watchdog_Acc2` | #2 MT5 | every 5 min | `pythonw C:\trading_bot\vps\mt5_watchdog_acc2.py` |
| `Exness_MT5_Watchdog_Acc2_Logon` | #2 MT5 | at logon | the same watchdog |
| `Claude_NoLogon_Fallback_2` | #2 | every 5 min, S4U | `nologon_fallback.py --account 2` |
| `Exness_Demo_Bot` | #1 bot | every 15 min (:05, :20, :35, :50) | `pythonw C:\trading_bot\vps\run_exness_demo.py` |
| `Exness_MT5_Watchdog` | #1 MT5 | every 5 min | `pythonw C:\trading_bot\vps\mt5_watchdog.py` |
| `Exness_MT5_Watchdog_Logon` | #1 MT5 | at logon | the same watchdog |
| `Claude_NoLogon_Fallback_1` | #1 | every 5 min, S4U | `nologon_fallback.py --account 1` |
| `Exness_Symbol_Report` | #1 | Monday to Friday 10:45 Pacific (18:45 UTC in winter) | `pythonw C:\trading_bot\vps\exness_symbol_report.py` (read-only list of the broker's symbols) |
| `Claude_Remote_Logon` | Claude | at logon, after 1 min 30 s | `powershell -File C:\Users\Administrator\ClaudeBot\start_claude.ps1 -Logon`, in `C:\trading_bot` |
| `Claude_Remote_Watchdog` | Claude | every 5 min, S4U | `start_claude.ps1 -Watchdog` |

The bot and watchdog tasks run in the Administrator's desktop session (an RDP session left disconnected, never signed
out). With nobody logged on, each `Claude_NoLogon_Fallback_N` runs that account's watchdog and, every 15 minutes, its
bot in session 0. With somebody logged on it only closes the terminals it had opened itself. The fallbacks start bots,
so they count as bot tasks in step 6.

## 3. The state files, and why they come back first
`ftmo_state.json` is the account's memory:
- `initial_balance`: the start, 100,000 on all three accounts. Every stop and the target are measured from it.
- `day` (`id`, `reference`): the day's reference for the daily stop.
- `plock`: account #4's PLock latch. When equity first reaches +6%, it keeps 1.50x for the rest of the phase. The key
  is absent until it latches, and it never unlatches by itself.
- `profile`, `strategy`: the account's own. A run that names another is refused.
- `executed_session`: the record session already traded, so that no session is traded twice.
- `sent_ids`, `unresolved`: orders already sent and orders with an unknown outcome. They stop a second send of the
  same order.
- `last_obs`, `attempt`, `paper_at_start`, `started`, `version`: bookkeeping. `version` is the executor that created
  the state, not the one running now.

Without it the executor starts the account over. On an account with open positions it refuses to trade ("first run,
but the account already has open positions: the initial balance cannot be read from it"). On a flat account it takes
the current balance as a new initial balance, and every stop and the target move with it.

The other files:
- `ftmo_halt.json`: none of the three accounts had one on 2026-12-19. If the old VPS has one, copy it too: only a person
  lifts a halt, on purpose. On account #4 a `target` halt means it reached +8% and stopped by design.
- `ftmo_journal.jsonl`: the history. The executor only ever appends to it and never reads it back. In these copies the
  first entry's server name reads `<broker-server>`.
- `ftmo_demo_log.csv`: the readable trade log. The runners for accounts #1 and #2 name it `exness_demo_execution.csv`.
  Account #4 had not traded yet (its first window is Monday 2026-12-21), so it has none.
- `ftmo_last_run.txt`: the last run's one line.
- `terminal.txt` (account #4): the MT5 its executor connects to (`C:\MT5_fp1\terminal64.exe`, portable). Without it,
  the executor connects to whichever MT5 it finds first, which can be another account's.

These copies were taken on Saturday 2026-12-19, after the week's last trading window. Use them only if the old VPS is
lost. On a planned move, copy the folders fresh from the old VPS after its bot tasks are disabled.

## 4. Rebuild, in this order
0. **On the old VPS first** (on a move): outside 15:00-19:30 UTC, disable `FTMO_Demo_Bot_fp1`, `Exness_Demo_Bot_Acc2`,
   `Exness_Demo_Bot` and the three `Claude_NoLogon_Fallback_*`, and let a running run finish. One account's bot never
   runs on two machines.
1. **Install:**
   - Windows Server with user `Administrator`, set up as in `vps-backup: system/windows_settings.md`.
   - Python 3.11 for all users at `C:\Program Files\Python311`, then `python -m pip install -r system\pip_freeze.txt`
     (from `vps-backup`).
   - Git for Windows.
   - Exness MT5 at `C:\Program Files\MetaTrader 5 EXNESS`. Copy that folder to `C:\MT5_ACCOUNT2` and to `C:\MT5_fp1`,
     and start each copy once with `/portable`.
   - Turn Algo Trading on in each terminal: add the `[Experts]` lines from
     `vps-backup: MT5_fp1/common_ini_Experts_section.txt` to its `config\common.ini`.
2. **Clone, and put each folder on its commit:**
   ```
   git clone --filter=blob:none https://github.com/rimurukingdemon313/autonomous-bot-trader C:\trading_bot
   git -C C:\trading_bot config core.autocrlf false
   git -C C:\trading_bot checkout -b vps-exness-demo ac373685b9bada6f1fc5d3335dfae6b506a5c64e
   git -C C:\trading_bot -c user.name=VPS -c user.email=vps@localhost am <vps-backup>\trading_bot\vps-exness-demo.patches\*.patch
   git -C C:\trading_bot worktree add -b aegis-live C:\trading_bot_acc2 accc03c962e83aedbbe7eda3e20886985649db3a
   git -C C:\trading_bot worktree add --detach C:\trading_bot_fp1 b4248a6119c001a6047cd1735d83bb74e53b976d
   ```
   - `git am` gives new commit ids. `git -C C:\trading_bot rev-parse "HEAD^{tree}"` printed
     `0443682bf1950ae35e50aa0bae41baab2622534e` on the old VPS. A different value with the same files means the patches
     were edited since, for example to mask a name in a document.
   - Then put the owner-side files in place, from `vps-backup`:
     - `ClaudeBot\` to `C:\Users\Administrator\ClaudeBot`
     - `MT5_fp1\*.py` to `C:\MT5_fp1`
     - `MT5_ACCOUNT2\acc2_symbol_check.py` to `C:\MT5_ACCOUNT2`
3. **Restore the state files before any bot runs.** Take them fresh from the old VPS, or from this folder if the old
   VPS is lost:
   - `acc4_fp1\*` to `C:\trading_bot_fp1\live\accounts\fp1\`: `ftmo_state.json`, `ftmo_journal.jsonl`,
     `ftmo_last_run.txt` and `terminal.txt`
   - `acc2\*` to `C:\MT5_ACCOUNT2\bot_logs\`
   - `acc1\*` to `C:\trading_bot\logs\`

   Check that each `ftmo_state.json` has `"initial_balance": 100000.0` and that account's own `strategy` and `profile`.
4. **Passwords, entered by the owner on the VPS only** (never in chat, never in a file that goes to git):
   - In each MT5, log in to its own account with "Save password" ticked: `C:\MT5_fp1` is account #4, `C:\MT5_ACCOUNT2`
     is #2, and `C:\Program Files\MetaTrader 5 EXNESS` is #1.
   - `C:\MT5_ACCOUNT2\account2.env`, readable by Administrator and SYSTEM only:
     - `ACC2_LOGIN`, `ACC2_PASSWORD`, `ACC2_SERVER`
     - `ACC2_TERMINAL=C:\MT5_ACCOUNT2\terminal64.exe`
     - `ACC2_STRATEGY=AEGIS_SAFE`
     - `ACC2_PROFILE=phase1`
     - `ACC2_REPO=C:\trading_bot_acc2`
   - `C:\trading_bot\.env`:
     - `EXNESS_LOGIN_SHA256`: the SHA-256 of account #1's login, computed on the VPS
     - `EXNESS_SERVER`
     - `MT5_TERMINAL=C:\Program Files\MetaTrader 5 EXNESS\terminal64.exe`
     - `BOT_STRATEGY=HYDRA_V2_SAFE`
5. **Dry run each account.** It reads the account and the paper record and prints the plan. It sends nothing and
   writes nothing (`python` is `C:\Program Files\Python311\python.exe`):
   ```
   cd C:\trading_bot_fp1
   python live\mt5_ftmo_executor.py --strategy AEGIS_HYDRA_BLEND --profile fp_phase1_balanced --account fp1 --dry-run
   python C:\trading_bot\vps\run_exness_demo_acc2.py --dry-run
   python C:\trading_bot\vps\run_exness_demo.py --dry-run
   ```
   Each must print a `DRY RUN` plan. "first run, but the account already has open positions" means that account's
   state file is missing. Any other `NO TRADE` line names its reason. Fix it before step 6.
6. **Enable the tasks.** From an elevated PowerShell, in this folder:
   ```
   Get-ChildItem tasks\*.xml | ForEach-Object { Register-ScheduledTask -TaskName $_.BaseName -Xml (Get-Content -Raw $_.FullName) }
   ```
   The XML names the user `Administrator`. Then log on once over RDP and leave the session disconnected.
7. **Check:**
   - `python C:\Users\Administrator\ClaudeBot\check_all.py` prints `OK`.
   - Within 15 minutes, each account's `ftmo_last_run.txt` has a new line.
   - Start Claude Code and recreate its crons (`vps-backup: claude/crons.md`, `HANDOFF_FOR_CLAUDE.md`).

## 5. Where the secrets live (paths only; none is in git)
| What | Where |
|---|---|
| Account #2 login, password and server | `C:\MT5_ACCOUNT2\account2.env` |
| Account #1 login (as a SHA-256) and server | `C:\trading_bot\.env` |
| MT5 saved logins (encrypted by MT5) | `C:\MT5_fp1\config\accounts.dat`, `C:\MT5_ACCOUNT2\Config\accounts.dat`, and `config\accounts.dat` in account #1's data folder (section 1) |
| Login number and server in plain text | the `common.ini` next to each `accounts.dat` |
| GitHub sign-in for git | Windows Credential Manager (Git Credential Manager) |
| Claude Code sign-in | `C:\Users\Administrator\.claude\.credentials.json`, `C:\Users\Administrator\.claude\sessions\*.key` |
| Chat transcripts (they hold login numbers and a password typed in chat) | `C:\Users\Administrator\.claude\projects\*\*.jsonl`, `C:\Users\Administrator\.claude\history.jsonl` |

Move them privately or enter them again. Never move them through this repository.

## 6. Inventory on 2026-12-19
**Git:** one repository, `C:\trading_bot\.git`, with two linked worktrees. None of the three folders had a local
change.
- `C:\trading_bot` is on `vps-exness-demo` at `92b1dba1`. Its 5 commits are not on GitHub (section 1), and `main` is
  17 commits past its base.
- `C:\trading_bot_acc2` is on `aegis-live` at `accc03c9`, in `main`'s history and 3 commits behind it.
- `C:\trading_bot_fp1` is detached at `b4248a61`, which is `main` on GitHub (checked with `git ls-remote` that day).
- Ignored files inside them, not in git:
  - `C:\trading_bot\.env`
  - `C:\trading_bot\logs\`
  - `C:\trading_bot_fp1\live\accounts\`
  - `.pytest_cache\`
- `C:\trading_bot_main` is gone. It was account #3's folder, deleted on 2026-12-19.
- Other clones:
  - `C:\Users\Administrator\ClaudeBot\work_tightguard`: `aegis-profiles` at `2746f7e5`, the same as GitHub.
  - `C:\Users\Administrator\vps_backup_repo`: `vps-backup`, pushed.

**MT5:**
- `C:\Program Files\MetaTrader 5 EXNESS` runs account #1, `C:\MT5_ACCOUNT2` runs #2 and `C:\MT5_fp1` runs #4.
- `%APPDATA%\MetaQuotes\Terminal` also holds an unused data folder of a removed test install (`C:\MT5_S4U_TEST`).

**Account folders:**
- `C:\trading_bot_fp1\live\accounts\fp1`: `ftmo_state.json`, `ftmo_journal.jsonl` (2 entries), `ftmo_last_run.txt`,
  `terminal.txt`.
- `C:\MT5_ACCOUNT2\bot_logs`:
  - In this backup: `ftmo_state.json`, `ftmo_journal.jsonl` (30 entries), `exness_demo_execution.csv` (7 rows),
    `ftmo_last_run.txt`.
  - Also in the folder: `bot_runs.log`, `watchdog.log`, and three older `ftmo_state.json.bak_*` from 2026-12-16.
- `C:\trading_bot\logs`:
  - In this backup: `ftmo_state.json`, `ftmo_journal.jsonl` (15 entries), `exness_demo_execution.csv` (7 rows),
    `ftmo_last_run.txt`.
  - Also in the folder: `bot_runs.log`, `exness_symbol_specs.csv`, `watchdog.log`.
- The extra files are not needed to run. Copies are on `vps-backup`.
