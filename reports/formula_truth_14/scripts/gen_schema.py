#!/usr/bin/env python3
"""Writes ../SCHEMA.json from the INPUTS only (truth_v2 SCHEMA.json + INVENTORY.tsv + formulas.json), never from the outputs."""
import csv, io, json, os, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
csv.field_size_limit(10 ** 9)
Z = zipfile.ZipFile(os.path.join(ROOT, 'inputs', 'truth_v2_all.zip'))
V2 = json.loads(Z.read('truth_v2/SCHEMA.json'))
INV = list(csv.DictReader(io.StringIO(Z.read('truth_v2/INVENTORY.tsv').decode('utf-8')), delimiter='\t'))
CFG = json.load(open(os.path.join(HERE, 'formulas.json'), encoding='utf-8'))
S = {
    'schema_version': 'formula_truth_14/v1',
    'derived_from': 'truth_v2/SCHEMA.json (label_enum, sm_tags_for_differences, law_basis_enum, populations) + truth_v2/INVENTORY.tsv (ids) + scripts/formulas.json',
    'label_enum': V2['label_enum'],
    'law_basis_enum': V2['law_basis_enum'],
    'law_basis_computed': '[מחושב]',
    'law_basis_formal': ['[נקבע]', '[הגדרה]'],
    'diff_tag_enum': V2['sm_tags_for_differences'],
    'population_main': ['POP-ALL'] + [f'POP-S{k}' for k in range(1, 12)],
    'population_separate': ['POP-Z1966', 'GRP-S9-S7-S2'],
    'population_n': {k: v['n'] for k, v in V2['populations'].items()},
    'required_formula_ids': [f['id'] for f in CFG['formulas']],
    'required_inventory_ids': [r['id'] for r in INV],
    'included_enum': ['נכלל', 'לא נכלל'],
    'label_rule_regex_prefix': '^[^:]+:\\s*(?:חוק|אילוץ|דטרמיניסטי)',
    'truth_row_required_fields': ['formula_id', 'id', 'label', 'test', 'claim', 'population', 'population_predicate', 'population_n',
                                  'hold', 'n', 'equal_to_truth_v2', 'full', 'law_basis', 'computational_source', 'merge_key', 'stage'],
    'conditional': {
        'law_basis == [מחושב]': 'computational_source = {script, output_file, locator}; שלושתם לא ריקים; script ו-output_file קיימים; ה-locator (test=…, population=…) מצביע על שורה קיימת ב-output_file שה-hold/n שלה שווים לשורה',
        'law_basis ∈ {[נקבע], [הגדרה]}': 'formal_source = {repo, ref, path, line, tag, quote}; tag == law_basis; quote מכיל את tag; computational_source לא נדרש ולא נדחה בהיעדרו. נכלל רק אם quote_found_locally == כן (ביט-בביט)',
        'TRUTH_ROWS': 'population ∈ population_main; full == כן; equal_to_truth_v2 == כן; hold == n',
        'separate populations': 'אסור שיופיעו ב-05_TRUTH_ROWS.tsv, ב-05b_PARTIAL_ROWS.tsv, ב-by_population/ או ב-TRUTH_14.md',
        'merge': 'אין שני merge_key זהים עם ערך (hold, n) שונה',
        'ledger': 'כל מזהה ב-required_inventory_ids וכל מזהה ב-required_formula_ids מופיע ב-08_LEDGER_IN_OUT.tsv בדיוק פעם אחת, עם included ∈ included_enum וסיבה לא ריקה',
    },
}
json.dump(S, open(os.path.join(ROOT, 'SCHEMA.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('schema OK', len(S['required_inventory_ids']), 'inventory ids,', len(S['required_formula_ids']), 'formula ids')
