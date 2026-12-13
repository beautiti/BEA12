"""אימות החתימה הפורמלית z: D = Δ⁶₃₇ × {1..7} → [0, 16,273,487], על כל המרחב (מנייה מלאה) ועל נתוני S11.
  z(x, ABC) = 7·rank(x) + (ABC − 1),  rank(x) = Σ_{k=1..6} C(x_k − 1, k)
  ABC = (z mod 7) + 1,  rank(x) = ⌊z / 7⌋
  Φ_Total = ΣG = 36 ∧ ΣS = 31 ∧ E1..E7, וגודל מרחב החתימות החוקי 16,202,683
שימוש: python3 verify_signature.py <stage2_colex_formal.csv>"""
import sys, csv, itertools
from math import comb
import numpy as np
N6, K = comb(37, 6), 7
ALL = np.array(list(itertools.combinations(range(1, 38), 6)), dtype=np.int64)
binom = np.array([[comb(v - 1, k) for v in range(1, 38)] for k in range(7)], dtype=np.int64)
rank = sum(binom[k][ALL[:, k - 1] - 1] for k in range(1, 7))
out = []
def chk(sec, item, res, ok): out.append((sec, item, res, ok)); print(f"{'✓' if ok else ('✗' if ok is False else '—')} | {sec} | {item} | {res}")

# 1. התחום
chk('תחום', '|Δ⁶₃₇| = C(37,6)', f'{len(ALL):,}', len(ALL) == 2324784)
chk('תחום', '|D| = 7·C(37,6)', f'{7*N6:,}', 7 * N6 == 16273488)
# 2. rank
chk('rank', 'טווח rank על כל Δ', f'[{rank.min():,}, {rank.max():,}]', rank.min() == 0 and rank.max() == N6 - 1)
chk('rank', 'rank חד־חד־ערכי ועל ל־[0, 2,324,783]', 'כן' if (np.sort(rank) == np.arange(N6)).all() else 'לא', bool((np.sort(rank) == np.arange(N6)).all()))
# 3. z על כל D
Z = (7 * rank[:, None] + np.arange(7)[None, :]).ravel()                    # כל 16,273,488 הזוגות (x, ABC)
chk('z', 'טווח z על כל D', f'[{Z.min():,}, {Z.max():,}]', Z.min() == 0 and Z.max() == 7 * N6 - 1)
srt = np.sort(Z)
chk('z', 'z חד־חד־ערכי ועל: z ממוין = 0, 1, …, 16,273,487', 'כן' if (srt == np.arange(7 * N6)).all() else 'לא', bool((srt == np.arange(7 * N6)).all()))
# 4. הפיכות: ABC = z mod 7 + 1, rank = z // 7, ושחזור x
abc = np.tile(np.arange(1, 8), N6); rk = np.repeat(rank, 7)
chk('הפיכות', 'ABC = (z mod 7) + 1 על כל D', f'{int(((Z % 7) + 1 == abc).sum()):,} / {7*N6:,}', bool(((Z % 7) + 1 == abc).all()))
chk('הפיכות', 'rank = ⌊z / 7⌋ על כל D', f'{int((Z // 7 == rk).sum()):,} / {7*N6:,}', bool((Z // 7 == rk).all()))
inv = np.empty(N6, dtype=np.int64); inv[rank] = np.arange(N6)              # rank → אינדקס השישייה
rec = ALL[inv[Z // 7]]                                                      # שחזור x מכל z
chk('הפיכות', 'x משוחזר מ־⌊z/7⌋ זהה ל־x המקורי על כל D', 'כן' if (rec == np.repeat(ALL, 7, axis=0)).all() else 'לא', bool((rec == np.repeat(ALL, 7, axis=0)).all()))
# 5. Φ_Total על המרחב
G = np.column_stack([ALL[:, 0] - 1, np.diff(ALL, 1), 37 - ALL[:, 5]]); S = np.column_stack([ALL[:, 0] - 1, np.diff(ALL, 1) - 1, 37 - ALL[:, 5]])
chk('Φ_Total', 'ΣG = 36 בכל נקודה של Δ', 'כן' if (G.sum(1) == 36).all() else 'לא', bool((G.sum(1) == 36).all()))
chk('Φ_Total', 'ΣS = 31 בכל נקודה של Δ', 'כן' if (S.sum(1) == 31).all() else 'לא', bool((S.sum(1) == 31).all()))
Qv, Wv, Rv, Tv, yv = ALL[:, 0], ALL[:, 1], ALL[:, 3], ALL[:, 4], ALL[:, 5]; sm = ALL.sum(1)
e47 = (Qv <= 23) & (yv >= 11) & (Tv - Qv > 4) & (yv - Wv > 4) & (sm >= 41) & (sm <= 182)
a = np.arange(1, 8)[None, :]; e2 = ~(ALL[:, 3:, None] == a[:, None, :]).any(1); e3 = ALL[:, 3:4] >= a
ok_states = int((e47[:, None] & e2 & e3).sum())
chk('Φ_Total', 'מספר המצבים שעוברים E2–E7 על D', f'{ok_states:,}', ok_states == 16202683)
chk('Φ_Total', 'E1 (ייחודיות שורה)', 'תכונה של קבוצת שורות, לא של מצב בודד. אי אפשר להחיל אותה על (x, ABC) אחד', None)
# 6. נתוני S11
R = [r for r in csv.DictReader(open(sys.argv[1], encoding='utf-8')) if r['segment'] == 'S11']
X = np.array([sorted(int(r[c]) for c in ('Q', 'W', 'E', 'R', 'T', 'y')) for r in R]); A_ = np.array([int(r['Abc']) for r in R]); n = len(R)
zr = 7 * sum(binom[k][X[:, k - 1] - 1] for k in range(1, 7)) + (A_ - 1)
chk('S11', 'z של כל שורה בטווח ותואם לקובץ שלב 2', f'{int((zr == np.array([int(r["z=K*rank+d"]) for r in R])).sum())}/{n}', bool((zr == np.array([int(r['z=K*rank+d']) for r in R])).all()))
chk('S11', 'E1: אין שורות כפולות', f'{n - len(set(map(tuple, np.column_stack([X, A_]).tolist())))} כפולות', len(set(map(tuple, np.column_stack([X, A_]).tolist()))) == n)
rules = {'E2 ABC ∉ {R,T,y}': np.array([a not in x[3:] for a, x in zip(A_, X)]), 'E3 R ≥ ABC': X[:, 3] >= A_, 'E4 Q ≤ 23': X[:, 0] <= 23,
         'E5 y ≥ 11': X[:, 5] >= 11, 'E6 אין 5 עוקבים': (X[:, 4] - X[:, 0] > 4) & (X[:, 5] - X[:, 1] > 4), 'E7 41 ≤ Σ ≤ 182': (X.sum(1) >= 41) & (X.sum(1) <= 182)}
allok = np.ones(n, bool)
for k, m in rules.items():
    allok &= m; bad = np.flatnonzero(~m)
    chk('S11', k, f'{int(m.sum())}/{n}' + ('' if m.all() else f" | מפרות: {', '.join(R[i]['date'] + ' ' + str(X[i].tolist()) + ' ABC=' + str(A_[i]) for i in bad[:6])}"), bool(m.all()))
chk('S11', 'Φ_Total (E1–E7) מתקיים בכל שורות S11', f'{int(allok.sum())}/{n}', bool(allok.all()))
print(f"\nתואמים: {sum(1 for o in out if o[3] is True)} | לא תואמים: {sum(1 for o in out if o[3] is False)} | לא ניתן לבדיקה: {sum(1 for o in out if o[3] is None)}")
