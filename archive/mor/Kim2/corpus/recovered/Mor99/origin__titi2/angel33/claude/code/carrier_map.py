import sys; sys.path.insert(0,'.')
from derive import *
from hebcal import yomtov
import collections as c
out={}
for s in SEGS:
    v=S[s]; res=c.Counter(); ex=[]
    for a,b in zip(v,v[1:]):
        # map 1: id_{n+1} = id_n + 1 ; map 2: phi_{n+1} = phi_n + h_n mod 7 (identity check)
        res['phi_add_ok']+= (b['phi']==(a['phi']+a['h'])%7)
        if a['tr']!='shifted': continue
        # skipped slots strictly between a and b
        sk=[k for k in range(a['t']+1,b['t']) if dt.date.fromordinal(k).weekday() in slots(s)]
        off = b['wd'] not in slots(s) or a['wd'] not in slots(s)
        yt=[k for k in sk if yomtov(dt.date.fromordinal(k)+dt.timedelta(1))]
        key=('skip_with_YT' if yt else 'skip_no_YT') if sk else ('offslot_only' if off else 'other')
        res[key]+=1
        if key=='skip_no_YT': ex.append((a['id'],str(a['date']),str(b['date'])))
    out[s]=dict(res=dict(res),skip_no_YT_examples=ex[:15])
    print(s,dict(res))
print(dump('carrier_map.json',out))
