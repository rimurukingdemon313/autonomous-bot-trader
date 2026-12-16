import json, sys
R = json.load(open(sys.argv[1]))
MULTS = (1.0, 1.2, 1.35, 1.6, 1.8, 2.0, 2.4)
def comb(src, per, t, m1, m2):
    a, b = R[src][per][f"{t}|{m1}|p1"], R[src][per][f"{t}|{m2}|p2"]
    p = a["pass"] * b["pass"]
    att = a["mean_days_all"] + a["pass"] * b["mean_days_all"]
    return p, (att / p / 21 if p else 99), a, b
rows = []
for t in ("T0", "T1", "T2"):
    for m1 in MULTS:
        for m2 in MULTS:
            p, mo, a, b = comb("boot", "2008-2019", t, m1, m2)
            rows.append((t, m1, m2, p, mo))
feas = [r for r in rows if r[3] >= 0.80]
best = min(feas, key=lambda r: r[4]) if feas else max(rows, key=lambda r: r[3])
print("feasible", len(feas), "of", len(rows), "| SELECTED", best)
print("\nper phase, bootstrap 2008-2019 (pass / firm fail / own stop / open / median months of passes / mean months all):")
for t in ("T0", "T1", "T2"):
    for ph in ("p1", "p2"):
        print(t, ph, " ".join(f"{m}:{100*R['boot']['2008-2019'][f'{t}|{m}|{ph}']['pass']:.0f}%/{100*R['boot']['2008-2019'][f'{t}|{m}|{ph}']['firm_fail']:.0f}/{100*R['boot']['2008-2019'][f'{t}|{m}|{ph}']['own_stop']:.0f}/{100*R['boot']['2008-2019'][f'{t}|{m}|{ph}']['open']:.0f}/{(R['boot']['2008-2019'][f'{t}|{m}|{ph}']['median_days_pass'] or 0)/21:.1f}/{R['boot']['2008-2019'][f'{t}|{m}|{ph}']['mean_days_all']/21:.1f}" for m in MULTS))
print("\nbest per throttle (2008-2019 boot, P>=0.80):")
for t in ("T0", "T1", "T2"):
    f = [r for r in feas if r[0] == t]
    if f:
        print(" ", min(f, key=lambda r: r[4]))
print("\ncandidates on both periods (boot | hist): p_both, months_to_funded")
for (t, m1, m2) in ((best[0], best[1], best[2]), ("T1", 1.6, 1.35), ("T1", 1.0, 1.0), ("T2", 1.6, 1.35), ("T0", 1.0, 1.0)):
    line = f"{t} {m1}/{m2}:"
    for src in ("boot", "hist"):
        for per in ("2008-2019", "2020-2026"):
            p, mo, a, b = comb(src, per, t, m1, m2)
            line += f" | {src} {per} P={100*p:.0f}% {mo:.1f}mo"
    print(line)
