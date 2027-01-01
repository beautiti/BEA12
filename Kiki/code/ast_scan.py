"""AST pass over every distinct .py blob (all history, both repos) -- what functions run on what data.
Nothing is executed. Source is read with `git cat-file`, parsed with ast (python3, stdlib).
Per script: parse status, imports, solver API use, data inputs (string literals passed to read calls or
ending in a data suffix), outputs written, local modules imported (inherited inputs resolved by same-dir path),
K-meaning regex hits (user's three regexes), and data class of the inputs:
  RAW      = the raw record file (jspreadsheet.xlsx / any .xlsx)
  RAWDER   = tables derived 1:1 from raw records (stage2_colex_formal.csv, records.csv, s11.json, segments.csv,
             input_from_raw_S.csv, *records*.csv, unified_table.csv)
  META     = files about the repository itself (tsv/json/md ledgers, registries, inventories, claims, reports)
  SOLVER   = .cnf/.drat artefacts
Outputs: Kiki/out/ast_scripts.tsv, Kiki/out/ast_summary.out"""
import ast, subprocess, collections, re, os, sys, csv
REPOS={'Mor':'/home/user/Mor','mor99':'/home/user/mor99'}
OUT='/home/user/Mor/Kiki/out'
K_RX={
 'K=machine_states': re.compile(r'(?:clauses?\s*=|vars\s*=|UNSAT|\bSAT\b|cnf|solver|symbols\s*=|planted|reset\s*=\s*(?:q0|free))'),
 'K=fiber_radius':   re.compile(r'(?:N_A|segment|Abc|z\s*=\s*K|C\s*<=|C\s*\\in|\bz_?mod)'),
 'K=automaton_base': re.compile(r'(?:k.?kernel|base\s*\d|digits|Thue|Morse|Cobham|Zeckendorf)'),
}
READ_FUNCS={'open','read_csv','read_excel','read_json','read_table','load','loads','loadtxt','genfromtxt','load_workbook',
            'Path','read_text','read_bytes','ExcelFile','read_parquet','read_pickle','fromfile','glob','ZipFile','DictReader','reader'}
WRITE_FUNCS={'to_csv','to_excel','to_json','savefig','write_text','dump','save','savetxt','writer','DictWriter'}
SOLVER_NAMES=re.compile(r'^(Cadical\d*|Glucose\d*|Minisat\d*|Lingeling|MapleChrono|Solver|CardEnc|PBEnc|IDPool|pycosat|z3|Optimize|LpProblem|nx)$')
DATA_SUF=('.csv','.xlsx','.xls','.json','.tsv','.txt','.npy','.npz','.pkl','.parquet','.out','.cnf','.drat','.gz','.zip','.md','.log')
def dclass(s):
    b=s.lower().rsplit('/',1)[-1]
    if b.endswith(('.xlsx','.xls')): return 'RAW'
    if b.endswith(('.cnf','.drat','.cnf.gz','.drat.gz')): return 'SOLVER'
    if b in ('stage2_colex_formal.csv','records.csv','s11.json','segments.csv','input_from_raw_s.csv','unified_table.csv','01_states.csv','control_records.csv') or 'records' in b and b.endswith('.csv'):
        return 'RAWDER'
    return 'META'
def git(r,*a,inp=None): return subprocess.run(['git','-C',r,*a],input=inp,capture_output=True,check=True).stdout
# scan_v2_objects.tsv keys its rows by sha256[:12] of content; we join on path (Mor repo) instead
# collect .py blobs with their paths
pypaths=collections.defaultdict(set); path2sha={}
for rn,r in REPOS.items():
    for l in git(r,'rev-list','--all','--objects').decode('utf-8','replace').splitlines():
        if ' ' not in l: continue
        s,p=l.split(' ',1)
        if p.endswith('.py'): pypaths[s].add((rn,p)); path2sha[(rn,p)]=s
scan_v2={}
try:
    for row in csv.DictReader(open('/home/user/Mor/kim2_code/scan_v2_objects.tsv',encoding='utf-8'),delimiter='\t'):
        if row['ext']=='.py': scan_v2[row['path']]=row['question']
except FileNotFoundError: pass
def src_of(sha):
    for rn,r in REPOS.items():
        try: return git(r,'cat-file','-p',sha).decode('utf-8','replace')
        except subprocess.CalledProcessError: continue
    return None
def fname(f):
    if isinstance(f,ast.Name): return f.id
    if isinstance(f,ast.Attribute): return f.attr
    return ''
def strs(node):
    out=[]
    for n in ast.walk(node):
        if isinstance(n,ast.Constant) and isinstance(n.value,str) and len(n.value)<300: out.append(n.value)
    return out
res={}
for sha,paths in pypaths.items():
    src=src_of(sha); rec=dict(sha=sha,paths=paths,parse='ok',imports=set(),local=set(),solver=set(),inputs=set(),outputs=set(),
                             funcs=0,calls=collections.Counter(),k=set(),lines=0)
    if src is None: rec['parse']='unreadable'; res[sha]=rec; continue
    rec['lines']=src.count('\n')+1
    for kname,rx in K_RX.items():
        if rx.search(src): rec['k'].add(kname)
    try: tree=ast.parse(src)
    except SyntaxError as e: rec['parse']=f'SyntaxError:{e.lineno}'; res[sha]=rec; continue
    for n in ast.walk(tree):
        if isinstance(n,(ast.Import,ast.ImportFrom)):
            mods=[a.name for a in n.names] if isinstance(n,ast.Import) else [n.module or '']
            for m in mods:
                top=(m or '').split('.')[0]; rec['imports'].add(top)
                if isinstance(n,ast.ImportFrom) and n.module and top in ('pysat','z3','pycosat','pulp','networkx','sympy'): rec['solver'].add(top)
        elif isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)): rec['funcs']+=1
        elif isinstance(n,ast.Call):
            fn=fname(n.func); rec['calls'][fn]+=1
            if SOLVER_NAMES.match(fn or ''): rec['solver'].add(fn)
            args=list(n.args)+[k.value for k in n.keywords]
            lits=[s for a in args for s in strs(a)]
            if fn in READ_FUNCS:
                mode=[s for s in lits if s in ('w','wb','a','w+')]
                for s in lits:
                    if s.lower().endswith(DATA_SUF): (rec['outputs'] if mode else rec['inputs']).add(s)
            elif fn in WRITE_FUNCS:
                for s in lits:
                    if s.lower().endswith(DATA_SUF): rec['outputs'].add(s)
    for s in strs(tree):
        if s.lower().endswith(('.xlsx','.csv','.json','.tsv')) and '/' not in s[:0] and ' ' not in s and s not in rec['outputs']:
            rec['inputs'].add(s)
    std=set(sys.stdlib_module_names)|{'numpy','pandas','scipy','openpyxl','matplotlib','pysat','sympy','networkx','pulp','z3','pycosat','ortools','sklearn','hdate','convertdate','pyluach','tqdm','yaml','requests'}
    rec['local']={m for m in rec['imports'] if m and m not in std}
    res[sha]=rec
# inherit inputs through local modules (same directory, same repo)
def inherited(rec,depth=0):
    acc=set(rec['inputs'])
    if depth>3: return acc
    for rn,p in rec['paths']:
        d=p.rsplit('/',1)[0] if '/' in p else ''
        for m in rec['local']:
            q=(rn,(d+'/' if d else '')+m+'.py')
            if q in path2sha and path2sha[q] in res and path2sha[q]!=rec['sha']:
                acc|=inherited(res[path2sha[q]],depth+1)
    return acc
for rec in res.values():
    rec['all_inputs']=inherited(rec)
    rec['classes']={dclass(s) for s in rec['all_inputs']}
with open(f'{OUT}/ast_scripts.tsv','w') as f:
    f.write('blob\tparse\tlines\tfuncs\tsolver_api\tinput_classes\tinputs\toutputs\tlocal_modules\tK_meanings\tscan_v2_question\tpath\n')
    for sha,r in sorted(res.items(),key=lambda x:sorted(x[1]['paths'])[0]):
        p=sorted(r['paths'])[0]
        f.write('\t'.join([sha,r['parse'],str(r['lines']),str(r['funcs']),','.join(sorted(r['solver'])),','.join(sorted(r.get('classes',()))),
          '|'.join(sorted(r.get('all_inputs',())))[:400],'|'.join(sorted(r['outputs']))[:300],','.join(sorted(r['local'])),
          ','.join(sorted(r['k'])),next((scan_v2[p] for rn,p in r['paths'] if rn=='Mor' and p in scan_v2),''),f'{p[0]}:{p[1]}'])+'\n')
# summary
def summ(sel,title):
    R=[res[s] for s in sel]
    print(f'\n=== {title}: {len(R)} distinct .py blobs')
    print('  parse ok:',sum(r['parse']=='ok' for r in R),' syntax errors:',sum(r['parse'].startswith('Syntax') for r in R))
    cls=collections.Counter(tuple(sorted(r.get('classes',()))) or ('NONE',) for r in R)
    print('  input-class combination (what data the code reads):')
    for k,v in cls.most_common(): print(f'    {v:5d}  {"+".join(k)}')
    touch_raw=[r for r in R if r.get('classes',set())&{'RAW','RAWDER'}]
    print(f'  scripts that read raw or raw-derived records: {len(touch_raw)}')
    print(f'  scripts that read ONLY repository meta (claims/ledgers/registries), never records: {sum(1 for r in R if r.get("classes")=={"META"})}')
    print(f'  scripts with no resolvable data literal: {sum(1 for r in R if not r.get("classes"))}')
    sv=[r for r in R if r['solver']]
    print(f'  scripts calling a SAT/PB/graph/CAS API: {len(sv)}  ({collections.Counter(x for r in sv for x in r["solver"]).most_common(8)})')
    print(f'    of which read records (RAW/RAWDER): {sum(1 for r in sv if r.get("classes",set())&{"RAW","RAWDER"})}')
    for kname in K_RX:
        ks=[r for r in R if kname in r['k']]
        print(f'  {kname:18s} {len(ks):5d} scripts; reading records {sum(1 for r in ks if r.get("classes",set())&{"RAW","RAWDER"})}; meta-only {sum(1 for r in ks if r.get("classes")=={"META"})}')
    kc=collections.Counter(len(r['k']) for r in R)
    print('  number of K-meanings co-occurring in one script:',dict(sorted(kc.items())))
summ(list(res),'ALL .py blobs, all history, both repos')
def v2q(s): return next((scan_v2[p] for rn,p in res[s]['paths'] if rn=='Mor' and p in scan_v2),None)
v2=[s for s in res if v2q(s)]
summ(v2,'the 1,086 .py of scan_v2_objects (026b65c)')
for q in ('Q1','Q2','Q3'):
    summ([s for s in v2 if q in v2q(s)],f'scan_v2 .py touching {q}')
