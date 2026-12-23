# Session crons (CronCreate) as of 2026-12-23

They live only inside a running Claude session and expire after 30 days: recreate them after a move or a restart
when they are gone, and before they expire. Times below are for the old VPS, whose clock is US Pacific. The daily
report must fire at 09:00 UTC (12:00 Baghdad); the scheduler adds about 30 minutes to a recurring job, hence 00:30
Pacific in winter. After US daylight saving starts in March, move it one hour (01:30 Pacific). On a VPS in another
timezone, convert from UTC.

## Hourly silent check: cron `47 * * * *`, recurring
```
Hourly silent check of the three Exness demo accounts (#4 first priority, then #2, then #1; account #3 was deleted on 2026-12-19 at the owner's request and must not come back). Run: & "C:\Program Files\Python311\python.exe" C:\Users\Administrator\ClaudeBot\check_all.py (timeout 600000 ms). If it prints OK: reply with only "✓" and nothing else, no notification (the owner asked not to be messaged unless there is a fault). If it prints PROBLEMS: run it once more after about a minute; if it is still failing, send one PushNotification in Iraqi Arabic (under 200 chars, no login number, no password) that starts with the account (الحساب الرابع / الثاني / الأول) and names the fault, and explain it briefly in the chat. Exception: "ACC4 ... TARGET reached" is good news (account #4 hit its +8% target and stopped by design): push it once as good news, never restart anything for it. Do not push again for the same ongoing fault in later checks; push once when it is fixed. Safe fixes only, for a stopped MT5 or bot: Start-ScheduledTask Exness_MT5_Watchdog_fp1 or FTMO_Demo_Bot_fp1 (ACC4), Exness_MT5_Watchdog_Acc2 (ACC2), Exness_MT5_Watchdog (ACC1). Never place, close or change trades, never edit the executor or frozen files, never delete ftmo_halt.json. If this run is marked as the job's last one before it expires, create the same job again with CronCreate.
```
The daily loss that warns on account #2 (-2.5%) is not a stopped bot: it is pushed once and then only told in the chat until
it has passed. `BACKUP: PROBLEMS` is a fault of the backup, not of an account.

## Daily report: cron `30 0 * * *` (Pacific, winter), recurring
```
Daily report for the owner at 12:00 noon Baghdad time (09:00 UTC; the scheduler adds about 30 minutes to the cron time). Run: & "C:\Program Files\Python311\python.exe" C:\Users\Administrator\ClaudeBot\daily_report.py (timeout 600000 ms; it is read-only and saves today's equity). Then write the report in the chat in Iraqi Arabic, gender-neutral. The owner wants the amount in each account (for example 102,916$), not the profit: lead with a simple table of the three accounts in this order: الحساب الرابع (the owner's top priority; also say how far it is from its +8% target and from its stops -3.4% day / -7.5% total), then الثاني, then الأول, with the equity now and the equity at the previous report, plus the sum; no profit or percent columns. Account #3 was deleted on 2026-12-19: never list it. Then, in a few short lines, the orders executed in the last 24 hours and any fault or bot outage in that time. Keep it short and honest: no profit promises, say when markets were closed. Never include a login number or password. Also send one PushNotification (under 200 chars) with the three account amounts, #4 first. Never place, close or change trades. If this run is marked as the job's last one before it expires, create the same job again with CronCreate.
```

## One-shot checks of executor 1.12.0's first closure on account #4 (Pacific times)
`50 8 24 12 *` (Thursday 16:50 UTC, before the markets shut for Christmas) and `20 16 27 12 *` (Monday 2026-12-28, 00:20 UTC):
read-only checks that the stops moved nearer before the closure, only toward the price in it, and back after it. The stops share
2.77% (3.4% x 3.5/4.3) in it. Other one-shot jobs are in Claude's private notes.
