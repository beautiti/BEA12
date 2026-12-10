import subprocess, hashlib, zipfile, io, json, sys, os, csv
SP=os.path.dirname(os.path.abspath(__file__))
repos={'Mor':'/home/user/Mor','Mor99':'/home/user/mor99'}
rows=[]; content={}  # sha -> bytes saved to store
store=os.path.join(SP,'store'); os.makedirs(store,exist_ok=True)
def save(data):
    h=hashlib.sha256(data).hexdigest()
    p=os.path.join(store,h)
    if not os.path.exists(p): open(p,'wb').write(data)
    return h
def walkzip(data,repo,br,outer,depth=1):
    try: z=zipfile.ZipFile(io.BytesIO(data))
    except Exception as e: return
    for i in z.infolist():
        if i.is_dir(): continue
        try: d=z.read(i)
        except Exception: continue
        h=save(d)
        rows.append([repo,br,outer+'!'+i.filename,depth,os.path.splitext(i.filename)[1].lower(),len(d),h])
        if i.filename.lower().endswith('.zip'): walkzip(d,repo,br,outer+'!'+i.filename,depth+1)
for repo,path in repos.items():
    brs=[b.strip() for b in subprocess.run(['git','-C',path,'branch','-r'],capture_output=True,text=True).stdout.splitlines() if '->' not in b]
    for b in brs:
        br=b.replace('origin/','')
        lst=subprocess.run(['git','-C',path,'ls-tree','-r','-z',b],capture_output=True).stdout.split(b'\0')
        for ent in lst:
            if not ent: continue
            meta,name=ent.split(b'\t',1); name=name.decode()
            sha=meta.split()[2].decode()
            d=subprocess.run(['git','-C',path,'cat-file','blob',sha],capture_output=True).stdout
            h=save(d)
            rows.append([repo,br,name,0,os.path.splitext(name)[1].lower(),len(d),h])
            if name.lower().endswith('.zip'): walkzip(d,repo,br,name)
with open(os.path.join(SP,'s0','inventory.csv'),'w',newline='') as f:
    w=csv.writer(f); w.writerow(['repo','branch','path','zip_depth','ext','size','sha256']); w.writerows(rows)
print(len(rows))
