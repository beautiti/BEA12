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
if 0:
 # brute count of S over all 7-multisets of [37] (y-coords) and fibre sizes
cnt=0; fib=collections.Counter()
for y in itertools.combinations_with_replacement(range(1,38),7):
    m=(y[0]-1,)+tuple(y[k+1]-y[k] for k in range(6))+(37-y[6],)
    if in_S(m):
        cnt+=1
        fib['dup' if len(set(y))<7 else 'r=%d'%sum(v<=7 for v in y)]+=1
print("|S| by explicit inequalities =",cnt," formula =",C(37,7)-C(30,7)+7*C(36,5))
tot=sum(v*(1 if k=='dup' else int(k[2:])) for k,v in fib.items())
print("fibres:",dict(sorted(fib.items()))," sum of fibre sizes =",tot," = 7*C(37,6) =",7*C(37,6))
print("T = 36D7 & {m0<=6}:",C(43,7)-C(36,7))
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
