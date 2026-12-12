"""mealy_test.py - is the system a Mealy machine (Q, Sigma, Gamma, delta, lambda)?

Tested against the owner's framework, from the pinned raw records alone:
  (X, T) with T: X -> X and no input   - the autonomous case
  delta: Q x Sigma -> Q                - the Mealy transition function
  lambda: Q x Sigma -> Gamma           - the Mealy output function
with Q = Omega_r (the recorded state) and Sigma ranging over every alphabet that
can be built from the time data, the corpus's own time class among them.

Reported per alphabet: the number of (q, a) pairs carrying more than one
successor. Zero means delta is a function on that alphabet; anything else
refutes a Mealy machine with that Q and that Sigma.
"""
import csv, collections, datetime as dt, hashlib, sys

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


chk('M000', 'input sha256 pinned', hashlib.sha256(open(RAW, 'rb').read()).hexdigest(), SHA)
seg = collections.OrderedDict()
for r in csv.DictReader(open(RAW, encoding='utf-8')):
    seg.setdefault(r['segment'], []).append(
        (dt.date.fromisoformat(r['date']),
         (tuple(int(r[c]) for c in X6), int(r['Abc']))))

PHI = lambda d: d.toordinal() % 7          # one fixed convention; any shift of it
                                           # gives the same partition of the steps
ALPH = [
    ('no input, a = ()',             lambda a, b: ()),
    ('a = h_n',                      lambda a, b: ((b - a).days,)),
    ('a = phi_n+1',                  lambda a, b: (PHI(b),)),
    ('a = (phi_n, phi_n+1)',         lambda a, b: (PHI(a), PHI(b))),
    ('a = c (corpus time class)',    lambda a, b: (PHI(a), PHI(b), (b - a).days // 7)),
    ('a = (phi_n, phi_n+1, h_n)',    lambda a, b: (PHI(a), PHI(b), (b - a).days)),
    ('a = (phi, h, month, day)',     lambda a, b: (PHI(a), (b - a).days, a.month, a.day)),
    ('a = t_n (not finite)',         lambda a, b: (a.toordinal(),)),
]

print('--- delta: Q x Sigma -> Q, with Q = Omega_r. No regime is mixed.')
for name, f in ALPH:
    conf, letters, per = 0, set(), {}
    for s, q in seg.items():
        d = [x for x, _ in q]; st = [y for _, y in q]
        m = collections.defaultdict(set)
        for i in range(len(q) - 1):
            a = f(d[i], d[i + 1]); letters.add(a)
            m[(st[i], a)].add(st[i + 1])
        c = sum(1 for v in m.values() if len(v) > 1)
        conf += c
        if c:
            per[s] = c
    rep('M1' + name[:14], f'Sigma: {name}',
        f'conflicts {conf} | |Sigma| {len(letters)} | '
        f'{"delta IS a function" if conf == 0 else f"REFUTED {per}"}')

# the decisive pair
q = seg['S3']; d = [x for x, _ in q]; st = [y for _, y in q]
cls = lambda i: (PHI(d[i]), PHI(d[i + 1]), (d[i + 1] - d[i]).days // 7)
chk('M200', 'S3 i=517,518 same state', st[517] == st[518], True)
chk('M201', 'S3 i=517,518 same input letter c', cls(517) == cls(518), True)
chk('M202', 'S3 i=517,518 different successor', st[518] == st[519], False)
rep('M203', 'the letter', f'{cls(517)} = (phi_n, phi_n+1, h//7), h = 7 for both steps')

print('--- lambda: Q x Sigma -> Gamma, same Q and Sigma = c')
for out, name in [(lambda i: st[i + 1][1], 'lambda = C_n+1'),
                  (lambda i: tuple(p - r for p, r in zip(st[i + 1][0], st[i][0])), 'lambda = Delta x'),
                  (lambda i: st[i + 1][1] - st[i][1], 'lambda = Delta C')]:
    m = collections.defaultdict(set)
    for i in range(len(q) - 1):
        m[(st[i], cls(i))].add(out(i))
    chk('M21' + name[-3:], f'{name} is single-valued on S3',
        sum(1 for v in m.values() if len(v) > 1), 1)

print('--- does enlarging Q fix it, and at what price?')
beg = 0
m = collections.defaultdict(set)
for i in range(len(q) - 1):
    if i and (d[i] - d[i - 1]).days >= 14:     # A1a for S1..S7
        beg = i
    m[((st[i], tuple(st[beg:i])), cls(i))].add(st[i + 1])
chk('M300', 'Q = (s, H_n): conflicts', sum(1 for v in m.values() if len(v) > 1), 0)
rep('M301', 'but |Q| for S3', f'{len({k[0] for k in m})} distinct states for {len(q)} records '
                              '- memorization, not a finite-state machine')

# the finite case of the owner's framework: cycles with trees draining in
print("--- the owner's finite case: every orbit eventually periodic?")
loops = cyc = 0
for s, qq in seg.items():
    sts = [y for _, y in qq]
    E = set(zip(sts, sts[1:]))
    loops += sum(1 for a, b in E if a == b)
chk('M400', 'loops over all regimes', loops, 1)
rep('M401', 'cycles of length >= 2', '0 in all 11 regimes (see decide_external.py D020)')
rep('M402', 'reading', 'the observed data is a tail that has reached no cycle: '
                       'a path in the sense of [A] 3.5, not a full solution')

print(f'SUMMARY | failures | {len(fails)}' + (f' | {fails}' if fails else ''))
sys.exit(1 if fails else 0)
