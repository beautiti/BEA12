"""C1. Polynomial / affine relations of degree d = 1..7 in the 8 free members of the system p = (s0..s5, C, w)
(s6 = 31 - (s0+..+s5) is not free, so it is not a separate member).

  static : P(p_t) = 0 for every observed point                          (a relation the points satisfy)
  dynamic: Phi(p_{t+1}) - Phi(p_t) = k for every observed transition      (weighted conservation / constant drift;
           the user's example sum w_i s_i == k (mod m) is the degree-1 case)

Fields: every prime p <= 53 (covers F_37, F_41, F_43, F_47, F_53 of the table) and Q (computed as F_P for two large primes P).

Separation of TAUTOLOGY from LAW (non-triviality criterion), all computed:
  * basis: monomials of total degree <= d with per-variable caps so that no monomial combination vanishes on all of D
           (cap_v = (number of distinct residues of variable v on D) - 1, and <= p-1). This removes the identities of the
           representation (w^2 = w, prod (C-j) = 0, Fermat x^p = x) from the search.
  * rank_D: rank of the basis on D. Proven full by: product structure D = Delta x [7] x W, Vandermonde on the C and w grids,
           and the s-part checked COMPUTATIONALLY on the sub-lattice {r : r_i <= p-1, sum r <= 9} of Delta (printed).
  * k_dist: number of distinct observed points (or transitions) modulo p.
  * generic rank = min(k_dist, rank_D): the rank that k distinct points of D in general position have.
  * excess = generic rank - data rank. excess > 0  <=> the data satisfies a relation that is NOT forced by D and NOT forced by
           counting (= a candidate law). excess = 0 <=> every relation found is forced (interpolation / dimension count).
Usage: c01_poly.py V1|V2 static|dynamic   (V1: w in {Tue=0, Sat=1}, 1517 points;  V2: w = weekday 0..6, all 1749 points)
"""
import json, sys, time
from lib import *
from alg import rank_mod, monomials, eval_monomials, BIGP, primes_upto

ver, kind = sys.argv[1], sys.argv[2]
DMAX = 7
d = load()
s11 = d[d.segment == "S11"].reset_index(drop=True)
A, C, _ = arrays(s11)
s = gaps_of(A, 37)
wd = s11.wd.to_numpy()
if ver == "V1":
    keep = (wd == 1) | (wd == 5)
    w = np.where(wd == 5, 1, 0)
    wvals = 2
else:
    keep = np.ones(len(s11), bool)
    w = wd.copy()
    wvals = 7
P8 = np.column_stack([s[:, :6], C, w])          # members: s0..s5, C, w
out(f"=== C1 POLYNOMIAL RELATIONS, version {ver}, kind {kind} ===")
out(f"points with w defined: {int(keep.sum())}; members: s0,s1,s2,s3,s4,s5,C,w (8)")
if kind == "static":
    rows_int = P8[keep]
else:
    idx = np.where(keep[:-1] & keep[1:])[0]
    rows_int = (P8[idx], P8[idx + 1])
    out(f"transitions with both ends defined: {len(idx)}")

fields = primes_upto(53) + list(BIGP)
res = []
out("(dynamic: 'rank_D' column = min(rank on DxD, rank of the transition-graph matrix, #vertices+1); 'distinct rows' = distinct transitions mod p)")
out("field | d | basis size | s-part rank on sub-lattice (= #s-monomials?) | rank_D | distinct rows mod p | data rank | generic rank | excess | seconds")
for p in fields:
    nres_s = min(p, 32)                      # s takes values 0..31
    nres_C = min(p, 7)                       # C takes 1..7
    nres_w = min(p, wvals)
    caps = [min(nres_s - 1, DMAX)] * 6 + [nres_C - 1, nres_w - 1]
    # s-part check on the sub-lattice {r in [0, nres_s-1]^6, sum r <= 9} (inside Delta since 9 <= 31)
    smons = monomials(6, DMAX, caps[:6])
    rng = range(min(nres_s, 10))
    R = np.array([r for r in __import__("itertools").product(rng, repeat=6) if sum(r) <= 9])
    srank = rank_mod(eval_monomials(R, smons, p), p)
    s_full = srank == len(smons)
    for deg in range(1, DMAX + 1):
        t0 = time.time()
        mons = monomials(8, deg, caps)
        B = len(mons)
        rankD = B if s_full else None
        if kind == "static":
            red = np.array(rows_int) % p
            kdist = len({tuple(r) for r in red})
            M = eval_monomials(rows_int, mons, p)
            cols_D = B
        else:
            a, b = rows_int
            Ma = eval_monomials(a, mons[1:], p)
            Mb = eval_monomials(b, mons[1:], p)
            M = np.column_stack([(Mb - Ma) % p, np.ones(len(a), dtype=np.int64)])
            kdist = len({tuple(x) + tuple(y) for x, y in zip(a % p, b % p)})
            cols_D = B                       # (B-1) difference columns + 1 constant column
            rankD = cols_D if s_full else None
            # rows of M factor through the transition graph: row = (e_b - e_a, 1) in (vertex space) + 1.
            # rank of that graph matrix bounds the rank of ANY evaluation, so the generic rank is
            # min(rank(graph matrix), min(#vertices, B-1) + 1, B).
            verts = {}
            for x in list(map(tuple, a % p)) + list(map(tuple, b % p)):
                verts.setdefault(x, len(verts))
            Gm = np.zeros((len(a), len(verts) + 1), dtype=np.int64)
            for i, (x, y) in enumerate(zip(map(tuple, a % p), map(tuple, b % p))):
                Gm[i, verts[y]] += 1
                Gm[i, verts[x]] -= 1
                Gm[i, -1] = 1
            if deg == 1:
                grank = rank_mod(Gm, p)
            if rankD is not None:
                rankD = min(rankD, grank, min(len(verts), B - 1) + 1)
        r = rank_mod(M, p)
        gen = min(kdist, rankD) if rankD is not None else None
        exc = (gen - r) if gen is not None else None
        dt_ = time.time() - t0
        out(f"F_{p} | {deg} | {B} | {srank}/{len(smons)} | {rankD} | {kdist} | {r} | {gen} | {exc} | {dt_:.1f}")
        res.append(dict(p=p, d=deg, basis=B, s_full=bool(s_full), rankD=rankD, kdist=kdist, rank=int(r), generic=gen, excess=exc))
json.dump(res, open(os.path.join(ROOT, "outputs", f"c01_poly_{ver}_{kind}.json"), "w"), indent=0)
q = [x for x in res if x["p"] in BIGP]
agree = all(q[i]["rank"] == q[i + DMAX]["rank"] for i in range(DMAX))
out(f"Q-rank: the two large primes agree at every degree: {agree}")
pos = [x for x in res if x["excess"] is None or x["excess"] > 0]
out("")
name = "קשרים סטטיים P(p) = 0" if kind == "static" else "קשרי שימור Φ(p_(t+1)) − Φ(p_t) = k"
out(f">> {name}, {ver}, ממעלה 1 עד 7 ב־8 האיברים (s₀..s₅, C, w), מעל כל F_p עם p ≤ 53 ומעל Q: "
    f"נבדקו {len(res)} צירופים (שדה, מעלה).")
out(f">> צירופים עם קשר אמיתי (excess > 0, כלומר קשר שאינו נובע מהגדרת D ואינו נובע מספירת ממדים): {len(pos)}"
    + (": " + "; ".join(f"F_{x['p']} d={x['d']} excess={x['excess']}" for x in pos) if pos else "."))
forced = [x for x in res if x["excess"] == 0 and x["basis"] > x["kdist"]]
out(f">> צירופים שבהם קיימים קשרים רק מכוח ספירה (בסיס > מספר נקודות שונות, ולכן כל אוסף נקודות מקיים אותם; טאוטולוגיה של אלגברה לינארית): {len(forced)}.")
out(f">> בדיקת Q בשני ראשוניים גדולים: התאמה בכל המעלות: {yn(agree)}.")
