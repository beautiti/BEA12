import sys,csv,collections
csv.field_size_limit(10**8)
hits=sys.argv[1]; topics=sys.argv[2].split(',') if len(sys.argv)>2 else None
by=collections.defaultdict(lambda:collections.defaultdict(list))
with open(hits,newline='') as f:
    r=csv.reader(f,delimiter='\t')
    hdr=next(r)
    for row in r:
        t,repo,blob,path,member,line,text=row[:7]
        if topics and t not in topics: continue
        by[t][(repo,path,member)].append((line,text))
for t in sorted(by):
    d=by[t]
    print('=====',t,'files',len(d))
    for k,v in sorted(d.items(),key=lambda kv:-len(kv[1]))[:int(sys.argv[3]) if len(sys.argv)>3 else 25]:
        print(len(v),k[0],k[1],k[2]); 
        for ln,tx in v[:2]: print('    ',ln,tx[:200])
