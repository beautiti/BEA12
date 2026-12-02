#!/usr/bin/env python3
"""P3 (pre-registered): counter / seed generators  z_t = A*tau_t + B (mod N),  N = |D|.
tau = record index n, continuous day count d, or the id column.  Inside every value of every context
family (and the whole series), the largest set of records consistent with ONE pair (A, B).
Two points always determine a line, so the reported quantity is the EXCESS support = support - 2.
Method: anchors spread over each group (80 per group); every partner votes for ALL solutions A of the
linear congruence (g of them, g = gcd(d tau, N)); partners with g > 1000 are skipped and counted.
Correction recorded: the first version used only g = 1 pairs and found 12 of 40 planted points in its control."""
import sys, os, math, collections, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import load_records, N_D
import P_contexts, datetime as dt
path = sys.argv[1] if len(sys.argv) > 1 else "s11.json"
R = load_records(path); n = len(R)
ctx, year = P_contexts.build(R)
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "R1", "data", "stage2_colex_formal.csv")
idmap = {r["date"]: int(r["id"]) for r in csv.DictReader(open(src, encoding="utf-8")) if r["segment"] == "S11"}
TAU = {"index n": list(range(n)), "day count d": [dt.date.fromisoformat(r["date"]).toordinal() for r in R],
       "id": [idmap[r["date"]] for r in R]}
z = [r["z"] for r in R]
GMAX = 1000
def best_support(ix, tau, n_anchor=80):
    """For anchors spread over the group, every partner b contributes ALL solutions A of
    A*(tau_b - tau_a) = z_b - z_a (mod N) (there are g = gcd(.,N) of them when solvable; partners with
    g > GMAX are skipped and counted separately).  The A with most votes gives support = votes + 1,
    exact for the counted partners."""
    best = (1, None, 0); skipped = 0
    step = max(1, len(ix) // n_anchor)
    for a in ix[::step]:
        cnt = collections.Counter()
        for b in ix:
            if b == a: continue
            d = (tau[b] - tau[a]) % N_D; e = (z[b] - z[a]) % N_D; g = math.gcd(d, N_D)
            if e % g: continue
            if g > GMAX: skipped += 1; continue
            M = N_D // g; A0 = (e // g) * pow(d // g, -1, M) % M if M > 1 else 0
            for k in range(g): cnt[A0 + k * M] += 1
        if cnt:
            A, k = cnt.most_common(1)[0]
            if k + 1 > best[0]: best = (k + 1, A, a)
    return best, skipped
print(f"records {path}: {n}")
for tn, tau in TAU.items():
    rows = []
    for fam in ctx:
        groups = collections.defaultdict(list)
        for t in range(n - 1): groups[ctx[fam][t]].append(t + 1)          # the target record of transition t
        for v, ix in groups.items():
            if len(ix) < 3: continue
            (sup, A, anc), usable = best_support(ix, tau)
            rows.append((sup - 2, fam, str(v), len(ix), usable))
    rows.sort(reverse=True)
    print(f"\n=== tau = {tau and tn}: groups tested {len(rows)} ; max excess support {rows[0][0]} ; groups with excess > 0: {sum(1 for r in rows if r[0] > 0)}")
    for r in rows[:6]: print(f"   excess {r[0]}  family {r[1]:8s} value {r[2][:16]:16s} records {r[3]:5d}  partners skipped (g>1000) {r[4]}")
