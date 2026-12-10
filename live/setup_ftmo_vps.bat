@echo off
setlocal
rem ==========================================================================
rem  MT5 DEMO bot (an FTMO or Exness demo account): one-click setup on a Windows VPS. DEMO accounts only.
rem  Usage: setup_ftmo_vps.bat [AEGIS_SAFE ^| AEGIS_PRO ^| HYDRA_V2_SAFE ^| HYDRA_V2_PRO]
rem  First: MT5 installed and logged in to the DEMO account with "Save password" ticked, Algo Trading ON.
rem ==========================================================================
set "HERE=%~dp0"
set "BOT=%~dp0mt5_ftmo_executor.py"
set "STRATEGY=%~1"
if "%STRATEGY%"=="" set "STRATEGY=AEGIS_SAFE"
set "PY="
for /f "delims=" %%P in ('py -3 -c "import sys; print(sys.executable)" 2^>nul') do set "PY=%%P"
if not defined PY for /f "delims=" %%P in ('python -c "import sys; print(sys.executable)" 2^>nul') do set "PY=%%P"
if not defined PY (
  echo Python 3 was not found. Install 64-bit Python 3.11 from python.org, tick "Add python.exe to PATH", run this again.
  pause
  exit /b 1
)
echo Using Python: %PY%
rem The scheduled runs use pythonw.exe when it is there, so no console window opens every 15 minutes.
set "PYW=%PY:python.exe=pythonw.exe%"
if not exist "%PYW%" set "PYW=%PY%"
"%PY%" -m pip install --upgrade pip
"%PY%" -m pip install --upgrade MetaTrader5
if errorlevel 1 (
  echo Installing the MetaTrader5 package failed.
  pause
  exit /b 1
)
echo.
echo Scheduling the bot every 15 minutes, every day. Each run reopens MT5 if it was closed and checks the kill
echo switches; it rebalances once per paper session, 15:00-19:30 UTC, Monday to Friday.
schtasks /Create /F /SC MINUTE /MO 15 /TN "FTMO_Demo_Bot" /TR "\"%PYW%\" \"%BOT%\" --strategy %STRATEGY%"
if errorlevel 1 (
  echo Creating the scheduled task failed.
  pause
  exit /b 1
)
echo.
where git >nul 2>nul
if errorlevel 1 (
  echo Git was not found: the hourly copy of the logs to the vps-logs branch is not scheduled.
) else (
  echo Scheduling an hourly copy of the logs to the vps-logs branch on GitHub. The first copy runs now:
  echo GitHub may open a sign-in window once. The repository is public, so the logs will be too.
  schtasks /Create /F /SC HOURLY /TN "FTMO_Demo_Bot_Logs" /TR "\"%PYW%\" \"%HERE%sync_logs.py\""
  "%PY%" "%HERE%sync_logs.py"
)
echo.
echo Dry run: reads the account and the paper record, prints the plan, sends NO order.
"%PY%" "%BOT%" --strategy %STRATEGY% --dry-run
echo.
echo Done. Keep MT5 logged in, Algo Trading ON. Close the Remote Desktop window; do not sign out.
echo To stop the bot: schtasks /Delete /TN "FTMO_Demo_Bot" /F
pause
