"""C5. The four formal criteria, computed for every claim and question.
 K1 non-triviality & falsifiability : does the claim hold on ALL of D (then it is an identity of the representation =
                                      tautology), and what fraction of D (or D x D) would falsify it?
 K2 level set & indeterminacy        : for a law constraining f, the set L(p) of successors it allows; bits it determines
                                      = log2(|D| / |L(p)|). Indeterminacy of f given the data = log2 #maps consistent.
 K3 minimum description length       : code length (bits) of the observed transitions: L0 = sum log2|D| (index in a fixed
                                      enumeration, no probability); L_law = L(law) + sum log2|L(p_t)| + exceptions.
                                      Gain = L0 - L_law; a law must have gain > 0. L(law) = bits of its integer parameters.
 K4 invariance under change of coordinates: the claim's truth value / count is recomputed after every lattice
                                      automorphism of Delta (5040 permutations of s) and after the reflection x -> 38-x.
"""
import json, os
from itertools import permutations, product
from math import log2, lgamma, log
from lib import *
from alg import rank_mod, monomials, eval_monomials

d = load()
s11 = d[d.segment == "S11"].reset_index(drop=True)
A, C, merge = arrays(s11)
S = gaps_of(A, 37)
wd = s11.wd.to_numpy()
n = len(s11)
T = n - 1
Delta = comb(37, 6)
D7 = Delta * 7
D14 = Delta * 14
L0 = T * log2(D7)
out("=== C5 FORMAL CRITERIA ===")
out(f"|Delta| = {Delta:,}; |Delta x [7]| = {D7:,}; |Delta x [7] x W| = {D14:,}; transitions T = {T}")
out(f"K3 baseline L0 = T * log2|Delta x [7]| = {L0:.3f} bits")


def log2comb(a, b):
    return (lgamma(a + 1) - lgamma(b + 1) - lgamma(a - b + 1)) / log(2)


rows = []

from itertools import combinations as _cmb
XA = np.array(list(_cmb(range(1, 38), 6)), dtype=np.int64)
SA = gaps_of(XA, 37)
# ---- claim T1: sum s = 31, checked on every point of Delta ----
viol_T1 = int((SA.sum(1) != 31).sum())
lev_T1 = int((SA.sum(1) == 31).sum())
inv_T1 = all(int((S[:, list(pp)].sum(1) != 31).sum()) == 0 for pp in permutations(range(7)))   # on all observed points
rows.append(("T1 Σs = 31 (א2)", f"{int((S.sum(1)==31).sum())}/{n}", f"violations on all of Delta: {viol_T1}", f"{viol_T1}/{Delta}",
             f"level set = {lev_T1:,} = |Delta| -> {log2(Delta/lev_T1):.3f} bits", f"gain {T*log2(Delta/lev_T1):.3f}",
             f"holds on the data after all 5040 S7 maps: {inv_T1}"))

# ---- claim T2: C in [7], checked on every value of the factor [7] of D ----
Cd = np.arange(1, 8)
viol_T2 = int((~((Cd >= 1) & (Cd <= 7))).sum())
rows.append(("T2 C ∈ [7]", f"{int(((C>=1)&(C<=7)).sum())}/{n}", f"violations on D: {viol_T2} (K := max C)", f"{viol_T2}/7",
             f"{log2(7/7):.3f} bits", f"gain {T*log2(7/7):.3f}", "invariant under relabelling C"))

# ---- claim E1: w alternates (A3) ----
inw = (wd == 1) | (wd == 5)
both = inw[:-1] & inw[1:]
flip = ((wd[:-1] == 1) & (wd[1:] == 5)) | ((wd[:-1] == 5) & (wd[1:] == 1))
held = int((both & flip).sum())
exc = int((~(both & flip)).sum())
# MDL on the w coordinate only (W has 2 values on defined steps; with 7 weekdays as the honest alphabet): baseline T*log2(7)
L0w = T * log2(7)
Llaw = 1 + log2comb(T, exc) + exc * log2(7) + 0      # 1 bit: which day starts; exception positions; exception values
out(f"E1 w-bar law: holds on {held} of {T} transitions; exceptions {exc}")
out(f"   K3 on the time coordinate: baseline T*log2(7) = {L0w:.3f} bits; with law = {Llaw:.3f} bits; gain = {L0w-Llaw:.3f} bits")
WW = [(a, b) for a in (0, 1) for b in (0, 1)]
fWW = sum(1 for a, b in WW if b != 1 - a)
rows.append(("E1 w → w̄ (א3)", f"{held}/{T}", "not on all D x D (falsifiable)", f"{fWW}/{len(WW)} of W x W", f"{log2(len(WW)/(len(WW)-fWW)):.3f} bit per step on w", f"gain {L0w-Llaw:.3f} on w; law FAILS on {exc} steps", "invariant under Tue<->Sat relabel"))

# ---- claim E2: every observation lies in D = Delta x [7] x W (A1) ----
rows.append(("E2 p ∈ Δ×[7]×W (א1)", f"{int(inw.sum())}/{n}", "falsifiable", f"{7-2}/7 of weekdays", "-", "-", "invariant"))

# ---- claim E3: f is a function of (s,C) (closure R3 / determinism) ----
distinct_inputs = len({tuple(S[t]) + (int(C[t]),) for t in range(T)})
ind_bits = (D7 - distinct_inputs) * log2(D7)
out(f"E3 determinism of f on Delta x [7]: distinct inputs {distinct_inputs} of {T}; repeated inputs 0 -> no test case")
out(f"   K2 indeterminacy: maps Delta x [7] -> Delta x [7] consistent with the data = |D|^(|D| - {distinct_inputs}); log2 = {ind_bits:.6e} bits")
out(f"   K3 lookup-table description of f on the observed inputs = {distinct_inputs} * log2|D| = {distinct_inputs*log2(D7):.3f} bits = L0 -> gain 0")
rows.append(("E3 f פונקציה של (s,C)", f"{distinct_inputs} inputs, 0 repeats", "unfalsifiable on these data", "0 (no repeated input)",
             f"log2 #consistent maps = {ind_bits:.3e}", "gain 0.000 (lookup = data)", "invariant"))

# ---- claim E4: C_{t+1} = h(C_t) ----
Tm = np.zeros((7, 7), int)
for a, b in zip(C[:-1], C[1:]):
    Tm[a - 1, b - 1] += 1
best_h = int(Tm.max(1).sum())
out(f"E4 C_(t+1) = h(C_t): the best function h satisfies {best_h} of {T} transitions")
L0c = T * log2(7)
Lh = 7 * log2(7) + log2comb(T, T - best_h) + (T - best_h) * log2(7)
out(f"   K3 on C: baseline {L0c:.3f}; best h + exceptions {Lh:.3f}; gain {L0c-Lh:.3f}")
rows.append(("E4 C_(t+1) = h(C_t) (סגירות R4)", f"best h: {best_h}/{T}", "falsifiable", f"{7*6}/{7*7} of [7]x[7]", f"log2 7 = {log2(7):.3f} bits per step", f"gain {L0c-Lh:.3f}", "invariant under relabelling C"))

# ---- the user's example: weighted conservation sum a_i s_i == k (mod m), a not a multiple of 1; exhaustive over a ----
dS = (S[1:] - S[:-1])
out("E5 weighted conservation sum a_i s_i == k (mod m): exhaustive over all a in (Z/m)^7, a not == c*1:")
best_overall = {}
for m in (2, 3, 5, 7):
    best = 0
    besta = None
    dm = dS % m
    for a in product(range(m), repeat=7):
        if len(set(a)) == 1:
            continue
        v = (dm @ np.array(a)) % m
        cnt = np.bincount(v, minlength=m).max()
        if cnt > best:
            best, besta = int(cnt), a
    # level set of one such invariant on Delta (exact count, all points)
    best_overall[m] = (best, besta)
    out(f"   m={m}: vectors tested {m**7 - m}; best one holds on {best} of {T} transitions (a = {besta}); a law needs {T}")
I7 = (SA @ np.arange(7)) % 7
lev = np.bincount(I7, minlength=7)
out(f"   K2 example a=(0,1,..,6), m=7: level-set sizes on Delta {lev.tolist()} (sum {int(lev.sum()):,}); such a law would fix "
    f"log2(|Delta|/|level|) = {log2(Delta/lev.max()):.3f} bits per step")
rows.append(("E5 Σ a_i s_i ≡ k (mod m)", "best: " + ", ".join(f"m={m}: {b}/{T}" for m, (b, _) in best_overall.items()),
             "falsifiable", "(m-1)/m per transition", f"{log2(Delta/lev.max()):.3f} bits (m=7)", "law fails -> no gain", "see K4 below"))

# ---- K4 coordinate invariance of the relation count (degree <= 2, F_37) under all 5040 S7 maps ----
mons = monomials(8, 2, [7] * 6 + [6, 1])
P8base = None
excess_all = []
w01 = np.where(wd == 5, 1, 0)
keep = inw
for perm in permutations(range(7)):
    Sp = S[:, perm]
    V = np.column_stack([Sp[:, :6], C, w01])[keep]
    r = rank_mod(eval_monomials(V, mons, 37), 37)
    excess_all.append(min(len({tuple(x) for x in V % 37}), len(mons)) - r)
out(f"K4: excess (relations beyond D and counting) of degree <= 2 over F_37 after each of 5040 S7 coordinate maps: "
    f"values {sorted(set(excess_all))}")
# a coordinate-DEPENDENT quantity, for contrast: the coupling count C in x is not invariant
cnts = set()
for perm in permutations(range(7)):
    Sp = S[:, perm]
    Xp = np.cumsum(Sp[:, :6], axis=1) + np.arange(1, 7)
    cnts.add(int((Xp == C[:, None]).any(1).sum()))
out(f"K4 contrast: the count of rows with C in x after the 5040 S7 maps takes {len(cnts)} different values "
    f"(min {min(cnts)}, max {max(cnts)}; original {int(merge.sum())}) -> 'C ∈ x' is a property of the coordinate system, not of f")
Xr = 38 - A[:, ::-1]
out(f"   after the reflection x -> 38 - x: rows with C in x = {int((Xr == C[:, None]).any(1).sum())}")

out("\n--- summary table (claim | data | K1 | falsifying fraction | K2 | K3 | K4) ---")
for r in rows:
    out(" | ".join(r))
out("")
out(f">> K1 (אי־טריוויאליות והפרכתיות): T1 (Σs = 31, {viol_T1} הפרות על כל Δ) ו־T2 (C ∈ [7], {viol_T2} הפרות) מתקיימים על כל D, ולכן הם זהויות של מרחב הייצוג (טאוטולוגיות), לא חוקים. "
    f"E1, E2, E4, E5 הפרכתיים, וכולם מופרכים בנתונים. E3 (דטרמיניזם של f) אינו הפרכתי בנתונים האלה: {distinct_inputs} קלטים שונים, אין קלט חוזר.")
out(f">> K2 (קבוצת רמה ואי־קביעות): מספר ההעתקות D → D שמתיישבות עם הנתונים הוא |D|^(|D| − {distinct_inputs}), כלומר {ind_bits:.3e} ביטים של אי־קביעות. "
    f"חוק שימור מודולו 7 היה קובע {log2(Delta/lev.max()):.3f} ביטים לצעד, אבל אף וקטור משקלים אינו מתקיים על כל המעברים.")
out(f">> K3 (MDL): תיאור f כטבלה = {distinct_inputs*log2(D7):.3f} ביטים = L0, רווח 0. החוק היחיד עם רווח חיובי הוא E1 על קואורדינטת הזמן "
    f"(רווח {L0w-Llaw:.3f} ביטים), אבל הוא נכשל ב־{exc} צעדים ולכן אינו חוק מדויק. על (s, C) לא נמצא שום תיאור קצר מהנתונים.")
out(f">> K4 (אינווריאנטיות): מספר הקשרים מעל הנדרש (excess) שווה {sorted(set(excess_all))} בכל 5040 מערכות הקואורדינטות, כלומר התוצאה 'אין קשר' אינווריאנטית. "
    f"לעומת זאת 'C ∈ x' מקבל {len(cnts)} ערכים שונים ({min(cnts)}..{max(cnts)}) ולכן הוא תכונה של מערכת הקואורדינטות ולא של f.")
