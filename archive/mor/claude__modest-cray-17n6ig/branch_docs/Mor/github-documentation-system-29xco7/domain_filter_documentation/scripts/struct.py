import json,sys
def walk(o,p,d):
    if d>4: return
    if isinstance(o,dict):
        for k,v in list(o.items())[:40]:
            t=type(v).__name__
            s=''
            if isinstance(v,(str,int,float,bool)) or v is None: s=repr(v)[:150]
            elif isinstance(v,(list,dict)): s=f'len={len(v)}'
            print('  '*d+f'{k}: {t} {s}')
            if isinstance(v,(dict,list)): walk(v,p+[k],d+1)
        if len(o)>40: print('  '*d+f'... {len(o)} keys')
    elif isinstance(o,list) and o:
        print('  '*d+f'[0] of {len(o)}:')
        walk(o[0],p,d+1) if isinstance(o[0],(dict,list)) else print('  '*d+repr(o[0])[:150])
o=json.load(open(sys.argv[1]))
walk(o,[],0)
