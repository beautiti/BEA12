import sys,re,subprocess
sys.path.insert(0,'/tmp/claude-0/-home-user-Mor/352b8d98-09e6-5e39-95ca-fceae7d2b11d/scratchpad')
from queries import Q
br,path=sys.argv[1],sys.argv[2]
txt=subprocess.run(['git','-C','/home/user/Mor','show',f'origin/{br}:{path}'],capture_output=True,text=True,errors='replace').stdout
for i,l in enumerate(txt.splitlines(),1):
    ks=[f'{d[0]}{d[1][0]}{d[2][0]}' for d,rx in Q.items() if re.search(rx,l,re.I)]
    if ks: print(i,','.join(ks),'|',l[:220])
