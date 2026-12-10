"""Translate graph v2 nodes into decision rows, using only computed facts:
  - verify_on_raw_{S,R_stated,R_rawmax}.tsv : verify.py run on input built here directly from the raw xlsx
  - ../provenance/vcheck_inputs.tsv          : which inputs each check reads (static analysis)
  - ../depgraph/v2/nodes_v2.tsv              : node, source tag, checks, 24-variant result
The label (column 'decision') is a fixed composite of these facts; the rule that composes it is written in LABELS below,
is mine, and is shown in full so it can be replaced."""
import csv, collections as co
def tsv(p): return list(csv.DictReader(open(p), delimiter='\t'))
run = {p: {r['V']: r['result'] for r in tsv(f'verify_on_raw_{p}.tsv') if r['V'].startswith('V')} for p in ('S', 'R_stated', 'R_rawmax')}
vin = {r['V']: r for r in tsv('../provenance/vcheck_inputs.tsv')}
nodes = tsv('../depgraph/v2/nodes_v2.tsv')
LABELS = {
 'RAW_BOTH':   'מאומת על הגולמי בשתי החלוקות (S1–S11 של 06 §3.2, וגם R1–R9 של stage1)',
 'RAW_S_ONLY': 'מאומת על הגולמי בחלוקת S1–S11 בלבד; בחלוקת R1–R9 הבדיקה נכשלת או לא רצה',
 'NO_DATA':    'הבדיקה עוברת אבל לא קוראת נתונים (קבועים בלבד) — אין כאן אימות על הגולמי',
 'REFUTED':    'מופרך: 06 מסמן שגיאה, ובדיקת ההפרכה עוברת על קלט שנבנה מהגולמי',
 'NO_CHECK':   'אין בדיקה — מה שקובע הוא תג המקור',
}
out = []
for n in nodes:
    ch = [c for c in n['checks'].replace(';', ',').replace(' ', ',').split(',') if c.startswith('V')]
    rf = [c for c in n['refuted_by'].replace(';', ',').replace(' ', ',').split(',') if c.startswith('V')]
    allc = ch + rf
    cls = sorted({vin[c]['class'] for c in allc if c in vin})
    der = sorted({p for c in allc if c in vin for p in vin[c]['derived_params'].split(',') if p})
    fil = sorted({p for c in allc if c in vin for p in vin[c]['other_files'].split(',') if p})
    res = {p: co.Counter(run[p].get(c, 'MISSING') for c in allc) for p in run}
    s_ok = allc and res['S'].get('PASS', 0) == len(allc)
    r_ok = allc and all(res[p].get('PASS', 0) == len(allc) for p in ('R_stated', 'R_rawmax'))
    if n['refuted_across_variants'].startswith('yes') and rf and s_ok: lab = 'REFUTED'
    elif not allc: lab = 'NO_CHECK'
    elif cls == ['none']: lab = 'NO_DATA'
    elif s_ok and r_ok: lab = 'RAW_BOTH'
    elif s_ok: lab = 'RAW_S_ONLY'
    else: lab = 'S_FAIL'
    fmt = lambda c: ' '.join(f'{k}:{v}' for k, v in sorted(c.items()))
    out.append(dict(id=n['id'], title=n['title'][:70], source_tags=n['tags_line'] or n['tags_section'], source_tag_meaning=n['source_tag_meaning'][:90],
        checks=','.join(ch), refuted_by=','.join(rf), input_class=','.join(cls), derived_params=','.join(der), other_files=','.join(fil),
        on_raw_S=fmt(res['S']), on_raw_R_stated=fmt(res['R_stated']), on_raw_R_rawmax=fmt(res['R_rawmax']),
        proved_24=n['proved_across_variants'], proved_depends_on=n['proved_depends_on'], refuted_24=n['refuted_across_variants'],
        decision_code=lab, decision=LABELS.get(lab, 'נכשל על הגולמי בחלוקת S1–S11')))
with open('decisions.tsv', 'w', newline='') as f:
    w = csv.DictWriter(f, list(out[0]), delimiter='\t'); w.writeheader(); w.writerows(out)
c = co.Counter(o['decision_code'] for o in out)
print(c)
for k in ['RAW_BOTH', 'RAW_S_ONLY', 'NO_DATA', 'REFUTED', 'S_FAIL']:
    print(k, [o['id'] for o in out if o['decision_code'] == k])
print('NO_CHECK by source tag:', co.Counter((o['source_tags'] or '(none)') for o in out if o['decision_code'] == 'NO_CHECK'))
