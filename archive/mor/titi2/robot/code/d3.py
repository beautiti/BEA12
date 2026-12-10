"""D-3 check: nominal/shifted transitions (Def 2.2, column tr) vs record classes (Def 2.6, column cls), all regimes and S11."""
import csv,collections,sys
R=list(csv.DictReader(open(sys.argv[1] if len(sys.argv)>1 else 'records.csv')))
W1={'S1','S2','S3','S4','S5','S6','S7'}
def run(rows,tag):
    c=collections.Counter(); skip=collections.Counter()
    for a,b in zip(rows,rows[1:]):
        if a['seg']!=b['seg']: continue
        h=int(b['t'])-int(a['t']); tr=a['tr']
        c[(tr,a['cls'],b['cls'])]+=1
        if tr=='shifted' and a['cls']=='regular' and b['cls']=='regular':
            lim=7 if a['seg'] in W1 else 4
            skip['skip(h>%s)'%('7' if lim==7 else '4') if h>lim else 'other h=%d'%h]+=1
    nom=sum(v for k,v in c.items() if k[0]=='nominal'); nomRR=c[('nominal','regular','regular')]
    sh=sum(v for k,v in c.items() if k[0]=='shifted'); shNR=sum(v for k,v in c.items() if k[0]=='shifted' and (k[1]!='regular' or k[2]!='regular'))
    print(f'[{tag}] nominal={nom} of which regular->regular={nomRR}; shifted={sh}: touching replaced/added={shNR}, regular->regular={sh-shNR} -> {dict(skip)}')
    print('   shifted->class_{n+1}:',dict(collections.Counter(b['cls'] for a,b in zip(rows,rows[1:]) if a['seg']==b['seg'] and a['tr']=='shifted')))
run(R,'S1-S11'); run([r for r in R if r['seg']=='S11'],'S11')
