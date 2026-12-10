# 04: מי מעביר מידע מרשומה n לרשומה n+1 -- על כל 4,547 המעברים בתוך משטר ב-S1–S11
#  (A) אילוצים מדויקים בין רשומות עוקבות  (B) חיפוש תלויות פונקציונליות על תכונות סופיות
#  (C) מבחן משפחות תמורה (שמירת חיתוך)    (D) מפתחות x שחוזרים  (E) חוק הזמן כחוק דינמי
import sys; sys.path.insert(0, '/home/user/Mor99_titi2/angel33/limit/run2/computations')
from common import *
from collections import Counter, defaultdict
from itertools import combinations
import numpy as np

R = load()
T = transitions(R)
cls = classify(R)
NOM = {n: is_nominal(R[n], R[n + 1]) for n in T}
print('transitions', len(T))

print('\n=== (A) exact relations between consecutive records (counts over all 4547) ===')
def cnt(f, scope=None):
    out = {}
    for s in SEGS + ['ALL']:
        Ts = [n for n in T if s == 'ALL' or R[n]['seg'] == s]
        out[s] = sum(1 for n in Ts if f(R[n], R[n + 1]))
    return out
print('C_{n+1}==C_n        :', cnt(lambda a, b: a['C'] == b['C']))
print('x_{n+1}==x_n        :', cnt(lambda a, b: a['x'] == b['x']))
print('C_{n+1} in x_n      :', cnt(lambda a, b: b['C'] in a['x']))
print('C_n in x_{n+1}      :', cnt(lambda a, b: a['C'] in b['x']))
print('j_{n+1}==j_n        :', cnt(lambda a, b: a['j'] == b['j']))
ov = Counter(len(set(R[n]['x']) & set(R[n + 1]['x'])) for n in T)
print('overlap |x_n ∩ x_{n+1}| distribution (ALL):', dict(sorted(ov.items())))
for s in SEGS:
    print('   ', s, dict(sorted(Counter(len(set(R[n]['x']) & set(R[n + 1]['x'])) for n in T if R[n]['seg'] == s).items())))
ov7 = Counter(len((set(R[n]['x']) | {R[n]['C']}) & (set(R[n + 1]['x']) | {R[n + 1]['C']})) for n in T if R[n]['seg'] in TYPE_I)
print('type I: |(x∪C)_n ∩ (x∪C)_{n+1}| distribution:', dict(sorted(ov7.items())))
# רשומות זהות בכל המערכת
dup = defaultdict(list)
for r in R: dup[(r['seg'], r['x'], r['C'])].append((r['n'], str(r['date'])))
print('identical full records (seg,x,C) occurring twice:', [v for v in dup.values() if len(v) > 1])
dupx = defaultdict(list)
for r in R: dupx[(r['seg'], r['x'])].append((r['n'], str(r['date']), r['C']))
print('repeated x inside a regime:', [(k, v) for k, v in dupx.items() if len(v) > 1])

print('\n=== (D) repeated x_n (or (x_n,C_n)) -> successor ===')
for k, v in dupx.items():
    if len(v) > 1:
        succ = [(R[n + 1]['x'], R[n + 1]['C']) if n + 1 < len(R) and R[n + 1]['seg'] == k[0] else None for n, _, _ in v]
        print('  ', k, '->', succ, ' equal successors:', len(set(succ)) == 1)

print('\n=== (E) time as a dynamic law ===')
for name, key in [('(seg,φ_n)->(φ_{n+1},h)', lambda n: (R[n]['seg'], R[n]['phi'])),
                  ('(seg,φ_n,nominal?)->(φ_{n+1},h)', lambda n: (R[n]['seg'], R[n]['phi'], NOM[n]))]:
    print(name, conflicts([(key(n), (R[n + 1]['phi'], R[n + 1]['t'] - R[n]['t'])) for n in T]))
nomonly = [n for n in T if NOM[n]]
print('nominal only (seg,φ_n)->(φ_{n+1},h):', conflicts([((R[n]['seg'], R[n]['phi']), (R[n + 1]['phi'], R[n + 1]['t'] - R[n]['t'])) for n in nomonly]))
sh = [n for n in T if not NOM[n]]
print('shifted transitions:', len(sh), ' (seg,φ_n)->(φ_{n+1},h) on shifted:', conflicts([((R[n]['seg'], R[n]['phi']), (R[n + 1]['phi'], R[n + 1]['t'] - R[n]['t'])) for n in sh]))
print('h values on shifted transitions:', dict(sorted(Counter(R[n + 1]['t'] - R[n]['t'] for n in sh).items())))
print('segment_{n+1} at boundaries: the 10 regime changes happen at t =', [str(R[n + 1]['date']) for n in range(len(R) - 1) if R[n]['seg'] != R[n + 1]['seg']])

print('\n=== (B) functional-dependency search: (seg, inputs of n) -> output of n+1 ===')
INP = {
    'C_n': lambda n: R[n]['C'], 'phi_n': lambda n: R[n]['phi'], 'phi_n1': lambda n: R[n + 1]['phi'],
    'h_n': lambda n: R[n + 1]['t'] - R[n]['t'], 'j_n': lambda n: R[n]['j'], 'edge_n': lambda n: R[n]['edge'],
    'cls_n1': lambda n: cls[n + 1], 'x1_n': lambda n: R[n]['x'][0], 'x6_n': lambda n: R[n]['x'][5],
    'id7_n': lambda n: R[n]['id'] % 7, 'sumx_modK': lambda n: sum(R[n]['x']) % R[n]['K'],
    'rank_modK': lambda n: R[n]['rank'] % R[n]['K'], 'nominal': lambda n: NOM[n],
}
OUT = {
    'C_n1': lambda n: R[n + 1]['C'], 'dC': lambda n: (R[n + 1]['C'] - R[n]['C']) % R[n]['K'],
    'j_n1': lambda n: R[n + 1]['j'], 'edge_n1': lambda n: R[n + 1]['edge'], 'x1_n1': lambda n: R[n + 1]['x'][0],
    'x6_n1': lambda n: R[n + 1]['x'][5], 'sumx_n1_modK': lambda n: sum(R[n + 1]['x']) % R[n]['K'],
    'C_n1_mod2': lambda n: R[n + 1]['C'] % 2, 'overlap': lambda n: len(set(R[n]['x']) & set(R[n + 1]['x'])),
    'C_n1_in_x_n': lambda n: R[n + 1]['C'] in R[n]['x'], 'sumx_n1_mod2': lambda n: sum(R[n + 1]['x']) % 2,
}
names = list(INP)
total = 0; zero = []
for o, fo in OUT.items():
    Y = {n: fo(n) for n in T}
    for size in (1, 2, 3):
        for sub in combinations(names, size):
            k, bad, multi = conflicts([((R[n]['seg'],) + tuple(INP[i](n) for i in sub), Y[n]) for n in T])
            total += 1
            if bad == 0:
                D = Counter((R[n]['seg'],) + tuple(INP[i](n) for i in sub) for n in T)
                cov = sum(c for c in D.values() if c > 1)
                zero.append((o, sub, k, multi, cov))
print('tested (input subset, output) combinations:', total)
print('combinations with 0 contradicting keys:', len(zero))
for z in zero: print('   output', z[0], 'inputs', z[1], 'keys', z[2], 'shared keys', z[3], 'transitions in shared keys', z[4])
# הצירוף הטוב ביותר לכל פלט (מינימום מפתחות סותרים / מפתחות משותפים)
print('\nper output: fewest contradicting keys relative to shared keys (best subset):')
for o, fo in OUT.items():
    Y = {n: fo(n) for n in T}
    best = None
    for size in (1, 2, 3):
        for sub in combinations(names, size):
            k, bad, multi = conflicts([((R[n]['seg'],) + tuple(INP[i](n) for i in sub), Y[n]) for n in T])
            if multi == 0: continue
            r_ = bad / multi
            if best is None or r_ < best[0]: best = (r_, sub, k, bad, multi)
    print(f'   {o}: subset {best[1]} keys={best[2]} contradicting={best[3]} shared={best[4]}')

print('\n=== (C) permutation families x_{n+1}=σ_key(x_n): pairs violating |x_n∩x_m| = |x_{n+1}∩x_{m+1}| ===')
def masks(sel):
    return np.array([sum(1 << (v - 1) for v in sel(R[n])) for n in range(len(R))], dtype=object)
def popc(a): return bin(a).count('1')
X = [sum(1 << (v - 1) for v in r['x']) for r in R]
X7 = [X[i] | (1 << (R[i]['C'] - 1)) for i in range(len(R))]
fams = {'none': lambda n: 0, 'C_n': lambda n: R[n]['C'], 'h_n': lambda n: R[n + 1]['t'] - R[n]['t'],
        'slot': lambda n: (R[n]['phi'], R[n + 1]['phi']), '(C_n,h_n)': lambda n: (R[n]['C'], R[n + 1]['t'] - R[n]['t']),
        'id_n mod 7': lambda n: R[n]['id'] % 7, 'cls_n1': lambda n: cls[n + 1], 'j_n': lambda n: R[n]['j']}
for fname, f in fams.items():
    for which, M, scope in [('x (6-set)', X, SEGS), ('x∪{C} (7-set, type I)', X7, sorted(TYPE_I, key=lambda s: int(s[1:])))]:
        tot_pairs = viol = 0; keys_v = set(); segs_v = set()
        for s in scope:
            G = defaultdict(list)
            for n in T:
                if R[n]['seg'] == s: G[f(n)].append(n)
            for key, L in G.items():
                if len(L) < 2: continue
                a = [M[n] for n in L]; b = [M[n + 1] for n in L]
                for i in range(len(L)):
                    for jj in range(i + 1, len(L)):
                        tot_pairs += 1
                        if popc(a[i] & a[jj]) != popc(b[i] & b[jj]):
                            viol += 1; keys_v.add((s, key)); segs_v.add(s)
        print(f'  family T_[{fname}] on {which}: same-key pairs={tot_pairs} violating={viol} regimes refuted={len(segs_v)}/{len(scope)}')
done()
