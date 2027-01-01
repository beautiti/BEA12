"""Decompose the 164 UNSAT lines of 05_mealy_S1..S11.out (mor99 origin/copies:titi2/angel33/limit/computations/)
WITHOUT touching raw data: only the encoding (05_mealy.py) and the corpus's own outputs are used.
Encoding facts read from 05_mealy.py: exactly-one next state per (q,u); at-most-one output per (q,u); every block
starts in q0. Hence:
 (a) counting bound: distinct outputs <= k*|U|  =>  every k < ceil(|O|/|U|) is UNSAT whatever the data order;
 (b) reset conflict: two blocks with the same input prefix and a different output => UNSAT for EVERY k
     (07_reset_conflict.out lists those pairs, computed with the same blocks() and the same input as 05_mealy.py);
 (c) what is left is an informative lower bound on states for that encoding.
Output: Kiki/out/mealy_decompose.out"""
import subprocess, re, math
R='/home/user/mor99'; P='origin/copies:titi2/angel33/limit/computations/'
def show(f): return subprocess.run(['git','-C',R,'show',P+f],capture_output=True,text=True,check=True).stdout
conf={}
sec=show('07_reset_conflict.out').split('== input = no input')[0]
for m in re.finditer(r'(S\d+): blocks (\d+); pairs of blocks with same input prefix but different output: (\d+)',sec):
    conf[m.group(1)]=(int(m.group(2)),int(m.group(3)))
tot=dict(all=0,reset=0,count=0,info=0)
print(f'{"seg":4} {"blocks":>6} {"|U|":>4} {"|O|":>4} {"cnt.bound":>9} {"UNSAT k":>9} {"status":12} {"reset-conflict":>14} {"implied:reset":>13} {"implied:count":>13} {"informative":>11}')
for s in range(1,12):
    o=show(f'05_mealy_S{s}.out'); h=re.search(r'blocks (\d+), output steps (\d+), inputs (\d+), output alphabet (\d+)',o)
    nb,steps,U,O=map(int,h.groups()); ks=[int(k) for k in re.findall(r'k=(\d+): UNSAT',o)]
    st='RESULT' if 'RESULT' in o else 'INTERRUPTED'
    bound=math.ceil(O/U); nb7,nc=conf.get(f'S{s}',(0,0))
    if nc>0: r_,c_,i_=len(ks),0,0
    else:
        c_=sum(1 for k in ks if k<bound); r_=0; i_=len(ks)-c_
    tot['all']+=len(ks); tot['reset']+=r_; tot['count']+=c_; tot['info']+=i_
    print(f'S{s:<3} {nb:>6} {U:>4} {O:>4} {bound:>9} {("1.."+str(max(ks))) if ks else "-":>9} {st:12} {nc:>14} {r_:>13} {c_:>13} {i_:>11}')
print(f'\nUNSAT lines: {tot["all"]} = k-independent reset conflict {tot["reset"]} + counting bound {tot["count"]} + informative {tot["info"]}')
print('note: 07 counts S11 as 8 blocks, 05_mealy as 6: 05_mealy drops blocks with no step. S11 block starts in the same')
print('      directory\'s 06_regimes_clocks.out: 2011-03-05, 2020-04-25, 2020-05-02, 2020-10-20, 2023-10-24, 2025-06-21,')
print('      2025-06-28, 2026-03-07 -> blocks 1 and 5 hold one record each (also kim2_code/the_rule.out T211 = [1001,1,48,345,191,1,82,80]);')
print('      and every conflicting pair listed by 07 for S11 avoids them, so the conflict survives in 05_mealy\'s 6 blocks).')
