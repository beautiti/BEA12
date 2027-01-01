"""Summary of the 62 base-k automata and 5 Mealy machines of investigation7 (Mor a6756b0), read from the stored JSON only.
exceptions = records out of 150 that the machine (majority output per state) does not reproduce. constant = 1-state machine."""
import json, subprocess, collections
C = 'a6756b0'; R = '/home/user/Mor'; D = 'investigation7/outputs/S11_subset150/'
names = [l for l in subprocess.run(['git', '-C', R, 'ls-tree', '--name-only', f'{C}:{D}'], capture_output=True, text=True).stdout.split() if l.startswith('2_automata__') or l.startswith('2_mealy__')]
J = {n[:-5]: json.loads(subprocess.run(['git', '-C', R, 'show', f'{C}:{D}{n}'], capture_output=True, text=True).stdout) for n in names}
aut = [k for k in J if k.startswith('2_automata__')]; mea = [k for k in J if k.startswith('2_mealy__')]
const = {p: v['exceptions'] for p, v in J['2_automata__C1_base2_s1']['result'].items()}
assert all(J[k]['result'][p]['exceptions'] == const[p] for k in aut if k.endswith('_s1') for p in const)
print(f'automata units {len(aut)}, mealy units {len(mea)}, projections {len(const)}')
print('total canonical tables:', sum(J[k]['canonical_tables'] for k in aut), 'automata;', sum(J[k]['canonical_tables'] for k in mea), 'mealy')
best = {}
for p in const:
    b = min(((J[k]['result'][p]['exceptions'], k) for k in aut + mea), key=lambda x: x[0])
    best[p] = b
rows = sorted(best.items(), key=lambda kv: kv[1][0] - const[kv[0]])
print('projection\tconstant\tbest\tgain_records\tunit\ttable')
for p, (e, k) in rows:
    print(f'{p}\t{const[p]:.0f}\t{e:.0f}\t{const[p]-e:.0f}\t{k}\t{J[k]["result"][p]["table"]}')
print('projections where no machine beats the constant:', sum(1 for p in best if best[p][0] >= const[p]))
