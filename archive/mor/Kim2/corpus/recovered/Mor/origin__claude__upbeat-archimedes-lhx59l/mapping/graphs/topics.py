#!/usr/bin/env python3
"""Per registry topic: does code exist, does output exist, is the output linked to the code
(code text names the output file's basename, or the output names the code's basename), is the output non-empty.
Reads only file contents at resolved refs (registry_resolved.tsv)."""
import csv,subprocess,os,collections,re
def g(d,*a): return subprocess.run(['git','-C',d,*a],capture_output=True,text=True)
repo={'Mor':'/home/user/Mor','Mor99':'/home/user/mor99'}
R=list(csv.DictReader(open('registry_resolved.tsv'),delimiter='\t'))
txt={}
for r in R: txt[id(r)]=g(repo[r['repo']],'show',f"{r['resolved_ref']}:{r['path']}").stdout
T=collections.OrderedDict()
for r in R: T.setdefault((r['section'],r['topic']),[]).append(r)
out=[]
for (s,t),rs in T.items():
    code=[r for r in rs if r['kind']=='code']; o=[r for r in rs if r['kind']!='code']
    def stem(p): return re.sub(r'\.(py|sh|txt|json|out|md|log)$','',os.path.basename(p))
    link=[]
    for c in code:
        for x in o:
            if c['repo']==x['repo'] and (os.path.basename(x['path']) in txt[id(c)] or stem(x['path']) in txt[id(c)] or os.path.basename(c['path']) in txt[id(x)] or stem(c['path'])==re.sub(r'(_output|_out|^out_)','',stem(x['path'])) or re.sub(r'^\d+_','',stem(c['path'])) in stem(x['path'])):
                link.append(f"{os.path.basename(c['path'])}→{os.path.basename(x['path'])}")
    md=[x for x in o if x['path'].endswith('.md')]
    nonempty=[x for x in o if len(txt[id(x)].strip())>0]
    out.append([s,t,len(code),len(o),len(md),len(nonempty),len(link),' ; '.join(sorted(set(link)))[:300],' ; '.join(f"{r['repo']}:{r['path']}" for r in rs)])
with open('topics_status.tsv','w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n'); w.writerow(['section','topic','n_code','n_out','n_out_md','n_out_nonempty','n_links','links','files']); w.writerows(out)
for x in out: print(x[0][:12],'|',x[1][:60],'| code',x[2],'out',x[3],'(md',x[4],') linked',x[6])
