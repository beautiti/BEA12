"""C2. Weighted affine relations of degree 1 over Z, for EVERY modulus m at once (Smith invariants).
  static : sum_i a_i v_i == k (mod m) for all observed points
  dynamic: sum_i a_i (v_i(t+1) - v_i(t)) == k (mod m) for all observed transitions   (weighted conservation law)
Matrix rows: [v_1..v_r, 1] (static) or [dv_1..dv_r, 1] (dynamic). A solution (a, -k) mod m.
Number of solutions mod m = m^(cols-rank) * prod_i gcd(d_i, m), d_i = invariant factors.
TAUTOLOGY vs LAW: the same count is computed for a generating set of D (resp. D x D). A law exists for modulus m
iff count_data(m) > count_D(m). Member sets:
  M7  : s0..s6                 (the user's example: sum w_i s_i == k mod m, w not a multiple of 1)
  M8  : s0..s5, C, w           (the 8 free members)
  M9  : s0..s6, C, w           (all members, including the dependent s6)
Versions V1 (w in {0,1}, Tue/Sat rows) and V2 (w = weekday 0..6, all rows)."""
from math import gcd
from lib import *
from alg import smith_invariants, kernel_mod

d = load()
s11 = d[d.segment == "S11"].reset_index(drop=True)
A, C, _ = arrays(s11)
s = gaps_of(A, 37)
wd = s11.wd.to_numpy()
out("=== C2 MODULAR AFFINE RELATIONS OF DEGREE 1 (ALL MODULI) ===")


def count(inv, rank, cols, m):
    c = m ** (cols - rank)
    for x in inv:
        c *= gcd(x, m)
    return c


def D_generators(cols_fn, wvals):
    """points of D whose integer span (affine) equals the span of all of D: s = 31e0 and 31e0 - e0 + ej, C in {1,2}, w in two values"""
    pts = []
    base = [31, 0, 0, 0, 0, 0, 0]
    S = [base] + [[30 if i == 0 else (1 if i == j else 0) for i in range(7)] for j in range(1, 7)]
    for sv in S:
        for cv in (1, 2):
            for wv in wvals:
                pts.append(cols_fn(np.array(sv), cv, wv))
    return pts


sets = {
    "M7": lambda sv, cv, wv: list(sv[:7]),
    "M8": lambda sv, cv, wv: list(sv[:6]) + [cv, wv],
    "M9": lambda sv, cv, wv: list(sv[:7]) + [cv, wv],
}
mods = list(range(2, 61))
laws = []
for ver in ("V1", "V2"):
    if ver == "V1":
        keep = (wd == 1) | (wd == 5)
        w = np.where(wd == 5, 1, 0)
        wv = (0, 1)
    else:
        keep = np.ones(len(s11), bool)
        w = wd
        wv = (0, 1)        # weekday values differ by 1 -> same span
    for nm, fn in sets.items():
        pts = [fn(s[t], int(C[t]), int(w[t])) for t in range(len(s11)) if keep[t]]
        gens = D_generators(fn, wv)
        for kind in ("static", "dynamic"):
            if kind == "static":
                R = [p + [1] for p in pts]
                RD = [g + [1] for g in gens]
            else:
                idx = [t for t in range(len(s11) - 1) if keep[t] and keep[t + 1]]
                R = [[x - y for x, y in zip(fn(s[t + 1], int(C[t + 1]), int(w[t + 1])), fn(s[t], int(C[t]), int(w[t])))] + [1] for t in idx]
                RD = [[x - y for x, y in zip(g2, g1)] + [1] for g1 in gens for g2 in gens]
            inv, r, cols = smith_invariants(R)
            invD, rD, colsD = smith_invariants(RD)
            diff = [m for m in mods if count(inv, r, cols, m) > count(invD, rD, colsD, m)]
            out(f"{ver} {nm} {kind}: rows {len(R)}, cols {cols}; data rank {r}, invariants {inv}; "
                f"D rank {rD}, invariants {invD}; moduli 2..60 with a relation beyond D: {diff}")
            if kind == "static" and nm == "M7":
                out(f"   tautology check: relation (1,...,1 | -31) i.e. sum s_i = 31 holds on D: rank deficiency of D = {colsD - rD}")
            allm = (inv == invD) and (r == rD) and (cols == colsD)
            if (colsD - rD) > 0:
                kD = kernel_mod(np.array(RD), 2147483647)
                P_ = 2147483647
                kv = []
                for v in kD:
                    f0 = next(int(x) for x in v if x)
                    iv = pow(f0, P_ - 2, P_)
                    kv.append([(int(x) * iv) % P_ if (int(x) * iv) % P_ < 2**30 else (int(x) * iv) % P_ - P_ for x in v])
                out(f"   kernel of D over Q (relations true on ALL of D = tautologies): {kv}")
            out(f"   identical invariants and rank for data and D -> no extra relation for EVERY modulus m: {allm}")
            laws.append((ver, nm, kind, diff, allm))
out("")
nl = sum(1 for x in laws if x[3] or not x[4])
alln = all(x[4] for x in laws)
out(f">> נבדקו {len(laws)} מערכות (V1/V2 × M7/M8/M9 × סטטי/שימור) לכל מודולוס m = 2..60 ובפועל לכל m (אינווריאנטים של סמית).")
out(f">> מערכות שבהן קיים קשר אפיני ממעלה 1 שאינו נובע מהגדרת D, כמו Σ w_i s_i ≡ k (mod m) עם w שאינו כפולה של 1: {nl}"
    + (": " + "; ".join(f"{a} {b} {c} m∈{dd}" for a, b, c, dd, _ in laws if dd) if nl else "."))
out(f">> בכל {len(laws)} המערכות האינווריאנטים והדרגה של הנתונים זהים לאלה של D, ולכן אין קשר כזה לאף מודולוס m (לא רק 2..60): {yn(alln)}.")
out(">> הקשרים שכן מתקיימים בנתונים הם בדיוק גרעין D שמודפס למעלה (Σs = 31 סטטית, ΣΔs = 0 דינמית), כלומר טאוטולוגיות של הסימפלקס.")
