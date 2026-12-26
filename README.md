# VPS backup: Exness demo bots + Claude

**بالعربي:** هاي نسخة احتياطية لكل شي على السيرفر يصير ينرفع بأمان، حتى إذا انتقلنا لسيرفر ثاني يرجع كلشي مثل ما هو.
من 22-12-2026 تتحدث وحدها: كل يوم بعد الساعة 11 بالليل بتوقيت بغداد، وخلال ساعة من أي تغيير بالسكربتات أو المهام أو نسخة
البوت. وكت آخر نسخة بملف `LAST_BACKUP.txt`. الريبو عام (public)، فأي كلمة سر أو رقم حساب ما ينرفع أبداً، ولا أي
خطة (شوف "شنو ما موجود هنا"). وقبل أي انتقال، ملفات الحالة لازم تنقل طازة من السيرفر القديم.

This orphan branch holds everything from the Windows VPS that is safe to publish: the owner-side scripts,
the bots' state and logs, the scheduled tasks, Claude's memory and the cron prompts. The bot code itself lives on
`main` (and, for account #1, in the patches below); `system/bots.txt` says which commit and version each account's folder
is on. Nothing here trades; nothing here is read by the bots.

## What is here
| Folder | Goes to (on the VPS) | What it is |
|---|---|---|
| `ClaudeBot/` | `C:\Users\Administrator\ClaudeBot` | hourly check, daily report, price watch, Claude start script, this backup's own script, equity history; of the 2026 backtest and the registry exports this branch holds the only copy since 2026-12-26 |
| `claude/memory/` | `C:\Users\Administrator\.claude\projects\C--Users-Administrator\memory\` | Claude's memory (also copy it to the project folder of wherever Claude is started, e.g. `C--trading-bot`) |
| `claude/settings.json` | `C:\Users\Administrator\.claude\settings.json` | Claude Code settings (no secret) |
| `claude/crons.md` | (recreate with CronCreate) | the exact prompts of the session crons |
| `HANDOFF_FOR_CLAUDE.md` | read it first | briefing for a new Claude session |
| `trading_bot/logs/` | `C:\trading_bot\logs` | account #1 state and logs |
| `trading_bot/vps/` + `trading_bot/vps-exness-demo.patches/` | `C:\trading_bot` (branch `vps-exness-demo`) | account #1/#2 runner scripts: a snapshot and the 5 local commits as patches |
| `trading_bot/.env.example` | `C:\trading_bot\.env` | keys only |
| `MT5_ACCOUNT2/bot_logs/` | `C:\MT5_ACCOUNT2\bot_logs` | account #2 state and logs |
| `MT5_ACCOUNT2/account2.env.example` | `C:\MT5_ACCOUNT2\account2.env` | keys only |
| `trading_bot_fp1/live/accounts/fp1/` | `C:\trading_bot_fp1\live\accounts\fp1` | account #4 state and its copy, start record, journal, log, terminal.txt |
| `MT5_fp1/` | `C:\MT5_fp1` | account #4 health check and watchdog; the `[Experts]` lines for `config\common.ini` |
| `scheduled_tasks/*.xml` | Task Scheduler | the tasks in use: account #4's bot, the backup, the price watch and Claude's two (user name instead of this machine's SID) |
| `system/` | | `bots.txt` (commit and version of each account's folder), `pip freeze`, Windows settings |

## What is NOT here, and why
The repository is public. These hold a login number, a password, or something that leads to one:
- `C:\MT5_ACCOUNT2\account2.env` (account #2 login and password) and `C:\trading_bot\.env` (a SHA-256 of account #1's
  login: a 9-digit number, so its hash can be reversed by brute force). Only their keys are here (`*.example`).
- The MT5 terminal folders (programs from Exness/MetaQuotes, and the saved logins in their config).
- Claude's conversation transcripts, prompt history and credentials (`~\.claude\projects\*.jsonl`, `history.jsonl`,
  `.credentials.json`): they contain login numbers and a password typed in chat.
- The two `.env` lines of `ClaudeBot/accounts_baseline.txt` (the hash of a file that holds a login).
- **Plans, and Claude's notes about them:** the owner's order is that they stay on the server. So do Claude's
  notes named `*-private.md`. Copy them, and the folders they name, privately.
- `backup_private.json` (the names to mask) and `ftmo_account.json` of each account (a salted hash of its number): the
  first run on a new server writes a new one, and a `--live-account` token then has to be printed again (`--lock-account`).
- Names that belong to a plan read `<firm>` and `<profile>`. **On a new server account #4's profile has to be written back**,
  in its task and in its `ftmo_state.json`, before its bot runs: the owner knows it.
- Masked where they appeared: the broker server name reads `<broker-server>` in the journals' first entry, the
  `.env.example` files, `vps/README.md` and its patch, and the memory; the owner fills in the real one on the VPS. The
  task XML names the user `Administrator` only, without this VPS's machine name. (Cleaned on 2026-12-19, one
  force-push, at the owner's request.)

To keep these, copy them **privately** (for example a zip over RDP), never through git. Without them: the owner types
each MT5 password into its terminal with "Save password" ticked, and a new Claude session starts from the memory and
`HANDOFF_FOR_CLAUDE.md` instead of this exact conversation.

## Moving to a new VPS
**Never let one account's bot run on two VPSs at once.** Disable the bot tasks on the old VPS first (outside the
15:00-19:30 UTC window), copy the state folders from it fresh, then enable them on the new one.

1. **Windows:** user `Administrator`. Apply `system/windows_settings.md` (updates, RDP limits, power, virus scan, browser tasks).
2. **Python 3.11** for all users at `C:\Program Files\Python311`; `python -m pip install -r system\pip_freeze.txt`.
3. **Git for Windows**, then (the repository is about 10 GB with all branches: a partial clone is enough, and every small clone gets `--single-branch`, or its first bare `git fetch` loads all of it):
   ```
   git clone --filter=blob:none https://github.com/rimurukingdemon313/autonomous-bot-trader C:\trading_bot
   git -C C:\trading_bot config core.autocrlf false
   git -C C:\trading_bot config credential.interactive never
   git -C C:\trading_bot checkout -b vps-exness-demo ac373685b9bada6f1fc5d3335dfae6b506a5c64e
   git -C C:\trading_bot -c user.name=VPS -c user.email=vps@localhost am <backup>\trading_bot\vps-exness-demo.patches\*.patch      (account #1: executor 1.1.0 + vps/)
   git -C C:\trading_bot rev-parse "HEAD^{tree}"      (must print d8610adef7ddaaafbdaa7c2e324ba93468bd14d8: the VPS's own tree, 0443682b, but with the server name masked in vps/README.md)
   git -C C:\trading_bot worktree add -b aegis-live C:\trading_bot_acc2 accc03c9      (account #2: executor 1.7.0)
   git -C C:\trading_bot worktree add --detach C:\trading_bot_fp1 <commit>            (account #4: its commit in system/bots.txt)
   ```
   To push, make a new SSH key for this one repository (`ssh-keygen -t ed25519`), let the owner add its public half under Settings > Deploy keys with write access, and set
   `core.sshCommand` and an `git@github.com:` push address in the clones that push. Reading needs no sign-in.
4. **MT5:** install Exness MT5 to `C:\Program Files\MetaTrader 5 EXNESS` (account #1). For accounts #2 and #4 copy that
   folder to `C:\MT5_ACCOUNT2` and `C:\MT5_fp1`, copy `Config\servers.dat` and `terminal.lic` into each copy's config
   folder, and start each with `/portable`. Sign in to each in MT5's own window ("Save password"
   ticked), and move `MQL5\Profiles\Charts\Default\*.chr` away: with charts it does not start in the background. Accounts #1 and #2 are stopped and their tasks deleted: they need no MT5. Algo Trading on: add `MT5_fp1/common_ini_Experts_section.txt` to `config\common.ini` (UTF-16) of each copy.
5. **Secrets back in place, by the owner:** `C:\trading_bot\.env` from `trading_bot/.env.example`
   (`EXNESS_LOGIN_SHA256` = SHA-256 of the login, computed on the VPS) and `C:\MT5_ACCOUNT2\account2.env` from
   `MT5_ACCOUNT2/account2.env.example` (ACL: Administrator and SYSTEM only).
6. **State and logs, before any bot runs:** copy `trading_bot/logs`, `MT5_ACCOUNT2/bot_logs` and
   `trading_bot_fp1/live/accounts/fp1` into place (fresh from the old VPS). Without them each bot would take the
   current balance as a new initial balance and every stop would move.
7. Copy `ClaudeBot/`, the `MT5_fp1/*.py` files and `MT5_ACCOUNT2/acc2_symbol_check.py` into place. Clone this branch to
   `C:\Users\Administrator\vps_backup_repo` (`git clone --single-branch -b vps-backup ...`, then `core.autocrlf false`) and write
   `backup_private.json` again (`{"mask": {"<owner>": ["..."], "<city>": ["..."]}}`): without it nothing is backed up.
   Clone the branch `signal-kick` to `C:\Users\Administrator\signal_kick_repo` in the same way: `VPS_Signal_Watch` pushes from there.
8. **Tasks:** `Register-ScheduledTask -TaskName <name> -Xml (Get-Content -Raw scheduled_tasks\<name>.xml)` from an
   elevated PowerShell, for each file. Start the bot's task only after steps 4-6. Its `<Priority>4</Priority>` matters on one CPU: without
   that line a task runs below everything else. Eleven old tasks (accounts #1 and #2, the old watchdogs and fallbacks) were deleted on
   2026-12-26; they stand in this branch's history (0f5a58b) and may not come back without the owner's word.
9. **Claude Code:** install; restore `claude/memory` and `claude/settings.json`; start it in `C:\trading_bot`, answer
   the trust question once, turn on remote control; give it `HANDOFF_FOR_CLAUDE.md`; recreate the crons from
   `claude/crons.md`; put the new session id in `ClaudeBot\start_claude.ps1` (`$Session`).
10. **Check:** `python ClaudeBot\check_all.py` prints OK; `python ClaudeBot\daily_report.py --test`;
    `cd / && sha256sum -c ClaudeBot/accounts_baseline.txt` in Git Bash.

## How this backup is made
`ClaudeBot\backup_vps.py`, by the task `VPS_Backup`, every hour at minute 16: once a day after 20:00 UTC, and within the hour
when a script, a task's settings, one of Claude's notes or a bot's version has changed. Its head says what it takes and what
guards it: it masks the broker's server and the owner's name, and pushes nothing while any file holds a login, a password, a
key, a mail address or a public IP address. It never forces a push and writes into no bot's folder.

- By hand, after a change: `python ClaudeBot\backup_vps.py`. To see what it would do: `--check`.
- A new file is named in `backup_status.txt` (NEW) and stays on the server until somebody has read it and added it
  (`--add ClaudeBot/new.py`).
- This page, the handoff and `claude/crons.md` are written by hand in `C:\Users\Administrator\vps_backup_repo`; the next backup
  takes them along.
- `ClaudeBot\check_all.py` reports a backup that failed or is older than 26 hours.

Do one by hand before any move, and take the state files from the old server after its bots are disabled.
