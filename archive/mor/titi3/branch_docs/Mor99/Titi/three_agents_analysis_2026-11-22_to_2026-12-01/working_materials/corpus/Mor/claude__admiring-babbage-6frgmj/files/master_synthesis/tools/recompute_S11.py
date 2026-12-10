# -*- coding: utf-8 -*-
"""Independent recomputation of every S11 quantity cited in MASTER_SYNTHESIS.md (population: S11 only, N = 1,749).

Inputs (read-only):
  R1/data/jspreadsheet.xlsx                                   raw data (sha256 printed)
  geometric_study/1_hull_certificate.json on branch claude/simplex-merge-identity-iilny6 (via git show; sha256 printed)
  geometric_study/4_time_layer_v6.txt   on the same branch (only for the cross-check against its exact tables)
Output: master_synthesis/outputs/recompute_S11_output.txt  (one tagged line per quantity)
No statistics, no sampling, no randomness: exact integer arithmetic only.
"""
import datetime, hashlib, itertools, subprocess, sys, collections, json, os
import numpy as np, openpyxl

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BR = "origin/claude/simplex-merge-identity-iilny6"
OUT = []
def out(tag, msg): OUT.append(f"[{tag}] {msg}"); print(OUT[-1])
def gshow(path): return subprocess.run(["git", "-C", R, "show", f"{BR}:{path}"], capture_output=True, check=True).stdout

# ---------------------------------------------------------------- inputs
xlsx = os.path.join(R, "R1/data/jspreadsheet.xlsx")
raw = open(xlsx, "rb").read()
cert_b = gshow("geometric_study/1_hull_certificate.json"); cert = json.loads(cert_b)
v6_b = gshow("geometric_study/4_time_layer_v6.txt")
out("IN", f"data R1/data/jspreadsheet.xlsx sha256 {hashlib.sha256(raw).hexdigest()}")
out("IN", f"certificate {BR}:geometric_study/1_hull_certificate.json sha256 {hashlib.sha256(cert_b).hexdigest()}")
out("IN", f"cross-check {BR}:geometric_study/4_time_layer_v6.txt sha256 {hashlib.sha256(v6_b).hexdigest()}")
out("IN", f"python {sys.version.split()[0]} ; numpy {np.__version__} ; openpyxl {openpyxl.__version__}")

def todate(v):
    if isinstance(v, datetime.datetime): return v.date()
    d, m, y = str(v).strip().split("/"); return datetime.date(int(y), int(m), int(d))
recs = []
ws = openpyxl.load_workbook(xlsx, read_only=True).active
for i, r in enumerate(ws.iter_rows(values_only=True)):
    if i == 0 or r[1] is None: continue
    recs.append((todate(r[1]), tuple(int(v) for v in r[2:8]), int(r[8]), str(r[0]).strip()))
recs.sort(key=lambda r: r[0])
out("R0", f"rows in file {len(recs)} ; distinct dates {len({r[0] for r in recs})}")
d0 = datetime.date(2011, 3, 5)
O = [r for r in recs if r[0] >= d0]; N = len(O)
out("R1", f"S11 = records dated {O[0][0]} .. {O[-1][0]} : N = {N}")

# ---------------------------------------------------------------- maps Phi, Psi, pi
def Phi(x, C):
    y = sorted(list(x) + [C]); return tuple([y[0] - 1] + [y[k] - y[k - 1] for k in range(1, 7)] + [37 - y[6]]), y
def fibre(y):
    """pi^-1(m): all (x, C) in D with sorted(x + [C]) = y"""
    res = set()
    for k in range(7):
        C = y[k]
        if C > 7: continue
        x = tuple(y[:k] + y[k + 1:])
        if len(set(x)) == 6: res.add((x, C))
    return res
def Psi_inv(m, j):
    y = [m[0] + 1]
    for k in range(1, 7): y.append(y[-1] + m[k])
    C = y[j]; x = tuple(y[:j] + y[j + 1:]); return x, C

A = np.array([q["a"] for q in cert["inequalities_a_dot_m_le_b"]], dtype=np.int64)
bvec = np.array([q["b"] for q in cert["inequalities_a_dot_m_le_b"]], dtype=np.int64)
V = np.array(cert["vertices"], dtype=np.int64)
def rank_int(M):
    """exact rank over Q (fraction-free Bareiss elimination on Python ints)"""
    M = [list(map(int, r)) for r in M]; rk = 0; rows = len(M); cols = len(M[0]) if M else 0; prev = 1
    for c in range(cols):
        piv = next((r for r in range(rk, rows) if M[r][c] != 0), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        for r in range(rk + 1, rows):
            M[r] = [(M[r][k] * M[rk][c] - M[rk][k] * M[r][c]) // prev for k in range(cols)]
        prev = M[rk][c]; rk += 1
    return rk
ONES = [1] * 8
def face_dim(tight):
    """dimension of the minimal face = 7 - rank(tight normals modulo the equation sum m = 36)"""
    if not tight: return 7
    return 7 - (rank_int([ONES] + [A[i].tolist() for i in tight]) - 1)

rows = []
for n, (dt, x, C, rid) in enumerate(O):
    assert all(1 <= v <= 37 for v in x) and list(x) == sorted(set(x)) and 1 <= C <= 7
    m, y = Phi(x, C); j = y.index(C); fb = fibre(y)
    s = A @ np.array(m) ; tight = tuple(int(i) for i in np.nonzero(s == bvec)[0])
    rows.append(dict(n=n, date=dt, t=dt.toordinal(), x=x, C=C, y=y, m=m, j=j, f=len(fb), fib=fb, dup=(C in x),
                     tight=tight, dim=face_dim(tight), feasible=bool((s <= bvec).all()), rid=rid))
out("R2", f"every m in Q ∩ Lambda (sum 36, m >= 0): {all(sum(r['m']) == 36 and min(r['m']) >= 0 for r in rows)} ; every m satisfies all 128 inequalities (m in P_128): {all(r['feasible'] for r in rows)}")
out("R3", f"distinct m: {len({r['m'] for r in rows})} of {N} ; distinct (x, C): {len({(r['x'], r['C']) for r in rows})} ; distinct x: {len({r['x'] for r in rows})}")
ok = sum(Psi_inv(r["m"], r["j"]) == (r["x"], r["C"]) for r in rows)
out("R4", f"Psi^-1(m_n, j_n) = (x_n, C_n): {ok} of {N}")
out("R5", f"fibre sizes f_n: {dict(sorted(collections.Counter(r['f'] for r in rows).items()))}")
out("R6", f"cells j_n: {dict(sorted(collections.Counter(r['j'] for r in rows).items()))}")
out("R7", f"C in x (m in S_dup): {sum(r['dup'] for r in rows)} ; of these with f = 1: {sum(r['dup'] and r['f'] == 1 for r in rows)}")
out("R8", f"L4 check: C not in x  =>  f >= j + 1 : violations {sum((not r['dup']) and r['f'] < r['j'] + 1 for r in rows)} of {sum(not r['dup'] for r in rows)}")
out("R9", f"m with a zero coordinate: {sum(min(r['m']) == 0 for r in rows)} ; S_dup points with no tight facet (would be interior): {sum(r['dup'] and not r['tight'] for r in rows)}")
tc = collections.Counter(len(r["tight"]) for r in rows)
out("R10", f"|F(m_n)| (tight facets) distribution: {dict(sorted(tc.items()))}")
out("R11", f"dim of minimal face distribution: {dict(sorted(collections.Counter(r['dim'] for r in rows).items()))} ; states that are vertices of P_128 (dim 0): {sum(r['dim'] == 0 for r in rows)}")
hit = sorted({i for r in rows for i in r["tight"]})
out("R12", f"facets of P_128 tight at >= 1 state: {len(hit)} of 128")
carriers = collections.Counter(r["tight"] for r in rows)
out("R13", f"distinct carrier faces (distinct tight-facet sets, incl. the interior) among the 1749 states: {len(carriers)}")
cls = collections.Counter("inner boundary (C in x)" if r["dup"] else ("interior" if not r["tight"] else "boundary") for r in rows)
out("R14", f"classes: {dict(cls)}")

# ---------------------------------------------------------------- steps
M = np.array([r["m"] for r in rows], dtype=np.int64); Vn = M[1:] - M[:-1]
out("S1", f"steps N-1 = {len(Vn)} ; every v_n in A_7 (sum of coordinates 0): {bool((Vn.sum(1) == 0).all())}")
tel = Vn.sum(0)
out("S2", f"sum of all step vectors = m_N-1 - m_0 (telescoping): {tel.tolist()} == {(M[-1] - M[0]).tolist()} : {bool((tel == M[-1] - M[0]).all())} ; it is the zero vector: {bool((tel == 0).all())}")
dM = (np.abs(Vn).sum(1) // 2)
out("S3", f"lattice move distance d_M = (1/2)||v_n||_1 : min {dM.min()} max {dM.max()} ; ||v_n||_1 min {np.abs(Vn).sum(1).min()} max {np.abs(Vn).sum(1).max()} ; single lattice edges e_a - e_b: {int((dM == 1).sum())}")
Vd = np.abs(V[:, None, :] - V[None, :, :]).sum(2) // 2
out("S4", f"max d_M over S = max over vertex pairs of P_128 (convexity of the L1 norm): {Vd.max()}")
t = np.array([r["t"] for r in rows]); phi = t % 7; h = t[1:] - t[:-1]
ok = ((h - (phi[1:] - phi[:-1])) % 7 == 0).all()
out("S5", f"h_n+1 ≡ phi_n+1 - phi_n (mod 7) for all {len(h)} steps: {bool(ok)} ; phi_n counts {dict(sorted(collections.Counter(phi.tolist()).items()))} ; h counts {dict(sorted(collections.Counter(h.tolist()).items()))} ; steps with h >= 7: {int((h >= 7).sum())}")
X = np.array([list(r["x"]) for r in rows]); Cc = np.array([r["C"] for r in rows]); Y = np.array([r["y"] for r in rows])
dx = np.abs(X[1:] - X[:-1]).sum(1) + np.abs(Cc[1:] - Cc[:-1]); dy = np.abs(Y[1:] - Y[:-1]).sum(1); Delta = dx - dy
jn = np.array([r["j"] for r in rows]); same = jn[1:] == jn[:-1]
out("S6", f"consecutive steps: Delta = (||dx||_1 + |dC|) - ||dy||_1 >= 0 at all steps: {bool((Delta >= 0).all())} ; Delta distribution {dict(sorted(collections.Counter(Delta.tolist()).items()))}")
out("S7", f"L3: steps with j_n = j_n+1: {int(same.sum())} ; of them with Delta = 0 (isometry): {int((Delta[same] == 0).sum())} ; by cell: {dict(sorted(collections.Counter(jn[:-1][same].tolist()).items()))}")
out("S8", f"steps with j_n != j_n+1: {int((~same).sum())} ; of them Delta = 0: {int((Delta[~same] == 0).sum())} ; Delta > 0: {int((Delta[~same] > 0).sum())}")
# all pairs (Theorem 7 instance)
viol = 0; pairs = 0
for i in range(N - 1):
    a = np.abs(X[i + 1:] - X[i]).sum(1) + np.abs(Cc[i + 1:] - Cc[i]); b = np.abs(Y[i + 1:] - Y[i]).sum(1)
    viol += int((b > a).sum()); pairs += len(a)
out("S9", f"L2 on all pairs of S11: {pairs} pairs (= N(N-1)/2 = {N * (N - 1) // 2}) ; violations of ||dy||_1 <= ||dx||_1 + |dC| : {viol}")
jt = collections.Counter(zip(jn[:-1].tolist(), jn[1:].tolist()))
out("S10", f"cell transitions (j_n, j_n+1): {dict(sorted(jt.items()))}")
ft = collections.Counter((rows[k]['f'], rows[k + 1]['f']) for k in range(N - 1))
out("S11", f"fibre transitions (f_n, f_n+1): {dict(sorted(ft.items()))}")
ct = collections.Counter((len(rows[k]['tight']) > 0, len(rows[k + 1]['tight']) > 0) for k in range(N - 1))
out("S12", f"carrier-face transitions: distinct (F(m_n), F(m_n+1)) pairs: {len({(rows[k]['tight'], rows[k + 1]['tight']) for k in range(N - 1)})} ; nodes used (distinct carrier faces): {len(carriers)}")

# ---------------------------------------------------------------- alternative fibre members shared with other records
alt = []
xs = collections.defaultdict(list)
for r in rows: xs[r["x"]].append(r["n"])
for r in rows:
    for (x2, C2) in r["fib"]:
        if (x2, C2) == (r["x"], r["C"]): continue
        for n2 in xs.get(x2, []):
            if n2 != r["n"]: alt.append((r["n"], n2, x2, C2, rows[n2]["C"]))
out("F1", f"pairs (n, n') where an alternative fibre member (x', C') of m_n has x' = x_n' (n != n'): {len(alt)} ; list: {[(a, b, list(x2), C2, Cn2, rows[a]['rid'], rows[b]['rid']) for a, b, x2, C2, Cn2 in alt]}")

# ---------------------------------------------------------------- S11 closure identities (every partition sums to N or N-1)
LED = []
def ident(name, lhs, rhs):
    LED.append(lhs == rhs); out(f"J{len(LED):02d}", f"{name}: {lhs} = {rhs} : {'PASS' if lhs == rhs else 'FAIL'}")
ident("sum over fibre sizes of #states = N", sum(collections.Counter(r['f'] for r in rows).values()), N)
ident("sum over cells j of #states = N", sum(collections.Counter(r['j'] for r in rows).values()), N)
ident("sum over minimal-face dimensions of #states = N", sum(collections.Counter(r['dim'] for r in rows).values()), N)
ident("sum over |F(m)| classes of #states = N", sum(tc.values()), N)
ident("interior + boundary + inner boundary = N", sum(cls.values()), N)
ident("sum over carrier faces of #states = N", sum(carriers.values()), N)
ident("sum over phi classes of #states = N", sum(collections.Counter(phi.tolist()).values()), N)
ident("sum over h classes of #steps = N - 1", sum(collections.Counter(h.tolist()).values()), N - 1)
ident("sum of the cell-transition matrix = N - 1", sum(jt.values()), N - 1)
ident("sum of the fibre-transition matrix = N - 1", sum(ft.values()), N - 1)
ident("sum over Delta values of #steps = N - 1", sum(collections.Counter(Delta.tolist()).values()), N - 1)
ident("same-cell steps + cell-changing steps = N - 1", int(same.sum()) + int((~same).sum()), N - 1)
ident("isometries (Delta = 0) = same-cell isometries + cell-changing isometries", int((Delta == 0).sum()), int((Delta[same] == 0).sum()) + int((Delta[~same] == 0).sum()))
ident("row sums of the cell-transition matrix = #states with j_n = j (n <= N-2), summed", sum(v for (a, _), v in jt.items()), N - 1)
ident("pairs of S11 = N(N-1)/2", pairs, N * (N - 1) // 2)
ident("C in x states + C not in x states = N", sum(r['dup'] for r in rows) + sum(not r['dup'] for r in rows), N)
ident("telescoping: sum_n v_n = m_N-1 - m_0", tel.tolist(), (M[-1] - M[0]).tolist())
out("JL", f"S11 ledger: {sum(LED)} PASS of {len(LED)}")

# ---------------------------------------------------------------- cross-check against the exact tables printed in v6
txt = v6_b.decode().splitlines()
i0 = txt.index("===== TABLE states (CSV) =====") + 2; i1 = txt.index("===== TABLE transitions (CSV) =====")
st = [l.split(",") for l in txt[i0:i1] if l.strip()]
mm = sum(tuple(map(int, s[7].split())) == rows[k]["m"] and int(s[8]) == rows[k]["j"] and int(s[13]) == rows[k]["f"] for k, s in enumerate(st))
out("X1", f"v6 states table rows {len(st)} ; rows equal to this recomputation in (m, j, f): {mm}")
open(os.path.join(R, "master_synthesis/outputs/recompute_S11_output.txt"), "w").write("\n".join(OUT) + "\n")
