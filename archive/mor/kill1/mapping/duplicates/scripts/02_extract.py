#!/usr/bin/env python3
"""02_extract.py  (auditor script)
Scan every corpus file (all historical text blobs + ZIP text members) line by line.
(a) Count every candidate string (label or token) -> strings_scanned.tsv
(b) Extract every DEFINITIONAL occurrence (string + gloss) -> defs.tsv

All patterns below are MY (auditor) heuristics; see METHOD.md.
usage: 02_extract.py DUPDIR   (reads DUPDIR/corpus, DUPDIR/blob_index.tsv)
"""
import os, re, sys, collections, unicodedata
from multiprocessing import Pool

D = sys.argv[1]
CORPUS = os.path.join(D, 'corpus')
MAXLINE = 4000

# ---------- normalisation ----------
SUB = str.maketrans({'₀':'0','₁':'1','₂':'2','₃':'3','₄':'4','₅':'5','₆':'6','₇':'7','₈':'8','₉':'9',
                     'ₐ':'a','ₑ':'e','ₒ':'o','ₓ':'x','ₕ':'h','ₖ':'k','ₗ':'l','ₘ':'m','ₙ':'n','ₚ':'p','ₛ':'s','ₜ':'t','ᵢ':'i','ⱼ':'j','ᵣ':'r'})
SUP = str.maketrans({'⁰':'0','¹':'1','²':'2','³':'3','⁴':'4','⁵':'5','⁶':'6','⁷':'7','⁸':'8','⁹':'9','⁺':'+','⁻':'-','ⁿ':'n','ⁱ':'i','*':'*'})
GREEK_TEX = {'alpha':'α','beta':'β','gamma':'γ','delta':'δ','epsilon':'ε','varepsilon':'ε','zeta':'ζ','eta':'η',
 'theta':'θ','vartheta':'θ','iota':'ι','kappa':'κ','lambda':'λ','mu':'μ','nu':'ν','xi':'ξ','pi':'π','rho':'ρ',
 'sigma':'σ','tau':'τ','upsilon':'υ','phi':'φ','varphi':'φ','chi':'χ','psi':'ψ','omega':'ω',
 'Gamma':'Γ','Delta':'Δ','Theta':'Θ','Lambda':'Λ','Xi':'Ξ','Pi':'Π','Sigma':'Σ','Upsilon':'Υ','Phi':'Φ','Psi':'Ψ','Omega':'Ω'}
CAL = {'mathcal':{'A':'𝒜','B':'ℬ','C':'𝒞','D':'𝒟','E':'ℰ','F':'ℱ','G':'𝒢','H':'ℋ','I':'ℐ','L':'ℒ','M':'ℳ','N':'𝒩','O':'𝒪','P':'𝒫','R':'ℛ','S':'𝒮','T':'𝒯','U':'𝒰','V':'𝒱','W':'𝒲','X':'𝒳','Z':'𝒵'}}
TEXRE = re.compile(r'\\(' + '|'.join(sorted(GREEK_TEX, key=len, reverse=True)) + r')(?![A-Za-z])')
CALRE = re.compile(r'\\mathcal\{([A-Z])\}')
SUBRUN = re.compile(r'([₀-₉ₐₑₒₓₕₖₗₘₙₚₛₜᵢⱼᵣ]+)')
SUPRUN = re.compile(r'([⁰¹²³⁴-⁹⁺⁻ⁿⁱ]+)')
BRACE = re.compile(r'([_^])\{([^{}\s]{1,14})\}')
ϕmap = str.maketrans({'ϕ':'φ','ϑ':'θ','ϵ':'ε'})

def norm(line):
    line = line.replace('\u200f', '').replace('\u200e', '').replace('\u202b','').replace('\u202c','').replace('\u00a0', ' ')
    line = TEXRE.sub(lambda m: GREEK_TEX[m.group(1)], line)
    line = CALRE.sub(lambda m: CAL['mathcal'].get(m.group(1), m.group(1)), line)
    line = SUBRUN.sub(lambda m: '_' + m.group(1).translate(SUB), line)
    line = SUPRUN.sub(lambda m: '^' + m.group(1).translate(SUP), line)
    line = BRACE.sub(lambda m: m.group(1) + m.group(2), line)
    return line.translate(ϕmap)

GREEK = 'Α-Ωα-ω'
MATHAL = '\U0001D400-\U0001D7FF𝒜ℬ𝒞𝒟ℰℱ𝒢ℋℐℒℳ𝒩𝒪𝒫ℛ𝒮𝒯𝒰𝒱𝒲𝒳𝒵'
W = 'A-Za-z0-9' + GREEK + MATHAL + '_'
HEB = '\u0590-\u05FF'
# token: one Greek / math-alphanumeric / Latin letter, optional _sub and ^sup
SUBP = r'(?:_[A-Za-z0-9' + GREEK + r'\-,+*′\']{1,10})?'
SUPP = r'(?:\^[A-Za-z0-9*+\-()′]{1,5})?'
TOK = re.compile(r'(?<![' + W + r'\\])([' + GREEK + MATHAL + r']|[A-Za-z])(' + SUBP + SUPP + r')(?![' + W + r'(])')
# labels
CODE = re.compile(r'(?<![' + W + r'\-/.])((?:[A-Z][A-Za-z]{0,4}|[ΓΘΔΣΩΦΨΛΠ])(?:-[A-Z]{1,3})?-?\d{1,4}[a-z]?|Q-[A-Z]|chk-[A-Za-z0-9\[\]\-]+)(?![' + W + r'])')
TAG = re.compile(r'(\[[^\[\]\n|()]{1,32}\])(?!\()')
IDENT = re.compile(r'(?<![' + W + r'])([A-Za-z' + GREEK + MATHAL + r'][A-Za-z0-9' + GREEK + r']*_[A-Za-z0-9' + GREEK + r'_]{1,30})(?![' + W + r'])')
CAPS = re.compile(r'(?<![' + W + r'])([A-Z][A-Z]{2,}(?:_[A-Z0-9]+)*)(?![' + W + r'])')
QUOT = re.compile(r'["“”„]([' + HEB + r'][' + HEB + r' \'"־-]{0,20}[' + HEB + r'])["“”]')
BOLD = re.compile(r'\*\*([^*\n]{1,40}?)\*\*')

HEAD = re.compile(r'^[\s>*\-•·\d.)#|`"\'(\[]*$')
VERB_ANY = r'(?::=|≔|≡|=def|denotes|stands for|represents|is defined as|מסמנ(?:ים|ת)?|מייצג(?:ת|ים)?|פירושו|פירושה|מוגדר(?:ת)? כ)'
VERB_HEAD = r'(?::=|≔|≡|=|:|—|–|->|→|הוא|היא|הם|הן|זה|זו|is|are|means|=def|denotes|stands for|represents|מסמנ(?:ים|ת)?|מייצג(?:ת|ים)?|פירושו|פירושה|מוגדר(?:ת)? כ)'
AFTER_CLOSE = r'[\s*`"\'”’\)\]]*'
RE_HEAD = re.compile(AFTER_CLOSE + r'\s*' + VERB_HEAD + r'\s*(.{2,})')
RE_ANY = re.compile(AFTER_CLOSE + r'\s*' + VERB_ANY + r'\s*(.{2,})')
RE_PAREN = re.compile(r'[\s*`"]*\(([^()]{3,90})\)')
PREFIX = re.compile(r'(?:נסמן|נגדיר|נקרא|let|Let|define|Define|where|כאשר|כש|ו?כאן)\s+(?:ב-?|ל-?|את\s+)?[*`"]*$')
LETTERS = re.compile(r'[A-Za-z' + HEB + r']{3,}')

def cut(g):
    g = g.strip()
    g = re.split(r'(?<=[^\d\s])\.\s|\s\|\s|\|$|;\s', g)[0]
    return g.strip(' *`|')[:200]

REFLIKE = re.compile(r'^(?:§|ראו|ראי|see|cf\.|line|שורה|הגדרה\s*\d|definition\s*\d|[\d\s.,%/=<>~±:\-–]+$)|^[\w./\-`]+\.(?:py|md|txt|tsv|csv|json|out)\W*$', re.I)
def good_gloss(g):
    if REFLIKE.search(g.strip()): return False
    return len(LETTERS.findall(g)) >= 1 or re.search(r'[=∈∑Σ+×·/<>≤≥{}]', g)

def kind_of(s, src):
    if src == 'code' or src == 'tag' or src == 'caps' or src == 'quote' or src == 'term':
        return 'label'
    if src == 'ident':
        base, _, sub = s.partition('_')
        if len(base) == 1 and len(sub.replace('_', '')) <= 2:
            return 'token'
        return 'label'
    return 'token'

def candidates(line):
    out = []
    for rx, src in ((CODE, 'code'), (TAG, 'tag'), (IDENT, 'ident'), (CAPS, 'caps'), (QUOT, 'quote')):
        for m in rx.finditer(line):
            out.append((m.start(1), m.end(1), m.group(1), src))
    for m in TOK.finditer(line):
        s = m.group(0)
        if '_' in s and len(s.split('_', 1)[1].split('^')[0]) > 2: continue  # treated by IDENT
        out.append((m.start(), m.end(), s, 'tok'))
    return out

def math_ctx(line, a, b, s):
    """bare Latin single letter counted as token only in math context (mine)."""
    if s[0] not in 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz': return True
    if len(s) > 1: return True
    L = line[max(0, a-2):a]; R = line[b:b+2]
    if re.search(r'[`$]', L + R): return True
    if re.search(r'[=∈≤≥<>+×·∑Σ(,_^|/−]', (L + R).replace(' ', '')): return True
    return False

def table_cells(line):
    if not line.lstrip().startswith('|'): return None
    cells = [c.strip() for c in line.strip().strip('|').split('|')]
    if all(re.fullmatch(r':?-{2,}:?', c) or c == '' for c in cells): return None
    return cells

def strip_fmt(c):
    return c.strip().strip('*`"\' ').strip()

def process(fn):
    cid = fn.rsplit('.', 1)[0]
    occ = collections.Counter(); defs = []
    try:
        txt = open(os.path.join(CORPUS, fn), 'rb').read().decode('utf-8', 'replace')
    except Exception:
        return cid, occ, defs
    lines = txt.splitlines()
    header = None
    for ln, raw in enumerate(lines, 1):
        if not raw.strip(): continue
        nxt = lines[ln] if ln < len(lines) else ''
        is_header = bool(re.fullmatch(r'\s*\|?(\s*:?-{2,}:?\s*\|)+\s*:?-*:?\s*\|?\s*', nxt))
        if is_header:
            header = [strip_fmt(c) for c in raw.strip().strip('|').split('|')]
        elif not raw.lstrip().startswith('|'):
            header = None
        line = norm(raw[:MAXLINE])
        cands = candidates(line)
        seen_here = set()
        for a, b, s, src in cands:
            if src == 'tok' and not math_ctx(line, a, b, s): continue
            k = kind_of(s, src if src != 'tok' else 'tok')
            seen_here.add((k, s))
            pre = line[:a]; post = line[b:]
            pat = gloss = None
            if HEAD.match(pre) and not (pre.strip().startswith('|')):
                m = RE_HEAD.match(post)
                if m: pat, gloss = 'head:' + re.match(AFTER_CLOSE + r'\s*(' + VERB_HEAD + ')', post).group(1), m.group(1)
            if pat is None:
                m = RE_ANY.match(post)
                if m: pat, gloss = 'verb', m.group(1)
            if pat is None and PREFIX.search(pre):
                m = re.match(AFTER_CLOSE + r'\s*(?:=|:=|as|be|את|הוא|היא|—|:|,)?\s*(.{2,})', post)
                if m: pat, gloss = 'prefix', m.group(1)
            if pat is None:
                m = RE_PAREN.match(post)
                if m and len(LETTERS.findall(m.group(1))) >= 1 and not re.fullmatch(r'[\s\d.,%/=<>~±:-]+', m.group(1)):
                    pat, gloss = 'paren', m.group(1)
            if pat is None:
                m = re.search(r'([^()\n|]{3,70})\s\(\s*[*`"]*$', pre)
                if m and re.match(r'[*`"]*\s*\)', post) and len(LETTERS.findall(m.group(1))) >= 1:
                    pat, gloss = 'revparen', ' '.join(m.group(1).split()[-7:])
            if pat is None:
                m = re.search(r'["\']\s*:\s*["\']([^"\']{4,200})["\']', post[:4]+post) if pre.endswith(('"', "'")) else None
                if m: pat, gloss = 'dict', m.group(1)
            if pat is None and src in ('ident', 'tok', 'caps', 'code'):
                m = re.match(r'\s*=\s*([^#\n]{1,120}?)\s*#\s*(.{3,})', post)
                if m and HEAD.match(pre): pat, gloss = 'pyassign', m.group(2) + ' [= ' + m.group(1) + ']'
            if pat and gloss:
                g = cut(gloss)
                if g and good_gloss(g):
                    defs.append((cid, ln, k, s, src, pat, g, raw.strip()[:500]))
        # tables: string in cell 0 or 1, gloss = following cells
        cells = None if is_header else table_cells(line)
        if cells and len(cells) >= 2:
            for ci in (0, 1):
                if ci >= len(cells) - 1: break
                c = strip_fmt(cells[ci])
                if not c or len(c) > 40: continue
                hd = header if header and len(header) == len(cells) else None
                rest = ' | '.join(((hd[j] + ': ') if hd and hd[j] else '') + x for j, x in enumerate(cells) if j > ci and x and len(LETTERS.findall(x)) >= 1)
                if not rest: continue
                # what kind of string is the cell?
                sm = None
                for rx, src in ((CODE, 'code'), (IDENT, 'ident'), (TAG, 'tag'), (CAPS, 'caps')):
                    mm = rx.fullmatch(c)
                    if mm: sm = (c, src); break
                if sm is None:
                    mm = TOK.fullmatch(c)
                    if mm: sm = (c, 'tok')
                if sm is None and ci == 0 and re.search('[' + HEB + ']', c) and len(c.split()) <= 3 and not re.search(r'\d', c):
                    sm = (c, 'term')
                if sm is None: continue
                s, src = sm
                k = kind_of(s, src)
                col = (hd[ci] if hd and hd[ci] else '')[:30]
                defs.append((cid, ln, k, s, src, 'table:c%d' % ci, ('[col=' + col + '] ' if col else '') + rest[:200], raw.strip()[:500]))
                break
        # bold term followed by gloss (Hebrew/English concept names)
        for m in BOLD.finditer(line):
            t = m.group(1).strip()
            if not t or len(t.split()) > 3 or re.search(r'\d{3,}', t): continue
            if not re.search('[' + HEB + ']', t): continue
            post = line[m.end():]; pre = line[:m.start()]
            if HEAD.match(pre):
                mm = re.match(r'\s*(?::|—|–|=|הוא|היא|זה|‏—)\s*(.{3,})', post)
                if mm:
                    g = cut(mm.group(1))
                    if good_gloss(g):
                        defs.append((cid, ln, 'label', t, 'term', 'bold', g, raw.strip()[:500]))
                        seen_here.add(('label', t))
        for ks in seen_here:
            occ[ks] += 1
    return cid, occ, defs

if __name__ == '__main__':
    files = sorted(os.listdir(CORPUS))
    tot = collections.Counter(); nfiles = collections.Counter()
    with open(os.path.join(D, 'raw', 'defs.tsv'), 'w') as fo, Pool(4) as p:
        fo.write('corpus_id\tline\tkind\tstring\tsrc\tpattern\tgloss\tline_text\n')
        for i, (cid, occ, defs) in enumerate(p.imap_unordered(process, files, chunksize=8)):
            for k, v in occ.items():
                tot[k] += v; nfiles[k] += 1
            for d in defs:
                fo.write('\t'.join(str(x).replace('\t', ' ').replace('\n', ' ') for x in d) + '\n')
    with open(os.path.join(D, 'raw', 'strings_scanned.tsv'), 'w') as f:
        f.write('kind\tstring\tlines\tfiles\n')
        for (k, s), v in tot.most_common():
            f.write(f'{k}\t{s}\t{v}\t{nfiles[(k, s)]}\n')
    print('strings', len(tot))
