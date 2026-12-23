"""The script that keeps the bot running while nobody is logged on to Windows, driven with a fake Windows: quser, PowerShell,
taskkill and the scripts it starts are answered here, and the clock is ours. Its own decisions are never replaced.
Run: python -m pytest -q test_nologon_fallback.py   (needs no Windows, touches no terminal)"""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace as NS

import pytest

HERE = Path(__file__).parent
NOBODY = NS(stdout="", stderr="No User exists for *\n", returncode=1)
HERE_NOW = NS(stdout=" USERNAME  SESSIONNAME  ID  STATE\n>administrator  rdp-tcp#3  2  Active\n", stderr="", returncode=0)
LEFT_OPEN = NS(stdout=" USERNAME  SESSIONNAME  ID  STATE\n administrator               2  Disc\n", stderr="", returncode=0)


class Windows:
    """What a run would meet. Every command it starts is kept, in order, with the clock it was started at."""

    def __init__(self, monkeypatch, tmp_path, account=4):
        monkeypatch.setattr(sys, "argv", ["nologon_fallback.py", "--account", str(account)])
        spec = importlib.util.spec_from_file_location("nologon_under_test", HERE / "nologon_fallback.py")
        self.m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.m)
        self.m.LOG, self.m.STATE = tmp_path / "nologon.log", tmp_path / "state.json"
        self.now, self.who, self.procs, self.did = 1_798_000_000.0, NOBODY, [], []
        self.takes, self.exits, self.slow_powershell, self.no_quser = {}, {}, False, False
        monkeypatch.setattr(self.m.time, "time", lambda: self.now)
        monkeypatch.setattr(self.m.time, "sleep", self.sleep)
        monkeypatch.setattr(self.m.subprocess, "run", self.run)

    def sleep(self, s):
        self.now += s

    def run(self, cmd, **kw):
        name = Path(str(cmd[1]).replace("\\", "/")).name if "python" in cmd[0] else cmd[0]
        self.did.append((name, self.now, cmd))
        self.now += self.takes.get(name, 0)
        if name == "quser":
            if self.no_quser:
                raise FileNotFoundError("quser")
            return self.who
        if name == "powershell":
            if self.slow_powershell:
                raise subprocess.TimeoutExpired(cmd, kw["timeout"])
            return NS(stdout=json.dumps(self.procs), stderr="", returncode=0)
        if name == "taskkill":
            self.procs = [p for p in self.procs if str(p["ProcessId"]) != cmd[-1]]
        return NS(stdout="", stderr="", returncode=self.exits.get(name, 0))

    def start(self):
        """One start by the Task Scheduler; the names of what it started."""
        self.did = []
        self.m.main()
        return [d[0] for d in self.did]

    def terminal(self, session=0, path=None, pid=77):
        return {"ProcessId": pid, "Name": "terminal64.exe", "SessionId": session, "ExecutablePath": path or self.m.TERMINAL, "CommandLine": ""}

    def text(self):
        return self.m.LOG.read_text(encoding="utf-8") if self.m.LOG.exists() else ""


@pytest.fixture
def win(monkeypatch, tmp_path):
    return Windows(monkeypatch, tmp_path)


WD, BOT = "mt5_watchdog_fp1.py", "mt5_ftmo_executor.py"


def test_nobody_logged_on_the_terminal_is_watched_and_the_bot_runs_without_powershell(win):
    assert win.start() == ["quser", WD, BOT]


def test_the_bot_runs_every_15_minutes_and_the_terminal_is_watched_every_5(win):
    runs = []
    for _ in range(13):  # one hour of starts, each 5 minutes after the last
        t = win.now
        runs.append(win.start())
        win.now = t + 300
    assert [BOT in r for r in runs] == [True, False, False] * 4 + [True]
    assert all(WD in r for r in runs)


@pytest.mark.parametrize("minute", range(0, 60, 5))
def test_the_first_start_after_a_restart_runs_the_bot_at_any_minute_of_the_hour(win, minute):
    win.now += 60 * minute + 180  # account 4 starts at minutes 3, 8, 13 ...
    assert BOT in win.start()


def test_a_slow_terminal_check_does_not_cost_the_bot_its_turn(win):
    win.takes[WD] = 300
    t = win.now
    assert win.start() == ["quser", WD, BOT]
    win.now, win.takes = t + 900, {WD: 300}  # the turn is counted from the start of a run, so it does not drift
    assert BOT in win.start()


def test_a_run_that_failed_is_tried_again_at_the_next_start_and_a_good_one_is_not(win):
    win.exits[BOT] = 1
    assert BOT in win.start()
    win.now += 300
    win.exits[BOT] = 0
    assert BOT in win.start()
    win.now += 300
    assert BOT not in win.start()


def test_a_clock_that_was_set_back_does_not_stop_the_bot(win):
    win.start()
    win.now -= 7200
    assert BOT in win.start()


@pytest.mark.parametrize("who", [HERE_NOW, LEFT_OPEN])
def test_somebody_logged_on_nothing_is_started_and_no_powershell(win, who):
    win.m.save_state({"background": False, "bot": 0.0})
    win.who = who
    assert win.start() == ["quser"]


def test_the_background_terminal_is_closed_once_when_somebody_logs_on_and_the_normal_task_is_started(win):
    win.start()
    win.procs = [win.terminal(), win.terminal(path=r"C:\other\terminal64.exe", pid=78), win.terminal(session=2, pid=79)]
    win.who = HERE_NOW
    did = win.start()
    assert [d[2][-1] for d in win.did if d[0] == "taskkill"] == ["77", "77"]  # this account's, in session 0, no other
    assert "Start-ScheduledTask Exness_MT5_Watchdog_fp1" in win.did[-1][2][-1] and did[-1] == "powershell"
    assert win.start() == ["quser"]  # handed back: from now on no PowerShell


def test_a_terminal_is_not_closed_under_a_working_bot(win):
    win.start()
    busy = {"ProcessId": 5, "Name": "python.exe", "SessionId": 0, "ExecutablePath": "", "CommandLine": f"python.exe {win.m.BOT[0]} --account fp1"}
    win.procs, win.who = [win.terminal(), busy], HERE_NOW
    assert "taskkill" not in win.start()
    win.procs = [win.terminal()]
    assert "taskkill" in win.start()  # and it is not forgotten


def test_when_they_log_off_again_the_bot_runs_at_the_first_start(win):
    win.start()
    win.who = HERE_NOW
    win.start()
    win.now += 300
    win.who = NOBODY
    assert BOT in win.start()


@pytest.mark.parametrize("answer", [NS(stdout="", stderr="Error 0x000006BA enumerating sessionnames", returncode=1), None])
def test_an_unclear_answer_is_asked_of_powershell(win, answer):
    win.who, win.no_quser = answer, answer is None
    win.procs = [{"ProcessId": 9, "Name": "explorer.exe", "SessionId": 2, "ExecutablePath": "", "CommandLine": ""}]
    win.m.save_state({"background": False, "bot": 0.0})
    assert win.start() == ["quser", "powershell"]  # somebody is there
    win.procs = []
    assert win.start() == ["quser", "powershell", WD, BOT]  # nobody
    assert "asking PowerShell" in win.text()


def test_when_nobody_can_tell_nothing_is_started(win):
    win.no_quser = win.slow_powershell = True
    with pytest.raises(subprocess.TimeoutExpired):
        win.start()
    assert [d[0] for d in win.did] == ["quser", "powershell"]


@pytest.mark.parametrize("text", ["", "{", "[]", '{"background": false}', '{"background": false, "bot": "x"}', '{"background": 0, "bot": 1}'])
def test_a_damaged_state_means_look_once_for_a_background_terminal_and_the_bot_is_due(win, text):
    win.m.STATE.write_text(text)
    win.who, win.procs = HERE_NOW, [win.terminal()]
    assert "taskkill" in win.start()
    win.m.STATE.write_text(text)
    win.who, win.procs = NOBODY, []
    assert BOT in win.start()


def test_the_test_switch_acts_as_if_nobody_were_there(win, monkeypatch):
    monkeypatch.setattr(sys, "argv", [*sys.argv, "--force-nologon"])
    win.who = HERE_NOW
    assert win.start() == [WD, BOT]
    assert win.start() == [WD, BOT]


def test_a_script_that_never_ends_is_given_up_and_the_bot_still_runs(win, monkeypatch):
    real = win.run

    def run(cmd, **kw):
        if WD in str(cmd):
            raise subprocess.TimeoutExpired(cmd, kw["timeout"])
        return real(cmd, **kw)

    monkeypatch.setattr(win.m.subprocess, "run", run)
    assert BOT in win.start()
    assert "did not finish in 420 s" in win.text()


def test_a_run_cut_off_in_the_middle_does_not_forget_the_terminal_it_opened(win, monkeypatch):
    win.m.save_state({"background": False, "bot": 0.0})
    real = win.run

    def run(cmd, **kw):
        if BOT in str(cmd):
            raise SystemExit("the server went down here")
        return real(cmd, **kw)

    monkeypatch.setattr(win.m.subprocess, "run", run)
    with pytest.raises(SystemExit):
        win.start()
    monkeypatch.setattr(win.m.subprocess, "run", real)
    win.who, win.procs = HERE_NOW, [win.terminal()]
    assert "taskkill" in win.start()
