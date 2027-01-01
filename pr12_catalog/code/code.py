import os,re,sys
root=sys.argv[1]
P={
 'RESET7':r'(?:gap|diff|h)\w*\s*(?:>=|≥)\s*7|(?:>=|≥)\s*7\b.*(?:block|gap)|block_?id|new_block|reset\w*\s*\(\s*\)?.*(?:gap|week)|week.*reset',
 'SHIFT':r'\bshift\w*|offset|lag\w*\s*=|anchor',
 'PHASE':r'%\s*7\b|\bmod\s*7|weekday|isoweekday|//\s*7',
 'C':r'abc|\bC\b|\bcls\b',
 'XCHAIN':r'x\s*\[\s*:?\s*,?\s*5\s*\]|range\(\s*6\s*\)|sorted\(|np\.sort',
 'COLEX':r'comb\(\s*x\w*\[?[^)]*-\s*1\s*,|colex|unrank|rank\w*\s*\(',
 'MARKOV':r'prev\w*|\[\s*:\s*-\s*1\s*\]|\[\s*1\s*:\s*\]|context|ctx|order\s*=|memory|markov|np\.roll',
}
R={k:re.compile(v,re.I) for k,v in P.items()}
n=0;out=[]
for dp,_,fs in os.walk(root):
  for f in fs:
    if not f.endswith('.py'): continue
    p=os.path.join(dp,f); t=open(p,errors='ignore').read(); n+=1
    h={k:bool(r.search(t)) for k,r in R.items()}
    out.append((sum(h.values()),os.path.relpath(p,root),''.join(k[0] if h[k] else '.' for k in P),h))
print('py files',n)
from collections import Counter
print(Counter(o[0] for o in out))
for o in sorted(out,reverse=True)[:30]: print(o[0],o[2],o[1])
