"""The forward record's sessions, replayed for the owner's rules of 2026-12-08, as the owner asked: "test them on the
data we are testing the strategies on now, as if it were live".

Each engine sees, at each close, only the bars up to that close, and is booked by the record's own accounting: from
$200,000 at the close of 2026-11-27, the weights decided at a close earn the next session, 8 bps for each unit of
weight traded (the entry included), no shield, and a firm's two rules on the day's adverse extremes. With --check, the
two existing records are first rebuilt from the same bars with their own code and compared with their published
book.json, dollar for dollar.

A REPLAY, NOT A RECORD: these sessions had happened before the rules arrived, and the rules' author could have seen
them. It is shown beside the record, never added to it, and never counted as forward evidence.

    python3 -B scripts/new_rules_replay.py <data_dir> <out.json> [--check <sovereign_book.json> <hydra_v2_book.json>]
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts import hydra_v2_book as hb  # noqa: E402
from scripts import new_rules as nr  # noqa: E402
from scripts import sovereign_everything as ev  # noqa: E402
from scripts import sovereign_redteam as rt  # noqa: E402
from scripts import sovereign_v2_book as book  # noqa: E402

START, LAST, TODAY = "2026-11-27", "2026-12-07", "2026-12-08"
LABEL = ("REPLAY of sessions that had already happened when the rules arrived (2026-12-08): shown beside the record, "
         "never added to it, never counted")


def book_of(W, px: dict, assets: list[str], i0: int, i1: int) -> dict:
    b = rt.replay(book._no_shield(), W, px, assets, i0, i1, 8.0)
    rows = [{k: r[k] for k in ("day", "equity", "start", "worst_eq", "ret", "cost", "gross", "net", "short")}
            for r in b["rows"]]
    return {"rows": rows, "equity": rows[-1]["equity"], "net_since_start": rows[-1]["equity"] - rt.CAPITAL,
            "worst_fall_intraday": rt.summary(b)["max_dd_intraday"], "firm": rt.prop(b),
            "weights_held": {px["days"][t + 1]: {book.SYMBOL.get(a, a): float(W[t, j]) for j, a in enumerate(assets)
                                                 if W[t, j]} for t in range(i0, i1)}}


def replay(raw: dict, raw_x: dict, start: str = START, last: str = LAST) -> dict:
    px, assets = ev.wide_panel(raw, raw_x, (), last=last)
    if px["days"][-1] != last or not px["live"]["IBIT"][-1]:
        raise SystemExit(f"{last} is not a final session with bitcoin's own bar in these data")
    i0, i1 = px["days"].index(start), len(px["days"]) - 1
    return {"label": LABEL, "start": start, "last": last,
            "rules": {k: book_of(ev.weights_of(make, px, assets), px, assets, i0, i1)
                      for k, make in nr.factories().items()}}


def check(raw: dict, raw_x: dict, tlt: dict, published: dict) -> dict:
    """The two records rebuilt from the same bars by their own code, against what they published."""
    mine = {**book.build(raw, raw_x, TODAY)["rules"], **hb.build(raw, raw_x, tlt, TODAY)["rules"]}
    if set(mine) != set(published):
        raise SystemExit(f"the settings differ: {sorted(set(mine) ^ set(published))}")
    out = {}
    for k, r in published.items():
        a, b = mine[k]["rows"], r["rows"]
        out[k] = {"sessions": len(a), "same_days": [x["day"] for x in a] == [x["day"] for x in b],
                  "largest_equity_difference": max(abs(x["equity"] - y["equity"]) for x, y in zip(a, b)),
                  "largest_worst_difference": max(abs(x["worst_eq"] - y["worst_eq"]) for x, y in zip(a, b))}
    return out


def main(argv: list[str]) -> int:
    data, out = Path(argv[0]), Path(argv[1])
    raw, raw_x = book.load(data / "history", data / "history_extra")
    R = replay(raw, raw_x)
    if "--check" in argv:
        i = argv.index("--check")
        pub = {}
        for p in argv[i + 1: i + 3]:
            pub.update(json.loads(Path(p).read_text())["rules"])
        R["check"] = check(raw, raw_x, json.loads((data / "history_tlt" / "TLT.json").read_text()), pub)
    out.write_text(json.dumps(R, indent=1, sort_keys=True) + "\n")
    for k, r in R["rules"].items():
        print(k, round(r["equity"], 2), round(r["net_since_start"], 2), f"{100 * r['worst_fall_intraday']:.2f}%",
              r["firm"]["first_failure"])
    for k, c in R.get("check", {}).items():
        print("CHECK", k, c)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
