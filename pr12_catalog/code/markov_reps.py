import os,re,sys,collections
root=sys.argv[1]
MK={ # Markov-m representations (framework R4,R5,R6,R10,R24,R25,R27,R29,R30) as they can appear in code
 'H_m_value':r'prev\w*|memory\d|v\[\s*:\s*-\s*\w+\s*\]|np\.r_\[\s*0\s*,\s*\w+\[\s*:-|X\[\s*t\s*-\s*\d|x\[\s*t\s*-\s*\d|S\[t\]\[.*S\[t\s*\+\s*1\]|lag\w*',
 'R_m_rank':r'(?:z|Z|rank|RK|RL)\s*\[\s*t\s*\+\s*1\s*\]|(?:z|Z|rank|RK)\[\s*1\s*:\s*\]|(?:z|Z)\[t\s*\+\s*2\]|recurs\w*|lcg|qcg|berlekamp|massey',
 'dR_m':r'np\.diff\(\s*(?:z|Z|rank|RK)\b|\bd[zZ]\b|delta_?r|Δr|dr\s*=',
 'Rel_det':r'contradict\w*|functional.?dep\w*|consistent|repeated.?context|k\*|kstar|\bk_star',
 'Automaton':r'mealy|automat\w*|n_states|num_states|DRAT|pycosat|pysat|cadical|kissat|minisat|glucose',
 'Kernel':r'transition_?matrix|bincount\([^)]*\*\s*\w+\s*\+|np\.add\.at|counts?\[\s*\w+\s*,\s*\w+\s*\]|Counter\(\s*zip',
 'CI_MTD':r'mutual_info|conditional.?mutual|\bCMI\b|\bMTD',
}
OT={
 'C':r'abc|\bC\[|\bC\s*=|\bcls\b|\bK\s*=\s*7',
 'x':r'range\(\s*6\s*\)|x\w*\[\s*:?\s*,?\s*5\s*\]|np\.sort|sorted\(',
 'rank':r'colex|unrank|rank\w*\s*\(|comb\(\s*\w+\s*-\s*1\s*,',
 'phase':r'%\s*7\b|weekday|isoweekday|slot|//\s*7',
 'shift':r'gap\w*|np\.diff\(\s*d\b|offset|anchor|\bh_n\b|days?_since',
 'reset':r'(?:gap|h|diff)\w*\s*(?:>=|≥)\s*7|new_block|block_of|b\(t\)',
}
RM={k:re.compile(v,re.I) for k,v in MK.items()}; RO={k:re.compile(v,re.I) for k,v in OT.items()}
rows=[]
for dp,_,fs in os.walk(root):
  for f in fs:
    if not f.endswith('.py'): continue
    p=os.path.join(dp,f); t=open(p,errors='ignore').read()
    m={k:bool(r.search(t)) for k,r in RM.items()}; o={k:bool(r.search(t)) for k,r in RO.items()}
    rows.append((os.path.relpath(p,root),m,o))
print('py',len(rows))
for k in MK: print('MK',k,sum(r[1][k] for r in rows))
for k in OT: print('OT',k,sum(r[2][k] for r in rows))
anyM=lambda m:any(m.values())
base=[r for r in rows if anyM(r[1]) and r[2]['C'] and r[2]['x'] and r[2]['rank']]
print('Markov(any rep)+C+x+rank:',len(base))
print(' +phase',sum(r[2]['phase'] for r in base),' +shift',sum(r[2]['shift'] for r in base),' +phase+shift',sum(r[2]['phase'] and r[2]['shift'] for r in base),' +reset',sum(r[2]['reset'] for r in base))
with open(sys.argv[2],'w') as o:
  o.write('path\t'+'\t'.join(MK)+'\t'+'\t'.join(OT)+'\n')
  for r in sorted(rows): o.write(r[0]+'\t'+'\t'.join(str(int(r[1][k])) for k in MK)+'\t'+'\t'.join(str(int(r[2][k])) for k in OT)+'\n')
print('--- Markov+C+x+rank+phase+shift:')
for r in sorted(base):
  if r[2]['phase'] and r[2]['shift']: print(''.join(k[0] if r[1][k] else '.' for k in MK), r[0])
