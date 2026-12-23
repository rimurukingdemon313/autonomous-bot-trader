---
name: executor-audit-2026-12-22
description: "Audit of executor 1.10.1 for <firm>/<firm> rules (2026-12-22): 12 findings; 1-6 fixed in 1.11.0, 8-12 and the rest in 1.12.0, both on Demo #4; 7 is a preset (bf_*)"
metadata:
  type: project
---

Owner asked (2026-12-22) for a read-only audit of live/mt5_ftmo_executor.py 1.10.1; no edit, commit or account touched.
Each finding was reproduced on a separate copy with the fake broker; line numbers are dab058c's.

Critical: (1) limits watch equity only (405, 408), <firm>'s 2-step page counts closed balance; newest tickets are closed first
(560). Replay 2008-2026 (in-sample, daily bars): 6.4% / 11.1% of phase-1 starts (2008-19 / 2020-26) and 2.6% / 0.9% of
phase 2 break it unseen; closing the best ticket first plus banking open profit brings phase 1 to about 1-1.6%.
(2) A position can stay without a stop up to 15 min: opening answer lost (751-756, 1168), stop request lost or 10031
(884-885, never retried in the run), fill listed later than ~0.5 s (1162-1165, not even flagged), one unreadable account
read, crash. Fix: put the stop in the opening order, re-read up to 45 s, else close; journal has no times on fills/stops.
High: (3) flatten stops at the first unanswered close or unreadable read (933-941) and a locked state file blocks the kill
(1024, 1036); (4) state written without fsync or backup (604-613), corrupt = no kill switch, deleting it re-bases the
total floor; (5) <firm> phase 1 needs +10%, fp_phase1_balanced locks at +8.2%; (6) a refused close counts as executed
(1160, 1174) and a missing quote too (1115). <firm>: -4.3/-9.4% are past its 4/8% (9 days since 2008 even with
stops); its reset is 23:30-23:59 CET, so use prague, plus Tier 2 and --broker-sl on.
Medium: weekend/holiday stop budget has no gap room (worst 2025-01-27, -5.1%; 3.5% budget gives -4.7%); day reference
read up to 15 min after the reset (matters for <firm>/<firm>, not <firm>); ny-close and utc+2 differ 2027-03-14
to 2027-11-07; partial fill 10010 counts as full (126, 763); the login is never checked.
Fine: no duplicate orders after a crash or with two runs at once; DST rule exact to 2035; correlation assumed at its worst.
Not confirmed on <firm>'s open pages: the 60-second stop rule and the 00:00 GMT+2 reset (its help centre refuses bots).

**Why:** the owner wants zero avoidable breaches before the first paid account.
**How to apply:** points 1-6 are done: 1.11.0, on Demo #4 since 2026-12-22 ([[exness-vps-demo-bot]]). The second batch waits for
the owner's own approval ([[code-freeze-dec-2026]]) and is wanted early: points 8-12, the server-name lock
(line 366 of 1.10.1), and what the cloud session added: two runs at the same time could double a position, bitcoin's stops alone
over a weekend while the winners' markets are closed, <firm>'s 3 profitable days. Point 7 (<firm>) only if it replaces <firm>.
The owner will confirm <firm>'s written answers when its e-mail comes.

## 2026-12-22 evening: the second batch is done (1.12.0, main 7c6806f, Demo #4 only)
Points 8 to 12, the opt-in for an account that is not a demo, two runs at once, bitcoin over a weekend, a zero equity reading, a
half-loaded position list, old daily bars, hangs inside MT5 (the MetaTrader5 package never releases Python's lock: only
faulthandler can end it), partial fills. Point 7 exists as optional presets <profile> / <profile> / <profile>.
Still open: <firm>'s written answers; <firm>'s 3 profitable days per phase (not checked by the bot); withdrawals count as a loss
(Task 2 of the plan, before the first funded account).
