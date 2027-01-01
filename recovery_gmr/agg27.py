"""Independent recomputation of the missing summary items 2.7 (base-k automata) and 2.8 (Mealy over slot/gap)
for investigation7/outputs/S11_subset150, using the cost formula of run.py collect_stage2 (lines 81-89):
cost = lg(canonical_tables) + outputs*lg(asize) + exc_code(n,e,asize); outputs = s (2.7) or s*Sigma (2.8);
exc_code = lg(n+1) + log2 C(n,e) + e*lg(asize-1) (s_lib.py:140); gain = baseline_bits - cost. Archive code is not executed."""
import json, glob, os, sys, math
D, OUT = sys.argv[1], sys.argv[2]
lg = lambda v: math.log2(v) if v > 0 else 0.0
lcomb = lambda n, k: (math.lgamma(n+1)-math.lgamma(k+1)-math.lgamma(n-k+1))/math.log(2)
exc = lambda n, e, a: lg(n+1) + lcomb(n, e) + e*lg(max(a-1, 1))
light = {json.load(open(p))['unit']: json.load(open(p)) for p in glob.glob(D+'/2_light__*.json')}
units = {}
for p in glob.glob(D+'/2_automata__*.json') + glob.glob(D+'/2_mealy__*.json'):
    d = json.load(open(p)); units[(os.path.basename(p).split('__')[0], d['unit'])] = d
n = 150; rows = []
for nm, L in sorted(light.items()):
    base = L['result']['baseline_bits']; a = L['result']['alphabet']
    for item, kind in (('2.7', '2_automata'), ('2.8', '2_mealy')):
        best = None
        for (k, u), d in units.items():
            if k != kind or nm not in d['result']: continue
            s = int(u.split('_s')[-1]); e = d['result'][nm]['exceptions']
            outs = s if kind == '2_automata' else s*(4 if u.startswith('slot') else 5)
            cost = lg(d['canonical_tables']) + outs*lg(a) + exc(n, int(e), a); g = base - cost
            if best is None or g > best[0]: best = (g, u, int(e), d['result'][nm]['table'], cost)
        rows.append((item, nm, a, round(base, 3), best[1], best[2], round(best[4], 3), round(best[0], 3), best[3]))
with open(OUT, 'w') as f:
    f.write('item\tprojection\talphabet\tbaseline_bits\tbest_unit\texceptions\tcost_bits\tgain_bits\tdelta_table\n')
    for r in rows: f.write('\t'.join(map(str, r)) + '\n')
pos = [r for r in rows if r[7] > 0]
print('units automata', sum(k=='2_automata' for k,_ in units), 'mealy', sum(k=='2_mealy' for k,_ in units), '(gap_s3 missing)' if ('2_mealy','gap_s3') not in units else '')
print('rows', len(rows), 'with positive gain', len(pos))
for r in sorted(rows, key=lambda r: -r[7])[:12]: print(r[:8])
