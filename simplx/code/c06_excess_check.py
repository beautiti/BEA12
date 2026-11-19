"""C6. Examination of every (version, kind, field, degree) cell where c01 reported excess > 0 (read from the c01 JSON files).
A relation with excess > 0 is only a CANDIDATE. Falsifiability criterion applied to each candidate:
  1. relations are computed on the first half of the rows (or transitions) only;
  2. each is tested on the second half;
  3. EXPOSURE: a test row exposes a relation only if at least one of its monomial terms is nonzero there.
     A relation that 'survives' with exposure 0 was never tested (vacuous survival).
  4. TRUE EXPOSURE (fibre criterion): a test row tests a static relation P only if P is not identically zero on the whole
     fibre {(s', C, w) : s' in Delta} of that row (s' over all residues mod p; for p <= 5 every residue vector of s
     occurs in Delta because 6(p-1) <= 31). For a dynamic relation Phi(b) - Phi(a) = k the pair is exposed unless Phi is
     constant on both fibres with the right difference.
  5. MDL (counting code lengths, no probability): bits saved = sum over truly exposed test rows of log2(|fibre| / |allowed|);
     cost of the relation = (#terms) * (log2(#basis) + log2(p-1)) + log2 p. Law only if saved - cost > 0.
"""
from itertools import product as _prod
import json
from math import log2
from lib import *
from alg import kernel_mod, monomials, eval_monomials

d = load()
s11 = d[d.segment == "S11"].reset_index(drop=True)
A, C, _ = arrays(s11)
s = gaps_of(A, 37)
wd = s11.wd.to_numpy()
n = len(s11)
out("=== C6 CHECK OF EVERY CANDIDATE RELATION FROM C1 ===")
cells = []
for ver in ("V1", "V2"):
    for kind in ("static", "dynamic"):
        res = json.load(open(os.path.join(ROOT, "outputs", f"c01_poly_{ver}_{kind}.json")))
        for r in res:
            if r["excess"] is None or r["excess"] > 0:
                cells.append((ver, kind, r["p"], r["d"], r["excess"]))
out(f"cells with excess > 0 (or undetermined) in c01: {len(cells)}: {cells}")
summary = []
for ver, kind, p, deg, exc in cells:
    if ver == "V1":
        keep = (wd == 1) | (wd == 5)
        w = np.where(wd == 5, 1, 0)
        wvals = 2
    else:
        keep = np.ones(n, bool)
        w = wd
        wvals = 7
    P8 = np.column_stack([s[:, :6], C, w])
    caps = [min(min(p, 32) - 1, 7)] * 6 + [min(p, 7) - 1, min(p, wvals) - 1]
    mons = monomials(8, deg, caps)
    if kind == "static":
        X = P8[keep]
        E = eval_monomials(X, mons, p)
    else:
        idx = np.where(keep[:-1] & keep[1:])[0]
        Ea = eval_monomials(P8[idx], mons[1:], p)
        Eb = eval_monomials(P8[idx + 1], mons[1:], p)
        E = np.column_stack([(Eb - Ea) % p, np.ones(len(idx), dtype=np.int64)])
    h = len(E) // 2
    K = kernel_mod(E[:h], p)
    test = E[h:]
    assert 6 * (p - 1) <= 31            # every residue vector of s occurs in Delta
    grid = np.array(list(_prod(range(p), repeat=6)), dtype=np.int64)
    G = len(grid)
    if kind == "static":
        test_pts = X[h:]
    else:
        test_a, test_b = P8[idx[h:]], P8[idx[h:] + 1]
    surv, exposed, laws = 0, 0, 0
    examples = []
    for v in K:
        if not ((test @ v) % p == 0).all():
            continue
        surv += 1
        nzc = np.nonzero(v)[0]
        cost = len(nzc) * (log2(len(v)) + log2(max(p - 1, 2))) + log2(p)
        fib = {}

        def fibre_vals(cv, wv):
            key = (cv % p, wv % p)
            if key not in fib:
                V = np.column_stack([grid, np.full(G, cv), np.full(G, wv)])
                if kind == "static":
                    fib[key] = (eval_monomials(V, mons, p) @ v) % p
                else:
                    fib[key] = (eval_monomials(V, mons[1:], p) @ v[:-1]) % p
            return fib[key]
        saved, ex_rows = 0.0, 0
        if kind == "static":
            for r in test_pts:
                fv = fibre_vals(int(r[6]), int(r[7]))
                zeros = int((fv == 0).sum())
                if zeros < G:
                    ex_rows += 1
                    saved += log2(G / zeros)
        else:
            kconst = (-int(v[-1])) % p
            for a_, b_ in zip(test_a, test_b):
                fa = fibre_vals(int(a_[6]), int(a_[7]))
                fb = fibre_vals(int(b_[6]), int(b_[7]))
                ca = np.bincount(fa, minlength=p)
                cb = np.bincount(fb, minlength=p)
                ok = sum(int(ca[x]) * int(cb[(x + kconst) % p]) for x in range(p))
                if ok < G * G:
                    ex_rows += 1
                    saved += log2(G * G / ok)
        if ex_rows > 0:
            exposed += 1
        gain = saved - cost
        if ex_rows > 0 and gain > 0:
            laws += 1
        if len(examples) < 3:
            examples.append((ex_rows, round(saved, 3), round(cost, 3), round(gain, 3),
                             [(int(v[j]), (mons if kind == "static" else mons[1:] + [(0,) * 8])[j]) for j in nzc][:6]))
    out(f"{ver} {kind} F_{p} d={deg}: excess {exc}; relations from first half: {len(K)}; survive second half: {surv}; "
        f"truly exposed survivors: {exposed}; survivors with MDL gain > 0: {laws}")
    for ex in examples:
        out(f"    survivor: exposed test rows {ex[0]}, bits saved {ex[1]}, cost {ex[2]}, gain {ex[3]}; terms {ex[4]}")
    summary.append((ver, kind, p, deg, len(K), surv, exposed, laws))
out("")
tot_exposed = sum(x[6] for x in summary)
tot_laws = sum(x[7] for x in summary)
out(f">> כל {len(summary)} התאים שבהם c01 דיווח excess > 0 נבדקו במבחן הפרכה מחוץ למדגם (חישוב על החצי הראשון, בדיקה על השני, עם מדד חשיפה).")
out(">> " + "; ".join(f"{a} {b} F_{p} d={dg}: {k_} קשרים, שרדו {s_}, נחשפו באמת {e_}, עם רווח MDL חיובי {l_}" for a, b, p, dg, k_, s_, e_, l_ in summary) + ".")
out(f">> קשרים ששרדו ונחשפו באמת (קריטריון הסיב): {tot_exposed}. מתוכם עם רווח MDL חיובי (חוק לפי MDL): {tot_laws}.")
out(">> " + ("לכן אין חוק פולינומי: כל קשר שנמצא נשבר מחוץ למדגם, או שרד בלי להיבדק, או שאינו חוסך יותר ביטים ממה שעולה לתאר אותו."
             if tot_laws == 0 else "יש קשרים שעוברים את כל המבחנים; הם מודפסים למעלה ודורשים בחינה נוספת."))
