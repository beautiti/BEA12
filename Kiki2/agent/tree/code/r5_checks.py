"""Round 5: recheck on the raw data (stage2_colex_formal.csv, sha256 fd6e00da...) the repeated (x,C) pair 8151/8152.
Checks: annual-period counter id == 100*yy + ord (V048), Jan-1 events (V050), whether the pair is a split of delta once
the counter and the A1b (Jan-1) input are part of the state/input.
usage: python3 -I r5_checks.py <stage2.csv>"""
import sys, csv, hashlib, datetime, collections
p = sys.argv[1]
print('input sha256', hashlib.sha256(open(p, 'rb').read()).hexdigest())
R = list(csv.DictReader(open(p)))
D = [datetime.date.fromisoformat(r['date']) for r in R]
ID = [int(r['id']) for r in R]; SEG = [r['segment'] for r in R]
X = [tuple(sorted(int(r[k]) for k in 'QWERTy')) for r in R]; C = [int(r['Abc']) for r in R]
CUT = datetime.date(1999, 8, 24)   # annual period = records up to 1999-08-24 (Z4, Def 2.7; robot/verify.py)
# ord inside the calendar year among annual-period records
ordv = {}; cnt = collections.Counter()
for i in range(len(R)):
    if D[i] <= CUT:
        cnt[D[i].year] += 1; ordv[i] = cnt[D[i].year]
s3 = [i for i in range(len(R)) if SEG[i] == 'S3']
ok3 = sum(ID[i] == 100 * (D[i].year % 100) + ordv[i] for i in s3)
print('S3 records', len(s3), '; id == 100*yy + ord :', ok3, 'of', len(s3))
jan1 = sum(1 for i in range(len(R) - 1) if D[i + 1] <= CUT and D[i + 1].year != D[i].year)
print('Jan-1 events between consecutive annual-period records:', jan1)
pairs = collections.defaultdict(list)
for i in range(len(R)): pairs[(X[i], C[i])].append(i)
rep = [v for v in pairs.values() if len(v) > 1]
print('repeated (x,C) states in all', len(R), 'records:', len(rep))
for v in rep:
    for i in v:
        print('  id %d date %s seg %s yy %d ord %d x %s C %d' % (ID[i], D[i], SEG[i], D[i].year % 100, ordv.get(i, -1), X[i], C[i]))
    for i in v:
        j = i + 1
        h = (D[j] - D[i]).days; yc = D[j].year != D[i].year
        print('  transition id %d -> id %d : h=%d weekday %s->%s Jan-1 event (A1b counter reset)=%s ; ord %d -> %d' % (
            ID[i], ID[j], h, D[i].strftime('%a'), D[j].strftime('%a'), yc, ordv[i], ordv[j]))
full = collections.Counter((X[i], C[i], ordv.get(i, ID[i])) for i in range(len(R)))
print('repeated full states (x, C, counter) in all records:', sum(1 for v in full.values() if v > 1))
# determinism with the A1b input: (state, input) -> successor, input = (weekday_n, h, Jan-1 flag)
delta = collections.defaultdict(set)
for i in range(len(R) - 1):
    if SEG[i] != SEG[i + 1]: continue
    inp = (D[i].weekday(), (D[i + 1] - D[i]).days, D[i + 1].year != D[i].year)
    delta[((X[i], C[i]), inp)].add((X[i + 1], C[i + 1]))
print('(x,C)+input contexts', len(delta), '; contexts with more than one successor (splits):', sum(1 for v in delta.values() if len(v) > 1))
delta0 = collections.defaultdict(set)
for i in range(len(R) - 1):
    if SEG[i] != SEG[i + 1]: continue
    delta0[((X[i], C[i]), (D[i].weekday(), (D[i + 1] - D[i]).days))].add((X[i + 1], C[i + 1]))
print('same, input without the Jan-1 flag: contexts with more than one successor:', sum(1 for v in delta0.values() if len(v) > 1))
