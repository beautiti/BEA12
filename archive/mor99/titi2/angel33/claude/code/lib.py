import csv, datetime as dt, hashlib, json, os
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE); OUT=os.path.join(ROOT,'out')
DATA=os.path.join(ROOT,'..','data','stage2_colex_formal.csv')
SEGS=[f'S{i}' for i in range(1,12)]
def load():
    R=[]
    for i,r in enumerate(csv.DictReader(open(DATA))):
        d=dt.date.fromisoformat(r['date'])
        x=tuple(int(r[k]) for k in 'QWERTy'); C=int(r['Abc'])
        N=int(r['N_A']); K=int(r['K'])
        R.append(dict(i=i,id=int(r['id']),date=d,t=d.toordinal(),seg=r['segment'],N=N,K=K,x=x,C=C,
                      z=int(r['z=K*rank+d']),rank=int(r['rank']),typ='I' if N==K else 'II',
                      j=sum(v<C for v in x),wd=d.weekday()))  # Mon=0..Sun=6
    return R
def bysegs(R):
    o={s:[] for s in SEGS}
    for r in R: o[r['seg']].append(r)
    return o
def dump(name,obj):
    p=os.path.join(OUT,name); json.dump(obj,open(p,'w'),ensure_ascii=False,indent=1,default=str)
    return hashlib.sha256(open(p,'rb').read()).hexdigest()
