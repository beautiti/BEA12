import sys, datetime, openpyxl
ws = openpyxl.load_workbook(sys.argv[1], data_only=True).worksheets[0]; rows=[]
for r in ws.iter_rows(min_row=2, values_only=True):
    if r[0] is None: continue
    d=r[1]
    if isinstance(d,str): a,b,c=map(int,d.strip().split('/')); d=datetime.date(c,b,a)
    elif isinstance(d,datetime.datetime): d=d.date()
    rows.append((d,[int(str(t).strip()) for t in r[2:8]],int(str(r[8]).strip())))
rows.sort(); i=len(rows)-1
while rows[i][2]<=7: i-=1
S=rows[i+1:]; X=[s[1] for s in S]
lo=[min(x[k] for x in X) for k in range(6)]; hi=[max(x[k] for x in X) for k in range(6)]
print("componentwise min", lo, "is a data row:", lo in X); print("componentwise max", hi, "is a data row:", hi in X)
mins=[x for x in X if not any(all(y[k]<=x[k] for k in range(6)) and y!=x for y in X)]
maxs=[x for x in X if not any(all(y[k]>=x[k] for k in range(6)) and y!=x for y in X)]
print("minimal elements of data poset:", len(mins), " maximal elements:", len(maxs))
from fractions import Fraction as F
from math import comb
r=F(len(S),7*comb(37,6)); print("coverage exact", r, "as % to 10 digits:", f"{float(r*100):.10f}")
