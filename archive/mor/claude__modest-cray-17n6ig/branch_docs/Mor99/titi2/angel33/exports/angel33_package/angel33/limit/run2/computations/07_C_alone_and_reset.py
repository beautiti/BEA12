# 07: C לבדו, והעתקות שמתאפסות בכל בלוק -- על כל S1–S11
#  (i) Berlekamp–Massey מעל GF(p) לרצף C (לכל משטר, לכל בלוק, ולכל המערכת)
#  (ii) C_{n+1} ≡ a·C_n + c·h_n + e (mod K) -- לכל משטר ולכל בלוק בנפרד (פרמטרים נפרדים לכל בלוק)
#  (iii) LCG על z ועל C בתוך כל בלוק: M | gcd(Δ_{i+1}Δ_{i-1} − Δ_i²)
import sys; sys.path.insert(0, '/home/user/Mor99_titi2/angel33/limit/run2/computations')
from common import *
from math import gcd
from collections import defaultdict

R = load()
B = blocks(R)
blk = defaultdict(list)
for r in R: blk[B[r['n']]].append(r)


def bm(s, p):
    C = [1]; Bp = [1]; L = 0; m = 1; b = 1
    for n in range(len(s)):
        d = s[n]
        for i in range(1, L + 1): d = (d + C[i] * s[n - i]) % p
        if d == 0: m += 1; continue
        coef = d * pow(b, p - 2, p) % p
        T_ = C[:]
        C = C + [0] * (len(Bp) + m - len(C))
        for i in range(len(Bp)): C[i + m] = (C[i + m] - coef * Bp[i]) % p
        if 2 * L <= n: L = n + 1 - L; Bp = T_; b = d; m = 1
        else: m += 1
    return L

print('=== (i) linear complexity L of C (values C−1 mod p); maximal possible ≈ n/2 ===')
for p in [2, 3, 5, 7, 11, 13]:
    line = []
    for s in SEGS:
        seq = [(r['C'] - 1) % p for r in R if r['seg'] == s]
        line.append(f'{s}:{bm(seq, p)}/{len(seq)}')
    allseq = [(r['C'] - 1) % p for r in R]
    print(f'p={p}: ' + ' '.join(line) + f' | ALL:{bm(allseq, p)}/{len(allseq)}')
print('per block (p=7), L/len:', ' '.join(f"{bm([(r['C']-1)%7 for r in v],7)}/{len(v)}" for k, v in sorted(blk.items())))

print('\n=== (ii) affine C_{n+1} ≡ a·C_n + c·h_n + e (mod K): number of (a,c,e) solutions ===')
def affine_solutions(pairs, K):
    sols = 0
    for a in range(K):
        for c in range(K):
            es = {(C1 - a * C0 - c * h) % K for C0, h, C1 in pairs}
            if len(es) == 1: sols += 1
    return sols
for s in SEGS:
    rs = [r for r in R if r['seg'] == s]
    K = rs[0]['K']
    pairs = [(rs[i]['C'], rs[i + 1]['t'] - rs[i]['t'], rs[i + 1]['C']) for i in range(len(rs) - 1)]
    print(f'  {s} (K={K}, transitions {len(pairs)}): solutions over whole regime = {affine_solutions(pairs, K)}')
print('  per block (parameters free per block): blocks with >=1 solution / blocks with >=3 transitions')
tot = good = 0; detail = []
for k, v in sorted(blk.items()):
    if len(v) < 4: continue
    K = v[0]['K']
    pairs = [(v[i]['C'], v[i + 1]['t'] - v[i]['t'], v[i + 1]['C']) for i in range(len(v) - 1)]
    sol = affine_solutions(pairs, K); tot += 1; good += (sol > 0)
    detail.append(f"{v[0]['seg']}[{v[0]['date']}..{v[-1]['date']}] n={len(v)} sol={sol}")
print(f'  {good}/{tot}')
for d in detail: print('    ', d)

print('\n=== (iii) LCG inside each block: gcd of determinants (M must divide it; gcd=1 => no modulus M>1) ===')
for name, f in [('z', lambda r: r['z']), ('C', lambda r: r['C']), ('rank', lambda r: r['rank'])]:
    out = []
    for k, v in sorted(blk.items()):
        if len(v) < 5: out.append(f"{v[0]['seg']}:short({len(v)})"); continue
        s = [f(r) for r in v]
        D = [s[i + 1] - s[i] for i in range(len(s) - 1)]
        g = 0
        for i in range(1, len(D) - 1): g = gcd(g, D[i + 1] * D[i - 1] - D[i] * D[i])
        out.append(f"{v[0]['seg']}:{g}")
    print(f'  {name}: ' + ' '.join(out))
done()
