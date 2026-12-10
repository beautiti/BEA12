"""registry.tsv: every extracted unit (units.tsv) with its document family, the family's class (by its own title), and
dup_group = identical text after whitespace/markup normalisation (same statement copied between files).
status_as_written = the [..] tags on the line, verbatim. No status is inferred."""
import csv, re, os, collections as co
fam_of, cls_of = {}, {}
idx = co.defaultdict(list)
for r in csv.DictReader(open('index.tsv'), delimiter='\t'): idx[r['blob']].append(r)
for r in csv.DictReader(open('family_classes.tsv'), delimiter='\t', quoting=csv.QUOTE_NONE): cls_of[r['family']] = r['class_by_title']
norm = lambda t: re.sub(r'[\s‏‎*`|]+', ' ', re.sub(r'<[^>]+>', '', t)).strip().lower()
U = list(csv.DictReader(open('units.tsv'), delimiter='\t', quoting=csv.QUOTE_NONE))
grp = {}; out = []
for u in U:
    r = idx[u['blob']][0]; fam = os.path.splitext(os.path.basename(r['zip_member'] or r['path']))[0]
    k = norm(u['text']); grp.setdefault(k, f'G{len(grp)+1:05d}')
    is_regime_row = bool(re.fullmatch(r'[SR](?:1[01]|[1-9])', u['id'] or ''))
    out.append(dict(uid=f"U{len(out)+1:05d}", family=fam, family_class=cls_of.get(fam, '?'), blob=u['blob'][:12], line=u['line'], kind=u['kind'], id=u['id'],
                    regime_table_row=int(is_regime_row), status_as_written=u['tags'], population_as_written=u['population'], dup_group=grp[k], text=u['text'],
                    n_paths=u['n_paths'], paths=u['paths']))
with open('registry.tsv', 'w', newline='') as f:
    w = csv.DictWriter(f, list(out[0]), delimiter='\t'); w.writeheader(); w.writerows(out)
c = co.Counter(o['family_class'] for o in out)
print('units', len(out), 'distinct statements (dup groups)', len(grp), 'regime-table rows', sum(o['regime_table_row'] for o in out))
print('by class', dict(c))
print('distinct statements by class', {k: len({o['dup_group'] for o in out if o['family_class'] == k}) for k in c})
