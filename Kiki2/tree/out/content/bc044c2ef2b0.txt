# 06: מצב חבוי (מכונת Mealy סופית) על כל המערכת S1–S11 כרצף אחד של 4,558 רשומות.
# הקלט של צעד n: a_n (פרמטרי הלוח של הרשומה n+1). הפלט: out_n (C_{n+1}, או הרשומה המלאה (x,C)_{n+1}).
# שני מיקומים n,m "בלתי מתיישבים" אם קיים d>=0 עם a_{n+i}=a_{m+i} לכל i<=d ו-out_{n+d} != out_{m+d}:
# במכונה דטרמיניסטית הם לא יכולים להיות באותו מצב. קליקה של מיקומים בלתי מתיישבים בגודל L => כל מכונה צריכה >= L מצבים [הוכח].
# גרסת איפוס: המכונה חוזרת למצב התחלתי q0 בתחילת כל בלוק (26 בלוקים) -- אם שתי התחלות בלוק בלתי מתיישבות, אין מכונה כזו בכלל.
import sys; sys.path.insert(0, '/home/user/Mor99_titi2/angel33/limit/run2/computations')
from common import *
import numpy as np
from math import log2, comb

R = load()
N = len(R)
B = blocks(R)
starts = [n for n in range(N) if n == 0 or B[n] != B[n - 1]]
print('records', N, 'blocks', len(starts))

INPUTS = {
    '(seg,φ_{n+1})': lambda n: (R[n + 1]['seg'], R[n + 1]['phi']),
    '(seg,φ_{n+1},h_n)': lambda n: (R[n + 1]['seg'], R[n + 1]['phi'], R[n + 1]['t'] - R[n]['t']),
    '(seg,φ_{n+1},h_n,cls_{n+1})': None,
}
cls = classify(R)
INPUTS['(seg,φ_{n+1},h_n,cls_{n+1})'] = lambda n: (R[n + 1]['seg'], R[n + 1]['phi'], R[n + 1]['t'] - R[n]['t'], cls[n + 1])
OUTPUTS = {'C_{n+1}': lambda n: R[n + 1]['C'], '(x,C)_{n+1}': lambda n: (R[n + 1]['x'], R[n + 1]['C'])}


def incompat_matrix(a, o):
    M = len(a)
    A = np.array(a); O = np.array(o)
    inc = np.zeros((M, M), dtype=bool)
    for dlt in range(1, M):
        eq = A[:M - dlt] == A[dlt:]
        neq = O[:M - dlt] != O[dlt:]
        L = M - dlt
        idx = np.arange(L)
        big = L + 1
        # next index >= i where eq is False
        nf = np.where(~eq, idx, big)
        nf = np.minimum.accumulate(nf[::-1])[::-1]
        # next index >= i where eq & neq
        nx = np.where(eq & neq, idx, big)
        nx = np.minimum.accumulate(nx[::-1])[::-1]
        v = nx < nf
        inc[idx, idx + dlt] = v
        inc[idx + dlt, idx] = v
    return inc


def greedy_clique(inc, orders):
    best = []
    for order in orders:
        cl = []
        cand = np.ones(inc.shape[0], dtype=bool)
        for v in order:
            if cand[v]:
                cl.append(v)
                cand &= inc[v]
        if len(cl) > len(best): best = cl
    return best


for iname, fi in INPUTS.items():
    a_raw = [fi(n) for n in range(N - 1)]
    codes = {k: i for i, k in enumerate(sorted(set(a_raw), key=str))}
    a = [codes[k] for k in a_raw]
    for oname, fo in OUTPUTS.items():
        o_raw = [fo(n) for n in range(N - 1)]
        oc = {k: i for i, k in enumerate(sorted(set(o_raw), key=str))}
        o = [oc[k] for k in o_raw]
        inc = incompat_matrix(a, o)
        deg = inc.sum(1)
        rng = np.random.RandomState(0)  # סדרי סריקה קבועים לחיפוש חמדני; התוצאה היא חסם תחתון מוכח לכל סדר
        orders = [np.argsort(-deg, kind='stable')] + [rng.permutation(N - 1) for _ in range(20)]
        cl = greedy_clique(inc, orders)
        # אימות הקליקה
        sub = inc[np.ix_(cl, cl)]
        ok = sub.sum() == len(cl) * (len(cl) - 1)
        # גרסת איפוס: מיקומי ההתחלה של כל בלוק (המצב לפני הפקת הרשומה הראשונה בבלוק הוא q0)
        bs = [s - 1 for s in starts if s >= 1]  # צעד s-1 מפיק את רשומה s
        bad = [(R[i + 1]['date'].isoformat(), R[j + 1]['date'].isoformat()) for ii, i in enumerate(bs) for j in bs[ii + 1:] if inc[i, j]]
        print(f'input {iname} | output {oname}: distinct inputs={len(codes)} distinct outputs={len(oc)} '
              f'| incompatible pairs={int(inc.sum() // 2)} | clique lower bound on #states = {len(cl)} (verified={ok}) | upper bound = {N - 1} (counter)')
        print(f'    reset-at-each-block variant: incompatible pairs among the {len(bs)} block starts = {len(bad)}'
              + (' -> NO machine of ANY size with this input resets at every block' if bad else ''), bad[:3])

print('\n=== description length: what a keyed generator would have to reproduce ===')
bitsC = sum(log2(r['K']) for r in R)
bitsO = sum(log2(comb(r['NA'], 6) * ((r['NA'] - 6) if r['seg'] in TYPE_I else r['K'])) for r in R)
print(f'Σ log2 K over 4558 records = {bitsC:.1f} bits;  Σ log2 |Ω_n| = {bitsO:.1f} bits')
print('A generator with a fixed algorithm and a b-bit key yields at most 2^b sequences; for b < these totals most sequences are not in its image,')
print('but deciding whether THIS sequence is in the image requires the algorithm itself (and 2^b work). [הוכח, ספירה]')
done()
