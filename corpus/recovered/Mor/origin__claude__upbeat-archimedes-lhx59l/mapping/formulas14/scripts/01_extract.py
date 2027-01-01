#!/usr/bin/env python3
"""Stage 1 ("found", NOT "verified"): locate the 14 requested formula shapes in the 29 files of
mapping/duplicates/ at commit 27199f9.

Inputs (read-only): the 29 blobs of `git ls-tree -r 27199f9 mapping/duplicates`, read with `git cat-file`
(never from the working tree; the working-tree copy is only compared bit-for-bit).

Every rule below (signatures, population tokens, label rules) is a decision of this script's author and is
written out in full so that it can be audited. Nothing is paraphrased: every quote is copied byte-for-byte.

Outputs:
  ../INPUT_FORMULAS.json         the 14 requested items, verbatim, with a bit-exact key (sha256 of the text)
  ../raw/files29.tsv              the 29 blobs, sha1, sha256, bytes, working-tree equality
  ../raw/hits_all_lines.tsv       every line of every one of the 29 files that matches a signature (layer B)
  ../raw/statements.tsv           layer B deduplicated: one row per (formula key, bit-identical quote)
  ../raw/meaning_hits.tsv         layer A: curated meanings (curated_meanings.tsv, counted=yes) that match
  ../raw/pairs_stage1.tsv         layer A pairs (meaning x population), with label and evidence quote
  ../raw/extract_log.txt          log
"""
import collections, csv, gzip, hashlib, io, json, os, re, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import POPRX, RANGE, pops_in, LABELS, label_of, TAGRX  # noqa: E402  (population, label and tag rules)

csv.field_size_limit(10 ** 9)
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, '..'))
RAW = os.path.join(OUT, 'raw')
os.makedirs(RAW, exist_ok=True)
REPO = os.environ.get('MOR_REPO', '/home/user/Mor')
COMMIT = '27199f9'
PREFIX = 'mapping/duplicates/'
LOG = []


def log(*a):
    s = ' '.join(str(x) for x in a)
    LOG.append(s)
    print(s)


def git(*args):
    return subprocess.run(['git', '-C', REPO] + list(args), check=True, stdout=subprocess.PIPE).stdout


# =============================================================== 0. the 14 requested items, verbatim
FORMULAS = [
    (1, r"\(x_{t+1} = F(x_t, u_t)\) או \(s' = \delta(s, \sigma)\)"),
    (2, r"\(\frac{dx}{dt} = f(x(t)), \quad x(t_0) = x_0\)"),
    (3, r"\(x_{t+1} = \arg\min_{c \in M_t} \Phi(c, x_t, t)\)"),
    (4, r"\(s_{t+1} = \big(s_t + \Delta(s_t)\big) \bmod K\)"),
    (5, r"\(s_{t+1} = \big(s_t + \Delta(s_t)\big) \bmod K\)"),
    (6, r"\(s_{t+1} = \big(s_t + \Delta(s_t)\big) \bmod K\)"),
    (7, r"\(g(s, c) = \begin{cases} g_1(s) & \text{if } P(s, c) \\ g_2(s) & \text{if } \neg P(s, c) \end{cases}\)"),
    (8, r"\(\forall x \in X, \forall y_1, y_2 \in Y : \big(y_1 = f(x) \land y_2 = f(x)\big) \implies y_1 = y_2\)"),
    (9, r"\(\delta : S \times \Sigma \to S, \quad s' = \delta(s, \sigma)\)"),
    (10, r"\(\delta : S \times \Sigma \to \mathcal{P}(S)\) / \(P(s' \mid s) = \mathbb{P}(S_{t+1} = s' \mid S_t = s)\)"),
    (11, r"\(y = f(x)\)"),
    (12, r"\(x_{t+1} = F(x_t, u_t)\)"),
    (13, r"\(\frac{dx}{dt} = f(x(t)), \quad x(t_0) = x_0\)"),
    (14, r"\(x_{t+1} = \arg\min_{c \in M_t} \Phi(c, x_t, t)\)"),
]


def key_of(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


# Signatures per formula NUMBER. Items with a bit-identical text share a key; their signature lists are identical
# by construction (asserted below), so the merge of 4/5/6, 2/13, 3/14 is a merge of bit-identical keys only.
# All regexes run on a NORMALISED copy of the line (see norm()); the quote that is written out is the original.
NX = r"[A-Za-zα-ωΑ-Ω𝒳𝒟𝓢φ][\w′']{0,4}_\(?(?:n|t)\s*\+\s*1\)?"          # x_n+1, s_t+1, φ_n+1, S_t+1 (after norm)
SIG_F_XU = ('F(x,u): next = Fun(state, input)', NX + r"\s*=\s*[A-Za-zΓΦΨΘδ][\w]{0,3}(?:_[A-Za-z]\w*)?\s*\(\s*[^(),]{1,40}?,\s*[^()]{1,80}\)")
SIG_F_ADD = ('F(x,u) = x + u (additive update, no mod)', NX + r"\s*=\s*[A-Za-zα-ωφ]\w{0,3}_(?:n|t)\s*\+\s*[A-Za-zα-ω]\w{0,3}(?:_\(?\w+(?:\s*[+-]\s*1)?\)?)?\s*(?:$|[`|,;.)]|\s(?!mod|\(mod))")
SIG_DELTA_SIGMA = ("s' = δ(s, σ)", r"\bs\s*['′]\s*=\s*δ\s*\(|δ_?\w*\s*\(\s*[sSqQ]\w*\s*,\s*(?:σ|u_?\w*)\s*\)")
SIG_ODE = ('dx/dt / ODE', r"\bd\s*[a-zA-Z]\s*/\s*d\s*t\b|\\frac\s*\{?\s*d|ẋ|\bODE\b|differential equation|משווא\S*\s+דיפרנציאלי")
SIG_ARGMIN = ('argmin', r"arg\s*min")
SIG_MODK = ('s_{t+1} = (s_t + Δ) mod K', r"(?:_(?:n|t)\s*\+\s*1\)?|[′'])\s*(?:=|≡)\s*\(?\s*[^=≡]{0,60}\+[^=≡]{0,60}\)?\s*(?:\bmod\b|\(\s*mod|%\s*\w)|" + NX + r"\s*≡\s*[^=≡]{1,60}\+")
SIG_CASES = ('piecewise / cases', r"\\begin\{cases\}|\bpiecewise\b|למקוטעין|\bif\b[^;]{0,160}\b(?:otherwise|else)\b|(?<![\w])אם\b[^;]{0,160}[;,]\s*אחרת\b|[⇒⟹][^;]{0,100};\s*אחרת\b")
SIG_FUNC_FORMAL = ('∀x: y1=f(x) ∧ y2=f(x) ⇒ y1=y2', r"y_?1\s*=\s*f\s*\(\s*x\s*\).{0,40}y_?2|∀\s*x.{0,60}f\s*\(\s*x\s*\).{0,60}(?:⟹|⇒|→)")
SIG_DETERMINISM = ('determinism / single-valuedness wording', r"דטרמיניסט|determinis|(?<!חד[-־])חד[-־]ערכי|single-valued|אינו פונקציה|אינה פונקציה|is not a function|not a function of|multi-valued|רב[-־]ערכי")
SIG_DFA = ('δ: S×Σ→S / automaton', r"[A-Za-zδΓFΨΦΘ][\w]{0,3}\s*:\s*[^:→\n]{1,40}×[^:→\n]{1,40}→\s*\S+|\bDFA\b|finite[- ]state|finite automat|אוטומט סופי|\bMealy\b|\bMoore machine")
SIG_NONDET = ('δ: S×Σ→𝒫(S) / P(s\'|s) / Markov', r"→\s*(?:𝒫|2\^)|\bP\s*\(\s*[\w′']+\s*\|\s*[\w,\s…−\-]+\)|Markov|מרקוב|stochastic|סטוכסטי|transition matrix|מטריצת מעבר|∈\s*[fF]\s*\(\s*x_n\s*\)|רב[-־]ערכית|multi-valued")
SIG_F_STATE_INPUT = ('F(x_n, u_n): function of state and input (no left-hand side)', r"(?<![\w])[FfΓδTg]\w{0,2}\s*\(\s*[xsSXzmC]\w{0,2}_(?:n|t)\s*,\s*[^()]{1,60}\)")
SIG_F_OF_XN = ('F(x_n): function of the state alone (no left-hand side)', r"(?<![\w])[FfΓTg]\w{0,2}\s*\(\s*[xsSXzmC]\w{0,2}_(?:n|t)\s*\)")
SIG_YFX = ('y = f(x), one argument', r"(?<![\w(])[A-Za-z]\w{0,3}(?:_\(?[\w+]{1,4}\)?)?\s*=\s*[fFgG]\w{0,2}\s*\(\s*[A-Za-z]\w{0,3}(?:_\(?[\w+]{1,4}\)?)?\s*\)")

SIGS = {
    1: [SIG_F_XU, SIG_F_ADD, SIG_DELTA_SIGMA, SIG_F_STATE_INPUT],
    2: [SIG_ODE],
    3: [SIG_ARGMIN],
    4: [SIG_MODK], 5: [SIG_MODK], 6: [SIG_MODK],
    7: [SIG_CASES],
    8: [SIG_FUNC_FORMAL, SIG_DETERMINISM],
    9: [SIG_DFA, SIG_DELTA_SIGMA],
    10: [SIG_NONDET],
    11: [SIG_YFX, SIG_F_OF_XN],
    12: [SIG_F_XU, SIG_F_ADD, SIG_F_STATE_INPUT],
    13: [SIG_ODE],
    14: [SIG_ARGMIN],
}
FKEY = {n: key_of(t) for n, t in FORMULAS}
for a, ta in FORMULAS:
    for b, tb in FORMULAS:
        if FKEY[a] == FKEY[b]:
            assert SIGS[a] == SIGS[b], (a, b)
KEYS = []
for n, t in FORMULAS:
    if FKEY[n] not in KEYS:
        KEYS.append(FKEY[n])
KEYNUMS = {k: [n for n, _ in FORMULAS if FKEY[n] == k] for k in KEYS}
KEYSIG = {k: [(s[0], re.compile(s[1])) for s in SIGS[KEYNUMS[k][0]]] for k in KEYS}
# code-line exclusion for the if/else alternative of SIG_CASES only (decision: Python control flow is not a law)
CODE_LINE = re.compile(r"^\s*(?:def |return |print\(|for |elif |else:|while |import |from \w+ import)|np\.|\blambda\b|==|\bin range\(|:\s*$")

json.dump({'source': 'the 14 items exactly as written in the request; key = sha256(UTF-8 text)',
           'items': [{'n': n, 'text': t, 'key': FKEY[n], 'same_key_as': [m for m in KEYNUMS[FKEY[n]] if m != n],
                      'signatures': [{'name': s[0], 'regex': s[1]} for s in SIGS[n]]} for n, t in FORMULAS],
           'distinct_keys': len(KEYS)},
          open(os.path.join(OUT, 'INPUT_FORMULAS.json'), 'w'), ensure_ascii=False, indent=1)
log('formula items', len(FORMULAS), 'distinct bit-exact keys', len(KEYS),
    {k[:8]: KEYNUMS[k] for k in KEYS})

# =============================================================== 1. normalisation (matching copy only)
SUBS = str.maketrans({'₀': '0', '₁': '1', '₂': '2', '₃': '3', '₄': '4', '₅': '5', '₆': '6', '₇': '7', '₈': '8', '₉': '9',
                      '₊': '+', '₋': '-', '−': '-', '∣': '|', '⁺': '+', '‘': "'", '’': "'"})
TEX = [(r'\delta', 'δ'), (r'\sigma', 'σ'), (r'\Sigma', 'Σ'), (r'\Phi', 'Φ'), (r'\phi', 'φ'), (r'\varphi', 'φ'),
       (r'\Gamma', 'Γ'), (r'\Theta', 'Θ'), (r'\Delta', 'Δ'), (r'\to', '→'), (r'\times', '×'), (r'\in', '∈'),
       (r'\mid', '|'), (r'\bmod', 'mod'), (r'\pmod', 'mod'), (r'\operatorname{arg\,min}', 'argmin'),
       (r'\arg\min', 'argmin'), (r'\mathcal{P}', '𝒫'), (r'\forall', '∀'), (r'\implies', '⟹'), (r'\Rightarrow', '⇒'),
       (r'\equiv', '≡'), (r'\mapsto', '↦'), (r'\left', ''), (r'\right', ''), (r'\big', ''), (r'\,', ' ')]


def norm(s):
    s = s.translate(SUBS)
    for a, b in TEX:
        s = s.replace(a, b)
    s = s.replace('₊_', '+').replace('`', ' ')
    s = re.sub(r'_\{([^{}]*)\}', r'_\1', s)      # x_{n+1} -> x_n+1
    s = re.sub(r'\{([^{}]*)\}', r'\1', s)
    s = re.sub(r'_\(([^()]*)\)', r'_\1', s)
    s = s.replace('φ⁺', 'φ_n+1')
    return s


# =============================================================== 2. the 29 files
BUNDLE_29 = os.path.join(OUT, 'inputs', 'duplicates_27199f9')   # standalone bundle: the 29 files, bit-for-bit
try:
    tree = [l.split('\t') for l in git('ls-tree', '-r', COMMIT, PREFIX).decode().splitlines()]
    MODE = 'git commit ' + COMMIT
except Exception:
    tree = None
    MODE = 'bundle copy ' + BUNDLE_29
FILES = []
with open(os.path.join(RAW, 'files29.tsv'), 'w', newline='') as fo:
    w = csv.writer(fo, delimiter='\t', lineterminator='\n')
    w.writerow(['path', 'blob_sha1', 'sha256', 'bytes', 'working_tree_bit_identical'])
    if tree is None:   # no git: read the bundle copy and recompute the git blob id of every file
        for root, _, fs in os.walk(BUNDLE_29):
            for f in fs:
                rel = os.path.relpath(os.path.join(root, f), BUNDLE_29)
                b = open(os.path.join(root, f), 'rb').read()
                sha1 = hashlib.sha1(b'blob %d\x00' % len(b) + b).hexdigest()
                w.writerow([PREFIX + rel, sha1, hashlib.sha256(b).hexdigest(), len(b), 'bundle'])
                FILES.append((rel, sha1, b))
        FILES.sort()
    else:
        for meta, path in tree:
            sha1 = meta.split()[2]
            b = git('cat-file', 'blob', sha1)
            wt = os.path.join(REPO, path)
            same = os.path.exists(wt) and open(wt, 'rb').read() == b
            w.writerow([path, sha1, hashlib.sha256(b).hexdigest(), len(b), 'yes' if same else 'NO'])
            FILES.append((path[len(PREFIX):], sha1, b))
assert len(FILES) == 29, len(FILES)
log('29 files read from', MODE, '; sha256 per file in raw/files29.tsv')

# per-file column layout: which column is the quote, which is the corpus location
QUOTECOL = {
    'labels_meanings.tsv': ('quote', 'location(repo:branch|commit:path[:: zip member])', 'line', 'meaning_id', 'meaning'),
    'tokens_meanings.tsv': ('quote', 'location(repo:branch|commit:path[:: zip member])', 'line', 'meaning_id', 'meaning'),
    'raw/curated_quotes.tsv': ('quote', 'location', 'line', 'meaning_id', 'meaning'),
    'raw/auto_quotes.tsv': ('quote', 'location', 'line', None, 'gloss'),
    'raw/strong_defs.tsv.gz': ('quote', 'location', 'line', None, 'gloss'),
    'raw/weak_usage.tsv': ('quote', 'location', 'line', None, 'gloss'),
    'raw/alias_pairs.tsv': ('quote', 'corpus_id', 'line', None, None),
    'aliases.tsv': ('evidence_quote', 'location', 'line', None, 'name'),
}


def rows_of(rel, b):
    """yield (line_no_in_29_file, quote, corpus_location, corpus_line, meaning_id, meaning/gloss, string, kind)."""
    if rel.endswith('.gz'):
        b = gzip.decompress(b)
    text = b.decode('utf-8', errors='replace')
    if rel in QUOTECOL:
        qc, lc, ln, mc, gc = QUOTECOL[rel]
        rd = csv.reader(io.StringIO(text), delimiter='\t', quoting=csv.QUOTE_NONE)
        hdr = next(rd)
        ix = {h: i for i, h in enumerate(hdr)}
        for i, r in enumerate(rd, start=2):
            g = lambda c: (r[ix[c]] if c and c in ix and ix[c] < len(r) else '')
            yield i, g(qc), g(lc), g(ln), g(mc), g(gc), g('string'), g('kind')
    else:
        for i, line in enumerate(text.split('\n'), start=1):
            yield i, line, '', '', '', '', '', ''


# =============================================================== 3-4. population tokens, labels, tags: see common.py


def match_key(k, text):
    n = norm(text)
    out = []
    for name, rx in KEYSIG[k]:
        mm = rx.search(n)
        if not mm:
            continue
        if name.startswith('piecewise') and CODE_LINE.search(text) and not re.search(r'\\begin\{cases\}|piecewise|למקוטעין|אחרת', n):
            continue
        out.append((name, mm.group(0)))
    return out


# =============================================================== 5. layer B: every line of the 29 files
hits = []
for rel, sha1, b in FILES:
    for i, quote, loc, cline, mid, gl, string, kind in rows_of(rel, b):
        if not quote:
            continue
        for k in KEYS:
            for sname, frag in match_key(k, quote):
                hits.append((k, sname, rel, i, mid, string, kind, loc, cline, frag, quote))
log('layer B: matching lines (with repetition across files and signatures):', len(hits))
with open(os.path.join(RAW, 'hits_all_lines.tsv'), 'w', newline='') as fo:
    w = csv.writer(fo, delimiter='\t', lineterminator='\n', quoting=csv.QUOTE_MINIMAL)
    w.writerow(['formula_key', 'formula_items', 'signature', 'file_in_29', 'line_in_file', 'meaning_id', 'string', 'kind',
                'corpus_location', 'corpus_line', 'matched_fragment_normalised', 'quote_verbatim'])
    for h in hits:
        w.writerow([h[0][:12], ','.join(map(str, KEYNUMS[h[0]]))] + list(h[1:]))

# dedupe: bit-identical quote bytes per key (the only merge allowed)
ST = collections.OrderedDict()
for k, sname, rel, i, mid, string, kind, loc, cline, frag, quote in hits:
    sid = 'ST-' + hashlib.sha256((k + '\x00' + quote).encode()).hexdigest()[:12]
    e = ST.setdefault(sid, dict(key=k, quote=quote, sigs=set(), where=[], locs=set(), mids=set(), strings=set()))
    e['sigs'].add(sname)
    e['where'].append(f'{rel}:{i}')
    if loc:
        e['locs'].add(f'{loc}:{cline}' if cline else loc)
    if mid:
        e['mids'].add(mid)
    if string:
        e['strings'].add(string)
with open(os.path.join(RAW, 'statements.tsv'), 'w', newline='') as fo:
    w = csv.writer(fo, delimiter='\t', lineterminator='\n')
    w.writerow(['statement_id', 'formula_key', 'formula_items', 'signatures', 'populations_in_text', 'status_tags_in_text',
                'n_rows_in_29', 'first_row_in_29', 'n_corpus_locations', 'first_corpus_location', 'meaning_ids', 'quote_verbatim'])
    for sid, e in ST.items():
        w.writerow([sid, e['key'][:12], ','.join(map(str, KEYNUMS[e['key']])), ';'.join(sorted(e['sigs'])),
                    ';'.join(pops_in(e['quote'])) or 'לא נמצא', ';'.join(sorted(set(TAGRX.findall(e['quote'])))),
                    len(e['where']), e['where'][0], len(e['locs']), sorted(e['locs'])[0] if e['locs'] else '',
                    ';'.join(sorted(e['mids'])), e['quote']])
per_key = collections.Counter(e['key'] for e in ST.values())
log('layer B: distinct statements (bit-identical quote) per key:', {','.join(map(str, KEYNUMS[k])): per_key.get(k, 0) for k in KEYS})

# =============================================================== 6. layer A: curated meanings
cm_b = dict((p, b) for p, s, b in FILES)['raw/curated_meanings.tsv'].decode('utf-8')
CM = [r for r in csv.DictReader(io.StringIO(cm_b), delimiter='\t', quoting=csv.QUOTE_NONE) if r['counted'] == 'yes']
log('curated meanings counted=yes:', len(CM))
QUOTES = collections.defaultdict(list)   # meaning_id -> [(file_in_29, line, quote, corpus_loc)]
seenq = set()
for rel in ('raw/curated_quotes.tsv', 'labels_meanings.tsv', 'tokens_meanings.tsv'):
    b = dict((p, bb) for p, s, bb in FILES)[rel]
    for i, quote, loc, cline, mid, gl, string, kind in rows_of(rel, b):
        if mid and quote:
            QUOTES[mid].append((rel, i, quote, f'{loc}:{cline}'))
MH = []
for r in CM:
    mid, name, kind, string = r['meaning_id'], r['meaning'], r['kind'], r['string']
    lab, rule = label_of(name, kind)
    for k in KEYS:
        ev = []
        nm = match_key(k, name)
        if nm:
            ev.append(('meaning_name', 'curated_meanings.tsv', '', name, '', nm))
        for rel, i, q, cl in QUOTES.get(mid, []):
            qm = match_key(k, q)
            if qm:
                ev.append(('quote', rel, i, q, cl, qm))
        if ev:
            MH.append(dict(key=k, mid=mid, string=string, kind=kind, meaning=name, label=lab, label_rule=rule,
                           n_lines=r['n_lines'], ev=ev))
with open(os.path.join(RAW, 'meaning_hits.tsv'), 'w', newline='') as fo:
    w = csv.writer(fo, delimiter='\t', lineterminator='\n')
    w.writerow(['formula_key', 'formula_items', 'meaning_id', 'string', 'kind', 'meaning_verbatim', 'label', 'label_rule',
                'n_lines_in_corpus', 'n_evidence', 'evidence_where', 'signatures', 'evidence_quote_verbatim'])
    for m in MH:
        e0 = m['ev'][0]
        w.writerow([m['key'][:12], ','.join(map(str, KEYNUMS[m['key']])), m['mid'], m['string'], m['kind'], m['meaning'],
                    m['label'], m['label_rule'], m['n_lines'], len(m['ev']),
                    ';'.join(f"{e[1]}:{e[2]}" for e in m['ev'][:6]),
                    ';'.join(sorted({s for e in m['ev'] for s, _ in e[5]})), e0[3]])
log('layer A: (key, curated meaning) hits:', len(MH))

# pairs (meaning x population) from layer A. Population = tokens in the meaning name or in an evidence quote that
# itself matches the formula. Each population becomes its own pair, with the quote that carries it.
PAIRS = []
for m in MH:
    found = collections.OrderedDict()
    for src, rel, i, q, cl, sm in m['ev']:
        for p in pops_in(q):
            found.setdefault(p, (src, rel, i, q, cl, sm))
    if not found:
        e = m['ev'][0]
        found['לא נמצא'] = e
    for p, (src, rel, i, q, cl, sm) in found.items():
        PAIRS.append(dict(key=m['key'], items=','.join(map(str, KEYNUMS[m['key']])), mid=m['mid'], string=m['string'],
                          kind=m['kind'], meaning=m['meaning'], label=m['label'], label_rule=m['label_rule'], pop=p,
                          src=src, where=f'{rel}:{i}', corpus=cl, tags=';'.join(sorted(set(TAGRX.findall(q)))),
                          sig=';'.join(sorted({s for s, _ in sm})), quote=q))
with open(os.path.join(RAW, 'pairs_stage1.tsv'), 'w', newline='') as fo:
    w = csv.writer(fo, delimiter='\t', lineterminator='\n')
    cols = ['pair_id', 'key', 'items', 'mid', 'string', 'kind', 'meaning', 'label', 'label_rule', 'pop', 'src', 'where',
            'corpus', 'tags', 'sig', 'quote']
    w.writerow(cols)
    for p in PAIRS:
        p['pair_id'] = 'PR-' + hashlib.sha256('\x00'.join([p['key'], p['mid'], p['pop']]).encode()).hexdigest()[:12]
        w.writerow([p[c] for c in cols])
log('layer A: (key, meaning, population) pairs:', len(PAIRS), collections.Counter(p['pop'] for p in PAIRS).most_common())
open(os.path.join(RAW, 'extract_log.txt'), 'w').write('\n'.join(LOG) + '\n')
