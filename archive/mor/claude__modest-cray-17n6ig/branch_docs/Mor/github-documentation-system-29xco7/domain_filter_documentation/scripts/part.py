import json,os,collections,csv
SP=os.path.dirname(os.path.abspath(__file__))
r=json.load(open(os.path.join(SP,'s0/strict.json')))
G=[['Mor:claude/brave-brown-zobtpd','Mor:claude/hopeful-darwin-6rj5pd','Mor:claude/R1-blind','Mor:claude/nice-pasteur-w3a30u'],
['Mor:claude/focused-ramanujan-rznyro','Mor:claude/fervent-knuth-gd0wpk','Mor:claude/github-documentation-system-29xco7','Mor:claude/blissful-gauss-a9wsla'],
['Mor:claude/branch2-scientific-protocol-6m3gms','Mor:claude/dazzling-edison-5c0ijv','Mor:claude/upbeat-davinci-lmgylr','Mor:simplx'],
['Mor:claude/epic-gauss-vc5clg','Mor:claude/upbeat-brown-osjnq5','Mor:claude/youthful-lamport-vkt3vv','Mor:claude/determined-hamilton-qg6l05'],
['Mor:claude/festive-brown-05zgwx','Mor:claude/mathematical-spaces-dynamics-22ca8g','Mor:claude/merge-combinatorial-topological-identities-9u7csw','Mor:claude/admiring-babbage-6frgmj'],
['Mor:claude/simplex-merge-identity-iilny6','Mor99:claude/fervent-bell-fnpcy4','Mor:claude/stoic-cannon-9xo0uh']]
order=[b for g in G for b in g]
inv=list(csv.DictReader(open(os.path.join(SP,'s0/inventory.csv'))))
allpaths=collections.defaultdict(list)
for x in inv: allpaths[x['sha256']].append(x['repo']+':'+x['branch']+':'+x['path'])
assign=collections.defaultdict(list)
for h,x in r.items():
    if not any(x['hits'].values()): continue
    gi=min(order.index(b) for b in x['branches'])//4 if False else None
    first=min(x['branches'],key=order.index)
    gi=[i for i,g in enumerate(G) if first in g][0]
    assign[gi].append(h)
os.makedirs(os.path.join(SP,'agents'),exist_ok=True)
for gi,hs in sorted(assign.items()):
    hs.sort(key=lambda h:-(sum(r[h]['hits'].values())))
    with open(os.path.join(SP,'agents',f'G{gi+1}_manifest.tsv'),'w') as f:
        f.write('sha256\ttext_file\text\tsize\tDDS_hits\tPOLY_hits\tCOMB_hits\tS11_obj_tokens\tK31_K36_N49_tokens\tn_branches\texclusive\tlocations(repo:branch:path; first 6)\n')
        for h in hs:
            x=r[h]; locs=allpaths[h]
            f.write('\t'.join(map(str,[h,os.path.join(SP,'text',h+'.txt'),x['ext'],x['size'],x['hits']['DDS'],x['hits']['POLY'],x['hits']['COMB'],x['obj_in'],x['obj_out'],len(x['branches']),'Y' if len(x['branches'])==1 else 'N',' | '.join(locs[:6])+(f' |...(+{len(locs)-6})' if len(locs)>6 else '')]))+'\n')
    print('G',gi+1,len(hs),'files',sum(r[h]['size'] for h in hs)//1024,'KB','exclusive',sum(1 for h in hs if len(r[h]['branches'])==1))
