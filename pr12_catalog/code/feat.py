import os,re,sys,csv,collections
root=sys.argv[1]; grp={r['path']:r['group'] for r in csv.DictReader(open(sys.argv[2]),delimiter='\t')}
F={
 'RESET':r'איפוס|\breset|h\s*(?:>=|≥)\s*7|gap\s*(?:>=|≥)\s*7|\bh_n\b|block_?start|new_?block|בלוק',
 'SHIFT':r'הזזה|מוזז|\bshift|\boffset|\blag\b|\blags?\s*=',
 'PHASE':r'פאזה|\bphase|φ|\bphi\b|weekday|day.of.week|\bdow\b|mod\s*7|%\s*7|יום בשבוע|isoweekday',
 'C':r'\bAbc\b|\bC_n\b|\bC_t\b|\bC\s*∈|\[\s*[\'"]C[\'"]\s*\]|\bcls\b|\bK\s*=\s*7',
 'X':r'שרשרת|\bchain|x_?1\b.*x_?6|x\[0\].*x\[5\]|\bx_n\b|\bx_t\b|combinations\([^)]*6\)|6-tuple|Δ',
 'RANK':r'\brank|colex|unrank|\bz_n\b|\bz\s*=\s*7',
 'MARKOV':r'markov|מרקוב|order[\s_-]*[mk]\b|\border\s*=|memory|זיכרון|context|\bCMI\b|transition[_ ]matrix|k-gram|n-gram|סדר m',
}
R={k:re.compile(v,re.I|re.S) for k,v in F.items()}
rows=[]
for dp,_,fs in os.walk(root):
  for f in fs:
    p=os.path.join(dp,f); rel=os.path.relpath(p,root)
    if f.endswith(('.zip','.xlsx','.png','.pdf','.gz','.npz','.pkl','.npy','.cnf','.drat')): continue
    try: t=open(p,encoding='utf-8',errors='ignore').read()
    except: continue
    h={k:bool(r.search(t)) for k,r in R.items()}
    rows.append((rel,grp.get(rel,'?'),h,len(t)))
print('text files scanned',len(rows))
for k in F: print(k,sum(r[2][k] for r in rows))
T=lambda h:h['RESET'] or h['SHIFT'] or h['PHASE']
T3=lambda h:h['RESET'] and h['SHIFT'] and h['PHASE']
full=[r for r in rows if T(r[2]) and h_all(r[2])] if False else None
core=lambda h:h['C'] and h['X'] and h['RANK'] and h['MARKOV']
A=[r for r in rows if core(r[2]) and T(r[2])]
B=[r for r in rows if core(r[2]) and T3(r[2])]
print('core(C,X,RANK,MARKOV)',sum(core(r[2]) for r in rows))
print('core + any time',len(A)); print('core + all 3 time',len(B))
with open(sys.argv[3],'w') as o:
  o.write('path\tgroup\t'+'\t'.join(F)+'\tall7\n')
  for r in sorted(rows):
    o.write(r[0]+'\t'+r[1]+'\t'+'\t'.join('1' if r[2][k] else '0' for k in F)+'\t'+('1' if r in B else '0')+'\n')
print('--- all 7:')
for r in sorted(B): print(r[1],r[0])
