"""C4. Proof or refutation of homomesy: the average of a statistic g over EVERY orbit of f equals the global average of g on Delta.
Exact integer arithmetic throughout (Fractions), exhaustive over Delta.
  (a) global averages of the statistics on Delta (all 2,324,784 points) and on [7] for C.
  (b) for the two candidate maps with known orbits, Row and rho (C3), the orbit average of g on all 62,832 orbits.
  (c) the observed map f: its orbit is known only along the observed segment. A homomesy statement needs complete orbits;
      the segment is closed only if a state repeats. Computed: repetition, and the exact segment average vs the global one."""
from fractions import Fraction as Fr
from itertools import combinations
from lib import *

d = load()
s11 = d[d.segment == "S11"].reset_index(drop=True)
A, C, _ = arrays(s11)
wd = s11.wd.to_numpy()
n = len(s11)
out("=== C4 HOMOMESY ===")


def stats(X):
    S = gaps_of(X, 37)
    lam = (X - np.arange(1, 7)).sum(1)
    st = {f"s{i}": S[:, i] for i in range(7)}
    st["|lambda| = sum(x_k - k)"] = lam
    st["z = #nonzero s"] = (S > 0).sum(1)
    st["sum x"] = X.sum(1)
    st["[s0 = 0]"] = (S[:, 0] == 0).astype(int)
    st["s0*s6"] = S[:, 0] * S[:, 6]
    return st


XA = np.array(list(combinations(range(1, 38), 6)), dtype=np.int64)
N = len(XA)
G = stats(XA)
glob = {k: Fr(int(v.sum()), N) for k, v in G.items()}
out(f"global averages on Delta (|Delta| = {N:,}):")
for k, v in glob.items():
    out(f"   {k}: {v} = {float(v):.6f}")
out(f"   C on [7]: {Fr(sum(range(1, 8)), 7)}")


def x_to_lam(X):
    return (X - np.arange(1, 7))[:, ::-1].copy()


def lam_to_x(L):
    return L[:, ::-1] + np.arange(1, 7)


def row_direct(L, b=31):
    add = np.zeros_like(L, dtype=bool)
    add[:, 0] = L[:, 0] < b
    add[:, 1:] = (L[:, 1:] < b) & (L[:, :-1] > L[:, 1:])
    val = np.where(add, L + 1, 0)
    return np.maximum.accumulate(val[:, ::-1], axis=1)[:, ::-1]


maps = {"Row": lambda X: lam_to_x(row_direct(x_to_lam(X))),
        "rho": lambda X: np.sort(np.where(X == 37, 1, X + 1), axis=1)}
homo = {}
for name, F in maps.items():
    acc = {k: np.zeros(N, dtype=np.int64) for k in G}
    cur = XA.copy()
    for _ in range(37):              # every orbit has length 37 (C3)
        st = stats(cur)
        for k in G:
            acc[k] += st[k]
        cur = F(cur)
    back = bool((cur == XA).all())
    for k in G:
        # orbit average = acc/37 ; homomesic iff acc/37 == global for every point (exact: acc*N == 37*total)
        ok = bool((acc[k] * N == 37 * int(G[k].sum())).all())
        homo[(name, k)] = ok
    out(f"{name}: F^37 = id on all of Delta: {back}; homomesic statistics: "
        f"{[k for k in G if homo[(name, k)]]}; not homomesic: {[k for k in G if not homo[(name, k)]]}")

out("\n--- (c) the observed f ---")
full = [tuple(A[t].tolist()) + (int(C[t]),) for t in range(n)]
closed = len(set(full)) < n
out(f"distinct states in the S11 segment: {len(set(full))} of {n}; segment closes into an orbit (a repeat): {closed}")
Gs = stats(A)
diffs = {}
for k in G:
    seg = Fr(int(Gs[k].sum()), n)
    diffs[k] = seg - glob[k]
    out(f"   {k}: segment average {seg} ({float(seg):.6f}); global {float(glob[k]):.6f}; exact difference {diffs[k]} ({float(diffs[k]):+.6f}); equal: {diffs[k] == 0}")
segC = Fr(int(C.sum()), n)
out(f"   C: segment average {segC} ({float(segC):.6f}); global 4; equal: {segC == 4}")
for wname, wv in (("Tue fibre", 1), ("Sat fibre", 5)):
    m = wd == wv
    out(f"   {wname}: s0 average {Fr(int(gaps_of(A[m],37)[:,0].sum()), int(m.sum()))} vs global {glob['s0']}")
neq = sum(1 for v in diffs.values() if v != 0)
out("")
out(f">> עבור Row ו־ρ (המסלולים ידועים, 62,832 מסלולים באורך 37) ההומומסיה הוכחה או הופרכה לכל סטטיסטיקה במיצוי: "
    f"הומומסיות תחת Row: {[k for k in G if homo[('Row', k)]]}; תחת ρ: {[k for k in G if homo[('rho', k)]]}.")
out(f">> עבור f הנצפית: אי אפשר להכריע. הומומסיה היא טענה על מסלולים שלמים, והמקטע הנצפה אינו נסגר למסלול "
    f"({len(set(full))} מצבים שונים מתוך {n}, אין חזרה).")
out(f">> הבדיקה היחידה האפשרית, ממוצע המקטע מול הממוצע הגלובלי על Δ: שונים בדיוק ב־{neq} מתוך {len(diffs)} סטטיסטיקות "
    "(ההפרשים המדויקים כשברים מודפסים למעלה). לכן הטענה 'ממוצע המסלול = הממוצע הגלובלי בדיוק' אינה מתקיימת על המקטע הנצפה.")
