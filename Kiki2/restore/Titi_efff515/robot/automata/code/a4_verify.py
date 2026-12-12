"""Independent check of a clique of S11 transition indices t (record t -> t+1): for every pair, walk forward in
both blocks with identical inputs v0=(weekday_t, h_{t+1}) until outputs C differ (pair OK) or inputs differ / a block ends (FAIL).
args: 06_records_full.csv clique.json"""
import csv,sys,json,datetime as dt
R=list(csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))); Q=json.load(open(sys.argv[2]))
D=[dt.date.fromisoformat(r['date']) for r in R]
h=[None]+[(D[i]-D[i-1]).days for i in range(1,1749)]
inblock=lambda t: t+1<1749 and h[t+1]<7          # step t is an in-block step
inp=lambda t:(D[t].weekday(),h[t+1]); out=lambda t:R[t+1]['C']
bad=0; depth=[]
for a in range(len(Q)):
    for b in range(a+1,len(Q)):
        s,u=Q[a],Q[b]; d=0
        while True:
            if not(inblock(s+d) and inblock(u+d)) or inp(s+d)!=inp(u+d): bad+=1; break
            if out(s+d)!=out(u+d): depth.append(d); break
            d+=1
print('clique size',len(Q),'pairs',len(Q)*(len(Q)-1)//2,'failed',bad,'| separating depth: max',max(depth),'mean',round(sum(depth)/len(depth),2))
