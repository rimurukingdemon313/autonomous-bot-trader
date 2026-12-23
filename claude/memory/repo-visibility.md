---
name: repo-visibility
description: "The GitHub repository has to stay public: the bots read their signals without a sign-in, and a private one runs out of free Actions minutes within a day"
metadata:
  type: project
---

Every executor (1.1.0, 1.7.0, 1.12.0) reads `raw.githubusercontent.com/<repo>/<branch>/book.json` from the branches `aegis-book-data` and
`hydra-v2-book-data` without a sign-in. On a private repository that is a 404: "NO TRADE: the paper record could not be read". Positions are
then held and the kill switches go on, but nothing is rebalanced.

The books are made by scheduled GitHub jobs. Two other jobs (paper-forward, radar) run around the clock, about 2,880 minutes a day; a private
repository on the free plan has 2,000 minutes a month, a public one has no limit. Once they are used up, the books stop too.

2026-12-23, about 11:40 UTC: the owner set the repository to private. Git fetch and push from this server still work (Git Credential
Manager). I told the owner about both effects at once; at about 11:50 UTC it was public again, and all bots read both books.
`check_all.py` watches it since then: `SIGNALS: PROBLEMS` when a book cannot be read or has not been renewed.

**Why:** a change made for privacy stopped every account's signals, and only the read itself shows it.
**How to apply:** before any change of the repository's name, owner or visibility, say what the bots and the jobs need. If it must be private: the
bots need a signed-in local copy of the two books (a new start command for each, the owner's yes for #1 and #2), and the jobs that run
around the clock have to stop. See [[exness-vps-demo-bot]] and [[vps-backup-github]].
