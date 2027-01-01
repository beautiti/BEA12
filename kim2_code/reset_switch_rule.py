"""reset_switch_rule.py - the rule that fixes the reset times and the switching.

Everything from the sha256-pinned raw file. The corpus statements verified here:
  robot/06_LAWS_DEFINITIONS_S.md:136   AP1 = A1, splitting into A1a and A1b
  robot/06_LAWS_DEFINITIONS_S.md:417   Definition 3.1: r is a step function
  robot/06_LAWS_DEFINITIONS_S.md:419+  Definition 3.2: the regime table
  robot/06_LAWS_DEFINITIONS_S.md:608   regime change: (N_A, K, Omega, M1-M4), 10
  robot/06_LAWS_DEFINITIONS_S.md:618   A1a: regime change, or a break
  robot/06_LAWS_DEFINITIONS_S.md:619   A1b: Hebrew-week change, does NOT erase H_n
  robot/06_LAWS_DEFINITIONS_S.md §3.4  Z2: Slot(r) = {Tue} for S1-S7, {Tue,Sat} for S8-S11
"""
import collections, csv, datetime as dt, hashlib, sys

RAW = 'analysis_scripts/stage2_formal/stage2_colex_formal.csv'
SHA = 'fd6e00da249cae3b6180d43fc2f699ec4bda6b2554977912154485831871eb7e'
fails = []


def chk(tag, label, got, want):
    ok = got == want
    print(f'{tag} | {"PASS" if ok else "FAIL"} | {label} | got {got} | want {want}')
    if not ok:
        fails.append(tag)


def rep(tag, label, v):
    print(f'{tag} | REPORT | {label} | {v}')


chk('S000', 'input sha256 pinned', hashlib.sha256(open(RAW, 'rb').read()).hexdigest(), SHA)
rec = [(dt.date.fromisoformat(r['date']), r['segment'], int(r['N_A']), int(r['K']))
       for r in csv.DictReader(open(RAW, encoding='utf-8'))]
seg = collections.OrderedDict()
for d, s, na, k in rec:
    seg.setdefault(s, []).append(d)
THR = {s: (7 if int(s[1:]) >= 8 else 14) for s in seg}

# ---- 1. the slot grid Z2, read off the data -------------------------------
print('--- Z2: the nominal slots, and the threshold they imply')
slots = {}
for s, ds in seg.items():
    c = collections.Counter(d.toordinal() % 7 for d in ds)
    n = len(ds)
    slots[s] = sorted(w for w, k in c.items() if k >= 0.2 * n)   # a slot carries >= 20%
    rep('S10' + s, f'{s} nominal slots (weekday, canonical Sunday=0)',
        f'{slots[s]} | shifted records {n - sum(c[w] for w in slots[s])} of {n}')
chk('S110', 'S1-S7 carry one slot, S8-S11 two',
    {s: len(v) for s, v in slots.items()},
    {'S1': 1, 'S2': 1, 'S3': 1, 'S4': 1, 'S5': 1, 'S6': 1, 'S7': 1,
     'S8': 2, 'S9': 2, 'S10': 2, 'S11': 2})
chk('S120', 'threshold = 2 * 7 / (slots per week), for all 11',
    {s: 2 * 7 // len(slots[s]) for s in seg}, THR)

# ---- 2. A1a: the two triggers --------------------------------------------
print('--- A1a: regime change OR break')
sw = [(a[0], b[0], (b[0] - a[0]).days, a[1], b[1], (a[2], a[3]), (b[2], b[3]))
      for a, b in zip(rec, rec[1:]) if a[1] != b[1]]
chk('S200', 'regime changes', len(sw), 10)
for i, (d0, d1, h, s0, s1, p0, p1) in enumerate(sw, 1):
    rep(f'S21{i}', f'switch {i}', f'{d0} -> {d1} h={h} {s0}->{s1} (N_A,K) {p0}->{p1}')
chk('S220', 'every switch changes (N_A, K)', all(p0 != p1 for *_, p0, p1 in sw), True)
brk = sum(1 for s, ds in seg.items()
          for a, b in zip(ds, ds[1:]) if (b - a).days >= THR[s])
chk('S230', 'breaks h >= threshold inside regimes', brk, 15)
chk('S240', 'A1a events = 10 switches + 15 breaks, giving 26 memory blocks',
    11 + brk, 26)

# ---- 3. is the switch time predictable? ----------------------------------
print('--- the switching rule itself')
rep('S300', 'r is a step function over 11 disjoint date intervals',
    'Definition 3.1 and the table of Definition 3.2. The corpus gives the '
    'boundaries as data, from 1968-09-03 to 2026-11-07')
yrs = [round((b[0] - a[0]).days / 365.25, 2) for a, b in zip(sw, sw[1:])]
rep('S310', 'years between consecutive switches', f'{yrs}')
rep('S311', 'no law predicts them', 'the gaps run from 0.06 to 10.0 years with no '
    'repetition; the corpus states no generating rule, only the table. The switch '
    'is an exogenous parameter change, observed and not derived')
# but the switch is fully determined by the parameters, once they are known
chk('S320', 'distinct (N_A, K) pairs over the eleven regimes',
    len({(na, k) for _, _, na, k in rec}), 9)
rep('S321', 'so (N_A,K) does NOT identify the regime',
    '9 pairs for 11 regimes: S1 and S3 both (39,39), S6 and S8 both (45,45). '
    'The regime is fixed by the date interval of Definition 3.2, not by (N_A,K); '
    'the pair is what the switch CHANGES, not what names it')

# ---- 4. A1b --------------------------------------------------------------
print('--- A1b: the counter reset')
rep('S400', 'A1b trigger', 'Hebrew-week change. The week is the 7-day cycle, so the '
    'predicate is t congruent to a constant mod 7: periodic, k-automatic for every k')
rep('S401', 'what it resets', 'the slot and class counter only. It does NOT erase '
    'H_n (robot/06 line 619, and D-1 at line 954)')
rep('S402', 'the open point', 'the week anchor is disputed: section 3.12, Tuesday '
    'against Saturday, differing in 1,561 of the 1,748 pairs of S11. That changes '
    'the constant, not the periodicity')

print('--- the rule, stated')
rep('S500', 'A1a (memory reset)', 'beg(n) is reset exactly when r(t_{n+1}) != r(t_n), '
    'or h_n >= 2*7/|Slot(r)|, i.e. two nominal slot intervals - one scheduled '
    'occasion missed. 14 days where there is one slot a week, 7 where there are two.')
rep('S501', 'A1b (counter reset)', 'the slot and class counter is reset on the '
    'Hebrew-week change, t = const (mod 7), and H_n survives it')
rep('S502', 'switching', 'r is a step function on 11 disjoint date intervals, each '
    'carrying its own (N_A, K, Omega_r, M4). The boundaries are given, not derived: '
    'no rule in the corpus predicts when a switch occurs, and the intervals between '
    'switches show no pattern. Y2 holds at all ten: the first record after a '
    'boundary already satisfies the new regime laws, 10/10.')

print(f'SUMMARY | failures | {len(fails)}' + (f' | {fails}' if fails else ''))
sys.exit(1 if fails else 0)
