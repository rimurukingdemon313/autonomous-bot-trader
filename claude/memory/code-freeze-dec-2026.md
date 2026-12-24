---
name: code-freeze-dec-2026
description: "Owner's code freeze from 2026-12-19; lifted 2026-12-21 for Task 1 only (broker-side SL + day-start flag, Demo #4), done the same day; 1.11.0 and 1.12.0 followed on 2026-12-22 by the owner's orders; frozen again"
metadata:
  node_type: memory
  type: feedback
  modified: 2026-12-21T19:43:53.507Z
  originSessionId: 6aada66c-f0a7-426e-91e6-a251bf745b22
---

From 2026-12-19 the owner ordered a full code freeze: do not touch Demo #1, Demo #2 or Demo #4 (no code, no
profile, no task changes) and do not implement the plan's TODOs. Only monitor: the hourly silent check, the 12:00
Baghdad report, and Demo #4's launch (first rebalance done Monday 2026-12-21 15:12 UTC, 3 of 3 orders).

**Lifted for Task 1 only, 2026-12-21, in the owner's words:** add the optional visible broker-side stop loss (set within
60 s) with its tests, and install it on Demo #4 only, never touching Demo #1 or Demo #2. In the same update, or as a
small next step if easy, make the daily-reset time configurable (config/flag) so it can match <firm> exactly once <firm>
confirms (bot: Prague midnight; plan: <firm> 00:00 GMT+2). Stay on the <firm> (5%/10%) settings; a Tier 2 profile only if the
owner switches to a firm with nearer limits. Keep the plan local: never push it to the public repo.

**Task 1 done 2026-12-21:** executor 1.10.0 on main (e7b2c54): `--broker-sl on|off` and `--day-start
prague|ny-close|utc±H[:MM]`, account-kept settings like the profile. Deployed to Demo #4 only (details in
[[exness-vps-demo-bot]]). Day start first left on prague, then set to ny-close by the owner (below). The freeze is back in force for everything else, Task 1's own follow-ups included unless the owner asks.
Same evening the owner ordered, Demo #4 only: pull the cloud's 1.10.1 (lost-answer fix in set_stop) and switch
day_start to ny-close. Done at 20:27 UTC (see [[exness-vps-demo-bot]]).
2026-12-22 the owner ordered audit points 1-6 as 1.11.0, Demo #4 only: done ([[executor-audit-2026-12-22]]). The second batch
is reviewed with the owner next; until they approve it, everything stays frozen.

**Why:** the owner wants Demo #4 to rehearse the plan's first account exactly, with zero rule breaches.
**How to apply:** everything else stays frozen until the owner lifts it in their own words: no other code, no change
to Demo #1/#2, their tasks, terminals or log sync, no Tasks 2-3, no TODO 4-5. Executor changes go to main through the
tests (VERSION bump, every mutant killed), then the cloud session is told what changed ([[master-plan-v2]]). During
the freeze the crons' Start-ScheduledTask "safe fixes" are not run; faults are reported only (the watchdogs restart
MT5 by themselves every 5 minutes).

2026-12-22 evening: the owner ordered the whole second batch as 1.12.0, then a freeze of the bot's
code. It is on main and Demo #4. **From here the bot's code is frozen until the owner lifts it**: findings are reported, not coded, and
nothing changes without a new order in the owner's own words.

- **1.13.0 waits (2026-12-24):** the cloud session's branch `review/1.13.0` (f21396a: older session not traded again, stops moved before a new profile is judged, whole book or nothing on a
  non-demo account, names with a slash). Reviewed here, 415 of 415 tests passed on Windows, one remark sent (a market disabled for hours also blocks reductions). Not on main, not installed:
  only after the owner lifts the freeze in this chat.
