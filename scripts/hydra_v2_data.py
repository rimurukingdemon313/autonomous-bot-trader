"""TLT's daily bars for HYDRA-V2 (research/external/hydra-v2/), which adds US long Treasuries to the seven markets.

They are fetched with the SOVEREIGN fetcher itself (scripts/sovereign_data.py), called unchanged: SOV3-F freezes that
file by hash, so only the symbol list and the folder are given here. Yahoo is reachable from GitHub's runner, not
from the research director's session (.github/workflows/hydra-v2-data.yml).

    python scripts/hydra_v2_data.py --out <dir>      # writes <dir>/history_tlt/TLT.json and its manifest.json
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.sovereign_data import FIRST, chart, write  # noqa: E402

SYMBOLS = ("TLT",)
FOLDER = "history_tlt"


def fetch(out: Path, now: datetime, fetch_one=chart) -> dict:
    return write(out, now, FIRST, fetch=fetch_one, symbols=SYMBOLS, folder=FOLDER)


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    man = fetch(Path(a.out), datetime.now(timezone.utc))
    print(json.dumps({"retrieved": man["retrieved"], "failed": man["failed"],
                      "series": {s: {k: x[k] for k in ("rows", "first", "last")} for s, x in man["series"].items()}},
                     indent=1))
    return 1 if man["failed"] else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
