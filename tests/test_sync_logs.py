"""live/sync_logs.py against real git repositories on disk: an origin, and a clone standing in for the VPS. The logs
must reach vps-logs and nothing else may move."""

from __future__ import annotations

import subprocess
from datetime import datetime, timezone
from pathlib import Path

from live import mt5_ftmo_executor as ex
from live import sync_logs as sl

NOW = datetime(2026, 12, 11, 16, 0, tzinfo=timezone.utc)


def sh(*args, cwd):
    r = subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@localhost", *args], cwd=cwd,
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return r.stdout.strip()


def setup(tmp: Path):
    origin, seed, vps = tmp / "origin.git", tmp / "seed", tmp / "vps"
    sh("init", "-q", "--bare", "-b", "main", str(origin), cwd=tmp)
    sh("init", "-q", "-b", "main", str(seed), cwd=tmp)
    (seed / "live").mkdir()
    (seed / "live" / "mt5_ftmo_executor.py").write_text("# the bot\n")
    (seed / ".gitignore").write_text("live/_vps_logs/\nlive/ftmo_*\nlive/accounts/\n")
    sh("add", "-A", cwd=seed)
    sh("commit", "-q", "-m", "main", cwd=seed)
    sh("push", "-q", str(origin), "main", cwd=seed)
    sh("clone", "-q", str(origin), str(vps), cwd=tmp)
    return origin, vps


def files_on(origin, ref):
    return sorted(sh("ls-tree", "-r", "--name-only", ref, cwd=origin).splitlines())


def test_logs_reach_vps_logs_and_nothing_else_moves(tmp_path):
    origin, vps = setup(tmp_path)
    main_before = sh("rev-parse", "main", cwd=origin)
    live = vps / "live"
    (live / "ftmo_demo_log.csv").write_text("utc_time,event\n2026-12-11 15:30:00,REBALANCE\n")
    (live / "ftmo_last_run.txt").write_text("ok\n")
    assert sl.sync(live, NOW) == "pushed to vps-logs"
    assert files_on(origin, "vps-logs") == ["README.md", "ftmo_demo_log.csv", "ftmo_last_run.txt"]
    assert sh("rev-parse", "main", cwd=origin) == main_before  # main never moves
    assert sh("status", "--short", cwd=vps) == ""  # the clone's own tree stays clean
    assert sl.sync(live, NOW) == "nothing new"
    (live / "ftmo_demo_log.csv").write_text("utc_time,event\n2026-12-11 15:30:00,REBALANCE\n2026-12-12,KILL\n")
    assert sl.sync(live, NOW) == "pushed to vps-logs"
    assert "KILL" in sh("show", "vps-logs:ftmo_demo_log.csv", cwd=origin)
    assert sh("rev-parse", "main", cwd=origin) == main_before


def test_a_second_machine_continues_the_same_branch(tmp_path):
    origin, vps = setup(tmp_path)
    (vps / "live" / "ftmo_demo_log.csv").write_text("first\n")
    assert sl.sync(vps / "live", NOW) == "pushed to vps-logs"
    other = tmp_path / "other"
    sh("clone", "-q", str(origin), str(other), cwd=tmp_path)
    (other / "live" / "ftmo_last_run.txt").write_text("second\n")
    assert sl.sync(other / "live", NOW) == "pushed to vps-logs"
    assert files_on(origin, "vps-logs") == ["README.md", "ftmo_last_run.txt"]
    assert len(sh("rev-list", "vps-logs", cwd=origin).splitlines()) == 2


def test_a_cleared_halt_is_cleared_on_the_branch_too(tmp_path):
    origin, vps = setup(tmp_path)
    halt = vps / "live" / "ftmo_halt.json"
    halt.write_text('{"kind": "daily"}')
    sl.sync(vps / "live", NOW)
    assert "ftmo_halt.json" in files_on(origin, "vps-logs")
    halt.unlink()
    sl.sync(vps / "live", NOW)
    assert "ftmo_halt.json" not in files_on(origin, "vps-logs")


def test_each_other_account_is_synced_in_its_own_folder(tmp_path):
    origin, vps = setup(tmp_path)
    (vps / "live" / "ftmo_demo_log.csv").write_text("first account\n")
    two = vps / "live" / "accounts" / "demo2"
    two.mkdir(parents=True)
    (two / "ftmo_demo_log.csv").write_text("second account\n")
    (two / "terminal.txt").write_text("C:\\MT5 two\\terminal64.exe\n")  # a local path: never copied
    assert sl.sync(vps / "live", NOW) == "pushed to vps-logs"
    assert files_on(origin, "vps-logs") == ["README.md", "accounts/demo2/ftmo_demo_log.csv", "ftmo_demo_log.csv"]
    assert sh("show", "vps-logs:accounts/demo2/ftmo_demo_log.csv", cwd=origin) == "second account"


def test_a_folder_that_is_not_a_clone_is_skipped(tmp_path):
    (tmp_path / "live").mkdir()
    assert sl.sync(tmp_path / "live", NOW).startswith("skipped")


def test_the_accounts_fingerprint_is_never_synced():
    assert not {ex.FILES["account"], ex.FILES["lock"], ex.FILES["start"]} & set(sl.COPIED)
