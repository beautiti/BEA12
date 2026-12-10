"""Step 3: tokens. For every token of every requested formula:
 - is the token string itself in the scan (raw/strings_scanned.tsv)?
 - is its head symbol a curated string (raw/curated_meanings.tsv)?
 - per population: which curated meanings of the head symbol carry that population marker on their quote line
   (quotes = union of tokens_meanings.tsv, labels_meanings.tsv, raw/curated_quotes.tsv, deduped by meaning+location+line).
 - status of the token INSIDE the requested formula: identified only if the formula's exact form was found
   on a line with an explicit population (step 2); otherwise 'לא מסווג'.
Writes out/03_token_status.tsv, out/03_token_regime.tsv, out/03_tokens.json."""
import json, os, re
from common import DUP, OUT, load_formulas, norm, read_tsv, write_tsv, dump, populations

rows, spec = load_formulas()
markers = spec['population_markers']
search = json.load(open(os.path.join(OUT, '02_search_summary.json'), encoding='utf-8'))['formulas']
scanned = {r['string']: r for r in read_tsv(os.path.join(DUP, 'raw', 'strings_scanned.tsv'))}
cm = read_tsv(os.path.join(DUP, 'raw', 'curated_meanings.tsv'))
curated = {}
for r in cm:
    curated.setdefault(r['string'], []).append(r)
counted = {r['meaning_id']: r['counted'] for r in cm}
mtext = {r['meaning_id']: r['meaning'] for r in cm}

quotes, seen = [], set()
for fn, loccol in (('tokens_meanings.tsv', 'location(repo:branch|commit:path[:: zip member])'),
                   ('labels_meanings.tsv', 'location(repo:branch|commit:path[:: zip member])'),
                   ('raw/curated_quotes.tsv', 'location')):
    for r in read_tsv(os.path.join(DUP, fn)):
        k = (r['meaning_id'], r[loccol], r['line'])
        if k in seen:
            continue
        seen.add(k)
        quotes.append((r['string'], r['meaning_id'], r['quote'], r[loccol], r['line'], fn))


def head(nt):
    m = re.match(r"^([A-Za-zΑ-Ωα-ω𝒫ℙ𝒟𝒯𝓢𝓜])", nt)
    return m.group(1) if m and not re.match(r'^(argmin|mod|dx/dt)$', nt) else None


status, regime, info = [], [], {}
table = {}
for s, mid, q, loc, ln, fn in quotes:
    pops = populations(q, markers) or ['NO_POPULATION']
    for p in pops:
        t = table.setdefault((s, mid, p), [0, loc + ':' + ln, fn])
        t[0] += 1

for r in rows:
    fid = r['id']
    exact = search[fid]['exact_found']
    for i, tok in enumerate(spec['formulas'][fid]['tokens'], 1):
        tid = f'{fid}.T{i:02d}'
        nt = norm(tok)
        h = head(nt)
        sc = scanned.get(nt)
        cur = curated.get(h, []) if h else []
        if exact:
            ctx = 'ראו 02_exact_hits.tsv'
        else:
            ctx = 'לא מסווג: הצורה המדויקת של ' + fid + ' לא נמצאה באף שורה ב-30 הקבצים (02_search_summary.json), ולכן אין שורה עם אוכלוסייה שמזהה את האובייקט של האסימון בתוך הנוסחה'
        status.append([tid, tok, nt, h or '', 'yes' if sc else 'no', sc['lines'] if sc else '', sc['files'] if sc else '',
                       'yes' if cur else 'no', len([c for c in cur if c['counted'] == 'yes']), ctx])
        info[tid] = {'token': tok, 'normalized': nt, 'head': h, 'in_scan': bool(sc), 'head_curated': bool(cur),
                     'curated_meanings_of_head': [c['meaning_id'] for c in cur], 'in_formula_status': 'לא מסווג' if not exact else 'see exact hits'}

heads = sorted({i['head'] for i in info.values() if i['head'] and i['head_curated']})
for (s, mid, p), (n, loc, fn) in sorted(table.items()):
    if s in heads:
        regime.append([s, p, mid, counted.get(mid, ''), mtext.get(mid, ''), n, loc, fn])

write_tsv(os.path.join(OUT, '03_token_status.tsv'), ['token_id', 'token', 'normalized', 'head_symbol', 'token_in_scan', 'scan_lines', 'scan_files',
          'head_is_curated', 'head_counted_meanings', 'status_inside_formula'], status)
write_tsv(os.path.join(OUT, '03_token_regime.tsv'), ['head_symbol', 'population', 'meaning_id', 'counted', 'meaning', 'n_quote_lines', 'first_location', 'table'], regime)
dump(os.path.join(OUT, '03_tokens.json'), {'tokens': info, 'curated_heads_in_formulas': heads, 'quote_rows_used': len(quotes)})
print('tokens', len(status), 'curated heads', heads, 'regime rows', len(regime), 'quotes', len(quotes))
