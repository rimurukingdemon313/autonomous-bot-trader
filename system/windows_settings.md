# Windows settings on the old VPS (Windows Server 2025, 1 CPU, 4 GB RAM)

- Timezone: US Pacific (the bots work in UTC; only the cron times depend on it).
- Windows Update: no automatic install or reboot (NoAutoUpdate=1, NoAutoRebootWithLoggedOnUsers=1, AUOptions=3),
  updates paused to 2027-01-20, active hours 06-24. The owner installs updates by hand about once a month, on a
  Saturday (markets closed). Reason: automatic updates restarted the VPS on 2026-12-14 and 2026-12-16 and stopped the
  bots. Registry exports from before the change: `ClaudeBot/registry_backup_20261216/*.reg`.
- RDP: disconnect and idle time limits 0 (a disconnected session keeps running, so the desktop tasks keep working).
- Power: High performance plan; hibernation off.
- No auto-logon (it would need the owner's Windows password). After a reboot with nobody logged on, account #4's task opens its MT5
  and trades in the background, and `Claude_Remote_Watchdog` starts Claude again (all S4U tasks).
- Task priority: 4 (normal) for the bot's task, 7 (below normal, what Windows takes when nothing is written) for the backup, the
  price watch and Claude, since 2026-12-26: on one CPU the bot goes first.
- Virus scan (Defender), since 2026-12-26, by the owner's order: at most 20% of the CPU and at low priority, also when the server is idle; one
  full scan a week, Sunday 00:05 on the server's clock (markets closed). Real-time protection stays on, nothing is left out of it:
  `Set-MpPreference -ScanAvgCPULoadFactor 20 -EnableLowCpuPriority $true -DisableCpuThrottleOnIdleScans $false -ScanParameters FullScan
  -ScanScheduleDay Sunday -ScanScheduleTime 00:05:00 -RandomizeScheduleTaskTimes $false`
- The browser's two update tasks (`MicrosoftEdgeUpdateTaskMachine*`) are switched off, by the same order.
- Memory: each MT5 terminal uses about 130 MB; about 1.9 GB stays free with two of them and Claude running.
