import sys, subprocess, os, gzip, zipfile, io, re, tempfile
repo, objs, types, outdir = sys.argv[1:5]
os.makedirs(outdir, exist_ok=True)
blobs = {}
for l in open(types):
    s,t,z = l.split()
    if t=='blob': blobs[s]=int(z)
paths = {}
for l in open(objs):
    p = l.rstrip('\n').split(' ',1)
    if len(p)==2 and p[0] in blobs: paths.setdefault(p[0], set()).add(p[1])
CAP = 8_000_000
stats = {}
def strip_xml(b):
    return re.sub(rb'<[^>]+>', b' ', b)
def handle(name, data, depth=0):
    ext = name.lower().rsplit('.',1)[-1] if '.' in name else ''
    try:
        if ext=='gz' and depth<3:
            d = gzip.GzipFile(fileobj=io.BytesIO(data)).read(CAP)
            return b'[gz:%s]\n'%name.encode()+handle(name[:-3], d, depth+1)[0], 'gz'
        if ext in ('zip','docx','xlsx','pptx','npz') and depth<3:
            z = zipfile.ZipFile(io.BytesIO(data)); out=[]
            for i in z.infolist():
                if i.file_size>CAP*4: out.append(b'[member too large %s]'%i.filename.encode()); continue
                d = z.read(i.filename)
                if i.filename.endswith('.xml') or i.filename.endswith('.rels'): d = strip_xml(d)
                sub,_ = handle(i.filename, d, depth+1) if not i.filename.endswith('.xml') else (d,None)
                out.append(b'\n[member:%s]\n'%i.filename.encode()+sub)
            return b''.join(out)[:CAP], ext
        if ext=='pdf':
            with tempfile.NamedTemporaryFile(suffix='.pdf') as f:
                f.write(data); f.flush()
                r = subprocess.run(['pdftotext','-layout',f.name,'-'],capture_output=True,timeout=120)
                return r.stdout[:CAP], 'pdf'
        if ext in ('png','pyc','npy','bin','sig') or b'\x00' in data[:4096]:
            return b'', 'binary'
        return data[:CAP], 'text'
    except Exception as e:
        return b'[extract error %r]'%str(e).encode(), 'error'
proc = subprocess.Popen(['git','-C',repo,'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
idx = open(os.path.join(outdir,'_index.tsv'),'w')
for s in blobs:
    proc.stdin.write((s+'\n').encode()); proc.stdin.flush()
    hdr = proc.stdout.readline().split(); n=int(hdr[2]); data=proc.stdout.read(n); proc.stdout.read(1)
    ps = sorted(paths.get(s,{'?'}))
    txt, kind = handle(ps[0].rsplit('/',1)[-1], data)
    stats[kind]=stats.get(kind,0)+1
    if txt: open(os.path.join(outdir,s),'wb').write(txt)
    idx.write('%s\t%s\t%d\t%s\n'%(s,kind,n,'|'.join(ps)))
print(stats)
