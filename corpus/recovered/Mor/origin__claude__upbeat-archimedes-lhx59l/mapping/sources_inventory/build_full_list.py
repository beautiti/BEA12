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
    c=checked.get(r['id'])
    add(item='CL-'+r['id'],origin_table='coverage_ledger.tsv (all units, status as written)',source='Mor:modest-cray-17n6ig:'+path+' ← '+r['source'],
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

# 2. registry_enriched: every unit (all classes), status/population from line, column, heading kept separate
for r in csv.DictReader(open('registry_enriched.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
    st=' || '.join(x for x in (r['status_as_written'],'col:'+r['status_column'] if r['status_column'] else '','heading:'+r['status_heading'] if r['status_heading'] else '') if x) or '(none on line)'
    po=' || '.join(x for x in (r['population_as_written'],'col:'+r['population_column'] if r['population_column'] else '','heading:'+r['population_heading'] if r['population_heading'] else '') if x) or '(none written)'
    add(item='RG-'+r['uid'],origin_table='registry_enriched.tsv ['+r['family_class']+'] (auto-extracted unit)',source=r['family']+':'+r['line']+' blob '+r['blob'],
        status_as_written=st,population_as_written=po,statement=r['text'],raw_check='-')
# 3. owner_section_units: every paragraph from sections headed as owner text
for i,r in enumerate(csv.DictReader(open('owner_section_units.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE),1):
    add(item='OS%04d'%i,origin_table='owner_section_units.tsv (section heading says owner text)',source=r['family']+':'+r['line']+' under "'+r['section_heading']+'"',
        status_as_written='heading: '+r['section_heading']+(' | '+r['owner_voice_by_heading'] if r.get('owner_voice_by_heading') else ''),population_as_written='(none written)',statement=r['text'],raw_check='-')
# 4. secondary registries, every row
def gitshow(p): return subprocess.run(['git','show','origin/claude/modest-cray-17n6ig:'+p],capture_output=True,text=True).stdout
P_M='branch_docs/Mor/github-documentation-system-pm8w4q/domain_documentation_K7/registry/M_registry.tsv'
for r in csv.DictReader(io.StringIO(gitshow(P_M)),delimiter='\t',quoting=csv.QUOTE_NONE):
    add(item='MR-'+r['id'],origin_table='M_registry.tsv (secondary catalog)',source=r['file:line'],status_as_written=r['status']+' | '+r['source_tag'],
        population_as_written=r['scope'] or r['filter'] or '(none written)',statement=r['object']+' :: '+r['value_or_formula'],raw_check='-')
P_L='branch_docs/Mor/statistical-order-file-y5yu17/LEDGER_units_by_law.tsv'
for r in csv.DictReader(io.StringIO(gitshow(P_L)),delimiter='\t',quoting=csv.QUOTE_NONE):
    k=list(r.keys())
    add(item='LG-'+r[k[0]],origin_table='LEDGER_units_by_law.tsv (secondary catalog)',source=r[k[5]],status_as_written=r[k[1]]+' | laws: '+r[k[2]],
        population_as_written='(none written)',statement=r[k[4]]+' :: '+r[k[3]],raw_check='-')
P_F='branch_docs/Mor/stoic-cannon-9xo0uh/mapping/FINDINGS.md'
for line in gitshow(P_F).splitlines():
    if line.startswith('| F') and line[3:7].isdigit():
        c=[x.strip() for x in line.strip('|').split('|')]
        add(item='FD-'+c[0],origin_table='FINDINGS.md (secondary catalog)',source=c[1],status_as_written=c[5]+' | type: '+c[3],
            population_as_written=c[4],statement=c[6],raw_check='-')
for r in csv.DictReader(open('report_claim_lines.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
    add(item=r['rid'],origin_table='report_claim_lines.tsv ['+r['class']+'] (law/mechanism/explanation lines from 317 reports and outputs; explanatory='+r['explanatory_marker']+')',
        source=r['source_path']+':'+r['line']+' (x'+r['n_occurrences']+')',status_as_written=r['status_tags_on_line'],population_as_written=r['population_tokens_on_line'],statement=r['text'],raw_check='-')
for r in csv.DictReader(open('report_explanatory_items.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
    add(item=r['item'],origin_table='report_explanatory_items.tsv (read manually, checked on raw)',source=r['source'],status_as_written=r['status_as_written'],
        population_as_written=r['population_as_written'],statement=r['statement_as_written'],raw_check=r['raw_result']+' → '+r['verdict'])
for fn,tag,pk,st in (('agent1_positive_items.tsv','AGENT1_POSITIVE_FINDINGS (three-agents, 2026-11-22..12-01)','pid','text'),('tomi1_positive_items.tsv','TOMI1_REPORT_POSITIVE (Mor99/Titi/angel/Tomi1)','pid','statement')):
    for r in csv.DictReader(open(fn),delimiter='\t',quoting=csv.QUOTE_NONE):
        add(item=('A1-' if fn.startswith('agent1') else 'T1-')+r[pk],origin_table=fn+' (positive inventory, read; numeric items checked on raw)',source=tag+' ; refs: '+r.get('source_refs_as_written',r.get('source_refs','')),
            status_as_written=r['status_as_written'],population_as_written='(see statement)',statement=r[st],raw_check=r['raw_check'])
for r in csv.DictReader(open('master_synthesis_items.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
    add(item=r['item'],origin_table='master_synthesis_items.tsv (read; checked on raw)',source=r['source'],status_as_written=r['status_as_written'],population_as_written=r['population_as_written'],statement=r['statement_as_written'],raw_check=r['raw_result']+' → '+r['verdict'])
for r in csv.DictReader(open('final_synthesis_items.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
    add(item=r['item'],origin_table='final_synthesis_items.tsv (read; checked on raw)',source=r['source'],status_as_written=r['status_as_written'],population_as_written=r['population_as_written'],statement=r['statement_as_written'],raw_check=r['raw_result']+' → '+r['verdict'])
for r in csv.DictReader(open('agent2_contradictions_items.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
    add(item='A2-'+r['cid'],origin_table='agent2_contradictions_items.tsv (contradictions between sources, read; numeric ones checked)',source='AGENT2_CONTRADICTIONS_AND_INDECISION.md '+r['cid'],status_as_written='CONTRADICTION (as written): '+r['title'],population_as_written='(see text)',statement=r['text'],raw_check=r['raw_check'])
for r in csv.DictReader(open('reviewer_integration_items.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
    add(item=r['item'],origin_table='reviewer_integration_items.tsv (read; checked on raw)',source=r['source'],status_as_written=r['status_as_written'],population_as_written=r['population_as_written'],statement=r['statement_as_written'],raw_check=r['raw_result']+' → '+r['verdict'])
for r in csv.DictReader(open('maps3_items.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
    add(item=r['item'],origin_table='maps3_items.tsv (read; checked on raw)',source=r['source'],status_as_written=r['status_as_written'],population_as_written=r['population_as_written'],statement=r['statement_as_written'],raw_check=r['raw_result']+' → '+r['verdict'])
for r in csv.DictReader(open('audit77_items.tsv'),delimiter='	',quoting=csv.QUOTE_NONE):
    add(item=r['item'],origin_table='audit77_items.tsv (read; checked on raw)',source=r['source'],status_as_written=r['status_as_written'],population_as_written=r['population_as_written'],statement=r['statement_as_written'],raw_check=r['raw_result']+' → '+r['verdict'])
for r in csv.DictReader(open('root_causes_items.tsv'),delimiter='	',quoting=csv.QUOTE_NONE):
    add(item=r['item'],origin_table='root_causes_items.tsv (read; checked on raw)',source=r['source'],status_as_written=r['status_as_written'],population_as_written=r['population_as_written'],statement=r['statement_as_written'],raw_check=r['raw_result']+' → '+r['verdict'])
for r in csv.DictReader(open('tomi1_gaps_items.tsv'),delimiter='	',quoting=csv.QUOTE_NONE):
    add(item=r['item'],origin_table='tomi1_gaps_items.tsv (read; checked on raw)',source=r['source'],status_as_written=r['status_as_written'],population_as_written=r['population_as_written'],statement=r['statement_as_written'],raw_check=r['raw_result']+' → '+r['verdict'])
for r in csv.DictReader(open('tomi2_positive_items.tsv'),delimiter='	',quoting=csv.QUOTE_NONE):
    add(item=r['item'],origin_table='tomi2_positive_items.tsv (read; checked on raw)',source=r['source'],status_as_written=r['status_as_written'],population_as_written=r['population_as_written'],statement=r['statement_as_written'],raw_check=r['raw_result']+' → '+r['verdict'])
for r in csv.DictReader(open('tomi2_report1_items.tsv'),delimiter='	',quoting=csv.QUOTE_NONE):
    add(item=r['item'],origin_table='tomi2_report1_items.tsv (read; checked on raw)',source=r['source'],status_as_written=r['status_as_written'],population_as_written=r['population_as_written'],statement=r['statement_as_written'],raw_check=r['raw_result']+' → '+r['verdict'])
for r in csv.DictReader(open('tomi2_report3_items.tsv'),delimiter='	',quoting=csv.QUOTE_NONE):
    add(item=r['item'],origin_table='tomi2_report3_items.tsv (read; checked on raw)',source=r['source'],status_as_written=r['status_as_written'],population_as_written=r['population_as_written'],statement=r['statement_as_written'],raw_check=r['raw_result']+' → '+r['verdict'])
for r in csv.DictReader(open('epistemic18_items.tsv'),delimiter='	',quoting=csv.QUOTE_NONE):
    add(item=r['item'],origin_table='epistemic18_items.tsv (read; checked on raw)',source=r['source'],status_as_written=r['status_as_written'],population_as_written=r['population_as_written'],statement=r['statement_as_written'],raw_check=r['raw_result']+' → '+r['verdict'])
for r in csv.DictReader(open('limit_run2_items.tsv'),delimiter='	',quoting=csv.QUOTE_NONE):
    add(item=r['item'],origin_table='limit_run2_items.tsv (read; checked on raw)',source=r['source'],status_as_written=r['status_as_written'],population_as_written=r['population_as_written'],statement=r['statement_as_written'],raw_check=r['raw_result']+' → '+r['verdict'])
for r in csv.DictReader(open('run3b_items.tsv'),delimiter='	',quoting=csv.QUOTE_NONE):
    add(item=r['item'],origin_table='run3b_items.tsv (read; checked on raw)',source=r['source'],status_as_written=r['status_as_written'],population_as_written=r['population_as_written'],statement=r['statement_as_written'],raw_check=r['raw_result']+' → '+r['verdict'])
for r in csv.DictReader(open('briefs_items.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
    add(item=r['item'],origin_table='briefs_items.tsv (read; checked where numeric)',source=r['source'],status_as_written=r['status_as_written'],population_as_written=r['population_as_written'],statement=r['statement_as_written'],raw_check=r['raw_result']+' → '+r['verdict'])
for r in csv.DictReader(open('maps2_items.tsv'),delimiter='	',quoting=csv.QUOTE_NONE):
    add(item=r['item'],origin_table='maps2_items.tsv (read; checked on raw)',source=r['source'],status_as_written=r['status_as_written'],population_as_written=r['population_as_written'],statement=r['statement_as_written'],raw_check=r['raw_result']+' → '+r['verdict'])
for r in csv.DictReader(open('gap_units_v2_items.tsv'),delimiter='	',quoting=csv.QUOTE_NONE):
    add(item=r['item'],origin_table='gap_units_v2_items.tsv (read; checked on raw)',source=r['source'],status_as_written=r['status_as_written'],population_as_written=r['population_as_written'],statement=r['statement_as_written'],raw_check=r['raw_result']+' → '+r['verdict'])
for r in csv.DictReader(open('corrected_research_items.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
    add(item=r['item'],origin_table='corrected_research_items.tsv (read; checked on raw)',source=r['source'],status_as_written=r['status_as_written'],population_as_written=r['population_as_written'],statement=r['statement_as_written'],raw_check=r['raw_result']+' → '+r['verdict'])
for r in csv.DictReader(open('ds01_items.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
    add(item=r['item'],origin_table='ds01_items.tsv (read; checked on raw)',source=r['source'],status_as_written=r['status_as_written'],population_as_written=r['population_as_written'],statement=r['statement_as_written'],raw_check=r['raw_result']+' → '+r['verdict'])
for r in csv.DictReader(open('ds01_catalog_rows.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
    add(item=r['item'],origin_table='ds01_catalog_rows.tsv (secondary catalog of quotes; status = cataloger tag; not checked row by row)',source=r['source']+' ← '+r['cited_file_line'],status_as_written=r['status_as_written'],population_as_written=r['population_as_written'],statement=r['statement_as_written'],raw_check='')
for r in csv.DictReader(open('ds01_discrete_items.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
    add(item=r['item'],origin_table='ds01_discrete_items.tsv (read; checked on raw)',source=r['source'],status_as_written=r['status_as_written'],population_as_written=r['population_as_written'],statement=r['statement_as_written'],raw_check=r['raw_result']+' → '+r['verdict'])
for r in csv.DictReader(open('tables05_items.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
    add(item=r['item'],origin_table='tables05_items.tsv (read; checked on raw)',source=r['source'],status_as_written=r['status_as_written'],population_as_written=r['population_as_written'],statement=r['statement_as_written'],raw_check=r['raw_result']+' → '+r['verdict'])
for r in csv.DictReader(open('pg02_items.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
    add(item=r['item'],origin_table='pg02_items.tsv (read; checked on raw)',source=r['source'],status_as_written=r['status_as_written'],population_as_written=r['population_as_written'],statement=r['statement_as_written'],raw_check=r['raw_result']+' → '+r['verdict'])
for r in csv.DictReader(open('co03_items.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
    add(item=r['item'],origin_table='co03_items.tsv (read; checked on raw)',source=r['source'],status_as_written=r['status_as_written'],population_as_written=r['population_as_written'],statement=r['statement_as_written'],raw_check=r['raw_result']+' → '+r['verdict'])
for r in csv.DictReader(open('co03_catalog_rows.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
    add(item=r['item'],origin_table='co03_catalog_rows.tsv (secondary catalog of quotes; status = cataloger tag; not checked row by row)',source=r['source']+' ← '+r['cited_file_line'],status_as_written=r['status_as_written'],population_as_written=r['population_as_written'],statement=r['statement_as_written'],raw_check='')
for r in csv.DictReader(open('co03p_items.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
    add(item=r['item'],origin_table='co03p_items.tsv (read; checked on raw)',source=r['source'],status_as_written=r['status_as_written'],population_as_written=r['population_as_written'],statement=r['statement_as_written'],raw_check=r['raw_result']+' → '+r['verdict'])
cols=['item','origin_table','source','status_as_written','population_as_written','statement','raw_check']
with open('FULL_LIST.tsv','w') as f:
    f.write('\t'.join(cols)+'\n')
    for o in OUT: f.write('\t'.join(str(o[k]).replace('\t',' ').replace('\n',' ⏎ ') for k in cols)+'\n')
from collections import Counter
print(len(OUT),Counter(o['origin_table'] for o in OUT))
