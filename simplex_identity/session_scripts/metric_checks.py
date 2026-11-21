import warnings, random, itertools, math; warnings.filterwarnings("ignore")
import openpyxl, sys
rows=list(openpyxl.load_workbook(sys.argv[1],read_only=True).active.iter_rows(values_only=True))[1:]
SYS=[([int(r[k]) for k in range(2,8)],int(r[8])) for r in rows if max(int(r[k]) for k in range(2,8))<=37 and int(r[8])<=7]
Y=lambda x,c: sorted(x+[c]); M=lambda y:[y[0]-1]+[y[k+1]-y[k] for k in range(6)]+[37-y[6]]
viol=0; n=0
for a,b in itertools.combinations(range(len(SYS)),2):
    (x,c),(u,d)=SYS[a],SYS[b]
    din=sum(abs(p-q) for p,q in zip(x,u))+abs(c-d); dout=sum(abs(p-q) for p,q in zip(Y(x,c),Y(u,d)))
    viol+= dout>din; n+=1
print("pairs:",n," L1(y,y') > L1(x,x')+|C-C'| :",viol)
x=[2,27,28,32,35,36]
for c,d in((1,2),(2,3)):
    print("C %d->%d: L1 in m = %d ; L1 in y = %d"%(c,d,sum(abs(p-q) for p,q in zip(M(Y(x,c)),M(Y(x,d))) ),sum(abs(p-q) for p,q in zip(Y(x,c),Y(x,d)))))
V=[[1+36*(i<k) for k in range(1,8)] for i in range(8)]
print("edge lengths in y-coords (/36):",sorted({round(math.dist(V[i],V[k])/36,4) for i in range(8) for k in range(i)}))
print("edge lengths in m-coords (/36):",{round(math.dist([36*(t==i) for t in range(8)],[36*(t==k) for t in range(8)])/36,4) for i in range(8) for k in range(i)})
print("zeros in m among records:",sum(0 in M(Y(x,c)) for x,c in SYS),"of",len(SYS))
