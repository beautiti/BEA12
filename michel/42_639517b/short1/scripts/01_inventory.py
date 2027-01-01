"""Step 1: entry inventory, BEFORE building. Numbered list of every required item:
formulas (14), every token of every formula, merge groups (bit-identical only), the law ids
(curated meanings whose text starts with 'חוק' or 'אקסיומה') and the user-declared formal laws.
Writes out/01_inventory.tsv and out/01_inventory.json."""
import hashlib, json, os, re
from common import DUP, OUT, SPEC, load_formulas, norm, components, read_tsv, write_tsv, dump

rows, spec = load_formulas()
cm = read_tsv(os.path.join(DUP, 'raw', 'curated_meanings.tsv'))
closed = sorted({r['meaning_id'] for r in cm})
user_formal = json.load(open(os.path.join(SPEC, 'user_declared_formal.json'), encoding='utf-8'))

inv, n = [], 0
def add(item_id, kind, text, extra=''):
    global n
    n += 1
    inv.append([n, item_id, kind, text, extra])

groups = {}
for r in rows:
    h = hashlib.sha256(r['latex_as_given'].encode('utf-8')).hexdigest()
    groups.setdefault(h, []).append(r['id'])
formula_info = {}
for r in rows:
    fid, lx = r['id'], r['latex_as_given']
    h = hashlib.sha256(lx.encode('utf-8')).hexdigest()
    comps = components(lx)
    formula_info[fid] = {'latex': lx, 'sha256': h, 'normalized': norm(lx), 'components': comps,
                         'bit_identical_group': groups[h]}
    add(fid, 'formula', lx, 'sha256=' + h[:16] + '; components=' + ' | '.join(comps))
    nf = norm(lx)
    for i, t in enumerate(spec['formulas'][fid]['tokens'], 1):
        nt = norm(t)
        present = nt in nf
        formula_info[fid].setdefault('tokens', []).append({'token_id': f'{fid}.T{i:02d}', 'token': t, 'normalized': nt, 'present_in_formula': present})
        add(f'{fid}.T{i:02d}', 'token', t, 'normalized=' + nt + '; present_in_formula=' + str(present))
for h, ids in groups.items():
    if len(ids) > 1:
        add('MERGE:' + '+'.join(ids), 'merge_group', 'bit-identical LaTeX bytes', 'sha256=' + h[:16])

laws = [r for r in cm if re.match(r'^(חוק|אקסיומה)', r['meaning'])]
for r in laws:
    add(r['meaning_id'], 'law', r['meaning'], 'string=' + r['string'] + '; n_lines=' + r['n_lines'])
for lid in user_formal['laws']:
    add('DECL:' + lid, 'user_declared_formal', lid, 'in_closed_dictionary=' + str(lid in closed))

write_tsv(os.path.join(OUT, '01_inventory.tsv'), ['inv_no', 'item_id', 'kind', 'text', 'details'], inv)
dump(os.path.join(OUT, '01_inventory.json'), {'formulas': formula_info, 'law_ids': [r['meaning_id'] for r in laws],
     'user_declared_formal': user_formal['laws'], 'closed_dictionary_size': len(closed)})
print('inventory items:', n, '| formulas', len(rows), '| laws', len(laws), '| closed dictionary', len(closed))
