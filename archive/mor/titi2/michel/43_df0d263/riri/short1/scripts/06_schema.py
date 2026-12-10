"""Step 6: write spec/schema.json from the inputs and the step-1 inventory (not from any result).
It fixes: the closed label dictionary (all meaning_ids of raw/curated_meanings.tsv + 'לא מסווג'),
every required formula / token / law / number id, the required fields of each record type,
the allowed populations, and the source rule per law kind ([מחושב] needs computational_source
{script, output_file, locator}; [נקבע]/[הגדרה] needs formal_source {tag, source_location})."""
import json, os
from common import DUP, OUT, SPEC, load_formulas, read_tsv, dump

inv = json.load(open(os.path.join(OUT, '01_inventory.json'), encoding='utf-8'))
nums = json.load(open(os.path.join(OUT, '04_numbers.json'), encoding='utf-8'))['numbers']
rows, spec = load_formulas()
closed = sorted({r['meaning_id'] for r in read_tsv(os.path.join(DUP, 'raw', 'curated_meanings.tsv'))})
schema = {
    'closed_label_dictionary': closed + ['לא מסווג'],
    'unclassified_value': 'לא מסווג',
    'allowed_populations': sorted(k for k in spec['population_markers'] if not k.startswith('_')),
    'required_formula_ids': {fid: f['sha256'] for fid, f in inv['formulas'].items()},
    'required_token_ids': {t['token_id']: t['token'] for f in inv['formulas'].values() for t in f['tokens']},
    'required_law_ids': inv['law_ids'],
    'user_declared_formal_laws': inv['user_declared_formal'],
    'required_number_ids': [n['num_id'] for n in nums],
    'law_status': {'[מחושב]': 'computed', '[נקבע]': 'formal', '[הגדרה]': 'formal', '[נקבע]/[הגדרה]': 'formal'},
    'law_source_required_fields': {'computed': ['script', 'output_file', 'locator'], 'formal': ['tag', 'source_location']},
    'record_required_fields': {
        'formula': ['id', 'latex', 'sha256', 'exact_found', 'label', 'population', 'merged_with', 'requested_not_found'],
        'token': ['token_id', 'formula', 'token', 'label', 'population', 'included', 'reason'],
        'law': ['law_id', 'population', 'status', 'source_kind', 'included', 'reason'],
        'number': ['num_id', 'meaning_id', 'population', 'definition', 'computed_value', 'claimed_value', 'claim_location', 'match', 'kind',
                   'script', 'output_file', 'locator'],
        'inventory_io': ['item_id', 'kind', 'included', 'reason'],
    },
    'merge_rule': 'records may be merged only when their keys are bit-identical (formulas: sha256 of the LaTeX bytes)',
}
dump(os.path.join(SPEC, 'schema.json'), schema)
print('schema: labels', len(schema['closed_label_dictionary']), 'formulas', len(schema['required_formula_ids']),
      'tokens', len(schema['required_token_ids']), 'laws', len(schema['required_law_ids']), 'numbers', len(schema['required_number_ids']))
