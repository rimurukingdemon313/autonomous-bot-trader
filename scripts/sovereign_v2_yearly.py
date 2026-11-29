"""The owner's three NEW rules (SOVEREIGN second edition, 2026-11-28: SOVEREIGN-TITAN-MAX, TITAN-ULTRA, SEC-TSMOM-4, each
in its eval and funded setting) on the package's own seven markets with bitcoin itself in IBIT's place (the handoff
maps IBIT to BTCUSD), one fresh $200,000 account per calendar year from 2020 to the last day: the account starts
flat at the previous year's last close and trades that year only, through the package's own engines and shield and
the red team's accounting (scripts/sovereign_redteam.py). DESCRIPTIVE: every row is on read data.

    python3 -B scripts/sovereign_v2_yearly.py <history_dir> <history_extra_dir> <last day> <out.json>
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts import sovereign_everything as ev  # noqa: E402
from scripts import sovereign_redteam as rt  # noqa: E402
from scripts import sovereign_v2_redteam as v2  # noqa: E402
from scripts.sovereign_data import EXTRA, file_name  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
pkg = str(ROOT / "research/external/sovereign/v2/sovereign_top3_suite.py")
hist, hist_x, last, out = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], Path(sys.argv[4])
M = ev.extended_module(pkg, ())
raw = rt.load_history(hist, list(M.SECTORS))
raw_x = {s: json.loads((hist_x / f"{file_name(s)}.json").read_text()) for s in EXTRA}
px, assets = ev.wide_panel(raw, raw_x, (), last=last)
days = px["days"]
RULES = [(n, m) for n in M.STRATEGY_REGISTRY for m in ("eval", "funded")]
R = {"assets": assets, "first_day": days[0], "last_day": days[-1], "capital": rt.CAPITAL, "years": {},
     "manifest_core": json.loads((hist / "manifest.json").read_text())["retrieved"],
     "manifest_extra": json.loads((hist_x / "manifest.json").read_text())["retrieved"],
     "bitcoin_last_bar": max(d for d in raw_x["BTC-USD"] if d <= last)}
W = {(n, m): ev.weights_of(lambda n=n, m=m: M.STRATEGY_REGISTRY[n](risk_mode=m), px, assets) for n, m in RULES}
for year in range(2020, int(days[-1][:4]) + 1):
    i0 = max(i for i, d in enumerate(days) if d < f"{year}-01-01")
    i1 = max(i for i, d in enumerate(days) if d <= f"{year}-12-31")
    row = {"from": days[i0 + 1], "to": days[i1], "days": i1 - i0}
    for n, m in RULES:
        r = {}
        for c in (8.0, 16.0):
            book = rt.replay(M, W[(n, m)], px, assets, i0, i1, c)
            s = rt.summary(book)
            r[f"{int(c)}bp"] = {"profit": round(s["profit"]), "worst_fall": round(s["max_dd_intraday"] * 100, 1),
                                "worst_day": round(s["worst_day"] * 100, 1), "prop_first_failure": s["first_failure"]}
            if c == 8.0:
                r["challenge_extremes"] = v2.challenge(book)
                r["challenge_closes"] = v2.challenge(book, extremes=False)
        row[f"{n} ({m})"] = r
    R["years"][str(year)] = row
    print(year, row["from"], row["to"], {k: v["8bp"]["profit"] for k, v in row.items() if isinstance(v, dict)})
out.write_text(json.dumps(R, indent=1, sort_keys=True))
