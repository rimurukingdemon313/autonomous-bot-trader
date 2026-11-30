"""TLT's bars for HYDRA-V2 (scripts/hydra_v2_data.py) come from the SOVEREIGN fetcher, called unchanged: only TLT is
asked for, it lands in its own folder, and what is not served is named, not replaced."""

import json
from datetime import datetime, timezone

from scripts import hydra_v2_data as hd
from tests.unit.test_trinity_data import _res

NOW = datetime(2026, 11, 30, 8, 0, tzinfo=timezone.utc)


def test_only_tlt_is_fetched_into_its_own_folder(tmp_path):
    asked = []
    good = _res([(datetime(2026, 11, 27, 14, 30, tzinfo=timezone.utc), 90, 91, 89, 90.5, 100, 90.4)])

    def fetch(sym, first, now):
        asked.append(sym)
        return good

    man = hd.fetch(tmp_path, NOW, fetch_one=fetch)
    assert asked == ["TLT"] and not man["failed"]
    assert man["series"]["TLT"]["file"] == "history_tlt/TLT.json"
    assert json.loads((tmp_path / "history_tlt" / "TLT.json").read_text())["2026-11-27"]["c"] == 90.5
    assert not (tmp_path / "history").exists()


def test_a_refused_fetch_is_named_and_nothing_is_written_in_its_place(tmp_path):
    def fetch(sym, first, now):
        raise OSError("host refused")

    man = hd.fetch(tmp_path, NOW, fetch_one=fetch)
    assert set(man["failed"]) == {"TLT"} and not (tmp_path / "history_tlt" / "TLT.json").exists()
