import math, itertools, collections, warnings, sys
warnings.filterwarnings("ignore")
import openpyxl
C=math.comb



def in_S(m):
    if m[0]>6: return False
    z=[k for k in range(1,7) if m[k]==0]
    if len(z)>1: return False
    if z and sum(m[:z[0]])>6: return False
    return True
rows=list(openpyxl.load_workbook(sys.argv[1],read_only=True).active.iter_rows(values_only=True))[1:]
SYS=[([int(r[k]) for k in range(2,8)],int(r[8])) for r in rows if max(int(r[k]) for k in range(2,8))<=37 and int(r[8])<=7]
bad=0; dup=0; ok_piece=0
for x,c in SYS:
    y=sorted(x+[c]); m=[y[0]-1]+[y[k+1]-y[k] for k in range(6)]+[37-y[6]]; j=y.index(c)
    bad+= not in_S(m); dup+= c in x
    s=[x[0]-1]+[x[k+1]-x[k]-1 for k in range(5)]+[37-x[5]]
    xx=[1]+[0]*0
    # piecewise-affine formula in (s,C) on piece j
    X=[k+1+sum(s[:k+1]) for k in range(6)]
    pred=[X[0]-1]+[s[k]+1 for k in range(1,j)] if j>0 else []
    full=[X[0]-1]+[X[k]-X[k-1] for k in range(1,j)]+([c-X[j-1]] if j>0 else [c-1])+[X[j]-c]+[X[k]-X[k-1] for k in range(j+1,6)]+[37-X[5]]
    if j==0: full=[c-1,X[0]-c]+[X[k]-X[k-1] for k in range(1,6)]+[37-X[5]]
    ok_piece+= full==m and X==x and j==sum(v<c for v in x)
print("records:",len(SYS)," m outside S:",bad," records with C in x:",dup," piecewise formula + j=#{x_i<C} match:",ok_piece)
