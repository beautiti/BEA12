#!/usr/bin/env python3
"""Beni1 / step 01 — stage 1 "נמצא" (found). Nothing here is "verified".

Scans EVERY line of the 29 files (gz members decompressed) with the signature families of the 14 items.
For a TSV row with a `quote` column the statement is that cell (and the source location is the row's
location/line cells); for any other line the statement is the whole line.
Statements are merged ONLY when their bytes are identical (key = sha256 of the statement text).
Outputs:
  out/INPUT_ITEMS.json   the 14 items verbatim, key, identical-groups, signature families
  out/hits.tsv           one row per (file, line) that matched at least one family
  out/statements.tsv     one row per distinct statement (bit-identical merge), with populations, label, basis tags
  out/01_found_log.txt
"""
import os, sys, gzip, json, csv, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

csv.field_size_limit(10**9)
LOG = []
def log(*a):
    s = ' '.join(map(str, a)); LOG.append(s); print(s)

# ---- 14 items ----
groups = collections.defaultdict(list)
for i, k in ITEM_KEY.items(): groups[k].append(i)
items_out = []
for i in range(1, 15):
    items_out.append(dict(id=i, text_verbatim=ITEMS[i], key=ITEM_KEY[i], identical_ids=groups[ITEM_KEY[i]],
                          families=ITEM_FAMS[i], family_regex={f: FAM[f] for f in ITEM_FAMS[i]}))
json.dump(dict(items=items_out, rule='merge only on identical key (sha256 of the exact text)'),
          open(os.path.join(OUT, 'INPUT_ITEMS.json'), 'w'), ensure_ascii=False, indent=1)
for k, ids in groups.items():
    if len(ids) > 1: log('identical items (one key):', ids, k[:12])
log('item 1 key == item 12 key ?', ITEM_KEY[1] == ITEM_KEY[12])

# ---- scan ----
files = []
for dp, _, fs in os.walk(D29):
    for fn in fs: files.append(os.path.relpath(os.path.join(dp, fn), D29))
files.sort()
assert len(files) == 29, len(files)

hits, stmts = [], {}
lines_total = 0
for rel in files:
    p = os.path.join(D29, rel)
    op = gzip.open if rel.endswith('.gz') else open
    with op(p, 'rt', encoding='utf-8', errors='backslashreplace', newline='') as fh:   # dump1/dump2 contain invalid UTF-8 bytes: kept as \xNN text
        raw_lines = fh.read().split('\n')
    if raw_lines and raw_lines[-1] == '': raw_lines.pop()
    is_tsv = '.tsv' in rel
    hdr = raw_lines[0].split('\t') if is_tsv else None
    qi = hdr.index('quote') if is_tsv and 'quote' in hdr else None
    li = next((hdr.index(c) for c in hdr if c.startswith('location')), None) if is_tsv else None
    lni = hdr.index('line') if is_tsv and 'line' in hdr else None
    ki = hdr.index('kind') if is_tsv and 'kind' in hdr else None
    for n, line in enumerate(raw_lines, 1):
        lines_total += 1
        fams = [f for f, rx in FAM_RE.items() if rx.search(line)]
        if not fams: continue
        cells = line.split('\t') if is_tsv else None
        if qi is not None and n > 1 and len(cells) > qi:
            text = cells[qi]
            src = cells[li] + (':' + cells[lni] if lni is not None and lni < len(cells) else '') if li is not None and li < len(cells) else ''
            unit = 'quote-cell'
        else:
            text, src, unit = line, '', 'line'
        kind = cells[ki] if (ki is not None and cells and ki < len(cells)) else ('token' if rel == 'tokens_meanings.tsv' else 'label' if rel == 'labels_meanings.tsv' else '')
        sfams = [f for f in fams if FAM_RE[f].search(text)] or fams       # families inside the statement itself
        items = sorted({i for i, fl in ITEM_FAMS.items() if set(fl) & set(sfams)})
        key = sha(text)
        hid = 'H%06d' % (len(hits) + 1)
        hits.append(dict(hit_id=hid, file=rel, line=n, unit=unit, families='|'.join(sfams), items='|'.join(map(str, items)),
                         statement_key=key, kind=kind, source_location=src))
        s = stmts.get(key)
        if s is None:
            pops = populations(text); lab, rid = label(text, kind)
            s = stmts[key] = dict(statement_key=key, families=set(), items=set(), n_hits=0, first_hit=f'{rel}:{n}',
                                  source_locations=set(), kinds=set(), populations='|'.join(pops) or 'UNSCOPED',
                                  label=lab, label_rule=rid, basis_tags='|'.join(basis_tags(text)), text=text)
        s['families'] |= set(sfams); s['items'] |= set(items); s['n_hits'] += 1
        if src: s['source_locations'].add(src)
        if kind: s['kinds'].add(kind)
        # label: a token row can only raise to אסימון if no law/constraint/determinism rule fired
        if s['label'] == 'לא מסווג' and kind == 'token': s['label'], s['label_rule'] = 'אסימון', 'e:token-row'

log('files scanned', len(files), '| lines scanned', lines_total, '| hit lines', len(hits), '| distinct statements', len(stmts))
with open(os.path.join(OUT, 'hits.tsv'), 'w', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n', quoting=csv.QUOTE_NONE, escapechar='\\')
    cols = ['hit_id', 'file', 'line', 'unit', 'families', 'items', 'statement_key', 'kind', 'source_location']
    w.writerow(cols)
    for h in hits: w.writerow([h[c] for c in cols])
with open(os.path.join(OUT, 'statements.tsv'), 'w', newline='') as f:
    cols = ['statement_key', 'items', 'families', 'n_hits', 'first_hit', 'n_source_locations', 'source_location_example',
            'kinds', 'populations', 'label', 'label_rule', 'basis_tags', 'text']
    f.write('\t'.join(cols) + '\n')
    for k in sorted(stmts, key=lambda k: (min(stmts[k]['items']) if stmts[k]['items'] else 99, stmts[k]['first_hit'])):
        s = stmts[k]
        row = [k, '|'.join(map(str, sorted(s['items']))), '|'.join(sorted(s['families'])), s['n_hits'], s['first_hit'],
               len(s['source_locations']), sorted(s['source_locations'])[0] if s['source_locations'] else '',
               '|'.join(sorted(s['kinds'])), s['populations'], s['label'], s['label_rule'], s['basis_tags'],
               s['text'].replace('\t', ' ').replace('\r', ' ')]
        f.write('\t'.join(map(str, row)) + '\n')

# per item counts
per = collections.Counter(); perS = collections.Counter()
for h in hits:
    for i in h['items'].split('|'):
        if i: per[int(i)] += 1
for s in stmts.values():
    for i in s['items']: perS[i] += 1
for i in range(1, 15): log('item', i, 'hit lines', per[i], 'distinct statements', perS[i])
pc = collections.Counter()
for s in stmts.values():
    for p in s['populations'].split('|'): pc[p] += 1
log('statements per population token:', dict(sorted(pc.items())))
lc = collections.Counter(s['label'] for s in stmts.values()); log('statements per label:', dict(lc))
open(os.path.join(OUT, '01_found_log.txt'), 'w').write('\n'.join(LOG) + '\n')
