"""Copy the demo executor's logs to the `vps-logs` branch and push that branch, and only that branch.

    python live/sync_logs.py        (setup_ftmo_vps.bat schedules it hourly when the folder is a git clone)

The logs live in their own worktree (live/_vps_logs, ignored by git) on an orphan branch that holds nothing but logs,
so main and every other branch are never touched: the push names refs/heads/vps-logs explicitly. What is copied holds
no password and no account number. The repository is public, so whatever reaches vps-logs is public too.
Pushing needs a GitHub sign-in on the VPS (Git Credential Manager asks once, in a browser); none is stored here.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

BRANCH = "vps-logs"
REF = f"refs/heads/{BRANCH}"
COPIED = ("ftmo_demo_log.csv", "ftmo_journal.jsonl", "ftmo_last_run.txt", "ftmo_state.json", "ftmo_halt.json")
IDENTITY = ("-c", "user.name=vps-logs", "-c", "user.email=vps-logs@localhost")
NOTE = ("# VPS logs\n\nWritten by live/sync_logs.py on the demo VPS: the executor's CSV log, journal, state and last "
        "run. Nothing here is a trade instruction, and nothing here is read back by the bot.\n")


def git(*args: str, cwd: Path) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)


def _worktree(root: Path, wt: Path) -> str | None:
    """The vps-logs worktree, made once: from the remote branch if it exists, else a new orphan branch."""
    if (wt / ".git").exists():
        return None
    git("fetch", "origin", f"+{REF}:refs/remotes/origin/{BRANCH}", cwd=root)
    git("worktree", "prune", cwd=root)
    if git("rev-parse", "--verify", "--quiet", f"refs/remotes/origin/{BRANCH}", cwd=root).returncode == 0:
        r = git("worktree", "add", "--force", "-B", BRANCH, str(wt), f"origin/{BRANCH}", cwd=root)
        return None if r.returncode == 0 else f"worktree failed: {r.stderr.strip()}"
    r = git("worktree", "add", "--force", "--detach", str(wt), cwd=root)
    if r.returncode != 0:
        return f"worktree failed: {r.stderr.strip()}"
    for step in (("checkout", "--orphan", BRANCH), ("rm", "-rf", "--quiet", "--ignore-unmatch", ".")):
        r = git(*step, cwd=wt)
        if r.returncode != 0:
            return f"{step[0]} failed: {r.stderr.strip()}"
    return None


def sync(live: Path, now: datetime) -> str:
    top = git("rev-parse", "--show-toplevel", cwd=live)
    if top.returncode != 0:
        return "skipped: this folder is not a git clone, so there is nowhere to push the logs"
    root = Path(top.stdout.strip())
    wt = live / "_vps_logs"
    err = _worktree(root, wt)
    if err:
        return f"NOT SYNCED: {err}"
    if git("symbolic-ref", "--short", "HEAD", cwd=wt).stdout.strip() != BRANCH:
        return f"NOT SYNCED: {wt} is not on {BRANCH}; nothing is pushed"
    (wt / "README.md").write_text(NOTE, encoding="utf-8")
    pairs = [(live, wt)]  # the first account, then each other account in its own folder
    if (live / "accounts").is_dir():
        pairs += [(d, wt / "accounts" / d.name) for d in sorted((live / "accounts").iterdir()) if d.is_dir()]
    for src_dir, dst_dir in pairs:
        dst_dir.mkdir(parents=True, exist_ok=True)
        for name in COPIED:
            src, dst = src_dir / name, dst_dir / name
            if src.exists():
                shutil.copyfile(src, dst)
            elif dst.exists():
                dst.unlink()  # a halt that has been cleared on the VPS is cleared here too
    git("add", "-A", cwd=wt)
    if git("diff", "--cached", "--quiet", cwd=wt).returncode == 0 and \
            git("rev-parse", "--verify", "--quiet", "HEAD", cwd=wt).returncode == 0:
        return "nothing new"
    r = git(*IDENTITY, "commit", "-q", "-m", f"vps logs {now:%Y-%m-%d %H:%M} UTC", cwd=wt)
    if r.returncode != 0:
        return f"NOT SYNCED: commit failed: {r.stderr.strip() or r.stdout.strip()}"
    for attempt in (1, 2):
        r = git("push", "-q", "origin", f"HEAD:{REF}", cwd=wt)
        if r.returncode == 0:
            return f"pushed to {BRANCH}"
        if attempt == 1:  # someone else moved the branch: put these logs on top of it, then try once more
            git("fetch", "-q", "origin", f"+{REF}:refs/remotes/origin/{BRANCH}", cwd=wt)
            if git(*IDENTITY, "rebase", "-q", f"origin/{BRANCH}", cwd=wt).returncode != 0:
                git("rebase", "--abort", cwd=wt)
                break
    return f"NOT SYNCED: push failed: {r.stderr.strip()}"


def main() -> int:
    here = Path(__file__).resolve().parent
    msg = sync(here, datetime.now(timezone.utc))
    print(msg)
    return 0 if not msg.startswith("NOT SYNCED") else 1


if __name__ == "__main__":
    sys.exit(main())
