"""Forms 1-6 of id (transaction number) against ABC, QWERTY and time, on S11.
Approved by the researcher on 2026-11-30: run all six forms in order, document after each.
usage: python3 -I id_component/id_forms.py <form 1..6> <xlsx> <cert.json> <hebrew_timeline_S11.csv> <hebrew_holidays_verified.csv>
Language: exact counts and deterministic consistency only (no shuffling, no null model, no probability)."""
import sys, io, contextlib, runpy
from collections import Counter, defaultdict
FORM = int(sys.argv[1]); ARGS = sys.argv[2:6]
sys.argv = ['id_days.py'] + ARGS
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path('id_component/id_days.py')
ID, D, X, C, M, T, DIM, wd, phase, nominal, cls, NV = (g[k] for k in
    ('ID', 'D', 'X', 'C', 'M', 'T', 'DIM', 'wd', 'phase', 'nominal', 'cls', 'NV'))
G0 = g['g']  # namespace of id_component.py
rank, jj, phi, unrank_z, tight, QS = (G0[k] for k in ('rank', 'jj', 'phi', 'unrank_z', 'tight', 'QS'))
N = len(ID)
Z = [7 * rank(x) + c - 1 for x, c in zip(X, C)]
H = [None] + [(D[k] - D[k - 1]).days for k in range(1, N)]
TARGETS = {'C (ABC)': C, 'Q': [x[0] for x in X], 'W': [x[1] for x in X], 'E': [x[2] for x in X],
           'R': [x[3] for x in X], 'T': [x[4] for x in X], 'Y': [x[5] for x in X],
           'rank(x)': [rank(x) for x in X], 'z': Z, 'j': [jj(x, c) for x, c in zip(X, C)],
           **{f'm{i}': [m[i] for m in M] for i in range(8)}}
FEAT = {'C (ABC)': C, 'Q': TARGETS['Q'], 'Y': TARGETS['Y'], 'rank mod 7': [r % 7 for r in TARGETS['rank(x)']],
        'j': TARGETS['j'], 'C in x': [c in x for x, c in zip(X, C)], 'boundary': [len(t) > 0 for t in T],
        'dim F': [int(v) for v in DIM]}
def sec(s): print('\n==== ' + s)

def consistency(keys, vals, idx=None):
    """deterministic: is vals a function of keys on the records idx ?  returns (keys with >=2 records,
    of them consistent, contradictory keys, records covered by keys with >=2)"""
    idx = range(N) if idx is None else idx
    grp = defaultdict(list)
    for k in idx:
        if keys[k] is not None: grp[keys[k]].append(vals[k])
    multi = {k: v for k, v in grp.items() if len(v) >= 2}
    cons = sum(1 for v in multi.values() if len(set(v)) == 1)
    return len(grp), len(multi), cons, len(multi) - cons, sum(len(v) for v in multi.values())

def report(label, keys, vals, idx=None):
    nk, nm, cons, bad, cov = consistency(keys, vals, idx)
    verdict = 'FUNCTION' if bad == 0 and nm > 0 else ('vacuous (no key repeats)' if nm == 0 else 'not a function')
    print(f'   {label:55s} keys {nk:5d} | keys with >=2 records {nm:5d} (records {cov:5d}) | consistent {cons:5d} | contradictory {bad:5d} -> {verdict}')
    return bad == 0 and nm > 0

# ======================================================================
if FORM == 1:
    sec('F1a exact polynomial in id over Q: (d+1)-th finite difference along id (step 1) identically 0 ?')
    for name, t in TARGETS.items():
        d = list(t); found = None
        for deg in range(0, 11):
            d = [d[k + 1] - d[k] for k in range(len(d) - 1)]
            if all(v == 0 for v in d): found = deg; break
        print(f'   {name:10s}: ' + (f'polynomial of degree {found}' if found is not None else 'no polynomial of degree <= 10'))
    sec('F1b affine in id over Z/q: t_n = a*id_n + b (mod q)  <=>  t_(n+1) - t_n constant mod q  (q | |D| or |S|, q <= 874)')
    for name, t in TARGETS.items():
        ok = [q for q in QS if len({(t[k + 1] - t[k]) % q for k in range(N - 1)}) == 1]
        print(f'   {name:10s}: q with an affine law: {ok if ok else "none"}')
    sec('F1c polynomial in id over F_p, p prime in {2,3,7,11,17,37}, degree d < p, d <= 6:  (d+1)-th difference = 0 mod p')
    for name, t in TARGETS.items():
        res = []
        for p in (2, 3, 7, 11, 17, 37):
            d = [v % p for v in t]; hit = None
            for deg in range(0, min(p - 1, 6) + 1):
                d = [(d[k + 1] - d[k]) % p for k in range(len(d) - 1)]
                if all(v == 0 for v in d): hit = deg; break
            if hit is not None: res.append((p, hit))
        print(f'   {name:10s}: (p, degree) with a law: {res if res else "none"}')
    sec('F1d already in the repository: z = A*id + B (mod N) inside 213 calendar groups (step1749_rebuild/out_P3_counter.txt): max excess support 1')

# ======================================================================
if FORM == 2:
    sec('F2a z (colex code) along id: consecutive ups/downs, longest increasing / decreasing subsequence')
    up = sum(Z[k + 1] > Z[k] for k in range(N - 1)); print('   consecutive increases', up, 'decreases', N - 1 - up)
    import bisect
    def lis(a):
        tails = []
        for v in a:
            i = bisect.bisect_left(tails, v)
            tails[i:i + 1] = [v]
        return len(tails)
    print('   LIS', lis(Z), 'LDS', lis([-v for v in Z]), '(repository M-B184: 74 / 79)')
    def chain(vecs):
        """longest chain s1<s2<... in id order with vecs componentwise <= (weak) ; O(N^2)"""
        best = [1] * N
        for b in range(N):
            vb = vecs[b]
            for a in range(b):
                if best[a] + 1 > best[b] and all(x <= y for x, y in zip(vecs[a], vb)): best[b] = best[a] + 1
        return max(best)
    for name, vecs in (('x (QWERTY) componentwise', X), ('m (merged 36D7) componentwise', M), ('(x, C) product order', [x + [c] for x, c in zip(X, C)])):
        le = sum(all(a <= b for a, b in zip(vecs[k], vecs[k + 1])) for k in range(N - 1))
        ge = sum(all(a >= b for a, b in zip(vecs[k], vecs[k + 1])) for k in range(N - 1))
        print(f'   {name}: consecutive  <= {le} ; >= {ge} ; incomparable {N - 1 - le - ge}')
        print(f'      longest increasing chain along id: {chain(vecs)} ; longest decreasing chain: {chain([[-v for v in w] for w in vecs])}  (of {N})')
    upc = sum(C[k + 1] > C[k] for k in range(N - 1)); eqc = sum(C[k + 1] == C[k] for k in range(N - 1))
    print(f'   C (ABC) consecutive: up {upc} equal {eqc} down {N - 1 - upc - eqc}')
    print('   isotone map id -> state (every later id above every earlier): requires a chain of length', N, '-> see the chain lengths above')
    sec('F2b already in the repository: time vs lattice order (investigation5 D_dilworth_mirsky: time_and_lattice 260,162 comparable pairs, height 12, width 475) ; isotone f refuted (M-B191: 109,617 violating of 118,074)')

# ======================================================================
if FORM == 3:
    sec('F3 does (id mod q, time) determine ABC / QWERTY features, when time alone does not ?')
    keyfams = {'weekday': lambda k, q: (wd[k],), 'weekday,h': lambda k, q: (wd[k], H[k]),
               'id mod q': lambda k, q: (ID[k] % q,), 'id mod q,weekday': lambda k, q: (ID[k] % q, wd[k]),
               'id mod q,weekday,h': lambda k, q: (ID[k] % q, wd[k], H[k])}
    QQ = [q for q in QS if q <= 98]
    for fname, f in FEAT.items():
        print(f'-- target {fname}')
        report('weekday (no id)', [keyfams['weekday'](k, 0) for k in range(N)], f)
        report('weekday,h (no id)', [keyfams['weekday,h'](k, 0) if H[k] else None for k in range(N)], f)
        anyf = []
        for q in QQ:
            for kn in ('id mod q,weekday', 'id mod q,weekday,h'):
                keys = [keyfams[kn](k, q) if H[k] or kn == 'id mod q,weekday' else None for k in range(N)]
                nk, nm, cons, bad, cov = consistency(keys, f)
                if bad == 0 and nm > 0: anyf.append((kn, q, nm))
        print(f'   (id mod q, weekday[,h]) for q in {QQ}: functions found: {anyf if anyf else "none"}')
        q = 7
        report('id mod 7, weekday', [(ID[k] % 7, wd[k]) for k in range(N)], f)
        report('id mod 7, weekday, h', [(ID[k] % 7, wd[k], H[k]) if H[k] else None for k in range(N)], f)

# ======================================================================
if FORM == 4:
    sec('F4 the phase of id (added records so far) and the other counters: do they determine ABC / QWERTY features ?')
    A = []; a = 0
    for k in range(N):
        if cls[k] == 'added': a += 1
        A.append(a)
    Rr = []; r = 0
    for k in range(N):
        if cls[k] == 'replaced': r += 1
        Rr.append(r)
    for fname, f in FEAT.items():
        print(f'-- target {fname}')
        report('phase of id (Tue/Sat records)', [phase.get(k) for k in range(N)], f)
        report('(phase, weekday)', [(phase[k], wd[k]) if k in phase else None for k in range(N)], f)
        report('added so far mod 2', [A[k] % 2 for k in range(N)], f)
        report('added so far mod 7', [A[k] % 7 for k in range(N)], f)
        report('(added mod 7, replaced mod 7)', [(A[k] % 7, Rr[k] % 7) for k in range(N)], f)
        report('(added so far, replaced so far)', [(A[k], Rr[k]) for k in range(N)], f)

# ======================================================================
if FORM == 5:
    sec('F5 id with the past: is the next value a function of (id mod q, current [, previous]) ?')
    QQ = [2, 3, 4, 7, 14, 49]
    for fname, f in FEAT.items():
        print(f'-- target {fname} at n+1')
        nxt = [f[k + 1] for k in range(N - 1)] + [None]
        def keys1(q): return [((ID[k] % q) if q else 0, f[k]) if k < N - 1 else None for k in range(N)]
        def keys2(q): return [((ID[k] % q) if q else 0, f[k], f[k - 1]) if 0 < k < N - 1 else None for k in range(N)]
        report('current (no id)', keys1(0), nxt)
        report('current, previous (no id)', keys2(0), nxt)
        for q in QQ:
            report(f'id mod {q}, current', keys1(q), nxt)
            report(f'id mod {q}, current, previous', keys2(q), nxt)

# ======================================================================
if FORM == 6:
    sec('F6 the state m_n against the point that represents its own id: m\'(id) = Phi(unrank(id)) (R1) and m\'(n) (R0)')
    for lab, zz in (('R1 z := id', ID), ('R0 z := n', [a - 2234 for a in ID])):
        P = [tuple(phi(*unrank_z(z))) for z in zz]
        dm = [sum(abs(a - b) for a, b in zip(M[k], P[k])) // 2 for k in range(N)]
        print(f'-- {lab}')
        print('   d_M(m_n, m\'): min', min(dm), 'max', max(dm), '; distinct values', len(set(dm)), '; distribution', dict(sorted(Counter(dm).items())))
        diff = Counter(tuple(a - b for a, b in zip(M[k], P[k])) for k in range(N))
        print('   distinct difference vectors m_n - m\':', len(diff), '; most repeated', diff.most_common(3))
        TP = [tight(p) for p in P]
        sh = Counter(len(set(T[k]) & set(TP[k])) for k in range(N))
        print('   facets tight at both m_n and m\':', dict(sorted(sh.items())))
        inface = sum(1 for k in range(N) if TP[k] and set(TP[k]) <= set(T[k]))
        print('   m_n lies on the minimal face of m\' (all facets tight at m\' are tight at m_n):', inface, 'of', sum(1 for t in TP if t), "(m' on the boundary)")
        report('d_M is a function of id mod 7', [ID[k] % 7 for k in range(N)], dm)
        anyq = [q for q in QS if consistency([ID[k] % q for k in range(N)], dm)[3] == 0 and consistency([ID[k] % q for k in range(N)], dm)[1] > 0]
        print('   d_M a function of id mod q for q in:', anyq if anyq else 'none')
        rp = Counter(len(set(T[k])) - len(set(TP[k])) for k in range(N))
        print('   (#tight facets at m_n) - (#tight at m\'):', dict(sorted(rp.items())))
