@echo off
setlocal
rem ==========================================================================
rem  MT5 DEMO bot (an FTMO or Exness demo account): one-click setup on a Windows VPS. DEMO accounts only.
rem  Usage: setup_ftmo_vps.bat [STRATEGY] [ACCOUNT] ["C:\path\to\terminal64.exe"] [portable]
rem    STRATEGY: AEGIS_SAFE (default), AEGIS_PRO, HYDRA_V2_SAFE, HYDRA_V2_PRO, TITAN_MAX_EVAL, TITAN_MAX_FUNDED,
rem              TITAN_ULTRA_EVAL, TITAN_ULTRA_FUNDED, SEC_TSMOM4_EVAL, SEC_TSMOM4_FUNDED, HYDRA3_PRO, HYDRA3_STRICT
rem    ACCOUNT:  leave empty for the first account; a name such as demo2 for a second one, which keeps its own
rem              files in live\accounts\demo2 and runs on the MT5 terminal given as the third argument;
rem              add the word portable if that terminal was installed with /portable.
rem  First: MT5 installed and logged in to the DEMO account with "Save password" ticked, Algo Trading ON.
rem ==========================================================================
set "HERE=%~dp0"
set "BOT=%~dp0mt5_ftmo_executor.py"
set "STRATEGY=%~1"
if "%STRATEGY%"=="" set "STRATEGY=AEGIS_SAFE"
set "ACCOUNT=%~2"
set "TERMPATH=%~3"
set "PORTABLE=%~4"
set "TASK=FTMO_Demo_Bot"
set "ACCT_ARG="
if not "%ACCOUNT%"=="" set "TASK=FTMO_Demo_Bot_%ACCOUNT%"
if not "%ACCOUNT%"=="" set "ACCT_ARG=--account %ACCOUNT%"
if not "%ACCOUNT%"=="" if not exist "%HERE%accounts\%ACCOUNT%" mkdir "%HERE%accounts\%ACCOUNT%"
if not "%ACCOUNT%"=="" if not "%TERMPATH%"=="" >"%HERE%accounts\%ACCOUNT%\terminal.txt" echo %TERMPATH%
if not "%ACCOUNT%"=="" if not "%TERMPATH%"=="" if /i "%PORTABLE%"=="portable" >>"%HERE%accounts\%ACCOUNT%\terminal.txt" echo portable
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
echo Scheduling %TASK% every 15 minutes, every day. Each run reopens MT5 if it was closed and checks the kill
echo switches; it rebalances once per paper session, 15:00-19:30 UTC, Monday to Friday.
schtasks /Create /F /SC MINUTE /MO 15 /TN "%TASK%" /TR "\"%PYW%\" \"%BOT%\" --strategy %STRATEGY% %ACCT_ARG%"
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
  echo Scheduling an hourly copy of every account's logs to the vps-logs branch on GitHub. The first copy runs now:
  echo GitHub may open a sign-in window once. The repository is public, so the logs will be too.
  schtasks /Create /F /SC HOURLY /TN "FTMO_Demo_Bot_Logs" /TR "\"%PYW%\" \"%HERE%sync_logs.py\""
  "%PY%" "%HERE%sync_logs.py"
)
echo.
echo Dry run: reads the account and the paper record, prints the plan, sends NO order.
"%PY%" "%BOT%" --strategy %STRATEGY% %ACCT_ARG% --dry-run
echo.
echo Done. Keep MT5 logged in, Algo Trading ON. Close the Remote Desktop window; do not sign out.
echo To stop this bot: schtasks /Delete /TN "%TASK%" /F
pause
