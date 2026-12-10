# Merge every law/definition/constraint item collected so far into ONE list, before any node is built.
# No status, population or kind is inferred: each column is copied from the table it came from.
# 'origin_table' says which table; 'raw_check' is copied from that table (or '-' if the table has none).
import csv, subprocess, io
OUT=[]
def add(**k): OUT.append(k)
for r in csv.DictReader(open('laws_core.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
    add(item=r['law'],origin_table='laws_core.tsv (SMF §1–§9)',source=r['source'],status_as_written=r['status_as_written'],
        population_as_written=r['population_as_written'],statement=r['statement_verbatim'],raw_check=(r['raw_checks_match']+' | '+r['raw_S_Rstated_Rrawmax']).strip(' |'))
for r in csv.DictReader(open('owner_items.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
    add(item=r['oid'],origin_table='owner_items.tsv (owner text)',source=r['source'],status_as_written='owner text (שלך)',
        population_as_written=r['population_as_written'],statement=r['quote_verbatim'],raw_check=r['note'])
path='branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/system_model/coverage_ledger.tsv'
txt=subprocess.run(['git','show','origin/claude/modest-cray-17n6ig:'+path],capture_output=True,text=True).stdout or \
    subprocess.run(['git','show','FETCH_HEAD:'+path],capture_output=True,text=True).stdout
checked={r['lines'].split()[0].rstrip(','):r for r in csv.DictReader(open('doc_claims_raw_checks.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE) if r['document'].startswith('coverage_ledger')}
for r in csv.DictReader(io.StringIO(txt),delimiter='\t',quoting=csv.QUOTE_NONE):
    if 'משתמש' not in r['status'] and 'מודבק' not in r['status']: continue
    c=checked.get(r['id'])
    add(item='CL-'+r['id'],origin_table='coverage_ledger.tsv (owner-status units)',source='Mor:modest-cray-17n6ig:'+path+' ← '+r['source'],
        status_as_written=r['status'],population_as_written='(none written)',statement=r['unit'],raw_check=(c['raw_result']+' → '+c['verdict']) if c else '-')
for i,r in enumerate(csv.DictReader(open('doc_claims_raw_checks.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE),1):
    add(item='DC%03d'%i,origin_table='doc_claims_raw_checks.tsv',source=r['document']+' '+r['lines'],status_as_written=r['verdict'] if r['verdict'].startswith(('LAW CRITERION','DEFINITION','STATUS','CONSTRAINT','ANALYTIC')) else '(see source)',
        population_as_written=r['population_as_written'],statement=r['claim_as_written'],raw_check=r['raw_result']+' → '+r['verdict'])
for r in csv.DictReader(open('prose_law_units.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
    add(item='PU-'+r['family']+':'+r['line'],origin_table='prose_law_units.tsv (auto-extracted, not read manually)',source=r['family']+' blob '+r['blob'],
        status_as_written=r['status_tags'] or '(none on line)',population_as_written=r['population_written'] or '(none written)',statement=r['text'],raw_check='-')
for r in csv.DictReader(open('law_ids_by_source.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
    add(item='ID-'+r['id'],origin_table='law_ids_by_source.tsv (IDs defined in formal law docs; same ID ≠ same law across docs)',source=r['docs'],
        status_as_written=r['statuses_as_found'] or '(none on line)',population_as_written=r['populations_as_found'] or '(none written)',statement=r['first_text'],raw_check='-')
cols=['item','origin_table','source','status_as_written','population_as_written','statement','raw_check']
with open('FULL_LIST.tsv','w') as f:
    f.write('\t'.join(cols)+'\n')
    for o in OUT: f.write('\t'.join(str(o[k]).replace('\t',' ').replace('\n',' ⏎ ') for k in cols)+'\n')
from collections import Counter
print(len(OUT),Counter(o['origin_table'] for o in OUT))
