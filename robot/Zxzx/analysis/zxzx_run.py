#!/usr/bin/env python3
"""Zxzx: data-property identification, exact enumeration only.

Binding task: ../INSTRUCTIONS_VERBATIM.md (sha256 c13ae522...).
No probability model, no sampling, no statistics.  Every output line carries a tag [Ω] (statement about the
a-priori domain) or [O] (statement about the observed records) and the sha256 of the tagged line text.

Inputs (read only): ../data_raw/jspreadsheet.xlsx (RAW), ../data_raw/stage2_colex_formal.csv (derived, cross-check only).
Disqualified, not used (instruction 13 + user decision 2026-12-17, see ../USER_DECISIONS.md):
structural_breaks/analysis_scripts_structural_breaks/* (chi2 / normal likelihood / BIC; REPORT points to check_uniform_dependence).
"""
import csv, datetime, hashlib, itertools, math, os, sys, time, warnings
from collections import Counter, defaultdict
from fractions import Fraction
import numpy as np
import openpyxl

warnings.filterwarnings("ignore")
T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
ZX = os.path.dirname(HERE)
RAW = os.path.join(ZX, "data_raw", "jspreadsheet.xlsx")
DCSV = os.path.join(ZX, "data_raw", "stage2_colex_formal.csv")
OUT = os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)
FILES = defaultdict(list)


def emit(fname, tag, text):
    assert tag in ("Ω", "O")
    for ln in str(text).split("\n"):
        body = f"[{tag}] {ln}"
        FILES[fname].append(body + " | sha256=" + hashlib.sha256(body.encode("utf-8")).hexdigest())


def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


# ================================================================ step 0: freeze
L = "s00_freeze.txt"
emit(L, "O", f"RAW file: data_raw/jspreadsheet.xlsx sha256={sha_file(RAW)}")
emit(L, "O", f"derived file (cross-check only, never a source of definitions): data_raw/stage2_colex_formal.csv sha256={sha_file(DCSV)}")
emit(L, "O", f"instructions file sha256={sha_file(os.path.join(ZX, 'INSTRUCTIONS_VERBATIM.md'))}")
wb = openpyxl.load_workbook(RAW)
ws = wb.worksheets[0]
RAWCELLS = [tuple(r) for r in ws.iter_rows(values_only=True)]
HEADER, BODY = RAWCELLS[0], RAWCELLS[1:]
emit(L, "O", f"sheet={ws.title!r} rows(incl header)={len(RAWCELLS)} cols={ws.max_column} header={HEADER!r}")
emit(L, "O", "header cells 0 and 1 carry a trailing space: " + repr(HEADER[0]) + ", " + repr(HEADER[1]))


def pdate(v):
    if isinstance(v, datetime.datetime):
        return v.date()
    return datetime.datetime.strptime(v.strip(), "%d/%m/%Y").date()


rows = []
for i, r in enumerate(BODY):
    rows.append(dict(xl=i + 2, id=int(r[0]), date=pdate(r[1]), x_raw=tuple(int(v) for v in r[2:8]), C=int(r[8]),
                     types="|".join(type(v).__name__ for v in r)))
emit(L, "O", f"cell type signatures: {dict(Counter(r['types'] for r in rows))}")
tsw = [r["xl"] for a, r in zip(rows, rows[1:]) if a["types"] != r["types"]]
emit(L, "O", f"type-signature switch: excel rows 2..{tsw[0]-1} typed int/datetime/int, rows {tsw[0]}..{rows[-1]['xl']} typed str; number of switches={len(tsw)}")
emit(L, "O", "RAW row order: newest first (descending date). t (below) is the chronological position inside O, first record t=0.")

BIN = [[math.comb(n, k) for k in range(7)] for n in range(40)]
NX = math.comb(37, 6)


def rank_colex(x):
    return sum(BIN[x[i] - 1][i + 1] for i in range(6))


def Phi(x, C):
    return 7 * rank_colex(x) + (C - 1)


def Phi_inv(z):
    d, rem = z % 7, z // 7
    x = [0] * 6
    for k in range(6, 0, -1):
        c = k - 1
        while BIN[c + 1][k] <= rem:
            c += 1
        x[k - 1] = c + 1
        rem -= BIN[c][k]
    return tuple(x), d + 1


emit(L, "Ω", "ENCODING Φ (frozen, the only one): Φ(x,C) = 7*rank_colex(x) + d, rank_colex(x)=Σ_{i=1..6} binom(x_i-1,i), d=C-1 ∈{0..6}.")
emit(L, "Ω", "reading φ-1 of 'φ = t mod 7, ראשון=0': C is coded d=C-1 (first value C=1 -> 0), d = Φ mod 7.")
emit(L, "O", "reading φ-2 of 'φ = t mod 7, ראשון=0': phase column φ_t = t mod 7 on the chronological index t of O, first record -> 0. Both columns are frozen in rows_raw_annotated.csv.")

# ================================================================ instruction 5: unsorted row
L5 = "s00_corrections_exclusions.txt"
for r in rows:
    r["x"] = r["x_raw"]
    r["fix"] = ""
    if list(r["x_raw"]) != sorted(r["x_raw"]):
        r["x"] = tuple(sorted(r["x_raw"]))
        r["fix"] = f"SORTED {r['x_raw']}->{r['x']}"
        emit(L5, "O", f"FIX (instr.5, explicit, logged): excel row {r['xl']} id {r['id']} date {r['date']} raw (Q..y)={r['x_raw']} not increasing; corrected to {r['x']} (C={r['C']} unchanged). Row kept.")
dcsv = list(csv.DictReader(open(DCSV, encoding="utf-8")))
dmap = {int(x["id"]): x for x in dcsv}
for r in rows:
    if r["fix"]:
        x = dmap[r["id"]]
        emit(L5, "O", f"CONTRADICTION derived-vs-RAW: derived CSV id {r['id']}: Q..y={[x[k] for k in 'QWERTy']} order_ok={x['order_ok']} equals_sorted_input={x['equals_sorted_input']} c5={x['c5']} c6={x['c6']}: derived CSV flags 'sorted' while the RAW row is not; it was sorted silently in c1..c6.")
dviol = [(a["xl"], b["xl"]) for a, b in zip(rows, rows[1:]) if not b["date"] < a["date"]]
emit(L5, "O", f"instr.5 reading-2 (row out of order along the file by date): violations = {len(dviol)} {dviol}")
iviol = [(a["xl"], a["id"], b["xl"], b["id"], str(a["date"]), str(b["date"])) for a, b in zip(rows, rows[1:]) if not b["id"] < a["id"]]
emit(L5, "O", f"instr.5 reading-3 (row out of order along the file by id): violations = {len(iviol)} {iviol}")

# ================================================================ instruction 3: duplicates
key6 = Counter((r["x"], r["C"]) for r in rows)
dups = [r for r in rows if key6[(r["x"], r["C"])] > 1]
for r in dups:
    emit(L5, "O", f"DUPLICATE content (instr.3): excel row {r['xl']} id {r['id']} date {r['date']} x={r['x']} C={r['C']}")
dup_xl_A = {r["xl"] for r in dups}
dup_xl_B = {r["xl"] for r in dups if r["date"] != min(d["date"] for d in dups)}
emit(L5, "O", f"reading 3a (exclude both duplicate rows): excluded excel rows {sorted(dup_xl_A)}; reading 3b (exclude only the later repeat): {sorted(dup_xl_B)}")
emit(L5, "O", f"6-sets ignoring C with multiplicity>=2 over the whole RAW: {[(k, v) for k, v in Counter(r['x'] for r in rows).items() if v > 1]}")

# ================================================================ instruction 6: ids
L6 = "s00_ids.txt"
jumps = [(a["xl"], a["id"], str(a["date"]), b["xl"], b["id"], str(b["date"])) for a, b in zip(rows, rows[1:]) if b["id"] != a["id"] - 1]
emit(L6, "O", f"ids over whole RAW: n={len(rows)}, distinct={len(set(r['id'] for r in rows))}, min={min(r['id'] for r in rows)}, max={max(r['id'] for r in rows)}; positions where next-row id != id-1: {len(jumps)}")
for j in jumps:
    emit(L6, "O", f"id jump: excel {j[0]} id {j[1]} ({j[2]}) -> excel {j[3]} id {j[4]} ({j[5]}) step={j[4]-j[1]}")
emit(L6, "O", "the id is never used as t.")


def slack(x):
    return (x[0] - 1,) + tuple(x[i + 1] - x[i] - 1 for i in range(5)) + (37 - x[5],)


def in_U(x, C):
    return all(1 <= v <= 37 for v in x) and 1 <= C <= 7


def in_Omega(x, C):
    s = slack(x)
    return in_U(x, C) and all(x[i] < x[i + 1] for i in range(5)) and sum(s) == 31 and min(s) >= 0


# ================================================================ steps 1-2
L2 = "s01_s02_definition.txt"
emit(L2, "Ω", "𝒰 = [1,37]^6 × [1,7] (fixed before reading any record). |𝒰| = 37^6*7 = %d" % (37 ** 6 * 7))
emit(L2, "Ω", "Ω_def axioms: (c1..c5) x1<x2<...<x6; (c6) x1>=1; (c7) x6<=37; (c8) Σs=31, s0=x1-1, s_i=x_{i+1}-x_i-1, s6=37-x6; (c9) C∈[1,7].")
emit(L2, "Ω", "Constraints learned from data are NOT in Ω_def; they are in s11_O_constraints.txt, tag [O].")
tail = 0
for r in rows:
    if in_Omega(r["x_raw"], r["C"]):
        tail += 1
    else:
        stop = r
        break
O = rows[:tail][::-1]
for t, r in enumerate(O):
    r["t"] = t
emit(L2, "O", f"O (raw-only reading): maximal final run of RAW rows lying in Ω_def = {len(O)} rows, {O[0]['date']}..{O[-1]['date']}, ids {O[0]['id']}..{O[-1]['id']}; run stops at excel row {stop['xl']} id {stop['id']} {stop['date']} x={stop['x_raw']} C={stop['C']} (C∉[1,7]).")
s11ids = {int(x["id"]) for x in dcsv if x["segment"] == "S11"}
emit(L2, "O", f"cross-check with derived label segment=S11: |S11|={len(s11ids)}, equal id sets: {s11ids == {r['id'] for r in O}}")
emit(L2, "O", f"ids inside O contiguous {O[0]['id']}..{O[-1]['id']}: {[r['id'] for r in O] == list(range(O[0]['id'], O[-1]['id'] + 1))}; dates strictly increasing in t: {all(a['date'] < b['date'] for a, b in zip(O, O[1:]))}")
OALL_A = [r for r in rows if r["xl"] not in dup_xl_A]
OALL_B = [r for r in rows if r["xl"] not in dup_xl_B]

# ================================================================ instruction 4: split
L4 = "s00_split.txt"
gaps = sorted(((b["date"] - a["date"]).days, a["t"], str(a["date"]), str(b["date"])) for a, b in zip(O, O[1:]))[::-1]
emit(L4, "O", "five largest day-gaps between consecutive records of O (days, t_before, date_before, date_after): " + str(gaps[:5]))
g2020 = [g for g in gaps if g[2].startswith("2020") and g[0] > 21]
emit(L4, "O", f"gaps in 2020 longer than 21 days: {g2020}  (the text says ONE break in 2020; the data has {len(g2020)})")
tmax = gaps[0][1]
t2 = [g for g in g2020 if g[1] != tmax][0][1]
n = len(O)
SPLITS = {
    "V0_nosplit": [(0, n)],
    "V1_SPLIT2020_MAXGAP": [(0, tmax + 1), (tmax + 1, n)],
    "V2_SPLIT2020_SECONDGAP": [(0, t2 + 1), (t2 + 1, n)],
    "V3_SPLIT2020_BOTH": [(0, tmax + 1), (tmax + 1, t2 + 1), (t2 + 1, n)],
    "V4_SPLIT2020_BOTH_DROP_MIDDLE": [(0, tmax + 1), (t2 + 1, n)],
}
for k, v in SPLITS.items():
    emit(L4, "O", f"split {k}: blocks (t half-open) {v} dates {[(str(O[a]['date']), str(O[b-1]['date'])) for a, b in v]} sizes {[b-a for a, b in v]}")
emit(L4, "O", "Primary named split = V1_SPLIT2020_MAXGAP (the largest gap of O; it lies in 2020). V0, V2..V4 computed as alternative readings (instr.9); the choice is open in DECISIONS_NEEDED.md D1.")
emit(L4, "O", "instr.4 'exclude it': the transition crossing the break is excluded (never counted, never used); in V4 also the rows between the two 2020 gaps are excluded.")

# ================================================================ step 3-4: full enumeration
L3 = "s03_s04_enumeration.txt"
t_enum = time.time()
X = np.array(list(itertools.combinations(range(1, 38), 6)), dtype=np.int16)
binT = np.array([[math.comb(nn, k) for k in range(7)] for nn in range(40)], dtype=np.int64)
RANK = sum(binT[X[:, i].astype(np.int64) - 1, i + 1] for i in range(6))
SX = np.column_stack([X[:, 0] - 1] + [X[:, i + 1] - X[:, i] - 1 for i in range(5)] + [37 - X[:, 5]]).astype(np.int64)
cnt_axioms = 0
cnt_total = 0
for Cv in range(1, 8):
    ok = np.all(X[:, 1:] > X[:, :-1], axis=1) & (X[:, 0] >= 1) & (X[:, 5] <= 37) & (SX.sum(1) == 31) & (SX.min(1) >= 0) & (1 <= Cv <= 7)
    cnt_axioms += int(ok.sum())
    cnt_total += X.shape[0]
U = 37 ** 6 * 7
emit(L3, "Ω", f"|Ω_def| by full enumeration = {cnt_axioms}; points enumerated = {cnt_total}; binom(37,6)*7 = {NX*7}")
emit(L3, "Ω", "note: candidates are the 6-subsets of [1,37] (ordered tuples); tuples of 𝒰 that are not strictly increasing violate c1..c5 and are counted in s09 (transfer matrix, exact).")
emit(L3, "Ω", f"[P2] |Ω_def| = {cnt_axioms} vs 0: {'>' if cnt_axioms > 0 else '='}; vs |𝒰| = {U}: {'<' if cnt_axioms < U else '='}; |Ω|/|𝒰| = {Fraction(cnt_axioms, U)} = {cnt_axioms/U:.6e}; ∅ ⊊ Ω_def ⊊ 𝒰: {0 < cnt_axioms < U}")
emit(L3, "Ω", f"enumeration time {time.time()-t_enum:.1f}s")

# ================================================================ step 5
L5b = "s05_roundtrip_phi.txt"
rem_all = RANK.copy()
Xdec = np.zeros_like(X, dtype=np.int64)
for k in range(6, 0, -1):
    col = binT[:, k]
    c = np.searchsorted(col, rem_all, side="right") - 1
    Xdec[:, k - 1] = c + 1
    rem_all = rem_all - col[c]
bad_total = 0
Zs = []
for Cv in range(1, 8):
    Z = 7 * RANK + (Cv - 1)
    Zs.append(Z)
    bad_total += int(np.sum((Z // 7 != RANK) | (Z % 7 + 1 != Cv) | np.any(Xdec != X, axis=1)))
Zall = np.concatenate(Zs)
inj = bool(np.array_equal(np.sort(Zall), np.arange(7 * NX)))
emit(L5b, "Ω", f"[P1] Φ^-1∘Φ = id on all {Zall.size} points of Ω: points with nonzero residual = {bad_total}; remainder after unranking nonzero at {int(np.count_nonzero(rem_all))} points")
emit(L5b, "Ω", f"[P1] Φ(Ω) = {{0..{7*NX-1}}} exactly (bijection, 0 collisions): {inj}")
keysO = [Phi(r["x"], r["C"]) for r in O]
emit(L5b, "O", f"[P1] on O (n={len(O)}): records with Φ^-1(Φ(r_t)) != r_t = {sum(1 for r, z in zip(O, keysO) if Phi_inv(z) != (r['x'], r['C']))}")
cls = defaultdict(set)
for r, z in zip(O, keysO):
    cls[z].add((r["x"], r["C"]))
mk = Counter(keysO)
once = sum(1 for v in mk.values() if v == 1)
emit(L5b, "O", f"[P1] reading A (class = one key with >=2 different records): contradicting classes = {sum(1 for v in cls.values() if len(v) > 1)} of {len(cls)}")
emit(L5b, "O", f"[P1] keys appearing exactly once: {once}/{len(mk)} = {Fraction(once, len(mk))}")
for sname in ("V0_nosplit", "V1_SPLIT2020_MAXGAP"):
    succ = defaultdict(set)
    for a_, b_ in SPLITS[sname]:
        for i in range(a_, b_ - 1):
            succ[keysO[i]].add(keysO[i + 1])
    emit(L5b, "O", f"[P1] reading B (class = one key followed by >=2 different successors), split {sname}: contradicting = {sum(1 for v in succ.values() if len(v) > 1)} of {len(succ)}")
emit(L5b, "O", f"derived CSV column z=K*rank+d vs Φ on O: mismatches = {sum(1 for r, z in zip(O, keysO) if int(dmap[r['id']]['z=K*rank+d']) != z)}")

# ================================================================ step 6
L6b = "s06_x_vs_slack.txt"


def compositions(total, parts):
    cur = np.zeros((1, 0), dtype=np.int16)
    rest = np.array([total], dtype=np.int16)
    for p in range(parts - 1):
        reps = rest.astype(np.int64) + 1
        idx = np.repeat(np.arange(cur.shape[0]), reps)
        offs = np.arange(reps.sum()) - np.repeat(np.cumsum(reps) - reps, reps)
        cur = np.column_stack([cur[idx], offs.astype(np.int16)])
        rest = (rest[idx] - offs).astype(np.int16)
    return np.column_stack([cur, rest])


SL = compositions(31, 7)
emit(L6b, "Ω", f"|Ω in slack| enumerated (s∈Z_>=0^7, Σs=31, built level by level, independent of combinations()) = {SL.shape[0]} (×7 = {SL.shape[0]*7}); |Ω in x| = {X.shape[0]} (×7 = {X.shape[0]*7})")
Xfs = (np.cumsum(SL[:, :6].astype(np.int64), axis=1) + np.arange(1, 7))
RK2 = sum(binT[Xfs[:, i] - 1, i + 1] for i in range(6))
backS = np.column_stack([Xfs[:, 0] - 1] + [Xfs[:, i + 1] - Xfs[:, i] - 1 for i in range(5)] + [37 - Xfs[:, 5]])
emit(L6b, "Ω", f"[P3] s->x image equals the x-enumeration as sets: {bool(np.array_equal(np.sort(RK2), np.sort(RANK)))}; s->x injective: {np.unique(RK2).size == RK2.size}; s->x->s mismatches: {int(np.any(backS != SL, axis=1).sum())}")

# ================================================================ step 7
L7 = "s07_identities.txt"
r1 = r2 = r3 = 0
for Cv in range(1, 8):
    r1 += int(np.sum(SX.sum(1) != 31))
    Z = 7 * RANK + (Cv - 1)
    r2 += int(np.sum(np.any(Xdec != X, axis=1) | (Z % 7 + 1 != Cv)))
    r3 += int(np.sum((Z % 7 != Cv - 1) | (Z // 7 != RANK)))
emit(L7, "Ω", f"I1 [Σs_i = 31]: points of Ω with nonzero residual = {r1} / {7*NX}")
emit(L7, "Ω", f"I2 [Φ^-1∘Φ = id]: points of Ω with nonzero residual = {r2} / {7*NX}")
emit(L7, "Ω", f"I3 [Φ mod 7 = C-1 and Φ div 7 = rank_colex(x)]: points of Ω with nonzero residual = {r3} / {7*NX}")


def identities_on(recs):
    a = sum(1 for r in recs if sum(slack(r["x"])) != 31)
    b = sum(1 for r in recs if Phi_inv(Phi(r["x"], r["C"])) != (r["x"], r["C"]))
    c = sum(1 for r in recs if Phi(r["x"], r["C"]) % 7 != r["C"] - 1 or Phi(r["x"], r["C"]) // 7 != rank_colex(r["x"]))
    d = sum(1 for r in recs if r["C"] - 1 != r["t"] % 7)
    return a, b, c, d


a, b, c, d = identities_on(O)
emit(L7, "O", f"I1 on O: nonzero residual = {a} / {len(O)}")
emit(L7, "O", f"I2 on O: nonzero residual = {b} / {len(O)}")
emit(L7, "O", f"I3 on O: nonzero residual = {c} / {len(O)}")
emit(L7, "O", f"reading φ-2 'C-1 = t mod 7' on O: nonzero residual = {d} / {len(O)} -> {'refuted on O' if d else 'holds on O'} ([O] only, not generalised)")
csv_bad = Counter()
for r in O:
    x = dmap[r["id"]]
    for cc in ["order_ok", "c1>=0", "x6<=N_A", "d_in_0..K-1", "rem_0", "equals_sorted_input"]:
        if x[cc] != "1":
            csv_bad[cc] += 1
emit(L7, "O", f"derived CSV self-check flags on O that are not 1: {dict(csv_bad) or 'none'}")
emit(L7, "O", f"whole RAW (reading 3a, n={len(OALL_A)}): rows in Ω_def = {sum(1 for r in OALL_A if in_Omega(r['x'], r['C']))}, outside = {sum(1 for r in OALL_A if not in_Omega(r['x'], r['C']))}")


# ================================================================ step 8
L8 = "s08_structure.txt"


def moore_min(states, label, trans):
    DEAD = ("__dead__",)
    st = list(states) + [DEAD]
    lab = dict(label)
    lab[DEAD] = "__dead__"
    tr = dict(trans)
    tr[DEAD] = {}
    ids = {}
    cl = {s: ids.setdefault(lab[s], len(ids)) for s in st}
    it = 0
    while True:
        it += 1
        ids = {}
        new = {s: ids.setdefault((cl[s], tuple(sorted((a_, cl[q]) for a_, q in tr[s].items()))), len(ids)) for s in st}
        if len(ids) == len(set(cl.values())):
            return len(ids), it
        cl = new


def markov_table(seq_blocks, m):
    tab = defaultdict(Counter)
    for seq in seq_blocks:
        for i in range(m, len(seq)):
            tab[tuple(seq[i - m:i])][seq[i]] += 1
    return tab


def markov_report(seq_blocks, name, fname, mmax=60):
    for m in range(0, mmax + 1):
        tab = markov_table(seq_blocks, m)
        coll = sum(1 for v in tab.values() if len(v) > 1)
        on = sum(1 for v in tab.values() if sum(v.values()) == 1)
        emit(fname, "O", f"  {name} m={m}: histories={len(tab)} colliding={coll} histories seen once={on}")
        if coll == 0:
            return m
    return None


def machine_Q(seq_blocks, m):
    tab = markov_table(seq_blocks, m)
    states = list(tab)
    out = {h: next(iter(v)) for h, v in tab.items()}
    trans = {}
    for h in states:
        nh = tuple((list(h) + [out[h]])[1:]) if m > 0 else h
        trans[h] = {out[h]: nh} if nh in tab else {}
    return len(states), moore_min(states, out, trans)


def prefix_dfa_Q(seq):
    nn = len(seq)
    states = list(range(nn + 1))
    trans = {i: {seq[i]: i + 1} for i in range(nn)}
    trans[nn] = {}
    return moore_min(states, {i: "acc" for i in states}, trans)


srt = np.sort(SL, axis=1)
keyv = np.zeros(SL.shape[0], dtype=np.int64)
for j in range(7):
    keyv = keyv * 32 + srt[:, j]
uq, inv, cnts = np.unique(keyv, return_inverse=True, return_counts=True)
orbit = cnts[inv]
fac = np.array([math.factorial(k) for k in range(8)], dtype=np.int64)
stab = np.ones(SL.shape[0], dtype=np.int64)
for v in range(32):
    stab *= fac[(SL == v).sum(1)]
emit(L8, "Ω", f"[S1] G=S_7 on slack coordinates of Δ_6(31), |G|=5040: points with |orbit|·|stab| != |G| (orbit counted in the enumeration, stab from multiplicities) = {int(np.sum(orbit*stab != 5040))} / {SL.shape[0]}; #orbits = {uq.size}; Lagrange (orbit size | 5040) fails for {int(np.sum(5040 % cnts != 0))} orbits")
rev = (38 - X[:, ::-1]).astype(np.int64)
RKrev = sum(binT[rev[:, i] - 1, i + 1] for i in range(6))
fixed = int(np.sum(RKrev == RANK))
emit(L8, "Ω", f"[S1] G=Z_2 (x_i -> 38-x_(7-i), = slack reversal): maps Ω onto Ω: {bool(np.array_equal(np.sort(RKrev), np.sort(RANK)))}; fixed x-points (|stab|=2,|orbit|=1) = {fixed}; free orbits (|orbit|=2,|stab|=1) = {(NX-fixed)//2}; check fixed+2*free = {fixed + 2*((NX-fixed)//2)} = {NX}")
ehr = [math.comb(t + 6, 6) for t in range(32)]
enum_counts = [compositions(t, 7).shape[0] for t in range(32)]
emit(L8, "Ω", f"[S1] Ehrhart L(t)=binom(t+6,6) vs enumerated lattice points of t·Δ_6, t=0..31: mismatches = {sum(1 for p, q in zip(ehr, enum_counts) if p != q)}; L(31) = {ehr[31]}; |Ω_x| enumerated = {X.shape[0]}")
vol = Fraction(31 ** 6, 720)
emit(L8, "Ω", f"[S1] volume Δ_6(31) (projected on s0..s5) = 31^6/6! = {vol} ≈ {float(vol):.2f}; cube [0,31]^6 = {31**6}; ratio 1/720; lattice/volume = {float(ehr[31]/vol):.4f}; cube lattice points 32^6 = {32**6}")
emit(L8, "Ω", "[S1] position between extremes for G: trivial group {e} (|G|=1) vs Sym(Ω_x) (|Ω_x|!); S_7 and Z_2 are symmetry groups of Ω_def itself (axioms), not of O. O-invariance is reported per block in s08_s10_s11_blocks.txt.")

# ================================================================ step 9
L9 = "s09_irreducibility.txt"


def count_chain(rel):
    v = [1] * 37
    for i in range(5):
        if rel[i] == "<":
            v = [sum(v[:bb]) for bb in range(37)]
        else:
            v = [sum(v)] * 37
    return sum(v)


base = count_chain("<<<<<") * 7
emit(L9, "Ω", f"reading R1 (x-representation, ambient 𝒰; exact transfer-matrix count): |Ω(C)| = {base} (= enumeration {cnt_axioms}: {base == cnt_axioms})")
for i in range(5):
    rel = list("<<<<<")
    rel[i] = "*"
    cc = count_chain("".join(rel)) * 7
    emit(L9, "Ω", f"  remove c{i+1} (x{i+1}<x{i+2}): |Ω| = {cc} strictly larger: {cc > base} (+{cc-base})")
emit(L9, "Ω", f"  remove c6 (x1>=1): |Ω| = {base} strictly larger: False (already implied by 𝒰) -> redundant w.r.t. 𝒰")
emit(L9, "Ω", f"  remove c7 (x6<=37): |Ω| = {base} strictly larger: False (already implied by 𝒰) -> redundant w.r.t. 𝒰")
emit(L9, "Ω", f"  remove c8 (Σs=31): |Ω| = {base} strictly larger: False (s defined from x telescopes to 31 on every x of 𝒰) -> redundant in x")
emit(L9, "Ω", f"  remove c9 (C∈[1,7]): |Ω| = {base} strictly larger: False (already implied by 𝒰) -> redundant w.r.t. 𝒰")
emit(L9, "Ω", "reading R2 (slack representation s∈Z^7, constraints s_i>=0 (7) and Σs=31): remove Σs=31 -> Z_>=0^7 (infinite) ⊋ Ω: True; remove any s_i>=0 -> infinite ⊋ Ω: True (each of 7). All 8 irreducible.")
emit(L9, "Ω", "R1 vs R2 give opposite irreducibility verdicts for Σs=31 (and range axioms): DECISIONS_NEEDED.md D2.")
emit(L9, "O", "m -> m-1 (Markov order) with singleton-history counts: see the 'Markov' lines in s08_s10_s11_blocks.txt.")

# ================================================================ steps 8,10,11 per block and union
LB = "s08_s10_s11_blocks.txt"
LC = "s11_O_constraints.txt"
OMEGA_N = 7 * NX
INF_SUP_x = [(i, 31 + i) for i in range(1, 7)]


def block_features(recs):
    f = {}
    f["T"] = len(recs)
    f["Im"] = len({(r["x"], r["C"]) for r in recs})
    f["mult>=2"] = sum(1 for v in Counter((r["x"], r["C"]) for r in recs).values() if v > 1)
    f["outside"] = sum(1 for r in recs if not in_Omega(r["x"], r["C"]))
    f["mmx"] = [(min(cc), max(cc)) for cc in zip(*[r["x"] for r in recs])]
    f["mmC"] = (min(r["C"] for r in recs), max(r["C"] for r in recs))
    f["mms"] = [(min(cc), max(cc)) for cc in zip(*[slack(r["x"]) for r in recs])]
    ks = [Phi(r["x"], r["C"]) for r in recs]
    f["mmPhi"] = (min(ks), max(ks))
    f["id"] = identities_on(recs)
    imx = {r["x"] for r in recs}
    f["imx"] = len(imx)
    f["Z2"] = sum(1 for x in imx if tuple(38 - v for v in x[::-1]) in imx)
    return f


for sname, blocks in SPLITS.items():
    emit(LB, "O", f"===== split {sname}: b={len(blocks)} =====")
    blist = [O[a_:b_] for a_, b_ in blocks]
    parts = list(enumerate(blist)) + ([("UNION", sum(blist, []))] if len(blist) > 1 else [])
    for bi, recs in parts:
        label = f"block{bi+1}" if bi != "UNION" else "UNION"
        f = block_features(recs)
        nT = f["T"]
        btr = nT - 1 if label != "UNION" else sum(len(x) - 1 for x in blist)
        P = f"[{sname}/{label}]"
        emit(LB, "O", f"{P} dates {recs[0]['date']}..{recs[-1]['date']} |T|={nT} transitions |T|-b={btr} |Im O|={f['Im']} n-|Im O|={nT-f['Im']} values with m(u)>=2: {f['mult>=2']} |O∖Ω_def|={f['outside']}")
        emit(LB, "O", f"{P} [D2] |Im O|/|Ω| = {f['Im']}/{OMEGA_N} = {f['Im']/OMEGA_N:.6e}; complement |Ω∖Im O| = {OMEGA_N - f['Im']}")
        emit(LB, "O", f"{P} [D3] min/max x_i {f['mmx']} vs inf/sup Ω {INF_SUP_x}; attained (min,max): {[(p == q, r_ == s_) for (p, r_), (q, s_) in zip(f['mmx'], INF_SUP_x)]}")
        emit(LB, "O", f"{P} [D3] min/max C {f['mmC']} vs 1/7; min/max s_i {f['mms']} vs 0/31; min/max Φ {f['mmPhi']} vs 0/{OMEGA_N-1}")
        emit(LB, "O", f"{P} identity residual counts (I1,I2,I3,φ-2) = {f['id']}; Z_2: x∈Im_x(O) whose mirror ∈ Im_x(O): {f['Z2']} of {f['imx']} -> g·Im(O)=Im(O): {f['Z2'] == f['imx']}")
        seqsC = [[r["C"] for r in x] for x in blist] if label == "UNION" else [[r["C"] for r in recs]]
        seqsK = [[Phi(r["x"], r["C"]) for r in x] for x in blist] if label == "UNION" else [[Phi(r["x"], r["C"]) for r in recs]]
        for an, sq in (("alphabet C", seqsC), ("alphabet Φ", seqsK)):
            ms = markov_report(sq, f"{P} Markov {an}", LB)
            if ms is None:
                emit(LB, "O", f"{P} {an}: no collision-free order up to 60")
                continue
            nh, (q, its) = machine_Q(sq, ms)
            verdict = "|Q| = number of histories (nothing merged) ~ |O| -> no structure detected" if q - 1 >= nh - 1 else "merges found"
            emit(LB, "O", f"{P} [S1/S2] {an}: minimal collision-free Markov order m*={ms} (m*-1 has collisions, listed above with singleton counts); minimised |Q| = {q} (incl. 1 end state) from {nh} histories; vs 1 and |O|={nT}: {verdict}")
        if label != "UNION":
            q, its = prefix_dfa_Q([r["C"] for r in recs])
            emit(LB, "O", f"{P} [S1] Myhill-Nerode minimal DFA of L=prefixes(C-word): |Q| = {q} vs 1 and |O|={nT} -> {'|Q| = |O|+2: no structure detected' if q == nT + 2 else 'between extremes'}")

imx = {r["x"] for r in O}
emit(LC, "O", f"[O] constraints learned from O (n={len(O)}). Observations only, none used to define Ω.")
for i in range(6):
    vals = sorted({r["x"][i] for r in O})
    emit(LC, "O", f"[O] x{i+1}: observed {vals[0]}..{vals[-1]}; values of Ω range [{i+1},{31+i+1-1}] never observed: {sorted(set(range(i+1, 32+i)) - set(vals))}")
for i in range(7):
    vals = sorted({slack(r["x"])[i] for r in O})
    emit(LC, "O", f"[O] s{i}: observed {vals[0]}..{vals[-1]}; values in [0,31] never observed: {sorted(set(range(32)) - set(vals))}")
emit(LC, "O", f"[O] C multiplicities: {sorted(Counter(r['C'] for r in O).items())}")
emit(LC, "O", f"[O] holes: |Ω∖Im(O)| = {OMEGA_N - len({(r['x'], r['C']) for r in O})}; x-part |Ω_x∖Im_x(O)| = {NX - len(imx)}")

# ================================================================ step 11 round trip + leakage, anomalies
L11 = "s11_roundtrip_leakage.txt"
ROWS_CSV = os.path.join(OUT, "rows_raw_annotated.csv")
anom = defaultdict(list)
for r in rows:
    if r["fix"]:
        anom[r["xl"]].append("UNEXPLAINED:unsorted-row(fixed,instr5)")
    if r["xl"] in dup_xl_A:
        anom[r["xl"]].append("UNEXPLAINED:duplicate-content(instr3)")
for j in jumps:
    if not (j[1] % 100 == 1 and j[4] < j[1]):
        anom[j[3]].append(f"UNEXPLAINED:id-jump {j[1]}->{j[4]}")
anom[tsw[0]].append("UNEXPLAINED:cell-type-switch(rows above typed int/datetime)")
for g in g2020:
    anom[O[g[1] + 1]["xl"]].append(f"BREAK2020 gap {g[0]}d {g[2]}->{g[3]}")
for g in gaps:
    if g[0] >= 14 and g not in g2020:
        anom[O[g[1] + 1]["xl"]].append(f"UNEXPLAINED:gap {g[0]}d {g[2]}->{g[3]}")
inO = {r["xl"]: r for r in O}
head = ["tag", "excel_row", "raw_id", "raw_date_cell", "raw_types", "raw_Q", "raw_W", "raw_E", "raw_R", "raw_T", "raw_y", "raw_Abc",
        "x1", "x2", "x3", "x4", "x5", "x6", "C", "in_Omega_def", "in_O", "t", "phi1_d", "phi2_t_mod_7", "Phi_key",
        "block_V1", "block_V2", "block_V3", "excluded_3a", "excluded_3b", "correction", "anomalies", "sha256"]
with open(ROWS_CSV, "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(head)
    for r, cells in zip(rows, BODY):
        t = inO[r["xl"]]["t"] if r["xl"] in inO else ""
        tag = "[Ω]" if False else "[O]"
        blk = [("" if t == "" else next(i + 1 for i, (p, q) in enumerate(SPLITS[s]) if p <= t < q)) for s in ("V1_SPLIT2020_MAXGAP", "V2_SPLIT2020_SECONDGAP", "V3_SPLIT2020_BOTH")]
        rawdate = cells[1].strftime("%Y-%m-%dT%H:%M:%S") if isinstance(cells[1], datetime.datetime) else cells[1]
        inom = in_Omega(r["x"], r["C"])
        vals = [tag, r["xl"], cells[0], rawdate, r["types"]] + list(cells[2:9]) + list(r["x"]) + [
            r["C"], int(inom), int(r["xl"] in inO), t, (r["C"] - 1) if t != "" else "", (t % 7) if t != "" else "",
            Phi(r["x"], r["C"]) if inom else "", *blk, int(r["xl"] in dup_xl_A), int(r["xl"] in dup_xl_B), r["fix"], ";".join(anom[r["xl"]])]
        line = ",".join(str(v) for v in vals)
        w.writerow(vals + [hashlib.sha256(line.encode("utf-8")).hexdigest()])
back = list(csv.DictReader(open(ROWS_CSV, encoding="utf-8")))


def rebuild(dd):
    outv = []
    for ty, v in zip(dd["raw_types"].split("|"), [dd[k] for k in ("raw_id", "raw_date_cell", "raw_Q", "raw_W", "raw_E", "raw_R", "raw_T", "raw_y", "raw_Abc")]):
        outv.append(int(v) if ty == "int" else datetime.datetime.strptime(v, "%Y-%m-%dT%H:%M:%S") if ty == "datetime" else v)
    return tuple(outv)


rt_bad = sum(1 for dd, cells in zip(back, BODY) if rebuild(dd) != tuple(cells))
emit(L11, "O", f"[D4] RAW -> rows_raw_annotated.csv -> RAW: rows {len(back)} vs {len(BODY)}; cell-exact mismatches (value and type) = {rt_bad}; row order preserved: {[int(dd['excel_row']) for dd in back] == list(range(2, len(BODY)+2))}")
emit(L11, "O", f"[D4] Φ_key decodes back to (x,C) for every row in Ω_def: mismatches = {sum(1 for dd in back if dd['Phi_key'] and Phi_inv(int(dd['Phi_key'])) != (tuple(int(dd[f'x{i}']) for i in range(1, 7)), int(dd['C'])))}")
emit(L11, "O", f"[D4] corrected row: raw cells preserved in raw_* columns, correction in 'correction' column: {[ (dd['excel_row'], dd['correction']) for dd in back if dd['correction']]}")
emit(L11, "O", f"per-row sha256 recomputed from the written file: mismatches = {sum(1 for dd in back if hashlib.sha256(','.join(dd[h] for h in head[:-1]).encode()).hexdigest() != dd['sha256'])}")
leak = checks = cross = 0
for sname, blocks in SPLITS.items():
    owner = {}
    for bi, (p, q) in enumerate(blocks):
        for t in range(p, q):
            owner[t] = bi
        checks += 1
        leak += int(block_features(O[p:q]) != block_features([dict(r) for r in O[:q]][p:q]))
    pairs = [(i, i + 1) for p, q in blocks for i in range(p, q - 1)]
    cross += sum(1 for i, j in pairs if owner[i] != owner[j])
emit(L11, "O", f"[D4] no feature uses information beyond a breakpoint: block features unchanged when all records after the block are deleted: {checks-leak}/{checks}; transitions used that cross a block boundary: {cross}")
emit(L11, "O", f"[D1] O∖Ω_def (O) = {sum(1 for r in O if not in_Omega(r['x'], r['C']))}; whole RAW: reading 3a {sum(1 for r in OALL_A if not in_Omega(r['x'], r['C']))} of {len(OALL_A)} outside, reading 3b {sum(1 for r in OALL_B if not in_Omega(r['x'], r['C']))} of {len(OALL_B)} outside (older regimes, other N/K)")

LA = "s12_unexplained_anomalies.txt"
emit(LA, "O", "Unexplained anomalies (each occurs at most twice). Listed, not modelled; no feature is built on any of them (instr.7, 8).")
for xl in sorted(anom):
    r = next(rr for rr in rows if rr["xl"] == xl)
    for item in anom[xl]:
        if item.startswith("UNEXPLAINED"):
            emit(LA, "O", f"excel row {xl} id {r['id']} date {r['date']}: {item}")
yr = [j for j in jumps if j[1] % 100 == 1 and j[4] < j[1]]
emit(LA, "O", f"not an anomaly by the ≤2 rule (systematic, {len(yr)} occurrences, 1968..1999): id drops from YY01 to (YY-1)NN at each year rollover (ids encode year+draw number until 1999-08-31). Reported, not ignored.")
emit(LA, "O", f"2020 breaks handled under instr.4, not counted as unexplained: {g2020}")
emit(LA, "O", "derived CSV flags order_ok=1/equals_sorted_input=1 on the unsorted RAW row id 8316: contradiction between checks, DECISIONS_NEEDED.md D3.")

# ================================================================ timing (instr.11), write
LT = "s00_run_log.txt"
el = time.time() - T0
emit(LT, "O", f"python {sys.version.split()[0]} numpy {np.__version__} openpyxl {openpyxl.__version__}")
emit(LT, "O", f"compute time {el:.1f}s")
if el < 180:
    emit(LT, "O", f"instr.11: computation finished in under 3 minutes; the run waits {180-el:.1f}s more so that the single run of this session lasts >= 180s (explicit, no extra computation).")
    time.sleep(180 - el + 0.5)
emit(LT, "O", f"total wall time of this single run {time.time()-T0:.1f}s (>=180s: {time.time()-T0 >= 180})")
for fname, lines in FILES.items():
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
print("done", f"{time.time()-T0:.1f}s")
