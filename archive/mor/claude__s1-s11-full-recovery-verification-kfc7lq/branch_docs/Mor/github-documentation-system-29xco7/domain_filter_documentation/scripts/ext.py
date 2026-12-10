import csv,os,subprocess,io,zipfile,gzip,pickle
SP=os.path.dirname(os.path.abspath(__file__))
r=list(csv.DictReader(open(os.path.join(SP,'s0/inventory.csv'))))
u={}
for x in r: u.setdefault(x['sha256'],x)
status={}
for h,x in u.items():
    src=os.path.join(SP,'store',h); out=os.path.join(SP,'text',h+'.txt'); e=x['ext']
    try:
        if e=='.pdf':
            subprocess.run(['pdftotext','-layout',src,out],timeout=120); status[h]='pdf-text'
        elif e=='.xlsx':
            import openpyxl
            wb=openpyxl.load_workbook(src,read_only=True,data_only=True)
            with open(out,'w') as f:
                for ws in wb.worksheets:
                    f.write(f'### sheet {ws.title}\n')
                    for row in ws.iter_rows(values_only=True): f.write('\t'.join('' if c is None else str(c) for c in row)+'\n')
            status[h]='xlsx-cells'
        elif e=='.npz':
            import numpy as np
            z=np.load(src,allow_pickle=False)
            with open(out,'w') as f:
                for k in z.files:
                    a=z[k]; f.write(f'{k} shape={a.shape} dtype={a.dtype}\n')
                    if a.size<=2000: f.write(repr(a.tolist())+'\n')
                    else: f.write('head='+repr(a.ravel()[:200].tolist())+f' min={a.min()} max={a.max()} sum={a.sum()}\n')
            status[h]='npz-arrays'
        elif e in ('.png',):
            status[h]='image'; open(out,'w').write('')
        elif e=='.zip':
            status[h]='container'; open(out,'w').write('\n'.join(zipfile.ZipFile(src).namelist()))
        elif e in('.bin','.pyc','.pkl'):
            d=open(src,'rb').read()
            if e=='.pkl':
                try: open(out,'w').write(repr(pickle.loads(d))[:200000]); status[h]='pkl'; continue
                except Exception: pass
            s=subprocess.run(['strings','-n','4',src],capture_output=True,text=True).stdout
            open(out,'w').write(f'BINARY size={len(d)}\n'+s[:200000]); status[h]='binary-strings'
        elif e=='.gz':
            open(out,'wb').write(gzip.open(src).read()); status[h]='gz-text'
        else:
            d=open(src,'rb').read()
            open(out,'wb').write(d); status[h]='text'
    except Exception as ex:
        status[h]='ERR '+str(ex)[:80]; open(out,'w').write('')
import collections; print(collections.Counter(v.split()[0] for v in status.values()))
with open(os.path.join(SP,'s0/extract_status.csv'),'w') as f:
    w=csv.writer(f); w.writerow(['sha256','ext','status'])
    for h,s in status.items(): w.writerow([h,u[h]['ext'],s])
