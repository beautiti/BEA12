r"""Duplicate labels/tokens for one concept — built ONLY from the 5 uploaded files (no repository, no new computation on data).
Inputs: ALL_TOKENS_occurrences.tsv, ALL_TOKENS_definitions.tsv, ALL_TOKENS.md (all_tokens.py / build_doc.py = their generators).
R1 declared synonyms   : rows of robot/06 quoted in the inputs that put two notations of one concept side by side
                          (§1.1 two-system table; first cell with '≡' or ' / '; §1.4 table: 06 symbol | meaning | titi2 symbol).
R2 split base symbols  : base symbols that the extractor keeps apart although they differ only in encoding
                          (font macro name, \mathrm vs \operatorname, LaTeX vs Unicode code, hyphen vs minus, spaces, letter case).
R3 variant spellings   : inside one base symbol, variants that differ only in encoding (Unicode sub/superscript vs _ / ^,
                          braces, hyphen vs minus, spaces, prime vs apostrophe).
R4 homonyms            : one label used for several concepts, as stated in 06 itself (line 'הקשר קובע', §1.4 third column).
Normalisation rules are MINE and are printed in SUMMARY.md."""
import csv, re, collections, sys, os
csv.field_size_limit(10**9)
U = sys.argv[1]; OUT = sys.argv[2]
f_occ, f_def, f_md = (os.path.join(U, n) for n in ('e5e5a23d-ALL_TOKENS_occurrences.tsv', 'dea0d33e-ALL_TOKENS_definitions.tsv', '70236ecb-ALL_TOKENS.md'))
occ = list(csv.DictReader(open(f_occ, encoding='utf-8'), delimiter='\t'))
DEF = list(csv.reader(open(f_def, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE, escapechar='\\'))[1:]
MD = open(f_md, encoding='utf-8').read().split('\n')
def variants(row):
    out = {}
    for it in row['variants_by_count'].split('; '):
        if '×' in it:
            v, n = it.rsplit('×', 1)
            if n.isdigit(): out[v] = int(n)
    return out
V = {r['base_symbol']: variants(r) for r in occ}
OCC = {r['base_symbol']: int(r['occurrences']) for r in occ}
SPELL = collections.Counter()
for b, vs in V.items():
    for v, n in vs.items(): SPELL[v] += n
def w(name, head, rows):
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f:
        wr = csv.writer(f, delimiter='\t', lineterminator='\n'); wr.writerow(head); wr.writerows(rows)
cells = lambda l: [c.strip().strip('*').strip().replace('‏', '') for c in l.strip().strip('|').split('|')]
# ---------------------------------------------------------------- R1
rows06 = {}
for r in DEF:
    if '06_LAWS_DEFINITIONS_S.md' in r[3] and r[5].lstrip().startswith('|'):
        rows06.setdefault(r[5], (r[3].split(' (+')[0], int(r[4])))
for l in MD:
    m = re.match(r'\s*- 06:(\d+): (\|.*)$', l)
    if m: rows06.setdefault(m.group(2), ('robot/06 (as quoted in ALL_TOKENS.md)', int(m.group(1))))
def split0(s):
    out, d, cur = [], 0, ''
    for ch in s:
        if ch in '({[': d += 1
        if ch in ')}]': d -= 1
        if ch in ',;' and d == 0: out.append(cur.strip()); cur = ''
        else: cur += ch
    return [p for p in out + [cur.strip()] if p]
def expand(p):
    p = re.sub(r'\s*\((כחוקים|שכבה|חבורות|תמונה)\)', '', p).strip()
    m = re.fullmatch(r'([A-Z]{1,2})(\d)–[A-Z]{1,2}(\d)', p)
    return [f'{m.group(1)}{i}' for i in range(int(m.group(2)), int(m.group(3)) + 1)] if m else [p]
def cnt(sym):
    parts = [q for p in split0(sym) for q in expand(p)]
    return '; '.join(f'{p}×{SPELL[p]}' for p in parts)
R1 = []
for t, (src, ln) in sorted(rows06.items(), key=lambda kv: kv[1][1]):
    c = cells(t)
    if len(c) >= 2 and c[0] == 'C' and 'Abc' in c[1] and ln < 260:
        R1.append(['§2 raw-data column name', 'C', c[1].strip('`'), c[2][:120] if len(c) > 2 else '', cnt('C'), cnt(c[1].strip('`')), src, ln, t[:300]])
    elif ln < 100 and len(c) == 3 and re.fullmatch(r'(Z1–Z4|M1–M4|S1–S5.*|Y1–Y2|A1|D1|Γ|T \(שכבה\)|Q, W, E, R, T, Y|H_\{r,k\}.*|L_\{r,k\}.*|b\(n\)|S \(תמונה\).*|A_j.*|D_j|D₇.*|S_7.*|δs.*)', c[0]):
        R1.append(['§1.1 two-system table', c[0], c[1], c[2], cnt(c[0]), cnt(c[1]), src, ln, t[:300]])
    elif len(c) >= 2 and len(c[0]) <= 25 and re.search(r'≡| / ', c[0]) and '(mod' not in c[0]:
        a, b = re.split(r'\s*≡\s*|\s+/\s+', c[0], maxsplit=1)
        R1.append(['first cell with ≡ or /', a, b, c[1][:120], cnt(a), cnt(b), src, ln, t[:300]])
    elif len(c) == 3 and 180 <= ln <= 240 and c[2] not in ('—', '-', '') and len(c[2]) <= 24:
        R1.append(['§1.4: 06 symbol vs titi2 symbol', c[0], c[2], c[1][:120], cnt(c[0]), cnt(c[2]), src, ln, t[:300]])
seen = set(); R1u = []
for r in R1:
    k = (r[0], r[1], r[2])
    if k not in seen: seen.add(k); R1u.append(r)
w('R1_declared_synonyms.tsv', ['kind', 'notation_A', 'notation_B', 'concept (06 text)', 'occurrences_A', 'occurrences_B', 'file', 'line', 'line_text'], R1u)
# corpus-wide '≡' between two law/notation codes (not congruences)
CODES = r'(?:[A-Z]{1,2}\d–[A-Z]{1,2}\d|Z\d|ZT\d|M\d|S\d|SH\d|Y\d|YC\d|A1|AP1|D1|DN1|Γ|Θ|[A-Z]\d–[A-Z]\d|[A-Z]{1,2}\d–[A-Z]{1,2}\d|δg|Δg|δs|Δs|beg\(n\)|b\(n\))'
eq = collections.defaultdict(lambda: [0, None])
for r in DEF:
    for a, b in re.findall(r'(?<![\w])(' + CODES + r')\s*≡\s*(' + CODES + r')(?![\w])', r[5]):
        if a != b:
            e = eq[(a, b)]; e[0] += 1; e[1] = e[1] or (r[3].split(' (+')[0], r[4], r[5][:240])
w('R1b_equivalence_statements_corpus.tsv', ['A', 'B', 'definition_lines_with_A≡B', 'first_file', 'line', 'line_text'],
  [[a, b, n, *ex] for (a, b), (n, ex) in sorted(eq.items(), key=lambda kv: -kv[1][0])])
# ---------------------------------------------------------------- R2
FAM = {'bb': 'bb', 'mathbb': 'bb', 'cal': 'cal', 'mathcal': 'cal', 'mathscr': 'cal', 'mathrm': 'rm', 'operatorname': 'rm', 'frak': 'frak', 'mathfrak': 'frak', 'math': 'math'}
def nbase(b):
    m = re.fullmatch(r'(.+?) \((\w+)\)', b)
    if m:
        s, fam = m.group(1), FAM.get(m.group(2), m.group(2))
        if fam == 'rm' and s in ('SH', 'AP'): return s + '#'          # \mathrm{SH}_1 = SH1 (law code)
        if fam == 'rm': return s                                       # \mathrm{rank} = rank operator
        return f'{s} ({fam})'
    return b.replace('−', '-').replace(' ', '').lower() if '_' in b else b
G2 = collections.defaultdict(list)
for b in OCC: G2[nbase(b)].append(b)
R2 = []
for k, bs in sorted(G2.items(), key=lambda kv: -sum(OCC[b] for b in kv[1])):
    if len(bs) > 1:
        R2.append([k, len(bs), ' | '.join(f'{b}×{OCC[b]}' for b in sorted(bs, key=lambda b: -OCC[b])), sum(OCC[b] for b in bs)])
w('R2_split_base_symbols.tsv', ['normalised_symbol', 'base_keys', 'base_keys_with_occurrences', 'total'], R2)
# ---------------------------------------------------------------- R3
SUB = dict(zip('₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎ₐₑₒₓₕₖₗₘₙₚₛₜᵢᵣᵤᵥⱼ', '0123456789+-=()aeoxhklmnpstiruvj'))
SUP = dict(zip('⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁿⁱ', '0123456789+-=()ni'))
def nvar(v):
    v = v.replace('−', '-').replace('’', '′').replace("'", '′').replace(' ', '').replace('‏', '')
    out, i = '', 0
    while i < len(v):
        ch = v[i]
        if ch in SUB or ch in SUP:
            tab, mark = (SUB, '_') if ch in SUB else (SUP, '^'); s = ''
            while i < len(v) and v[i] in tab: s += tab[v[i]]; i += 1
            out += mark + '{' + s + '}'; continue
        out += ch; i += 1
    out = re.sub(r'([_^])([A-Za-z0-9])(?![A-Za-z0-9{])', r'\1{\2}', out)          # x_6 -> x_{6}
    out = re.sub(r'([_^])([A-Za-z0-9]{2,4})(?![A-Za-z0-9])', r'\1{\2}', out)        # x_eff -> x_{eff}
    return out
R3 = []
for b, vs in V.items():
    g = collections.defaultdict(dict)
    for v, n in vs.items(): g[nvar(v)][v] = n
    for k, d in g.items():
        if len(d) > 1:
            R3.append([b, k, len(d), ' | '.join(f'{v}×{n}' for v, n in sorted(d.items(), key=lambda t: -t[1])), sum(d.values())])
R3.sort(key=lambda r: -r[4])
w('R3_variant_spellings.tsv', ['base_symbol', 'normalised_form', 'spellings', 'spellings_with_occurrences', 'total'], R3)
# ---------------------------------------------------------------- R4
R4 = []
for t, (src, ln) in rows06.items():
    if 'הקשר קובע' in t: R4.append(['06 statement', '', '', src, ln, t[:600]])
for t, (src, ln) in rows06.items():
    if 'הקשר קובע' not in t:
        pass
dec = [r for r in DEF if '06_LAWS_DEFINITIONS_S.md' in r[3] and 'הקשר קובע' in r[5]]
for r in dec[:1]: R4.append(['06 statement', '', '', r[3].split(' (+')[0], r[4], r[5][:600]])
t2 = collections.defaultdict(list)
first06 = collections.defaultdict(list)
for r in R1u:
    if r[0].startswith('§1.4'):
        for s in split0(r[2]): t2[s.strip()].append(f"{r[1]} ({r[3][:60]}) [06:{r[7]}]")
for t, (src, ln) in rows06.items():
    c = cells(t)
    if c and c[0] and ln < 240:
        for s in split0(c[0]): first06[s.strip()].append(f"{c[1][:60] if len(c) > 1 else ''} [06:{ln}]")
for s, lst in sorted(t2.items()):
    if len(lst) > 1: R4.append(['titi2 symbol mapped to several 06 symbols (§1.4)', s, len(lst), '', '', ' || '.join(lst)])
    if s in first06: R4.append(['titi2 symbol equals an 06 first-cell symbol', s, len(lst) + len(first06[s]), '', '', 'titi2: ' + ' || '.join(lst) + '  ##  06: ' + ' || '.join(sorted(set(first06[s])))])
w('R4_homonyms.tsv', ['kind', 'label', 'meanings', 'file', 'line', 'evidence'], R4)
print('R1', len(R1u), 'R1b', len(eq), 'R2', len(R2), 'R3', len(R3), 'R4', len(R4))
