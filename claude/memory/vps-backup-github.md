---
name: vps-backup-github
description: "The VPS's automatic public backup (branch vps-backup) by ClaudeBot\\backup_vps.py, task VPS_Backup, since 2026-12-22: daily and after every change; what stays local"
metadata:
  type: reference
---

The owner (2026-12-19): save everything on GitHub so a move to another VPS keeps everything. On 2026-12-22: "أريده كل يوم او كل
شي يسوي backup", then in this chat the yes to install it, "بدون لمس أي حساب".

- **Script:** C:\Users\Administrator\ClaudeBot\backup_vps.py; its source, 68 tests and steps are on the branch `review/backup`
  (clone C:\Users\Administrator\work\backup_tool). The cloud session wrote it; I changed how it knows the accounts' numbers:
  it reads them on every run from each MT5's own common.ini, because the owner's rule is that a login number stands in no
  other file. It checks them against ftmo_account.json (#4) and the hash in .env (#1).
- **GitHub key (since 2026-12-24):** the saved GitHub sign-in was emptied by the restarts of 2026-12-23. The pushing clones (vps_backup_repo, signal_kick_repo, work\claude_mail,
  work\abt_task1) now push over SSH with C:\Users\Administrator\.ssh\vps_repo_key (Administrator and SYSTEM only, never published); reading stays on https. The owner allowed
  its public half on the repository's Deploy keys page (write access) on 2026-12-24; pushes work since 07:16 UTC. "Permission denied (publickey)" or "the repository exists" would mean that it was removed.
- **Task:** VPS_Backup, in the background (S4U), every hour at minute 16, `--auto`: once a day after 20:00 UTC, and within the hour after a change of a
  script, a task, one of these notes or a bot's version. Status: C:\Users\Administrator\backup_status.txt; check_all.py reports
  BACKUP: PROBLEMS when it failed or is older than 26 hours.
- **A file or task that is gone here stays in the branch** until it is deleted in vps_backup_repo too: do that for tasks, or a restore brings them back.
- **After changing something:** `python ClaudeBot\backup_vps.py`. A new file is only named (NEW) until I have read it and
  added it with `--add`.
- **These notes are published by it, and so is the index MEMORY.md:** no line of it may sum up a private note. Anything private goes only into a note named `*-private.md` or `master-plan*`: those,
  every plan (`MASTER_PLAN*`), logins, passwords, .env files and ftmo_account.json are never taken. Names to mask:
  C:\Users\Administrator\backup_private.json (this user and SYSTEM only).
- **Its folder:** C:\Users\Administrator\vps_backup_repo (never inside the 8.4 GB C:\trading_bot repo), a clone of the one branch, 1 MB. On 2026-12-24 a bare `git fetch origin` of mine loaded the
  whole repository into it (9.5 GB, removed on 2026-12-26): clone with `--single-branch`, and name the branch in every fetch. README.md (the restore
  guide), HANDOFF_FOR_CLAUDE.md and claude/crons.md are written there by hand; the next backup takes them along. Keep them
  true when an account, a task or a cron changes.
- After `git am` of account #1's 5 patches the tree is d8610ade; the VPS's own branch is 0443682b, and the only difference is
  the masked server name in vps/README.md.
- `vps-logs` `backup/2026-12-19/` is an older masked snapshot, with a REBUILD.md.

**Why:** a lost VPS must be rebuilt from GitHub without the owner's help, and nothing private may stand there.
**How to apply:** before a VPS move, run it by hand and copy the state folders fresh. Never run one account's bot on two VPSs
at once. See [[exness-vps-demo-bot]], [[owner-standing-rules]] and [[github-history-private]].
