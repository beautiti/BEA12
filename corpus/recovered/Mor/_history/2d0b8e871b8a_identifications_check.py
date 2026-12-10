#!/usr/bin/env python3
"""identifications_check.py — אימות מנייתי של שלוש זהויות מבניות מהקורפוס שמזהות את Δ עם אובייקטים מוכרים:
1. Δ ≅ חלוקות בתוך תיבה 6×31 (λ_k = x_k − k). התפלגות סכום השורה = מקדמי הבינום הגאוסי [37 מעל 6]_q (סימטרי ואונימודלי).
2. חפיפת זוגות = מרחק בגרף ג'ונסון J(37,6): d(A,B) = 6 − |A∩B|. התוחלת = מספר הזוגות × k_i / C(37,6), כאשר k_i = C(6,i)·C(31,i) הן ערכיות סכמת ג'ונסון.
3. קוד במשקל קבוע: 328 מילים באורך 37 ובמשקל 6. מרחק המינג מינימלי = 2·(6 − חפיפה מקסימלית)."""
import itertools, csv, sys
from math import comb
from collections import Counter
# 1. q-binomial
def qbinom(n, k):
    # מקדמים של [n מעל k]_q בנוסחת הנסיגה של פסקל-q
    T = {(0, 0): [1]}
    def get(a, b):
        if b < 0 or b > a: return [0]
        if (a, b) in T: return T[(a, b)]
        x = get(a - 1, b - 1); y = get(a - 1, b)        # [a,b] = [a-1,b-1] + q^b [a-1,b]
        L = max(len(x), len(y) + b); out = [0] * L
        for i, v in enumerate(x): out[i] += v
        for i, v in enumerate(y): out[i + b] += v
        T[(a, b)] = out; return out
    return get(n, k)
coef = qbinom(37, 6)
while coef and coef[-1] == 0: coef.pop()          # הסרת אפסים עודפים מהריפוד
sums = Counter(sum(c) for c in itertools.combinations(range(1, 38), 6))
dist = [sums[s] for s in range(21, 208)]
print('1. sum distribution == q-binomial [37,6]_q coefficients:', dist == coef[:len(dist)] and len(coef) == len(dist))
print('   symmetric:', dist == dist[::-1], '| unimodal:', all(dist[i] <= dist[i+1] for i in range(len(dist)//2)), '| mode sum =', 21 + dist.index(max(dist)), '| total', sum(dist))
# 2. Johnson scheme valencies
k = [comb(6, i) * comb(31, i) for i in range(7)]
print('   (Johnson distance d corresponds to Hamming distance 2d between incidence vectors)')
print('2. Johnson J(37,6) valencies k_d (d=0..6):', k, '| sum =', sum(k), '== C(37,6):', sum(k) == comb(37, 6))
R = [tuple(int(r[c]) for c in 'Q W E R T Y'.split()) for r in csv.DictReader(open(sys.argv[1]))]
ov = Counter(len(set(a) & set(b)) for a, b in itertools.combinations(R, 2))
print('   observed overlap -> Johnson distance d=6-overlap:', {6 - o: ov[o] for o in sorted(ov)})
print('   expected count at distance d = C(328,2)*k_d/C(37,6):', {d: round(comb(328, 2) * k[d] / comb(37, 6), 1) for d in range(7)})
# 3. constant-weight code
mo = max(o for o in ov)
print('3. constant-weight code: length 37, weight 6, size 328 | max overlap', mo, '-> min Hamming distance', 2 * (6 - mo))
