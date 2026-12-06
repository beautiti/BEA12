"""law_ids_by_source.tsv: for each unit id that a formal-law document (class A, by its own title) defines in a table row or
bullet, which documents define it, with status and population exactly as found (line / column / heading).
The same id in two documents is NOT assumed to be the same law (token collisions are documented); only SMF §0.1 aliases
are shown, in column alias."""
import csv, collections as co
csv.field_size_limit(10**9)
ALIAS = {'Z1': 'ZT1', 'Z2': 'ZT2', 'Z3': 'ZT3', 'Z4': 'ZT4', 'Y1': 'YC1', 'Y2': 'YC2', 'A1': 'AP1', 'D1': 'DN1'}
R = [r for r in csv.DictReader(open('registry_enriched.tsv'), delimiter='\t', quoting=csv.QUOTE_NONE, escapechar='\\')
     if r['family_class'] == 'A_formal_laws' and r['id'] and r['regime_table_row'] == '0']
by = co.defaultdict(list)
for r in R: by[r['id']].append(r)
with open('law_ids_by_source.tsv', 'w') as o:
    o.write('id\ttoken_alias_in_SMF_0.1(meaning_per_doc_NOT_checked)\tn_docs\tn_units\tdocs\tstatuses_as_found\tpopulations_as_found\tfirst_text\n')
    for k, v in sorted(by.items(), key=lambda kv: (-len({r['family'] for r in kv[1]}), kv[0])):
        st = sorted({x for r in v for x in (r['status_as_written'], r['status_column'], r['status_heading']) if x})
        po = sorted({x for r in v for x in (r['population_as_written'], r['population_column']) if x})
        o.write(f"{k}\t{ALIAS.get(k,'')}\t{len({r['family'] for r in v})}\t{len(v)}\t{', '.join(sorted({r['family'] for r in v}))}\t{' || '.join(st)[:400]}\t{' || '.join(po)[:200]}\t{v[0]['text'][:200]}\n")
print(len(by), 'ids;', sum(1 for v in by.values() if len({r['family'] for r in v}) > 1), 'defined in >1 document')
