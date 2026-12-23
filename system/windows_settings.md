# Windows settings on the old VPS (Windows Server 2025, 1 CPU, 4 GB RAM)

- Timezone: US Pacific (the bots work in UTC; only the cron times depend on it).
- Windows Update: no automatic install or reboot (NoAutoUpdate=1, NoAutoRebootWithLoggedOnUsers=1, AUOptions=3),
  updates paused to 2027-01-20, active hours 06-24. The owner installs updates by hand about once a month, on a
  Saturday (markets closed). Reason: automatic updates restarted the VPS on 2026-12-14 and 2026-12-16 and stopped the
  bots. Registry exports from before the change: `ClaudeBot/registry_backup_20261216/*.reg`.
- RDP: disconnect and idle time limits 0 (a disconnected session keeps running, so the desktop tasks keep working).
- Power: High performance plan; hibernation off.
- No auto-logon (it would need the owner's Windows password). After a reboot with nobody logged on, the S4U tasks
  `Claude_NoLogon_Fallback_1/_2/_4` run the watchdogs and bots in session 0, and `Claude_Remote_Watchdog` restarts Claude.
- Memory: each MT5 terminal uses about 130 MB; with three terminals about 1.2 GB stays free.
