"""Parse every distinct .dot blob (all history, both repos) with a small regex DOT reader (no graphviz).
Question tested: is any of them a transition relation of the system (nodes = system states, edges labelled by an
input / time symbol)? Or a dependency graph between definitions/claims/files?
Classification by node ids/labels: DEF = definition/law ids (Def, M1, Z1, SH, AP1, Θ, r@, §...), FCA = concept lattice
(#n |ext|=), STATE = labels that are a 6-tuple of integers or (x,C) states. Writes Kiki/out/dot_graphs.tsv / .out.
Also lists the .svg/.html blobs whose basename matches a .dot basename (renderings)."""
import subprocess, re, csv, collections
REPOS={'Mor':'/home/user/Mor','mor99':'/home/user/mor99'}
OUT='/home/user/Mor/Kiki/out'
inv=list(csv.DictReader(open(f'{OUT}/inventory_blobs.tsv',encoding='utf-8'),delimiter='\t'))
def cat(s):
    for r in REPOS.values():
        p=subprocess.run(['git','-C',r,'cat-file','blob',s],capture_output=True)
        if p.returncode==0: return p.stdout.decode('utf-8','replace')
NODE=re.compile(r'^\s*"?([^"\s\[;]+(?:[^"\[;]*)?)"?\s*\[(.*?)\]\s*;?\s*$',re.S|re.M)
EDGE=re.compile(r'"?([^"\s]+)"?\s*->\s*"?([^"\s\[;]+)"?\s*(\[[^\]]*\])?')
TUPLE=re.compile(r'\(\s*\d+\s*(?:,\s*\d+\s*){5}\)')
rows=[]
for r in [r for r in inv if r['ext']=='.dot']:
    s=cat(r['blob']); edges=EDGE.findall(s)
    nodes=set(re.findall(r'^\s*"?([^"\s\[]+)"?\s*\[label',s,re.M))|{a for a,_,_ in edges}|{b for _,b,_ in edges}
    lab_edges=sum(1 for *_,a in edges if 'label' in (a or ''))
    kind=('STATE' if TUPLE.search(s) else 'FCA' if '|ext|' in s else 'DEF/DEPENDENCY')
    defs=sum(1 for n in nodes if re.match(r'^(Def|M\d|Z\d|SH|AP|A1|Θ|r@|t@|φ|s_n|RAW|REG|T$|C\b|X\b|G\b|E\d|N\d|K\d|B\d|F\d|S\d)',n))
    rows.append((r['blob'],r['first_path'],kind,len(nodes),len(edges),lab_edges,defs,int(r['at_tip'])))
with open(f'{OUT}/dot_graphs.tsv','w') as f:
    f.write('blob\tpath\tkind\tnodes\tedges\tlabelled_edges\tdefinition_like_nodes\tat_tip\n')
    for x in rows: f.write('\t'.join(map(str,x))+'\n')
print('dot blobs:',len(rows),' kinds:',collections.Counter(x[2] for x in rows))
print('max nodes/edges:',max(x[3] for x in rows),max(x[4] for x in rows))
print('graphs containing a 6-tuple state label:',sum(x[2]=='STATE' for x in rows))
base=lambda p:p.rsplit('/',1)[-1].rsplit('.',1)[0].split('_',1)[-1] if '/_history/' in p else p.rsplit('/',1)[-1].rsplit('.',1)[0]
db={base(x[1]) for x in rows}
for e in ('.svg','.html'):
    xs=[r for r in inv if r['ext']==e]
    print(f'{e}: {len(xs)} blobs; basename equal to a .dot basename: {sum(1 for r in xs if base(r["first_path"].split(":",1)[1]) in db)}')
