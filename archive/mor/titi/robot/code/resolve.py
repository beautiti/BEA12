import json,subprocess,re,urllib.parse
rows=json.load(open('s19.json'))
repos={'Mor':'/home/user/mor','Mor99':'/home/user/mor99'}
def git(repo,*a):
    r=subprocess.run(['git','-C',repos[repo],*a],capture_output=True,text=True);return r
out=[]
for r in rows:
    br=re.search(r'`([^`]+)`',r['c1']); br=br.group(1) if br else None
    for l in r['links']:
        m=re.match(r'(Mor99|Mor)/(blob|tree)/([^/]+)/(.*)',l)
        if not m: out.append(dict(r,link=l,ok='badlink'));continue
        repo,kind,ref,path=m.groups(); path=urllib.parse.unquote(path.split('#')[0]).replace('`','')
        if ref in ('claude',): # branch with slash
            pass
        ok=None;used=None
        cands=[ref]
        if br: cands+=['origin/'+br]
        if '/' not in ref: cands+=['origin/'+ref]
        if repo=='Mor99': cands+=['origin/titi2','origin/Titi','origin/claude/fervent-bell-fnpcy4']
        for c in cands:
            if git(repo,'cat-file','-e',f'{c}:{path}').returncode==0: ok='exists';used=c;break
        if not ok:
            # branch name may contain slash: ref='claude', path starts with rest
            if ref=='claude':
                b,_,p=path.partition('/'); 
                if git(repo,'cat-file','-e',f'origin/claude/{b}:{p}').returncode==0: ok='exists';used='origin/claude/'+b;path=p
        out.append(dict(line=r['line'],sec=r['sec'],topic=r['c0'],branch=br,repo=repo,ref=ref,path=path,used=used,ok=ok or 'missing',url='https://github.com/beautiti/'+l))
json.dump(out,open('links.json','w'),ensure_ascii=False,indent=0)
import collections
print(collections.Counter(o['ok'] for o in out), len(out))
for o in out:
    if o['ok']!='exists': print(o['line'],o.get('repo'),o.get('ref'),o.get('path'))
