"""Decision rows for nodes_added.tsv, same facts and same LABELS as ../../decisions/decisions.py."""
import csv, collections as co, sys
sys.path.insert(0, '../../decisions')
def tsv(p): return list(csv.DictReader(open(p), delimiter='\t'))
run = {p: {r['V']: r['result'] for r in tsv(f'../../decisions/verify_on_raw_{p}.tsv') if r['V'].startswith('V')} for p in ('S', 'R_stated', 'R_rawmax')}
vin = {r['V']: r for r in tsv('../../provenance/vcheck_inputs.tsv')}
desc = co.defaultdict(list)
for r in tsv('checks_by_description.tsv'): desc[r['node']].append(r['V'])
out = []
for n in tsv('nodes_added.tsv'):
    line_ch = [c for c in n['checks'].split(',') if c]
    for basis, ch in (('line', line_ch), ('line+description', sorted(set(line_ch + desc[n['id']])))):
        cls = sorted({vin[c]['class'] for c in ch if c in vin})
        res = {p: co.Counter(run[p].get(c, 'MISSING') for c in ch) for p in run}
        s_ok = ch and res['S'].get('PASS', 0) == len(ch)
        r_ok = ch and all(res[p].get('PASS', 0) == len(ch) for p in ('R_stated', 'R_rawmax'))
        lab = 'NO_CHECK' if not ch else 'NO_DATA' if cls == ['none'] else 'RAW_BOTH' if s_ok and r_ok else 'RAW_S_ONLY' if s_ok else 'S_FAIL'
        n[f'checks_{basis}'] = ','.join(ch); n[f'input_class_{basis}'] = ','.join(cls); n[f'decision_{basis}'] = lab
        n[f'on_raw_S_{basis}'] = ' '.join(f'{k}:{v}' for k, v in sorted(res['S'].items()))
        n[f'on_raw_R_{basis}'] = ' '.join(f'{k}:{v}' for k, v in sorted(res['R_stated'].items()))
    out.append(n)
with open('decisions_added.tsv', 'w', newline='') as f:
    w = csv.DictWriter(f, list(out[0]), delimiter='\t'); w.writeheader(); w.writerows(out)
for n in out: print(f"{n['id']:14} line:{n['decision_line']:10} line+desc:{n['decision_line+description']:10} {n['checks_line+description']}")
