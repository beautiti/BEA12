import csv,sys,subprocess,collections,os,re
SP="/tmp/claude-0/-home-user-Mor/a085b5df-6779-5380-b5f9-1c9f6570746c/scratchpad"
man=list(csv.DictReader(open(SP+"/inv/manifest_A2.tsv"),delimiter='\t'))
MY=['focused-ramanujan-rznyro','github-documentation-system-pm8w4q','fervent-knuth-gd0wpk','blissful-gauss-a9wsla']
cache={}
def cdate(i):
    if i in cache: return cache[i]
    x=man[i]; z=x['in_zip']; p=z if z else x['path'].split('!')[0]
    br=[b for b in MY if 'claude/'+b in x['all_branches']]
    d=''
    for b in br:
        r=subprocess.run(['git','-C','/home/user/Mor','log','-1','--format=%cs','origin/claude/'+b,'--',p],capture_output=True,text=True).stdout.strip()
        if r: d=r;break
    cache[i]=d; return d
def brs(i):
    return ';'.join(b.split(':',1)[1] for b in man[i]['all_branches'].split(';'))
rows=[l.rstrip('\n').split('\t') for l in open(SP+"/work_A2/c.tsv") if l.strip()]
mv={int(a):b for a,b in (l.split() for l in open(SP+"/work_A2/moved.tsv") if l.strip())}
other=[];allper=collections.Counter()
out=open(SP+"/out/A2_claims.tsv","w")
out.write("id\tdomain\tcategory\tfilter\tobject\tvalue_or_formula\tsource_tag\tfile_path\tline\tbranches\trepo\tcommit_date\tstatus\tscope\n")
n=collections.Counter(); per=collections.Counter()
k=0
for rn,r in enumerate(rows,1):
    i=int(r[0]); x=man[i]; allper[i]+=1
    if rn in mv:
        other.append((mv[rn],r,i)); continue
    k+=1
    fp=x['path'] if '!' in x['path'] or not x['in_zip'] else x['in_zip']+'!'+x['path']
    out.write('\t'.join([f"A2-{k:03d}",r[1],r[2],r[3],r[4],r[5],r[6],fp,r[7],brs(i),'Mor',cdate(i),r[8],r[9]])+'\n')
    n[r[1]]+=1; per[i]+=1
st={}
for l in open(SP+"/work_A2/s.tsv"):
    if l.strip():
        a,b=l.rstrip('\n').split('\t',1); st[int(a)]=b
f=open(SP+"/out/A2_files.tsv","w"); f.write("sha256\tpath\tstatus\tn_claims\n")
miss=[]
for i,x in enumerate(man):
    s=st.get(i)
    if not per[i] and allper[i] and s is None: s='אובייקט אחר — הטענות שבו על Δ (x בלבד) או על אוכלוסייה אחרת; ראו other_objects בדו"ח'
    if per[i] and (s is None or not s.startswith('נקרא-עומק ותרם')): s='נקרא-עומק ותרם טענות'+('' if s is None else ' — '+s)
    if s is None: s='MISSING'; miss.append(i)
    f.write(f"{x['sha256']}\t{x['path']}\t{s}\t{per[i]}\n")
print(dict(n), len(rows), 'missing status', miss)

import json
json.dump([(t,r,i,man[i]['path']) for t,r,i in other],open(SP+"/work_A2/other.json","w"),ensure_ascii=False)
print('other',len(other))
