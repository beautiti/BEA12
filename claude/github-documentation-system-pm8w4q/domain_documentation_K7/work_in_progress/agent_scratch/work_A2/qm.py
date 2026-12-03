import re,csv,sys
src=open(sys.argv[1]).read().split("CQ=")[0]; exec(src)
man=list(csv.DictReader(open(sys.argv[2]),delimiter='\t'))
B=['focused-ramanujan-rznyro','github-documentation-system-pm8w4q','fervent-knuth-gd0wpk','blissful-gauss-a9wsla']
CQ={k:re.compile(v,re.I) for k,v in Q.items()}
cnt={k:[0]*4 for k in Q}
seen=set()
for x in man:
    key=(x['sha256'],x['path'])
    if key in seen: continue
    seen.add(key)
    t=open(x['text_sidecar'],errors='replace').read()
    for k,c in CQ.items():
        if c.search(x['path'] if k.endswith('file') else t):
            for j,b in enumerate(B):
                if 'claude/'+b in x['all_branches']: cnt[k][j]+=1
cat={'metric':'מדד','compute':'חישוב','check':'בדיקה'}; ang={'term':'(א) מונח','symbol':'(ב) סימון','role':'(ג) תפקיד','file':'(ד) שם קובץ'}
print("| תחום | קטגוריה | זווית | focused-ramanujan | github-documentation | fervent-knuth | blissful-gauss |")
print("|---|---|---|---|---|---|---|")
for k,v in cnt.items():
    d,c,a=k.split('|'); print(f"| {d} | {cat[c]} | {ang[a]} | "+" | ".join(map(str,v))+" |")
