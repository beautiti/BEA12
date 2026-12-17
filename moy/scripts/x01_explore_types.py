# x01 (exploration, re-saved verbatim logic of an ad-hoc query run before s01): type regimes, leading zeros, non-integers, whitespace
import csv,sys
from collections import Counter,defaultdict
rows=defaultdict(dict)
for r in csv.DictReader(open(sys.argv[1],encoding='utf-8'),delimiter='\t'):
    rows[int(r['row'])][r['col']]=(r['type'],r['style'],r['v'])
prev=None
for i in sorted(rows):
    sig=tuple((c,rows[i][c][0],rows[i][c][1]) for c in 'ABCDEFGHI')
    if sig!=prev: print(i,sig, [rows[i][c][2] for c in 'ABCDEFGHI']); prev=sig
lz=Counter()
for i in rows:
    for c in 'CDEFGHI':
        v=rows[i][c][2]
        if v.startswith('0'): lz[(c,v)]+=1
print('leading zeros',sorted(lz.items()), sum(lz.values()))
nonint=[(i,c,rows[i][c][2]) for i in rows if i>1 for c in 'ACDEFGHI' if not rows[i][c][2].strip().isdigit()]
print('nonint',nonint[:20],len(nonint))
ws=[(i,c,repr(rows[i][c][2])) for i in rows for c in 'ABCDEFGHI' if rows[i][c][2]!=rows[i][c][2].strip()]
print('whitespace',ws[:10],len(ws))
