"""Beni1 shared definitions: the 14 input items (verbatim), their signatures, population tokens, closed labels.
Every rule here is a decision of Beni1 (the auditor), written in code so that it can be checked and rerun."""
import hashlib, re, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D29 = os.path.join(ROOT, 'inputs', 'duplicates_27199f9')
OUT = os.path.join(ROOT, 'out')

def sha(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()

# ---- the 14 items exactly as the owner wrote them (LaTeX source, byte for byte) ----
ITEMS = {
 1: r"\(x_{t+1} = F(x_t, u_t)\) או \(s' = \delta(s, \sigma)\)",
 2: r"\(\frac{dx}{dt} = f(x(t)), \quad x(t_0) = x_0\)",
 3: r"\(x_{t+1} = \arg\min_{c \in M_t} \Phi(c, x_t, t)\)",
 4: r"\(s_{t+1} = \big(s_t + \Delta(s_t)\big) \bmod K\)",
 5: r"\(s_{t+1} = \big(s_t + \Delta(s_t)\big) \bmod K\)",
 6: r"\(s_{t+1} = \big(s_t + \Delta(s_t)\big) \bmod K\)",
 7: r"\(g(s, c) = \begin{cases} g_1(s) & \text{if } P(s, c) \\ g_2(s) & \text{if } \neg P(s, c) \end{cases}\)",
 8: r"\(\forall x \in X, \forall y_1, y_2 \in Y : \big(y_1 = f(x) \land y_2 = f(x)\big) \implies y_1 = y_2\)",
 9: r"\(\delta : S \times \Sigma \to S, \quad s' = \delta(s, \sigma)\)",
 10: r"\(\delta : S \times \Sigma \to \mathcal{P}(S)\) / \(P(s' \mid s) = \mathbb{P}(S_{t+1} = s' \mid S_t = s)\)",
 11: r"\(y = f(x)\)",
 12: r"\(x_{t+1} = F(x_t, u_t)\)",
 13: r"\(\frac{dx}{dt} = f(x(t)), \quad x(t_0) = x_0\)",
 14: r"\(x_{t+1} = \arg\min_{c \in M_t} \Phi(c, x_t, t)\)",
}
ITEM_KEY = {i: sha(t) for i, t in ITEMS.items()}          # merge key: identical bytes <=> identical key

# ---- signatures: regex families. Each item lists the families that express its mathematical form. ----
NXT = r'(?:_\{?|_)(?:n|t|k)\s*\+\s*1\}?'
FAM = {
 'NEXT_FN':   r'\b[a-zA-Zα-ωΑ-Ω]' + NXT + r'\s*=\s*[A-Za-zΓΘΦΨδ𝒯ℱ][A-Za-z]{0,2}\s*\(',      # x_{n+1} = F(
 'DELTA_APP': r"\b[sqx]\s*['′]\s*=\s*[δΓ]\s*\(",                                                 # s' = δ(
 'DELTA_SIG': r'[δΓF]\s*:\s*[A-Z𝒮𝒬𝒳𝒟]\s*[×x]\s*[ΣΓ𝒰A-Z𝒯]\s*(?:→|->)\s*[A-Z𝒮𝒬𝒳𝒟]',               # δ: S×Σ → S / P(S)
 'POWERSET':  r'(?:→|->)\s*(?:𝒫|\\mathcal\{P\}|P\(|2\^)\s*\(?[A-Z𝒮𝒬]',                         # → P(S)
 'COND_PROB': r"P\(\s*[sx]\s*['′]\s*[|∣]\s*[sx]|ℙ\s*\(\s*S_|transition probabilit|הסתברות מעבר",
 'ODE':       r'\bd[a-z]\s*/\s*dt\b|\\frac\{d[a-z]\}\{dt\}|ẋ|\bODE\b|differential equation|משוואה דיפרנציאלית|משוואות דיפרנציאליות',
 'ARGMIN':    r'arg\s*min|argmin|\\arg\\min',
 'MOD_REC':   r'\b[a-zA-Zφ]' + NXT + r'\s*(?:=|≡)\s*\(?\s*[a-zA-Zφ](?:_\{?|_)(?:n|t)\}?\s*\+[^|]{0,60}?\bmod\b',
 'CASES':     r'\\begin\{cases\}|\bpiecewise\b|פונקציה מפוצלת|מוגדרת למקוטעין|\bg\s*\(\s*s\s*,\s*c\s*\)',
 'DETERM':    r'דטרמיניסט|\bdeterministic|\bdeterminism|\bsingle-valued\b|y_1\s*=\s*y_2|functional dependenc',
 'Y_EQ_FX':   r'\b[a-zA-Z]\s*=\s*f\s*\(\s*[a-zA-Z]\s*\)',
}
ITEM_FAMS = {
 1: ['NEXT_FN', 'DELTA_APP'],
 2: ['ODE'], 13: ['ODE'],
 3: ['ARGMIN'], 14: ['ARGMIN'],
 4: ['MOD_REC'], 5: ['MOD_REC'], 6: ['MOD_REC'],
 7: ['CASES'],
 8: ['DETERM'],
 9: ['DELTA_SIG', 'DELTA_APP'],
 10: ['POWERSET', 'COND_PROB'],
 11: ['Y_EQ_FX'],
 12: ['NEXT_FN'],
}
FAM_RE = {k: re.compile(v, re.I if k in ('DETERM', 'ODE', 'CASES', 'COND_PROB') else 0) for k, v in FAM.items()}

# ---- populations ----
REGIMES = ['S%d' % i for i in range(1, 12)]
POP_MAIN = ['POP-ALL', 'POP-S11']                 # main truth document
POP_SEPARATE = ['POP-Z1966', 'POP-S9', 'POP-S7', 'POP-S2']   # separate report (owner: not relevant, keep apart)
POP_OTHER_REGIMES = ['POP-S1', 'POP-S3', 'POP-S4', 'POP-S5', 'POP-S6', 'POP-S8', 'POP-S10']

RANGE_RE = re.compile(r'(?<![A-Za-z0-9_])S(\d{1,2})\s*(?:–|—|-|\.\.|…|עד)\s*S(\d{1,2})(?![0-9])')
SING_RE = re.compile(r'(?<![A-Za-z0-9_\-–])S(\d{1,2})(?![0-9_])')
REGIME_CTX = re.compile(r'משטר|regime|segment|מקטע|\bS_r\b')
CNT = [
 (re.compile(r'(?<![0-9,.])4[,.]?55[78](?![0-9])'), 'POP-ALL'),
 (re.compile(r'כל המשטרים|all regimes', re.I), 'POP-ALL'),
 (re.compile(r'(?<![0-9,.])1[,.]?74[89](?![0-9])'), 'POP-S11'),
 (re.compile(r'(?<![0-9,.\-/])1[,.]?966(?![0-9,\-])'), 'POP-Z1966'),
 (re.compile(r'(?<![0-9,.])2[,.]?505(?![0-9])'), 'OTHER:2505'),
 (re.compile(r'\bW328\b|(?<![0-9,.])32[78]/32[78](?![0-9])'), 'OTHER:W328'),
]

def populations(text):
    """Explicit population tokens in a statement (Beni1 rule). Returns a sorted list; [] = UNSCOPED."""
    pops = set(); t = text
    for m in RANGE_RE.finditer(text):
        a, b = int(m.group(1)), int(m.group(2))
        if 1 <= a < b <= 11:
            pops.add('POP-ALL' if (a, b) == (1, 11) else 'RANGE:S%d-S%d' % (a, b))
    t = RANGE_RE.sub(' ', text)
    sing = [int(m.group(1)) for m in SING_RE.finditer(t) if 1 <= int(m.group(1)) <= 11]
    ctx = bool(REGIME_CTX.search(text)) or len(set(sing)) >= 2
    for n in set(sing):
        if n == 11 or ctx: pops.add('POP-S%d' % n)
    for rx, p in CNT:
        if rx.search(text): pops.add(p)
    return sorted(pops)

# ---- closed label dictionary ----
LABELS = ['חוק', 'אילוץ', 'אסימון', 'דטרמיניסטיות', 'לא מסווג']
LAB_RULES = [   # (label, rule id, regex) — first match wins; חוק/אילוץ before דטרמיניסטיות before אסימון
 ('חוק',  'a:start',  re.compile(r'^[\s\-*#>|∣"“…]*חוק(?:\s|\*|"|:|$)')),
 ('חוק',  'b:prefix', re.compile(r'^[^:]+:\s*\**\s*חוק(?:\s|\*|:|$)')),          # owner: ^[^:]+:\s*(?:חוק|אילוץ|דטרמיניסטי)
 ('חוק',  'c:cell',   re.compile(r'(?:סוג|מעמד|kind|type)\s*[:=]\s*\**\s*חוק|[|∣]\s*\**\s*חוק(?:\s|\*|:|[|∣])')),
 ('אילוץ', 'a:start',  re.compile(r'^[\s\-*#>|∣"“…]*אילוץ')),
 ('אילוץ', 'b:prefix', re.compile(r'^[^:]+:\s*\**\s*אילוץ')),
 ('אילוץ', 'c:cell',   re.compile(r'(?:סוג|מעמד|kind|type)\s*[:=]\s*\**\s*אילוץ|[|∣]\s*\**\s*אילוץ(?:\s|\*|:|[|∣])')),
 ('דטרמיניסטיות', 'b:prefix', re.compile(r'^[^:]+:\s*\**\s*דטרמיניסט')),
 ('דטרמיניסטיות', 'd:word', re.compile(r'דטרמיניסט|\bdeterministic|\bdeterminism', re.I)),
]

def label(text, kind):
    for lab, rid, rx in LAB_RULES:
        if rx.search(text): return lab, rid
    if kind == 'token': return 'אסימון', 'e:token-row'
    return 'לא מסווג', 'none'

BASIS_RE = re.compile(r'\[(?:מחושב[^\]]*|חושב[^\]]*|נקבע|הגדרה|הוכח|מוכח|מופרך|נמסר|computed[^\]]*)\]')
def basis_tags(text):
    return [m.group(0) for m in BASIS_RE.finditer(text)]

# codes (labels) and tokens inside a statement, for the per-population index (same patterns as METHOD.md §2, simplified)
CODE_RE = re.compile(r'(?<![A-Za-z0-9_])([A-Z]{1,4}-?\d{1,4}[a-z]?(?:\.\d+)?)(?![0-9])')
TOKEN_RE = re.compile(r'[α-ωΑ-Ωϕ𝒟𝒯𝓢𝒞𝓜𝒳𝒰ℙ𝒫](?:_\{?[A-Za-z0-9+]+\}?)?')
def codes_tokens(text):
    return sorted(set(CODE_RE.findall(text))), sorted(set(TOKEN_RE.findall(text)))
