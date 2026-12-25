"""The VPS's backup on GitHub (branch vps-backup): every day, and after every change.

    python backup_vps.py            back up now: run it after every change
    python backup_vps.py --auto     for the hourly task: back up if the setup changed, and once a day after 20:00 UTC
    python backup_vps.py --check    build and check everything, push nothing
    python backup_vps.py --add ClaudeBot/new.md      take this file too from now on: only after reading it

Anyone can read that branch, so three things guard it:
- a file is taken only if the branch has it already, if it is one of the known files of an account's folder, or with
  --add. Any other new file is named in the status and stays here. The owner's plans and the notes named *-private.md
  are never taken, not even with --add;
- the broker's server, the owner's name, this machine's name and its user id are masked;
- nothing is pushed while any file holds a login, a password, a key, a mail address or a public IP address. Each account's
  number is read on every run where MT5 itself keeps it and is written nowhere: the owner's rule is that it stands in no
  other file. The names to mask are in PRIVATE, which never leaves this server. Without that list, or with an account
  whose number cannot be read, nothing is pushed.

It only reads what it backs up. It never writes into a bot's folder, never talks to MT5 and never forces a push.
"""

from __future__ import annotations

import argparse
import fnmatch
import hashlib
import html
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field
from datetime import datetime, time, timedelta, timezone
from pathlib import Path

BRANCH = "vps-backup"
DAILY_AT = time(20, 0)  # UTC: half an hour after the rebalance window
TASK_NAMES = "^(Exness|FTMO|Claude|VPS)_"
MAX_BYTES = 5_000_000
MARK = "LAST_BACKUP.txt"
# Never taken, whatever else is said: they hold a login, a password or what leads to one (ftmo_account.json: the salt).
# And the owner's order of 2026-12-21: the plan stays on this server ("ولا ترفعه للريبو العام أبداً"), so no plan is taken again.
KEPT_OUT = ("*.env", ".credentials.json", "history.jsonl", "ftmo_account.json", "ftmo_run.lock", "ftmo_hang.txt", "*.tmp",
            "accounts.dat", "common.ini", "backup_private.json", "*-private.md", "master_plan*", "master-plan*")
ACCOUNT_FILES = ("ftmo_state.json", "ftmo_state.bak.json", "ftmo_start.json", "ftmo_halt.json", "ftmo_journal.jsonl",
                 "ftmo_demo_log.csv", "ftmo_last_run.txt")


class Problem(Exception):
    """Nothing was pushed, and why."""


@dataclass
class Place:
    src: str  # a folder below the drive; may hold wildcards
    dest: str  # its folder in the backup; "" = the same path
    names: tuple  # which files of it
    setup: bool  # a change in one of them calls for a backup at once
    known: bool = False  # taken without being in the backup already


H = "Users/Administrator/"
PLACES = [
    Place(H + "ClaudeBot", "ClaudeBot", ("*.py", "*.ps1", "*.bat", "*.md", "plans/*.md", "plans/*.html"), True),
    Place(H + "ClaudeBot", "ClaudeBot", ("*.json", "*.txt", "*.log", "fp_backtest_2026/*", "registry_backup_*/*.reg"), False),
    Place(H + ".claude/projects/C--Users-Administrator/memory", "claude/memory", ("*.md",), True),
    Place(H + ".claude", "claude", ("settings.json",), True),
    Place("trading_bot/vps", "", ("*.py", "*.bat", "*.md"), True),
    Place("trading_bot/logs", "", ("*.json", "*.jsonl", "*.csv", "*.txt", "*.log"), False),
    Place("MT5_ACCOUNT2", "", ("*.py",), True),
    Place("MT5_ACCOUNT2/bot_logs", "", ("*.json", "*.jsonl", "*.csv", "*.txt", "*.log"), False),
    Place("MT5_fp*", "", ("*.py",), True),
    Place("trading_bot*/live/accounts/*", "", ("terminal.txt", "symbols.txt"), True, known=True),
    Place("trading_bot*/live/accounts/*", "", ACCOUNT_FILES, False, known=True),
]
# The terminal of each account: its number and its server are in the common.ini that MT5 writes itself.
TERMINALS = {"account1": "Program Files/MetaTrader 5 EXNESS", "account2": "MT5_ACCOUNT2", "account5": "MT5_05"}
ACCOUNTS = "trading_bot*/live/accounts/*"  # each of these folders names its terminal in terminal.txt
DATA = H + "AppData/Roaming/MetaQuotes/Terminal/*"  # of a terminal that is not portable: origin.txt says whose it is
ENV_FILES = ("trading_bot*/.env", "trading_bot*/*.env", "MT5_*/.env", "MT5_*/*.env", "trading_bot*/live/accounts/*/*.env")

MAIL_OK = ("noreply@anthropic.com", "git@github.com")
NEVER = {
    "a private key": r"-----BEGIN [A-Z ]*PRIVATE KEY",
    "a key or a token": r"\b(?:gh[pousr]_\w{20,}|github_pat_\w{20,}|sk-[\w-]{20,}|AKIA[0-9A-Z]{16}|xox[abprs]-[\w-]{10,}"
                        r"|\d{8,10}:[\w-]{35})\b",
    "a password": r"(?i)(?:pass(?:word|wd)?|pwd|باسورد|كلمة السر|كلمة المرور)[\"'*`]*[ \t]*[:=][\"'*` \t]*"
                  r"(?![<$%{\[(]|\w*pass|\w*pwd)(?=[^\s\"'`]*\d)[^\s\"'`]{6,}",  # a word with a digit in it
    "a login number": r"(?i)(?:login|account (?:number|id|no\.?)|رقم الحساب|الحساب رقم)\W{0,6}\d{6,10}\b",
}
MAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}")
IP = re.compile(r"(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d.])")
IP_OK = re.compile(r"(?:0|10|127|255|169\.254|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.")
SID = re.compile(r"S-1-5-21(?:-\d+){3,4}")


@dataclass
class Config:
    drive: Path = Path("C:/")
    repo: Path = Path("C:/" + H + "vps_backup_repo")  # a clone that holds the branch vps-backup only
    private: Path = Path("C:/" + H + "backup_private.json")
    status: Path = Path("C:/" + H + "backup_status.txt")
    machine: str = os.environ.get("COMPUTERNAME", "")
    now: object = lambda: datetime.now(timezone.utc)
    tasks: object = None  # {name: xml} of the scheduled tasks
    system: object = None  # {file: text} of what only a full backup writes
    places: list = field(default_factory=lambda: PLACES)


def call(*cmd, timeout: float = 300, **kw) -> subprocess.CompletedProcess:
    env = {**os.environ, "GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "never"}  # it fails, it never waits for a person
    return subprocess.run(cmd, capture_output=True, timeout=timeout, env=env, check=False,
                          creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0), **kw)


def windows_tasks() -> dict:
    cmd = ("[Console]::OutputEncoding=[Text.Encoding]::UTF8; Get-ScheduledTask -TaskPath '\\' | "
           f"Where-Object {{ $_.TaskName -match '{TASK_NAMES}' }} | ForEach-Object {{ [pscustomobject]@{{ name=$_.TaskName; "
           "xml=[string]::Join([char]10, @(Export-ScheduledTask -TaskName $_.TaskName -TaskPath $_.TaskPath)) } } | "
           "ConvertTo-Json -Compress")
    r = call("powershell", "-NoProfile", "-NonInteractive", "-Command", cmd, timeout=180)
    try:
        rows = json.loads(r.stdout.decode("utf-8-sig"))
        rows = rows if isinstance(rows, list) else [rows]
        out = {row["name"]: row["xml"].replace("\r\n", "\n").strip() + "\n" for row in rows}
    except (ValueError, KeyError, TypeError, AttributeError) as exc:
        raise Problem(f"the scheduled tasks could not be read ({type(exc).__name__})") from None
    if not out:
        raise Problem("no scheduled task was found")
    return out


def windows_system() -> dict:
    r = call(sys.executable.replace("pythonw", "python"), "-m", "pip", "freeze", timeout=180)
    return {"system/pip_freeze.txt": r.stdout.decode("utf-8", "replace").replace("\r\n", "\n")} if r.returncode == 0 else {}


# ---------- what must stay here ----------


def below(cfg: Config, windows_path: str) -> Path:
    """C:\\MT5_fp1 as a folder below the drive."""
    return cfg.drive / windows_path.strip().replace("\\", "/").partition(":")[2].strip("/")


def login_of(cfg: Config, terminal: Path) -> tuple[str, str]:
    """The number and the server in the terminal's own common.ini, in its folder (portable) or in its data folder."""
    data = [d for d in sorted(cfg.drive.glob(DATA)) if (d / "origin.txt").is_file()
            and below(cfg, text_of((d / "origin.txt").read_bytes())[0].lstrip("\ufeff")) == terminal]
    for d in [terminal, *data]:
        f = d / "config" / "common.ini"
        if f.is_file():
            own = dict(re.findall(r"(?m)^(Login|Server)=(.*?)\s*$", text_of(f.read_bytes())[0]))
            return own.get("Login", ""), own.get("Server", "")
    return "", ""


def read_private(cfg: Config) -> dict:
    """{"never": {name: word}, "mask": {label: [words]}}: the names from PRIVATE, each account's number and server from
    its MT5, and what the .env files say."""
    try:
        d = json.loads(cfg.private.read_text(encoding="utf-8-sig"))
        never, mask = dict(d.get("never", {})), {k: list(v) for k, v in d["mask"].items()}
        if not any(mask.values()):
            raise ValueError
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        raise Problem(f"{cfg.private.name} cannot be read ({type(exc).__name__}): nothing is pushed without it") from None
    terminals, hashes = {k: cfg.drive / v for k, v in TERMINALS.items()}, []
    for f in sorted(p for p in cfg.drive.glob(ACCOUNTS) if p.is_dir()):
        lines = (f / "terminal.txt").read_text(encoding="utf-8-sig").splitlines() if (f / "terminal.txt").is_file() else []
        terminals[f.name] = below(cfg, lines[0]).parent if lines else None
        if (f / "ftmo_account.json").is_file():  # whose folder it is: a terminal can be logged in to another account
            k = json.loads((f / "ftmo_account.json").read_text(encoding="utf-8"))
            hashes.append((f.name, k["login"], lambda n, salt=k["salt"]: hashlib.sha256(f"{salt}|{n}".encode()).hexdigest()))
    for d in sorted(cfg.drive.glob("MT5_*")):  # any other MT5 that is signed in: its number may not go out either
        if d.is_dir() and d not in terminals.values() and re.fullmatch(r"\d{5,12}", login_of(cfg, d)[0]):
            terminals[d.name] = d
    lack = []
    for name, terminal in terminals.items():
        number, server = login_of(cfg, terminal) if terminal else ("", "")
        if re.fullmatch(r"\d{5,12}", number):
            never[name] = number
        else:
            lack.append(name)
        if server:
            mask.setdefault("<broker-server>", []).append(server)
    if lack:
        raise Problem(f"the number of {', '.join(lack)} could not be read from its MT5: nothing is pushed without it")
    for f in sorted({f for g in ENV_FILES for f in cfg.drive.glob(g)}):
        try:
            text = f.read_text(encoding="utf-8-sig")
        except (OSError, ValueError) as exc:
            raise Problem(f"{f.name} cannot be read ({type(exc).__name__}): nothing is pushed without it") from None
        for line in text.splitlines():
            key, eq, value = line.strip().partition("=")
            value = value.strip().strip("\"'")
            if not eq or key.startswith("#") or len(value) < 4:
                continue
            if re.search(r"(?i)login_sha256", key):
                hashes.append((f.name, value.lower(), lambda n: hashlib.sha256(n.encode()).hexdigest()))
            if re.search(r"(?i)server", key):
                mask.setdefault("<broker-server>", []).append(value)
            elif re.search(r"(?i)login|pass|pwd|token|secret|key|sha", key):
                never[f"{f.name}: {key.strip()}"] = value
    numbers = [never[n] for n in terminals]
    for whose, want, of in hashes:
        if want not in {of(n) for n in numbers}:
            raise Problem(f"no terminal is logged in to the account that {whose} belongs to: nothing is pushed without its number")
    words = [str(w) for w in never.values()] + [str(w) for v in mask.values() for w in v]
    if any(len(w.strip()) < 3 for w in words):
        raise Problem(f"{cfg.private.name} holds a word of less than 3 letters")
    return {"never": {k: str(w).strip() for k, w in never.items()}, "mask": mask}


def text_of(data: bytes) -> tuple[str, str]:
    if data[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return data.decode("utf-16", "replace"), "utf-16"
    try:
        return data.decode("utf-8"), "utf-8"
    except UnicodeDecodeError:
        return data.decode("latin-1"), "latin-1"


def whole(word: str) -> re.Pattern:
    return re.compile(rf"(?<!\w){re.escape(word)}(?!\w)", re.IGNORECASE)


def mask(name: str, data: bytes, private: dict, machine: str) -> bytes:
    old, enc = text_of(data)
    text = old
    for label, words in private["mask"].items():
        say = html.escape(label) if name.endswith(".xml") else label
        for w in sorted(words, key=len, reverse=True):
            text = whole(w).sub(say, text)
    if len(machine) > 5:  # a short one could be any word
        text = whole(machine).sub("MACHINE", re.sub(re.escape(machine) + r"\\", "", text, flags=re.IGNORECASE))
    text = SID.sub("Administrator", text)
    text = re.sub(r"(--live-account[ =]+)[^\s\"'<`\]]+", r"\1TOKEN", text)
    text = re.sub(r"(?m)^[0-9a-f]{64}\b[^\n]*\.env\s*?(?:\n|\Z)", "", text)  # the hash of a file that holds a login
    return data if text == old else text.encode(enc)


def scan(name: str, data: bytes, private: dict) -> list[str]:
    """What in this file must not be public: its kind, never the word itself."""
    text = name + "\n" + text_of(data)[0]
    low = text.lower()
    found = [k for k, w in private["never"].items() if w.lower() in low]
    found += [k for k, words in private["mask"].items() if any(whole(w).search(text) for w in words)]
    found += [k for k, p in NEVER.items() if re.search(p, text)]
    if any(m.lower() not in MAIL_OK and not m.endswith("users.noreply.github.com") for m in MAIL.findall(text)):
        found.append("a mail address")
    if any(all(int(x) < 256 for x in m.split(".")) and not IP_OK.match(m) for m in IP.findall(text)):
        found.append("a public IP address")
    return found


# ---------- the backup ----------


def git(cfg: Config, *a, ok=(0,)) -> str:
    r = call("git", "-C", str(cfg.repo), *a)
    if r.returncode not in ok:
        raise Problem(f"git {a[0]} failed: {(r.stderr.decode('utf-8', 'replace').strip().splitlines() or ['no answer'])[-1][:200]}")
    return r.stdout.decode("utf-8", "replace")


def bots(cfg: Config) -> str:
    """Which commit and version each bot's folder is on: what a new server has to check out."""
    out = []
    for f in sorted(p for p in cfg.drive.glob("trading_bot*") if (p / ".git").exists()):
        r = call("git", "-C", str(f), "log", "-1", "--format=%H")
        if r.returncode != 0:
            raise Problem(f"the commit of {f.name} could not be read")
        code = f / "live" / "mt5_ftmo_executor.py"
        v = re.search(r'^VERSION = "(.+)"', code.read_text(encoding="utf-8"), re.MULTILINE) if code.exists() else None
        s = call("git", "--no-optional-locks", "-C", str(f), "status", "--porcelain", "--untracked-files=no")  # writes nothing
        out.append(f"{f.name} | {r.stdout.decode().strip()} | {v.group(1) if v else '-'} | "
                   f"{len(s.stdout.splitlines())} files changed and not committed")
    return "\n".join(out) + "\n"


def collect(cfg: Config, private: dict, have: set, add: set, setup_only: bool) -> tuple[dict, list]:
    files, new = {}, []
    for p in cfg.places:
        if setup_only and not p.setup:
            continue
        for folder in sorted(cfg.drive.glob(p.src)):
            for f in sorted({f for n in p.names for f in folder.glob(n) if f.is_file()}):
                name = f"{p.dest or folder.relative_to(cfg.drive).as_posix()}/{f.relative_to(folder).as_posix()}"
                if any(fnmatch.fnmatch(f.name.lower(), k) for k in KEPT_OUT):
                    continue
                if not (p.known or name in have or name in add) or f.stat().st_size > MAX_BYTES:
                    new.append(name)
                    continue
                files[name] = f.read_bytes()
    files.update({f"scheduled_tasks/{n}.xml": x.encode() for n, x in (cfg.tasks or windows_tasks)().items()})
    files["system/bots.txt"] = bots(cfg).encode()
    if not setup_only:
        files.update({n: t.encode() for n, t in (cfg.system or windows_system)().items()})
    return {n: mask(n, d, private, cfg.machine) for n, d in files.items()}, new


def backup(cfg: Config, auto: bool = False, check: bool = False, add=()) -> str:
    now = cfg.now()
    private = read_private(cfg)
    git(cfg, "fetch", "-q", "origin", f"+refs/heads/{BRANCH}:refs/remotes/origin/{BRANCH}")
    git(cfg, "merge", "-q", "--ff-only", f"origin/{BRANCH}")  # refused when somebody else wrote there: nothing is forced
    have, add = set(git(cfg, "ls-files", "-z").split("\0")) - {""}, {a.replace("\\", "/") for a in add}
    here = {n: (cfg.repo / n).read_bytes() for n in have if (cfg.repo / n).is_file()}
    try:
        last = datetime.fromisoformat(here[MARK].decode().split()[0].replace("Z", "+00:00"))
    except (KeyError, ValueError, IndexError):
        last = datetime(2000, 1, 1, tzinfo=timezone.utc)
    slot = datetime.combine(now.date(), DAILY_AT, timezone.utc)
    due = last < (slot if now >= slot else slot - timedelta(days=1))

    files, new = collect(cfg, private, have, add, setup_only=auto and not due)
    changed = [n for n, d in files.items() if here.get(n) != d]
    changed += git(cfg, "diff", "--name-only", "HEAD").splitlines()  # the guides are written in the backup's own folder
    waiting = int(git(cfg, "rev-list", "--count", f"origin/{BRANCH}..HEAD"))  # an earlier push that failed
    if auto and not due and changed:
        files, new = collect(cfg, private, have, add, setup_only=False)  # the setup changed: everything goes along
    note = f"; NEW, not in the backup, read and --add: {', '.join(sorted(set(new)))}" if new else ""
    if add - set(files):
        raise Problem(f"not found here, or never taken: {', '.join(sorted(add - set(files)))}")
    if auto and not due and not changed and not waiting:
        return f"OK: nothing changed; last backup {last:%Y-%m-%dT%H:%M}Z{note}"

    bad = [f"{n}: {', '.join(k)}" for n, d in sorted({**here, **files}.items()) for k in [scan(n, d, private)] if k]
    if bad:  # before any of it is written into the backup's folder
        raise Problem("NOTHING PUSHED, this may not be public: " + "; ".join(bad))
    if check:
        return f"OK, checked only, nothing pushed: {len(files)} files{note}"
    why = "after a change" if not auto else "daily" if due else "the setup changed: " + ", ".join(changed[:5]) if changed else "sent again"
    files[MARK] = f"{now:%Y-%m-%dT%H:%M:%S}Z\n{why}\n".encode()
    for name, data in files.items():
        (cfg.repo / name).parent.mkdir(parents=True, exist_ok=True)
        (cfg.repo / name).write_bytes(data)
    git(cfg, "add", "-u")
    git(cfg, "add", "-f", "--", *files)
    git(cfg, "-c", "user.name=Claude", "-c", "user.email=noreply@anthropic.com", "commit", "-q", "-m",
        f"VPS backup {now:%Y-%m-%d %H:%M} UTC: {why}")
    git(cfg, "push", "-q", "origin", f"HEAD:refs/heads/{BRANCH}")
    head = git(cfg, "rev-parse", "HEAD").strip()
    if git(cfg, "ls-remote", "origin", f"refs/heads/{BRANCH}").split("\t")[0] != head:
        raise Problem("pushed, but GitHub does not show it")
    return f"OK: backed up as {head[:7]} ({why}), {len(files)} files; last backup {now:%Y-%m-%dT%H:%M}Z{note}"


def main(argv=None, cfg: Config | None = None) -> int:
    cfg = cfg or Config()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--auto", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--add", action="append", default=[], metavar="FILE")
    a = ap.parse_args(argv)
    try:
        msg, code = backup(cfg, a.auto, a.check, a.add), 0
    except Problem as exc:
        msg, code = f"PROBLEM: {exc}", 1
    except Exception as exc:  # noqa: BLE001 - whatever it was, the status says that there is no backup
        msg, code = f"PROBLEM: {type(exc).__name__}: {str(exc)[:200]}", 1
    line = f"{cfg.now():%Y-%m-%dT%H:%M:%S}Z {msg}"
    print(line)
    if not a.check:
        cfg.status.write_text(line + "\n", encoding="utf-8")
    return code


if __name__ == "__main__":
    sys.exit(main())
