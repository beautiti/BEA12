"""For every run-line quote found in the 36 disputed files, find every blob (and archive member) in both repos
that contains it verbatim. Output: core \t repo \t object \t member \t sha256."""
import subprocess,sys,io,zlib,zipfile,tarfile,re,hashlib,os
S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','out')
cores=[l.rstrip('\n') for l in open(S+'/run_cores.txt',encoding='utf-8') if l.strip()]
RX=re.compile('|'.join(re.escape(c) for c in sorted(cores,key=len,reverse=True)).encode())
out=open(S+'/orphan_hits.tsv','w')
def scan(repo,h,mem,b):
    found=set(m.group(0) for m in RX.finditer(b))
    if found:
        sh=hashlib.sha256(b).hexdigest()
        for f in found: out.write(f"{f.decode('utf-8','replace')}\t{repo}\t{h}\t{mem}\t{sh}\n")
def walk(repo,h,mem,b,d):
    if d>6: return
    if b[:2]==b'\x1f\x8b':
        dz=zlib.decompressobj(16+zlib.MAX_WBITS)
        try: u=dz.decompress(b)
        except Exception: return
        if u[257:262]==b'ustar':
            try:
                t=tarfile.open(fileobj=io.BytesIO(u))
                for m in t.getmembers():
                    if m.isfile(): walk(repo,h,mem+'!'+m.name,t.extractfile(m).read(),d+1)
            except Exception: pass
        else: walk(repo,h,mem+'!gz',u,d+1)
        return
    if b[:4]==b'PK\x03\x04':
        try:
            z=zipfile.ZipFile(io.BytesIO(b))
            for n in z.namelist():
                try: walk(repo,h,mem+'!'+n,z.read(n),d+1)
                except Exception: pass
        except Exception: pass
        return
    scan(repo,h,mem,b)
for repo,path in (('Mor','/home/user/Mor'),('Mor99','/home/user/mor99')):
    objs=subprocess.run(['git','-C',path,'cat-file','--batch-all-objects','--batch-check=%(objectname) %(objecttype)'],capture_output=True,text=True).stdout.split('\n')
    bl=[l.split()[0] for l in objs if l.endswith(' blob')]
    p=subprocess.Popen(['git','-C',path,'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
    for h in bl:
        p.stdin.write((h+'\n').encode()); p.stdin.flush()
        hd=p.stdout.readline().split(); sz=int(hd[2]); b=p.stdout.read(sz); p.stdout.read(1)
        walk(repo,h,'',b,0)
out.close(); print('done')
