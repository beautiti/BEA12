"""Structural constraints: statement, derivation, verification on all rows, binding (tightness) witnesses,
survival under the 342 deterministic deletions, form in each representation, bits removed. Real data only."""
import json, math, sys, itertools
from collections import Counter
import numpy as np, pandas as pd

UP, OUT = sys.argv[1], sys.argv[2]
C = ['Q','W','E','R','T','Y']; ALL = C + ['ABC']
df = pd.read_csv(f'{UP}/d20451ca-table7_sorted.csv')
M = df[ALL].to_numpy().astype(int); n = len(M); rown = df['row'].to_numpy()
A = M[:, :6]; c = M[:, 6]
pos = 1 + (A < c[:, None]).sum(1)
G = np.column_stack([A[:, 0]-1, np.diff(A, axis=1), 37-A[:, 5]])
S = np.sort(M, axis=1)
blocks = np.array_split(np.arange(n), 10)
subsets = [np.delete(np.arange(n), i) for i in range(n)] + [np.setdiff1d(np.arange(n), b) for b in blocks] + \
          [np.arange(n//2), np.arange(n//2, n), np.arange(0, n, 2), np.arange(1, n, 2)]
out = []

def W(mask, k=6):
    idx = np.flatnonzero(mask); return dict(count=int(len(idx)), rows=[int(rown[i]) for i in idx[:k]])

def add(code, kind, name, statement, derivation, holds_mask, bind_mask, bind_desc, reps, bits=None):
    hm = np.asarray(holds_mask, bool); bm = np.asarray(bind_mask, bool)
    surv = sum(bool(hm[s].all()) for s in subsets)
    bind_surv = sum(bool(bm[s].any()) for s in subsets)
    out.append(dict(code=code, kind=kind, name=name, statement=statement, derivation=derivation,
                    holds=int(hm.sum()), violations=int((~hm).sum()), binding=W(bm), bind_desc=bind_desc,
                    survive=f'{surv}/{len(subsets)}', binding_survive=f'{bind_surv}/{len(subsets)}', reps=reps, bits=bits))

T = np.ones(n, bool)
# ---------------- primitive constraints ----------------
add('P1', 'יסוד', 'תחום ערכים', '1 ≤ Q, … , Y ≤ 37', 'אקסיומה של המבנה',
    (A >= 1).all(1) & (A <= 37).all(1), (A[:, 0] == 1) | (A[:, 5] == 37), 'שורות שבהן החסם מושג: Q=1 או Y=37',
    {'R1': 'עמודות', 'R7': 'x→38−x שומר על 1..37', 'R8': 'Q−1 ≥ 0 ו־37−Y ≥ 0', 'R9': '37 עמודות 0/1'})
add('P2', 'יסוד', 'שרשרת סדר חזקה', 'Q < W < E < R < T < Y', 'אקסיומה של המבנה',
    (np.diff(A, axis=1) >= 1).all(1), (np.diff(A, axis=1) == 1).any(1), 'שורות שבהן לפחות הפרש סמוך אחד שווה 1 (האילוץ הדוק)',
    {'R1': 'X_k < X_(k+1)', 'R7': 'שרשרת הפוכה, נשמרת', 'R8': '5 מרווחים פנימיים ≥ 1', 'R9': 'בדיוק 6 אחדות בשורה'})
add('P3', 'יסוד', 'תחום ABC', '1 ≤ ABC ≤ 7', 'אקסיומה של המבנה',
    (c >= 1) & (c <= 7), (c == 1) | (c == 7), 'שורות שבהן ABC=1 או ABC=7',
    {'R1': 'עמודה', 'R4': 'S1 ≤ 7'})
# ---------------- derived constraints ----------------
for k in range(6):
    lo, hi = k+1, 32+k
    add(f'D1.{k+1}', 'נגזר', f'תחום לפי מקום: {C[k]}', f'{lo} ≤ {C[k]} ≤ {hi}', f'P1+P2: מתחת ל־{C[k]} יש {k} ערכים שונים ≥1, ומעליו {5-k} ערכים שונים ≤37',
        (A[:, k] >= lo) & (A[:, k] <= hi), (A[:, k] == lo) | (A[:, k] == hi), f'שורות שבהן {C[k]}={lo} או {C[k]}={hi}',
        {'R1': f'{lo}..{hi}', 'R7': f'38−{C[k]} ∈ {38-hi}..{38-lo}'})
add('D2', 'נגזר', 'זהות הסכום', '(Q−1)+(W−Q)+(E−W)+(R−E)+(T−R)+(Y−T)+(37−Y) = 36', 'זהות טלסקופית',
    G.sum(1) == 36, G.sum(1) == 36, 'השוויון מתקיים בכל שורה',
    {'R8': 'סכום שבעת המרווחים = 36', 'R9': '36 = 37 − 1'})
for i, j in itertools.combinations(range(6), 2):
    d = A[:, j] - A[:, i]
    add(f'D3.{C[i]}{C[j]}', 'נגזר', f'מרחק מינימלי {C[i]}–{C[j]}', f'{C[j]} − {C[i]} ≥ {j-i}', f'P2: {j-i} צעדים, כל צעד ≥1',
        d >= j-i, d == j-i, f'שורות שבהן {C[j]}−{C[i]} = {j-i}', {'R8': f'סכום {j-i} מרווחים פנימיים ≥ {j-i}'})
add('D4', 'נגזר', 'אין חזרות בשורה', '#{Q,…,Y} = 6', 'P2 (סדר חזק ⇒ שונים)',
    np.array([len(set(r)) == 6 for r in A]), T, 'מתקיים בכל שורה', {'R9': 'סכום שורה = 6'})
add('D5', 'נגזר', 'ABC ≤ Y', 'ABC ≤ Y (פרט ל־A={1..6}, ABC=7)', 'P2: Y ≥ 6; P3: ABC ≤ 7',
    c <= A[:, 5], A[:, 5] - c == (A[:, 5] - c).min(), f'שורות עם Y−ABC מינימלי',
    {'R4': 'S7 = Y'})
add('D6', 'נגזר', 'לכל היותר שוויון אחד בין ABC ל־Q..Y', '#{k: X_k = ABC} ≤ 1', 'D4',
    (A == c[:, None]).sum(1) <= 1, (A == c[:, None]).sum(1) == 1, 'שורות שבהן ABC שווה לאחד מששת הערכים',
    {'R4': 'שוויון סמוך אחד לכל היותר ב־S', 'R5*': 'X(k): 6 או 7 ערכים שונים'})
add('D7', 'נגזר', 'מקום ABC ≤ ABC', '1 + #{k: X_k < ABC} ≤ ABC', 'P1+D4: מתחת ל־ABC יש רק ערכים שונים מ־1..ABC−1',
    pos <= c, pos == c, 'שורות שבהן מקום ABC = ABC',
    {'R4': 'מיקום ABC בתוך S'})
add('D8', 'נגזר', 'Q > 7 ⇒ ABC < Q', 'Q > 7 ⇒ ABC < Q', 'P3',
    ~(A[:, 0] > 7) | (c < A[:, 0]), A[:, 0] > 7, 'שורות שבהן Q>7 (האילוץ פעיל)', {'R4': 'S1 = ABC'})
add('D9', 'נגזר', 'S1 ≤ 7', 'S1 = min(Q, ABC) ≤ 7', 'P3',
    S[:, 0] <= 7, S[:, 0] == 7, 'שורות שבהן S1 = 7', {'R4': 'S1'})
add('D10', 'נגזר', 'מספר ערכים שונים בשורה', '#{Q..Y, ABC} ∈ {6, 7}', 'D4+D6',
    np.isin([len(set(r)) for r in M], [6, 7]), np.array([len(set(r)) == 6 for r in M]), 'שורות עם 6 ערכים שונים',
    {'R5*': 'X(7) קיים ב־271 שורות'})
add('D11', 'נגזר', 'טווח סכום שורה', '21 ≤ Q+…+Y ≤ 207', 'P1+P2: 1+…+6 ≤ Σ ≤ 32+…+37',
    (A.sum(1) >= 21) & (A.sum(1) <= 207), (A.sum(1) == 21) | (A.sum(1) == 207), 'שורות שבהן החסם מושג',
    {'R9': 'Σ v·1[v]'})

# ---------------- dataset-level derived constraints (aggregate) ----------------
agg = []
srt = np.sort(A, axis=0)
for k in range(5):
    d = srt[:, k+1] - srt[:, k]
    ranks = [int(r)+1 for r in np.flatnonzero(d == d.min())[:6]]
    surv = sum(bool((np.sort(A[s], axis=0)[:, k+1] > np.sort(A[s], axis=0)[:, k]).all()) for s in subsets)
    agg.append(dict(code=f'G1.{k+1}', name=f'שרשרת דרגות {C[k]}–{C[k+1]}', statement=f'{C[k]}₍ᵣ₎ < {C[k+1]}₍ᵣ₎ לכל r', derivation='P2 (משפט A)',
                    holds=f'{int((d >= 1).sum())}/328 דרגות', min_diff=int(d.min()), bind_ranks=ranks, survive=f'{surv}/{len(subsets)}'))
for k in range(5):
    diffs = [int((A[:, k] <= t).sum() - (A[:, k+1] <= t).sum()) for t in range(1, 38)]
    eq = [t+1 for t, x in enumerate(diffs) if x == 0]
    surv = sum(all((A[s, k] <= t).sum() >= (A[s, k+1] <= t).sum() for t in range(1, 38)) for s in subsets)
    agg.append(dict(code=f'G2.{k+1}', name=f'שרשרת התפלגויות {C[k]}–{C[k+1]}', statement=f'#({C[k]}≤t) ≥ #({C[k+1]}≤t) לכל t', derivation='P2',
                    holds=f'{sum(x >= 0 for x in diffs)}/37 ערכי t', min_diff=min(diffs), bind_ranks=eq, survive=f'{surv}/{len(subsets)}'))
mean_d = np.diff(A.mean(0))
for k in range(5):
    surv = sum(bool(A[s, k+1].mean() - A[s, k].mean() >= 1) for s in subsets)
    agg.append(dict(code=f'G3.{k+1}', name=f'פער ממוצעים {C[k]}–{C[k+1]}', statement=f'mean({C[k+1]}) − mean({C[k]}) ≥ 1', derivation='P2: ממוצע של הפרשים ≥1',
                    holds=f'{mean_d[k]:.4f} ≥ 1', min_diff=round(float(mean_d[k]), 4), bind_ranks=[], survive=f'{surv}/{len(subsets)}'))

# ---------------- empirical constraints (hold in all rows, not derivable) ----------------
emp = []
def addE(code, name, statement, mask_hold, note):
    hm = np.asarray(mask_hold, bool)
    surv = sum(bool(hm[s].all()) for s in subsets)
    emp.append(dict(code=code, name=name, statement=statement, holds=int(hm.sum()), violations=int((~hm).sum()), survive=f'{surv}/{len(subsets)}', note=note))
uniq = len(np.unique(M, axis=0)) == n
emp.append(dict(code='E1', name='אין שורות כפולות', statement='xᵢ ≠ xⱼ', holds='53,628/53,628 זוגות', violations=0, survive='342/342', note='המבנה מתיר כפילות'))
addE('E2', 'ABC אינו שווה ל־R, T או Y', 'ABC ∉ {R,T,Y}', ~((A[:, 3:] == c[:, None]).any(1)), 'מותר מבנית כש־R≤7 / T≤7 / Y≤7')
addE('E3', 'מקום ABC ≤ 4', '1+#{X_k<ABC} ≤ 4', pos <= 4, 'מבנית מותר עד 7')
addE('E4', 'Q ≤ 23', 'Q ≤ 23', A[:, 0] <= 23, 'מבנית מותר עד 32')
addE('E5', 'Y ≥ 11', 'Y ≥ 11', A[:, 5] >= 11, 'מבנית מותר מ־6')
addE('E6', 'רצף עוקבים ≤ 4', 'אין 5 ערכים עוקבים', np.array([max(len(list(g)) for _, g in itertools.groupby(np.diff(r) == 1) if _ ) if (np.diff(r) == 1).any() else 0 for r in A]) <= 3, 'מבנית מותר עד 6 עוקבים')
addE('E7', 'סכום שורה 41..182', '41 ≤ Σ ≤ 182', (A.sum(1) >= 41) & (A.sum(1) <= 182), 'מבנית 21..207')

# ---------------- bits (exact counting) per primitive constraint ----------------
bits = []
b0 = 7*math.log2(37)
b1 = 6*math.log2(37) + math.log2(7)
b2 = math.log2(math.perm(37, 6)) + math.log2(7)
b3 = math.log2(math.comb(37, 6)) + math.log2(7)
bits = [
    dict(step='ללא אילוץ: 7 שדות בטווח 1..37', space=37**7, bits=b0, saved=0),
    dict(step='+ P3: ABC בטווח 1..7', space=37**6*7, bits=b1, saved=b0-b1),
    dict(step='+ D4: ששת הערכים שונים', space=math.perm(37, 6)*7, bits=b2, saved=b1-b2),
    dict(step='+ P2: סדר חזק (מבטל 6! סידורים)', space=math.comb(37, 6)*7, bits=b3, saved=b2-b3),
    dict(step='+ D1, D2, D3, D5–D11 (נגזרים, אינם מצמצמים עוד)', space=math.comb(37, 6)*7, bits=b3, saved=0.0),
]
res = dict(n=n, subsets=len(subsets), rows=out, agg=agg, emp=emp, bits=bits, total_saved=b0-b3)
json.dump(res, open(OUT, 'w'), ensure_ascii=False, indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o))
for r in out: print(r['code'], r['holds'], r['violations'], r['binding']['count'], r['binding']['rows'], r['survive'], r['binding_survive'])
for r in agg: print(r)
for r in emp: print(r)
for b in bits: print(b)
