"""Open every distinct .zip / .gz blob (all history, both repos) IN MEMORY (nothing written to disk, nothing executed).
For each member compute its git blob id (sha1 of 'blob <len>\\0'+bytes) and test whether that exact content already
exists as a blob anywhere in either repo's history. Members that do not = content that exists ONLY inside archives.
Nested zips/tars are opened one level deeper. Outputs: Kiki/out/archive_members.tsv, Kiki/out/archives.out"""
import subprocess, zipfile, gzip, tarfile, io, hashlib, collections, csv, os
REPOS={'Mor':'/home/user/Mor','mor99':'/home/user/mor99'}
OUT='/home/user/Mor/Kiki/out'
inv=list(csv.DictReader(open(f'{OUT}/inventory_blobs.tsv',encoding='utf-8'),delimiter='\t'))
known={r['blob'] for r in inv}
arch=[r for r in inv if r['ext'] in ('.zip','.gz')]
def gitblob(b): return hashlib.sha1(b'blob %d\0'%len(b)+b).hexdigest()
def cat(sha):
    for r in REPOS.values():
        p=subprocess.run(['git','-C',r,'cat-file','blob',sha],capture_output=True)
        if p.returncode==0: return p.stdout
rows=[]; per=collections.OrderedDict()
def walk(container,name,data,depth):
    mem=[]
    try:
        if name.lower().endswith('.zip') or data[:4]==b'PK\x03\x04':
            z=zipfile.ZipFile(io.BytesIO(data))
            for i in z.infolist():
                if i.is_dir(): continue
                mem.append((i.filename,z.read(i)))
        elif name.lower().endswith(('.tar.gz','.tgz')):
            t=tarfile.open(fileobj=io.BytesIO(data),mode='r:gz')
            for m in t.getmembers():
                if m.isfile(): mem.append((m.name,t.extractfile(m).read()))
        elif name.lower().endswith('.gz'):
            mem.append((name[:-3].rsplit('/',1)[-1],gzip.decompress(data)))
    except Exception as e:
        rows.append((container,name,'ERROR:'+type(e).__name__,0,'',depth)); return
    for fn,b in mem:
        g=gitblob(b); rows.append((container,fn,g,len(b),int(g in known),depth))
        if depth<1 and fn.lower().endswith(('.zip','.tar.gz','.tgz')):
            walk(container,fn,b,depth+1)
for r in arch:
    data=cat(r['blob'])
    walk(r['blob'],r['first_path'].split(':',1)[1],data,0)
with open(f'{OUT}/archive_members.tsv','w') as f:
    f.write('archive_blob\tmember\tmember_gitblob\tsize\talready_a_repo_blob\tdepth\n')
    for x in rows: f.write('\t'.join(map(str,x))+'\n')
byarch=collections.defaultdict(list)
for x in rows: byarch[x[0]].append(x)
path={r['blob']:r['first_path'] for r in inv}
print(f'archives opened: {len(arch)} distinct blobs (.zip {sum(r["ext"]==".zip" for r in arch)}, .gz {sum(r["ext"]==".gz" for r in arch)})')
print(f'members (incl. nested): {len(rows)}; errors: {sum(1 for x in rows if str(x[2]).startswith("ERROR"))}')
new=[x for x in rows if x[4]==0 and not str(x[2]).startswith('ERROR')]
newd={x[2] for x in new}
print(f'members whose exact content is NOT a blob anywhere in either repo: {len(new)} ({len(newd)} distinct contents, {sum(x[3] for x in {x[2]:x for x in new}.values()):,} bytes)')
ext=collections.Counter(os.path.splitext(x[1])[1].lower() for x in {x[2]:x for x in new}.values())
print('  by extension:',ext.most_common(15))
gz=[r for r in arch if r['ext']=='.gz']
print(f'\n.gz: {len(gz)} blobs; kinds:',collections.Counter(r['first_path'].rsplit('.',2)[-2] for r in gz).most_common())
print('\nper .zip (members / not-in-repo):')
for r in sorted([r for r in arch if r['ext']=='.zip'],key=lambda r:-int(r['size'])):
    xs=byarch[r['blob']]; n=[x for x in xs if x[4]==0]
    print(f"  {int(r['size']):>9}  {len(xs):5d} / {len(n):5d}  {r['first_path']}")
# a .gz holding one file always yields "new" content (the repo stores the compressed bytes); the real test is zip/tar
zt=[x for x in rows if path[x[0]].endswith('.zip') or '.tar' in path[x[0]]]
print(f'\nzip/tar members: {len(zt)}; NOT present as a blob anywhere in either repo: {sum(1 for x in zt if x[4]==0)}')
for x in zt:
    if x[4]==0: print(f'   {x[3]:>8}  {x[1]}  <- {path[x[0]]}')
print('errors (truncated .gz blobs):')
for x in rows:
    if str(x[2]).startswith('ERROR'): print('  ',x[2],path[x[0]])
