import subprocess,sys,io,zlib,zipfile,tarfile,gzip,re
HDR=re.compile(rb'^p\s+cnf\s+(\d+)\s+(\d+)',re.M)
def gunz(b):
    d=zlib.decompressobj(16+zlib.MAX_WBITS); out=b''
    try: out=d.decompress(b)
    except Exception as e: return out,'trunc:'+str(e)[:40]
    return out,('ok' if d.eof else 'trunc')
def walk(name,b,depth,emit):
    if depth>6: return
    if b[:2]==b'\x1f\x8b':
        u,st=gunz(b)
        if u[:262][257:262]==b'ustar':
            try:
                t=tarfile.open(fileobj=io.BytesIO(u))
                for m in t.getmembers():
                    if m.isfile(): walk(name+'!'+m.name,t.extractfile(m).read(),depth+1,emit)
            except Exception: pass
        else: walk(name+'!gz['+st+']',u,depth+1,emit)
        return
    if b[:4]==b'PK\x03\x04':
        try:
            z=zipfile.ZipFile(io.BytesIO(b))
            for n in z.namelist():
                try: walk(name+'!'+n,z.read(n),depth+1,emit)
                except Exception as e: emit(name+'!'+n,'zipreaderr',0,0,0)
        except Exception: pass
        return
    m=HDR.search(b[:4096])
    if m: emit(name,'cnf',int(m.group(1)),int(m.group(2)),len(b))
    elif name.lower().endswith('.drat') or '.drat' in name.lower(): emit(name,'drat',0,0,len(b))
repo=sys.argv[1]
objs=subprocess.run(['git','-C',repo,'cat-file','--batch-all-objects','--batch-check=%(objectname) %(objecttype)'],capture_output=True,text=True).stdout.split('\n')
bl=[l.split()[0] for l in objs if l.endswith(' blob')]
p=subprocess.Popen(['git','-C',repo,'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
def emit(n,k,v,c,sz): print(f"{repo.split('/')[-1]}\t{n}\t{k}\t{v}\t{c}\t{sz}",flush=True)
for h in bl:
    p.stdin.write((h+'\n').encode()); p.stdin.flush()
    hd=p.stdout.readline().split(); sz=int(hd[2]); b=p.stdout.read(sz); p.stdout.read(1)
    if b[:2]==b'\x1f\x8b' or b[:4]==b'PK\x03\x04': walk(h,b,0,emit)
