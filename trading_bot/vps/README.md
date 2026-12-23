# Exness MT5 DEMO on this VPS (branch `vps-exness-demo`, local only)

Runs `live/mt5_ftmo_executor.py` **unchanged** (demo lock, -3.8% daily / -8.0% total kill switches, order journal,
spread/slippage/swap log) against the owner's Exness demo account on <broker-server> (checked by a SHA-256 of the
login in the gitignored `.env`; the number itself is never written to any file, commit or log). Nothing here touches
`main` or the paper records.

| File | What |
|---|---|
| `run_exness_demo.py` | the runner: refuses any account other than `.env`'s login/server; all files go to `logs/` |
| `exness_symbol_report.py` | live spreads, contract sizes, lots, swaps for each market, via `symbols_get()` |
| `mt5_watchdog.py` | starts the Exness terminal if it is not running |
| `setup_exness_tasks.bat` | Task Scheduler: bot every 15 min (created disabled), watchdog every 5 min + at logon, symbol report weekdays |

Logs (gitignored): `logs/exness_demo_execution.csv`, `logs/exness_symbol_specs.csv`, `logs/bot_runs.log`,
`logs/ftmo_state.json`, `logs/ftmo_journal.jsonl`, `logs/ftmo_halt.json` (present = halted), `logs/ftmo_last_run.txt`.

Dry run: `"C:\Program Files\Python311\python.exe" vps\run_exness_demo.py --dry-run`
Go live on demo: `schtasks /Change /TN "Exness_Demo_Bot" /ENABLE` -- stop: `/DISABLE`.
