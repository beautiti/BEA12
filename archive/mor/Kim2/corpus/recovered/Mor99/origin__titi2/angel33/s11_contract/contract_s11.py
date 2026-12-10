#!/usr/bin/env python3
# =====================================================================================================================
# contract_s11.py  —  LOCKED SCRIPT for the closed contract  CONTRACT_SPEC.md  (S11 only: N_A = 37, K = 7).
# Status when written: NOT RUN. Written for external review before any computation.
#
# Usage (one computation per call; each call writes its own outputs and ends its main output with "DONE"):
#   python3 contract_s11.py comp1
#   python3 contract_s11.py comp2
#   python3 contract_s11.py comp3
#   python3 contract_s11.py comp4
#   python3 contract_s11.py comp5 --lag 0
#   python3 contract_s11.py comp5 --lag 400
#   python3 contract_s11.py comp5cmp
# Every call first verifies the SHA-256 of every input against SHA256SUMS_INPUTS and aborts on any mismatch.
# No time limit, no timeout, no solver budget anywhere in this file. Random numbers are not used anywhere.
# =====================================================================================================================
import sys, os, csv, json, hashlib, argparse, datetime as dt, itertools as it, collections as co
from math import gcd, comb
from fractions import Fraction
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
INP = os.path.join(HERE, "inputs")
OUT = os.path.join(HERE, "outputs")
F_DATA = os.path.join(INP, "stage2_colex_formal.csv")
F_CLASS = os.path.join(INP, "p1_record_class.csv")
F_FACETS = os.path.join(INP, "P128_facets.csv")
F_CONES = os.path.join(INP, "04_cones.json")
NA, K = 37, 7                      # S11 parameters (contract §1)
SUM_M = NA - 1                     # Σ m = 36
DAY = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
N0_WF = 100                        # first step of the expanding walk-forward (contract §7.3)
MIN_SUPPORT = 20                   # minimum number of past triggered steps before a rule is active (contract §7.4)
BURN_IN = 100                      # thresholds θ are the deciles of each feature on records [0, BURN_IN) (contract §7.4)

# ------------------------------------------------------------------ integrity (contract §2)
def verify_inputs():
    sums = {}
    with open(os.path.join(HERE, "SHA256SUMS_INPUTS")) as fh:
        for line in fh:
            h, name = line.split()
            sums[name] = h
    for name, h in sums.items():
        with open(os.path.join(HERE, name), "rb") as fh:
            got = hashlib.sha256(fh.read()).hexdigest()
        if got != h:
            sys.exit(f"ABORT: sha256 mismatch for {name}: expected {h}, got {got}")

def out(path, text, mode="a"):
    with open(path, mode, encoding="utf-8") as fh:
        fh.write(text + "\n")

# ------------------------------------------------------------------ loading and definitions (contract §3)
def load_all():
    rows = list(csv.DictReader(open(F_DATA, encoding="utf-8")))
    return rows

def m_vec(x_sorted, c):
    """m = gaps of the 7-multiset y = sort(x ∪ {C}): (y1-1, y2-y1, ..., y7-y6, NA-y7), Σ m = NA-1."""
    y = sorted(list(x_sorted) + [c])
    return [y[0] - 1] + [y[i] - y[i - 1] for i in range(1, 7)] + [NA - y[6]]

def colex_rank(x_sorted):
    return sum(comb(v - 1, k + 1) for k, v in enumerate(x_sorted))

def load_s11():
    rows = load_all()
    idx = [n for n, r in enumerate(rows) if r["segment"] == "S11"]
    D = [dt.date.fromisoformat(rows[n]["date"]) for n in idx]
    X = np.array([sorted(int(rows[n][k]) for k in ("Q", "W", "E", "R", "T", "y")) for n in idx], dtype=np.int16)
    C = np.array([int(rows[n]["Abc"]) for n in idx], dtype=np.int16)
    ID = [int(rows[n]["id"]) for n in idx]
    M = np.array([m_vec(X[i], int(C[i])) for i in range(len(idx))], dtype=np.int16)
    J = (X < C[:, None]).sum(1).astype(np.int16)
    return rows, idx, D, X, C, ID, M, J

def week_classes(D):
    """Record class inside the Hebrew week, version B (week = civil Saturday..Friday). Nominal days in S11: Tue(1), Sat(5).
    In each week: a record on a nominal day is 'regular'; the other records, in date order, are 'replaced' for as many
    nominal slots of that week as have no record, and 'added' after that."""
    wk = lambda d: d - dt.timedelta(days=(d.weekday() + 2) % 7)
    weeks = co.OrderedDict()
    for i, d in enumerate(D):
        weeks.setdefault(wk(d), []).append(i)
    cls = [None] * len(D)
    for w, ms in weeks.items():
        present = {D[i].weekday() for i in ms if D[i].weekday() in (1, 5)}
        missing = 2 - len(present)
        off = [i for i in ms if D[i].weekday() not in (1, 5)]
        for i in ms:
            if D[i].weekday() in (1, 5):
                cls[i] = "regular"
        for r, i in enumerate(off):
            cls[i] = "replaced" if r < missing else "added"
    return cls

def transition_kind(D, i):
    a, b, h = D[i].weekday(), D[i + 1].weekday(), (D[i + 1] - D[i]).days
    return "nominal" if ((a == 1 and b == 5 and h == 4) or (a == 5 and b == 1 and h == 3)) else "shifted"

def facets():
    A = np.loadtxt(F_FACETS, delimiter=",", skiprows=1, dtype=np.int64)
    return A[:, :7], A[:, 7]

def state_space():
    """D(S11): all 6-subsets of [1..37] times C in [1..7] = 16,273,488 states. Returns X (n,6) int8, C (n,) int8."""
    comb6 = np.array(list(it.combinations(range(1, NA + 1), 6)), dtype=np.int8)
    XX = np.repeat(comb6, K, axis=0)
    CC = np.tile(np.arange(1, K + 1, dtype=np.int8), len(comb6))
    return XX, CC

def m_of_space(XX, CC):
    y = np.sort(np.concatenate([XX, CC[:, None]], axis=1).astype(np.int16), axis=1)
    m = np.empty((len(y), 8), dtype=np.int8)
    m[:, 0] = y[:, 0] - 1
    m[:, 1:7] = np.diff(y, axis=1)
    m[:, 7] = NA - y[:, 6]
    return m

def tight_and_violations(m7, Af, bf, chunk=400000):
    nT = np.zeros(len(m7), dtype=np.int16); viol = 0
    for s in range(0, len(m7), chunk):
        v = m7[s:s + chunk].astype(np.int64) @ Af.T
        viol += int((v > bf).sum()); nT[s:s + chunk] = (v == bf).sum(1)
    return nT, viol

def entering_cones():
    """Cone constraints that enter (contract §5.4): only the parts listed in 'entering_decision' of 04_cones.json that carry an
    H-representation. Each H row [b, a1..a7] (cdd format) means b + a·v >= 0 for v = m_{n+1} - m_n (first 7 coordinates)."""
    d = json.load(open(F_CONES, encoding="utf-8"))
    enter = set(d.get("entering_decision", []))
    cones = {}
    for p in d["parts"]:
        if p["part"] in enter and p.get("H_rep"):
            cones[p["part"]] = np.array([[float(Fraction(x)) for x in row] for row in p["H_rep"]])
    return cones

def cone_part(D, i):
    a, b, h = D[i].weekday(), D[i + 1].weekday(), (D[i + 1] - D[i]).days
    if h // 7 >= 1:
        return "q>=1"
    name = f"{DAY[a]}->{DAY[b]}|0"
    return name if name in ("Sat->Tue|0", "Tue->Sat|0", "Tue->Thu|0", "Thu->Sat|0") else "other q=0"

# ------------------------------------------------------------------ comp1 (contract §4)
def comp1():
    o = os.path.join(OUT, "comp1_out.txt"); out(o, "COMPUTATION 1 — input integrity and S11 extraction", "w")
    rows = load_all()
    bad = []
    for n, r in enumerate(rows):
        raw = [int(r[k]) for k in ("Q", "W", "E", "R", "T", "y")]; na = int(r["N_A"])
        if not (all(raw[i] < raw[i + 1] for i in range(5)) and all(i + 1 <= raw[i] <= na - 6 + i + 1 for i in range(6))):
            bad.append((n, r["date"], r["id"], r["segment"], raw))
    out(o, f"rows failing the raw ascending-chain & law-range check: {len(bad)}")
    for n, d, i, s, raw in bad:
        srt = sorted(raw); ok = all(k + 1 <= v <= int(rows[n]["N_A"]) - 6 + k + 1 for k, v in enumerate(srt))
        out(o, f"  row_index={n} date={d} id={i} regime={s} in_S11={s == 'S11'} raw={raw} sorted={srt} sorted_passes_law={ok}")
    _, idx, D, X, C, ID, M, J = load_s11()
    out(o, f"S11 records={len(idx)} first={D[0]} last={D[-1]} N_A={set(rows[n]['N_A'] for n in idx)} K={set(rows[n]['K'] for n in idx)}")
    cls = week_classes(D)
    ref = dict(l.split(",") for l in open(F_CLASS, encoding="utf-8").read().split("\n") if l)
    agree = sum(1 for i in range(len(idx)) if ref[str(ID[i])] == cls[i])
    out(o, f"record classes (version B week): {dict(co.Counter(cls))} | agreement with p1_record_class.csv: {agree}/{len(idx)}")
    kinds = [transition_kind(D, i) for i in range(len(idx) - 1)]
    sub = ["nominal" if kinds[i] == "nominal" else "shifted->" + cls[i + 1] for i in range(len(idx) - 1)]
    stops = [i for i in range(len(idx) - 1) if (D[i + 1] - D[i]).days >= 7]
    out(o, f"transition kinds: {dict(co.Counter(kinds))} | shifted split by class of record n+1: {dict(co.Counter(s for s in sub if s.startswith('shifted')))}")
    out(o, f"external stops (h>=7): {len(stops)} -> {[(str(D[i]), str(D[i+1]), (D[i+1]-D[i]).days, sub[i]) for i in stops]}")
    with open(os.path.join(OUT, "s11_transitions.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["n", "date_n", "date_n1", "id_n", "id_n1", "phi_n", "phi_n1", "h", "kind", "subclass", "stop", "class_n1"] + [f"m{c}_n" for c in range(8)] + [f"m{c}_n1" for c in range(8)] + ["C_n", "C_n1", "j_n", "j_n1"])
        for i in range(len(idx) - 1):
            w.writerow([i, D[i], D[i + 1], ID[i], ID[i + 1], D[i].weekday(), D[i + 1].weekday(), (D[i + 1] - D[i]).days, kinds[i], sub[i], int(i in stops), cls[i + 1]]
                       + M[i].tolist() + M[i + 1].tolist() + [int(C[i]), int(C[i + 1]), int(J[i]), int(J[i + 1])])
    out(o, "DONE")

# ------------------------------------------------------------------ comp2 (contract §5)
def comp2():
    o = os.path.join(OUT, "comp2_out.txt"); out(o, "COMPUTATION 2 — exact |F(m_n)| on every S11 step", "w")
    _, idx, D, X, C, ID, M, J = load_s11(); N = len(idx)
    XX, CC = state_space(); MD = m_of_space(XX, CC); Af, bf = facets()
    jD = (XX < CC[:, None]).sum(1)
    out(o, f"|D| = {len(XX)}")
    nTD, violD = tight_and_violations(MD[:, :7], Af, bf)
    out(o, f"C1 (P128 ∩ Λ): states of D violating any of the 128 inequalities = {violD}")
    c2 = XX[:, 3] >= CC
    out(o, f"C2 (C <= x4, equivalently j <= 3): keeps {int(c2.sum())}")
    s_j1 = np.cumsum(MD.astype(np.int16), axis=1)  # Σ_{i=1}^{j+1} m_i  = y_{j+1} - 1 = C - 1
    user_expr = s_j1[np.arange(len(MD)), jD] <= 6
    out(o, f"C2' (user formula Σ_(i=1..j+1) m_i <= 6): keeps {int(user_expr.sum())} | equals 'C <= 7' on all states: {bool(((s_j1[np.arange(len(MD)), jD]) == (CC - 1)).all())}")
    # C3 — empirical envelope, two variants (contract §5.3)
    unseen = {k: sorted(set(range(k + 1, NA - 6 + k + 2)) - set(X[:, k].tolist())) for k in range(6)}
    env_in = np.ones(len(XX), dtype=bool)
    for k in range(6):
        if unseen[k]:
            env_in &= ~np.isin(XX[:, k], unseen[k])
    out(o, f"C3-in-sample (values never seen in S11 records 0..1748, per coordinate): unseen={unseen} -> keeps {int(env_in.sum())}")
    cones = entering_cones()
    out(o, f"C4-cones entering (04_cones.json 'entering_decision' with H-rep): {sorted(cones)} (empty => no cone constraint)")
    Fstatic = c2 & env_in
    j3 = Fstatic & (jD == 3)
    rows_out = []
    for i in range(N - 1):
        F = Fstatic.copy()
        if J[i] == 3:
            F &= ~(jD == 3)                         # C4-j-rule: j_n = 3  =>  j_{n+1} != 3
        part = cone_part(D, i)
        if part in cones:
            v = MD[:, :7].astype(np.float64) - M[i, :7]
            H = cones[part]; F &= ((H[:, :1].T + v @ H[:, 1:].T) >= -1e-9).all(1)
        size = int(F.sum())
        hit = np.where((XX == X[i + 1]).all(1) & (CC == C[i + 1]))[0][0]
        # expanding (past-only) envelope variant: values seen in records 0..i
        env_past = np.ones(len(XX), dtype=bool)
        for k in range(6):
            seen = set(X[:i + 1, k].tolist()); notseen = sorted(set(range(k + 1, NA - 6 + k + 2)) - seen)
            if notseen: env_past &= ~np.isin(XX[:, k], notseen)
        Fp = c2 & env_past
        if J[i] == 3: Fp &= ~(jD == 3)
        if part in cones:
            Fp &= ((H[:, :1].T + v @ H[:, 1:].T) >= -1e-9).all(1)
        rows_out.append((i, size, int(F[hit]), int(Fp.sum()), int(Fp[hit])))
    with open(os.path.join(OUT, "comp2_F_sizes.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(["n", "F_in_sample", "truth_in_F_in_sample", "F_past_only_envelope", "truth_in_F_past_only"])
        w.writerows(rows_out)
    a = np.array([r[1] for r in rows_out]); b = np.array([r[3] for r in rows_out])
    out(o, f"|F| in-sample variant: min={a.min()} median={int(np.median(a))} max={a.max()} | steps with |F|<=100: {(a<=100).sum()} | <=10: {(a<=10).sum()} | truth inside: {sum(r[2] for r in rows_out)}/{N-1} (in-sample: guaranteed by construction)")
    out(o, f"|F| past-only envelope variant: min={b.min()} median={int(np.median(b))} max={b.max()} | truth inside: {sum(r[4] for r in rows_out)}/{N-1}")
    out(o, "DONE")

# ------------------------------------------------------------------ comp3 (contract §6)
def comp3():
    o = os.path.join(OUT, "comp3_out.txt"); out(o, "COMPUTATION 3 — true m_{n+1} against the uniform distribution on F(m_n)", "w")
    _, idx, D, X, C, ID, M, J = load_s11(); N = len(idx)
    XX, CC = state_space(); MD = m_of_space(XX, CC); Af, bf = facets(); jD = (XX < CC[:, None]).sum(1)
    unseen = {k: sorted(set(range(k + 1, NA - 6 + k + 2)) - set(X[:, k].tolist())) for k in range(6)}
    F0 = XX[:, 3] >= CC
    for k in range(6):
        if unseen[k]: F0 &= ~np.isin(XX[:, k], unseen[k])
    MF = MD[F0].astype(np.int16); jF = jD[F0]; nTF, _ = tight_and_violations(MF[:, :7], Af, bf)
    nTo, _ = tight_and_violations(M[:, :7], Af, bf)
    cls = week_classes(D); kinds = [transition_kind(D, i) for i in range(N - 1)]
    sub = ["nominal" if kinds[i] == "nominal" else "shifted->" + cls[i + 1] for i in range(N - 1)]
    def midrank(vals, v):
        return (float((vals < v).sum()) + 0.5 * float((vals == v).sum())) / len(vals)
    with open(os.path.join(OUT, "comp3_per_step.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["n", "subclass", "nT_n", "F_size", "L1_step", "pct_L1_step", "L1_to_centroid", "pct_L1_to_centroid", "nT_n1", "pct_nT_n1", "tight_facets_n", "n1_strictly_inside_all", "share_F_strictly_inside_all"])
        for i in range(N - 1):
            mask = np.ones(len(MF), dtype=bool) if J[i] != 3 else (jF != 3)
            Fm = MF[mask]; cen = Fm.mean(0)
            dF = np.abs(Fm - M[i]).sum(1); dobs = int(np.abs(M[i + 1].astype(np.int16) - M[i]).sum())
            dc = np.abs(Fm - cen).sum(1); dco = float(np.abs(M[i + 1] - cen).sum())
            tf = np.where((M[i, :7].astype(np.int64) @ Af.T) == bf)[0]
            if len(tf):
                obs_in = int(((M[i + 1, :7].astype(np.int64) @ Af[tf].T) < bf[tf]).all())
                ref = float(((Fm[:, :7].astype(np.int64) @ Af[tf].T) < bf[tf]).all(1).mean())
            else:
                obs_in, ref = "", ""
            w.writerow([i, sub[i], int(nTo[i]), int(mask.sum()), dobs, midrank(dF, dobs), dco, midrank(dc, dco), int(nTo[i + 1]), midrank(nTF[mask], nTo[i + 1]), len(tf), obs_in, ref])
    rows = list(csv.DictReader(open(os.path.join(OUT, "comp3_per_step.csv"), encoding="utf-8")))
    def deciles(sel, col):
        c = co.Counter(min(int(float(r[col]) * 10), 9) for r in rows if sel(r)); return [c[b] for b in range(10)]
    for col in ("pct_L1_step", "pct_L1_to_centroid"):
        out(o, f"{col} deciles, all steps: {deciles(lambda r: True, col)}")
        out(o, f"{col} deciles, nT_n=0: {deciles(lambda r: r['nT_n']=='0', col)} | nT_n>0: {deciles(lambda r: r['nT_n']!='0', col)}")
        for s in sorted(set(r["subclass"] for r in rows)):
            out(o, f"{col} deciles, {s}: {deciles(lambda r, s=s: r['subclass']==s, col)}")
    obsT = co.Counter(int(nTo[i + 1]) for i in range(N - 1)); refT = co.Counter(nTF.tolist())
    out(o, "nT(m_{n+1}) observed vs F0 share scaled to 1,748: " + str({k: (obsT[k], round(refT[k] * (N - 1) / len(MF), 1)) for k in sorted(set(obsT) | {k for k in refT if refT[k] * (N - 1) / len(MF) >= 0.5})}))
    e = [r for r in rows if r["tight_facets_n"] != "0"]
    out(o, f"edge steps (nT_n>0): {len(e)} | m_(n+1) strictly inside all facets tight at m_n: {sum(int(r['n1_strictly_inside_all']) for r in e)} | reference Σ share: {sum(float(r['share_F_strictly_inside_all']) for r in e):.1f}")
    out(o, "DONE")

# ------------------------------------------------------------------ comp4 (contract §7.0)
def lattice_invariants(vecs):
    def egcd(a, b):
        x0, x1, y0, y1 = 1, 0, 0, 1
        while b: q, a, b = a // b, b, a % b; x0, x1 = x1, x0 - q * x1; y0, y1 = y1, y0 - q * y1
        return x0, y0
    piv = {}
    for v in vecs:
        v = [int(t) for t in v]
        for c in range(len(v)):
            if v[c] == 0: continue
            if c not in piv:
                if v[c] < 0: v = [-t for t in v]
                piv[c] = v; break
            b = piv[c]; a, bb = b[c], v[c]; g = gcd(a, bb); x0, y0 = egcd(a, bb)
            nb = [x0 * s + y0 * t for s, t in zip(b, v)]; nv = [(a // g) * t - (bb // g) * s for s, t in zip(b, v)]
            if nb[c] < 0: nb = [-t for t in nb]
            piv[c] = nb; v = nv
    basis = [piv[c] for c in sorted(piv)]; r = len(basis)
    def det(Mx):
        Mx = [[Fraction(x) for x in row] for row in Mx]; n = len(Mx); d = Fraction(1)
        for c in range(n):
            p = next((k for k in range(c, n) if Mx[k][c] != 0), None)
            if p is None: return 0
            if p != c: Mx[c], Mx[p] = Mx[p], Mx[c]; d = -d
            d *= Mx[c][c]
            for k in range(c + 1, n):
                f = Mx[k][c] / Mx[c][c]; Mx[k] = [a - f * b for a, b in zip(Mx[k], Mx[c])]
        return int(d)
    dk = [1]
    for k in range(1, r + 1):
        g = 0
        for rs in it.combinations(range(r), k):
            for cs in it.combinations(range(len(basis[0])), k):
                g = gcd(g, det([[basis[a][b] for b in cs] for a in rs]))
                if g == dk[-1]: break
            if g == dk[-1]: break
        dk.append(g)
    return r, [dk[k] // dk[k - 1] for k in range(1, r + 1)]

def comp4():
    o = os.path.join(OUT, "comp4_out.txt"); out(o, "COMPUTATION 4 — Δm by subclass", "w")
    _, idx, D, X, C, ID, M, J = load_s11(); N = len(idx)
    cls = week_classes(D); kinds = [transition_kind(D, i) for i in range(N - 1)]
    sub = ["nominal" if kinds[i] == "nominal" else "shifted->" + cls[i + 1] for i in range(N - 1)]
    stop = [(D[i + 1] - D[i]).days >= 7 for i in range(N - 1)]
    dm = (M[1:].astype(np.int64) - M[:-1])
    groups = co.OrderedDict()
    for g in ("nominal", "shifted->regular", "shifted->added", "shifted->replaced"):
        groups[g] = [i for i in range(N - 1) if sub[i] == g and not stop[i]]
    groups["external stops (h>=7)"] = [i for i in range(N - 1) if stop[i]]
    lo = dm[groups["nominal"]].min(0); hi = dm[groups["nominal"]].max(0)
    for g, ix in groups.items():
        if not ix: out(o, f"{g}: 0"); continue
        v = dm[ix]; r, inv = lattice_invariants(v.tolist()) if len(ix) >= 2 else (None, None)
        L1 = np.abs(v).sum(1); outside = int(((v < lo) | (v > hi)).any(1).sum())
        out(o, f"{g}: n={len(ix)} lattice rank={r} invariant factors={inv} ΣΔm=0 on all={bool((v.sum(1)==0).all())} L1 min/median/max={L1.min()}/{float(np.median(L1))}/{L1.max()} coord min={v.min(0).tolist()} max={v.max(0).tolist()} outside nominal box={outside}")
    out(o, "DONE")

# ------------------------------------------------------------------ comp5 (contract §7)
def build_features(D, X, C, M, J, lag, rows_all, idx):
    """Features of record r use only records <= r (before the lag shift). With lag > 0 every feature array is circularly
    shifted inside S11 by 'lag' records (control: the feature attached to record r is the one of record r-lag)."""
    N = len(D); feats = {}
    cs = np.vstack([np.zeros((1, 8)), np.cumsum(M, 0)]); cj = np.vstack([np.zeros((1, 4)), np.cumsum(np.eye(4)[J], 0)])
    E = np.array([int(C[i]) in set(X[i].tolist()) for i in range(N)]); ce = np.concatenate([[0], np.cumsum(E)])
    for k in range(2, 101):
        valid = np.array([r - k + 1 >= 0 for r in range(N)])
        for c in range(8): feats[f"W{k}_m{c}"] = np.where(valid, np.array([cs[r + 1, c] - cs[max(0, r + 1 - k), c] for r in range(N)]), np.nan)
        for q in range(4): feats[f"W{k}_j{q}"] = np.where(valid, np.array([cj[r + 1, q] - cj[max(0, r + 1 - k), q] for r in range(N)]), np.nan)
        feats[f"W{k}_edge"] = np.where(valid, np.array([ce[r + 1] - ce[max(0, r + 1 - k)] for r in range(N)]), np.nan)
    U = M / SUM_M; cu = np.vstack([np.zeros((1, 8)), np.cumsum(U, 0)])
    for k in (10, 30, 50, 100):                                         # S11-only normalised moving average
        valid = np.array([r - k + 1 >= 0 for r in range(N)])
        for c in range(8): feats[f"U{k}_u{c}"] = np.where(valid, np.array([(cu[r + 1, c] - cu[r + 1 - k, c]) / k if r - k + 1 >= 0 else 0 for r in range(N)]), np.nan)
    # MERGED variant (contract §7.2, labelled; crosses regimes — root problem 4, kept because requested)
    NAa = np.array([int(r["N_A"]) for r in rows_all]); XA = [sorted(int(r[k]) for k in ("Q", "W", "E", "R", "T", "y")) for r in rows_all]
    CA = [int(r["Abc"]) for r in rows_all]
    def mv(x, c, na):
        y = sorted(list(x) + [c]); return [y[0] - 1] + [y[i] - y[i - 1] for i in range(1, 7)] + [na - y[6]]
    UA = np.array([mv(XA[n], CA[n], NAa[n]) for n in range(len(rows_all))], dtype=float) / (NAa[:, None] - 1)
    cua = np.vstack([np.zeros((1, 8)), np.cumsum(UA, 0)])
    for k in (10, 30, 50, 100):
        for c in range(8): feats[f"MERGED_U{k}_u{c}"] = np.array([(cua[g + 1, c] - cua[g + 1 - k, c]) / k for g in idx])
    S = [set(X[r].tolist()) for r in range(N)]
    feats["X_ov1"] = np.array([np.nan] + [len(S[r] & S[r - 1]) for r in range(1, N)])
    if lag:
        for name in list(feats): feats[name] = np.roll(feats[name], lag)
    return feats

TARGETS = [f"m{c}" for c in range(8)] + ["C", "j", "rank", "ov1", "ov5", "ov10"]

def target_values(X, C, M, J):
    N = len(X); S = [set(X[r].tolist()) for r in range(N)]
    T = {f"m{c}": M[:, c].astype(float) for c in range(8)}
    T["C"] = C.astype(float); T["j"] = J.astype(float)
    T["rank"] = np.array([colex_rank(X[r].tolist()) for r in range(N)], dtype=float)
    def ovk(r, k):
        if r - k < 0: return np.nan
        u = set().union(*S[r - k:r]); return len(S[r] & u)
    T["ov1"] = np.array([ovk(r, 1) for r in range(N)], dtype=float)      # |x_r ∩ x_{r-1}|  (target of record r = n+1)
    T["ov5"] = np.array([ovk(r, 5) for r in range(N)], dtype=float)      # |x_r ∩ ∪_{t=r-5}^{r-1} x_t|
    T["ov10"] = np.array([ovk(r, 10) for r in range(N)], dtype=float)
    return T

def comp5(lag):
    tag = f"lag{lag}"; o = os.path.join(OUT, f"comp5_{tag}_out.txt")
    out(o, f"COMPUTATION 5 — expanding walk-forward, joint intersection, LAG={lag}", "w")
    rows_all, idx, D, X, C, ID, M, J = load_s11(); N = len(idx)
    feats = build_features(D, X, C, M, J, lag, rows_all, idx); T = target_values(X, C, M, J)
    fn = sorted(feats); FE = np.vstack([feats[f] for f in fn])                     # (nF, N)
    out(o, f"features={len(fn)} targets={TARGETS} steps n={N0_WF}..{N-2} ({N-1-N0_WF} steps)")
    # thresholds: deciles 10..90 of each feature on records [0, BURN_IN) (past-only, fixed) — contract §7.4
    TH = np.array([np.nanquantile(FE[f, :BURN_IN], np.linspace(0.1, 0.9, 9)) if np.isfinite(FE[f, :BURN_IN]).sum() >= 10 else np.full(9, np.nan) for f in range(len(fn))])
    nF, nT = len(fn), len(TARGETS); TV = np.vstack([T[t] for t in TARGETS])            # (nT, N)
    # rule key = (feature f, decile q, direction d∈{ge,le}, target t, side s∈{upper,lower})
    shape = (nF, 9, 2, nT, 2)
    bound = np.full(shape, np.nan); support = np.zeros((nF, 9, 2), dtype=np.int64)
    alive = np.ones(shape, dtype=bool); trig_count = np.zeros(shape, dtype=np.int64); viol_count = np.zeros(shape, dtype=np.int64)
    first_kill = np.full(shape, -1, dtype=np.int64)
    unc_max = np.full(nT, -np.inf); unc_min = np.full(nT, np.inf)
    # state space for the joint intersection: D ∩ (C <= x4) = 16,263,286 states (contract §7.5)
    XX, CC = state_space(); base = XX[:, 3] >= CC; XX = XX[base]; CC = CC[base]
    MD = m_of_space(XX, CC)
    cand = {f"m{c}": MD[:, c] for c in range(8)}; cand["C"] = CC; cand["j"] = (XX < CC[:, None]).sum(1).astype(np.int8)
    rk = np.zeros(len(XX), dtype=np.int64)
    for k in range(6): rk += np.array([comb(max(v - 1, 0), k + 1) for v in range(0, NA + 1)], dtype=np.int64)[XX[:, k]]
    cand["rank"] = rk
    def ov_cand(r_hist, k):                                    # overlap of every candidate with ∪ of last k records up to r_hist
        mem = np.zeros(NA + 1, dtype=np.int8)
        for t in range(r_hist - k + 1, r_hist + 1):
            mem[X[t]] = 1
        return mem[XX].sum(1)
    def cond_matrix(i):                                         # (nF, 9, 2): rule condition at record i
        v = FE[:, i][:, None]
        ge = (v >= TH) & np.isfinite(v) & np.isfinite(TH); le = (v <= TH) & np.isfinite(v) & np.isfinite(TH)
        return np.stack([ge, le], axis=2)
    # warm-up: accumulate past pairs (i, i+1) for i < N0_WF without testing
    def absorb(i):                                              # add pair (record i features, record i+1 target) to the past
        cm = cond_matrix(i); tv = TV[:, i + 1]; ok = np.isfinite(tv)
        support[cm] += 1
        for t in range(nT):
            if not ok[t]: continue
            b_up = bound[:, :, :, t, 0]; b_lo = bound[:, :, :, t, 1]
            bound[:, :, :, t, 0] = np.where(cm, np.fmax(b_up, tv[t]), b_up)
            bound[:, :, :, t, 1] = np.where(cm, np.fmin(b_lo, tv[t]), b_lo)
        unc_max[ok] = np.maximum(unc_max[ok], tv[ok]); unc_min[ok] = np.minimum(unc_min[ok], tv[ok])
    for i in range(0, N0_WF):
        absorb(i)
    step_rows = []
    for n in range(N0_WF, N - 1):
        cm = cond_matrix(n)                                     # rules triggered at step n (features of record n)
        active = (support >= MIN_SUPPORT)[:, :, :, None, None] & np.isfinite(bound)
        tighter = np.zeros(shape, dtype=bool)
        tighter[..., 0] = bound[..., 0] < unc_max[None, None, None, :]
        tighter[..., 1] = bound[..., 1] > unc_min[None, None, None, :]
        live = active & tighter & alive & cm[:, :, :, None, None]
        tv = TV[:, n + 1]
        # joint intersection of all live rules (alive before step n) — contract §7.5
        F = np.ones(len(XX), dtype=bool); any_rule = False
        for t, name in enumerate(TARGETS):
            up = bound[..., t, 0][live[..., t, 0]]; lo = bound[..., t, 1][live[..., t, 1]]
            if up.size == 0 and lo.size == 0: continue
            any_rule = True
            if name in ("ov1", "ov5", "ov10"):
                kk = {"ov1": 1, "ov5": 5, "ov10": 10}[name]
                if n - kk + 1 < 0: continue
                vals = ov_cand(n, kk)
            else:
                vals = cand[name]
            if up.size: F &= vals <= up.min()
            if lo.size: F &= vals >= lo.max()
        size = int(F.sum())
        hit = np.where((XX == X[n + 1]).all(1) & (CC == C[n + 1]))[0]
        truth_in = int(F[hit[0]]) if hit.size else 0
        # violations of live rules at this step, then kill (a rule violated once is not a hard constraint) — contract §7.4
        fin = np.isfinite(tv)
        v_up = live[..., 0] & (tv[None, None, None, :] > bound[..., 0]) & fin[None, None, None, :]
        v_lo = live[..., 1] & (tv[None, None, None, :] < bound[..., 1]) & fin[None, None, None, :]
        viol = np.stack([v_up, v_lo], axis=-1)
        trig_count += live; viol_count += viol
        newly = viol & alive; first_kill[newly] = n; alive &= ~viol
        step_rows.append((n, int(live.sum()), size, truth_in, int(viol.sum())))
        absorb(n)                                               # only now the pair (n, n+1) becomes past
    with open(os.path.join(OUT, f"comp5_{tag}_steps.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(["n", "live_rules", "F_intersect_size", "truth_in_F", "violations_this_step"]); w.writerows(step_rows)
    with open(os.path.join(OUT, f"comp5_{tag}_rules.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(["feature", "decile", "direction", "target", "side", "triggered", "violations", "alive_at_end", "first_violation_step"])
        for f, q, d, t, s in zip(*np.nonzero(trig_count > 0)):
            w.writerow([fn[f], q + 1, ("ge", "le")[d], TARGETS[t], ("upper", "lower")[s], int(trig_count[f, q, d, t, s]), int(viol_count[f, q, d, t, s]), int(alive[f, q, d, t, s]), int(first_kill[f, q, d, t, s])])
    sz = np.array([r[2] for r in step_rows]); tin = np.array([r[3] for r in step_rows])
    out(o, f"steps={len(step_rows)} | truth inside F_intersect: {int(tin.sum())}/{len(step_rows)} | |F_intersect| min/median/max = {sz.min()}/{int(np.median(sz))}/{sz.max()} (out of {len(XX)})")
    out(o, f"rules ever triggered: {int((trig_count>0).sum())} | never violated while live: {int(((trig_count>0)&(viol_count==0)).sum())}")
    last = [r for r in step_rows if r[0] >= int(round(N * 2 / 3)) - 1]
    out(o, f"view restricted to the last third (n >= {int(round(N*2/3))-1}): steps={len(last)} truth inside={sum(r[3] for r in last)} median |F|={int(np.median([r[2] for r in last]))}")
    out(o, "DONE")

def comp5cmp():
    o = os.path.join(OUT, "comp5_compare_out.txt"); out(o, "COMPUTATION 5 — LAG=0 versus LAG=400 (contract §7.6)", "w")
    res = {}
    for lag in (0, 400):
        rows = list(csv.DictReader(open(os.path.join(OUT, f"comp5_lag{lag}_steps.csv"), encoding="utf-8")))
        tin = sum(int(r["truth_in_F"]) for r in rows); sz = [int(r["F_intersect_size"]) for r in rows]
        res[lag] = (tin, len(rows), int(np.median(sz)))
        out(o, f"LAG={lag}: containment {tin}/{len(rows)} | median |F_intersect| = {res[lag][2]}")
    real = res[0][0] == res[0][1] and (res[400][0] < res[400][1] or res[0][2] < res[400][2])
    out(o, f"decision rule (contract §7.6): constraint family is real iff LAG=0 containment = 100% AND (LAG=400 containment < 100% OR median |F| LAG=0 < LAG=400) -> {real}")
    out(o, "DONE")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("what"); ap.add_argument("--lag", type=int, default=0); a = ap.parse_args()
    verify_inputs(); os.makedirs(OUT, exist_ok=True)
    jobs = {"comp1": comp1, "comp2": comp2, "comp3": comp3, "comp4": comp4, "comp5": lambda: comp5(a.lag), "comp5cmp": comp5cmp}
    if a.what not in jobs: sys.exit(f"unknown computation {a.what}; allowed: {sorted(jobs)}")
    jobs[a.what]()
