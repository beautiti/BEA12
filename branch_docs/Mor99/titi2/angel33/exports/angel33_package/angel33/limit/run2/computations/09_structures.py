# 09: השוואה אלגברית בין המבנים S1–S11: גודל Ω, סימפלקס, החסם על C, והשפעת החסם על גודל המרחב
import sys; sys.path.insert(0, '/home/user/Mor99_titi2/angel33/limit/run2/computations')
from common import *
from math import comb
from itertools import combinations

R = load()
print('seg | N_A | K | type | simplex of g | |Ω| (definition, §5) | |Ω| with the regime bound on C | records')
for s in SEGS:
    rs = [r for r in R if r['seg'] == s]
    NA, K = rs[0]['NA'], rs[0]['K']
    typ = 'I' if s in TYPE_I else 'II'
    base = comb(NA, 6) * ((NA - 6) if typ == 'I' else K)
    if s in ('S10', 'S11'):
        jmax = 3
    elif s == 'S9':
        jmax = 4
    else:
        jmax = None
    if jmax is not None:
        # ספירה מדויקת: זוגות (x,C) עם C ∈ [1..K] ו-#{x_k < C} <= jmax  (C ∈ x מותר בסוג II)
        bounded = 0
        for C in range(1, K + 1):
            # x בוחר a ערכים מתוך [1..C-1], b ערכים מ-{C} (0/1), והשאר מ-[C+1..NA]
            for a in range(0, min(jmax, C - 1) + 1):
                for b in (0, 1):
                    rest = 6 - a - b
                    if rest < 0: continue
                    bounded += comb(C - 1, a) * comb(NA - C, rest)
    else:
        bounded = base
    print(f'{s} | {NA} | {K} | {typ} | ({NA - 6})·Δ6 | {base:,} | {bounded:,} | {len(rs)}')
print('\ntype I: (x,C) with C∉x  <->  7-subset of [1..N_A] with one marked element (bijection, [הוכח]); |Ω| = C(N_A,7)·7 = C(N_A,6)(N_A−6)')
for NA in sorted({r['NA'] for r in R if r['seg'] in TYPE_I}):
    assert comb(NA, 7) * 7 == comb(NA, 6) * (NA - 6)
print('identity C(N,7)·7 = C(N,6)(N−6) checked for every type-I N_A')
print('regime-boundary maps: N_A sequence', [R[[q['n'] for q in R if q['seg'] == s][0]]['NA'] for s in SEGS])
done()
