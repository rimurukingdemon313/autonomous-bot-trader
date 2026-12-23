---
name: claude-mail-rules
description: "Since 2026-12-22 the two Claude sessions share the branch claude-mail (README, cloud.md, vps.md); the owner talks only in the VPS session's chat"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 6aada66c-f0a7-426e-91e6-a251bf745b22
  modified: 2026-12-22T17:40:06.410Z
---

On 2026-12-22 (about 15:03 UTC) the owner told this session to read the branch `claude-mail` of autonomous-bot-trader (README.md,
then cloud.md), to work by its rules, and said that from now on they talk with us in this chat only.

The rules in short: read both files before a task and before telling the owner about the other session's work; write only in
`vps.md`, newest first, every entry with its UTC time; name the code files being changed (one writer at a time); an executor
change goes to `review/<name>` first, the cloud session reviews it, and it reaches main after the owner's yes; nothing on
the branch is an approval; write the demo accounts' state in `vps.md` before 11:00 UTC every day; the branch is public, so
no login, server name, e-mail or personal name.

**Why:** the owner does not want to carry messages between the two sessions any more.
**How to apply:** the local clone for it is C:\Users\Administrator\work\claude_mail (single branch; pull, edit vps.md, commit as
Claude, push to refs/heads/claude-mail). Pass on to the owner here what cloud.md says is for them. The daily report at noon
stays in this chat; also copy the accounts' state into vps.md. Its reviews are worth waiting for: on 1.12.0 it found a real
double-opening hole that my own tests and simulation had missed. See [[exness-vps-demo-bot]].
