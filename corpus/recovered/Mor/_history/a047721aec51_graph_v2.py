#!/usr/bin/env python3
"""Method 1, rebuilt (v2). Every column that is read from a source says so; every column that is a mapping choice says so.

Inputs
  ../nodes.tsv                 v1 nodes (statement line + my v1 typing/population/checks/edges)  -> kept ONLY as 'v1 mapping' columns
  idmap.tsv                    v1 id -> v2 id (source tokens; collisions resolved by section qualifier; 'map:' = mapping label)
  new_nodes.tsv                SH1, SH2, SH5, YC1 (§0 laws missing in v1)
  ../../provenance/vcheck_inputs.tsv   per V-check: raw fields / derived (segment, N_A, K) / REC,R06 / none
  <titi3>/robot/06_LAWS_DEFINITIONS_S.md, 04_DECISIONS.md, verify.py (fresh run)

Mechanical columns (read from 06, no judgement)
  section            nearest '## n' / '### n.m' header above the cited line
  tags_line          bracket tags on the cited line  [נקבע] [מחושב …] [חושב] [הכרעת בעלים] [הכרעה] [הוכח] [נגזר] [פתוח] [נוסח הבעלים] [שגוי] [תיקון] [החלטת …] [תעודה] [לא …]
  tags_section       bracket tags on that section header line
  word_label         the word on the cited line: הגדרה / משפט / חוק / למה (first match) — or none
  claim_pop_quote    regime / scope phrases quoted from the cited line, or 'לא צוין בשורה המצוטטת'
  check_named_by     'verify.py' if the V description contains the node's source token; '06' if 06 cites the V id
                     (§16.1 or [B: V…]); otherwise 'mapping (mine)'
  check_pop          regime tokens / scope words in each V description (verify.py), or 'not stated'
  check_inputs       from vcheck_inputs.tsv
  edge support       an edge u -> v is 'quoted' when an alias of u (ALIASES below, all visible) occurs in v's statement
                     text (cited line; for a header line, the section body). Otherwise it goes to edges_recommended.tsv.

Status (Lean Blueprint rule, unchanged; owner's additions 'refuted', 'conditional on P#')
  computed twice: (Q) on quoted edges only, (Q+R) on quoted + recommended edges. Neither is 'the' graph — owner decides.
  type_used = v1 type except where a mechanical source fact contradicts it AND the owner already asked for the change
  (Z4: no [נקבע]; HIST: line is a test plan) -> listed in corrections.tsv. Typing readings are shown side by side.

usage: graph_v2.py <titi3 root>
"""
import csv, re, subprocess, sys, os, collections as co
ROOT = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__)); UP = os.path.dirname(HERE)
FILES = {'06': 'robot/06_LAWS_DEFINITIONS_S.md', '04': 'robot/04_DECISIONS.md'}
SRC = {k: open(os.path.join(ROOT, v), encoding='utf-8').read().split('\n') for k, v in FILES.items()}
rd = lambda p: list(csv.DictReader(open(p, encoding='utf-8'), delimiter='\t'))
sp = lambda s: [u for u in (s or '').split(',') if u]

idm = {r['old_id']: r for r in rd(os.path.join(HERE, 'idmap.tsv'))}
v1 = rd(os.path.join(UP, 'nodes.tsv')) + rd(os.path.join(HERE, 'new_nodes.tsv'))
NEW = lambda o: idm[o]['new_id']
assert len({r['new_id'] for r in idm.values()}) == len(idm), 'duplicate v2 ids'

# ---------------------------------------------------------------- mechanical reads from 06
HDR = re.compile(r'^(#{2,3}) (\d+(?:\.\d+)?[א-ת]?)\b')
def section(file, line):
    if file != '06': return '04'
    for i in range(line, 0, -1):
        m = HDR.match(SRC['06'][i - 1])
        if m: return m.group(2), i
    return '?', 0
TAGW = ('נקבע', 'מחושב', 'חושב', 'הכרעת', 'הכרעה', 'הוכח', 'נגזר', 'פתוח', 'נוסח', 'שגוי', 'תיקון', 'החלטת', 'תעודה', 'לא')
def tags(s): return [t for t in re.findall(r'\[([^\]\[]{1,80})\]', s) if re.split(r'[ ;,:]', t.strip())[0] in TAGW]
def body(file, line):
    s = SRC[file][line - 1]
    if file == '06' and HDR.match(s):                      # header -> section body up to next header
        out = [s]
        for t in SRC[file][line:]:
            if HDR.match(t) or t.startswith('## '): break
            out.append(t)
        return '\n'.join(out)
    return s
POPRX = [r'בכל (?:רשומה|מעבר|המערכת|משטר|הרשומות|זוג)[^|.;]{0,25}', r'(?:כל הרשומות|כל המערכת|לכל זוג)',
         r'\{S\d+, …, S\d+\}', r'(?:במשטרים |ב-)?S\d+\s?(?:\.\.|–|-)\s?S\d+', r'ב-S\d+(?![\d–])', r'בתוך משטר[^|.;]{0,10}', r'S1–S7 בלבד']
def popq(s):
    q = []
    for rx in POPRX:
        for m in re.finditer(rx, s):
            if m.group(0) not in q: q.append(m.group(0).strip())
    return ' | '.join(q) if q else 'לא צוין בשורה המצוטטת'
def word_label(s):
    m = re.search(r'(הגדרה \d+\.\d+|משפט[^ ]* ?[^ ]*|חוק|למה)', s)
    return m.group(1) if m else ''

# ---------------------------------------------------------------- verify.py fresh run + descriptions
vout = subprocess.run([sys.executable, 'verify.py'], cwd=os.path.join(ROOT, 'robot'), capture_output=True, text=True, timeout=900).stdout
VR, VD = {}, {}
for l in vout.splitlines():
    m = re.match(r'^(V\d+[a-z]?) \| (.*?) \| .* \| (PASS|FAIL)\s*$', l)
    if m: VR[m.group(1)] = m.group(3); VD[m.group(1)] = m.group(2)
VIN = {r['V']: r for r in rd(os.path.join(UP, '..', 'provenance', 'vcheck_inputs.tsv'))}
CITED06 = {}
for i, s in enumerate(SRC['06'], 1):
    for m in re.finditer(r'(?<![A-Za-z0-9])V(\d{3}[a-z]?)(?:–V(\d{3}[a-z]?))?', s):
        CITED06.setdefault('V' + m.group(1), []).append(i)
        if m.group(2): CITED06.setdefault('V' + m.group(2), []).append(i)
def vpop(v):
    d = re.sub(r'^(?:S\d|M\d|Y\d|Z\d|SH\d)(?:/\w+)?: ', '', VD.get(v, ''))   # leading law name ('S3: …') is not a regime
    toks = re.findall(r'\bS\d+(?:-S\d+)?\b', d)
    words = [w for w in ('all records', 'transitions inside regime', 'whole system', 'every', 'example') if w in d]
    if not words and re.search(r'\ball\b', d): words = ['all']
    if 'type I regimes' in d: words.append('type I regimes (K=N_A; V007 lists type II = S2,S9,S10,S11)')
    return ','.join(toks + words) or 'not stated'

# ---------------------------------------------------------------- aliases used for edge support (visible, editable)
ALIASES = {
 't@3.1': [r'(?<![A-Za-z_])t(?:_\{?n|\)| ↦|\(| =)', r't = ordinal', r'הזמן'], 'φ@3.2': [r'φ', r'\bphi\b'],
 'ZT1': [r'\bZ1\b', r'ZT1'], 'ZT2': [r'\bZ2\b', r'ZT2', r'משבצ'], 'ZT3': [r'\bZ3\b', r'ZT3'], 'ZT4': [r'\bZ4\b', r'ZT4'],
 'Def2.2@3.5': [r'הגדרה 2\.2', r'מוזז', r'נומינלי'], 'Def2.5@3.8': [r'הגדרה 2\.5', r'שבוע'], 'Def2.6@3.9': [r'הגדרה 2\.6', r'מחלק'],
 'r@4': [r'(?<![A-Za-z_])r\(t', r'r → r′', r'(?<![A-Za-z_])r′', r'משטר', r'\bS\d+\b', r'N_A', r'K_r'],
 's_n@5': [r's_n', r'x_n', r'C_n', r'x_k', r'\(x,\s?C\)', r'x₄', r'Δx', r'Δg', r'Δm', r'\bz\b'],
 'M1': [r'\bM1\b', r'M1–M4'], 'M2': [r'\bM2\b', r'M1–M4', r'Hol', r'חורי'], 'M3': [r'\bM3\b', r'M1–M4'], 'M4': [r'\bM4\b', r'M1–M4', r'C ≤ x₄'],
 'Ω_r@5.6': [r'Ω'], 'SH1': [r'\bS1\b', r'SH1'], 'SH2': [r'\bS2\b', r'SH2'], 'SH3': [r'\bS3\b', r'SH3'], 'SH4': [r'\bS4\b', r'SH4'], 'SH5': [r'\bS5\b', r'SH5'],
 'YC1': [r'\bY1\b', r'YC1'], 'YC2': [r'\bY2\b', r'YC2'], 'AP1': [r'\bA1\b(?![ab])', r'AP1', r'איפוס'],
 'D-1@04': [r'D-1'], 'A1a': [r'A1a', r'איפוס זיכרון', r'beg\(n\)'], 'A1b': [r'A1b'],
 'H_n@10.1': [r'H_n'], 'DN1': [r'\bD1\b', r'DN1', r'Γ', r'Θ'], 'L2@10.3': [r'\bL2\b'], 'L3@10.3': [r'\bL3\b'],
 'map:NEG@10.4': [r'שלילה', r'נשלל'], 'N23@10.4': [r'N23'], 'L_max@10.5': [r'L_max'], 'map:MEMS11@9.2': [r'8 בלוקים', r'בלוקי זיכרון', r'בלוק'],
 'N18@10.8': [r'N18'], 'map:BLK16@9.2': [r'16'], 'map:SEG26@9.2': [r'26'], 'map:HIST@10.7': [r'S\(H_n\)'],
}
for p in ('P1', 'P2', 'P3', 'P5', 'P6', 'P9', 'P10', 'P11', 'P12', 'P13', 'P15'): ALIASES[p + '@15'] = [r'(?<![A-Za-z0-9])' + p + r'(?![0-9])']
for i in range(1, 24): ALIASES[f'E{i}@14/fix'] = [r'(?<![A-Za-z0-9])E' + str(i) + r'(?![0-9])']
ALIASES['E18@14/fix'] += [r'החלטת בעלים']
def support(u, vtext):
    for rx in ALIASES.get(u, []):
        m = re.search(rx, vtext)
        if m:
            k = m.start(); return vtext[max(0, k - 35):m.end() + 35].replace('\n', ' ').replace('\t', ' ').strip()
    return ''

# ---------------------------------------------------------------- build v2 rows
rows, edges_q, edges_r = [], [], []
for n in v1:
    o = n['id']; i = NEW(o); f = n['file']; ln = int(n['line'])
    s = SRC[f][ln - 1]; assert n['anchor'] in s, (o, n['anchor'])
    sec, hl = section(f, ln) if f == '06' else ('04', 0)
    hdr = SRC['06'][hl - 1] if f == '06' and hl else ''
    in14 = f == '06' and 990 <= ln <= 1030; in15 = f == '06' and 1033 <= ln <= 1052
    vtext = body(f, ln)
    tl = tags(vtext)                                              # cited line; for a header node: the whole section body
    par_h = []
    if f == '06':
        got3 = HDR.match(s) is not None and s.startswith('### ')  # a '### ' node is its own nearest sub-header
        for j in range(ln - 1, 0, -1):                           # enclosing headers: nearest '### n.m' (if not the line itself) and '## n'
            t = SRC['06'][j - 1]
            if t.startswith('### ') and not got3: par_h.append(t); got3 = True
            if t.startswith('## '):
                if j != ln: par_h.append(t)
                break
    ts = [x for h in par_h for x in tags(h)]
    allt = ' '.join(tl + ts)
    cited_here = sorted({'V' + m for m in re.findall(r'(?<![A-Za-z0-9])V(\d{3}[a-z]?)', vtext)})
    # --- mechanical source type (no rule of mine: just what the source tags/table say)
    if in15: tsrc = 'open decision (§15 table)'
    elif in14: tsrc = 'erratum: ' + ('correction column' if o.endswith('c') else 'wrong-claim column') + ' (§14 table)'
    else:
        parts = []
        if re.search(r'הכרעת|הכרעה|החלטת', allt): parts.append('decision tag')
        if 'נקבע' in allt: parts.append('[נקבע]')
        if re.search(r'מחושב|חושב', allt): parts.append('computed tag')
        if 'הוכח' in allt: parts.append('[הוכח]')
        if 'נגזר' in allt: parts.append('[נגזר]')
        if 'נוסח' in allt: parts.append('[נוסח הבעלים]')
        tsrc = ' + '.join(parts) or 'no tag in source'
    # --- readings side by side (owner's rules of 2026-12-05 quoted; owner decides between A and B)
    rA = rB = ''
    if '[נקבע]' in tsrc:
        rA = 'envelope law -> needs proof (owner rule: [נקבע] law of §0)'
        rB = 'computational definition -> no proof needed (owner rule: computational [נקבע])'
    elif 'decision tag' in tsrc: rA = 'decision -> needs proof (owner rule 2026-12-05)'
    tused = n['type']
    if o.endswith('c') and in14 and tused == 'decision': tused = 'result'      # E18c: see corrections.tsv
    corr = ''
    if o == 'Z4': tused, corr = 'result', 'Z4: v1 type envelope; section has only [מחושב]/[חושב], no [נקבע] -> computed result'
    if o == 'HIST': tused, corr = 'result', 'HIST: v1 type definition; line 749 is a test plan ("בודקים"), no tag -> not a definition'
    if o == 'E18c': corr = 'E18c: v1 type decision; §14 table row -> erratum correction column (text says "החלטת בעלים", no bracket tag)'
    for kind in ('uses_statement', 'uses_proof'):
        for u in sp(n.get(kind)):
            nu = NEW(u); q = support(nu, vtext)
            (edges_q if q else edges_r).append({'from': nu, 'to': i, 'kind': kind, 'quote': q,
                                               'why_recommended': '' if q else 'no alias of the parent found in the statement text'})
    chk = sp(n['checks']); ref = sp(n['refuted_by'])
    if o == 'M4':
        chk.append('V078')
        corr = 'M4: V078 (type I regimes: C in x = 0) added; it covers the type-I part of §5.5 that V076/V077 (type II only) do not'
    tok = idm[o]['src_token'].split('≡')[0].split(' ')[0]
    named = []
    for v in chk + ref:
        b = []
        if tok not in ('—',) and re.search(r'(?<![A-Za-z0-9])' + re.escape(tok) + r'(?![0-9])', VD.get(v, '')): b.append('verify.py')
        if v in CITED06: b.append('06:' + '/'.join(map(str, CITED06[v][:3])))
        named.append(f"{v}={'+'.join(b) or 'mapping (mine)'}")
    cin = []
    for v in chk + ref:
        r = VIN.get(v, {}); cin.append(f"{v}:{r.get('class', '?')}[{r.get('raw_fields', '')}|{r.get('derived_params', '')}|{r.get('other_files', '')}]")
    cls = {VIN.get(v, {}).get('class', '?') for v in chk + ref}
    rawst = ('no V-check' if not cls else
             'reads no data (constants in code)' if cls == {'none'} else
             'depends on derived segment/N_A/K (structural_breaks BIC; not in raw xlsx)' if 'derived' in cls else
             'raw fields only (verified vs xlsx, check_raw.py)' if cls <= {'raw_only', 'none'} else
             'uses REC/R06 file' + (' + raw fields' if 'raw_only' in cls else ''))
    rows.append(dict(id=i, v1_id=o, src_token=idm[o]['src_token'], id_kind=idm[o]['id_kind'], file=FILES[f], line=ln, section=sec,
                     tags_line=' '.join(f'[{t}]' for t in tl), tags_section=' '.join(f'[{t}]' for t in ts), word_label=word_label(s),
                     type_source=tsrc, reading_A=rA, reading_B=rB, type_v1=n['type'], type_used=tused,
                     claim_pop_quote=popq(re.sub(r'\[[^\]]*\]', '', vtext)), evidence_in_source_tag=' '.join(t for t in tl if re.match(r'(מחושב|חושב)', t)), checks_cited_in_06_text=','.join(cited_here), pop_v1_mapping=n['pop'],
                     checks=','.join(chk), refuted_by=','.join(ref), check_named_by=' '.join(named),
                     check_pop=' '.join(f'{v}:{vpop(v)}' for v in chk + ref), check_inputs=' '.join(cin), raw_status=rawst,
                     correction=corr, title=n['title'], statement=s.strip()[:300]))
N = {r['id']: r for r in rows}

# ---------------------------------------------------------------- Blueprint status, two edge sets
def status(edges):
    par = co.defaultdict(list)
    for e in edges: par[e['to']].append(e)
    order, st = [], {}
    def visit(i, path=()):
        if st.get(i) == 2: return
        assert st.get(i) != 1, 'cycle ' + '->'.join(path + (i,))
        st[i] = 1
        for e in par[i]: visit(e['from'], path + (i,))
        st[i] = 2; order.append(i)
    for i in N: visit(i)
    S = {}
    for i in order:
        r = N[i]; t = r['type_used']
        nr = t == 'open'
        pr = t in ('result', 'decision', 'envelope') and bool(r['checks']) and all(VR[c] == 'PASS' for c in sp(r['checks']))
        rf = bool(r['refuted_by']) and all(VR[c] == 'PASS' for c in sp(r['refuted_by']))
        anc = set()
        for e in par[i]: anc |= {e['from']} | S[e['from']]['anc']
        S[i] = dict(notready=nr, stated=not nr, proved=pr, refuted=rf, anc=anc,
                    can_state=all(not N[e['from']]['type_used'] == 'open' for e in par[i] if e['kind'] == 'uses_statement') and not nr,
                    can_prove=all(not N[e['from']]['type_used'] == 'open' for e in par[i]))
    for i in order:
        a = S[i]['anc']
        S[i]['fully_proved'] = all(S[x]['proved'] or N[x]['type_used'] == 'definition' for x in a | {i})
        S[i]['cond'] = sorted(x for x in a if S[x]['notready'])
    return S, order
SQ, order = status(edges_q)
SR, _ = status(edges_q + edges_r)
yn = lambda b: 'yes' if b else 'no'
def regset(text):
    """regime tokens in a text -> set of ints; ranges 'Sa–Sb', 'Sa..Sb', 'Sa-Sb', '{Sa, …, Sb}' expanded"""
    out = set()
    for a, b in re.findall(r'S(\d+)\s?(?:\.\.|–|-|, …, )\s?S(\d+)', text): out |= set(range(int(a), int(b) + 1))
    out |= {int(x) for x in re.findall(r'(?<![A-Za-z])S(\d+)(?![0-9])', text)}
    return out
def coverage(r):
    """text heuristic only (recommendation): regimes named in the claim text vs regimes named in the V descriptions"""
    if not r['checks']: return 'no check'
    cp = r['claim_pop_quote']; ck = r['check_pop']
    rc = regset(cp); rk = regset(ck); kall = bool(re.search(r'all records|transitions inside regime|whole system|every|:all\b', ck))
    if 'type I regimes' in ck: rk |= {1, 3, 4, 5, 6, 7, 8}   # complement of V007's type-II list S2,S9,S10,S11 (verify.py output)
    if cp.startswith('לא צוין') and not rc: return 'undetermined (claim population not stated on the line)'
    if not rc: rc = set(range(1, 12))                     # general claim ('בכל רשומה', 'לכל זוג', …)
    if kall: rk = set(range(1, 12))
    if not rk: return 'undetermined (check descriptions name no population)'
    miss = sorted(rc - rk)
    return 'covers named regimes' if not miss else 'PARTIAL: claim regimes not named by any check: ' + ','.join(f'S{m}' for m in miss)
for r in rows:
    r['coverage'] = coverage(r)
    for tag, S in (('Q', SQ), ('QR', SR)):
        s = S[r['id']]
        for k in ('stated', 'can_state', 'notready', 'proved', 'can_prove', 'fully_proved', 'refuted'): r[f'{k}_{tag}'] = yn(s[k])
        r[f'conditional_{tag}'] = ','.join(s['cond'])

# ---------------------------------------------------------------- outputs
cols = list(rows[0].keys())
with open(os.path.join(HERE, 'nodes_v2.tsv'), 'w', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, cols, delimiter='\t', lineterminator='\n'); w.writeheader(); [w.writerow(N[i]) for i in order]
for name, E in (('edges_quoted.tsv', edges_q), ('edges_recommended.tsv', edges_r)):
    with open(os.path.join(HERE, name), 'w', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, ['from', 'to', 'kind', 'quote', 'why_recommended'], delimiter='\t', lineterminator='\n'); w.writeheader(); w.writerows(E)
with open(os.path.join(HERE, 'corrections.tsv'), 'w', encoding='utf-8') as fh:
    w = csv.writer(fh, delimiter='\t', lineterminator='\n'); w.writerow(['id', 'correction', 'checked_against'])
    for r in rows:
        if r['correction']: w.writerow([r['id'], r['correction'], f"{r['file']}:{r['line']} (source text, mechanical tag read)"])

def color(r, S):
    s = S[r['id']]
    if s['refuted']: return '#FF6060'
    if r['type_used'] == 'definition': return '#B0ECA3'
    if s['fully_proved']: return '#1CAC78'
    if s['proved']: return '#9CEC8B'
    if s['can_prove']: return '#A3D6FF'
    return 'white'
for tag, S, E in (('Q', SQ, edges_q), ('QR', SR, edges_q + edges_r)):
    d = ['digraph G {', 'rankdir=LR; node [fontname="DejaVu Sans", fontsize=10];']
    for i in order:
        r = N[i]; s = S[i]
        shape = {'definition': 'box', 'decision': 'hexagon', 'envelope': 'house', 'open': 'octagon'}.get(r['type_used'], 'ellipse')
        lab = f"{i}\\n{r['type_source']}" + (f"\\nמותנה ב: {','.join(s['cond'])}" if s['cond'] else '')
        d.append(f'"{i}" [label="{lab}", shape={shape}, style="filled{",dashed" if s["cond"] else ""}", fillcolor="{color(r, S)}", '
                 f'color="{"#FFAA33" if s["notready"] else "green"}", penwidth=2];')
    for e in E:
        rec = e in edges_r
        d.append(f'"{e["from"]}" -> "{e["to"]}" [style={"dotted" if rec else ("dashed" if e["kind"] == "uses_statement" else "solid")}{", color=gray" if rec else ""}];')
    d.append('}')
    open(os.path.join(HERE, f'graph_{tag}.dot'), 'w', encoding='utf-8').write('\n'.join(d))
    subprocess.run(f'unflatten -l 3 -f -c 6 graph_{tag}.dot | dot -Tsvg -o graph_{tag}.svg', shell=True, cwd=HERE, check=True)

print('nodes', len(rows), ' edges quoted', len(edges_q), ' recommended', len(edges_r), ' verify FAIL', sum(v == 'FAIL' for v in VR.values()))
for tag, S in (('Q', SQ), ('Q+R', SR)):
    print(tag, {k: sum(S[i][k] for i in N) for k in ('proved', 'fully_proved', 'refuted')}, 'conditional', sum(bool(S[i]['cond']) for i in N))
print('type_source:', dict(co.Counter(r['type_source'] for r in rows)))
print('coverage:', dict(co.Counter(r['coverage'].split(':')[0] for r in rows)))
print('raw_status:', dict(co.Counter(r['raw_status'] for r in rows)))
