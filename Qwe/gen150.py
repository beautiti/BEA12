#!/usr/bin/env python3
"""gen150.py - builds PATTERNS_150.tsv from SOURCE_27.txt.

Each pattern is compiled from a template that describes the mathematical
object (the formula structure).  Every symbol in a template is a placeholder:
  $name   first occurrence  -> captures ANY symbol (letter, Greek, \\mathcal{..}, ...)
          later occurrences -> must be the SAME symbol (PCRE2 backreference)
          two different placeholders must be DIFFERENT symbols.
Hence the letter used does not matter; only the structure does
(alpha-renaming invariance).  Fixed mathematical constants (R, Z, N, id,
L^inf, L^1, C^0, digits, lim, sup, dist, dim, integral, infinity, empty set)
stay fixed.  Engine: ripgrep -P (PCRE2).
"""
import sys, re

GREEK = ("varepsilon vartheta varphi varrho varsigma varpi alpha beta gamma delta "
         "epsilon zeta eta theta iota kappa lambda mu nu xi omicron pi rho sigma tau "
         "upsilon phi chi psi omega Gamma Delta Theta Lambda Xi Pi Sigma Upsilon Phi "
         "Psi Omega").split()

WS = r'(?:\s|\\[,;:! ]|\\q?quad(?![A-Za-z])|~)*'

SYM = (r'(?:\\(?:mathcal|mathscr|mathbb|mathfrak|mathbf|widehat|hat|bar)\s*\{\s*(?:[A-Za-z]|\\[A-Za-z]+)\s*\}'
       r'|\\(?:mathrm|operatorname)\s*\{\s*[A-Za-z]+\s*\}'
       r'|\\(?:' + '|'.join(GREEK) + r')(?![A-Za-z])'
       r'|[\x{0391}-\x{03A9}\x{03B1}-\x{03C9}\x{03D1}\x{03D5}\x{03F5}]'
       r'|[\x{1D400}-\x{1D7FF}\x{2102}\x{210B}-\x{2133}]'
       r'|(?<![A-Za-z0-9\\])[A-Za-z][A-Za-z0-9]*(?![A-Za-z0-9]))'
       r'[\x{0302}\x{0303}]?'
       r'(?:\s*[\^_]\s*\{\s*\\mathrm\s*\{\s*[A-Za-z]+\s*\}\s*\})?')

LEAD = r'(?![A-Za-z0-9](?<=[A-Za-z0-9\\].))'
TRAIL = r'(?!(?<=[A-Za-z0-9])[A-Za-z0-9])'

def bb(L):
    return (r'(?:\\mathbb\s*\{\s*%s\s*\}|\\mathbf\s*\{\s*%s\s*\}|\\%s(?![A-Za-z])|%s)'
            % (L, L, L, {'R': 'ℝ', 'Z': 'ℤ', 'N': 'ℕ'}[L]))

LP = r'(?:\\left\s*\(|\\[bB]igg?l?\s*\(|\()'
RP = r'(?:\\right\s*\)|\\[bB]igg?r?\s*\)|\))'
SETL = r'(?:\\left\s*\\\{|\\[bB]igg?l?\s*\\\{|\\\{|\{)'
SETR = r'(?:\\right\s*\\\}|\\[bB]igg?r?\s*\\\}|\\\}|\})'

CONST = {
    'RR': bb('R'), 'ZZ': bb('Z'), 'NN': bb('N'),
    'C0': r'(?:C\s*\^\s*\{\s*0\s*\}|C\s*\^\s*0|C⁰)',
    'Linf': r'(?:L\s*\^\s*\{\s*(?:\\infty|∞)\s*\}|L\s*\^\s*(?:\\infty(?![A-Za-z])|∞)|L∞)',
    'L1': r'(?:L\s*\^\s*\{\s*1\s*\}|L\s*\^\s*1(?![0-9])|L¹)',
    'L': r'L(?![A-Za-z0-9])',
    'dist': r'(?:\\mathrm\s*\{\s*dist\s*\}|\\operatorname\s*\{\s*dist\s*\}|(?<![A-Za-z\\])dist(?![A-Za-z]))',
    'dim': r'(?:\\dim(?![A-Za-z])|\\mathrm\s*\{\s*dim\s*\}|(?<![A-Za-z\\])dim(?![A-Za-z]))',
    'lim': r'(?:\\lim(?![A-Za-z])|(?<![A-Za-z\\])lim(?![A-Za-z]))',
    'sup': r'(?:\\sup(?![A-Za-z])|(?<![A-Za-z\\])sup(?![A-Za-z]))',
    'INT': r'(?:\\int(?![A-Za-z])|∫)',
    'INF': r'(?:\\infty(?![A-Za-z])|∞)',
    'EMPTY': r'(?:\\emptyset(?![A-Za-z])|\\varnothing(?![A-Za-z])|∅)',
    'ID': (r'(?:\\mathrm\s*\{\s*[iI]d\s*\}|\\operatorname\s*\{\s*[iI]d\s*\}|\\text\s*\{\s*[iI]d\s*\}'
           r'|(?<![A-Za-z\\])[iI]d(?![A-Za-z]))'),
    'TO': r'(?:\\to(?![A-Za-z])|\\rightarrow(?![A-Za-z])|→|->)',
    'MAPSTO': r'(?:\\mapsto(?![A-Za-z])|↦|\|->)',
    'IN': r'(?:\\in(?![A-Za-z])|∈)',
    'NOTIN': r'(?:\\notin(?![A-Za-z])|∉|∈\x{0338})',
    'TIMES': r'(?:\\times(?![A-Za-z])|×)',
    'CIRC': r'(?:\\circ(?![A-Za-z])|∘)',
    'SUBSET': r'(?:\\subseteq(?![A-Za-z])|\\subset(?![A-Za-z])|⊂|⊆)',
    'SUPSET': r'(?:\\supseteq(?![A-Za-z])|\\supset(?![A-Za-z])|⊃|⊇)',
    'CONG': r'(?:\\cong(?![A-Za-z])|≅)',
    'EQUIV': r'(?:\\equiv(?![A-Za-z])|≡)',
    'IFF': r'(?:\\iff(?![A-Za-z])|\\Leftrightarrow(?![A-Za-z])|⟺|⇔)',
    'LE': r'(?:\\leq?(?![A-Za-z])|\\leqslant(?![A-Za-z])|≤|<=)',
    'GE': r'(?:\\geq?(?![A-Za-z])|\\geqslant(?![A-Za-z])|≥|>=)',
    'NE': r'(?:\\neq?(?![A-Za-z])|≠|=\x{0338}|!=)',
    'FORALL': r'(?:\\forall(?![A-Za-z])|∀)',
    'EXISTS': r'(?:\\exists(?![A-Za-z])|∃)',
    'DIAMOND': r'(?:\\diamond(?![A-Za-z])|⋄|◇)',
    'DOTS': r'(?:\\l?dots(?![A-Za-z])|\\cdots(?![A-Za-z])|…|\.\.\.)',
    'LANG': r'(?:\\langle(?![A-Za-z])|⟨|〈)',
    'RANG': r'(?:\\rangle(?![A-Za-z])|⟩|〉)',
    'NORM': r'(?:\\Vert\s*\{\}|\\Vert(?![A-Za-z])|\\\||‖|\|\|)',
    'MID': (r'(?:\\[bB]igg?\\vert\s*\{\}|\\[bB]igg?\\vert(?![A-Za-z])|\\[bB]igg?\\mid(?![A-Za-z])|\\[bB]igg?\|'
            r'|\\mid(?![A-Za-z])|\\vert\s*\{\}|\\vert(?![A-Za-z])|∣|\||:)'),
    'RESTR': (r'(?:\\[bB]ig\\vert\s*\{\}|\\vert\s*\{\}|\\vert(?![A-Za-z])|\\restriction(?![A-Za-z])'
              r'|\\[bB]ig\||↾|\|)'),
    'AMP': r'&?',
    'LSQ': r'(?:\\left\s*\[|\\[bB]igg?l?\s*\[|\[)',
    'RSQ': r'(?:\\right\s*\]|\\[bB]igg?r?\s*\]|\])',
    '(': LP, ')': RP, '?(': '(?:' + LP + ')?', '?)': '(?:' + RP + ')?',
    '{': SETL, '}': SETR,
    '+': r'\+', '-': r'(?:-|−)', '=': r'=', ',': r',',
    '<': r'(?:<|\\lt(?![A-Za-z]))', '>': r'(?:>|\\gt(?![A-Za-z]))',
    ':': r'(?::|\\colon(?![A-Za-z]))',
}
SUB_UNI = {'0': '₀', '1': '₁', '2': '₂', '3': '₃'}
SUP_UNI = {'+': '⁺', '-': '⁻', '2': '²', '- 1': '⁻¹'}
DIGIT = re.compile(r'^\d+$')


class State:
    def __init__(self):
        self.defined = []          # placeholder names in order of definition
        self.nolead = False

    def copy(self):
        s = State(); s.defined = list(self.defined); s.nolead = self.nolead; return s


def var(name, st, lead=True):
    if st.nolead:
        lead = False; st.nolead = False
    gname = 'v_' + name
    pre = LEAD if lead else ''
    if name in st.defined:
        return pre + r'\k<%s>' % gname + TRAIL
    distinct = ''
    if st.defined:
        distinct = (r'(?!(?:' + '|'.join(r'\k<v_%s>' % d for d in st.defined) + r')'
                    + r'(?!(?<=[A-Za-z0-9])[A-Za-z0-9]))')
    st.defined.append(name)
    return pre + distinct + '(?<%s>%s)' % (gname, SYM) + TRAIL


def tokenize(tpl):
    return tpl.split()


class TemplateError(Exception):
    pass


def parse(toks, i, stop):
    """parse until a token in `stop`; return (list_of_nodes, i).
    Raises TemplateError on any malformed template (never passes silently)."""
    nodes = []
    while True:
        if i >= len(toks):
            if stop:
                raise TemplateError('missing closing token %s' % sorted(stop))
            return nodes, i
        t = toks[i]
        if t in stop:
            if not nodes:
                raise TemplateError('empty group before %r at token %d' % (t, i))
            return nodes, i
        if t in (']', ';;'):
            raise TemplateError('unexpected %r at token %d' % (t, i))
        if t in ('_[', '^[', 'CL[', 'CASES['):
            if t == 'CASES[':
                a, i = parse(toks, i + 1, {';;'})
                b, i = parse(toks, i + 1, {']'})
                nodes.append(('CASES', a, b))
            else:
                inner, i = parse(toks, i + 1, {']'})
                nodes.append((t[:-1], inner))
            i += 1  # skip the verified ']'
        elif t in ('DOT', 'PARTIAL', 'WT'):
            if i + 1 >= len(toks) or not toks[i + 1].startswith('$') or len(toks[i + 1]) < 2:
                raise TemplateError('%s must be followed by a placeholder $name (token %d)' % (t, i))
            nodes.append((t, toks[i + 1])); i += 2
        else:
            nodes.append(('TOK', t)); i += 1


def comp_seq(nodes, st):
    return WS.join(comp(n, st) for n in nodes)


_ctr = [0]


def uniq(prefix):
    _ctr[0] += 1
    return '%s%d' % (prefix, _ctr[0])


def comp(n, st):
    kind = n[0]
    if kind == 'TOK':
        t = n[1]
        if t.startswith('$'):
            return var(t[1:], st)
        if t == 'DIFF':
            st.nolead = True
            return r'(?:\\mathrm\s*\{\s*d\s*\}|d)'
        if DIGIT.match(t):
            return t + r'(?![0-9])'
        if t in CONST:
            return CONST[t]
        raise ValueError('unknown token ' + t)
    if kind in ('_', '^'):
        inner = n[1]
        sep = '_' if kind == '_' else r'\^'
        body = comp_seq(inner, st)
        if len(inner) == 1:
            g = uniq('br')
            rx = sep + r'\s*(?<' + g + r'>\{)?' + WS + body + WS + '(?(' + g + r')\})'
        else:
            rx = sep + r'\s*\{' + WS + body + WS + r'\}'
        has_var = any(x[0] == 'TOK' and x[1].startswith('$') for x in inner) or any(x[0] != 'TOK' for x in inner)
        key = ' '.join(x[1] for x in inner if x[0] == 'TOK')
        uni = None if has_var else (SUB_UNI if kind == '_' else SUP_UNI).get(key)
        if uni:
            rx = '(?:' + rx + '|' + uni + ')'
        return rx
    if kind == 'CL':
        g = uniq('cl')
        body = comp_seq(n[1], st)
        return ('(?:(?<' + g + r'>\\overline\s*\{|\\bar\s*\{)'
                + r'|(?:\\mathrm\s*\{\s*cl\s*\}|\\operatorname\s*\{\s*cl\s*\}|(?<![A-Za-z\\])cl)' + WS + LP + ')'
                + WS + body + WS + '(?(' + g + r')\}|' + RP + ')')
    if kind == 'CASES':
        a, b = n[1], n[2]
        s0 = r'(?:\\begin\s*\{\s*cases\s*\}|' + SETL + ')'
        ra = comp_seq(a, st)
        rb = comp_seq(b, st)
        return (s0 + WS + ra + WS + r'(?:\\\\|;|,)?' + WS + rb + WS
                + r'(?:\\end\s*\{\s*cases\s*\})?')
    if kind == 'DOT':
        g = uniq('dt'); b = uniq('db')
        v = var(n[1][1:], st, lead=False)
        return ('(?:(?<' + g + r'>\\dot)\s*(?<' + b + r'>\{)?\s*)?' + v
                + '(?(' + g + ')(?(' + b + r')\s*\})|(?:\x{0307}|\'))')
    if kind == 'WT':
        g = uniq('wt'); b = uniq('wb')
        v = var(n[1][1:], st, lead=False)
        return ('(?:(?<' + g + r'>\\widetilde|\\tilde)\s*(?<' + b + r'>\{)?\s*)?' + v
                + '(?(' + g + ')(?(' + b + r')\s*\})|\x{0303})')
    if kind == 'PARTIAL':
        v = var(n[1][1:], st, lead=False)
        pre = (r'(?:\\frac\s*\{\s*\\partial\s*\}\s*\{\s*\\partial\s*'
               r'|\\frac\s*\{\s*d\s*\}\s*\{\s*d\s*'
               r'|\\partial\s*_\s*\{?\s*|∂\s*_?\s*\{?\s*|∂\s*/\s*∂\s*|(?<![A-Za-z])d\s*/\s*d\s*)')
        return pre + v + r'(?:\s*\})?'
    raise ValueError(kind)


def compile_template(tpl):
    toks = tokenize(tpl)
    if not toks:
        raise TemplateError('empty template')
    nodes, i = parse(toks, 0, set())
    if i != len(toks):
        raise TemplateError('trailing tokens after position %d' % i)
    _ctr[0] = 0
    end_guard = ('(?!' + WS + '(?:' + CONST['TIMES'] + '|' + CONST['CIRC'] + r'|\+|-|−|_|\^|'
                 + LP + '))')
    return comp_seq(nodes, State()) + end_guard


TITLES = {
 1: 'המערכת', 2: 'המערכת הלא-אוטונומית', 3: 'מצב הסיב', 4: 'תנאי ההתחלה',
 5: 'חוק ההתפתחות הבסיס / אופרטור זרימה', 6: 'התפתחות הסיב / דינמיקה',
 7: 'דינמיקה לא מבוקרת', 8: 'זרימת הרקע', 9: 'הסביבה הדינמית',
 10: 'זרימת מכפלה משופעת — אסימטריה מבנית', 11: 'הזרימה המקומית המלאה',
 12: 'תלות בבסיס', 13: 'תכונות הקו-ציקל', 14: 'אופרטור ההזזה בזמן רציף',
 15: 'הזזת מצב הסביבה', 16: 'זרימת הבסיס המשותפת', 17: 'מרחבי מצבים מורחבים',
 18: 'שלושת הפירוקים למכפלה המשופעת', 19: 'מרחב אותות הבקרה הקבילים',
 20: 'תהליך דו-זמני', 21: 'סגור ההזזות', 22: 'תחום הקיום המקסימלי ותחום ההגדרה',
 23: 'אופרטור שרשור אותות בקרה', 24: 'מסלולים חיוביים ושליליים',
 25: 'קבוצות בקרה וקבוצות בקרה שרשרתיות', 26: 'מושך משיכה לאחור ומושך קדימה',
 27: 'זרימת מכפלה משופעת ליניארית / וריאציונית',
}

def die(msg, code=2):
    sys.stderr.write('gen150: ERROR: ' + msg + '\n')
    sys.exit(code)


def main(argv):
    if len(argv) != 3:
        die('usage: gen150.py SOURCE_27.txt OUTPUT.tsv')
    import unicodedata
    import patterns_150_def as D
    with open(argv[1], encoding='utf-8', newline='') as fh:
        raw = fh.read()
    if '\r' in raw:
        die('%s contains \\r (CR) characters; refusing to guess line endings' % argv[1])
    src = raw.split('\n')
    if src and src[-1] == '':
        src.pop()
    if len(src) != 27:
        die('%s must have exactly 27 lines, found %d' % (argv[1], len(src)))
    for k, line in enumerate(src, 1):
        if not line.startswith('%d. ' % k):
            die('line %d of %s does not start with "%d. "' % (k, argv[1], k))
    if len(D.PATTERNS) != 150:
        die('expected exactly 150 patterns, found %d' % len(D.PATTERNS))
    ids = [p[0] for p in D.PATTERNS]
    if ids != ['P%03d' % k for k in range(1, 151)]:
        die('pattern ids must be exactly P001..P150 in order')
    rows, seen = [], {}
    for pid, item, frag, tpl in D.PATTERNS:
        if not isinstance(item, int) or not 1 <= item <= 27:
            die('%s: item %r out of range 1..27' % (pid, item))
        for name, val in (('fragment', frag), ('template', tpl)):
            if any(c in val for c in '\t\r\n'):
                die('%s: %s contains tab/CR/LF' % (pid, name))
        if frag not in src[item - 1]:
            die('%s: fragment is not a verbatim substring of item %d: %s' % (pid, item, frag))
        try:
            rx = unicodedata.normalize('NFD', compile_template(tpl))
        except TemplateError as e:
            die('%s: bad template: %s' % (pid, e))
        names = []
        for t in tpl.split():
            if t.startswith('$') and t not in names:
                names.append(t)
        canon = ' '.join(('$v%d' % names.index(t)) if t.startswith('$') else t for t in tpl.split())
        dup = seen.get(canon, '')
        seen.setdefault(canon, pid)
        rows.append('\t'.join([pid, str(item), TITLES[item], frag, dup, tpl, rx]))
    with open(argv[2], 'w', encoding='utf-8', newline='\n') as out:
        out.write(HEADER + '\n')
        out.write('\n'.join(rows) + '\n')
    print('wrote %d patterns to %s' % (len(rows), argv[2]))


HEADER = 'id\titem\ttitle_he\tfragment_verbatim\talpha_equivalent_to\ttemplate\tregex_pcre2'

if __name__ == '__main__':
    main(sys.argv)
