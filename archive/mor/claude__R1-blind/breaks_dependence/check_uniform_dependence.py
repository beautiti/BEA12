"""האם השברים המבניים (פרמטרי הבסיס N_A, K, הפרדה) תלויים בהנחת ההתפלגות האחידה?
P0  שחזור: הרצת המודל המקורי (עלות אחידה) ובדיקה שהוא מחזיר את 11 המקטעים הקיימים.
P1  ללא מודל: לכל שבר, טווח המיקומים שמתיישבים עם תחומי הערכים (N_A, K, הפרדה) של שני המקטעים הסמוכים.
P2  ללא מודל: האם איחוד שני מקטעים סמוכים מתיישב עם תחומי הערכים.
P3  מודל אחר, לא אחיד: תדירויות חופשיות לכל ערך (קטגוריאלי רווי), אותה שיטת חלוקה ואותו כלל BIC.
P4  ראיה חיצונית שאינה תלויה בהנחה האחידה: שברי יום־בשבוע מהניתוח המקורי (עלות קטגוריאלית, ספירות בלבד).
שימוש: python3 -I check_uniform_dependence.py <stage2_colex_formal.csv> <structural_breaks_results_original.json>"""
import sys, csv, json
from math import comb, log
import numpy as np
rows = sorted(csv.DictReader(open(sys.argv[1], encoding='utf-8')), key=lambda r: r['date'])
orig = json.load(open(sys.argv[2], encoding='utf-8'))
dates = [r['date'] for r in rows]; n = len(rows); LN = log(n)
six = np.array([[int(r[c]) for c in 'Q W E R T y'.split()] for r in rows]); abc = np.array([int(r['Abc']) for r in rows])
mx = six.max(1); sep = np.array([a not in s for a, s in zip(abc, six)])
segcol = [r['segment'] for r in rows]
csv_cps = [i for i in range(1, n) if segcol[i] != segcol[i - 1]]

def optimal_partition(cost_fn, beta, minseg=1):
    F = np.full(n + 1, np.inf); F[0] = -beta; last = np.zeros(n + 1, dtype=int)
    for j in range(minseg, n + 1):
        cand = F[:j] + cost_fn(j) + beta; cand[j - minseg + 1:] = np.inf
        i = int(np.argmin(cand)); F[j] = cand[i]; last[j] = i
    cps = []; j = n
    while j > 0: i = last[j]; cps.append(i); j = i
    return sorted(cps)[1:]

# ---------- P0: המודל המקורי, עלות אחידה (מועתק מ־structural_breaks.py) ----------
logC6 = np.array([log(comb(N, 6)) if N >= 6 else 0 for N in range(60)])
def uniform_cost(j):
    NA = np.maximum.accumulate(mx[:j][::-1])[::-1]; K = np.maximum.accumulate(abc[:j][::-1])[::-1]
    sa = np.minimum.accumulate(sep[:j][::-1].astype(int))[::-1].astype(bool); m = j - np.arange(j)
    return 2 * (m * logC6[NA] + np.minimum(m * np.log(K), np.where(sa & (K <= NA), m * np.log(np.maximum(NA - 6, 1)), np.inf)))
cps_u = optimal_partition(uniform_cost, 3 * LN)
print('=== P0: שחזור המודל המקורי (התפלגות אחידה)')
print(f'שברים: {len(cps_u)} | זהים לעמודת segment בקובץ: {cps_u == csv_cps}')
B = [0] + cps_u + [n]
def params(a, b): return int(mx[a:b].max()), int(abc[a:b].max()), bool(sep[a:b].all() and abc[a:b].max() <= mx[a:b].max())
segs = [(B[t], B[t + 1]) + params(B[t], B[t + 1]) for t in range(len(B) - 1)]
for t, (a, b, NA, K, sp) in enumerate(segs, 1): print(f'  S{t}: {dates[a]}..{dates[b-1]} | {b-a} שורות | N_A={NA} K={K} הפרדה={sp}')

# ---------- P1 + P2: ללא מודל ----------
def fits(a, b, NA, K, sp): return bool((mx[a:b] <= NA).all() and (abc[a:b] <= K).all() and (not sp or sep[a:b].all()))
print('\n=== P1: טווח המיקומים האפשריים לכל שבר, לפי תחומי הערכים בלבד (בלי מודל)')
print('    מיקום אפשרי = כל השורות לפניו בתחום של המקטע הקודם, וכל השורות אחריו בתחום של המקטע הבא')
print('\n=== P2: האם איחוד שני המקטעים מתיישב עם תחומי הערכים')
P1 = []
for t in range(len(segs) - 1):
    a, c, NA1, K1, s1 = segs[t]; _, e, NA2, K2, s2 = segs[t + 1]
    feas = [b for b in range(a + 1, e) if fits(a, b, NA1, K1, s1) and fits(b, e, NA2, K2, s2)]
    lo, hi = feas[0], feas[-1]
    what = []
    if NA1 != NA2: what.append(f'N_A {NA1}→{NA2}')
    if K1 != K2: what.append(f'K {K1}→{K2}')
    if s1 != s2: what.append(f'הפרדה {s1}→{s2}')
    merged = params(a, e)
    P1.append((t, lo, hi, c))
    print(f'שבר {t+1} (S{t+1}|S{t+2}) {dates[c-1]}→{dates[c]} | משתנה: {", ".join(what)}')
    print(f'    P1: מיקומים אפשריים {hi-lo+1} שורות: {dates[lo-1]}→{dates[lo]} … {dates[hi-1]}→{dates[hi]} | השבר שנבחר בתוך הטווח: {lo <= c <= hi}')
    print(f'    P2: איחוד → N_A={merged[0]} K={merged[1]} הפרדה={merged[2]} | מתיישב עם תחומי הערכים: {fits(a, e, *merged)}')

# ---------- P3: מודל אחר — תדירויות חופשיות ----------
def onehot_cum(vals, k=50):
    oh = np.zeros((n, k), np.float64)
    if vals.ndim == 1: oh[np.arange(n), vals] = 1
    else:
        for c in range(vals.shape[1]): oh[np.arange(n), vals[:, c]] += 1
    return np.vstack([np.zeros(k), np.cumsum(oh, 0)])
C6, CA = onehot_cum(six), onehot_cum(abc)
def xlogx_cost(C, j):
    cnt = C[j] - C[:j]; m = cnt.sum(1, keepdims=True)
    with np.errstate(divide='ignore', invalid='ignore'): t = np.where(cnt > 0, cnt * np.log(cnt / m), 0.0)
    return -2 * t.sum(1)
def free_cost(j): return xlogx_cost(C6, j) + xlogx_cost(CA, j)
k_free = (max(mx) - 1) + (max(abc) - 1)                      # 48 + 48 תדירויות חופשיות
cps_f = optimal_partition(free_cost, (k_free + 1) * LN)
print(f'\n=== P3: מודל תדירויות חופשיות (לא אחיד) | פרמטרים למקטע: {k_free} | עונש BIC: {(k_free+1)*LN:.1f}')
print(f'שברים: {len(cps_f)}')
for c in cps_f:
    d = min(cps_u, key=lambda u: abs(u - c)); print(f'  {dates[c-1]}→{dates[c]} | השבר האחיד הקרוב: {dates[d]} | הפרש: {c-d:+d} שורות')
print('השוואה לכל שבר של המודל האחיד:')
for t, c in enumerate(cps_u, 1):
    d = min(cps_f, key=lambda u: abs(u - c)) if cps_f else None
    lo, hi = P1[t - 1][1], P1[t - 1][2]
    print(f'  שבר {t} {dates[c]}: שבר קרוב במודל החופשי {dates[d]} ({d-c:+d} שורות) | בתוך טווח P1: {lo <= d <= hi}')

# ---------- P4: שברי יום־בשבוע מהניתוח המקורי ----------
wk = orig['(3ב) יום בשבוע: התפלגות']
wk_idx = [dates.index(w['to_date']) for w in wk if w['to_date'] in dates]
print(f'\n=== P4: שברי יום־בשבוע מהניתוח המקורי (ספירות בלבד): {[w["to_date"] for w in wk]}')
for t, c in enumerate(cps_u, 1):
    d = min(wk_idx, key=lambda u: abs(u - c)); print(f'  שבר {t} {dates[c]}: שבר יום־בשבוע קרוב {dates[d]} ({d-c:+d} שורות)')
