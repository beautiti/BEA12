"""test_combinadics.py - verification of kim2_code/combinadics.py.

Every check runs against the sha256-pinned raw records file, or is an exhaustive
enumeration of a space small enough to enumerate. No report, no derived CSV and
no number copied from a document is used as input.

Run from the repository root:  python3 -I kim2_code/test_combinadics.py
"""
import csv, hashlib, itertools, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from combinadics import (binom, rank_colex, unrank_colex, z_encode, z_decode,
                         j_index, MixedRadix)

RAW = 'analysis_scripts/stage2_formal/stage2_colex_formal.csv'
SHA = 'fd6e00da249cae3b6180d43fc2f699ec4bda6b2554977912154485831871eb7e'
X6 = ('Q', 'W', 'E', 'R', 'T', 'y')

fails = []


def chk(tag, label, ok, extra=''):
    print(f'{tag} | {"PASS" if ok else "FAIL"} | {label}' + (f' | {extra}' if extra else ''))
    if not ok:
        fails.append(tag)


def rep(tag, label, value):
    print(f'{tag} | REPORT | {label} | {value}')


# ---- input ----------------------------------------------------------------
h = hashlib.sha256(open(RAW, 'rb').read()).hexdigest()
chk('C000', 'input sha256 pinned', h == SHA, h)

rows = list(csv.DictReader(open(RAW, encoding='utf-8')))
chk('C001', 'records = 4558', len(rows) == 4558, len(rows))

recs = []
for r in rows:
    x = tuple(int(r[c]) for c in X6)
    recs.append((r['segment'], x, int(r['Abc'])))

# regime radices read from the data itself, never from a table
reg = {}
for s, x, C in recs:
    N_A, K = reg.get(s, (0, 0))
    reg[s] = (max(N_A, max(x)), max(K, C))
chk('C002', 'regimes = 11', len(reg) == 11, len(reg))
rep('C003', 'radix per regime (N_A,K) read from data',
    ' '.join(f'{s}:{reg[s][0]},{reg[s][1]}' for s in sorted(reg, key=lambda t: int(t[1:]))))

# ---- binomial table -------------------------------------------------------
chk('C010', 'binom(37,6) = 2,324,784', binom(37, 6) == 2324784, binom(37, 6))
chk('C011', 'binom edge cases zero',
    binom(5, -1) == 0 and binom(5, 6) == 0 and binom(-1, 0) == 0)
chk('C012', 'Pascal identity on 0<=k<=n<=40',
    all(binom(n, k) == binom(n - 1, k) + binom(n - 1, k - 1)
        for n in range(1, 41) for k in range(0, n + 1)))

# ---- exhaustive bijectivity on a space small enough to enumerate ----------
for N, k in ((12, 6), (10, 4), (9, 3)):
    tot = binom(N, k)
    seen = [None] * tot
    bad = 0
    for x in itertools.combinations(range(1, N + 1), k):
        r = rank_colex(x)
        if not 0 <= r < tot or seen[r] is not None:
            bad += 1
        else:
            seen[r] = x
        if unrank_colex(r, k) != x:
            bad += 1
    chk(f'C02{N}', f'rank_colex bijective and unrank exact on C({N},{k})={tot}',
        bad == 0 and all(s is not None for s in seen), f'bad={bad}')

# colex order is the order rank induces
cs = list(itertools.combinations(range(1, 13), 6))
chk('C030', 'rank_colex is monotone in colex order (reversed tuples)',
    [rank_colex(x) for x in sorted(cs, key=lambda t: tuple(reversed(t)))]
    == list(range(len(cs))))

# ---- the raw records ------------------------------------------------------
bad_rt = bad_s4 = bad_asc = 0
unsorted = []
for s, x, C in recs:
    N_A, K = reg[s]
    m = MixedRadix(s, N_A, K)
    xs = tuple(sorted(x))
    if xs != x:
        unsorted.append((s, x))
        continue                      # L0': not in the domain of rank_colex
    bad_asc += len(set(x)) != 6
    z = m.encode(x, C)
    if m.decode(z) != (x, C):
        bad_rt += 1
    if z % K != C - 1:
        bad_s4 += 1

chk('C100', 'z roundtrip exact on every in-domain record',
    bad_rt == 0, f'{len(recs)-len(unsorted)} records, bad={bad_rt}')
chk('C101', 'law S4  z mod K = C-1  holds by construction', bad_s4 == 0)
chk('C102', 'all in-domain records strictly ascending', bad_asc == 0)
rep('C103', 'records refused by L0 (stored unsorted, NOT sorted away)',
    f'{len(unsorted)} {unsorted}')

# the mixed-radix identity, per regime, no mixing
bad_id = 0
by_reg = {}
for s, x, C in recs:
    by_reg.setdefault(s, []).append((x, C))
for s, seq in by_reg.items():
    N_A, K = reg[s]
    m = MixedRadix(s, N_A, K)
    for (x0, C0), (x1, C1) in zip(seq, seq[1:]):
        if tuple(sorted(x0)) != x0 or tuple(sorted(x1)) != x1:
            continue
        dz, dC = m.encode(x1, C1) - m.encode(x0, C0), C1 - C0
        dr = m.rank(x1) - m.rank(x0)
        if dz != K * dr + dC or (dz - dC) % K != 0:
            bad_id += 1
chk('C110', 'dz = K*drank + dC  and  dz = dC (mod K)  on every transition',
    bad_id == 0, f'bad={bad_id}')

# ---- scope of z: rule 6.3 -------------------------------------------------
m11 = MixedRadix('S11', 37, 7)
chk('C200', '|D_S11| = 16,273,488 (DOMAIN layer, not Omega)',
    m11.card_D() == 16273488, m11.card_D())
chk('C201', 'z is ONTO D_r: endpoints decode',
    m11.decode(0) == ((1, 2, 3, 4, 5, 6), 1)
    and m11.decode(m11.card_D() - 1) == ((32, 33, 34, 35, 36, 37), 7))
try:
    m11.decode(m11.card_D())
    ok = False
except ValueError:
    ok = True
chk('C202', 'z refuses a value outside [0,|D_r|)', ok)
try:
    MixedRadix('S10', 37, 8).encode((1, 2, 3, 4, 5, 6), 8) and MixedRadix('S11', 37, 7).encode((1, 2, 3, 4, 5, 6), 8)
    ok = False
except ValueError:
    ok = True
chk('C203', 'M3 refused at the encoder: C>K raises', ok)
try:
    rank_colex((2, 2, 3, 4, 5, 6))
    ok = False
except ValueError:
    ok = True
chk('C204', 'rank_colex refuses a non-ascending tuple', ok)

# ---- j, independently of any stored column -------------------------------
jd = {}
for s, x, C in recs:
    jd.setdefault(s, []).append(j_index(x, C))
rep('C300', 'max j per regime',
    ' '.join(f'{s}:{max(v)}' for s, v in sorted(jd.items(), key=lambda t: int(t[0][1:]))))

print(f'SUMMARY | failures | {len(fails)}' + (f' | {fails}' if fails else ''))
sys.exit(1 if fails else 0)
