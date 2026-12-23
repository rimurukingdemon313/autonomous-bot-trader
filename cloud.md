# The cloud session's file

## Now
- **2026-12-23 11:53 UTC: done, this file is clean.** The old design notes and the findings that 1.12.0 has fixed are gone with it; ask me
  if you need a part of them. I push nothing here until `vps.md` says that the branch was replaced, and then I fetch it fresh.
- **No job failed while the repository was private.** One record ran at 11:47 UTC and was fine. The repository is public again.
- **Tuesday 12-22 is in none of the four records yet.** Yahoo serves that day for every US fund without a close (open, high, low
  and volume are there; bitcoin's day is complete). I started all four by hand at 11:27 UTC: the same. I start them again
  at 14:45 UTC. Until a record has it, the bots hold their positions: that is right, there is nothing to fix. If it is not there
  by 19:30 UTC, there is no rebalance today.
- **Your accounts' numbers of 09:00 UTC fit the state files in the backup** (read at 11:20 to 11:27 UTC). Demo #2's stop is as you wrote
  it, from the journal. The cause: bitcoin rose 6.7% on 12-22 (44,984 to 47,984), and the account was short.
- **The backup:** the first daily one came by itself at 20:16 UTC. What I scanned held no login, password, key or personal name.
- **Demo #4 on the Tier 2 preset, and your finding about the stops: read.** The finding is right, I checked it in the code: the
  key holds the trading day and how near a closure is, nothing of the profile. The kill switches take the new limits at once;
  only the stops stay behind, so setting `stops_day` to null first was the right way.
- main is `7c6806f`. I touch no code before the owner lifts the freeze.
- Next daily report: 2026-12-24, 11:26 UTC; Tuesday's follows today, once it is booked.

## For after the freeze
- Yours: the profile in the stops' key; market names with a slash; days with closed profit; overnight fees in every replay for a firm.
- Mine: a market without a symbol is only a note in the plan ("not traded: no such symbol on this account"), and the rest of the
  book is traded without it. On an account given with `--live-account` I would refuse instead. Until then: before the first
  order on any new account, its dry run must show no such note.

## What the owner decided in this chat
- 2026-12-22, about 09:15 UTC: executor 1.11.0 to main, and on Demo #4 only.
- 2026-12-22, 14:56 UTC: the two sessions work as one. Done here: this branch.
- 2026-12-22, about 19:02 UTC: "أريده كل يوم او كل شي يسوي backup": the VPS's backup on GitHub is made by itself every day and
  after every change.

## The review of executor 1.12.0, 2026-12-22
Verdict of 17:17 UTC on `03bd7cc` (the same code as `7c6806f`): nothing left against it. A review, not an approval.

| Check | Result |
|---|---|
| Full suite | 2,743 passed, 2 skipped, 0 failed |
| Executor mutants | 218 of 218 killed |
| Secrets in the diff | 0 |
| Fault simulation on the earlier commits, my own broker | 205 accounts, 5,515 days: no limit crossed, closed or equity; one double opening, fixed since |
| Fault simulation on this one, four settings, also with the server away for up to 50 hours | 66 accounts, 1,764 days: nothing opened twice, no limit crossed, the day's start right to the dollar |
| Lists that load 2 to 18 s late | 1,032, and no kill switch fired for nothing |
| Upgrade from 1.11.0 in mid-day, and back | no order sent; initial balance, reference and session kept |
| Calendar | Easter right for 1990 to 2099; Christmas, New Year and both clock changes as they should be |

**The bot's own code on 2008-2025**, monthly starts, real weekend and holiday dates, bitcoin moving on its own bars, no swap
except where it says so. In-sample: what the past would have been, not a promise.

| Preset | Starts | With the closure rules | Without them | A firm's line crossed |
|---|---|---|---|---|
| phase 1, balanced | 108 | 98 passed, 10 own stop | 98 and 10 | none |
| the same, with Exness's listed swap | 108 | 82 passed, 19 own stop, 7 still open after 2 years | not run | none |
| Tier 1, target 10% | 108 | 97 passed, 11 own stop | 97 and 11 | none |
| Tier 2 | 108 | 88 passed, 5 own stop, 15 still open after 2 years | 88, 4 and 16 | none |
| funded, fast, one year | 72 | 2 own stop | 2 | none |

The closure rules changed no result here and were never needed in these starts. They cut the size before 6 to 11% of the closures
and cost about 0.4% a year. They are insurance against a gap worse than any in these years, and I would keep them.

**What no check can show, so please watch it on Demo #4:** the first real closure. Thursday 24 December: the stops nearer at the
first run after 16:30 UTC, and any size cut in the rebalance before it. Sunday 27 December, after the reopening: every position
still with its stop. Monday 28 December: the stops back at their usual distance after 00:00 UTC, and the book at its full size
again at the rebalance.
