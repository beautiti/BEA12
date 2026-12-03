import re,sys,json
L=open(sys.argv[1]).read().split('\n')
sec=None;rows=[];hdr=None
for i,l in enumerate(L[876:],877):
    if l.startswith('### ') or l.startswith('## '): sec=l.strip('# ').split(' ')[0]; hdr=None; continue
    if l.startswith('|') and not re.match(r'^\|[-| ]+\|$',l):
        cells=[c.strip() for c in l.strip('|').split('|')]
        if hdr is None: hdr=cells; continue
        links=re.findall(r'https://github.com/beautiti/([^)\s<\]]+)',l)
        rows.append(dict(line=i,sec=sec,c0=cells[0],c1=cells[1] if len(cells)>1 else '',links=links,hdr=hdr))
json.dump(rows,open('robot/s19.json','w'),ensure_ascii=False,indent=0)
for r in rows: print(r['line'],r['sec'],'|',r['c0'][:70],'|',r['c1'][:90].replace('\n',' '),'|',len(r['links']))
