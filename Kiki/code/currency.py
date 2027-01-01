"""Criterion A (DAG reachability, not timestamps) for every source blob cited in Kiki/ANSWERS.md.
For blob b: (1) commits that introduce it (git log --all --find-object), (2) for every origin branch tip of the
same repo, whether such a commit is an ancestor (git merge-base --is-ancestor), (3) whether b is still present in a
tip tree, and under which paths; a blob present at a tip only under _history/ or archive_superseded/ is SUPERSEDED.
For pairs (older, newer) of the same file it also checks that older's commit is an ancestor of newer's commit.
Output: Kiki/out/currency.tsv, Kiki/out/currency.out"""
import subprocess, collections
REPOS={'Mor':'/home/user/Mor','mor99':'/home/user/mor99'}
def g(r,*a,ok=False):
    p=subprocess.run(['git','-C',r,*a],capture_output=True,text=True)
    return p.returncode if ok else p.stdout
CITED=[ # (label, blob)
 ('05_mealy_S11.out (titi2 run, k=1..20)','44b48234581a7ab920dba4cf4fe77dfa1c9aed0e'),
 ('05_mealy_S1.out final','7120c7b946fe6c33d8919f40143d829537bc0b4a'),
 ('05_mealy_S1.out snapshot','cd02592feee43740af6483f73dbdfb59e88cf62f'),
 ('05_mealy_S7.out final','b26b2f6462125d063f57fee10bb66f5d75aa0087'),
 ('05_mealy_S7.out snapshot','e6a577b5a36d38d33d81f7e1901f8392fa91a516'),
 ('05_mealy.py','5b46f708d73e334b14faa74515877e0b3d5bfa3b'),
 ('07_reset_conflict.out','__PATH__mor99:origin/copies:titi2/angel33/limit/computations/07_reset_conflict.out'),
 ('B13.json (after label fix 3750fcb)','15f4039d88a99d054762ab54525e90f3d5341a0a'),
 ('B13.json (before)','6056abd4ac40fa7f880bde77002fb03212dcd299'),
 ('AUDIT_77.md','74c8af11d582dd72e45c5592b24769bb74fc2b74'),
 ('SYSTEM_MAP_FORMAL.md (titi2)','8b75fc0afa1d674ceeef8e9a71dc533465e0cbd9'),
 ('01_DS.md (pm8w4q interim)','02235a360532b1508f18f5005d905c0d1156fb8e'),
 ('01_DS.md (_history)','9a2c8f35e7fb23366dbad476bdb88d7bfce4df7a'),
 ('MOR_complete_export_all_scripts_and_outputs.zip','afd260a5d89219bd867b153a9101974f65306491'),
 ('kim2_code/scan_v2_objects.py','95e967e4f2a697562c97048579248424efc8f912'),
 ('kim2_code/scan_v2_objects.out','7194a4bdbec827f7c9df999e24a4253e9383e649'),
 ('kim2_code/scan_v2_objects.tsv','7caa462f8779eee6fdcbc99bca8033ad93e508e0'),
 ('kim2_code/sat_states_ledger.out','__PATH__Mor:origin/Kim:kim2_code/sat_states_ledger.out'),
 ('kim2_code/regularity_test.out','__PATH__Mor:origin/Kim:kim2_code/regularity_test.out'),
 ('kim2_code/reset_switch_rule.out','__PATH__Mor:origin/Kim:kim2_code/reset_switch_rule.out'),
 ('kim2_code/the_rule.out','__PATH__Mor:origin/Kim:kim2_code/the_rule.out'),
 ('kim2_code/kkernel.out','__PATH__Mor:origin/Kim:kim2_code/kkernel.out'),
 ('FINAL_SYNTHESIS.md','__PATH__Mor:origin/Kim:FINAL_SYNTHESIS.md'),
]
tips={rn:[l for l in g(r,'for-each-ref','--format=%(refname:short)','refs/remotes/origin').split() if not l.endswith('/HEAD')] for rn,r in REPOS.items()}
tiptree={}
for rn,r in REPOS.items():
    for ref in tips[rn]:
        for l in g(r,'ls-tree','-r',ref).splitlines():
            m,p=l.split('\t',1); tiptree.setdefault(m.split()[2],set()).add((rn,ref,p))
rows=[]
for label,b in CITED:
    if b.startswith('__PATH__'):
        rn,ref,p=b[8:].split(':',2); b=g(REPOS[rn],'rev-parse',f'{ref}:{p}').strip()
    for rn,r in REPOS.items():
        if g(r,'cat-file','-e',b,ok=True)!=0: continue
        intro=g(r,'log','--all','--format=%h','--find-object='+b).split()
        first=intro[-1] if intro else ''
        reach=[ref for ref in tips[rn] if first and g(r,'merge-base','--is-ancestor',first,ref,ok=True)==0]
        at=[x for x in tiptree.get(b,()) if x[0]==rn]
        livep=[x for x in at if '/_history/' not in x[2] and 'archive_superseded/' not in x[2]]
        status='LIVE' if livep else ('SUPERSEDED (tip only under _history/ or archive_superseded/)' if at else 'HISTORY-ONLY (at no tip)')
        rows.append((label,b,rn,first,len(reach),len(tips[rn]),status,'; '.join(sorted(f'{x[1]}:{x[2]}' for x in livep))[:240]))
with open('/home/user/Mor/Kiki/out/currency.tsv','w') as f:
    f.write('label\tblob\trepo\tintroducing_commit\ttips_reaching_it\ttips_total\tstatus\tlive_paths\n')
    for x in rows: f.write('\t'.join(map(str,x))+'\n')
for x in rows: print(f'{x[6][:12]:12s} {x[2]:5s} {x[1][:10]} intro {x[3]:9s} reached by {x[4]:2d}/{x[5]} tips  {x[0]}')
# ordered pairs: older commit must be ancestor of newer commit
print('\nancestry of version pairs (older -> newer):')
for a,b_,rn in [('6056abd4ac40fa7f880bde77002fb03212dcd299','15f4039d88a99d054762ab54525e90f3d5341a0a','mor99'),
                ('cd02592feee43740af6483f73dbdfb59e88cf62f','7120c7b946fe6c33d8919f40143d829537bc0b4a','mor99'),
                ('e6a577b5a36d38d33d81f7e1901f8392fa91a516','b26b2f6462125d063f57fee10bb66f5d75aa0087','mor99')]:
    r=REPOS[rn]; ca=g(r,'log','--all','--format=%h','--find-object='+a).split()[-1]; cb=g(r,'log','--all','--format=%h','--find-object='+b_).split()[-1]
    print(f'  {a[:10]}@{ca} ancestor of {b_[:10]}@{cb}: {g(r,"merge-base","--is-ancestor",ca,cb,ok=True)==0}')
