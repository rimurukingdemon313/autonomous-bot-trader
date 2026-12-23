# Keeps the owner's Claude session (remote control on) running. No password or account number is kept here.
#   (no switch)  desktop icon "Claude Bot": opens the session, or brings its window forward
#   -Logon       task "Claude_Remote_Logon": opens it in a window on the desktop after a Windows logon
#   -Watchdog    task "Claude_Remote_Watchdog", every 5 minutes: starts it whenever no claude process runs.
#                Somebody logged on: through the logon task, so the window is visible. Nobody: here, in the background.
#   -Check       prints the state and starts nothing
#   -Test        runs an empty session named Test-VPS instead, without looking at running ones
# It starts in C:\trading_bot because the owner's "trust this folder" answer is saved for that folder. For the home
# folder Claude asks again at every start, which would leave an unattended start waiting for a key.
param([switch]$Logon, [switch]$Watchdog, [switch]$Check, [switch]$Test)

$Session = '6aada66c-f0a7-426e-91e6-a251bf745b22'
$Claude = 'C:\Users\Administrator\.local\bin\claude.exe'
$StartDir = 'C:\trading_bot'
$Options = @('--resume', $Session, '--remote-control', 'Claude-Bot-VPS', '--permission-mode', 'auto')
$Log = Join-Path $PSScriptRoot 'claude_watchdog.log'
$LockFile = Join-Path $PSScriptRoot 'claude.lock'

function Write-Note($text) {
    "$([DateTime]::UtcNow.ToString('yyyy-MM-dd HH:mm:ss')) UTC | windows session $((Get-Process -Id $PID).SessionId) | $text" |
        Out-File $Log -Append -Encoding utf8
}
function Get-Claude { Get-Process claude -ErrorAction SilentlyContinue | Select-Object -First 1 }

Set-Location $StartDir
if ($Test) {
    Write-Note 'TEST start'
    & $Claude --remote-control Test-VPS --permission-mode plan
    Write-Note "TEST ended, exit $LASTEXITCODE"
    exit 0
}

$running = Get-Claude
$desktop = Get-Process explorer -ErrorAction SilentlyContinue | Where-Object { $_.SessionId -gt 0 } | Select-Object -First 1

if ($Check) {
    "claude running: $([bool]$running)$(if ($running) { " (windows session $($running.SessionId))" })"
    "somebody logged on: $([bool]$desktop)"
    "would run in ${StartDir}: claude $($Options -join ' ')"
    exit 0
}

if ($running) {
    if (-not $Logon -and -not $Watchdog) {
        # Walk up from claude.exe to the window that hosts it and bring that window forward.
        $shell = New-Object -ComObject WScript.Shell
        $id = $running.Id
        for ($i = 0; $i -lt 5 -and $id; $i++) {
            $p = Get-Process -Id $id -ErrorAction SilentlyContinue
            if ($p -and $p.MainWindowHandle -ne 0 -and $shell.AppActivate($p.Id)) { exit 0 }
            $id = (Get-CimInstance Win32_Process -Filter "ProcessId=$id").ParentProcessId
        }
        $null = $shell.Popup('Claude is already running in the background. Use it from the phone.', 8, 'Claude Bot', 64)
    }
    exit 0
}

if ($Watchdog -and $desktop) {
    Write-Note 'claude was not running: starting the logon task'
    Start-ScheduledTask -TaskName Claude_Remote_Logon
    exit 0
}

# Held for as long as Claude runs, so two starters can never open the same conversation twice.
try { $lock = [IO.File]::Open($LockFile, 'OpenOrCreate', 'ReadWrite', 'None') } catch { exit 0 }
try {
    Write-Note "starting claude ($(if ($Watchdog) { 'watchdog, nobody logged on' } elseif ($Logon) { 'logon task' } else { 'desktop icon' }))"
    $Host.UI.RawUI.WindowTitle = 'Claude Bot'
    & $Claude @Options
    Write-Note "claude ended, exit $LASTEXITCODE"
} finally { $lock.Close() }
