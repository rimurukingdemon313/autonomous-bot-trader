---
name: mt5-background
description: "Since 2026-12-23 both running bots and their MT5 work in the background with nobody signed in to Windows; what an MT5 needs for that (no charts, password saved through its own login window)"
metadata:
  type: project
---

The owner, 2026-12-23: "أنا ما اريد ادخل على اي ويندوز انت سوي كل شي ولك كامل الصلاحيات". So nothing here may depend on a Remote Desktop sign-in, and the owner is never asked for one.

- **How it runs now:** `FTMO_Demo_Bot_fp1`, `VPS_Backup` and `VPS_Signal_Watch` are S4U tasks (no password stored, session 0). The bot opens its MT5 itself when it is closed, so
  the old watchdog and fallback tasks were deleted on 2026-12-26 (their XML: C:\Users\Administrator\archive\tasks_deleted_2026-12-26). The task as it was before: archive\FTMO_Demo_Bot_fp1_before_background.xml.
- **Priority (2026-12-26, the owner's yes):** the bots' tasks run at 4 (normal), the backup, the price watch and Claude at 7 (below normal, what Windows takes when a task's XML has no `<Priority>`). An MT5 gets
  the class of the task that opens it.
- **One MT5 per task:** a background task has 768 KB for windows, enough for one MT5 without charts. With the four default charts it hangs before it signs in ("MDI create failed" in its log):
  move `MQL5\Profiles\Charts\Default\*.chr` away.
- **The password must be saved in MT5:** a sign-in through the Python API alone does not keep it, and an MT5 without a saved sign-in makes no window at all in the background: the API only times
  out. What works with nobody at the desktop (proven 2026-12-24): the API opens MT5 with number, password and server; wait until its title shows the server; send its hidden main window the command
  32853 (File > Login to Trade Account); fill that window in with "Save password" ticked; close MT5 the ordinary way from the same task. A tool on the server does it.
- **Claude too:** `Claude_Remote_Watchdog` starts it within 5 minutes after a restart. Since 2026-12-24 start_claude.ps1 also hands it a first message, so that it makes its timed jobs
  again by itself (they die with the process; CronCreate's `durable` has no effect).
- **Proven on 2026-12-26** by a planned restart with nobody signed in: Windows 06:28:44 UTC, #5 06:32:12, Claude 06:34:05, #4 and its MT5 at its next run 06:42:30; Claude's timed jobs came back with `--resume`.
- To open a closed MT5: start its bot's task. Never start one from a Claude shell: it would take that shell's window memory.

**Why:** the server restarted several times in December while nobody was signed in, and the bots stood still for hours.
**How to apply:** a new account gets one S4U task and an MT5 prepared like this. See [[exness-vps-demo-bot]], [[vps-backup-github]].
