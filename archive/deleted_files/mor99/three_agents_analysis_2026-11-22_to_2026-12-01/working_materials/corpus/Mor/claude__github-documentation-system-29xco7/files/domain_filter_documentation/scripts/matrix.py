import csv,os,re,sys,collections,json
SP=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,SP)
from queries import Q
r=list(csv.DictReader(open(os.path.join(SP,'s0/inventory.csv'))))
loc=collections.defaultdict(list)
for x in r: loc[x['sha256']].append(x)
# filename query
FN={'DDS':r'dynam|orbit|iter|invarian|lipsch|conjug|fixed|period|lyap|admiss',
    'POLY':r'polyt|simplex|facet|ehrhart|lattice|vertex|triang|face|hstar|h_star|euler',
    'COMB':r'optim|integral|unimod|tum|tdi|pigeon|invariant|potential|feasib|algor|bound|lp_|_lp|relax'}
out=[]; hits=collections.defaultdict(lambda: collections.defaultdict(int))
comp={k:re.compile(v,re.I) for k,v in Q.items()}
for h,locs in loc.items():
    t=open(os.path.join(SP,'text',h+'.txt'),'rb').read().decode('utf-8','ignore')
    paths=' '.join({l['path'] for l in locs})
    for k,c in comp.items():
        n=len(c.findall(t))
        if n: hits[h][k]=n
    for d,p in FN.items():
        if re.search(p,paths,re.I): hits[h][(d,'any','filename')]=1
with open(os.path.join(SP,'s0/query_matrix.csv'),'w',newline='') as f:
    w=csv.writer(f); w.writerow(['domain','category','qtype','sha256','n_hits','repo','branch','path'])
    for h,d in hits.items():
        for k,n in d.items():
            for l in loc[h]: w.writerow([*k,h,n,l['repo'],l['branch'],l['path']])
# summary per domain: unique matching files
summ=collections.defaultdict(set)
for h,d in hits.items():
    for k in d: summ[k[0]].add(h); summ[k].add(h)
for k in sorted(summ,key=str): print(k,len(summ[k]))
json.dump({h:{'|'.join(k):n for k,n in d.items()} for h,d in hits.items()},open(os.path.join(SP,'s0/hits.json'),'w'))
