"""The NEWS-0 probe (scripts/news_probe.py) records coverage and nothing else: dates, counts and sizes, never a value
from the sources, and a refused source is named, never replaced."""

import io
import json
from datetime import datetime, timezone

from scripts import news_probe as npb

NOW = datetime(2026, 12, 3, 13, 0, tzinfo=timezone.utc)


class _Resp(io.BytesIO):
    status = 200

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def _opener(req, timeout=0):
    url = req.full_url
    if "api/v2/doc" in url:
        body = {"timeline": [{"data": [{"date": "20170101T000000Z", "value": 812},
                                       {"date": "20261130T000000Z", "value": 977}]}]}
        return _Resp(json.dumps(body).encode())
    if "events/index" in url:
        return _Resp(b'<a href="20130401.export.CSV.zip">x</a><a href="20261202.export.CSV.zip">y</a>')
    if "gkg/index" in url:
        raise OSError("host refused")
    if "masterfilelist" in url:
        return _Resp(b"1 a http://data.gdeltproject.org/gdeltv2/20150218230000.export.CSV.zip\n")
    if "lastupdate" in url:
        return _Resp(b"1 a http://data.gdeltproject.org/gdeltv2/20261203124500.export.CSV.zip\n")
    pages = [{"title": "Portal:Current events/2008 January 15", "length": 5120},
             {"title": "Portal:Current events/2026 November 30", "missing": True}]
    return _Resp(json.dumps({"query": {"pages": pages}}).encode())


def test_it_records_coverage_and_never_a_value():
    R = npb.run(NOW, opener=_opener)
    doc = R["sources"]["gdelt_doc_api"]
    assert doc == {"status": 200, "points": 2, "first": "20170101T000000Z", "last": "20261130T000000Z"}
    assert "812" not in json.dumps(R) and "977" not in json.dumps(R)  # the volumes themselves are never kept
    assert R["sources"]["gdelt_v1_events"] == {"status": 200, "files": 2, "first": "20130401", "last": "20261202"}
    assert R["sources"]["gdelt_v2"] == {"status": 200, "first": "20150218230000", "last": "20261203124500"}
    assert R["sources"]["wikipedia_current_events"]["pages"] == {"2008 January 15": 5120, "2026 November 30": None}


def test_a_refused_source_is_named_and_not_replaced():
    R = npb.run(NOW, opener=_opener)
    assert set(R["sources"]["gdelt_v1_gkg"]) == {"error"} and "host refused" in R["sources"]["gdelt_v1_gkg"]["error"]
