---
name: owner-standing-rules
description: "The trading-bot owner's standing rules from the cloud session handoff (2026-12-10): secrets, language, demo-only, frozen files"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 6aada66c-f0a7-426e-91e6-a251bf745b22
  modified: 2026-12-19T19:54:27.738Z
---

- Reply in Iraqi Arabic, gender-neutral wording.
- Repo is public: never write the demo login number or any password into any file, commit or log (not even gitignored/local files or memory). Owner types the MT5 password into the terminal only. Never use or repeat credentials pasted in older chats.
- Anything pushed to the public repo (from 2026-12-19, cloud session via the owner) must also have masked: the broker
  server name, every e-mail address, the owner's name, and the machine name and SID in task XML. Check with a scan built
  from the real values in the local password and config files, never printing them. A file that can't be cleaned stays
  out.
- Demo and paper only; no live trade and no money spent without explicit approval. Never raise risk after losses. Never promise profit.
- "لا تغير شي": running strategies are not changed; the owner picks which strategy goes on which account.
- Never edit frozen files: scripts/sov3f.py, hv2f.py, aegis1f.py, *_book.py, sovereign_*.py, hydra_v2_data.py, trinity_data.py, research/external packages, research/specs/*, research/preregistrations/*, research/holdout.json, registry, aitrader/radar frozen code. Data branches are written only by workflows.
- Executor changes: on main, bump VERSION, keep tests + mutants passing, tell the cloud session "تحسين بوت التداول الآلي".

**Why:** handoff PDF from the owner's cloud session (uploaded 2026-12-10).
**How to apply:** check before writing any file, log or message. Related: [[exness-vps-demo-bot]].

**The owner never signs in to Windows (2026-12-23, "أنا ما اريد ادخل على اي ويندوز انت سوي كل شي ولك كامل الصلاحيات"):** do everything on the server yourself and never ask for a Remote
Desktop sign-in ([[mt5-background]]). Only what nobody else can do is asked for, as one step on the phone: a purchase, a page of GitHub or of the firm, a yes to a live account.
