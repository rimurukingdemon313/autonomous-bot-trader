"""NEWS-0: which free daily news archives could a study of the owner's positions use? An availability probe only.

It records each source's coverage (first and last dates, counts, sizes) and never its text, tone or any value derived
from it, so that the study's preregistration can choose a source before any of its data has been read. It runs on
GitHub's runner (.github/workflows/news-probe.yml): the news hosts are not reachable from the research director's
session. No key, no paid service.

    python scripts/news_probe.py --out <dir>      # writes <dir>/news-probe.json
"""

from __future__ import annotations

import argparse
import json
import re
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

UA = {"User-Agent": "autonomous-bot-trader research probe (availability only)"}
WIKI_DAYS = ("2008_January_15", "2012_June_15", "2016_June_15", "2020_March_16", "2024_June_3", "2026_November_30")


def _get(url: str, opener, limit: int | None = None) -> tuple[int, bytes]:
    with opener(urllib.request.Request(url, headers=UA), timeout=90) as r:
        return r.status, (r.read() if limit is None else r.read(limit))


def gdelt_doc(opener) -> dict:
    """The DOC 2.0 API's daily volume timeline for one query: how many days it covers, not what they hold."""
    url = ("https://api.gdeltproject.org/api/v2/doc/doc?query=%22crude%20oil%22&mode=timelinevolraw&format=json"
           "&startdatetime=20150101000000&enddatetime=20261201000000")
    status, body = _get(url, opener)
    series = ((json.loads(body).get("timeline") or [{}])[0].get("data")) or []
    dates = [p.get("date") for p in series if p.get("date")]
    return {"status": status, "points": len(dates), "first": min(dates) if dates else None,
            "last": max(dates) if dates else None}


def file_index(url: str, pattern: str, opener) -> dict:
    """A GDELT index page: the dated files it lists, first, last and how many."""
    status, body = _get(url, opener)
    days = sorted(set(re.findall(pattern, body.decode("utf-8", "replace"))))
    return {"status": status, "files": len(days), "first": days[0] if days else None,
            "last": days[-1] if days else None}


def gdelt_v2(opener) -> dict:
    """GDELT 2.0's file list: its first and its latest timestamp (the list's head and lastupdate.txt)."""
    _, head = _get("http://data.gdeltproject.org/gdeltv2/masterfilelist.txt", opener, limit=4096)
    status, last = _get("http://data.gdeltproject.org/gdeltv2/lastupdate.txt", opener)
    stamp = lambda b: (re.findall(r"/(\d{14})\.", b.decode("utf-8", "replace")) or [None])[0]  # noqa: E731
    return {"status": status, "first": stamp(head), "last": stamp(last)}


def wikipedia(opener) -> dict:
    """The Current events portal's daily pages: whether a page exists for a few dates across the years, and its size."""
    titles = "|".join(f"Portal:Current_events/{d}" for d in WIKI_DAYS)
    url = ("https://en.wikipedia.org/w/api.php?action=query&prop=info&format=json&formatversion=2&titles="
           + urllib.request.quote(titles))
    status, body = _get(url, opener)
    pages = json.loads(body)["query"]["pages"]
    return {"status": status, "pages": {p["title"].split("/")[-1]: (None if p.get("missing") else p.get("length"))
                                        for p in pages}}


SOURCES = {
    "gdelt_doc_api": gdelt_doc,
    "gdelt_v1_events": lambda o: file_index("http://data.gdeltproject.org/events/index.html",
                                            r"(\d{8})\.export\.CSV\.zip", o),
    "gdelt_v1_gkg": lambda o: file_index("http://data.gdeltproject.org/gkg/index.html", r"(\d{8})\.gkg\.csv\.zip", o),
    "gdelt_v2": gdelt_v2,
    "wikipedia_current_events": wikipedia,
}


def run(now: datetime, opener=urllib.request.urlopen) -> dict:
    out = {"probe": "NEWS-0", "at": now.isoformat(), "reads": "coverage only: no text, tone or value", "sources": {}}
    for name, f in SOURCES.items():
        try:
            out["sources"][name] = f(opener)
        except Exception as e:  # noqa: BLE001 - named, never replaced
            out["sources"][name] = {"error": f"{type(e).__name__}: {e}"[:300]}
    return out


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    R = run(datetime.now(timezone.utc))
    Path(a.out).mkdir(parents=True, exist_ok=True)
    (Path(a.out) / "news-probe.json").write_text(json.dumps(R, indent=1, sort_keys=True) + "\n")
    print(json.dumps(R, indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    import sys
    raise SystemExit(main(sys.argv[1:]))
