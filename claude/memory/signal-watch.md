---
name: signal-watch
description: "Why a day's signal can be missing (Yahoo's daily row comes late or stays empty), the task VPS_Signal_Watch that starts the books when it comes, and why the gap is never filled by hand"
metadata:
  node_type: memory
  type: project
  originSessionId: 6aada66c-f0a7-426e-91e6-a251bf745b22
  modified: 2026-12-23T16:04:52.571Z
---

2026-12-23: the bots held all day because Yahoo's daily table had an empty row for Tuesday 2026-12-22 (all US funds and indices, both hosts)
until after 16:00 UTC. It was not the repository's private/public switch: the runs of 06:30 UTC, five hours earlier, lacked it too. The
owner asked for the reason and a fix, "find it and apply it before you come back to me".

- **How late is normal:** GitHub's three slots (00:47 to 08:55 UTC) really start about 06:30, 11:30 and 16:00. In December the session of the day
  before was mostly booked between 09:00 and 11:30 UTC; for 12-15 only by 15:17. Bitcoin's bar of the day before comes only between about 07:00 and 09:00 UTC,
  so "no close yet of BTC-USD" before that is no fault. Yahoo's empty row of 12-22 was filled in the night of 12-24, by 00:34 UTC.
- **Built:** ClaudeBot\signal_watch.py (tests beside it), task `VPS_Signal_Watch`, every 10 minutes, in the background since 2026-12-23 (S4U). When the books lack the newest finished
  session and Yahoo has it for all eight markets, it pushes an empty commit to the branch `signal-kick` (clone C:\Users\Administrator\signal_kick_repo);
  the workflow there starts aegis-book and hydra-v2-book on main, unchanged. Also after 12:00 UTC on a weekday when GitHub wrote no book that day.
  It pushes with the key of [[vps-backup-github]]: without it the cloud session has to start the books.
  Status: C:\Users\Administrator\signal_watch_status.txt; check_all.py says `WATCH: PROBLEMS` when it stopped or failed; daily_report.py prints
  its last 24 hours under SIGNALS.
- **Never put the missing price into the books by hand**, although Yahoo has it as "previous close": the next ordinary run takes the book a
  session back, and every bot version trades again on any session that is not the one executed last. The records are frozen as well.
- **A missed day costs nothing worth a change of the frozen bot:** 2008-2026, one day in 20 missed at random: 16.58% a year against 16.56%.

**Why:** the bots hold safely without a new session, but without this task a late one was traded only if a Claude session started the books by hand.
**How to apply:** when a rebalance is missing, read the status file first. After the freeze: the bot should refuse a session older than the one it
executed last. See [[repo-visibility]], [[code-freeze-dec-2026]], [[exness-vps-demo-bot]].
