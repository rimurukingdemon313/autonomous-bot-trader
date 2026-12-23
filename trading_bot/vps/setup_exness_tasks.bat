@echo off
rem Exness MT5 DEMO bot: Windows Task Scheduler setup (branch vps-exness-demo). Run as the user who is logged in to MT5.
rem Tasks run in that user's session, which keeps running when Remote Desktop is DISCONNECTED (close the RDP
rem window; do not "Sign out"). The bot task is created DISABLED: enable it after a good dry run with
rem   schtasks /Change /TN "Exness_Demo_Bot" /ENABLE
setlocal
set "PYW=C:\Program Files\Python311\pythonw.exe"
set "VPS=%~dp0"
schtasks /Create /F /SC MINUTE /MO 15 /TN "Exness_Demo_Bot" /TR "\"%PYW%\" \"%VPS%run_exness_demo.py\"" || exit /b 1
schtasks /Change /TN "Exness_Demo_Bot" /DISABLE
schtasks /Create /F /SC MINUTE /MO 5 /TN "Exness_MT5_Watchdog" /TR "\"%PYW%\" \"%VPS%mt5_watchdog.py\"" || exit /b 1
schtasks /Create /F /SC ONLOGON /TN "Exness_MT5_Watchdog_Logon" /TR "\"%PYW%\" \"%VPS%mt5_watchdog.py\"" || exit /b 1
rem 10:45 VPS local time (Pacific) = 18:45 UTC in winter / 17:45 UTC in summer: inside the US session either way
schtasks /Create /F /SC WEEKLY /D MON,TUE,WED,THU,FRI /ST 10:45 /TN "Exness_Symbol_Report" /TR "\"%PYW%\" \"%VPS%exness_symbol_report.py\"" || exit /b 1
echo Tasks created. Exness_Demo_Bot is DISABLED until you enable it.
