"""Empty (C, weekday) cells in S11 vs. permutation null (C shuffled across records).
usage: python3 -I empty_cells.py <stage2.csv>"""
import sys, csv, random, datetime, collections
rows = [r for r in csv.DictReader(open(sys.argv[1])) if r['segment'] == 'S11']
wd = [datetime.date.fromisoformat(r['date']).strftime('%a') for r in rows]
C = [int(r['Abc']) for r in rows]
days = sorted(set(wd)); K = 7
def empty(cs):
    seen = set(zip(cs, wd)); return K * len(days) - len(seen)
obs = empty(C)
rnd = random.Random(1749); null = []
for _ in range(5000):
    cs = C[:]; rnd.shuffle(cs); null.append(empty(cs))
print('S11 records', len(rows), 'weekday counts', dict(collections.Counter(wd)))
print('observed empty (C,weekday) cells', obs, 'of', K * len(days))
print('permutation null: mean %.2f, P(empty>=obs) %.4f' % (sum(null) / len(null), sum(n >= obs for n in null) / len(null)))
