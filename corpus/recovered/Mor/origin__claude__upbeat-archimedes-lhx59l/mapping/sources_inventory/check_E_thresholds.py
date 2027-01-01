"""C3b (05_UNIT_MAP א.16): E2, E4, E6, E7 hold on 1,743/1,749; exceptions 2011-08-30, 2013-09-15, 2015-04-04, 2015-07-28,
2021-04-12, 2022-11-01. Threshold values = spec / W328 ones (SYSTEM_UNDERSTANDING §9 #5; SYSTEM_LAWS_READING ח5):
E2 Abc ∉ {T, y}; E3 Abc ≤ R; E4 Q ≤ 23; E5 y ≥ 11; E6 longest run of consecutive values ≤ 4; E7 41 ≤ Σx ≤ 182.
E2/E3 reading from the repo script (constraints-type code, blob found by grep); thresholds from the documents."""
import csv
R = [r for r in csv.DictReader(open('../decisions/input_from_raw_S.csv')) if r['segment'] == 'S11']
def run(x):
    b = c = 1
    for a, d in zip(x, x[1:]): c = c + 1 if d == a + 1 else 1; b = max(b, c)
    return b
fails = {}
for r in R:
    x = [int(r[c]) for c in 'Q W E R T y'.split()]; C = int(r['Abc'])
    E = dict(E2=C not in (x[4], x[5]), E3=C <= x[3], E4=x[0] <= 23, E5=x[5] >= 11, E6=run(x) <= 4, E7=41 <= sum(x) <= 182)
    bad = [k for k, v in E.items() if not v]
    if bad: fails[r['date']] = bad
for k in 'E2 E3 E4 E5 E6 E7'.split(): print(k, 'fail', sum(k in v for v in fails.values()))
print('records failing any of E2,E4,E6,E7:', sorted(d for d, v in fails.items() if set(v) & {'E2', 'E4', 'E6', 'E7'}))
print('detail:', fails)
