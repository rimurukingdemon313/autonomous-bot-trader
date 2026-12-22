# The VPS's automatic backup

The owner's order of 2026-12-22, in the cloud session's chat: "أريده كل يوم او كل شي يسوي backup" (every day, or at every
change, make a backup). `backup_vps.py` does both. It is not part of the bot, and this branch never goes to main.

- **When:** an hourly task runs it with `--auto`. It backs up once a day after 20:00 UTC, and within the hour when a
  script, a plan, a task's settings, Claude's memory or a bot's version has changed. After a change, run it by hand.
- **Where:** `vps-backup`, one commit each time, so every day can be had back. It never forces a push.
- **What stays private:** see the head of the script. A file is never published because it is new: it is named in the status
  until somebody has read it and added it.

## To install it (the VPS session)
1. Read `backup_vps.py` and copy it to `C:\Users\Administrator\ClaudeBot\`. Correct `PLACES` where a path is not right.
2. Write `C:\Users\Administrator\backup_private.json`, readable by Administrator and SYSTEM only, without printing it:
   ```
   {"never": {"account1": "...", "account2": "...", "fp1": "..."},
    "mask": {"<broker-server>": ["..."], "<owner>": ["..."], "<city>": ["..."]}}
   ```
   `never` takes each account's number, and any password that was ever typed in a chat. The names of the folders under
   `live\accounts` are its keys: a new account is not backed up, and nothing else either, before its number is there. `mask`
   takes the owner's name and city in every spelling the plans use, in Latin and in Arabic letters.
3. `python backup_vps.py --check`. Read each file it calls NEW, and add the ones that belong in the backup with `--add`.
4. In `vps_backup_repo`, bring `README.md` and `HANDOFF_FOR_CLAUDE.md` up to date. The guide still builds account #4 with
   `b4248a61` (1.9.0). Let it point to `system/bots.txt`, which the script writes: the commit and the version of each folder.
   Say that `ftmo_account.json` is not in the backup and that the first run makes a new one.
5. `python backup_vps.py`, then look at the branch on GitHub.
6. The task `VPS_Backup`: every hour at minute 20 (the bot runs at 12, 27, 42 and 57), `pythonw.exe` with `--auto`, a limit of 10
   minutes, one instance, the same user as the other tasks. No bot's task is touched.
7. `check_all.py`, one more check: `C:\Users\Administrator\backup_status.txt` is younger than 130 minutes, says `OK` after its
   time, and its `last backup` is less than 26 hours old. NEW is no fault: write it in `vps.md`.
8. Prove that it can be built again, without touching a bot: register `VPS_Backup` once more from GitHub's copy under another
   name, disabled, compare the two and delete the copy; and read account #4's `ftmo_state.json` from GitHub's copy.
