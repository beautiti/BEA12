"""Step 2: search all 30 input files, line by line, for (a) the EXACT parts of each requested formula
(normalized, same symbols, left boundary) and (b) the auditor's adjacent patterns (near forms).
Exact = every component of one alternative of the formula on the same line.
Writes out/02_exact_hits.tsv, out/02_adjacent_hits.tsv, out/02_search_summary.json."""
import os, re
from common import OUT, load_formulas, norm, components, corpus_files, iter_lines, populations, write_tsv, dump

rows, spec = load_formulas()
markers = spec['population_markers']
F = {}
for r in rows:
    alts = re.split(r'\\\)\s*(?:או|/)\s*\\\(', r['latex_as_given'])
    F[r['id']] = {'alts': [components(a) for a in alts],
                  'adj': [re.compile(p) for p in spec['formulas'][r['id']]['adjacent_patterns']]}

def found(comp, nl):
    rx = ('(?<![A-Za-z0-9_])' if comp[0].isalnum() else '') + re.escape(comp)
    return re.search(rx, nl) is not None

exact, adj = [], []
comp_count = {fid: {} for fid in F}
alt_full = {fid: [0] * len(F[fid]['alts']) for fid in F}
adj_count = {fid: {p.pattern: 0 for p in F[fid]['adj']} for fid in F}
nlines = 0
for rel, path in corpus_files():
    for ln, raw in iter_lines(path):
        nlines += 1
        nl = norm(raw)
        for fid, f in F.items():
            for ai, comps in enumerate(f['alts']):
                hit = [c for c in comps if found(c, nl)]
                for c in hit:
                    comp_count[fid][c] = comp_count[fid].get(c, 0) + 1
                    exact.append([fid, ai + 1, c, len(hit) == len(comps), rel, ln, ';'.join(populations(raw, markers)), raw[:400]])
                if hit and len(hit) == len(comps):
                    alt_full[fid][ai] += 1
            for p in f['adj']:
                if p.search(nl):
                    adj_count[fid][p.pattern] += 1
                    adj.append([fid, p.pattern, rel, ln, ';'.join(populations(raw, markers)), raw[:400]])

write_tsv(os.path.join(OUT, '02_exact_hits.tsv'), ['formula', 'alt', 'component', 'all_components_of_alt_on_line', 'file', 'line', 'populations', 'raw_line'], exact)
write_tsv(os.path.join(OUT, '02_adjacent_hits.tsv'), ['formula', 'pattern', 'file', 'line', 'populations', 'raw_line'], adj)
summary = {fid: {'alternatives': [{'components': F[fid]['alts'][i], 'lines_with_all_components': alt_full[fid][i]} for i in range(len(F[fid]['alts']))],
                 'component_line_counts': {c: comp_count[fid].get(c, 0) for a in F[fid]['alts'] for c in a},
                 'exact_found': any(alt_full[fid]),
                 'adjacent_line_counts': adj_count[fid]} for fid in F}
dump(os.path.join(OUT, '02_search_summary.json'), {'lines_scanned': nlines, 'formulas': summary})
print('lines scanned', nlines)
for fid in F:
    print(fid, 'exact_found=', summary[fid]['exact_found'], summary[fid]['component_line_counts'], sum(adj_count[fid].values()))
