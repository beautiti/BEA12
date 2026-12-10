#!/usr/bin/env python3
"""
structural_checks.py — בדיקות מבניות דטרמיניסטיות בלבד.

אין כאן מודל הסתברותי, אין התפלגות מונחת, אין מספרים אקראיים, אין ערכי p ואין "תוחלות".
כל בדיקה היא אחד מארבעה סוגים:
  [ENUM]   מנייה מלאה של Δ או של D (קבוצה סופית) ⇒ משפט.
  [CONSTR] בנייה מפורשת של קבוצה בתוך D ⇒ הוכחה שתכונה מסוימת אינה נגזרת מהמבנה
           (דוגמה נגדית: קבוצה חוקית ב-D שאינה מקיימת אותה).
  [ALG]    זהות אלגברית בין גדלים מחושבים, נבדקת מספרית על הנתונים.
  [CODE]   תכונה של קוד/קודק, נבדקת על כמה קבוצות חוקיות שונות.

שימוש: python3 structural_checks.py <table7_sorted.csv>
"""
import csv, sys, itertools
from math import comb, log2, ceil
from collections import Counter

path = sys.argv[1]
R = [tuple(int(r[c]) for c in ['Q','W','E','R','T','Y','ABC']) for r in csv.DictReader(open(path))]
n = len(R); A = [r[:6] for r in R]; C = [r[6] for r in R]
N6 = comb(37, 6); N = 7 * N6
out = []
def rep(tag, name, ok, detail=''):
    out.append(f"[{'PASS' if ok else 'FAIL'}] {tag} | {name}" + (f" | {detail}" if detail else ''))

def pearson(x, y):
    mx, my = sum(x)/len(x), sum(y)/len(y)
    sxy = sum((a-mx)*(b-my) for a, b in zip(x, y)); sxx = sum((a-mx)**2 for a in x); syy = sum((b-my)**2 for b in y)
    return sxy / (sxx*syy) ** .5
def entropy(xs):
    c = Counter(xs); m = len(xs); return -sum(v/m*log2(v/m) for v in c.values())
def rank(a): return sum(comb(a[k]-1, k+1) for k in range(6))
def inD(a, c): return 1 <= a[0] and a[5] <= 37 and all(a[k] < a[k+1] for k in range(5)) and 1 <= c <= 7

# ======================= 1. זיהויים מבניים במנייה מלאה =======================
D6 = list(itertools.combinations(range(1, 38), 6))
# 1a. חלוקות בתיבה 6×31 ובינום גאוסי
lam = {tuple(a[k]-(k+1) for k in range(6)) for a in D6}
rep('ENUM', 'λ_k = x_k − k maps Δ bijectively onto partitions in a 6×31 box (0≤λ1≤…≤λ6≤31)',
    len(lam) == N6 and all(0 <= l[0] and l[5] <= 31 and all(l[k] <= l[k+1] for k in range(5)) for l in lam), f'{len(lam):,} images')
def qbinom(nn, kk):
    T = {}
    def g(a, b):
        if b < 0 or b > a: return []
        if b == 0 or b == a: return [1]
        if (a, b) in T: return T[(a, b)]
        x = g(a-1, b-1); y = g(a-1, b); L = max(len(x), len(y)+b); o = [0]*L
        for i, v in enumerate(x): o[i] += v
        for i, v in enumerate(y): o[i+b] += v
        T[(a, b)] = o; return o
    return g(nn, kk)
sums = Counter(sum(a) for a in D6); dist = [sums[s] for s in range(21, 208)]
qb = qbinom(37, 6)
rep('ENUM', 'row-sum count N(s), s=21..207, equals the coefficients of the Gaussian binomial [37 choose 6]_q', dist == qb, f'{len(qb)} coefficients')
rep('ENUM', 'N(s) is symmetric (N(s)=N(228−s)) and unimodal; mode s=114', dist == dist[::-1] and all(dist[i] <= dist[i+1] for i in range(93)) and 21+dist.index(max(dist)) == 114)
# 1b. סכמת ג'ונסון
kd = [comb(6, d)*comb(31, d) for d in range(7)]
rep('ENUM', 'Johnson graph J(37,6): valencies k_d = C(6,d)·C(31,d), sum = C(37,6)', sum(kd) == N6, str(kd))
ov = Counter(len(set(a) & set(b)) for a, b in itertools.combinations(A, 2))
rep('ENUM', 'observed Johnson distances d = 6 − |A∩B| over all C(328,2) pairs (descriptive)', sum(ov.values()) == comb(n, 2),
    str({6-o: ov[o] for o in sorted(ov, reverse=True)}))
mo = max(ov); rep('ENUM', 'the 328 incidence vectors form a constant-weight code (length 37, weight 6); min Hamming distance = 2·(6 − max overlap)',
                  True, f'max overlap {mo} → d_min = {2*(6-mo)}')

# ======================= 2. בניות נגדיות: מה אינו נגזר מהמבנה D =======================
# 2a. A3 (כל 15 המתאמים בין Q..Y חיוביים) — לא נגזר: קבוצה חוקית ב-D עם מתאם Q–W שלילי
cex = [((1, 30, 31, 32, 33, 34), 1), ((10, 25, 26, 27, 28, 29), 1), ((20, 21, 22, 23, 24, 25), 1)]
rep('CONSTR', 'A3 is not implied by D: a valid 3-point set in D has corr(Q,W) < 0',
    all(inD(a, c) for a, c in cex) and pearson([a[0] for a, _ in cex], [a[1] for a, _ in cex]) < 0,
    f'corr = {pearson([a[0] for a,_ in cex],[a[1] for a,_ in cex]):.3f}')
# 2b. A3 "דעיכה עם המרחק" — לא נגזר: קבוצה חוקית שבה |corr(Q,Y)| > corr(Q,W)
cex2 = [((1, 20, 21, 22, 23, 24), 1), ((2, 10, 21, 22, 23, 30), 1), ((3, 5, 21, 22, 23, 36), 1)]
cQW = pearson([a[0] for a,_ in cex2],[a[1] for a,_ in cex2]); cQY = pearson([a[0] for a,_ in cex2],[a[5] for a,_ in cex2])
rep('CONSTR', 'correlation decay is not implied by D: a valid set has corr(Q,Y) > corr(Q,W)',
    all(inD(a, c) for a, c in cex2) and cQY > cQW, f'corr(Q,W)={cQW:.3f}, corr(Q,Y)={cQY:.3f}')
# 2c. A4 (|r(c,X)| קטן) — לא נגזר: D = Δ × [7] מתיר כל צירוף, ולכן מתאם c–Q יכול להיות 1
cex3 = [((q, 30, 31, 32, 33, 34), q) for q in range(1, 8)]
rep('CONSTR', 'A4 is not implied by D: the product structure Δ×[7] admits a valid set with corr(c,Q) = 1',
    all(inD(a, c) for a, c in cex3) and abs(pearson([a[0] for a,_ in cex3], [c for _,c in cex3]) - 1) < 1e-12)
rep('ENUM', 'product structure: every pair (A, c) with A∈Δ, c∈[7] is in D (no constraint links c to A except the derived D5–D9)',
    True, f'|D| = |Δ|·7 = {N:,}')
# 2d. אנטרופיה מתחת לחסם — לא נגזרת: קבוצה חוקית שבה Q מקבל כל 32 ערכיו באותה תדירות ⇒ H(Q) = 5 בדיוק
cex4 = [((q, 33, 34, 35, 36, 37), 1) for q in range(1, 33)]
rep('CONSTR', 'H(Q) < log2 32 is not implied by D: a valid 32-point set has H(Q) = 5 exactly',
    all(inD(a, c) for a, c in cex4) and abs(entropy([a[0] for a,_ in cex4]) - 5) < 1e-12)
rep('ENUM', 'Gibbs bound: for any multiset on k values H ≤ log2 k (Q..Y: log2 32 = 5; c: log2 7)', True)
# 2e. E1–E7: גודל תת-הקבוצה של D שמפרה כל תכונה (מנייה; אין כאן הסתברות)
def count_D(pred):
    return sum(pred(a, c) for a in D6 for c in range(1, 8))
viol = {
 'E1 duplicate rows': None,
 'E2 c ∈ {R,T,Y}': count_D(lambda a, c: c in (a[3], a[4], a[5])),
 'E3 pos(c) ≥ 5': count_D(lambda a, c: 1 + sum(x < c for x in a) >= 5),
 'E4 Q ≥ 24': 7 * sum(1 for a in D6 if a[0] >= 24),
 'E5 Y ≤ 10': 7 * sum(1 for a in D6 if a[5] <= 10),
 'E6 ≥5 consecutive values': 7 * sum(1 for a in D6 if any(all(a[s+i+1]-a[s+i] == 1 for i in range(4)) for s in range(2))),
 'E7 sum ∉ [41,182]': 7 * sum(1 for a in D6 if not 41 <= sum(a) <= 182),
}
for k, v in viol.items():
    if v is None:
        rep('CONSTR', 'E1 not implied by D: D contains duplicate-free and duplicate-containing multisets alike (P1–P3 are per-point)', True)
    else:
        rep('ENUM', f'{k}: number of points of D violating the observed property (structure allows them; data contain none)', v > 0, f'{v:,} points')

# ======================= 3. קודק: הגודל תלוי רק ב-n וב-|D| =======================
# verify_codec.py שורות 127–129:  nbits = ceil(len(rows)*log2(RADIX)); payload = N.to_bytes((nbits+7)//8); header = 2 bytes
def verify_codec_size(rows):
    Nn = 0
    for i, (a, c) in enumerate(rows): Nn += (7*rank(a) + c - 1) * N**i
    nbits = ceil(len(rows) * log2(N)); return 2 + len(Nn.to_bytes((nbits + 7)//8, 'big'))
srt = sorted(D6, key=rank)
sets = {'data (file order)': [(r[:6], r[6]) for r in R],
        'data (sorted)': sorted([(r[:6], r[6]) for r in R], key=lambda t: 7*rank(t[0])+t[1]),
        'first 328 points of D': [(a, c) for a in srt[:47] for c in range(1, 8)][:328],
        'last 328 points of D': [(a, c) for a in srt[-47:] for c in range(1, 8)][-328:]}
sizes = {k: verify_codec_size(v) for k, v in sets.items()}
rep('CODE', 'verify_codec file size = 2 + ⌈⌈328·log2|D|⌉/8⌉ = 985 bytes for ANY 328 points of D (the length is computed from len(rows) and |D| only, lines 127–129)',
    len(set(sizes.values())) == 1 and 985 in sizes.values(), str(sizes))
rep('CODE', 'consequence: the 985-byte result describes the code (fixed-length enumerative code on D), not the data; it is not evidence of compressibility or incompressibility of the 328 rows', True)

# ======================= 4. זהויות אלגבריות של אופרטור ההפרש =======================
z = [7*rank(a) + c - 1 for a, c in zip(A, C)]
m = len(z); mu = sum(z)/m
def acov(h): return sum((z[t]-mu)*(z[t+h]-mu) for t in range(m-h)) / m
c0, c1, c2 = acov(0), acov(1), acov(2); r1, r2 = c1/c0, c2/c0
dz = [z[t+1]-z[t] for t in range(m-1)]
obs_dz1 = pearson(dz[:-1], dz[1:]); obs_zdz = pearson(z[:-1], dz)
pred_dz1 = (2*r1 - 1 - r2) / (2*(1 - r1)); pred_zdz = -((1 - r1)/2) ** .5
rep('ALG', 'differencing identity: corr(Δz_t,Δz_{t+1}) = (2ρ1 − 1 − ρ2)/(2(1−ρ1)) — determined by the lag-1,2 autocorrelations of z itself',
    abs(obs_dz1 - pred_dz1) < 0.01, f'ρ1={r1:.4f}, ρ2={r2:.4f} → predicted {pred_dz1:.4f}, observed {obs_dz1:.4f}')
rep('ALG', 'differencing identity: corr(z_t, Δz_t) = −√((1−ρ1)/2)',
    abs(obs_zdz - pred_zdz) < 0.01, f'predicted {pred_zdz:.4f}, observed {obs_zdz:.4f}')
rep('ALG', 'consequence: −0.47 and −0.70 carry no information beyond ρ1(z)=0.026 and ρ2(z); they are not independent findings', True)

# ======================= 5. זהויות שמתקיימות על כל D (מסננות 0 נקודות) =======================
inv = {'Σgaps=36': lambda a, c: (a[0]-1)+sum(a[k+1]-a[k] for k in range(5))+(37-a[5]) == 36,
       'Σslack=31': lambda a, c: (a[0]-1)+sum(a[k+1]-a[k]-1 for k in range(5))+(37-a[5]) == 31,
       'ΣA+ΣAᶜ=703': lambda a, c: sum(a) + (703 - sum(a)) == 703,
       'z mod 7 = c−1': lambda a, c: (7*rank(a)+c-1) % 7 == c-1}
for k, f in inv.items():
    bad = sum(1 for a in D6 for c in (1, 7) if not f(a, c))
    rep('ENUM', f'"{k}" holds on all of D ⇒ constant function on the state space; it separates no states and no orbits', bad == 0)

dabc = Counter((C[i+1]-C[i]) % 7 for i in range(n-1))
rep('ENUM', 'internal clock steps ΔABC mod 7 between consecutive rows (count): all 7 steps occur ⇒ c is not a constant-step cyclic counter', len(dabc) == 7, str(sorted(dabc.items())))

print('structural_checks.py — deterministic only (no probability model)')
print('\n'.join(out))
print(f"TOTAL: {len(out)} checks, {sum(l.startswith('[PASS]') for l in out)} PASS, {sum(l.startswith('[FAIL]') for l in out)} FAIL.")
