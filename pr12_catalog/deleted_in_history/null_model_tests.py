#!/usr/bin/env python3
"""
null_model_tests.py — מבחן מול מודל האפס: "328 נקודות נדגמו באופן אחיד ובלתי תלוי מתוך D".

מטרה (אפיסטמולוגית): להכריע לכל סדירות שנמצאה ב-328 השורות האם היא
  (א) תכונה של מרחב התומך D (נגזרת מ-P1–P3, נכונה לכל נקודה),
  (ב) תכונה שמודל האפס האחיד צופה ממילא (אינה מעידה על מנגנון נוסף),
  (ג) סטייה מובהקת ממודל האפס (רק כאן יש "ממצא" מעבר למבנה).

כל ההתפלגויות התאורטיות מחושבות במנייה מלאה של Δ (2,324,784 קבוצות), בלי קירובים.
מבחני סדר (זמן) — מבחני פרמוטציה עם זרע קבוע (10,000 פרמוטציות) — שחזור מלא.
שימוש: python3 null_model_tests.py <table7_sorted.csv> [out.json]
"""
import csv, sys, json, itertools
import numpy as np
from math import comb, log2
from scipy import stats

path = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else 'null_model_results.json'
R = np.array([[int(r[c]) for c in ['Q','W','E','R','T','Y','ABC']] for r in csv.DictReader(open(path))])
n = len(R); A = R[:, :6]; c = R[:, 6]; N6 = comb(37, 6); N = 7 * N6
res = {}

# ---------- מנייה מלאה של Δ ----------
D6 = np.array(list(itertools.combinations(range(1, 38), 6)), dtype=np.int16)   # 2,324,784 x 6
assert len(D6) == N6
res['enumerated_Delta'] = int(len(D6))

# ---------- 1. התפלגויות שוליות: סטטיסטיקות סדר של דגימה ללא החזרה ----------
marg = {}
for k, name in enumerate('QWERTY'):
    v = np.arange(1, 38)
    pmf = np.array([comb(x - 1, k) * comb(37 - x, 5 - k) for x in v], dtype=float) / N6
    obs = np.bincount(A[:, k], minlength=38)[1:]
    exp = pmf * n
    # איחוד תאים עם תוחלת < 5 (כלל Cochran) לפני χ²
    o2, e2, ao, ae = [], [], 0, 0
    for o_, e_ in zip(obs, exp):
        ao += o_; ae += e_
        if ae >= 5: o2.append(ao); e2.append(ae); ao, ae = 0, 0
    if ae > 0: o2[-1] += ao; e2[-1] += ae
    chi, p = stats.chisquare(o2, e2)
    H_theory = float(-(pmf[pmf > 0] * np.log2(pmf[pmf > 0])).sum())
    po = obs[obs > 0] / n; H_obs = float(-(po * np.log2(po)).sum())
    mean_th = float((pmf * v).sum())
    marg[name] = dict(chi2=round(float(chi), 3), df=len(o2) - 1, p=round(float(p), 4),
                      mean_obs=round(float(A[:, k].mean()), 4), mean_theory=round(mean_th, 4),
                      H_obs=round(H_obs, 4), H_theory_uniform_sampling=round(H_theory, 4), H_log2_32=5.0)
res['marginals_vs_order_statistics'] = marg
_ph = holm_m = None
_ps = np.array([marg[k]['p'] for k in 'QWERTY']); _o = np.argsort(_ps); _adj = np.empty(6); _run = 0
for _r, _i in enumerate(_o):
    _run = max(_run, min(1, (6 - _r) * _ps[_i])); _adj[_i] = _run
for k, a_ in zip('QWERTY', _adj): marg[k]['p_holm'] = round(float(a_), 4)

# ABC: אחידה על 1..7
obs_c = np.bincount(c, minlength=8)[1:]
chi, p = stats.chisquare(obs_c)
res['ABC_uniform'] = dict(counts=obs_c.tolist(), expected=round(n / 7, 3), chi2=round(float(chi), 3), df=6, p=round(float(p), 4))

# ---------- 2. מתאמים בין סטטיסטיקות סדר: ערך תאורטי מדויק מול נצפה ----------
X = D6.astype(float)
th_corr = np.corrcoef(X.T)
ob_corr = np.corrcoef(A.T.astype(float))
pairs = []
for i, j in itertools.combinations(range(6), 2):
    r_th = th_corr[i, j]; r_ob = ob_corr[i, j]
    # רווח סמך 95% ל-r הנצפה (טרנספורמציית פישר)
    zf = np.arctanh(r_ob); se = 1 / np.sqrt(n - 3)
    lo, hi = np.tanh(zf - 1.96 * se), np.tanh(zf + 1.96 * se)
    pairs.append(dict(pair='QWERTY'[i] + 'QWERTY'[j], r_obs=round(float(r_ob), 4), r_theory=round(float(r_th), 4),
                      ci95=[round(float(lo), 4), round(float(hi), 4)], theory_in_ci=bool(lo <= r_th <= hi)))
# p לכל זוג (פישר, מול r תאורטי) + תיקון Holm ל-15 השוואות
for p_ in pairs:
    zz = (np.arctanh(p_['r_obs']) - np.arctanh(p_['r_theory'])) * np.sqrt(n - 3)
    p_['p_fisher'] = round(float(2 * stats.norm.sf(abs(zz))), 4)
def holm(ps):
    m_ = len(ps); order = np.argsort(ps); adj = np.empty(m_); run = 0
    for rnk, ix in enumerate(order):
        run = max(run, min(1, (m_ - rnk) * ps[ix])); adj[ix] = run
    return adj
for p_, a_ in zip(pairs, holm(np.array([p_['p_fisher'] for p_ in pairs]))): p_['p_holm'] = round(float(a_), 4)
res['order_stat_correlations'] = dict(pairs=pairs, theory_in_ci=sum(p_['theory_in_ci'] for p_ in pairs),
                                      theory_all_positive=bool((th_corr[np.triu_indices(6, 1)] > 0).all()))
# מתאם ABC מול Q..Y: תחת האפס ABC בלתי תלוי ⇒ r=0
abc_r = [float(np.corrcoef(A[:, k], c)[0, 1]) for k in range(6)]
abc_p = [float(stats.pearsonr(A[:, k], c)[1]) for k in range(6)]
res['ABC_independence'] = dict(r=[round(x, 4) for x in abc_r], p=[round(x, 4) for x in abc_p])

# ---------- 3. מאורעות "נצפו, לא נגזרים" (E1–E7): הסתברות תחת האפס ----------
def prob_rows(mask_fn):     # הסתברות שנקודה אחידה ב-D מקיימת תנאי (מנייה מלאה)
    return mask_fn
pE = {}
Q, W, E_, Rr, T, Y = (D6[:, k] for k in range(6))
p_Q_le23 = float((Q <= 23).mean()); p_Y_ge11 = float((Y >= 11).mean())
s = D6.sum(1).astype(int); p_sum = float(((s >= 41) & (s <= 182)).mean())
# E2: ABC∉{R,T,Y}; E3: pos(ABC)<=4 — מנייה על D (7 שכבות)
cnt_E2 = 0; cnt_E3 = 0
for cc in range(1, 8):
    cnt_E2 += int(((Rr != cc) & (T != cc) & (Y != cc)).sum())
    pos = 1 + (D6 < cc).sum(1)
    cnt_E3 += int((pos <= 4).sum())
p_E2 = cnt_E2 / N; p_E3 = cnt_E3 / N
# E6: אין 5 ערכים עוקבים
d = np.diff(D6, axis=1) == 1
run5 = np.zeros(len(D6), bool)
for st_ in range(2):
    run5 |= d[:, st_:st_ + 4].all(1)
p_E6 = float((~run5).mean())
p_nodup = float(np.prod([(N - i) / N for i in range(n)]))
for code, pr, txt in [('E1', None, 'no duplicate rows'), ('E2', p_E2, 'ABC not in {R,T,Y}'), ('E3', p_E3, 'pos(ABC)<=4'),
                      ('E4', p_Q_le23, 'Q<=23'), ('E5', p_Y_ge11, 'Y>=11'), ('E6', p_E6, 'no 5 consecutive'), ('E7', p_sum, 'sum in 41..182')]:
    if code == 'E1':
        pE[code] = dict(statement=txt, p_all_328=round(p_nodup, 5))
    else:
        pE[code] = dict(statement=txt, p_point=round(pr, 7), expected_violations=round(n * (1 - pr), 3),
                        p_all_328=round(pr ** n, 4))
res['observed_facts_under_null'] = pE

# ---------- 4. ספירות "שורות הדוקות" מול תוחלת תחת האפס ----------
tight = {}
for i, j in itertools.combinations(range(6), 2):
    pr = float(((D6[:, j] - D6[:, i]) == (j - i)).mean())
    ob = int(((A[:, j] - A[:, i]) == (j - i)).sum())
    tight['D3.' + 'QWERTY'[i] + 'QWERTY'[j]] = dict(obs=ob, expected=round(n * pr, 2),
                                                    p_two_sided=round(float(stats.binomtest(ob, n, pr).pvalue), 4))
pr = 6 / 37; ob = int(sum(c[i] in A[i] for i in range(n)))
tight['c_in_A (D6/D10)'] = dict(obs=ob, expected=round(n * pr, 2), p_two_sided=round(float(stats.binomtest(ob, n, pr).pvalue), 4))
res['tight_counts_vs_null'] = tight

# ---------- 5. חפיפה בין זוגות שורות: היפר-גאומטרית ----------
S = [set(r) for r in A.tolist()]
ov = np.zeros(7, int)
for a_, b_ in itertools.combinations(range(n), 2):
    ov[len(S[a_] & S[b_])] += 1
hyp = np.array([comb(6, k) * comb(31, 6 - k) for k in range(7)], float) / N6 * comb(n, 2)
res['pair_overlap'] = dict(obs=ov.tolist(), expected=[round(float(x), 1) for x in hyp],
                           note='זוגות אינם בלתי תלויים זה בזה; ההשוואה תיאורית (תוחלות מדויקות)')

# ---------- 6. האינדקס z: אחידות על [0,|D|) ----------
rank = np.array([sum(comb(int(r[k]) - 1, k + 1) for k in range(6)) for r in A])
z = 7 * rank + (c - 1)
ks = stats.kstest((z + 0.5) / N, 'uniform')
res['z_uniform_KS'] = dict(D=round(float(ks.statistic), 4), p=round(float(ks.pvalue), 4),
                           mean_obs=round(float(z.mean())), mean_theory=round((N - 1) / 2))

# ---------- 7. סדר השורות (ציר הזמן): מבחני פרמוטציה ----------
rng = np.random.default_rng(20261112)
def ac1(x): x = x - x.mean(); return float((x[:-1] * x[1:]).sum() / (x * x).sum())
def cor(a_, b_): return float(np.corrcoef(a_, b_)[0, 1])
def stats_of(zz):
    dz = np.diff(zz).astype(float)
    sg = np.sign(dz); tp = int(((dz[:-1] * dz[1:]) < 0).sum())
    return dict(ac1_z=cor(zz[:-1], zz[1:]), ac1_dz=cor(dz[:-1], dz[1:]), corr_z_dz=cor(zz[:-1].astype(float), dz),
                turning_points=tp)
obs_s = stats_of(z.astype(float))
perm = {k: [] for k in obs_s}
B = 10000
for _ in range(B):
    s_ = stats_of(rng.permutation(z).astype(float))
    for k in s_: perm[k].append(s_[k])
seq = {}
for k, v in obs_s.items():
    arr = np.array(perm[k]); m = float(arr.mean())
    p2 = float((np.abs(arr - m) >= abs(v - m)).mean())
    seq[k] = dict(observed=round(v, 4), null_mean=round(m, 4), null_sd=round(float(arr.std()), 4), p_perm_two_sided=round(p2, 4))
# ערכים תאורטיים לסדרה בלתי תלויה (iid): ac1(Δz)=−1/2, corr(z_t,Δz_t)=−1/√2, תוחלת נקודות מפנה = 2(m−2)/3
m = n
seq['theory_iid'] = dict(ac1_dz=-0.5, corr_z_dz=round(-1 / np.sqrt(2), 4), turning_points_mean=round(2 * (m - 2) / 3, 2),
                         turning_points_sd=round(float(np.sqrt((16 * m - 29) / 90)), 2))
# Ljung–Box על z (עד פיגור 20)
x = (z - z.mean()) / z.std()
acf = [float((x[:-h] * x[h:]).sum() / (x * x).sum()) for h in range(1, 21)]
Qlb = n * (n + 2) * sum(r_ ** 2 / (n - h) for h, r_ in enumerate(acf, 1))
seq['ljung_box_z_lag20'] = dict(Q=round(Qlb, 3), df=20, p=round(float(stats.chi2.sf(Qlb, 20)), 4))
# Ljung–Box על כל עמודה בנפרד
lbcol = {}
for k, name in enumerate(['Q','W','E','R','T','Y','ABC']):
    xx = R[:, k].astype(float); xx = (xx - xx.mean()) / xx.std()
    ac = [float((xx[:-h] * xx[h:]).sum() / (xx * xx).sum()) for h in range(1, 21)]
    q = n * (n + 2) * sum(r_ ** 2 / (n - h) for h, r_ in enumerate(ac, 1))
    lbcol[name] = dict(Q=round(q, 3), p=round(float(stats.chi2.sf(q, 20)), 4))
seq['ljung_box_columns_lag20'] = lbcol
res['sequence_order_tests'] = seq

# ---------- 7b. תדירות כל ערך 1..37 בבלוק A: תחת האפס כל ערך בהסתברות 6/37 ----------
vt = np.bincount(A.ravel(), minlength=38)[1:]
chi, p = stats.chisquare(vt)   # כל השורות תורמות 6 ערכים שונים; קירוב χ² (תלות חלשה בתוך שורה)
res['value_frequencies_1_37'] = dict(counts=vt.tolist(), expected=round(n * 6 / 37, 2), chi2=round(float(chi), 3), df=36, p=round(float(p), 4))

# ---------- 8. אורך תיאור: הקודק מול חסם האנטרופיה של האחידה ----------
res['description_length'] = dict(bits_uniform_code=round(n * log2(N), 2), bytes=round(n * log2(N) / 8, 2),
                                 note='985 בתים של verify_codec = בדיוק אורך הקוד האחיד על D (+כותרת). אין דחיסה מעבר לתומך.')

json.dump(res, open(out, 'w'), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
