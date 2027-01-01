# -*- coding: utf-8 -*-
import os, subprocess, re, sys
ROOT='/home/user/Mor'
# כל קבצי הטקסט בענף Kim2 (עץ עבודה + corpus/recovered)
out=subprocess.run(['git','ls-files'],cwd=ROOT,capture_output=True,text=True).stdout.split('\n')
files=[f for f in out if f and os.path.isfile(os.path.join(ROOT,f))]
TXT=('.md','.txt','.csv','.tsv','.py','.json','.out')
files=[f for f in files if f.lower().endswith(TXT)]
print('קבצי טקסט בענף Kim2: %d (מתוך %d קבצים מנוהלים)'%(len(files),len([f for f in out if f])))

TOPICS={
 'ש1 חוקיות בלוק / מצבי סיכום': [r'beg\(n\)',r'\bבלוק',r'Myhill',r'Nerode',r'מצב סיכום',r'summary state'],
 'ש1 אוטומט / Mealy':            [r'Mealy',r'\bDFA\b',r'אוטומט',r'automat'],
 'ש2 איפוס AP1/A1a/A1b':         [r'AP1',r'AP_1',r'A1a',r'A_\{1a\}',r'A1b',r'A_\{1b\}',r'איפוס'],
 'ש2 k-אוטומטי / Thue-Morse':    [r'Thue',r'Morse',r'k-אוטומט',r'Cobham',r'בסיס k',r'base.k'],
 'ש2 ראשוניות':                  [r'ראשוני',r'\bprime'],
 'ש3 מיתוג / חילוף משטר':        [r'חילוף משטר',r'מיתוג',r'switch',r'\bמשטר'],
 'ש3 משבצות Slot / Z2':          [r'משבצ',r'\bSlot',r'\bZ2\b'],
}
READ={  # הקבצים שקראתי בפועל בשרשור הזה
 'analysis_scripts/stage2_formal/stage2_colex_formal.csv',
 'robot/06_LAWS_DEFINITIONS_S.md',
 'robot/01_REGISTRY_GRAPH_FILES.md',
 'branch_docs/Mor99/Titi/comparison_v6/other/4_time_layer_v6.txt',
 'branch_docs/Mor99/titi2/angel33/limit/maps3/out/items/B13.json',
 'branch_docs/Mor99/titi2/angel33/limit/maps3/REPORT_maps3.md',
 'branch_docs/Mor99/titi2/angel33/limit/maps3/code/report_maps3_template.txt',
 'investigation6/results/FULL_stage2_output.txt',
}
READ={f for f in READ if f in set(files)}
hits={k:set() for k in TOPICS}
for f in files:
    try: s=open(os.path.join(ROOT,f),encoding='utf-8',errors='ignore').read()
    except Exception: continue
    for k,pats in TOPICS.items():
        if any(re.search(p,s) for p in pats): hits[k].add(f)
print()
print('%-34s %7s %6s %7s'%('נושא','רלוונטי','נקראו','כיסוי'))
for k in TOPICS:
    r=hits[k]; n=len(r); got=len(r&READ)
    print('%-34s %7d %6d %6.1f%%'%(k,n,got,100.0*got/n if n else 0))
allrel=set().union(*hits.values())
print('%-34s %7d %6d %6.1f%%'%('--- איחוד כל הנושאים',len(allrel),len(allrel&READ),100.0*len(allrel&READ)/len(allrel)))
print()
print('=== האם יש מידע עדכני יותר? הקבצים הרלוונטיים שעודכנו אחרונים ===')
rel=sorted(allrel)
dates=subprocess.run(['git','log','--format=%H|%ad','--date=short','-1'],cwd=ROOT,capture_output=True,text=True).stdout
top=[]
for f in rel:
    d=subprocess.run(['git','log','-1','--format=%ad','--date=short','--',f],cwd=ROOT,capture_output=True,text=True).stdout.strip()
    top.append((d,f))
top.sort(reverse=True)
for d,f in top[:12]:
    print('  %s  %s  %s'%(d,'[נקרא]' if f in READ else '[לא נקרא]',f))
print()
print('=== 15 הקבצים הרלוונטיים הגדולים שלא נקראו ===')
un=sorted(((os.path.getsize(os.path.join(ROOT,f)),f) for f in allrel-READ),reverse=True)
for sz,f in un[:15]: print('  %9d  %s'%(sz,f))
