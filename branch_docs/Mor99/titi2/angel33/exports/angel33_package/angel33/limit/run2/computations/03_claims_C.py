# 03: הכרעה בטענות טבלה 2 על כל S1–S11:
#  (א) היום בשבוע -> C   (ב) id mod q -> C_{n+1} מול "ביקורת" id_{n+1} mod q   (ג) C מול x (יחס, כיוון)
import sys; sys.path.insert(0, '/home/user/Mor99_titi2/angel33/limit/run2/computations')
from common import *
from collections import Counter, defaultdict

R = load()
T = transitions(R)

print('=== (א) φ -> C ===')
pairs = [((r['seg'], r['phi']), r['C']) for r in R]
print('whole system key (seg,φ) -> C: (keys, contradicting keys, keys with >=2 records) =', conflicts(pairs))
for s in SEGS:
    rs = [r for r in R if r['seg'] == s]
    K = rs[0]['K']; NA = rs[0]['NA']
    for p in sorted({r['phi'] for r in rs}):
        cs = [r['C'] for r in rs if r['phi'] == p]
        miss = sorted(set(range(1, K + 1)) - set(cs))
        print(f'  {s} K={K} φ={p}: records={len(cs)} distinct C={len(set(cs))} missing C values={miss if len(miss) <= 12 else str(len(miss)) + " values"}'
              + ('  [records < K: missing values are forced by counting]' if len(cs) < K else ''))
    # כל C חסר במשטר כולו?
    allc = {r['C'] for r in rs}
    print(f'  {s}: C values missing in the whole regime: {sorted(set(range(1, K + 1)) - allc)}')

print('\n=== (ב) id mod q -> C_{n+1} ===')
# קודם: היחס בין id_n ל-id_{n+1} על המעברים
step = Counter(R[n + 1]['id'] - R[n]['id'] for n in T)
print('id_{n+1}-id_n over 4547 within-regime transitions:', dict(step))
for q in [2, 3, 7, 14, 49]:
    line = []
    for scope in SEGS + ['ALL']:
        Ts = [n for n in T if scope == 'ALL' or R[n]['seg'] == scope]
        a = conflicts([((R[n]['seg'], R[n]['C'], R[n + 1]['phi'], R[n]['id'] % q), R[n + 1]['C']) for n in Ts])
        b = conflicts([((R[n]['seg'], R[n]['C'], R[n + 1]['phi'], R[n + 1]['id'] % q), R[n + 1]['C']) for n in Ts])
        # השוואת חלוקות: האם שתי החלוקות של המעברים זהות כחלוקות?
        def part(f):
            D = defaultdict(set)
            for n in Ts: D[f(n)].add(n)
            return {frozenset(v) for v in D.values()}
        same = part(lambda n: (R[n]['seg'], R[n]['C'], R[n + 1]['phi'], R[n]['id'] % q)) == \
               part(lambda n: (R[n]['seg'], R[n]['C'], R[n + 1]['phi'], R[n + 1]['id'] % q))
        base = conflicts([((R[n]['seg'], R[n]['C'], R[n + 1]['phi']), R[n + 1]['C']) for n in Ts])
        line.append(f"{scope}: base{base[:2]} id_n{a[:2]} id_n+1{b[:2]} samePartition={same}")
    print(f'q={q}:')
    for l in line: print('   ', l)
# הצגה ישירה: n mod q במקום id
print('\nid ≡ n - 575 in counter period, so id mod q is the record index n mod q (shifted). Check id mod q == (n-575) mod q for all n>=?:')
cp = [r for r in R if r['date'] > datetime.date(1999, 8, 24)]
print('  counter-period records', len(cp), 'id == n-575:', sum(r['id'] == r['n'] - 575 for r in cp))
# q מינימלי שבו המפתח (seg,C_n,φ_{n+1}, n mod q) סוגר את כל הסתירות -- ומה כיסוי המפתחות המשותפים
print('\nminimal q (<=4600) such that key (seg,C_n,φ_{n+1}, id_n mod q) -> C_{n+1} has 0 contradictions:')
for scope in SEGS + ['ALL']:
    Ts = [n for n in T if scope == 'ALL' or R[n]['seg'] == scope]
    found = None
    for q in range(1, 4601):
        k, bad, multi = conflicts([((R[n]['seg'], R[n]['C'], R[n + 1]['phi'], R[n]['id'] % q), R[n + 1]['C']) for n in Ts])
        if bad == 0:
            found = (q, k, multi); break
    if found:
        q, k, multi = found
        # כמה מעברים יושבים במפתח משותף
        D = Counter((R[n]['seg'], R[n]['C'], R[n + 1]['phi'], R[n]['id'] % q) for n in Ts)
        cov = sum(c for c in D.values() if c > 1)
        print(f'  {scope}: transitions={len(Ts)} minimal q={q}: keys={k}, keys shared by >=2 transitions={multi}, transitions in shared keys={cov}')
    else:
        print(f'  {scope}: none up to 4600')

print('\n=== (ג) C ו-x: האם C פונקציה של x? (מפתחות x שחוזרים בתוך משטר) ===')
for s in SEGS:
    rs = [r for r in R if r['seg'] == s]
    k, bad, multi = conflicts([(r['x'], r['C']) for r in rs])
    print(f'  {s}: distinct x={k}, x values occurring >=2 times={multi}, of them with different C={bad}')
k, bad, multi = conflicts([((r['seg'], r['x']), r['C']) for r in R])
print('  ALL (seg,x)->C:', k, bad, multi)
k, bad, multi = conflicts([((r['seg'], r['j']), r['C']) for r in R])
print('  ALL (seg,j)->C:', k, bad, multi)
k, bad, multi = conflicts([((r['seg'], r['C']), r['j']) for r in R])
print('  ALL (seg,C)->j:', k, bad, multi)
done()
