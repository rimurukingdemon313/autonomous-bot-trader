---
name: vps-heavy-tests
description: "How to run the repo's tests and mutants on this 1-CPU VPS without slowing the bots or corrupting the work clone"
metadata:
  type: reference
---

- Run mutants on a separate copy (git archive HEAD plus the changed files), never in C:\Users\Administrator\work\abt_task1:
  the runner rewrites the source for each mutant. On 2026-12-22 a stopped run kept going (TaskStop ended bash, not the
  python under it) and put an old, mutated executor back over a new edit.
- After TaskStop on Windows, look for the python child (Get-CimInstance Win32_Process, CommandLine) and stop it by its PID.
- Then rebuild or hash-check the file before testing or committing it.
- nice -n 19 for anything long, and nothing heavy 15:00-19:30 UTC (the rebalance window). Full suite needs PYTHONUTF8=1.
- MetaQuotes' `mt5setup.exe /auto` empties %TEMP% when it ends (2026-12-23: every scratchpad file was gone). Keep work files in
  C:\Users\Administrator\work, and install MT5 only when nothing in the scratchpad is needed.
- A new loop in the executor must end by itself even if a helper misbehaves: a mutant showed two that did not.

**Why:** the live demo bots share this one CPU, and a wrong file could have been committed. See [[exness-vps-demo-bot]].

2026-12-23: a scan that read whole MT5 folders stalled the server twice (19:38 and 21:00 UTC); Demo #4's bot missed an hour. Name small folders, skip `bases` and `.git`, set a timeout.
