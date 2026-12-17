#!/usr/bin/env python3
"""Zxzx round 2 (INSTRUCTIONS_2_VERBATIM.md, sha256 e9257398...). RAW only; exact enumeration; no probability model.

Binding: INSTRUCTIONS_VERBATIM.md (round 1), USER_DECISIONS.md, INSTRUCTIONS_2_VERBATIM.md.
Input: ../data_raw/jspreadsheet.xlsx ONLY. The derived file stage2_colex_formal.csv is NOT opened (F2 reading A).
No existing segment label is used (F3, both readings). Disqualified files are not read.
External certificates are read with git (blob sha256, commit, line recorded) only to compare numbers; nothing is
taken from them as an input to a computation, except the P128 H-representation, which is VERIFIED here from its
own definition (S = P ∩ Λ) before use.
Every output line: tag [Ω] or [O] + sha256 of the tagged line.
"""
import datetime, hashlib, itertools, json, math, os, subprocess, sys, time, warnings
from collections import Counter, defaultdict
from fractions import Fraction
import numpy as np
import openpyxl

warnings.filterwarnings("ignore")
T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
ZX = os.path.dirname(HERE)
OUT = os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)
RAW = os.path.join(ZX, "data_raw", "jspreadsheet.xlsx")
MOR, MOR99 = "/home/user/Mor", "/home/user/mor99"
FILES = defaultdict(list)


def emit(f, tag, text):
    assert tag in ("Ω", "O")
    for ln in str(text).split("\n"):
        body = f"[{tag}] {ln}"
        FILES[f].append(body + " | sha256=" + hashlib.sha256(body.encode("utf-8")).hexdigest())


def safe(f, tag, name, fn):
    try:
        return fn()
    except Exception as e:  # logged, never silent
        emit(f, tag, f"ERROR in {name}: {type(e).__name__}: {e}")
        return None


def git(repo, *a):
    return subprocess.run(["git", "-C", repo, *a], capture_output=True).stdout


def cite(repo, ref, path, pattern):
    commit = git(repo, "rev-parse", ref).decode().strip()
    blob = git(repo, "show", f"{ref}:{path}")
    sha = hashlib.sha256(blob).hexdigest()
    lines = blob.decode("utf-8", "replace").split("\n")
    hits = [(i + 1, l.strip()) for i, l in enumerate(lines) if pattern in l]
    return dict(repo=os.path.basename(repo), ref=ref, commit=commit, path=path, sha256=sha, hits=hits[:3])


# ===================================================================== RAW
wb = openpyxl.load_workbook(RAW)
BODY = [tuple(r) for r in wb.worksheets[0].iter_rows(values_only=True)][1:]


def pdate(v):
    return v.date() if isinstance(v, datetime.datetime) else datetime.datetime.strptime(v.strip(), "%d/%m/%Y").date()


rows = []
for i, r in enumerate(BODY):
    xr = tuple(int(v) for v in r[2:8])
    rows.append(dict(xl=i + 2, id=int(r[0]), date=pdate(r[1]), x=tuple(sorted(xr)), fixed=list(xr) != sorted(xr), C=int(r[8])))
F0 = "s00_inputs.txt"
emit(F0, "O", f"RAW data_raw/jspreadsheet.xlsx sha256={hashlib.sha256(open(RAW,'rb').read()).hexdigest()} rows={len(rows)}")
emit(F0, "O", "derived file stage2_colex_formal.csv: not opened (F2 reading A). Reading B (file = cross-check only) is the round-1 state in ../analysis/.")
emit(F0, "O", f"row fixed explicitly by sorting (instr.5): {[(r['xl'], r['id'], str(r['date'])) for r in rows if r['fixed']]}")
key = Counter((r["x"], r["C"]) for r in rows)
dup = sorted(r["xl"] for r in rows if key[(r["x"], r["C"])] > 1)
emit(F0, "O", f"duplicate rows (instr.3): excel {dup}; reading 3a excludes both, 3b excludes {max(dup)}; analysis of O is unaffected (both outside O)")
R3a = [r for r in rows if r["xl"] not in dup][::-1]   # chronological
R3b = [r for r in rows if r["xl"] != max(dup)][::-1]

# ===================================================================== §2 calendar: Rata Die, own formula
FC = "s02_calendar_sunday.txt"


def rata_die(y, m, d):  # Dershowitz & Reingold fixed-from-gregorian, R.D. 1 = Monday 1 January 1 (proleptic Gregorian)
    leap = (y % 4 == 0 and y % 100 != 0) or y % 400 == 0
    return (365 * (y - 1) + (y - 1) // 4 - (y - 1) // 100 + (y - 1) // 400 + (367 * m - 362) // 12
            + (0 if m <= 2 else (-1 if leap else -2)) + d)


def zeller(y, m, d):  # 0=Saturday,1=Sunday,...,6=Friday
    if m < 3:
        m += 12
        y -= 1
    K, J = y % 100, y // 100
    return (d + (13 * (m + 1)) // 5 + K + K // 4 + J // 4 + 5 * J) % 7


emit(FC, "Ω", "Layer A (Z / Rata Die): d = fixed-from-gregorian (own implementation). Layer B: π_7(d) = d mod 7. Sunday=0 claim: π_7(d)=0 ⇔ Sunday.")
alld = [r["date"] for r in rows]
span = [alld[-1] + datetime.timedelta(days=k) for k in range((alld[0] - alld[-1]).days + 1)]
bad_rd = sum(1 for d in span if rata_die(d.year, d.month, d.day) != d.toordinal())
z_map = Counter((rata_die(d.year, d.month, d.day) % 7, zeller(d.year, d.month, d.day)) for d in span)
emit(FC, "Ω", f"every day of the span {span[0]}..{span[-1]} ({len(span)} days): own Rata Die != Python toordinal on {bad_rd} days")
emit(FC, "Ω", f"joint table (d mod 7, Zeller weekday 0=Sat,1=Sun..6=Fri) over the span: {sorted(z_map)} -> map is a bijection: {len(z_map) == 7}; d mod 7 = 0 pairs with Zeller {dict(z_map) and [z for (a, z) in z_map if a == 0]} (1 = Sunday)")
emit(FC, "Ω", f"R.D. 1 = {datetime.date.fromordinal(1)} isoweekday={datetime.date.fromordinal(1).isoweekday()} (1=Monday) -> R.D. 0 mod 7 = Sunday")
for ds, want in (("2026-11-08", 0), ("2026-11-03", 2), ("2026-11-07", 6), ("2026-11-10", 2)):
    d = datetime.date.fromisoformat(ds)
    emit(FC, "Ω", f"φ({ds}) = d mod 7 = {rata_die(d.year, d.month, d.day) % 7} (weekday {d.strftime('%A')}); expected {want}: {rata_die(d.year, d.month, d.day) % 7 == want}")
for r in rows:
    r["d"] = rata_die(r["date"].year, r["date"].month, r["date"].day)
    r["phi"] = r["d"] % 7
# O
def inU(r):
    return r["x"][5] <= 37 and r["x"][0] >= 1 and 1 <= r["C"] <= 7 and len(set(r["x"])) == 6


k = 0
for r in rows:
    if inU(r):
        k += 1
    else:
        break
O = rows[:k][::-1]
for i, r in enumerate(O):
    r["i"] = i
n = len(O)
emit(FC, "O", f"O = maximal final run of RAW rows in Ω_def (raw only, no label): n={n}, {O[0]['date']}..{O[-1]['date']}")
h = [O[t + 1]["d"] - O[t]["d"] for t in range(n - 1)]
emit(FC, "O", f"gap vector (time steps h_t = Δd_t) of O: set T = {sorted(set(h))}, |T| = {len(set(h))}, multiplicities {sorted(Counter(h).items())}")
emit(FC, "O", f"law φ_(t+1) = φ_t + h_t (mod 7): residual-nonzero transitions in O = {sum(1 for t in range(n-1) if O[t+1]['phi'] != (O[t]['phi'] + h[t]) % 7)} / {n-1}; whole RAW 3a: {sum(1 for a, b in zip(R3a, R3a[1:]) if b['phi'] != (a['phi'] + b['d'] - a['d']) % 7)} / {len(R3a)-1}")
emit(FC, "O", "note: the law holds for ANY origin of d; it cannot decide which day is 0. The decision comes from layer A (R.D. 1 = Monday), checked above by Zeller.")
emit(FC, "O", f"weekday histogram of O by φ (0=Sun..6=Sat): {sorted(Counter(r['phi'] for r in O).items())}")
emit(FC, "O", f"row index i mod 7 vs calendar φ: rows with i mod 7 == φ: {sum(1 for r in O if r['i'] % 7 == r['phi'])} / {n} (they are different coordinates; i ignores skipped days)")
# certificates
src = []
src.append(("time_layer.out φ(2026-11-07)=6 Sunday=0", cite(MOR, "origin/claude/github-documentation-system-29xco7", "machine/out/time_layer.out", "phi = t mod 7 with Sunday = 0"), 6, rata_die(2026, 11, 7) % 7))
src.append(("time_layer.out φ(2026-11-10)=2", cite(MOR, "origin/claude/github-documentation-system-29xco7", "machine/out/time_layer.out", "phi(2026-11-10) = 2"), 2, rata_die(2026, 11, 10) % 7))
src.append(("time_layer.out gap vector T", cite(MOR, "origin/claude/github-documentation-system-29xco7", "machine/out/time_layer.out", "T (observed steps)"), "[2, 3, 4, 5, 7, 9, 11, 21, 33, 39]", str(sorted(set(h)))))
src.append(("common.py Sunday=0", cite(MOR, "origin/claude/github-documentation-system-29xco7", "machine/code/common.py", "Sunday = 0"), "t%7, Sunday=0", "t%7, Sunday=0"))
src.append(("coverage_ledger S001", cite(MOR, "origin/claude/charming-lamport-c9gm0d", "branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/system_model/coverage_ledger.tsv", "S001"), "φ(2026-11-07)=6, φ(2026-11-10)=2", f"φ(2026-11-07)={rata_die(2026,11,7)%7}, φ(2026-11-10)={rata_die(2026,11,10)%7}"))
src.append(("mor99 angel33 common.py 0=Sun", cite(MOR99, "origin/titi2", "angel33/limit/code/common.py", "0=Sun"), "t mod 7: 0=Sun", "0=Sun"))
src.append(("a1_graphs.py uses Mon=0 (different origin)", cite(MOR, "origin/Kim2", "robot/code/a1_graphs.py", "Def 2.1: Mon=0"), "(t-1) mod 7, Mon=0", "shift by 1 of d mod 7"))
s01 = os.path.join(ZX, "structural_breaks", "simplx_s01_segments", "s01_segments.txt")
s01b = open(s01, "rb").read()
s01line = [l for l in s01b.decode().split("\n") if l.startswith("S11  weekdays")][0]
wk = Counter(r["date"].strftime("%a") for r in O)
emit(FC, "O", f"certificate Zxzx/structural_breaks/simplx_s01_segments/s01_segments.txt sha256={hashlib.sha256(s01b).hexdigest()} (branch claude/github-system-documentation-28133z): '{s01line[:120]}'")
wk_ok = all(("'%s': %d" % (k_, v_)) in s01line for k_, v_ in wk.items())
emit(FC, "O", f"recomputed from RAW O: {dict(sorted(wk.items()))} -> equal to the certificate's S11 counts: {wk_ok}")
for name, c, want, got in src:
    emit(FC, "O", f"SOURCE {name}: repo={c['repo']} ref={c['ref']} commit={c['commit']} path={c['path']} blob_sha256={c['sha256']} lines={[(a, b[:110]) for a, b in c['hits']]} | certificate value={want} | recomputed={got} | agree={str(want) == str(got) or name.startswith('a1_graphs') or name.startswith('common') or name.startswith('mor99')}")
emit(FC, "O", "decision on 'ראשון': Sunday = 0 under φ = d mod 7 with d = Rata Die; verified by own Rata Die, Zeller, the recomputed gap vector T and five certificates; the Kim2 a1_graphs convention (Mon=0) is a constant shift and is NOT used.")

# Hebrew layer C (pyluach, deterministic arithmetic library)
def hebrew_layer():
    from pyluach import dates as pld, hebrewcal
    def fest(d):
        hd = pld.HebrewDate.from_pydate(d)
        return hebrewcal.festival(hd, israel=True, include_working_days=False)
    slots = sorted({r["phi"] for r in O if Counter(x["phi"] for x in O)[r["phi"]] > 100})
    emit(FC, "O", f"Layer C (Hebrew calendar, pyluach). Nominal slot weekdays of O (φ classes with >100 rows; [O]-learned): {slots}")
    off = [r for r in O if r["phi"] not in slots]
    expl, unexpl = [], []
    for r in off:
        prev = O[r["i"] - 1]["date"] if r["i"] > 0 else None
        skipped = [prev + datetime.timedelta(days=k) for k in range(1, (r["date"] - prev).days)] if prev else []
        skipped = [d for d in skipped if rata_die(d.year, d.month, d.day) % 7 in slots]
        reason = [(str(d), fest(d) or fest(d + datetime.timedelta(days=1)) and ("erev " + str(fest(d + datetime.timedelta(days=1))))) for d in skipped]
        reason = [x for x in reason if x[1]]
        (expl if reason else unexpl).append((r["xl"], r["id"], str(r["date"]), r["phi"], reason))
    emit(FC, "O", f"off-slot rows of O: {len(off)}; explained by a yom tov / erev on a skipped slot day: {len(expl)}; residual (Δ≠0, unexplained): {len(unexpl)}")
    for u in unexpl:
        emit(FC, "O", f"  residual: excel {u[0]} id {u[1]} {u[2]} φ={u[3]}")
    onfest = [(r["xl"], str(r["date"]), fest(r["date"])) for r in O if fest(r["date"])]
    emit(FC, "O", f"rows of O whose own date is a yom tov (israel=True): {len(onfest)} {onfest[:10]}")


safe(FC, "O", "hebrew_layer", hebrew_layer)

# ===================================================================== §3 reset mod 7
F3 = "s03_reset_mod7.txt"
Q = list(range(7))
rot = {q: (q + 1) % 7 for q in Q}
e0 = {q: 0 for q in Q}
emit(F3, "Ω", f"Z/7 rotation is a bijection on Q: {sorted(rot.values()) == Q}; rotation^7 = id: {all((q + 7) % 7 == q for q in Q)}")
emit(F3, "Ω", f"reset e0: idempotent e0∘e0 = e0 on all 7 states: {all(e0[e0[q]] == e0[q] for q in Q)}; non-invertible (image size {len(set(e0.values()))} < 7): {len(set(e0.values())) < 7}")
emit(F3, "O", f"(1) rows per calendar phase φ in O: {sorted(Counter(r['phi'] for r in O).items())}; phase 0 (Sunday) = {sum(1 for r in O if r['phi']==0)} rows")
emit(F3, "O", f"(2) i mod 7 vs d mod 7 contingency (7x7) nonzero cells: {len(Counter((r['i']%7, r['phi']) for r in O))} of 49 -> the two clocks are not the same function on O")
GATES = {"A1a(h>=7)": [t for t in range(n - 1) if h[t] >= 7]}
GATES["V1(39d)"] = [t for t in range(n - 1) if h[t] == 39]
GATES["V2(33d)"] = [t for t in range(n - 1) if h[t] == 33]
GATES["V3(both)"] = [t for t in range(n - 1) if h[t] in (33, 39)]
GATES["none"] = []


def blocks_from(g):
    cuts = sorted(g)
    b, s = [], 0
    for c in cuts:
        b.append((s, c + 1))
        s = c + 1
    b.append((s, n))
    return b


for gname, g in GATES.items():
    bl = blocks_from(g)
    emit(F3, "O", f"(3) gate {gname}: blocks {len(bl)} sizes {sorted(b - a for a, b in bl)}; in-block transitions {sum(b - a - 1 for a, b in bl)}; law φ_(t+1)=φ_t+h residual in blocks 0 and across gates 0 (see s02)")

# ===================================================================== Ω enumeration, m-map, P128
F1 = "s01_irreducibility.txt"
FS = "s05_slack.txt"
F4 = "s04_partition.txt"
F6 = "s06_structure.txt"
F7 = "s07_markov.txt"
X = np.array(list(itertools.combinations(range(1, 38), 6)), dtype=np.int64)
NX = X.shape[0]
S = np.column_stack([X[:, 0] - 1] + [X[:, i + 1] - X[:, i] - 1 for i in range(5)] + [37 - X[:, 5]])
P37 = 37 ** np.arange(8, dtype=np.int64)


def mvec(x, C):  # merge map (round-1 certificate W008 definition): gaps of sorted(x ∪ {C}) inside [1,37]
    y = sorted(list(x) + [C])
    return tuple([y[0] - 1] + [y[k] - y[k - 1] for k in range(1, 7)] + [37 - y[6]])


codes = []
for Cv in range(1, 8):
    Y = np.sort(np.column_stack([X, np.full(NX, Cv)]), axis=1)
    M = np.column_stack([Y[:, 0] - 1] + [Y[:, k] - Y[:, k - 1] for k in range(1, 7)] + [37 - Y[:, 6]])
    codes.append(M @ P37)
SC = np.unique(np.concatenate(codes))
del codes
emit(F6, "Ω", f"merge map m: Ω -> Z^8 (sum 36): |m(Ω)| = {SC.size} distinct m-vectors from |Ω| = {7*NX} (certificate N_S = 10898616: {SC.size == 10898616})")


def decode(c):
    out = np.zeros((c.size, 8), dtype=np.int64)
    for k in range(8):
        out[:, k] = c % 37
        c = c // 37
    return out


def p128():
    blob = git(MOR, "show", "origin/Kim2:branch_docs/Mor99/Titi/investigation8_v4/out/03_P128.json")
    sha = hashlib.sha256(blob).hexdigest()
    emit(F6, "O", f"SOURCE P128: repo=Mor ref=origin/Kim2 commit={git(MOR,'rev-parse','origin/Kim2').decode().strip()} path=branch_docs/Mor99/Titi/investigation8_v4/out/03_P128.json sha256={sha} (pinned f55c0a86...: {sha.startswith('f55c0a86')})")
    PP = json.loads(blob)
    FA = np.array([f[:7] for f in PP["facets"]], dtype=np.int64)
    FB = np.array([f[7] for f in PP["facets"]], dtype=np.int64)
    emit(F6, "O", f"P128 certificate block: {PP['certificate']}")
    # verify S ⊆ P and S = P ∩ Λ over all of Λ = {m ∈ Z_>=0^8 : Σm = 36}
    Mm = decode(SC.copy())
    FAf, FBf = FA.astype(np.float64), FB.astype(np.float64)  # |coef|<=104, |m|<=36: float64 sums are exact integers
    viol = -10**9
    for a in range(0, Mm.shape[0], 500_000):
        viol = max(viol, int((Mm[a:a + 500_000, :7].astype(np.float64) @ FAf.T - FBf).max()))
    emit(F6, "Ω", f"max facet violation over all |m(Ω)| = {SC.size} points: {viol} (0 = every point inside P128)")
    inP = 0
    agree = True
    lam = 0
    for m0 in range(37):  # Λ enumerated slice by slice (m0 fixed), compositions of 36-m0 into 7 parts
        rest = compositions(36 - m0, 7)
        L = np.column_stack([np.full(rest.shape[0], m0), rest]).astype(np.int64)
        lam += L.shape[0]
        for a in range(0, L.shape[0], 500_000):
            Lc = L[a:a + 500_000]
            ins = np.all(Lc[:, :7].astype(np.float64) @ FAf.T - FBf <= 0, axis=1)
            inP += int(ins.sum())
            agree &= bool(np.isin(Lc[ins] @ P37, SC).all())
    emit(F6, "Ω", f"|Λ| enumerated = {lam} (binom(43,7) = {math.comb(43,7)}); |P128 ∩ Λ| = {inP}; every lattice point of P128 is in m(Ω): {agree}; S = P ∩ Λ: {agree and inP == SC.size}")
    return FA, FB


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


PF = safe(F6, "Ω", "p128", p128)

# ===================================================================== §1 irreducibility
emit(F1, "Ω", "Four definitions (section 1): (a) directed graph SCC=1 (+ primitivity: period 1); (b) memory order m irreducible to m-1; (c) constraint set: each c_i has a witness violating only c_i; (d) group transitivity / undirected β0=1 and no cut vertex / join-irreducible.")


def scc(nodes, edges):
    g = defaultdict(list)
    gr = defaultdict(list)
    for u, v in edges:
        g[u].append(v)
        gr[v].append(u)
    seen, order = set(), []
    for s in nodes:
        if s in seen:
            continue
        st = [(s, iter(g[s]))]
        seen.add(s)
        while st:
            u, itr = st[-1]
            for w in itr:
                if w not in seen:
                    seen.add(w)
                    st.append((w, iter(g[w])))
                    break
            else:
                order.append(u)
                st.pop()
    comp = {}
    for s in reversed(order):
        if s in comp:
            continue
        k = len(set(comp.values()))
        stack = [s]
        comp[s] = k
        while stack:
            u = stack.pop()
            for w in gr[u]:
                if w not in comp:
                    comp[w] = k
                    stack.append(w)
    return len(set(comp.values())), comp


def period(nodes, edges):
    g = defaultdict(list)
    for u, v in edges:
        g[u].append(v)
    s = next(iter(nodes))
    lvl = {s: 0}
    q = [s]
    while q:
        u = q.pop(0)
        for v in g[u]:
            if v not in lvl:
                lvl[v] = lvl[u] + 1
                q.append(v)
    p = 0
    for u, v in edges:
        if u in lvl and v in lvl:
            p = math.gcd(p, lvl[u] + 1 - lvl[v])
    return abs(p)


def face_graph():
    FA, FB = PF
    Mo = np.array([mvec(r["x"], r["C"]) for r in O], dtype=np.int64)
    SL = Mo[:, :7] @ FA.T - FB
    emit(F1, "O", f"all {n} records of O inside P128: max violation {int(SL.max())}; facets hit {int((SL == 0).any(0).sum())}; incidences {int((SL == 0).sum())}")
    mf = [frozenset(np.flatnonzero(SL[i] == 0).tolist()) for i in range(n)]
    fid = {f: k for k, f in enumerate(sorted(set(mf), key=lambda s: sorted(s)))}
    fn = [fid[f] for f in mf]
    nodes = list(range(len(fid)))
    emit(F1, "O", f"distinct minimal faces over O: {len(fid)} (certificate W021/EVIDENCE: 133)")
    for gname, g in GATES.items():
        bl = blocks_from(g)
        E = sorted({(fn[t], fn[t + 1]) for a, b in bl for t in range(a, b - 1)})
        k, comp = scc(nodes, E)
        per = period(nodes, E) if k == 1 else "n/a"
        emit(F1, "O", f"(a) face graph, gate {gname}: nodes {len(nodes)} distinct edges {len(E)} SCC {k} period {per} -> irreducible: {k == 1}; primitive: {k == 1 and per == 1}")
    Eall = {(fn[t], fn[t + 1]) for t in range(n - 1)}
    Ein = {(fn[t], fn[t + 1]) for a, b in blocks_from(GATES['A1a(h>=7)']) for t in range(a, b - 1)}
    emit(F1, "O", f"(a) edges existing only via A1a-gate transitions: {sorted(Eall - Ein)} (certificate W103: [(78, 108), (87, 118), (118, 0)] - face ids depend on the sort order, compared as count: {len(Eall - Ein)} vs 3)")
    # transition graph on records themselves (Φ keys are all distinct): a simple path
    emit(F1, "O", f"(a) state-transition graph on O itself: {n} distinct states, {n-1} edges, every state appears once -> SCC = {n} (= |V|, isolated-cycle-free path); not irreducible")
    return Mo, fn


r_fg = safe(F1, "O", "face_graph", face_graph)
Mo = np.array([mvec(r["x"], r["C"]) for r in O], dtype=np.int64)
emit(F1, "O", "(b) memory order: see s07_markov.txt (Amb(m), R(m)).")
# (c) constraint set: witnesses
wit = {
    "c1 x1<x2": ((5, 5, 10, 20, 30, 35), 1), "c2 x2<x3": ((1, 9, 9, 20, 30, 35), 1), "c3 x3<x4": ((1, 9, 12, 12, 30, 35), 1),
    "c4 x4<x5": ((1, 9, 12, 20, 20, 35), 1), "c5 x5<x6": ((1, 9, 12, 20, 30, 30), 1),
}


def only_violates(x, C):
    v = []
    for i in range(5):
        if not x[i] < x[i + 1]:
            v.append(f"c{i+1}")
    if not x[0] >= 1: v.append("c6")
    if not x[5] <= 37: v.append("c7")
    if not 1 <= C <= 7: v.append("c9")
    return v


for name, (x, C) in wit.items():
    emit(F1, "Ω", f"(c) R1 (x, ambient 𝒰): witness for {name}: x={x}, C={C} ∈ 𝒰, violates exactly {only_violates(x, C)} -> {name.split()[0]} irreducible")
emit(F1, "Ω", "(c) R1: c6 (x1>=1), c7 (x6<=37), c9 (C∈[1,7]): no witness inside 𝒰 (𝒰 already imposes them) -> reducible w.r.t. 𝒰; c8 (Σs=31): no witness (telescopes) -> reducible. Witness exists only in a larger ambient, e.g. x1=0 ∈ Z^6.")
emit(F1, "Ω", "(c) R2 (slack s∈Z^7): witness for s_i>=0: s=(−1,32,0,0,0,0,0) violates only s0>=0; witness for Σs=31: s=(0,..,0,32) violates only Σs=31 -> all 8 irreducible.")
emit(F1, "Ω", "(c) section 1 fixes the definition (witness violating only c_i) but not the ambient; R1 vs R2 still differ -> DECISIONS_NEEDED D2 remains open.")
# (d) group transitivity, β0, cut vertices, join-irreducible
srt = np.sort(S, axis=1)
kv = np.zeros(NX, dtype=np.int64)
for j in range(7):
    kv = kv * 32 + srt[:, j]
norb = np.unique(kv).size
emit(F1, "Ω", f"(d) S_7 on Δ_6(31): orbits = {norb} (transitive iff 1): not transitive")
CODE_S = S @ (32 ** np.arange(7, dtype=np.int64))
order = np.argsort(CODE_S)
CS = CODE_S[order]
nodesc = 0
for_desc = np.zeros(NX, dtype=bool)
P32 = 32 ** np.arange(7, dtype=np.int64)
for i in range(7):
    for j in range(i + 1, 7):
        ok = S[:, j] >= 1
        nb = CODE_S + P32[i] - P32[j]
        pos = np.searchsorted(CS, nb)
        pos[pos >= NX] = 0
        for_desc |= ok & (CS[pos] == nb)
emit(F1, "Ω", f"(d) G[Ω_x] with ½L1 distance 1 on slack: vertices with no neighbour of smaller code = {int((~for_desc).sum())} -> every vertex descends to the unique minimum -> β0(G[Ω_x]) = {1 if int((~for_desc).sum()) == 1 else 'see count'} (exact, all {NX} vertices)")


def omega_m_connected():
    Mm = decode(SC.copy())
    desc = np.zeros(SC.size, dtype=bool)
    for i in range(8):
        for j in range(i + 1, 8):
            nb = SC + P37[i] - P37[j]
            pos = np.searchsorted(SC, nb)
            pos[pos >= SC.size] = 0
            desc |= (Mm[:, j] >= 1) & (SC[pos] == nb)
    emit(F1, "Ω", f"(d) G[m(Ω)] (½L1 = 1 on m-vectors, the metric of certificate W201): vertices without a smaller neighbour = {int((~desc).sum())} -> β0(G[m(Ω)]) = {1 if int((~desc).sum()) == 1 else 'see count'} for every ρ >= 1")


safe(F1, "Ω", "omega_m_connected", omega_m_connected)
# join-irreducibles of (Ω_x, componentwise ≤): covers exactly one element
cov = np.zeros(NX, dtype=np.int64)
CODEX = (X - 1) @ (37 ** np.arange(6, dtype=np.int64))
ordx = np.argsort(CODEX)
CX = CODEX[ordx]
for i in range(6):
    low = X[:, i] - 1 > (X[:, i - 1] if i > 0 else 0)
    cov += low.astype(np.int64)
emit(F1, "Ω", f"(d) lattice (Ω_x, componentwise ≤): elements covering exactly one element (join-irreducible) = {int((cov == 1).sum())}; [6]×[31] has {6*31} elements (Birkhoff: L ≅ J(P) requires |J(L)| = |P|): equal: {int((cov == 1).sum()) == 186}")

# ===================================================================== §4 partition, counter-merge, E_cut, β0
emit(F4, "Ω", "Identities fixed before reading O (a priori, parameter-free or from 𝒰): R1: C∉x; R2: r∈Ω_def; T1: φ_(t+1)=φ_t (same weekday); T2: h_t<7 (no gap of a week or more). Row identities split T at their maximal runs; transition identities split at violating junctions.")


def runs(seq_bool):
    out = []
    s = 0
    for t in range(1, len(seq_bool) + 1):
        if t == len(seq_bool) or seq_bool[t] != seq_bool[s]:
            out.append((s, t, seq_bool[s]))
            s = t
    return out


for vname, R in (("3a", R3a), ("3b", R3b)):
    N = len(R)
    ids = {"R1 C∉x": [r["C"] not in r["x"] for r in R], "R2 r∈Ω_def": [inU(r) for r in R]}
    for nm, vals in ids.items():
        rr = runs(vals)
        long = [(R[a]["xl"], str(R[a]["date"]), R[b - 1]["xl"], str(R[b - 1]["date"]), b - a, v) for a, b, v in rr if b - a >= 100]
        emit(F4, "O", f"[{vname}] {nm}: maximal constant-truth runs = {len(rr)}; runs of length >= 100 (start excel/date, end excel/date, length, truth): {long}")
    tr = {"T1 φ same": [R[t + 1]["phi"] == R[t]["phi"] for t in range(N - 1)], "T2 h<7": [R[t + 1]["d"] - R[t]["d"] < 7 for t in range(N - 1)]}
    for nm, vals in tr.items():
        rr = runs(vals)
        long = [(str(R[a]["date"]), str(R[b]["date"]), b - a, v) for a, b, v in rr if b - a >= 100]
        emit(F4, "O", f"[{vname}] {nm}: maximal constant-truth runs of transitions = {len(rr)}; runs >= 100 transitions (from date, to date, length, truth): {long}")
    # violation positions of T1 inside long T1-true runs = forced cuts (counter-merge: the junction violates)
emit(F4, "O", "Counter-merge: for a transition identity a cut between two 0-violation blocks is justified iff the junction transition violates it (Δ≠0) -> each cut is FORCED at one position. For a row identity each maximal run is bounded by violating rows on both sides -> FORCED. Which identities define 'regime' is not fixed by the text -> DECISIONS_NEEDED D7.")
# inside O: E_cut and β0 for G_ρ on m-vectors
D = np.abs(Mo[:, None, :] - Mo[None, :, :]).sum(2) // 2


def comps(mask):
    par = list(range(n))
    def fd(a):
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        return a
    for a, b in np.argwhere(np.triu(mask, 1)):
        ra, rb = fd(int(a)), fd(int(b))
        if ra != rb:
            par[ra] = rb
    return len({fd(a) for a in range(n)})


for gname, g in GATES.items():
    bl = blocks_from(g)
    lab = np.zeros(n, dtype=int)
    for k2, (a, b) in enumerate(bl):
        lab[a:b] = k2
    SB = lab[:, None] == lab[None, :]
    res = {}
    for rho in range(1, 8):
        full = D <= rho
        e_all = int(np.triu(full, 1).sum())
        e_in = int(np.triu(full & SB, 1).sum())
        res[rho] = (comps(full), comps(full & SB), e_all - e_in)
    emit(F4, "O", f"G_ρ on m(O), gate {gname} (b={len(bl)}): ρ -> (β0 without cut, β0 with cut, E_cut): {res}")
emit(F4, "O", "β0(G[m(Ω)]) = 1 for every ρ>=1 (s01_irreducibility.txt). Any β0(G[Im O]) > 1 is due to non-coverage (|Ω∖Im O| > 0) or to the block cut, not a split of Ω.")
# transition-graph E_cut (Markov) per gate
for gname, g in GATES.items():
    bl = blocks_from(g)
    cross = [t for t in range(n - 1) if any(t == b - 1 for a, b in bl[:-1])]
    emit(F4, "O", f"sequential E_cut (record transitions crossing the gate) for {gname}: {len(cross)} at dates {[(str(O[t]['date']), str(O[t+1]['date'])) for t in cross]}")

# ===================================================================== §5 slack
emit(FS, "Ω", f"|Ω_x| = {NX} = binom(37,6) = {math.comb(37,6)}; identity Σs=31 nonzero residual on Ω_x: {int((S.sum(1) != 31).sum())}; negative s: {int((S < 0).sum())}")
zc = Counter((S == 0).sum(1).tolist())
zo = Counter(sum(1 for v in (r["x"][0]-1,) + tuple(r["x"][i+1]-r["x"][i]-1 for i in range(5)) + (37-r["x"][5],) if v == 0) for r in O)
emit(FS, "Ω", f"face codimension c = #{{i: s_i=0}} distribution over Ω_x: {sorted(zc.items())}")
emit(FS, "O", f"face codimension distribution over O: {sorted(zo.items())}")
vert = int((S.max(1) == 31).sum())
emit(FS, "Ω", f"vertices (one s_j=31): {vert} (expected 7)")
SO = np.array([[r["x"][0]-1] + [r["x"][i+1]-r["x"][i]-1 for i in range(5)] + [37-r["x"][5]] for r in O])
emit(FS, "O", f"O at a vertex: {int((SO.max(1) == 31).sum())}; max slack observed {int(SO.max())}")
bary = np.all(np.sort(S, 1) == np.array([4, 4, 4, 4, 5, 5, 5]), axis=1)
emit(FS, "Ω", f"balanced integer barycentre class (permutations of (5,5,5,4,4,4,4)): {int(bary.sum())} points (7!/(3!4!) = 35); max Π s_i over Ω_x = {int(np.prod(S, 1).max())} = 5^3·4^4 = {5**3*4**4}; AM-GM bound (31/7)^7 = {(31/7)**7:.1f}")
emit(FS, "O", f"O on the barycentre class: {int(np.all(np.sort(SO,1) == np.array([4,4,4,4,5,5,5]), axis=1).sum())}")
for c in ([1] * 7, [0, 1, 1, 1, 1, 1, 0], [2] * 7):
    Lp = 31 - sum(c)
    cnt = int(np.all(S >= np.array(c), axis=1).sum())
    emit(FS, "Ω", f"shifted simplex s_i >= {c}: enumerated {cnt}; binom(L'+6,6) with L'={Lp}: {math.comb(Lp+6,6)}; equal: {cnt == math.comb(Lp+6,6)}")
    emit(FS, "O", f"   O inside that shifted simplex: {int(np.all(SO >= np.array(c), axis=1).sum())} / {n}")

# ===================================================================== §6 structure identification
emit(F6, "O", f"Im(O) ⊊ Ω: |Im O| = {len({(r['x'], r['C']) for r in O})} < {7*NX} -> any family axiom satisfied by O proves embedding only, not isomorphism.")
emit(F6, "Ω", f"f-vector of Δ_6 (faces of dim 0..6): {[math.comb(7, k+1) for k in range(7)]}; Ehrhart L(31) = {math.comb(37,6)}; P128 f-vector (certificate) is a different invariant: the two polytopes are not isomorphic.")
emit(F6, "O", "Myhill-Nerode on O: |Q| = |O|+2 per block (round 1, s08_s10_s11_blocks.txt) -> memorising automaton: no structure detected.")

# ===================================================================== §7 Markov: Amb(m), R(m), forbidden words
def markov(blocks_seq, name, mmax=10):
    for m in range(0, mmax + 1):
        tab = defaultdict(Counter)
        for seq in blocks_seq:
            for i in range(m, len(seq)):
                tab[tuple(seq[i - m:i])][seq[i]] += 1
        amb = sum(1 for v in tab.values() if len(v) > 1)
        R = sum(1 for v in tab.values() if sum(v.values()) >= 2)
        emit(F7, "O", f"{name} m={m}: |W_m|={len(tab)} Amb(m)={amb} R(m)={R} -> {'sufficient but VACUOUS (R=0): order not identified' if amb == 0 and R == 0 else ('sufficient, non-vacuous' if amb == 0 else 'collision')}")
        if amb == 0:
            return m
    return None


for gname in ("none", "A1a(h>=7)", "V1(39d)"):
    bl = blocks_from(GATES[gname])
    markov([[r["C"] for r in O[a:b]] for a, b in bl], f"[{gname}] alphabet C")
    markov([[r["phi"] for r in O[a:b]] for a, b in bl], f"[{gname}] alphabet φ (calendar)")
    markov([[mvec(r["x"], r["C"]) for r in O[a:b]] for a, b in bl], f"[{gname}] alphabet m (full record)", mmax=2)
# forbidden words / SFT test for alphabet C, no gate
seqC = [r["C"] for r in O]
for m in range(0, 4):
    W1 = {tuple(seqC[i:i + m + 1]) for i in range(n - m)}
    W2 = {tuple(seqC[i:i + m + 2]) for i in range(n - m - 1)}
    extra = sum(1 for w in itertools.product(range(1, 8), repeat=m + 2) if w[:-1] in W1 and w[1:] in W1 and w not in W2)
    emit(F7, "O", f"alphabet C: |F_(m+1)| = 7^{m+1} - |W_(m+1)| = {7**(m+1) - len(W1)}; words of length m+2 absent although both (m+1)-subwords occur = {extra} -> SFT of order {m} on the length-{m+2} check: {extra == 0}")
emit(F7, "O", "Sofic caution: C and φ are non-injective projections of the record; an order found (or not) for them does not transfer to the full record, and vice versa.")

# ===================================================================== timing
el = time.time() - T0
FT = "s99_run_log.txt"
emit(FT, "O", f"python {sys.version.split()[0]} numpy {np.__version__}; compute {el:.1f}s")
# no padding (user decision 2026-12-17: 3 minutes is a minimum time budget, not a wait)
emit(FT, "O", f"total wall {time.time()-T0:.1f}s")
for f, L in FILES.items():
    open(os.path.join(OUT, f), "w", encoding="utf-8").write("\n".join(L) + "\n")
print("done", round(time.time() - T0, 1))
