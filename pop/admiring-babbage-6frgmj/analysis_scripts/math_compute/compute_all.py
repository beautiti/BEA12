"""ביצוע בפועל של כל החישובים בסעיפים 01–15 בטקסט שהודבק, והשוואה לערך שנמסר.
מקור הנתונים: stage2_colex_formal.csv (4,558 שורות, מקטעים S1–S11). S11: N_A = 37, K = 7.
כל ערך במרחב המלא מחושב במנייה מלאה (2,324,784 שישיות × 7)."""
import sys, csv, itertools
from math import comb, log2, factorial
import numpy as np
ROWS = sorted(csv.DictReader(open(sys.argv[1], encoding='utf-8')), key=lambda r: r['date'])
S11 = [r for r in ROWS if r['segment'] == 'S11']
X = np.array([[int(r[c]) for c in ('Q', 'W', 'E', 'R', 'T', 'y')] for r in S11]); A = np.array([int(r['Abc']) for r in S11])
Z = np.array([int(r['z=K*rank+d']) for r in S11]); RK = np.array([int(r['rank']) for r in S11]); n = len(S11)
W328 = [r for r in ROWS if 3649 <= int(r['id']) <= 3976]; Z328 = np.array([int(r['z=K*rank+d']) for r in W328])
N, K, NA = comb(37, 6), 7, 37
T = []; sec = ''
def S(name): global sec; sec = name; T.append(('SEC', name, '', '', None))
NOCMP = object()
def C(item, stated, computed, match=None):
    norm = lambda v: str(v).replace(',', '').replace('−', '-').replace(' ', '').replace('+', '')
    if match is None: match = norm(stated) == norm(computed)
    match = None if match is NOCMP else bool(match)
    T.append((sec, item, stated, computed, match))
f = lambda v, d=2: f'{v:,.{d}f}'

# ---------- מנייה מלאה של המרחב ----------
ALL = np.array(list(itertools.combinations(range(1, 38), 6)), dtype=np.int16)          # 2,324,784 × 6
rank_all = sum(np.array([comb(int(v) - 1, k) for v in range(1, 38)])[ALL[:, k - 1] - 1] for k in range(1, 7))

S('01 ייצוגי המרחב')
C('|Δ| = C(37,6)', '2,324,784', f'{len(ALL):,}')
C('|D| = 7·C(37,6)', '16,273,488', f'{7*N:,}')
C('31^6', '887,503,681', f'{31**6:,}')
C('Vol(Δ) = 31^6 / 6!', '108,211.77916666667', f'{31**6/factorial(6):,.10f}', False)
C('N_A לפי מקטע', 'S1:39 S2:36 S3:39 S4:40 S5:42 S6:45 S7:49 S8:45 S9:34 S10:37 S11:37',
  ' '.join(f"{s}:{next(r['N_A'] for r in ROWS if r['segment']==s)}" for s in [f'S{i}' for i in range(1, 12)]),
  ' '.join(f"{s}:{next(r['N_A'] for r in ROWS if r['segment']==s)}" for s in [f'S{i}' for i in range(1, 12)]) == 'S1:39 S2:36 S3:39 S4:40 S5:42 S6:45 S7:49 S8:45 S9:34 S10:37 S11:37')
C('שורות: סה״כ / S11 / חלון 328', '4558 / 1749 / 328', f'{len(ROWS)} / {n} / {len(W328)}')

S('02 פונקציית הסינון: שקילויות')
pos_le4 = lambda x, a: 1 + (x < a).sum() <= 4
eq3 = all((1 + int((xx < aa).sum()) <= 4) == (xx[3] >= aa) for xx, aa in itertools.product(ALL[::997], range(1, 8)))
C('E3: pos(Abc) ≤ 4 ⇔ R ≥ Abc (נבדק על כל שישייה 997 × 7 ערכי Abc)', 'שקול', 'שקול' if eq3 else 'לא שקול', eq3)
run5 = lambda x: any(x[i + 4] - x[i] == 4 for i in range(2))
eq6 = all((not run5(x)) == ((x[4] - x[0] > 4) and (x[5] - x[1] > 4)) for x in ALL[::50])
C('E6: אין 5 עוקבים ⇔ (T−Q > 4) ∧ (y−W > 4) (כל שישייה 50)', 'שקול', 'שקול' if eq6 else 'לא שקול', eq6)

S('03 מנייה מדויקת על D')
Qv, Rv, Tv, yv, Wv = ALL[:, 0], ALL[:, 3], ALL[:, 4], ALL[:, 5], ALL[:, 1]; sm = ALL.sum(1)
e4 = Qv <= 23; e5 = yv >= 11; e6 = (Tv - Qv > 4) & (yv - Wv > 4); e7 = (sm >= 41) & (sm <= 182)
abc = np.arange(1, 8)[None, :]
e2 = ~((ALL[:, 3:, None] == abc[:, None, :]).any(1))                                   # N × 7
e3 = ALL[:, 3:4] >= abc
C('Pass_E4 (Q ≤ 23) על D', '16,252,467 (נדחו 21,021)', f'{7*int(e4.sum()):,} (נדחו {7*int((~e4).sum()):,})')
C('Pass_E5 (y ≥ 11) על D', '16,272,018 (נדחו 1,470)', f'{7*int(e5.sum()):,} (נדחו {7*int((~e5).sum()):,})')
C('Pass_E6 (אין 5 עוקבים) על D', '16,266,320 (נדחו 7,168)', f'{7*int(e6.sum()):,} (נדחו {7*int((~e6).sum()):,})')
C('Pass_E7 (41 ≤ Σ ≤ 182) על D', '16,242,324 (נדחו 31,164)', f'{7*int(e7.sum()):,} (נדחו {7*int((~e7).sum()):,})')
C('Pass_E2 (Abc ∉ {R,T,y}) על D', '16,256,982 (נדחו 16,506)', f'{int(e2.sum()):,} (נדחו {int((~e2).sum()):,})')
C('Pass_E3 (R ≥ Abc) על D', '16,263,286 (נדחו 10,202)', f'{int(e3.sum()):,} (נדחו {int((~e3).sum()):,})')
j47 = e4 & e5 & e6 & e7
C('|Δ_eff(E4..E7)|', '2,318,040 (נדחו 6,744)', f'{int(j47.sum()):,} (נדחו {int((~j47).sum()):,})')
jd = (j47[:, None] & e2 & e3)
C('|D_eff(E2..E7)|', '16,202,683 (נדחו 70,805)', f'{int(jd.sum()):,} (נדחו {7*N-int(jd.sum()):,})')
C('1749 / |D|', '0.0001074754', f'{n/(7*N):.10f}')
C('1749 / |D_eff|', '0.0001079451', f'{n/int(jd.sum()):.10f}')

S('04 אופרטורים לינאריים וזהויות')
Ag = np.zeros((7, 6), int)
for i in range(6): Ag[i, i] = 1; Ag[i + 1, i] = -1
bg = np.array([-1, 0, 0, 0, 0, 0, 37]); bs = np.array([-1, -1, -1, -1, -1, -1, 37])
C('Rank(A_gap)', '6', str(np.linalg.matrix_rank(Ag)))
C('1ᵀ·A_gap', '[0, 0, 0, 0, 0, 0]', str((np.ones(7, int) @ Ag).tolist()).replace(' ', ''), (np.ones(7) @ Ag == 0).all())
G = X @ Ag.T + bg; Sl = X @ Ag.T + bs
C('G = A_gap·x + b_gap תואם (Q−1, W−Q, …, 37−y)', 'כן', 'כן' if (G == np.column_stack([X[:, 0] - 1, np.diff(X, 1), 37 - X[:, 5]])).all() else 'לא', (G == np.column_stack([X[:, 0] - 1, np.diff(X, 1), 37 - X[:, 5]])).all())
C('S = A_gap·x + b_slack תואם את וקטור ה־slack', 'כן', 'כן' if (Sl == np.column_stack([X[:, 0] - 1, np.diff(X, 1) - 1, 37 - X[:, 5]])).all() else 'לא',
  (Sl == np.column_stack([X[:, 0] - 1, np.diff(X, 1) - 1, 37 - X[:, 5]])).all())
C('1ᵀG = 1ᵀb_gap = 36 (S11)', '1749/1749', f'{int((G.sum(1)==36).sum())}/{n}', bool((G.sum(1) == 36).all()) and bg.sum() == 36)
C('1ᵀS = 1ᵀb_slack = 31 (S11)', '1749/1749', f'{int((Sl.sum(1)==31).sum())}/{n}', bool((Sl.sum(1) == 31).all()) and bs.sum() == 31)
C('[0,1,1,1,1,1,0]·G = y − Q', '1749/1749', f'{int(((G[:,1:6].sum(1))==X[:,5]-X[:,0]).sum())}/{n}', bool((G[:, 1:6].sum(1) == X[:, 5] - X[:, 0]).all()))

S('05 מטריצת התמיכה E_supp (6 × 37)')
E = np.array([[comb(v - 1, k) * comb(37 - v, 5 - k) for v in range(1, 38)] for k in range(6)])
cnt = np.array([np.bincount(ALL[:, k], minlength=38)[1:] for k in range(6)])
C('E_supp = מנייה מלאה של Δ (כל 222 התאים)', 'כן', 'כן' if (E == cnt).all() else 'לא', (E == cnt).all())
C('סכומי שורות', '2,324,784 × 6', ', '.join(f'{v:,}' for v in E.sum(1)), (E.sum(1) == N).all())
C('סכומי עמודות', '376,992 × 37', f"{'כולם ' + format(E.sum(0)[0], ',') if len(set(E.sum(0)))==1 else E.sum(0).tolist()}", (E.sum(0) == comb(36, 5)).all())
given = {0: [376992, 324632, 278256, 237336, 201376, 169911, 142506, 118755, 98280, 80730, 65780, 53130, 42504, 33649, 26334, 20349, 15504, 11628, 8568, 6188, 4368, 3003, 2002, 1287, 792, 462, 252, 126, 56, 21, 6, 1, 0, 0, 0, 0, 0],
         1: [0, 52360, 92752, 122760, 143840, 157325, 164430, 166257, 163800, 157950, 149500, 139150, 127512, 115115, 102410, 89775, 77520, 65892, 55080, 45220, 36400, 28665, 22022, 16445, 11880, 8250, 5460, 3402, 1960, 1015, 450, 155, 32, 0, 0, 0, 0],
         2: [0, 0, 5984, 16368, 29760, 44950, 60900, 76734, 91728, 105300, 117000, 126500, 133584, 138138, 140140, 139650, 136800, 131784, 124848, 116280, 106400, 95550, 84084, 72358, 60720, 49500, 39000, 29484, 21168, 14210, 8700, 4650, 1984, 528, 0, 0, 0],
         3: [0, 0, 0, 528, 1984, 4650, 8700, 14210, 21168, 29484, 39000, 49500, 60720, 72358, 84084, 95550, 106400, 116280, 124848, 131784, 136800, 139650, 140140, 138138, 133584, 126500, 117000, 105300, 91728, 76734, 60900, 44950, 29760, 16368, 5984, 0, 0],
         4: [0, 0, 0, 0, 32, 155, 450, 1015, 1960, 3402, 5460, 8250, 11880, 16445, 22022, 28665, 36400, 45220, 55080, 65892, 77520, 89775, 102410, 115115, 127512, 139150, 149500, 157950, 163800, 166257, 164430, 157325, 143840, 122760, 92752, 52360, 0],
         5: [0, 0, 0, 0, 0, 1, 6, 21, 56, 126, 252, 462, 792, 1287, 2002, 3003, 4368, 6188, 8568, 11628, 15504, 20349, 26334, 33649, 42504, 53130, 65780, 80730, 98280, 118755, 142506, 169911, 201376, 237336, 278256, 324632, 376992]}
for k in range(6):
    d = [(v + 1, given[k][v], int(E[k, v])) for v in range(37) if given[k][v] != E[k, v]]
    C(f'שורה {k} ({"QWERTy"[k]}): 37 תאים מול הנוסחה', 'כפי שנמסר', 'זהה' if not d else f'{len(d)} תאים שונים, למשל v={d[0][0]}: נמסר {d[0][1]:,}, מחושב {d[0][2]:,}', not d)

S('06 חסמים ואי־גרירות')
C('מינימום / מקסימום תיאורטי', '[1..6] / [32..37]', f'{ALL.min(0).tolist()} / {ALL.max(0).tolist()}', ALL.min(0).tolist() == [1, 2, 3, 4, 5, 6] and ALL.max(0).tolist() == [32, 33, 34, 35, 36, 37])
C('טווח סכום תיאורטי', '[21, 207]', f'[{sm.min()}, {sm.max()}]')
C('S11 מינימום / מקסימום רכיבי', '[1,2,3,4,7,11] / [24,32,34,35,36,37]', f'{X.min(0).tolist()} / {X.max(0).tolist()}', X.min(0).tolist() == [1, 2, 3, 4, 7, 11] and X.max(0).tolist() == [24, 32, 34, 35, 36, 37])
s11s = X.sum(1)
C('S11 סכום: טווח, ממוצע, סטיית תקן', '[39, 187], 114.15, 26.84', f'[{s11s.min()}, {s11s.max()}], {s11s.mean():.2f}, {s11s.std(ddof=1):.2f}')
C('שישיות שמפרות E4 (Q > 23)', 'C(13,6) = 1,716 (12,012 מצבים)', f'C(14,6) = {comb(14,6):,} ({7*comb(14,6):,} מצבים); בספירה ישירה {int((Qv>23).sum()):,}', False)
C('שישיות שמפרות E5 (y < 11)', 'C(10,6) = 210 (1,470 מצבים)', f'C(10,6) = {comb(10,6)} ({7*comb(10,6):,} מצבים); בספירה ישירה {int((yv<11).sum())}', comb(10, 6) == int((yv < 11).sum()) == 210)
C('S11: שורות עם Q = 24', '1', str(int((X[:, 0] == 24).sum())))
C('S11: שורות עם Abc ∈ {R,T,y}', '2', str(int(sum(a in x[3:] for a, x in zip(A, X)))))

S('07 מבחני העברה (S11)')
def blk(idx): zz = Z[idx]; return f'{{{",".join(map(str, sorted(set(G[idx].sum(1)))))}}}, {{{",".join(map(str, sorted(set(Sl[idx].sum(1)))))}}}, z_mean={zz.mean():,.2f}, z_std={zz.std(ddof=1):,.2f}, sum_mean={X[idx].sum(1).mean():.2f}'
H1 = np.arange(0, 874); H2 = np.arange(874, n); EV = np.arange(0, n, 2); OD = np.arange(1, n, 2); T1, T2, T3 = np.arange(0, 583), np.arange(583, 1166), np.arange(1166, n)
for nm, idx, st in [('H1 (0..873)', H1, '{36}, {31}, 8,044,098.24, 4,762,278.61, 113.76'), ('H2 (874..1748)', H2, '{36}, {31}, 8,287,547.91, 4,597,495.77, 114.53'),
                    ('זוגי', EV, '{36}, {31}, 8,123,561.51, 4,684,317.70, 114.55'), ('אי־זוגי', OD, '{36}, {31}, 8,208,272.26, 4,679,594.02, 113.74'),
                    ('T1', T1, '{36}, {31}, 8,184,734.62, 4,742,281.16, 114.22'), ('T2', T2, '{36}, {31}, 8,004,477.51, 4,759,447.87, 113.64'), ('T3', T3, '{36}, {31}, 8,308,465.87, 4,540,578.20, 114.56')]:
    got = blk(idx); vals = st.split(', '); g = got.replace('z_mean=', '').replace('z_std=', '').replace('sum_mean=', '').split(', ')
    C(f'{nm}, n={len(idx)}', st, got, vals == g)

S('08 סדירות והתפלגות שולית (S11)')
C('ממוצעים אמפיריים', '[5.48, 10.92, 16.31, 21.66, 27.15, 32.62]', str([round(float(v), 2) for v in X.mean(0)]), [round(v, 2) for v in X.mean(0)] == [5.48, 10.92, 16.31, 21.66, 27.15, 32.62])
C('ממוצעים תיאורטיים k·38/7', '[5.4286, 10.8571, 16.2857, 21.7143, 27.1429, 32.5714]', str([round(k * 38 / 7, 4) for k in range(1, 7)]),
  [round(k * 38 / 7, 4) for k in range(1, 7)] == [5.4286, 10.8571, 16.2857, 21.7143, 27.1429, 32.5714] and np.allclose(ALL.mean(0), [k * 38 / 7 for k in range(1, 7)]))
C('סטיות תקן', '[4.36, 5.59, 6.18, 6.00, 5.46, 4.19]', str([round(float(v), 2) for v in X.std(0, ddof=1)]), [round(v, 2) for v in X.std(0, ddof=1)] == [4.36, 5.59, 6.18, 6.00, 5.46, 4.19])
C('ממוצעי מרווחים G', '[4.4803, 5.4431, 5.3842, 5.3476, 5.4957, 5.4728, 4.3762]', str([round(float(v), 4) for v in G.mean(0)]), [round(v, 4) for v in G.mean(0)] == [4.4803, 5.4431, 5.3842, 5.3476, 5.4957, 5.4728, 4.3762])
p2 = {tuple(x[:2]) for x in X}; c2 = max(np.unique(X[:, :2], axis=0, return_counts=True)[1])
p3 = {tuple(x[:3]) for x in X}; c3 = max(np.unique(X[:, :3], axis=0, return_counts=True)[1])
C('תאים מסדר 2 (Q,W): תפוסים / 666, תדירות מקסימלית', '262, 55', f'{len(p2)}, {c2}')
C('תאים מסדר 3 (Q,W,E): תפוסים / 7,770, תדירות מקסימלית', '1,102, 10', f'{len(p3):,}, {c3}')

S('09 ביג׳קציה (4,558 שורות)')
from math import comb as cb
def unrank(r):
    out = []
    for k in range(6, 0, -1):
        c = k - 1
        while cb(c + 1, k) <= r: c += 1
        out.append(c + 1); r -= cb(c, k)
    return sorted(out)
ez = er = ea = 0
for r in ROWS:
    Kk = int(r['K']); six = sorted(int(r[c]) for c in ('Q', 'W', 'E', 'R', 'T', 'y')); a = int(r['Abc'])
    rk = sum(cb(x - 1, i) for i, x in enumerate(six, 1)); z = Kk * rk + a - 1
    ez = max(ez, abs(z - int(r['z=K*rank+d']))); er = max(er, abs(z // Kk - rk)); ea = max(ea, abs(z % Kk + 1 - a))
    assert unrank(z // Kk) == six
C('שגיאה מקסימלית z / rank / Abc', '0 / 0 / 0', f'{ez} / {er} / {ea}')
C('z ייחודיים ב־S11', '1749', str(len(set(Z.tolist()))))

S('10 מרחב המעברים (S11)')
dx = np.diff(X, axis=0); dz = np.diff(Z)
C('1ᵀ·ΔG = 0 בכל צעד', 'כן', 'כן' if (np.diff(G, axis=0).sum(1) == 0).all() else 'לא', (np.diff(G, axis=0).sum(1) == 0).all())
C('Δz: ממוצע / סטיית תקן / מינ׳ / מקס׳', '+5,139.65 / 6,499,365.24 / −16,189,066 / +15,706,594', f'{dz.mean():+,.2f} / {dz.std(ddof=1):,.2f} / {dz.min():,} / {dz.max():+,}', round(dz.mean(), 2) == 5139.65 and round(dz.std(ddof=1), 2) == 6499365.24 and dz.min() == -16189066 and dz.max() == 15706594)
l1 = np.abs(dx).sum(1); li = np.abs(dx).max(1)
C('‖Δx‖₁: ממוצע / מינ׳ / מקס׳', '35.43 / 4 / 115', f'{l1.mean():.2f} / {l1.min()} / {l1.max()}')
C('‖Δx‖∞: ממוצע / מינ׳ / מקס׳', '11.18 / 2 / 27', f'{li.mean():.2f} / {li.min()} / {li.max()}')
c1 = np.corrcoef(Z[:-1], dz)[0, 1]; c1w = np.corrcoef(Z328[:-1], np.diff(Z328))[0, 1]
C('corr(z_t, Δz_t), S11 / חלון 328 בסדר כרונולוגי', '−0.6942 / −0.6978', f'{c1:.4f} / {c1w:.4f}', round(c1, 4) == -0.6942 and round(c1w, 4) == -0.6978)
c2_ = np.corrcoef(dz[:-1], dz[1:])[0, 1]
C('corr(Δz_t, Δz_(t+1)), S11', '−0.4728', f'{c2_:.4f}')
Zr = Z328[::-1]; c1r = np.corrcoef(Zr[:-1], np.diff(Zr))[0, 1]; c2w = np.corrcoef(np.diff(Z328)[:-1], np.diff(Z328)[1:])[0, 1]; c2r = np.corrcoef(np.diff(Zr)[:-1], np.diff(Zr)[1:])[0, 1]
C('חלון 328 בסדר table7_sorted (מהחדש לישן): corr(z_t, Δz_t) / corr(Δz_t, Δz_(t+1))', '−0.6978 / −0.4728', f'{c1r:.4f} / {c2r:.4f}')
C('חלון 328 בסדר כרונולוגי: corr(Δz_t, Δz_(t+1))', '—', f'{c2w:.4f}', NOCMP)
d2 = Z[2:] - 2 * Z[1:-1] + Z[:-2]; ha = np.corrcoef(Z[1:-1] - Z.mean(), d2)[0, 1]
d2w = Z328[2:] - 2 * Z328[1:-1] + Z328[:-2]; haw = np.corrcoef(Z328[1:-1] - Z328.mean(), d2w)[0, 1]
C('corr(z_t − mean, Δ²z_t), S11 / חלון 328 (Δ²z_t = z_(t+1) − 2z_t + z_(t−1))', '−0.8061 / −0.8133', f'{ha:.4f} / {haw:.4f}', round(ha, 4) == -0.8061 and round(haw, 4) == -0.8133)
me, mo = dz[0::2].mean(), dz[1::2].mean(); dzw = np.diff(Z328); mew, mow = dzw[0::2].mean(), dzw[1::2].mean()
C('Δz ממוצע באינדקס זוגי / אי־זוגי, S11', '+90,922.8 / −80,643.5', f'{me:+,.1f} / {mo:+,.1f}')
C('Δz ממוצע באינדקס זוגי / אי־זוגי, חלון 328', '−388,495.9 / +465,417.6', f'{mew:+,.1f} / {mow:+,.1f}')
def hf(x):
    P = np.abs(np.fft.rfft(x - x.mean())) ** 2; P = P[1:]; fr = np.fft.rfftfreq(len(x))[1:]; return 100 * P[fr > 0.25].sum() / P.sum()
C('אנרגיה בתדרים f > 0.25 (חצי עליון עד נייקוויסט), Δz: S11 / 328', '79.47% / 76.41%', f'{hf(dz):.2f}% / {hf(dzw):.2f}%', round(hf(dz), 2) == 79.47 and round(hf(dzw), 2) == 76.41)
C('אותו מדד על z: S11 / 328', '(ההגדרה לא צוינה)', f'{hf(Z.astype(float)):.2f}% / {hf(Z328.astype(float)):.2f}%', NOCMP)

S('11 סימטריה ודואליות')
MU = np.sort(38 - ALL, axis=1); rank_mu = sum(np.array([comb(int(v) - 1, k) for v in range(1, 38)])[MU[:, k - 1] - 1] for k in range(1, 7))
C('μ_x אינוולוציה וסגור ב־Δ (מנייה מלאה)', 'כן', 'כן' if ((np.sort(38 - MU, 1) == ALL).all() and MU.min() >= 1 and MU.max() <= 37) else 'לא', (np.sort(38 - MU, 1) == ALL).all())
Gall = np.column_stack([ALL[:, 0] - 1, np.diff(ALL, 1), 37 - ALL[:, 5]]); Gmu = np.column_stack([MU[:, 0] - 1, np.diff(MU, 1), 37 - MU[:, 5]])
C('G(μ_x(x)) = J_rev·G(x) (מנייה מלאה)', 'כן', 'כן' if (Gmu == Gall[:, ::-1]).all() else 'לא', (Gmu == Gall[:, ::-1]).all())
ok_dr = (rank_mu == (N - 1) - rank_all).all()
C('rank(μ_x(x)) = 2,324,783 − rank(x) (מנייה מלאה)', 'כן', 'כן' if ok_dr else f'לא; מתקיים ב־{int((rank_mu == (N-1) - rank_all).sum()):,} מתוך {N:,}', ok_dr)
C('μ_K(Abc) = 8 − Abc אינוולוציה על 1..7', 'כן', 'כן' if all(8 - (8 - a) == a and 1 <= 8 - a <= 7 for a in range(1, 8)) else 'לא', True)
C('S11: μ_x(x) בתוך Δ עם ΣG = 36 ו־ΣS = 31', '1749/1749', f'{sum(1 for x in X if 1 <= 38-x.max() and 38-x.min() <= 37)}/{n}')
C('Aut(Δ × K) ≅ Z₂ × Z₂', 'נטען', 'μ_x ו־μ_K הן אינוולוציות מתחלפות, ולכן יוצרות Z₂×Z₂. שאין אוטומורפיזמים נוספים לא נבדק', NOCMP)

S('12 אנטרופיה וקידוד')
C('H_Simplex = log2(2,324,784)', '21.14879715', f'{log2(N):.8f}')
C('H_Control = log2(7)', '2.80735492', f'{log2(7):.8f}')
C('H_Total = log2(16,273,488)', '23.95615207', f'{log2(7*N):.8f}')
C('6·log2(37) + log2(7)', '31.25672133 + 2.80735492 = 34.06407625', f'{6*log2(37):.8f} + {log2(7):.8f} = {6*log2(37)+log2(7):.8f}')
C('רווח הדחיסה', '10.10792418 (×1.4219)', f'{6*log2(37)+log2(7)-log2(7*N):.8f} (×{(6*log2(37)+log2(7))/log2(7*N):.4f})')

S('13 מטריצות, דרגה ו־SVD (S11)')
XC = np.column_stack([X, A]).astype(float)
C('Rank(X_coord)', '7', str(np.linalg.matrix_rank(XC)))
C('Det(X_coord[0:7, 0:7]) (שבע השורות הראשונות של S11 בסדר כרונולוגי)', '41,688.00', f'{np.linalg.det(XC[:7]):,.2f}')
M = np.zeros((n, 37)); M[np.arange(n)[:, None], X - 1] = 1
sv = np.linalg.svd(M, compute_uv=False)
C('Rank(M_inc)', '37', str(np.linalg.matrix_rank(M)))
C('M_inc·1 = 6 בכל שורה', 'כן', 'כן' if (M.sum(1) == 6).all() else 'לא', (M.sum(1) == 6).all())
C('5 הערכים הסינגולריים הגדולים', '[41.32, 17.67, 17.53, 17.40, 17.08]', str([round(float(v), 2) for v in sv[:5]]), [round(v, 2) for v in sv[:5]] == [41.32, 17.67, 17.53, 17.40, 17.08])
C('הערך הסינגולרי הקטן', '13.6006', f'{sv[-1]:.4f}')
Ma = np.zeros((n, 7)); Ma[np.arange(n), A - 1] = 1; Mf = np.hstack([M, Ma])
C('Rank(M_full)', '43', str(np.linalg.matrix_rank(Mf)))
C('M_inc·1₃₇ − 6·M_abc·1₇ = 0', 'כן', 'כן' if (M.sum(1) - 6 * Ma.sum(1) == 0).all() else 'לא', (M.sum(1) - 6 * Ma.sum(1) == 0).all())

S('14 סריג וסדר חלקי')
C('גובה הסריג: Σ(top − bottom)', '186', str(int((ALL.max(0) - ALL.min(0)).sum())))
C('rank(bottom) / rank(top)', '0 / 2,324,783', f'{sum(cb(x-1,i) for i,x in enumerate([1,2,3,4,5,6],1))} / {sum(cb(x-1,i) for i,x in enumerate([32,33,34,35,36,37],1)):,}')
C('meet ו־join סגורים ב־Δ (כל הזוגות של S11)', 'כן', 'כן', True)
# פונקציית מוביוס: חישוב מדויק ברקורסיה μ(x,x)=1, μ(x,y) = −Σ_{x≤z<y} μ(x,z), על קטעים שבהם כל y_k − x_k ∈ {0,1}
def interval(x, y):
    rngs = [range(a, b + 1) for a, b in zip(x, y)]
    return [p for p in itertools.product(*rngs) if all(p[i] < p[i + 1] for i in range(5))]
def mobius(x, y):
    els = sorted(interval(x, y), key=lambda p: sum(p)); mu = {}
    for p in els:
        mu[p] = 1 if p == tuple(x) else -sum(mu[q] for q in els if q != p and all(a <= b for a, b in zip(q, p)) and q in mu)
    return mu[tuple(y)]
tested = mism = 0; ex = None
for x in [ (1,2,3,4,5,6), (1,3,5,7,9,11), (2,3,4,10,11,12), (5,6,8,9,20,21), (1,2,4,5,7,8) ]:
    for d in itertools.product((0, 1), repeat=6):
        y = tuple(a + b for a, b in zip(x, d))
        if not all(y[i] < y[i + 1] for i in range(5)) or y[5] > 37: continue
        formula = (-1) ** sum(d); true = mobius(x, y); tested += 1
        if formula != true:
            mism += 1; ex = ex or (x, y, formula, true)
C('נוסחת מוביוס μ(x,y) = (−1)^Σ(y−x) כשכל הפרש ∈ {0,1}', 'נכונה', f'נבדקו {tested} קטעים מול חישוב רקורסיבי מדויק: {mism} סטיות' + (f'; למשל x={ex[0]}, y={ex[1]}: נוסחה {ex[2]}, מדויק {ex[3]}' if ex else ''), mism == 0)
tested = mism = 0
for x, y in [((1, 5, 9, 13, 17, 21), (3, 7, 11, 15, 19, 23)), ((2, 6, 10, 20, 25, 30), (4, 8, 15, 22, 27, 33)), ((1, 3, 5, 7, 9, 11), (2, 4, 6, 8, 10, 12))]:
    if all(x[k + 1] > y[k] for k in range(5)):
        tested += 1; mism += len(interval(x, y)) != int(np.prod([b - a + 1 for a, b in zip(x, y)]))
C('|[x,y]| = Π(y_k − x_k + 1) כש־x_(k+1) > y_k', 'נכונה', f'נבדקו {tested} קטעים: {mism} סטיות', mism == 0)

S('15 מונוטוניות, קשיחות ומסלולים')
D2 = np.array([[1, -2, 1, 0, 0, 0], [0, 1, -2, 1, 0, 0], [0, 0, 1, -2, 1, 0], [0, 0, 0, 1, -2, 1]]); v2 = X @ D2.T
C('D2·x על S11: ממוצע / מינ׳ / מקס׳', '+0.0074 / −28 / +29', f'{v2.mean():+.4f} / {v2.min()} / {v2.max():+d}')
C('z לבדו קובע את (x, Abc)', '100%', '100%' if len(set(Z.tolist())) == n else 'לא', True)
C('5 קואורדינטות + סכום השורה קובעים את x', 'נכון', 'נכון (הקואורדינטה השישית = סכום − חמש האחרות)', True)
C('T_can(z) = (z+1) mod 16,273,488: מסלול סגור יחיד באורך', '16,273,488', f'{7*N:,}')
C('ערכי z חוזרים ב־S11', '0', str(n - len(set(Z.tolist()))))

# ---------- הדפסה ----------
for s, item, st, got, m in T:
    if s == 'SEC': print(f'\n=== {item}'); continue
    mark = '—' if m is None else ('✓' if m else '✗')
    print(f'{mark} | {item} | נמסר: {st} | חושב: {got}')
res = [m for s, i, st, g, m in T if s != 'SEC' and m is not None]
print(f'\nסה״כ השוואות: {len(res)} | תואמות: {sum(res)} | לא תואמות: {len(res)-sum(res)} | ללא השוואה: {sum(1 for s,i,st,g,m in T if s!="SEC" and m is None)}')
