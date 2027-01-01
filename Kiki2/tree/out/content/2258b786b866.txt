# tomi1 c8 control: replace S11 outputs by those of a planted 3-state Mealy machine (input v0), with resets
import sys,json; sys.path.insert(0,'.')
from c8_mealy import *
from pysat.solvers import Cadical153
R=load(sys.argv[1],sys.argv[2])
for mode in ('S11','S11_reset'):
    blocks=blocks_of(R,mode)
    import copy; blocks=copy.deepcopy(blocks)
    for B in blocks:
        q=0
        for i in range(len(B)-1):
            a=inp(B[i],B[i+1],'v0'); x=(hash(a[0])%5+a[1]) if False else (['Mon','Tue','Wed','Thu','Fri','Sat','Sun'].index(a[0])*3+a[1])
            B[i+1]['C']=1+((q*5+x)%7); q=(q+x)%3
    for k in (2,3):
        cls,nv,meta=encode(blocks,k,'v0'); s=Cadical153(bootstrap_with=cls); r=s.solve()
        extra=verify_model(s.get_model(),meta,k,blocks,'v0') if r else ''
        print(mode,"planted 3-state machine: k =",k,"SAT" if r else "UNSAT",extra)
# free-start control: planted machine, every block starts in a different state; k=3 must be SAT in mode S11_free
blocks=copy.deepcopy(blocks_of(R,'S11_free'))
for bi,B in enumerate(blocks):
    q=bi%3
    for i in range(len(B)-1):
        a=inp(B[i],B[i+1],'v0'); x=['Mon','Tue','Wed','Thu','Fri','Sat','Sun'].index(a[0])*3+a[1]
        B[i+1]['C']=1+((q*5+x)%7); q=(q+x)%3
for k in (2,3):
    cls,nv,meta=encode(blocks,k,'v0',free=True); s=Cadical153(bootstrap_with=cls); r=s.solve()
    print("S11_free planted (block-dependent start): k =",k,"SAT" if r else "UNSAT",verify_model(s.get_model(),meta,k,blocks,'v0',True) if r else '')
