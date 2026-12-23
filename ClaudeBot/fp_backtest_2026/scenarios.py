"""What if account #4 had started on 2026-01-02, 2026-03-02 or 2026-08-03? And every other 2026 start, for context.
    python scenarios.py series.npz
"""
import json
import numpy as np
from paths import PROF, days, idx_after, n, run

NAMES = {0: "still running on 2026-12-18", 1: "PASSED", 2: "FIRM BREACH (account lost)", 3: "own -9.4% stop (account lost)"}
CAP = 100_000


def one(stage, s):
    r = run([s], PROF[stage], keep=True)
    g = {k: (v[0] if isinstance(v, np.ndarray) else v[0]) for k, v in r.items()}
    st, e = int(g["status"]), int(g["ended"])
    out = {"stage": stage, "first_pnl_day": str(days[s]), "last_day": str(days[e]), "result": NAMES[st],
           "sessions": e - s + 1, "equity_end": round(CAP * g["E"]), "worst_close_day_pct": round(100 * g["worst_day"], 2), "worst_intraday_pct": round(100 * g["intra"], 2),
           "lowest_equity": round(CAP * g["low"]), "max_drawdown_pct": round(100 * g["mdd"], 2),
           "daily_stops": int(g["stops"]),
           "plock_day": str(days[g["latch_at"]]) if g["latch_at"] >= 0 else None}
    months = {}
    for d, eq in g["path"].items():
        months[d[:7]] = round(CAP * eq)
    out["month_end_equity"] = months
    return out, st, e


res = {}
for label, date in (("January 2026", "2026-01-02"), ("March 2026", "2026-03-02"), ("August 2026", "2026-08-03")):
    s = idx_after(date)
    chain = []
    for stage in ("fp_phase1_balanced", "fp_phase2_balanced", "fp_funded_fast"):
        if s >= n:
            break
        o, st, e = one(stage, s)
        chain.append(o)
        if st != 1:
            break
        s = e + 2  # the next account trades at the session after the pass day: its first P&L day is one later
    res[label] = chain
    print(f"\n=== start {label} (session {date})")
    for o in chain:
        print(json.dumps({k: v for k, v in o.items() if k != "month_end_equity"}))
        print("   month ends:", o["month_end_equity"])

# Every 2026 session as a phase-1 start (paths overlap; context, not independent trials)
y = np.array([d[:7] for d in days])
starts = np.array([i for i in range(1, n) if days[i - 1] >= "2026-01-02"])
r = run(starts, PROF["fp_phase1_balanced"])
print("\n=== every 2026 start, phase 1 (fp_phase1_balanced) to 2026-12-18:", len(starts), "starts")
for code in (1, 2, 3, 0):
    print(f"  {NAMES[code]}: {(r['status'] == code).sum()}")
p = r["status"] == 1
print("  median sessions to pass: %d, fastest %d, slowest %d" % (np.median((r["ended"] - starts + 1)[p]),
      ((r["ended"] - starts + 1)[p]).min(), ((r["ended"] - starts + 1)[p]).max()))
print("  worst single day over all paths: %.2f%%" % (100 * r["worst_day"].min()))
by = {}
for i, s in enumerate(starts):
    by.setdefault(str(days[s - 1])[:7], []).append(int(r["status"][i]))
for mth, v in by.items():
    v = np.array(v)
    print(f"  starts in {mth}: {len(v)} | passed {(v == 1).sum()} | firm breach {(v == 2).sum()} | own stop {(v == 3).sum()} | running {(v == 0).sum()}")
json.dump(res, open("scenarios.json", "w"), indent=1)
