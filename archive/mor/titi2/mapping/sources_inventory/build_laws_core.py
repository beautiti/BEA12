"""laws_core.tsv: every 'חוק …' / 'הגדרה …' statement and the SH table rows of SYSTEM_MAP_FORMAL §1–§9 (the document that
fixes one symbol per meaning, §0.1), verbatim, with status = the [..] tag on the line exactly as written, population = the
regime/record scope written in the statement (empty = none written). Aliases are only those of SMF §0.1 א.
raw = verify.py checks (run on input rebuilt from jspreadsheet.xlsx, three partitions) whose own description names the law
('named'), or which I matched by description ('mine'). Results from ../decisions/verify_on_raw_{S,R_stated,R_rawmax}.tsv."""
import csv, re, glob
SMF = glob.glob('/tmp/claude-0/s/773924516103/scratchpad/corpus2/b59a05957f*')[0]
L = open(SMF).read().split('\n')
ALIAS = {'ZT1': 'Z1', 'ZT2': 'Z2', 'ZT3': 'Z3', 'ZT4': 'Z4', 'SH1': 'S1', 'SH2': 'S2', 'SH3': 'S3', 'SH4': 'S4', 'SH5': 'S5', 'YC1': 'Y1', 'YC2': 'Y2', 'AP1': 'A1', 'DN1': 'D1'}
CHK = {'ZT1': ('named', 'V014 V015'), 'ZT2': ('mine', 'V020 V021 V022'), 'ZT3': ('named', 'V027'), 'ZT4': ('mine', 'V045 V046 V047 V048 V049 V050'),
       'M1': ('named', 'V070'), 'M2': ('mine', 'V072 V073'), 'M3': ('named', 'V071'), 'M4': ('mine', 'V076 V077 V078 V079 V080'),
       'SH1': ('named', 'V101'), 'SH2': ('named', 'V102'), 'SH3': ('named', 'V103'), 'SH4': ('named', 'V104 V105'), 'SH5': ('mine', 'V005'),
       'YC1': ('mine', 'V070 V071 V076 V078'), 'YC2': ('named', 'V107'), 'AP1': ('mine', 'V050 V051 V052 V053 V054 V057'), 'DN1': ('-', ''),
       'הגדרה 2.2': ('mine', 'V020 V021'), 'הגדרה 2.3': ('mine', 'V023 V024'), 'הגדרה 2.4': ('mine', 'V027'), 'הגדרה 2.5': ('mine', 'V028 V029'),
       'הגדרה 2.6': ('mine', 'V033 V034'), 'הגדרה 2.7': ('mine', 'V047 V048'), 'הגדרה 3.1': ('mine', 'V003 V004'), 'הגדרה 3.2': ('mine', 'V003 V005'),
       'הגדרה 3.3': ('mine', 'V007'), 'הגדרה 4.2': ('mine', 'V081 V082'), 'הגדרה 1.2': ('mine', 'V002')}
def load(f): return {r['V']: r['result'] for r in csv.DictReader(open(f'../decisions/verify_on_raw_{f}.tsv'), delimiter='\t')}
RES = {k: load(k) for k in ('S', 'R_stated', 'R_rawmax')}
POP = re.compile(r'S(?:1[01]|[1-9])(?:\s*,\s*…,\s*S(?:1[01]|[1-9])|\s*[–-]\s*S?(?:1[01]|[1-9]))?|\d{1,2},\d{3}/\d{1,2},\d{3}|בתוך משטר|בכל רשומה|בכל מעבר[^|]*|ב-S11')
out = []
for i in range(163, 353):
    t = L[i]; m = re.match(r'\*\*(חוק (\w+)|הגדרה (\d\.\d))', t); sh = re.match(r'\| (SH\d) \|(.*)', t)
    if not (m or sh): continue
    if sh: key, stmt = sh.group(1), t
    else:
        key = m.group(2) if m.group(1).startswith('חוק') else 'הגדרה ' + m.group(3); stmt = t
        k = i + 1
        while k < len(L) and L[k].strip() and not L[k].startswith('**') and not L[k].startswith('#') and k < i + 14: stmt += ' ⏎ ' + L[k].strip(); k += 1
    tags = re.findall(r'\[[^\[\]]{1,40}\]', t.replace('**', ''))
    if sh: tags = ['[נקבע] ו-[מחושב] (written once above the table, SMF:309, for all SH rows)']
    pop = '; '.join(dict.fromkeys(p.strip() for p in POP.findall(stmt)))
    kind, vs = CHK.get(key, ('-', ''))
    res = ' '.join(f"{v}:{RES['S'].get(v,'?')}/{RES['R_stated'].get(v,'?')}/{RES['R_rawmax'].get(v,'?')}" for v in vs.split())
    out.append(dict(law=key, alias_SMF_0_1=ALIAS.get(key, ''), status_as_written=' '.join(tags) or '(none on line)', population_as_written=pop or '(none written)',
                    source=f'SYSTEM_MAP_FORMAL.md:{i+1}', statement_verbatim=stmt[:900], raw_checks_match=kind, raw_S_Rstated_Rrawmax=res))
w = csv.DictWriter(open('laws_core.tsv', 'w', newline=''), list(out[0]), delimiter='\t', quoting=csv.QUOTE_NONE, escapechar='\\'); w.writeheader(); w.writerows(out)
for o in out: print(o['law'], '|', o['status_as_written'], '|', o['population_as_written'][:40], '|', o['raw_S_Rstated_Rrawmax'][:110])
