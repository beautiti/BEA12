"""C6. Examination of every (version, kind, field, degree) cell where c01 reported excess > 0 (read from the c01 JSON files).
A relation with excess > 0 is only a CANDIDATE. Falsifiability criterion applied to each candidate:
  1. relations are computed on the first half of the rows (or transitions) only;
  2. each is tested on the second half;
  3. EXPOSURE: a test row exposes a relation only if at least one of its monomial terms is nonzero there.
     A relation that 'survives' with exposure 0 was never tested (vacuous survival).
  A candidate law = survives the test half AND has exposure > 0 on the test half AND is not supported on a single fibre
  of a coordinate (checked: the decoded factor in w is printed for inspection).
"""
import json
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
    surv, exposed = 0, 0
    examples = []
    for v in K:
        if ((test @ v) % p == 0).all():
            surv += 1
            nzc = np.nonzero(v)[0]
            expo = int(((test[:, nzc] % p) != 0).any(1).sum())
            if expo > 0:
                exposed += 1
                if len(examples) < 2:
                    examples.append([(int(v[j]), (mons if kind == "static" else mons[1:] + [(0,) * 8])[j]) for j in nzc][:8])
    out(f"{ver} {kind} F_{p} d={deg}: excess {exc}; relations from first half: {len(K)}; survive second half: {surv}; "
        f"survive WITH exposure > 0: {exposed}")
    for ex in examples:
        out(f"    exposed survivor (coef, exponents of s0..s5,C,w): {ex}")
    summary.append((ver, kind, p, deg, len(K), surv, exposed))
out("")
tot_exposed = sum(x[6] for x in summary)
out(f">> כל {len(summary)} התאים שבהם c01 דיווח excess > 0 נבדקו במבחן הפרכה מחוץ למדגם (חישוב על החצי הראשון, בדיקה על השני, עם מדד חשיפה).")
out(">> " + "; ".join(f"{a} {b} F_{p} d={dg}: {k_} קשרים, שרדו {s_}, שרדו עם חשיפה > 0: {e_}" for a, b, p, dg, k_, s_, e_ in summary) + ".")
out(f">> קשרים ששרדו ונבדקו בפועל (חשיפה > 0): {tot_exposed}. "
    + ("לכן אין חוק פולינומי: כל הקשרים שנמצאו נשברים מחוץ למדגם, או ששרדו רק בלי שנבדקו (תמיכה בסיב דליל, כמו יום שישי היחיד)."
       if tot_exposed == 0 else "יש קשרים ששרדו ונחשפו; הם מודפסים למעלה ודורשים בחינה."))
