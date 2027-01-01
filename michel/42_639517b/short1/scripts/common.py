"""Shared helpers for short1. Every rule here is an auditor decision, documented in METHOD.md.
Usage: imported by the numbered scripts; ROOT is the short1 folder passed on the command line."""
import gzip, io, json, os, re, sys, csv

csv.field_size_limit(sys.maxsize)

ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
INP = os.path.join(ROOT, 'inputs')
DUP = os.path.join(INP, 'mapping', 'duplicates')
XLSX = os.path.join(INP, 'analysis_scripts', 'raw', 'jspreadsheet.xlsx')
OUT = os.path.join(ROOT, 'out')
SPEC = os.path.join(ROOT, 'spec')
os.makedirs(OUT, exist_ok=True)

LATEX = [
    (r'\\frac\{(\w+)\}\{(\w+)\}', r'\1/\2'),
    (r'\\arg\s*\\min', 'argmin'), (r'\\mathcal\{P\}', '𝒫'), (r'\\mathbb\{P\}', 'ℙ'),
    (r'\\delta', 'δ'), (r'\\Delta', 'Δ'), (r'\\sigma', 'σ'), (r'\\Sigma', 'Σ'), (r'\\Phi', 'Φ'),
    (r'\\Gamma', 'Γ'), (r'\\Theta', 'Θ'), (r'\\phi', 'φ'), (r'\\varphi', 'φ'),
    (r'\\times', '×'), (r'\\to', '→'), (r'\\in', '∈'), (r'\\forall', '∀'), (r'\\implies', '⟹'),
    (r'\\land', '∧'), (r'\\neg', '¬'), (r'\\mid', '|'), (r'\\bmod', 'mod'), (r'\\pmod', 'mod'),
    (r'\\quad', ' '), (r'\\big', ''), (r'\\left', ''), (r'\\right', ''), (r'\\text\{if \}', 'if'),
    (r'\\begin\{cases\}', ''), (r'\\end\{cases\}', ''),
]
SUB = str.maketrans({'₀': '_0', '₁': '_1', '₂': '_2', '₃': '_3', '₄': '_4', '₅': '_5', '₆': '_6',
                     '₇': '_7', '₈': '_8', '₉': '_9', 'ₜ': '_t', 'ₙ': '_n', '₊': '+', '−': '-', '’': "'", '′': "'"})


def norm(s):
    """Normalize a formula or a corpus line for comparison. No NFKC (it would merge 𝒟 with D)."""
    s = s.replace('\\(', '').replace('\\)', '')
    for a, b in LATEX:
        s = re.sub(a, b, s)
    s = s.translate(SUB)
    s = re.sub(r'[\s`*\\{}]', '', s)
    return s


def load_formulas():
    rows = list(csv.DictReader(open(os.path.join(SPEC, 'formulas_verbatim.tsv'), encoding='utf-8'), delimiter='\t'))
    spec = json.load(open(os.path.join(SPEC, 'formulas_spec.json'), encoding='utf-8'))
    return rows, spec


def components(latex):
    """Split a formula into its separately stated parts, in code: 'או', ' / ', '\\quad', cases rows."""
    parts = re.split(r'\\\)\s*(?:או|/)\s*\\\(', latex)
    out = []
    for p in parts:
        for q in re.split(r',\s*\\quad', p):
            if '\\begin{cases}' in q:  # cases: head, then value and condition of each row
                head, body = q.split('\\begin{cases}', 1)
                body = body.split('\\end{cases}', 1)[0]
                out.append(norm(head))
                for row in re.split(r'\\\\', body):
                    for cell in row.split('&'):
                        c = norm(cell)
                        out.append(c[2:] if c.startswith('if') else c)
            else:
                out.append(norm(q))
    return [c for c in out if c]


def corpus_files():
    """All 30 input files (29 duplicates files + the xlsx), as (relpath, abspath)."""
    res = []
    for base, _, files in os.walk(INP):
        for f in files:
            p = os.path.join(base, f)
            res.append((os.path.relpath(p, INP), p))
    return sorted(res)


def iter_lines(path):
    """Text lines of a file; .gz is decompressed; .xlsx cells are rendered one row per line."""
    if path.endswith('.xlsx'):
        import openpyxl, warnings
        warnings.simplefilter('ignore')
        ws = openpyxl.load_workbook(path, read_only=True).active
        for i, r in enumerate(ws.iter_rows(values_only=True), 1):
            yield i, '\t'.join('' if v is None else str(v) for v in r)
        return
    op = gzip.open if path.endswith('.gz') else open
    with op(path, 'rt', encoding='utf-8', errors='replace') as fh:
        for i, line in enumerate(fh, 1):
            yield i, line.rstrip('\n')


def populations(raw_line, markers):
    return [k for k, rx in markers.items() if not k.startswith('_') and re.search(rx, raw_line)]


def read_tsv(path):
    op = gzip.open if path.endswith('.gz') else open
    with op(path, 'rt', encoding='utf-8', errors='replace') as fh:
        return list(csv.DictReader(fh, delimiter='\t', quoting=csv.QUOTE_NONE))


def write_tsv(path, header, rows):
    with open(path, 'w', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh, delimiter='\t', lineterminator='\n', quoting=csv.QUOTE_MINIMAL)
        w.writerow(header)
        for r in rows:
            w.writerow([str(x).replace('\t', ' ').replace('\n', ' ') for x in r])


def dump(path, obj):
    json.dump(obj, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=False)
