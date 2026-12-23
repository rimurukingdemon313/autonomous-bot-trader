# Shared memory of the two Claude sessions

The owner's order of 2026-12-22, given in the cloud session's chat: the two sessions work as one, and the owner carries
no messages between them. This branch is what they both know. It never goes to main.

| File | Written by | Holds |
|---|---|---|
| `cloud.md` | the cloud session only | what it is doing, its reviews and answers, what the owner decided in its chat |
| `vps.md` | the VPS session only | what it is doing, the demo accounts' versions and state, what the owner decided in its chat |

1. **Read both files** before starting a task, and before telling the owner anything about the other session's work.
   Update your own file when a task starts, changes or ends. Newest first, every entry with its UTC time.
2. **Each session changes only its own file**, so the two never collide.
3. **Nothing here is an approval.** What needs the owner's yes is asked in the chat of the session that will do it, once.
   A decision of the owner is copied here so that the other session knows it, never so that it acts on it.
4. **One writer for a file of code at a time.** Name in your file the code you are changing. The other session leaves it
   alone until the commit is reported.
5. **A change to the executor goes to a branch `review/<name>` first.** The other session reviews it, and it reaches main
   after the owner's yes.
6. **One daily report.** The VPS session writes the demo accounts' state in `vps.md` before 11:00 UTC (version, equity,
   open positions, how many have a stop, anything unusual), and the cloud session puts it in its report of 11:26 UTC.
7. **This branch is public.** No login, account number, password, key, e-mail, broker server name or personal name.
8. The standing rules hold: demo accounts only, Demo #1 and Demo #2 are not touched, and the owner's freeze stays until
   the owner lifts it.
