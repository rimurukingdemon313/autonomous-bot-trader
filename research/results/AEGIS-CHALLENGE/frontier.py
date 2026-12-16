import json, sys
R = json.load(open(sys.argv[1]))
MULTS = (1.0, 1.2, 1.35, 1.6, 1.8, 2.0, 2.4)
def comb(src, per, t, m1, m2):
    a, b = R[src][per][f"{t}|{m1}|p1"], R[src][per][f"{t}|{m2}|p2"]
    p = a["pass"] * b["pass"]
    att = a["mean_days_all"] + a["pass"] * b["mean_days_all"]
    med = ((a["median_days_pass"] or 0) + (b["median_days_pass"] or 0)) / 21
    return p, (att / p / 21 if p else 99), med
# frontier on the selection period: for each P floor, the fastest (expected months to funded with restarts)
rows = [(t, m1, m2, *comb("boot", "2008-2019", t, m1, m2)) for t in ("T0", "T1", "T2") for m1 in MULTS for m2 in MULTS]
print("P-floor | config | 08-19 boot P, exp months, median months if pass | 20-26 boot | 08-19 hist | 20-26 hist")
for fl in (0.45, 0.50, 0.55, 0.60, 0.65, 0.70, 0.75):
    f = [r for r in rows if r[3] >= fl]
    b = min(f, key=lambda r: r[4])
    line = f"{fl:.2f} | {b[0]} {b[1]}/{b[2]}"
    for src, per in (("boot", "2008-2019"), ("boot", "2020-2026"), ("hist", "2008-2019"), ("hist", "2020-2026")):
        p, mo, med = comb(src, per, b[0], b[1], b[2])
        line += f" | {100*p:.0f}% {mo:.1f} {med:.1f}"
    print(line)
print("unconstrained fastest:", min(rows, key=lambda r: r[4])[:5])
