import csv,collections,numpy as np
from scipy.optimize import linprog
R=list(csv.DictReader(open('/home/user/Mor/unified_units/06_records_full.csv',encoding='utf-8-sig')))
T=list(csv.DictReader(open('/home/user/Mor/unified_units/06_transitions_full.csv',encoding='utf-8-sig')))
m=[np.array(list(map(int,r['m'].split()))) for r in R]
v=[m[t+1]-m[t] for t in range(1748)]
def cone(idx):
    if not idx: return None
    A=-np.array([v[t] for t in idx],float); b=-np.ones(len(idx))
    r=linprog(np.zeros(8),A_ub=A,b_ub=b,bounds=[(None,None)]*8,method='highs')
    return r.status==0
def sep(I,J):
    # a.v - c >= 1 on I, <= -1 on J
    A=[np.r_[-v[t],1.0] for t in I]+[np.r_[v[t],-1.0] for t in J]
    r=linprog(np.zeros(9),A_ub=np.array(A,float),b_ub=-np.ones(len(A)),bounds=[(None,None)]*9,method='highs')
    return r.status==0
G=collections.OrderedDict()
G['נומינלי Tue→Sat (h=4)']=[int(t['n']) for t in T if t['class']=='Tue→Sat' and t['nominal']=='1']
G['נומינלי Sat→Tue (h=3)']=[int(t['n']) for t in T if t['class']=='Sat→Tue' and t['nominal']=='1']
G['מוזז־מועד (כל 465)']=[int(t['n']) for t in T if t['nominal']=='0']
G['יעד added']=[int(t['n']) for t in T if t['cls_n1']=='added']
G['יעד replaced']=[int(t['n']) for t in T if t['cls_n1']=='replaced']
G['ΔC=0 (232)']=[int(t['n']) for t in T if t['in_dC0']=='1']
for c,cnt in collections.Counter(t['class'] for t in T).most_common():
    G['מחלקה '+c]=[int(t['n']) for t in T if t['class']==c]
print('| קבוצה | גודל | קונוס אמיתי (∃a: a·v ≥ 1 לכל v) |'); print('|---|---|---|')
for k,I in G.items(): print(f'| {k} | {len(I)} | {"כן" if cone(I) else "לא"} |')
print()
pairs=[('נומינלי Tue→Sat (h=4)','נומינלי Sat→Tue (h=3)'),('נומינלי Tue→Sat (h=4)','מוזז־מועד (כל 465)'),('נומינלי Sat→Tue (h=3)','מוזז־מועד (כל 465)'),('יעד added','יעד replaced'),('ΔC=0 (232)','מוזז־מועד (כל 465)')]
print('| זוג | הפרדה לינארית ממש |'); print('|---|---|')
for a,b in pairs: print(f'| {a} מול {b} | {"כן" if sep(G[a],G[b]) else "לא"} |')
