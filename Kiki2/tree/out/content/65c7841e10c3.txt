"""regularity_test.py - two yes/no questions, answered from the pinned raw file.

Q1  Can block legality be decided reading left to right with finitely many
    summary states, or does it need an unbounded counter?
Q2  Can the reset-time rule be computed by an automaton reading t in base k
    (Thue-Morse style), or is it something else - primality, say?
"""
import collections, csv, datetime as dt, hashlib, sys

RAW = 'analysis_scripts/stage2_formal/stage2_colex_formal.csv'
SHA = 'fd6e00da249cae3b6180d43fc2f699ec4bda6b2554977912154485831871eb7e'
X6 = ('Q', 'W', 'E', 'R', 'T', 'y')
fails = []


def chk(tag, label, got, want):
    ok = got == want
    print(f'{tag} | {"PASS" if ok else "FAIL"} | {label} | got {got} | want {want}')
    if not ok:
        fails.append(tag)


def rep(tag, label, v):
    print(f'{tag} | REPORT | {label} | {v}')


chk('R000', 'input sha256 pinned', hashlib.sha256(open(RAW, 'rb').read()).hexdigest(), SHA)
seg = collections.OrderedDict()
for r in csv.DictReader(open(RAW, encoding='utf-8')):
    seg.setdefault(r['segment'], []).append(
        (dt.date.fromisoformat(r['date']), r['id'],
         tuple(int(r[c]) for c in X6), int(r['Abc'])))
THR = {s: (7 if int(s[1:]) >= 8 else 14) for s in seg}


def blocks(s):
    q = seg[s]
    out = [[0]]
    for i in range(1, len(q)):
        (out.append([i]) if (q[i][0] - q[i - 1][0]).days >= THR[s] else out[-1].append(i))
    return out


# ---- Q1 -------------------------------------------------------------------
print('--- Q1  block legality: bounded window, or unbounded memory?')
mx = 0; rx_tot = 0; ex = []
for s in seg:
    bs = blocks(s)
    mx = max(mx, max(len(b) for b in bs))
    for bi, b in enumerate(bs):
        c = collections.Counter(seg[s][i][2] for i in b)
        for x, n in c.items():
            if n > 1:
                rx_tot += n - 1
                ex.append((s, bi, len(b), x, [(seg[s][i][0].isoformat(), seg[s][i][1],
                                               seg[s][i][3]) for i in b if seg[s][i][2] == x]))
rep('R100', 'longest block in the system', mx)
chk('R101', 'block length has no a priori bound: it ends only when h >= threshold',
    all(all((seg[s][b[i + 1]][0] - seg[s][b[i]][0]).days < THR[s]
            for i in range(len(b) - 1)) for s in seg for b in blocks(s)), True)
# the one clause of the candidate formula that WOULD need unbounded memory:
# "x in ... \ {x_k}_{k=b(n)}^{n}" of robot/06 section 10.6 - no repeat inside H_n
chk('R110', 'repeats of x inside one block (refutes the no-repeat clause)', rx_tot, 2)
for i, (s, bi, bl, x, where) in enumerate(ex):
    rep(f'R11{i+1}', f'counterexample in {s}, block {bi} of length {bl}', f'x={x} at {where}')
# every law of the system is per-record or pairwise
ok = tot = 0
for s, q in seg.items():
    for a, b in zip(q, q[1:]):
        tot += 1
        ok += (b[0].toordinal() % 7) == ((a[0].toordinal() + (b[0] - a[0]).days) % 7)
chk('R120', 'Z1 phi_{n+1} = phi_n + h_n (mod 7): a 7-state counter', (ok, tot), (4547, 4547))
rep('R121', 'window of each law',
    'M1-M4, S1-S5, Z2, Z3, Z4, Y1 are per record; Z1, L2, L3 and the 117 Theta '
    'constraints relate record n to n+1. Window <= 2, so a summary state of '
    '(previous record, phi) suffices')
rep('R122', 'bound on the number of summary states for S11',
    f'|Omega_S11| * 7 = {16211398 * 7:,} - large, and finite')
rep('R130', 'ANSWER Q1', 'YES. Finitely many summary states suffice. No unbounded '
    'counter is needed. The only clause that would have required unbounded memory '
    'is the no-repeat-inside-H_n clause of the candidate formula in section 10.6, '
    'and that clause is refuted by the data (R110): it is a candidate, marked '
    '"not tested", not a law.')

# ---- Q2 -------------------------------------------------------------------
print('--- Q2  the reset rule: a base-k automaton on t?')
T = []; R = []
for s, q in seg.items():
    for i in range(1, len(q)):
        T.append(q[i][0].toordinal())
        R.append((q[i][0] - q[i - 1][0]).days >= THR[s])
rep('R200', 'points tested / A1a breaks (regime changes excluded)', f'{len(T)} / {sum(R)}')
def modconflict(m):
    g = collections.defaultdict(set)
    for t, r in zip(T, R):
        g[t % m].add(r)
    return any(len(v) > 1 for v in g.values())
bad = sum(1 for m in range(2, 1201) if modconflict(m))
chk('R210', 'moduli m=2..1200 where the same t mod m gives both reset and no reset',
    bad, 1199)
rep('R211', 'reading', 'no congruence class of t decides the reset, at any modulus '
    'up to 1200, so no eventually periodic rule in t works')


def isprime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i:
            i += 1
        else:
            return False
    return True


pr = [isprime(t) for t in T]
a = sum(1 for p, r in zip(pr, R) if p and r)
b = sum(1 for p, r in zip(pr, R) if p and not r)
c = sum(1 for p, r in zip(pr, R) if not p and r)
d = sum(1 for p, r in zip(pr, R) if not p and not r)
chk('R220', 'primality of t vs reset (prime&reset, prime&no, comp&reset, comp&no)',
    (a, b, c, d), (0, 380, 15, 4152))
chk('R221', 'does primality decide the reset', not ((a and b) or (c and d)), False)
rep('R230', 'why no automaton on t can compute A1a',
    'the predicate at n is h_n >= threshold, and h_n = t_{n+1} - t_n. It is a '
    'function of the PAIR, not of t. An automaton reading t alone is given the '
    'wrong argument, in every base k')
rep('R231', 'the degenerate caveat', f'the OBSERVED reset set has {sum(R)} elements. '
    'Every finite set is eventually periodic and therefore k-automatic for every '
    'k >= 2. That is vacuous and proves nothing about the rule')
rep('R240', 'A1b, the counter reset, is different',
    'A1b fires on the Hebrew-week change. The week is the 7-day cycle anchored to '
    'a fixed weekday, so the predicate is t = const (mod 7): eventually periodic, '
    'hence k-automatic for every k >= 2. The anchor itself is disputed in the '
    'corpus (section 3.12, Tuesday against Saturday, differing in 1,561 of 1,748 '
    'pairs of S11), which changes the constant and not the periodicity')
rep('R250', 'ANSWER Q2', 'NO for A1a: not computable by any automaton reading t in '
    'any base, because the rule is not a function of t. And not primality either. '
    'YES for A1b: period 7, hence k-automatic for every k.')

print(f'SUMMARY | failures | {len(fails)}' + (f' | {fails}' if fails else ''))
sys.exit(1 if fails else 0)
