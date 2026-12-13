"""אימות כל אחת מהנוסחאות והפונקציות בסעיף "נוסחאות" שבטקסט: על כל המרחב (מנייה מלאה) ועל 1,749 השורות של S11."""
import sys, csv, itertools
from math import comb, log2, factorial
import numpy as np
R = [r for r in csv.DictReader(open(sys.argv[1], encoding='utf-8')) if r['segment'] == 'S11']
X = np.array([[int(r[c]) for c in ('Q', 'W', 'E', 'R', 'T', 'y')] for r in R]); A = np.array([int(r['Abc']) for r in R]); n = len(R)
res = []
def ok(name, val, good): res.append((name, val, good)); print(f"{'✓' if good else '✗'} | {name} | {val}")
# 1
ok('Total_Phase_Space = comb(37,6)*7 = 16,273,488', comb(37, 6) * 7, comb(37, 6) * 7 == 16273488)
ok('Simplex_Volume = 31^6/6! = 108,211.77', f'{31**6/factorial(6):,.2f}', abs(31**6 / factorial(6) - 108211.77) < 0.01)
ok('Shannon_Entropy_Bits = log2(16,273,488) = 23.956', f'{log2(16273488):.3f}', round(log2(16273488), 3) == 23.956)
# 2 — על כל המרחב ועל הנתונים
allsets = list(itertools.combinations(range(1, 38), 6))
g_all = all((a[0]-1)+(a[1]-a[0])+(a[2]-a[1])+(a[3]-a[2])+(a[4]-a[3])+(a[5]-a[4])+(37-a[5]) == 36 for a in allsets)
s_all = all((a[0]-1)+(a[1]-a[0]-1)+(a[2]-a[1]-1)+(a[3]-a[2]-1)+(a[4]-a[3]-1)+(a[5]-a[4]-1)+(37-a[5]) == 31 for a in allsets)
i_all = all((a[1]-a[0])+(a[2]-a[1])+(a[3]-a[2])+(a[4]-a[3])+(a[5]-a[4]) == a[5]-a[0] for a in allsets)
ok('Gap_Sum_Identity = 36', f'כל {len(allsets):,} השישיות: {g_all} | S11: {int(((X[:,0]-1)+np.diff(X,1).sum(1)+(37-X[:,5])==36).sum())}/{n}', g_all)
ok('Slack_Sum_Identity = 31', f'כל המרחב: {s_all} | S11: {int(((X[:,0]-1)+(np.diff(X,1)-1).sum(1)+(37-X[:,5])==31).sum())}/{n}', s_all)
ok('Internal_Gaps_Sum = y − Q', f'כל המרחב: {i_all} | S11: {int((np.diff(X,1).sum(1)==X[:,5]-X[:,0]).sum())}/{n}', i_all)
# 3
rank = lambda a: comb(a[0]-1, 1)+comb(a[1]-1, 2)+comb(a[2]-1, 3)+comb(a[3]-1, 4)+comb(a[4]-1, 5)+comb(a[5]-1, 6)
rk_all = sorted(rank(a) for a in allsets)
ok('Colex_Rank: התאמה חד־חד־ערכית ועל ל־0..C(37,6)−1', f'{rk_all == list(range(comb(37,6)))}', rk_all == list(range(comb(37, 6))))
Z = np.array([7 * rank(x) + (a - 1) for x, a in zip(X, A)]); Zf = np.array([int(r['z=K*rank+d']) for r in R])
ok('Global_Address_z = 7·rank + (ABC − 1)', f'זהה לקובץ השלב הקודם: {int((Z==Zf).sum())}/{n}', bool((Z == Zf).all()))
ok('Recover_ABC = (z % 7) + 1', f'{int(((Z%7)+1==A).sum())}/{n}', bool(((Z % 7) + 1 == A).all()))
ok('Unrank_Index = z // 7 (= rank)', f'{int(sum(z//7==rank(x) for z,x in zip(Z,X)))}/{n}', all(z // 7 == rank(x) for z, x in zip(Z, X)))
# 4
mu = lambda a: tuple(sorted(38 - v for v in a))
inv = all(mu(mu(a)) == a for a in allsets); inside = all(1 <= min(mu(a)) and max(mu(a)) <= 37 for a in allsets)
ok('Complement_Operator mu(x) = 38 − x: אינוולוציה וסגור במרחב', f'כל המרחב: אינוולוציה {inv}, נשאר ב־1..37 {inside} | S11: {sum(1 for x in X if all(1<=38-v<=37 for v in x))}/{n}', inv and inside)
cnt = [[0]*38 for _ in range(6)]
for a in allsets:
    for k in range(6): cnt[k][a[k]] += 1
sp = all(cnt[k][v] == comb(v-1, k)*comb(37-v, 5-k) for k in range(6) for v in range(1, 38))
ok('Support_Polynomial N_k(v) = comb(v−1,k)·comb(37−v,5−k), k = 0..5 (מקום k+1)', f'מול מנייה מלאה: {sp}', sp)
bf = lambda x, a: (1 <= x[0] < x[1] < x[2] < x[3] < x[4] < x[5] <= 37) and (1 <= a <= 7) and ((x[0]-1)+(x[5]-x[0])+(37-x[5]) == 36) and ((x[0]-1)+sum(x[i+1]-x[i]-1 for i in range(5))+(37-x[5]) == 31)
ok('Boolean_Filter', f'S11: {sum(bf(x,a) for x,a in zip(X,A))}/{n}', all(bf(x, a) for x, a in zip(X, A)))
red = all(((x[0]-1)+(x[5]-x[0])+(37-x[5]) == 36) for x in allsets)
print(f"  הערה: שני תנאי הסכום במסנן מתקיימים בכל נקודה במרחב ({red}), ולכן אינם מסננים דבר מעבר לשני התנאים הראשונים")
# סריג (meet/join) על כל זוגות S11
I, J = np.triu_indices(n, 1); mn = np.minimum(X[I], X[J]); mx = np.maximum(X[I], X[J])
ok('סריג: meet ו־join רכיביים של שתי שורות נשארים ממוינים ובתוך 1..37', f'{len(I):,} זוגות: meet {bool((np.diff(mn,1)>0).all())}, join {bool((np.diff(mx,1)>0).all())}', bool((np.diff(mn, 1) > 0).all() and (np.diff(mx, 1) > 0).all()))
ok('דטרמיננטה 41,688 של תת־מטריצה 7×7', 'לא צוין מאילו 7 שורות נבנתה, ולכן אי אפשר לשחזר', False)
print(f"\nאומתו: {sum(1 for r in res if r[2])}/{len(res)}")
