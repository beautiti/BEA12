"""Rules shared by 01_extract.py and 03_build.py: population tokens, closed label rules, status tags.
Every rule is a decision of the script author, written out in full."""
import re

# =============================================================== population tokens
# A population is assigned only from an explicit token in the text. No token -> "לא נמצא" (UNSCOPED).
POPRX = [
    ('POP-ALL', r"4[,.]?558|4[,.]?557|כל המשטרים|בכל המשטרים|all regimes|S1\s*(?:\.\.|–|-|…)\s*S11|Ω_\(?r\(|Ω_\{r\("),
    ('POP-S11', r"(?<![\w/.])S11(?![\d\w]|\.\w)|1[,.]?749|1[,.]?748|Ω_S11"),
    ('POP-Z1966', r"(?<![\d,.])1[,.]?966(?![\d])"),
    ('OTHER:SYS-2505', r"2[,.]?505|\bSYS\b"),
    ('OTHER:W328', r"\bW328\b|(?<![\d,])328 (?:השורות|שורות|rows)"),
    ('OTHER:327-pairs', r"(?<![\d,])327 (?:הזוגות|זוגות|pairs)"),
    ('OTHER:R1..R9', r"(?<![\w])R9(?![\d])"),
]
for k in range(1, 11):   # a single regime token; not part of a file name (S2_h.txt); ranges are removed first
    POPRX.append((f'POP-S{k}', r"(?<![\w/.])S%d(?![\d\w]|\.\w)" % k))
POPRX = [(p, re.compile(r)) for p, r in POPRX]
RANGE = re.compile(r"S\d+\s*(?:\.\.|–|-|…)\s*S\d+")


def pops_in(text):
    """POP-ALL from the range S1..S11 itself; every other range (S1..S7, S9–S11) is removed before the single-regime
    tokens are searched, so a range never asserts its end points."""
    out = {p for p, rx in POPRX if p == 'POP-ALL' and rx.search(text)}
    t2 = RANGE.sub(' ', text)
    out |= {p for p, rx in POPRX if p != 'POP-ALL' and rx.search(t2)}
    return sorted(out)


# =============================================================== closed label dictionary and rules
LABELS = ['חוק', 'אילוץ', 'אסימון', 'דטרמיניסטיות', 'לא מסווג']
R_A = re.compile(r'^\s*(חוק|אילוץ|דטרמיניסט)')                       # (a) opens the meaning name
R_B = re.compile(r'^[^:]+:\s*(חוק|אילוץ|דטרמיניסט)')                  # (b) after an ID prefix and a colon
R_C = re.compile(r'\(\s*חוק\s+[A-Z]\w*|[״"]?\s*חוק\s+[A-Z]\w*\s')       # (c) token meaning that names an explicit law
R_D = re.compile(r'(?<![\w])[והבלמשכ]?אילוץ(?![\w])')                 # (d) אילוץ as a whole word, <=1 prefix letter


def label_of(meaning, kind):
    m = R_A.match(meaning) or R_B.match(meaning)
    if m:
        w = m.group(1)
        return ('דטרמיניסטיות' if w.startswith('דטרמיניסט') else w), ('a' if R_A.match(meaning) else 'b')
    if kind == 'token' and R_C.search(meaning):
        return 'חוק', 'c'
    if R_D.search(meaning):
        return 'אילוץ', 'd'
    return ('אסימון', 'default:token') if kind == 'token' else ('לא מסווג', 'default')


# status tags found verbatim in quotes (law basis); the list is the set of tags this script looks for
TAGRX = re.compile(r'\[(מחושב[^\]]*|חושב[^\]]*|נקבע|הגדרה|הגדרת משתמשת|הוכח|מוכח|ממצה)\]')
