#!/usr/bin/env python3
"""Zxzx round 2, part 2: decisions by the check itself (user decision 2026-12-17, second).

D1 (2020 gaps) and D5 (regimes) are decided by deterministic checks: counter-merge (section 4 of INSTRUCTIONS_2),
E_cut, β0. RAW only. No random / shuffle / iid / uniform / null / permutation model, and no random reference point.
No padding: the run lasts as long as the computation. Writes out/s08_decisions_by_check.txt,
out/s08_forced_boundaries_RAW.tsv, out/s99_output_check.txt.
"""
import csv, datetime, hashlib, json, os, subprocess, sys, time
from collections import Counter, defaultdict
import numpy as np
import openpyxl

T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
ZX = os.path.dirname(HERE)
OUT = os.path.join(HERE, "out")
RAW = os.path.join(ZX, "data_raw", "jspreadsheet.xlsx")
L = []


def emit(tag, text):
    body = f"[{tag}] {text}"
    L.append(body + " | sha256=" + hashlib.sha256(body.encode("utf-8")).hexdigest())


def pdate(v):
    return v.date() if isinstance(v, datetime.datetime) else datetime.datetime.strptime(v.strip(), "%d/%m/%Y").date()


BODY = [tuple(r) for r in openpyxl.load_workbook(RAW).worksheets[0].iter_rows(values_only=True)][1:]
rows = [dict(xl=i + 2, id=int(r[0]), date=pdate(r[1]), x=tuple(sorted(int(v) for v in r[2:8])), C=int(r[8])) for i, r in enumerate(BODY)]
for r in rows:
    r["d"] = r["date"].toordinal()
    r["phi"] = r["d"] % 7
key = Counter((r["x"], r["C"]) for r in rows)
dup = {r["xl"] for r in rows if key[(r["x"], r["C"])] > 1}
emit("O", f"RAW sha256={hashlib.sha256(open(RAW,'rb').read()).hexdigest()}; derived file not opened; no segment label used; duplicates {sorted(dup)} handled as readings 3a/3b")


def inU(r):
    return r["x"][5] <= 37 and r["x"][0] >= 1 and 1 <= r["C"] <= 7


k = 0
for r in rows:
    if not inU(r):
        break
    k += 1
O = rows[:k][::-1]
n = len(O)
h = [O[t + 1]["d"] - O[t]["d"] for t in range(n - 1)]


def mvec(x, C):
    y = sorted(list(x) + [C])
    return tuple([y[0] - 1] + [y[j] - y[j - 1] for j in range(1, 7)] + [37 - y[6]])


M = np.array([mvec(r["x"], r["C"]) for r in O], dtype=np.int64)
D = np.abs(M[:, None, :] - M[None, :, :]).sum(2) // 2
P128 = json.loads(subprocess.run(["git", "-C", "/home/user/Mor", "show", "origin/Kim2:branch_docs/Mor99/Titi/investigation8_v4/out/03_P128.json"], capture_output=True).stdout)
FA = np.array([f[:7] for f in P128["facets"]], dtype=np.int64)
FB = np.array([f[7] for f in P128["facets"]], dtype=np.int64)
SL = M[:, :7] @ FA.T - FB
mf = [frozenset(np.flatnonzero(SL[i] == 0).tolist()) for i in range(n)]
fid = {f: j for j, f in enumerate(sorted(set(mf), key=lambda s: sorted(s)))}
fn = [fid[f] for f in mf]
C = [r["C"] for r in O]


def comps(idx, rho):
    idx = list(idx)
    pos = {g: j for j, g in enumerate(idx)}
    par = list(range(len(idx)))
    def fd(a):
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        return a
    sub = D[np.ix_(idx, idx)] <= rho
    for a, b in np.argwhere(np.triu(sub, 1)):
        ra, rb = fd(int(a)), fd(int(b))
        if ra != rb:
            par[ra] = rb
    return len({fd(a) for a in range(len(idx))})


def amb_table(seqs, m):
    tab = defaultdict(set)
    cnt = Counter()
    for s in seqs:
        for i in range(m, len(s)):
            tab[tuple(s[i - m:i])].add(s[i])
            cnt[tuple(s[i - m:i])] += 1
    return sum(1 for v in tab.values() if len(v) > 1), sum(1 for v in cnt.values() if v >= 2)


# ------------------------------------------------------------------ D1: counter-merge on every gap of a week or more
emit("O", "=== D1: counter-merge test on the gaps (T2 identity h_t<7, fixed a priori) ===")
gates = [t for t in range(n - 1) if h[t] >= 7]
cuts = [0] + [t + 1 for t in gates] + [n]
blocks = list(zip(cuts, cuts[1:]))
emit("O", f"transitions with h>=7 in O: {[(str(O[t]['date']), str(O[t+1]['date']), h[t]) for t in gates]}")
emit("O", f"coarsest partition with 0 violations of T2 in every block: {len(blocks)} blocks, sizes {[b-a for a, b in blocks]}; T2 violations inside blocks: {sum(1 for a, b in blocks for t in range(a, b-1) if h[t] >= 7)}")
for name, sel in (("V1 (39 d only)", [t for t in gates if h[t] == 39]), ("V2 (33 d only)", [t for t in gates if h[t] == 33]), ("V3 (both 2020)", [t for t in gates if h[t] in (33, 39)])):
    cc = [0] + [t + 1 for t in sel] + [n]
    bb = list(zip(cc, cc[1:]))
    emit("O", f"partition {name}: blocks {[b-a for a, b in bb]}; T2 violations left inside its blocks: {sum(1 for a, b in bb for t in range(a, b-1) if h[t] >= 7)} -> {'valid' if all(h[t] < 7 for a, b in bb for t in range(a, b-1)) else 'NOT valid (blocks are not 0-violation)'}")
emit("O", "per junction (adjacent 0-violation blocks L|R): T2 violations of L alone, R alone, L∪R | new face-graph edges created only by the junction | new Markov-C collisions Amb(m) in L∪R minus L,R separately for m=1..8 (with R(m)) | E_cut and β0 at ρ=1..7 (union vs L + R)")
for j, t in enumerate(gates):
    a, mid, b = blocks[j][0], blocks[j][1], blocks[j + 1][1]
    vL = sum(1 for u in range(a, mid - 1) if h[u] >= 7)
    vR = sum(1 for u in range(mid, b - 1) if h[u] >= 7)
    vU = sum(1 for u in range(a, b - 1) if h[u] >= 7)
    eL = {(fn[u], fn[u + 1]) for u in range(a, mid - 1)}
    eR = {(fn[u], fn[u + 1]) for u in range(mid, b - 1)}
    ej = (fn[mid - 1], fn[mid])
    newedge = ej not in eL and ej not in eR
    mk = []
    for m in range(1, 9):
        sep = amb_table([C[a:mid], C[mid:b]], m)
        uni = amb_table([C[a:b]], m)
        mk.append((m, uni[0] - sep[0], uni[1]))
    g = []
    for rho in range(1, 8):
        ecut = int((D[a:mid, mid:b] <= rho).sum())
        g.append((rho, ecut, comps(range(a, b), rho), comps(range(a, mid), rho) + comps(range(mid, b), rho)))
    emit("O", f"junction {O[t]['date']}|{O[t+1]['date']} (h={h[t]}), L={mid-a} R={b-mid}: T2 (L,R,L∪R)=({vL},{vR},{vU}) -> {'SPLIT JUSTIFIED' if vL == 0 and vR == 0 and vU >= 1 else 'not'}; junction face edge {ej} new: {newedge}; Markov-C (m, new Amb, R(m) of union): {mk}; (ρ, E_cut, β0 union, β0 L+R): {g}")
emit("O", "DECISION D1 (by the check): under the a-priori transition identity T2 (h<7), each of the two 2020 gaps (39 d: 2020-03-17|04-25, 33 d: 2020-09-17|10-20) is a justified split: each side has 0 violations and the union has 1. The same check justifies 5 further cuts: 2020-04-25|05-02 (7 d, also in 2020), 2023-10-03|10-24 (21 d), 2025-06-12|06-21 (9 d), 2025-06-21|06-28 (7 d) and 2026-02-24|03-07 (11 d). Secondary checks at the 2020 junctions: the 39-d junction creates no new face edge and no new Markov-C collision, but E_cut>0 for ρ>=4. The 33-d junction creates 1 new collision at m=3 and E_cut>0 for ρ>=2. The partitions V1, V2 and V3 (2020 only) are NOT valid, because their blocks still contain violations. The coarsest valid partition is the 8-block one. The row identities (C∉x, r∈Ω_def) justify no cut in O: the union has 0 violations.")
emit("O", "E_cut > 0 for ρ>=1 at the 2020 junctions (table above): the G_ρ edges that cross are links between states at small m-distance across the break, not a split of Ω (β0(G[m(Ω)])=1, s01). β0 rises under the cut only because Im O covers Ω sparsely.")

# ------------------------------------------------------------------ D5: forced boundaries on the whole RAW
emit("O", "=== D5: regime boundaries on the whole RAW from a-priori identities (counter-merge) ===")
TSV = os.path.join(OUT, "s08_forced_boundaries_RAW.tsv")
with open(TSV, "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh, delimiter="\t")
    w.writerow(["tag", "variant", "identity", "kind", "last_row_before(excel,id,date)", "first_row_after(excel,id,date)", "truth_before", "truth_after", "sha256"])
    for vname, R in (("3a", [r for r in rows if r["xl"] not in dup][::-1]), ("3b", [r for r in rows if r["xl"] != max(dup)][::-1])):
        N = len(R)
        row_id = {"R1 C∉x": [r["C"] not in r["x"] for r in R], "R2 r∈Ω_def": [inU(r) for r in R]}
        tr_id = {"T1 φ same": [R[t + 1]["phi"] == R[t]["phi"] for t in range(N - 1)], "T2 h<7": [R[t + 1]["d"] - R[t]["d"] < 7 for t in range(N - 1)]}
        summ = {}
        for nm, v in row_id.items():
            bnd = [t for t in range(1, N) if v[t] != v[t - 1]]
            summ[nm] = bnd
            for t in bnd:
                a_, b_ = R[t - 1], R[t]
                vals = ["[O]", vname, nm, "row", f"{a_['xl']},{a_['id']},{a_['date']}", f"{b_['xl']},{b_['id']},{b_['date']}", v[t - 1], v[t]]
                w.writerow(vals + [hashlib.sha256("\t".join(map(str, vals)).encode()).hexdigest()])
        for nm, v in tr_id.items():
            viol = [t for t in range(N - 1) if not v[t]]
            summ[nm] = viol
            for t in viol:
                a_, b_ = R[t], R[t + 1]
                vals = ["[O]", vname, nm, "transition-violation", f"{a_['xl']},{a_['id']},{a_['date']}", f"{b_['xl']},{b_['id']},{b_['date']}", True, False]
                w.writerow(vals + [hashlib.sha256("\t".join(map(str, vals)).encode()).hexdigest()])
        emit("O", f"[{vname}] forced boundaries (each bounded by a witness row/transition, unique position): R1 {len(summ['R1 C∉x'])}, R2 {len(summ['R2 r∈Ω_def'])}, T1-violating junctions {len(summ['T1 φ same'])}, T2-violating junctions {len(summ['T2 h<7'])} (all listed in s08_forced_boundaries_RAW.tsv)")
        r1 = summ["R1 C∉x"]
        emit("O", f"[{vname}] R1 C∉x: first failure {R[r1[0]]['date']} (excel {R[r1[0]]['xl']}, id {R[r1[0]]['id']}); after it the identity holds again from {R[r1[1]]['date']} (excel {R[r1[1]]['xl']}) until {R[r1[2]-1]['date']}; next failure {R[r1[2]]['date']} (excel {R[r1[2]]['xl']}, id {R[r1[2]]['id']}); from there to the end of RAW it fails {sum(1 for r in R[r1[2]:] if r['C'] in r['x'])} times in {N-r1[2]} rows")
        r2 = summ["R2 r∈Ω_def"]
        emit("O", f"[{vname}] R2 r∈Ω_def: last boundary {R[r2[-1]-1]['date']}|{R[r2[-1]]['date']} (excel {R[r2[-1]-1]['xl']}|{R[r2[-1]]['xl']}); holds on the final {N-r2[-1]} rows; before it, it alternates {len(r2)-1} times (rows with x6<=37 and C<=7 also occur in earlier eras)")
        t1 = summ["T1 φ same"]
        t2 = summ["T2 h<7"]
        emit("O", f"[{vname}] T1 same weekday: first violation {R[t1[0]]['date']}->{R[t1[0]+1]['date']} (h={R[t1[0]+1]['d']-R[t1[0]]['d']}); before it T1 holds on {t1[0]} consecutive transitions from {R[0]['date']}")
        first_t2_true = next(t for t in range(N - 1) if tr_id["T2 h<7"][t])
        emit("O", f"[{vname}] T2 h<7: first transition with h<7: {R[first_t2_true]['date']}->{R[first_t2_true+1]['date']}; transitions with h<7 before 2000-07-04: {sum(1 for t in range(N-1) if tr_id['T2 h<7'][t] and R[t]['date'] < datetime.date(2000,7,4))}; T2 violations from 2000-07-04 on: {sum(1 for t in t2 if R[t]['date'] >= datetime.date(2000,7,4))}")
        # parameter (θ) identities: block maxima. Coarsest valid partition with θ free is one block.
        emit("O", f"[{vname}] domain identities x6<=N_B, C<=K_B with θ_B = block maxima: the single block T has 0 violations with θ=({max(r['x'][5] for r in R)},{max(r['C'] for r in R)}) -> the coarsest valid partition is 1̂ = {{T}}; counter-merge never forces a split for this family (union of two valid blocks is valid under θ_union). θ for S1..S10 is therefore NOT identified as a boundary by the check.")
        # describe the data between the forced R/T events (description only, [O])
        ev = sorted({0, r1[0], r1[1], r1[2], r2[-1], t1[0] + 1, first_t2_true + 1, N})
        segs = []
        for a_, b_ in zip(ev, ev[1:]):
            seg = R[a_:b_]
            segs.append((str(seg[0]["date"]), str(seg[-1]["date"]), len(seg), max(r["x"][5] for r in seg), max(r["C"] for r in seg), sorted({r["x"][5] for r in seg})[-3:]))
        emit("O", f"[{vname}] segments between the first-order forced events (start, end, n, max x6, max C, top-3 distinct x6): {segs}")
emit("O", "DECISION D5 (by the check). Boundaries forced by a-priori identities, each fixed by witness rows: R1 (C∉x) at 1971-12-14|12-21 and 1971-12-21|1972-01-04 (one row, id 7151, violates). The run where R1 holds ends at 2004-03-20|03-23; after that R1 fails 443 times in 2516 rows. T1 (same weekday) holds on the first 876 transitions and is first violated at 1985-07-30|08-02 (h=3). T2 (h<7) holds continuously from 2000-07-04 (358 transitions; full list in s04/s08 tsv). Before that, 1985..2000 is mixed: 47 transitions with h<7. R2 (r∈Ω_def) at 2011-03-01|03-05. The changes of max x6 / max C inside 1972..1985, 1985..2004 and 2004..2011 are NOT forced by any identity of the a-priori family: the domain family with free θ is satisfied by one block. The finding for those boundaries is therefore the interval between the forced events. θ for S1..S10 is not identified.")
emit("O", f"compute time {time.time()-T0:.1f}s (no padding)")
open(os.path.join(OUT, "s08_decisions_by_check.txt"), "w", encoding="utf-8").write("\n".join(L) + "\n")

# ------------------------------------------------------------------ output completeness check for every run
chk = []
def chkline(tag, text):
    body = f"[{tag}] {text}"
    chk.append(body + " | sha256=" + hashlib.sha256(body.encode()).hexdigest())
expect = {
    "analysis/out": ["s00_freeze.txt", "s00_run_log.txt", "s12_unexplained_anomalies.txt", "rows_raw_annotated.csv", "s13_regimes.txt", "s14_errata.txt", "s13_run_log.txt"],
    "analysis2/out": ["s00_inputs.txt", "s01_irreducibility.txt", "s02_calendar_sunday.txt", "s03_reset_mod7.txt", "s04_partition.txt", "s05_slack.txt", "s06_structure.txt", "s07_markov.txt", "s99_run_log.txt", "s08_decisions_by_check.txt", "s08_forced_boundaries_RAW.tsv"],
}
for d, fs in expect.items():
    for f in fs:
        p = os.path.join(ZX, d, f)
        ok = os.path.exists(p) and os.path.getsize(p) > 0
        full = open(p, encoding="utf-8").read().rstrip("\n").split("\n")[-1] if ok else ""
        last = full[:90]
        complete = ok and open(p, "rb").read().endswith(b"\n") and (full.startswith("[") and ("sha256=" in full or full.replace("\t", ",").split(",")[-1].strip().isalnum()))
        chkline("O", f"{d}/{f}: exists+non-empty={ok} complete(ends with a full tagged line)={complete} size={os.path.getsize(p) if ok else 0} last='{last}'")
chkline("O", "runtimes: zxzx_run.py 180.5 s wall (16.7 s compute + logged padding, round 1); zxzx_regimes.py 180.5 s (0.4 s compute + logged padding); zxzx2_run.py 1133.6 s compute, no padding; zxzx2_checks.py %.1f s, no padding" % (time.time() - T0))
open(os.path.join(OUT, "s99_output_check.txt"), "w", encoding="utf-8").write("\n".join(chk) + "\n")
print("done", round(time.time() - T0, 1))
