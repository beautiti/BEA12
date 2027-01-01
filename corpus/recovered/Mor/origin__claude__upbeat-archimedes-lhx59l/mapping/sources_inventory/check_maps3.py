"""REPORT_maps3 (C__REPORT_maps3.md) numeric claims checked on raw input_from_raw_S.csv.
Definitions used (mine, stated): phi = date.toordinal() mod 7 ; h = day gap ; j = #{x < C} ; C = Abc ; x = Q..y.
Each line prints doc value next to raw value; no decision taken."""
import csv, datetime as dt, collections as co, math
R=list(csv.DictReader(open('../decisions/input_from_raw_S.csv')))
for r in R:
    r['d']=dt.date.fromisoformat(r['date']); r['C']=int(r['Abc']); r['x']=[int(r[c]) for c in 'Q W E R T y'.split()]
    r['NA']=int(r['N_A']); r['K']=int(r['K']); r['j']=sum(v<r['C'] for v in r['x'])
seg=co.OrderedDict()
for r in R: seg.setdefault(r['segment'],[]).append(r)
print('seg | n | phi-law | C notin x | NA,K | |Omega| C(NA,7) or C(NA,6)*K | max j | C cells seen/K^2 | j cells | C up/eq/down | x most | x least')
for s,L in seg.items():
    ph=sum((L[i]['d'].toordinal()%7)==((L[i-1]['d'].toordinal()+(L[i]['d']-L[i-1]['d']).days)%7) for i in range(1,len(L)))
    nin=sum(r['C'] not in r['x'] for r in L)
    NA={r['NA'] for r in L}; K={r['K'] for r in L}
    na=max(NA); k=max(K)
    om=math.comb(na,7) if na==k else math.comb(na,6)*k
    cc={(L[i-1]['C'],L[i]['C']) for i in range(1,len(L))}; jc={(L[i-1]['j'],L[i]['j']) for i in range(1,len(L))}
    ud=co.Counter((L[i]['C']>L[i-1]['C'])-(L[i]['C']<L[i-1]['C']) for i in range(1,len(L)))
    xf=co.Counter(v for r in L for v in r['x']); allv={v:xf.get(v,0) for v in range(1,na+1)}
    mx=max(allv.items(),key=lambda t:(t[1],-t[0])); mn=min(allv.items(),key=lambda t:(t[1],t[0]))
    print(s,len(L),'%d/%d'%(ph,len(L)-1),'%d/%d'%(nin,len(L)),sorted(NA),sorted(K),om,max(r['j'] for r in L),'%d/%d'%(len(cc),k*k),'%d/49'%len(jc),'%d/%d/%d'%(ud[1],ud[0],ud[-1]),mx,mn)
print('-- boundaries: last id, first id, days, shared x')
ks=list(seg)
for a,b in zip(ks,ks[1:]):
    p,q=seg[a][-1],seg[b][0]
    print(a,'->',b,p['id'],q['id'],(q['d']-p['d']).days,len(set(p['x'])&set(q['x'])),'phi',p['d'].toordinal()%7,q['d'].toordinal()%7)
print('date range',R[0]['date'],R[-1]['date'])
print('-- C graph: strongly connected, directed diameter, beta1 (undirected simple, no loops: E-V+comp); repeated full states (x,C)')
for s,L in seg.items():
    E={(L[i-1]['C'],L[i]['C']) for i in range(1,len(L))}; V={r['C'] for r in L}
    adj=co.defaultdict(set)
    for a,b in E: adj[a].add(b)
    def bfs(u):
        D={u:0}; Q=[u]
        for w in Q:
            for v in adj[w]:
                if v not in D: D[v]=D[w]+1; Q.append(v)
        return D
    Ds={u:bfs(u) for u in V}; sc=all(len(Ds[u])==len(V) for u in V)
    diam=max(max(d.values()) for d in Ds.values())
    U={frozenset(e) for e in E if e[0]!=e[1]}
    par={v:v for v in V}
    def f(v):
        while par[v]!=v: v=par[v]
        return v
    for e in U:
        a,b=tuple(e); par[f(a)]=f(b)
    comp=len({f(v) for v in V})
    st=co.Counter((tuple(r['x']),r['C']) for r in L)
    print(s,'strong',sc,'diam',diam,'beta1',len(U)-len(V)+comp,'repeated states',sum(c>1 for c in st.values()))
