"""The VPS's backup, on a pretended drive C: and a pretended GitHub (a bare repository). Every word here is made up."""

from __future__ import annotations

import hashlib
import json
import subprocess
from datetime import datetime, timedelta, timezone

import pytest

import backup_vps as b

NOON = datetime(2026, 12, 23, 12, 0, tzinfo=timezone.utc)
EVENING = datetime(2026, 12, 23, 20, 20, tzinfo=timezone.utc)
LOGIN1, LOGIN2, LOGIN4, PASSWORD2, SERVER = "511222333", "522333444", "544555666", "Xk7!made-up", "Pretend-MT5Demo7"
TASK = ('<?xml version="1.0" encoding="UTF-16"?>\n<Task><Author>WIN-PRETEND\\Administrator</Author>'
        '<UserId>S-1-5-21-111-222-333-500</UserId><Arguments>--account fp1 --broker-sl on</Arguments></Task>\n')


ROAMING = "Users/Administrator/AppData/Roaming/MetaQuotes/Terminal"


def ini(number, server=SERVER):
    """The settings MT5 writes itself, in its own encoding."""
    return f"[Common]\r\nLogin={number}\r\nServer={server}\r\n[Charts]\r\n".encode("utf-16")


def git(where, *a):
    r = subprocess.run(["git", "-C", str(where), "-c", "user.name=t", "-c", "user.email=t@localhost", *a], capture_output=True,
                       text=True, check=True)
    return r.stdout


def put(root, files):
    for name, text in files.items():
        p = root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(text if isinstance(text, bytes) else text.encode())


class World:
    def __init__(self, tmp):
        self.c, self.hub, self.home = tmp / "c", tmp / "hub.git", tmp / "c/Users/Administrator"
        put(self.c, {
            "Users/Administrator/ClaudeBot/check_all.py": "print('OK')\n",
            "Users/Administrator/ClaudeBot/PLAN.md": f"The broker is {SERVER}. Plan of Someone, from Sometown.\n",
            "Users/Administrator/ClaudeBot/daily_equity.json": '{"2026-12-22": 99252}\n',
            "Users/Administrator/ClaudeBot/accounts_baseline.txt": f"{'a' * 64} */c/x/bot.py\n{'b' * 64} */c/MT5_ACCOUNT2/account2.env\r\n",
            "Users/Administrator/.claude/projects/C--Users-Administrator/memory/MEMORY.md": "- rules\n",
            "Users/Administrator/.claude/settings.json": "{}\n",
            "Users/Administrator/.claude/.credentials.json": '{"token": "x"}\n',
            "MT5_ACCOUNT2/account2.env": f"# keys\r\nACC2_LOGIN={LOGIN2}\r\nACC2_PASSWORD=\"{PASSWORD2}\"\r\nACC2_SERVER={SERVER}\r\n",
            "MT5_ACCOUNT2/check2.py": "print(2)\n",
            "MT5_ACCOUNT2/bot_logs/ftmo_state.json": '{"initial_balance": 100000}\n',
            "MT5_fp1/health_check_fp1.py": "print(4)\n",
            "trading_bot_fp1/live/mt5_ftmo_executor.py": 'VERSION = "ftmo-mt5-executor-1.12.0"\n',
            "trading_bot_fp1/live/accounts/fp1/ftmo_state.json": '{"initial_balance": 100000, "held": ["1797973200"]}\n',
            "trading_bot_fp1/live/accounts/fp1/ftmo_journal.jsonl": json.dumps({"kind": "start", "server": SERVER}) + "\n",
            "trading_bot_fp1/live/accounts/fp1/ftmo_account.json": json.dumps(
                {"salt": "s", "login": hashlib.sha256(f"s|{LOGIN4}".encode()).hexdigest()}),
            "trading_bot/.env": f"EXNESS_LOGIN_SHA256={hashlib.sha256(LOGIN1.encode()).hexdigest()}\n",
            f"{ROAMING}/A1/origin.txt": "C:\\Program Files\\MetaTrader 5 EXNESS".encode("utf-16"),
            f"{ROAMING}/A1/config/common.ini": ini(LOGIN1), f"{ROAMING}/B2/origin.txt": "C:\\Some other\\MT5".encode("utf-16"),
            f"{ROAMING}/B2/config/common.ini": ini("59988"),
            "MT5_ACCOUNT2/config/common.ini": ini(LOGIN2), "MT5_fp1/config/common.ini": ini(LOGIN4),
            "trading_bot_fp1/live/accounts/fp1/ftmo_run.lock": "",
            "trading_bot_fp1/live/accounts/fp1/terminal.txt": "C:/MT5_fp1/terminal64.exe\n",
        })
        git(tmp, "init", "-q", str(self.c / "trading_bot_fp1"))
        git(self.c / "trading_bot_fp1", "add", "live/mt5_ftmo_executor.py")
        git(self.c / "trading_bot_fp1", "commit", "-q", "-m", "1.12.0")
        subprocess.run(["git", "init", "-q", "--bare", "-b", b.BRANCH, str(self.hub)], check=True)
        self.repo = self.home / "vps_backup_repo"
        git(tmp, "clone", "-q", str(self.hub), str(self.repo))
        put(self.repo, {"README.md": "how to build it again\n", "ClaudeBot/check_all.py": "old\n", "ClaudeBot/PLAN.md": "old\n",
                        "ClaudeBot/daily_equity.json": "{}\n", "ClaudeBot/accounts_baseline.txt": "old\n",
                        "claude/memory/MEMORY.md": "old\n", "claude/settings.json": "old\n", "MT5_ACCOUNT2/check2.py": "old\n",
                        "MT5_ACCOUNT2/bot_logs/ftmo_state.json": "{}\n", "MT5_fp1/health_check_fp1.py": "old\n",
                        "ClaudeBot/gone_now.py": "kept\n", b.MARK: "2026-12-19T20:48:46Z\nby hand\n"})
        git(self.repo, "checkout", "-q", "-B", b.BRANCH)
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", "2026-12-19")
        git(self.repo, "push", "-q", "origin", f"HEAD:refs/heads/{b.BRANCH}")
        self.secret()
        self.now, self.task = EVENING, TASK
        self.cfg = b.Config(self.c, self.repo, self.home / "backup_private.json", self.home / "backup_status.txt", "WIN-PRETEND",
                            lambda: self.now, lambda: {"FTMO_Demo_Bot_fp1": self.task}, lambda: {"system/pip_freeze.txt": "numpy==1\n"})

    def secret(self, **k):
        put(self.home, {"backup_private.json": json.dumps(k or {"mask": {"<owner>": ["Someone"], "<city>": ["Sometown"]}})})

    def run(self, *a, code=0):
        assert b.main(list(a), self.cfg) == code
        return self.cfg.status.read_text(encoding="utf-8")

    def head(self):
        return git(self.hub, "rev-parse", b.BRANCH).strip()

    def there(self):  # everything GitHub shows, by name
        return {n: git(self.hub, "show", f"{b.BRANCH}:{n}") for n in git(self.hub, "ls-tree", "-r", "--name-only", b.BRANCH).split()}

    def sums(self):
        return {p: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(self.c.rglob("*"))
                if p.is_file() and self.repo not in p.parents and p != self.cfg.status}


@pytest.fixture
def w(tmp_path):
    return World(tmp_path)


def test_a_backup_holds_what_a_new_server_needs_and_nothing_private(w):
    before = w.sums()
    status = w.run()
    t = w.there()
    assert status.startswith("2026-12-23T20:20:00Z OK: backed up as " + w.head()[:7])
    assert t["trading_bot_fp1/live/accounts/fp1/ftmo_state.json"] == '{"initial_balance": 100000, "held": ["1797973200"]}\n'
    assert "--broker-sl on" in t["scheduled_tasks/FTMO_Demo_Bot_fp1.xml"] and "print('OK')" in t["ClaudeBot/check_all.py"]
    commit = git(w.c / "trading_bot_fp1", "rev-parse", "HEAD").strip()
    assert f"trading_bot_fp1 | {commit} | ftmo-mt5-executor-1.12.0 | 0 files" in t["system/bots.txt"]
    assert t[b.MARK].startswith("2026-12-23T20:20:00Z") and t["ClaudeBot/gone_now.py"] == "kept\n"
    everything = "\n".join([*t, *t.values(), git(w.hub, "log", "--format=%B", b.BRANCH)]).lower()
    for word in (LOGIN1, LOGIN2, LOGIN4, PASSWORD2, SERVER, "someone", "sometown", "win-pretend", "s-1-5-21", "b" * 64, "salt"):
        assert word.lower() not in everything, word
    assert t["ClaudeBot/PLAN.md"] == "The broker is <broker-server>. Plan of <owner>, from <city>.\n"
    assert "<UserId>Administrator</UserId>" in t["scheduled_tasks/FTMO_Demo_Bot_fp1.xml"]
    assert not [n for n in t if n.endswith((".env", "ftmo_account.json", ".lock", ".credentials.json"))]
    assert w.sums() == before  # and nothing here was written to, but its own folder and its status


@pytest.mark.parametrize("text, kind", [
    (f"account {LOGIN4}", "fp1"), (f"x{LOGIN1}y", "account1"), (f"typed {PASSWORD2} here", "account2.env: ACC2_PASSWORD"),
    ("login: 987654321", "a login number"), ("رقم الحساب: 98765432", "a login number"), ("password: Abcdef12", "a password"),
    ("**Password:** `Abcdef12`", "a password"), ("الباسورد: Abcdef12", "a password"), ("ghp_" + "a1" * 15, "a key or a token"),
    ("sk-or-v1-" + "0f" * 20, "a key or a token"), ("-----BEGIN RSA PRIVATE KEY-----", "a private key"),
    ("1234567890:" + "A" * 35, "a key or a token"), ("write to me@mail.example.org", "a mail address"),
    ("server at 93.184.216.34", "a public IP address")])
@pytest.mark.parametrize("name", ["Users/Administrator/ClaudeBot/check_all.py", "trading_bot_fp1/live/accounts/fp1/ftmo_journal.jsonl"])
def test_nothing_is_pushed_while_a_file_holds_something_private(w, name, text, kind):
    head = w.head()
    put(w.c, {name: f"fine\n{text}\n"})
    status = w.run("--auto", code=1)
    assert "PROBLEM: NOTHING PUSHED" in status and kind in status and text.split()[-1] not in status
    assert w.head() == head and git(w.repo, "status", "--porcelain") == ""  # and it is not in the backup's folder either
    put(w.c, {name: "fine\n"})
    assert " OK: backed up" in w.run("--auto") and w.head() != head


def test_what_is_no_secret_is_no_alarm(w):
    put(w.c, {"Users/Administrator/ClaudeBot/check_all.py": """
login = int(env["ACC2_LOGIN"]); password = env["ACC2_PASSWORD"]; password=env.get("ACC2_PASSWORD"); pwd = acc2_password
# the password is typed in MT5; password: <typed by the owner>; Password: see the note; 127.0.0.1 10.0.0.5 5.0.6231 10.0.20348.2966
# noreply@anthropic.com vps@localhost; "ticket": 1234567890, "time": 1797973200; login number of 9 digits
"""})
    assert " OK: backed up" in w.run()


def test_a_new_file_is_named_and_stays_here_until_it_is_added(w):
    put(w.home, {"ClaudeBot/new_plan.md": "a plan nobody has read yet\n"})
    status = w.run()
    assert " OK: backed up" in status and "NEW, not in the backup, read and --add: ClaudeBot/new_plan.md" in status
    assert "ClaudeBot/new_plan.md" not in w.there()
    b.main(["--check", "--add", "ClaudeBot/new_plan.md"], w.cfg)
    w.now += timedelta(hours=24)
    w.run("--auto")
    assert "ClaudeBot/new_plan.md" not in w.there()  # looked at, not decided
    w.run("--add", "ClaudeBot\\new_plan.md")
    assert w.there()["ClaudeBot/new_plan.md"] == "a plan nobody has read yet\n"
    put(w.home, {"ClaudeBot/new_plan.md": "changed\n"})
    w.run("--auto")
    assert w.there()["ClaudeBot/new_plan.md"] == "changed\n"  # from then on by itself


@pytest.mark.parametrize("name", ["trading_bot_fp1/live/accounts/fp1/ftmo_account.json", "MT5_ACCOUNT2/account2.env", "ClaudeBot/no.md"])
def test_some_files_cannot_even_be_added(w, name):
    head = w.head()
    assert "not found here, or never taken" in w.run("--add", name, code=1) and w.head() == head


def test_the_hourly_task_backs_up_once_a_day_and_after_a_change_of_the_setup(w):
    w.run("--auto")
    first = w.head()
    put(w.c, {"trading_bot_fp1/live/accounts/fp1/ftmo_state.json": '{"initial_balance": 100000, "day": 2}\n'})
    for h in (1, 5, 23):  # the state changes with every run of the bot: that is for the daily backup
        w.now = EVENING + timedelta(hours=h)
        assert "OK: nothing changed; last backup 2026-12-23T20:20Z" in w.run("--auto") and w.head() == first
    w.task = TASK.replace("--broker-sl on", "--broker-sl on --day-start ny-close")
    assert "the setup changed: scheduled_tasks/FTMO_Demo_Bot_fp1.xml" in w.run("--auto")
    t = w.there()
    assert "ny-close" in t["scheduled_tasks/FTMO_Demo_Bot_fp1.xml"] and '"day": 2' in t["trading_bot_fp1/live/accounts/fp1/ftmo_state.json"]
    second = w.head()
    w.now = EVENING + timedelta(hours=23, minutes=39)  # 19:59 UTC
    assert w.run("--auto") and w.head() == second
    w.now = EVENING + timedelta(days=1)
    assert "(daily)" in w.run("--auto") and w.head() != second


def test_a_new_version_of_the_bot_is_a_change_of_the_setup(w):
    w.run("--auto")
    put(w.c, {"trading_bot_fp1/live/mt5_ftmo_executor.py": 'VERSION = "ftmo-mt5-executor-1.13.0"\n'})
    w.now += timedelta(hours=1)
    assert "the setup changed: system/bots.txt" in w.run("--auto")
    assert "1.13.0 | 1 files changed and not committed" in w.there()["system/bots.txt"]


def test_the_guide_in_the_backups_own_folder_goes_along(w):
    w.run("--auto")
    put(w.repo, {"README.md": "how to build 1.12.0 again\n", "stray.txt": "nobody added this\n"})
    w.now += timedelta(hours=1)
    assert "the setup changed: README.md" in w.run("--auto")
    assert w.there()["README.md"] == "how to build 1.12.0 again\n" and "stray.txt" not in w.there()


@pytest.mark.parametrize("secret", [None, {"mask": {}}, {"never": {}}, {"mask": {"<owner>": []}}, {"mask": {"<owner>": ["S"]}}])
def test_without_the_list_of_what_is_private_nothing_is_pushed(w, secret):
    head = w.head()
    if secret is None:
        w.cfg.private.unlink()
    else:
        w.secret(**secret)
    assert "PROBLEM: backup_private.json" in w.run(code=1) and w.head() == head


@pytest.mark.parametrize("name, whose", [(f"{ROAMING}/A1/config/common.ini", "account1"), ("MT5_ACCOUNT2/config/common.ini", "account2"),
                                         ("MT5_fp1/config/common.ini", "fp1"), ("trading_bot_fp1/live/accounts/fp1/terminal.txt", "fp1")])
@pytest.mark.parametrize("how", ["gone", "without a number"])
def test_without_an_accounts_number_nothing_is_pushed(w, name, whose, how):
    head = w.head()
    (w.c / name).unlink() if how == "gone" else put(w.c, {name: ""})
    status = w.run(code=1)
    assert f"the number of {whose} could not be read" in status and w.head() == head


@pytest.mark.parametrize("name", [f"{ROAMING}/A1/config/common.ini", "MT5_fp1/config/common.ini"])
def test_a_terminal_on_another_account_pushes_nothing(w, name):
    head = w.head()
    put(w.c, {name: ini("59988")})  # then its own number would not be looked for
    status = w.run(code=1)
    assert "no terminal is logged in to the account that" in status and "59988" not in status and w.head() == head


def test_no_number_is_written_down_here(w):
    w.run()
    for f in (w.cfg.private, w.cfg.status, *(p for p in w.repo.rglob("*") if p.is_file() and ".git" not in p.parts)):
        text = f.read_text(encoding="utf-8", errors="replace")
        assert not any(n in text for n in (LOGIN1, LOGIN2, LOGIN4)), f


def test_a_new_account_needs_its_terminal_first(w):
    put(w.c, {"trading_bot_fp1/live/accounts/firm1/ftmo_state.json": "{}\n"})
    assert "the number of firm1 could not be read" in w.run(code=1)
    put(w.c, {"trading_bot_fp1/live/accounts/firm1/terminal.txt": "C:\\MT5_firm1\\terminal64.exe\nportable\n",
              "MT5_firm1/config/common.ini": ini("5667788", "Firm-Server"), "Users/Administrator/ClaudeBot/check_all.py": "# Firm-Server\n"})
    assert " OK" in w.run() and w.there()["trading_bot_fp1/live/accounts/firm1/ftmo_state.json"] == "{}\n"
    assert w.there()["ClaudeBot/check_all.py"] == "# <broker-server>\n"
    put(w.c, {"Users/Administrator/ClaudeBot/check_all.py": "5667788\n"})
    assert "ClaudeBot/check_all.py: firm1" in w.run(code=1)


@pytest.mark.parametrize("name", ["ClaudeBot/MASTER_PLAN_v3.0.md", "ClaudeBot/plans/MASTER_PLAN_v3.0_source.md",
                                  "claude/memory/master-plan-v2.md", "claude/memory/server-security-private.md"])
def test_a_plan_or_a_private_note_is_never_taken(w, name):
    here = {"ClaudeBot": w.home / "ClaudeBot", "claude": w.home / ".claude/projects/C--Users-Administrator"}[name.split("/")[0]]
    put(here, {name.split("/", 1)[1]: "for this server only\n"})
    assert "NEW" not in w.run() and "not found here, or never taken" in w.run("--add", name, code=1)
    put(w.repo, {name: "an old one\n"})  # nor again, when the branch has an old one
    git(w.repo, "add", "-f", name)
    git(w.repo, "commit", "-q", "-m", "as it was")
    w.now += timedelta(hours=24)
    w.run("--auto")
    assert w.there()[name] == "an old one\n"


def test_a_push_that_fails_is_said_and_sent_again(w):
    head, away = w.head(), w.hub.with_name("away.git")
    real, tries = b.git, []

    def offline(cfg, *a, **k):
        if a[0] == "push" and not tries:
            tries.append(1)
            raise b.Problem("git push failed: could not reach the server")
        return real(cfg, *a, **k)
    b.git = offline
    try:
        assert "PROBLEM: git push failed" in w.run("--auto", code=1) and w.head() == head
        w.now += timedelta(hours=1)
        assert "OK: backed up as" in w.run("--auto") and '"held"' in w.there()["trading_bot_fp1/live/accounts/fp1/ftmo_state.json"]
    finally:
        b.git = real
    w.hub.rename(away)
    w.now += timedelta(hours=1)
    assert "PROBLEM: git fetch failed" in w.run("--auto", code=1)


def test_what_somebody_else_pushed_is_never_overwritten(w, tmp_path):
    w.run()
    git(tmp_path, "clone", "-q", "-b", b.BRANCH, str(w.hub), str(tmp_path / "other"))
    put(tmp_path / "other", {"README.md": "written elsewhere\n"})
    git(tmp_path / "other", "commit", "-q", "-am", "elsewhere")
    git(tmp_path / "other", "push", "-q", "origin", b.BRANCH)
    w.now += timedelta(days=1)
    assert " OK: backed up" in w.run("--auto") and w.there()["README.md"] == "written elsewhere\n"  # taken over first
    git(w.repo, "commit", "-q", "--allow-empty", "-m", "here only")
    put(tmp_path / "other", {"README.md": "again\n"})
    git(tmp_path / "other", "pull", "-q", "origin", b.BRANCH)
    git(tmp_path / "other", "commit", "-q", "--allow-empty", "-m", "there only")
    git(tmp_path / "other", "push", "-q", "origin", b.BRANCH)
    head = w.head()
    assert "PROBLEM: git merge failed" in w.run(code=1) and w.head() == head


def test_a_check_pushes_and_writes_nothing(w, capsys):
    head = w.head()
    assert b.main(["--check"], w.cfg) == 0
    assert "checked only, nothing pushed" in capsys.readouterr().out and w.head() == head
    assert git(w.repo, "status", "--porcelain") == "" and not w.cfg.status.exists()


def test_tasks_that_cannot_be_read_are_no_backup(w):
    w.cfg.tasks = lambda: b.windows_tasks()
    b_call, b.call = b.call, lambda *a, **k: subprocess.CompletedProcess(a, 1, b"", b"") if a[0] == "powershell" else b_call(*a, **k)
    try:
        assert "PROBLEM: the scheduled tasks could not be read" in w.run(code=1)
    finally:
        b.call = b_call


def test_a_file_in_windows_own_encoding_is_masked_and_read_too(w):
    put(w.home, {"ClaudeBot/accounts_baseline.txt": f"Someone at {SERVER}\n".encode("utf-16")})
    w.run()
    raw = subprocess.run(["git", "-C", str(w.hub), "show", f"{b.BRANCH}:ClaudeBot/accounts_baseline.txt"], capture_output=True, check=True)
    assert raw.stdout.decode("utf-16") == "<owner> at <broker-server>\n"
    put(w.home, {"ClaudeBot/accounts_baseline.txt": f"login {LOGIN4}\n".encode("utf-16")})
    assert "ClaudeBot/accounts_baseline.txt: fp1" in w.run(code=1)


def test_what_leads_to_a_login_is_kept_out_even_where_every_file_is_asked_for(w):
    put(w.c, {"trading_bot_fp1/live/accounts/fp1/ftmo_state.json.tmp": "{}", "trading_bot_fp1/live/accounts/fp1/firm.env": "LOGIN=544555666\n"})
    w.cfg.places = [b.Place("trading_bot*/live/accounts/*", "", ("*", ".*"), False, known=True)]
    w.run()
    names = {n.rsplit("/", 1)[1] for n in w.there() if "/accounts/fp1/" in n}
    assert names == {"ftmo_state.json", "ftmo_journal.jsonl", "terminal.txt"}


@pytest.mark.parametrize("text, kind", [(f"log in as {LOGIN2}", "account2"), (f"choose {SERVER}", "<broker-server>"), ("ask Someone", "<owner>")])
def test_the_guide_written_by_hand_is_looked_at_too(w, text, kind):
    head = w.head()
    put(w.repo, {"README.md": f"{text}\n"})  # the script does not write this file, so it cannot mask it either
    assert f"README.md: {kind}" in w.run("--auto", code=1) and w.head() == head


def test_the_token_of_a_named_account_stays_here(w):
    w.task = TASK.replace("--broker-sl on", "--live-account real-0a1b2c3d4e5f --broker-sl on")
    w.run()
    assert "--live-account TOKEN --broker-sl on" in w.there()["scheduled_tasks/FTMO_Demo_Bot_fp1.xml"]
