"""Q8. The lattice structure of the simplex on D (S11): geometric lattice, move graph, order lattice, and D as a product."""
from itertools import combinations
from lib import *

d = load()
s11 = d[d.segment == "S11"].reset_index(drop=True)
A, C, _ = arrays(s11)
n = len(s11)
out("=== Q8 LATTICE STRUCTURE ===")
Cart = 2 * np.eye(6, dtype=int) - np.eye(6, k=1, dtype=int) - np.eye(6, k=-1, dtype=int)
det = int(round(np.linalg.det(Cart)))
out("affine lattice {s in Z^7: sum = 31} = (31,0,..,0) + A6; Gram matrix of basis e_i - e_(i+1):")
out(Cart)
out("det =", det, "; dimension =", 6)
P = np.array(list(combinations(range(1, 38), 6)), dtype=np.int16)
G = gaps_of(P, 37)
z = (G > 0).sum(1)
faces = {k: (int((z == k).sum()), comb(7, k) * comb(30, k - 1)) for k in range(1, 8)}
out("points by number z of nonzero coordinates (brute force, formula C(7,z)C(30,z-1)):", faces)
E = int((6 * z).sum()) // 2
out(f"move graph s -> s+e_i-e_j: degree 6z(s); edges {E:,}; formula 21*C(36,6) = {21*comb(36,6):,}")
iu, ju = np.triu_indices(n, 1)
mn = np.minimum(A[iu], A[ju]); mx = np.maximum(A[iu], A[ju])
closed = bool((np.diff(mn, axis=1) > 0).all() and (np.diff(mx, axis=1) > 0).all())
out(f"order x<=y componentwise; meet/join = min/max; closed on all {len(iu):,} observed pairs: {closed}")
Q = np.array(list(combinations(range(1, 11), 6)))
bad = 0
for a in Q:
    lhs = np.minimum(a, np.maximum(Q[:, None, :], Q[None, :, :]))
    rhs = np.maximum(np.minimum(a, Q[:, None, :]), np.minimum(a, Q[None, :, :]))
    bad += int((lhs != rhs).any(-1).sum())
out(f"distributivity exhaustive on L(6,4) ({len(Q)**3:,} triples): violations {bad}")
colex = np.array([sum(comb(int(v) - 1, k + 1) for k, v in enumerate(r)) for r in A])
ab = (A[iu] <= A[ju]).all(1); ba = (A[ju] <= A[iu]).all(1)
ext = bool(((colex[iu] <= colex[ju]) | ~ab).all() and ((colex[ju] <= colex[iu]) | ~ba).all())
out("colex rank is a linear extension of the order (observed comparable pairs):", ext, "; comparable pairs:", int((ab | ba).sum()))
sizeL = comb(37, 6)
out(f"|L(6,31)| = {sizeL:,}; |L x chain(7)| = {sizeL*7:,}; two copies (W) = {sizeL*14:,}")
out("")
out(f">> Δ הוא קבוצת נקודות השריג של הסימפלקס 31·Δ₆: קוסט של סריג השורשים A₆, ממד 6, det(Gram) = {det}, "
    f"{faces[1][0]} קודקודים, {faces[7][0]:,} נקודות פנימיות; גרף הצעדים s → s + e_i − e_j עם {E:,} קשתות.")
out(f">> מבנה הסדר: x ≤ y רכיב־רכיב הוא הסריג הדיסטריבוטיבי L(6,31) (|L| = {sizeL:,}), meet/join = min/max "
    f"(סגור על כל הזוגות הנצפים: {yn(closed)}; דיסטריבוטיביות: {bad} הפרות); דירוג colex הוא הרחבה לינארית שלו ({yn(ext)}).")
out(f">> על D = Δ × [7] × W: רק Δ הוא סריג סימפלקס. [7] היא שרשרת, W קבוצה של 2 נקודות בלי סדר. "
    f"לכן D = שני עותקים זרים של L(6,31) × שרשרת(7), כל אחד בגודל {sizeL*7:,}, סה״כ {sizeL*14:,}.")
