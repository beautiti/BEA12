#!/usr/bin/env python3
"""Phase 1 builder: input inventory, closed label dictionary, schema, registry.

Reads ONLY the 29 files of mapping/duplicates/ at commit 27199f9 (via git cat-file,
never the working tree), plus `git for-each-ref` of the two repositories for the
branch-existence column. Writes into mapping/truth/.

Every number in the Phase-1 outputs comes from this script. Every rule below is a
decision of the builder (stated in the code and in README_PHASE1.md); none is a
rule of the system under study.

Usage: python3 build_phase1.py [--repo /home/user/Mor] [--mor99 /home/user/mor99]
"""
import argparse, collections, csv, gzip, hashlib, io, json, os, re, subprocess, sys, datetime

COMMIT = '27199f9'
SRC_DIR = 'mapping/duplicates'

ap = argparse.ArgumentParser()
ap.add_argument('--repo', default='/home/user/Mor')
ap.add_argument('--mor99', default='/home/user/mor99')
ap.add_argument('--out', default=None)
ap.add_argument('--diff-name', default='registry_diff.tsv')
args = ap.parse_args()
OUT = args.out or os.path.join(args.repo, 'mapping/truth')
RAW = os.path.join(OUT, 'raw')
os.makedirs(RAW, exist_ok=True)
csv.field_size_limit(1 << 30)


def git(*a, repo=None):
    return subprocess.run(['git', '-C', repo or args.repo, *a], check=True,
                          stdout=subprocess.PIPE).stdout


# ---------------------------------------------------------------- 1. the 29 files
tree = git('ls-tree', '-r', COMMIT, '--', SRC_DIR).decode().splitlines()
FILES = []  # (relpath, blob, text)
for ln in tree:
    meta, path = ln.split('\t', 1)
    blob = meta.split()[2]
    data = git('cat-file', 'blob', blob)
    disk = os.path.join(args.repo, path)
    same = 'yes' if os.path.exists(disk) and open(disk, 'rb').read() == data else 'no'
    text_bytes = gzip.decompress(data) if path.endswith('.gz') else data
    rel = path[len(SRC_DIR) + 1:]
    FILES.append(dict(rel=rel, blob=blob, sha256=hashlib.sha256(data).hexdigest(),
                      bytes=len(data), text=text_bytes.decode('utf-8', 'replace'),
                      same_as_worktree=same))
assert len(FILES) == 29, f'expected 29 files, got {len(FILES)}'
with open(os.path.join(RAW, 'files29.tsv'), 'w', newline='') as fh:
    w = csv.writer(fh, delimiter='\t', lineterminator='\n')
    w.writerow(['n', 'path', 'blob', 'sha256_of_blob', 'bytes', 'text_lines', 'identical_to_worktree'])
    for i, f in enumerate(FILES, 1):
        w.writerow([i, f['rel'], f['blob'], f['sha256'], f['bytes'], f['text'].count('\n'), f['same_as_worktree']])


def line_of(f, pos):
    return f['text'].count('\n', 0, pos) + 1


def find_literal(s):
    """count of occurrences of literal s in all 29 files; first location file:line"""
    n, first, nfiles = 0, '', 0
    for f in FILES:
        c = f['text'].count(s)
        if c:
            nfiles += 1
            if not first:
                first = f"{f['rel']}:{line_of(f, f['text'].find(s))}"
            n += c
    return n, nfiles, first


def find_regex(rx):
    r = re.compile(rx)
    n, first, nfiles = 0, '', 0
    for f in FILES:
        ms = list(r.finditer(f['text']))
        if ms:
            nfiles += 1
            if not first:
                first = f"{f['rel']}:{line_of(f, ms[0].start())}"
            n += len(ms)
    return n, nfiles, first


# ------------------------------------------- 2. one pass: every ID-shaped string
SHAPE = re.compile(r'(?<![\w.\-])((?:G\d-D\d{1,3})|(?:[A-ZΓ]{1,3}(?:-[A-Z]{0,2})?\d{1,3}(?:[.\-]\d{1,3})?))(?![\w])')
IDSEEN = {}  # token -> [count, nfiles, firstloc]
for f in FILES:
    seen_here = set()
    for m in SHAPE.finditer(f['text']):
        tok = m.group(1)
        e = IDSEEN.get(tok)
        if e is None:
            e = IDSEEN[tok] = [0, 0, f"{f['rel']}:{line_of(f, m.start())}"]
        e[0] += 1
        if tok not in seen_here:
            seen_here.add(tok)
            e[1] += 1


def lookup_id(tok):
    e = IDSEEN.get(tok)
    return (e[0], e[1], e[2]) if e else (0, 0, '')


# ------------------------------------------------------------- helpers / rows
ROWS = []
HEB_GROUPS = {
    'G1': 'אסימוני רשומה, מצב ומשתני יסוד',
    'G2': 'אסימוני זמן, לוח שנה ומזהים',
    'G3': 'אסימוני מסגרת ומשטרים',
    'G4': 'אסימוני מרחבי מצבים, פוליטופים וקידודים',
    'G5': 'אסימוני חוקים, אקסיומות, ספים ומפעילי אוטומט',
    'G6': 'תוויות ביקורת, מזהי טענות ותגי סטטוס',
    'A7': 'פרק 7: פריטים שהאלגוריתם מונה בשמם',
    'BR': 'ענף לסריקה (פרק 7, שלב 1)',
    'NUM': 'מספר מסוכם ב-totals.json',
    'UNC': 'לא מסווג',
}


def pid(section, key):
    return f"{section}-{hashlib.sha1((section + '|' + key).encode()).hexdigest()[:8]}"


def add(section, key, item, groups, label, found, location, included, reason, status, extra=None):
    ROWS.append(dict(id=pid(section, key), section=section, item=item,
                     group=';'.join(groups) if groups else 'UNC', label=label,
                     found_in_29=('כן' if found else 'לא'), location=location,
                     included=('נכלל' if included else 'לא נכלל'), reason=reason,
                     registry_status=status, extra=extra or ''))


# ------------------------------------------- 3. curated strings and meanings
def read_tsv_with_lines(rel):
    f = next(x for x in FILES if x['rel'] == rel)
    rd = csv.reader(io.StringIO(f['text']), delimiter='\t')
    hdr = next(rd)
    out = []
    for i, row in enumerate(rd, 2):
        out.append((i, dict(zip(hdr, row))))
    return out


CM = read_tsv_with_lines('raw/curated_meanings.tsv')

# group rules (builder's decision): a meaning joins every group whose regex matches
# its meaning text; a meaning matching none is "UNC" (לא מסווג).
GROUP_RX = {
    'G1': r'רשומה|מצב|הרכיב|רכיב|עמודת|השישייה|x_|x₁|x₂|x₅|x₆|Abc|s_n|וקטור ה|sort\(x|קואורדינט|\(x,\s?C\)|C ∈ x|C∉x|ההיסטוריה|H_n',
    'G2': r'זמן|יום|ימים|שבוע|תאריך|לוח|mod 7|φ|ראשון|שלישי|שני =|מרווח|\bid\b|מונ(?:ה|י)|added|replaced|משבצ|19\d\d|20\d\d|\bh_n|d_n|t_n|Tue|Sat|cal|מניית',
    'G3': r'משטר|מסגרת|מקטע|S1\.\.S11|S1\s?<|S11|R1–R9|N_A|K_r|שכבה|השליש|SYS',
    'G4': r'מרחב|פוליטופ|פאה|פאות|סימפלקס|Δ|סריג|שריג|colex|lex|rank|דרג(?:ה|ות)|קידוד|\bz\b|Ω|P_128|conv|קונוס|חרוט|קליפ|Ehrhart|ממד|חבורה|AGL|S_7|ℤ|36Δ|Λ|מטריק|נורמה|\bL1\b|ℓ1|הטלה|ביג׳קציה|Ψ|Φ|\bתא\b|Cell|f-וקטור|על-מישור|אוטומורפיזמ|שיקוף|רטרקציה|סיב',
    'G5': r'חוק|אקסיומ|סף|מסנן|E1–E7|E2–E7|אוטומט|Mealy|δ|כלל המעבר|פונקציית המעבר|פונקציית הפלט|אלפבית|Γ|Θ|איפוס|שימור|התכנסות|מעבר|כלל|פרדיקט|אילוץ|MDL',
    'G6': r'בדיקה|ביקורת|ממצא|פריט|טענה|שאלה|קריטריון|מזהה|מזהי|קוד |תג|סטטיסטיקה|מדד|חומר|תרחיש|יחידה|נושא|סעיף|שגיאה|תיקון|סיכום מקור|החלטה|הכרעה|עובדה|עיקרון|לסוכן|אישור|MATCH|TAUT|\[(?:נקבע|מחושב|מוכח|נשלל|הגדרה|נתון|אמפירי|מסגרת|עיקרון|אובייקט|קידוד|נורמה|אוכלוסייה|מוסכמה)\]|בטבלת|הנחה|מבחן|סתירה|תעודה|אופרטור ביקורת|תיקיית|שם קטע|נתיב קובץ|הסוכן|נפסל|פסולה|נשלל',
}
GROUP_RE = {g: re.compile(rx) for g, rx in GROUP_RX.items()}

# label rules (builder's decision): a label is attached only when the source's own
# meaning name says the word literally. Otherwise "לא מסווג". No new label exists.
# Label rules (v2, after the owner's decision of 2026-12-06, fix 1):
#  (a) the word opens the meaning name: "חוק האיפוס A1", "אילוץ נגזר D1";
#  (b) the word opens the text after an ID prefix and a colon: "X: חוק ...";
#  (c) a token meaning that names an explicit law in parentheses, "(חוק M4 ...)",
#      gets חוק instead of the default אסימון;
#  (d) אילוץ as a whole word anywhere, one Hebrew prefix letter allowed ("באילוץ").
# A mention such as "הוצג כחוק", "החוקיים", "למחוק" does not attach a label.
LABEL_WORDS = [('חוק', r'חוק|law'), ('אילוץ', r'אילוץ|constraint'),
               ('דטרמיניסטיות', r'דטרמיניסטי\w*|determinis\w*')]


def label_for_meaning(kind, text):
    t = text.strip()
    for lab, w in LABEL_WORDS:
        if re.match(r'^\W*(?:%s)(?![א-תA-Za-z])' % w, t, re.I) or \
           re.match(r'^[^:]+:\s*(?:%s)(?![א-תA-Za-z])' % w, t, re.I):
            return lab
    if kind == 'token' and re.search(r'\(חוק [A-Z]', t):
        return 'חוק'
    if re.search(r'(?<![א-ת])[בוהלמשכ]?אילוץ(?![א-ת])', t):
        return 'אילוץ'
    return 'אסימון' if kind == 'token' else 'לא מסווג'


by_string = collections.OrderedDict()
for ln, r in CM:
    by_string.setdefault((r['kind'], r['string']), []).append((ln, r))

law_ids = []
for (kind, s), rows in by_string.items():
    counted = [(ln, r) for ln, r in rows if r['counted'] == 'yes']
    sgroups = set()
    for ln, r in counted:
        mg = [g for g, rx in GROUP_RE.items() if rx.search(r['meaning'])]
        sgroups.update(mg)
        lab = label_for_meaning(kind, r['meaning'])
        add('MEA', f"{kind}|{s}|{r['meaning_id']}", f"{s} :: {r['meaning_id']} :: {r['meaning']}",
            sorted(mg), lab, True, f"raw/curated_meanings.tsv:{ln}", True,
            f"משמעות נספרת בשכבה המאומתת: {r['n_lines']} שורות ב-{r['n_files']} קבצים (curated_meanings.tsv, counted=yes)",
            'מתועד בקובץ', extra=f"string={s};kind={kind}")
        if lab == 'חוק':
            law_ids.append(ROWS[-1]['id'])
    mult = len(counted)
    first_ln = rows[0][0]
    add('TOK' if kind == 'token' else 'LAB', f"curated|{s}",
        s, sorted(sgroups), 'אסימון' if kind == 'token' else 'לא מסווג', True,
        f"raw/curated_meanings.tsv:{first_ln}", True,
        f"שכבה מאומתת (curated); ריבוי {mult}; {len(rows) - mult} דליים לא נספרים (__unmatched/שיוריים)",
        'מתועד בקובץ', extra=f"layer=curated;multiplicity={mult}")

# ------------------------------------------- 4. automatic layer (not read)
AM = read_tsv_with_lines('raw/auto_multiplicity.tsv')
cur_strings = {s for (_, s) in by_string}
METHOD_QUOTE = 'המספרים בשכבה הזו לא נקראו בידי אדם'
assert METHOD_QUOTE in next(x for x in FILES if x['rel'] == 'METHOD.md')['text']
n_auto = 0
for ln, r in AM:
    if int(r['mult_all']) >= 2 and r['string'] not in cur_strings:
        n_auto += 1
        kind = r['kind']
        add('TOK' if kind == 'token' else 'LAB', f"auto|{kind}|{r['string']}", r['string'], [],
            'אסימון' if kind == 'token' else 'לא מסווג', True, f"raw/auto_multiplicity.tsv:{ln}", False,
            f"שכבה אוטומטית, {r['mult_all']} אשכולות; METHOD.md §3: \"{METHOD_QUOTE}\"",
            'דורש בירור', extra=f"layer=auto;mult_all={r['mult_all']}")

# ------------------------------------------- 5. claim-ID families (owner section א)
def rng(prefix, a, b, width=0, suffix=''):
    return [f"{prefix}{str(i).zfill(width)}{suffix}" for i in range(a, b + 1)]


FAMILIES = [
    ('P-001 .. P-200+', rng('P-', 1, 200, 3), re.compile(r'^P-(\d{3})$'), lambda m: int(m.group(1)) > 200),
    ('P001..P189', rng('P', 1, 189, 3), None, None),
    ('RX01 .. RX44', rng('RX', 1, 44, 2), None, None),
    ('COP-1 .. COP-9', rng('COP-', 1, 9), None, None),
    ('CO-M1..M4', rng('CO-M', 1, 4), None, None),
    ('CO-C3', ['CO-C3'], None, None),
    ('M-B001..M-B146', rng('M-B', 1, 146, 3), None, None),
    ('M-O001..M-O047', rng('M-O', 1, 47, 3), None, None),
    # owner's decision 2026-12-06, fix 3: the real sub-ranges, no G6.*
    ('G1.1..G8.3 (G1.1..G1.7, G2.1..G2.5, G3.1..G3.5, G4.1..G4.3, G5.1..G5.4, G7.1..G7.2, G8.1..G8.2)',
     [f"G{a}.{b}" for a, hi in ((1, 7), (2, 5), (3, 5), (4, 3), (5, 4), (7, 2), (8, 2)) for b in range(1, hi + 1)],
     None, None),
    ('G003', ['G003'], None, None),
    ('G5-D17', ['G5-D17'], None, None),
    ('N01..N29', rng('N', 1, 29, 2), None, None),
    ('Z01..Z19', rng('Z', 1, 19, 2), None, None),
    ('Γ-01..Γ-23', rng('Γ-', 1, 23, 2), None, None),
    ('S001..S016', rng('S', 1, 16, 3), None, None),
    ('U004', ['U004'], None, None),
    ('K001..K013', rng('K', 1, 13, 3), None, None),
    ('C001..C006', rng('C', 1, 6, 3), None, None),
    ('B009..B017', rng('B', 9, 17, 3), None, None),
    ('F001..F015', rng('F', 1, 15, 3), None, None),
    ('T2-18', ['T2-18'], None, None),
    ('T2-41', ['T2-41'], None, None),
    ('NG3, NG4, NG7', ['NG3', 'NG4', 'NG7'], None, None),
    ('NP8..NP11', rng('NP', 8, 11), None, None),
]


def unpadded(tok):
    m = re.match(r'^(.*?)(0+)(\d+)$', tok)
    return m.group(1) + m.group(3) if m else None


fam_stats = []
for spec, ids, extra_rx, extra_ok in FAMILIES:
    ids = list(ids)
    extras = []
    if extra_rx:
        for tok in sorted(IDSEEN):
            m = extra_rx.match(tok)
            if m and extra_ok(m) and tok not in ids:
                extras.append(tok)
    nf = 0
    for tok in ids + extras:
        c, nfil, loc = lookup_id(tok)
        alt = unpadded(tok)
        altinfo = ''
        if alt and alt != tok:
            ac, anf, aloc = lookup_id(alt)
            altinfo = f"צורה ללא אפסים {alt}: {ac} הופעות" + (f" (ראשונה {aloc})" if ac else '')
        found = c > 0
        nf += found
        why_extra = 'נוסף: נמצא בקבצים מעבר לפירוש הטווח' if tok in extras else ''
        add('CID', tok, tok, ['G6'], 'לא מסווג', found,
            (f"{loc} ({c} הופעות ב-{nfil} קבצים)" if found else ''),
            found,
            (f"מזהה מתוך הטווח '{spec}' מופיע ב-29 הקבצים" if found else f"לא נמצא ב-29 הקבצים (טווח '{spec}')")
            + (f"; {why_extra}" if why_extra else ''),
            'מתועד בקובץ' if found else 'דורש בירור', extra=altinfo)
    fam_stats.append((spec, len(ids), len(extras), nf))

# ------------------------------------------- 6. status tags (owner sections ב, ג)
SM_TAGS = ['[אובייקט]', '[קידוד]', '[נורמה]', '[אוכלוסייה]', '[מוסכמה]']
ORIGIN = ['[נקבע]', '[מחושב]', '[הגדרת משתמשת]', '[נתון]', '[עיקרון]', '[מסגרת]', '[טקסט מודבק]']
VALID = ['[מוכח]', '[ממצה]', '[אימות בלתי תלוי]', '[אמפירי]', '[נשלל]', '[הוכרע]']
AUTO = ['MATCH', 'PARTIAL', 'OPEN', 'REFUTED', 'ANALYTIC IDENTITY', 'CONFLICT KEPT SIDE BY SIDE', 'DECISION AS WRITTEN']
REGT = ['מתועד בקובץ', 'שוחזר', 'דורש בירור']
TAG_SETS = [('ב: תג טענה (SM, P-026)', SM_TAGS), ('ג: תג מקור והיווצרות', ORIGIN),
            ('ג: תג תוקף מתמטי', VALID), ('ג: תג ביקורת אוטומטית', AUTO), ('ג: תג מרשם מחייב (P-027)', REGT)]
for setname, tags in TAG_SETS:
    for t in tags:
        if re.fullmatch(r'[A-Z ]+', t):
            c, nfil, loc = find_regex(r'(?<![A-Za-z_])' + re.escape(t) + r'(?![A-Za-z_])')
        elif t.startswith('['):
            c, nfil, loc = find_literal(t)
        else:  # Hebrew phrase as whole words; one optional prefix letter allowed
            c, nfil, loc = find_regex(r'(?<![א-ת])[והבלמשכ]?' + re.escape(t) + r'(?![א-ת])')
        bare = ''
        if t.startswith('['):
            bc, _, _ = find_literal(t[1:-1])
            bare = f"המילה בלי סוגריים: {bc} הופעות"
        add('TAG', f"{setname}|{t}", t, ['G6'], 'לא מסווג', c > 0,
            f"{loc} ({c} הופעות ב-{nfil} קבצים)" if c else '', c > 0,
            (f"{setname}; מופיע ב-29 הקבצים" if c else f"{setname}; לא נמצא ב-29 הקבצים בצורה המדויקת"),
            'מתועד בקובץ' if c else 'דורש בירור', extra=bare)

# ------------------------------------------- 7. items named in owner section 7
A7 = [
    ('δ (אופרטור בלי מימוש/הגדרה סגורה)', r'δ'),
    ('λ (אופרטור בלי מימוש/הגדרה סגורה)', r'λ'),
    ('I_{j_n}', r'I_\{?j_\{?n\}?\}?'),
    ('Ψ_Θ', r'Ψ_\{?Θ\}?|\\Psi_\{?\\Theta'),
    ('מספר הסיביות של המפתח הנסתר מעל 519', r'(?<![\d,.])519(?![\d,.]\d)[^\n]{0,80}(?:bit|ביט|סיבי)|(?:bit|ביט|סיבי)[^\n]{0,80}(?<![\d,.])519(?![\d,.]\d)'),
    ('סקאלת z בקובץ 63 מול colex', r'(?<![\w])63_[^\n]{0,200}colex|colex[^\n]{0,200}(?<![\w])63_'),
    ('ספירת 9 מול 11 משטרים', r'(?<!\d)9 משטרים|(?<!\d)11 משטרים|R1–R9|R1\.\.R9'),
    ('התנגשות הסימון Γ בין B017 ל-SMF §9', r'B017[^\n]{0,300}SMF|SMF[^\n]{0,300}B017'),
    ('Δz ≡ ΔC (mod 7)', r'Δz\s*≡\s*ΔC|ΔC\s*≡\s*Δz'),
    ('ספים E2..E7 בעלי 6 חריגות', r'E2\s?(?:\.\.|–|-)\s?E7[^\n]{0,200}(?<!\d)6 חריג|6 חריג[^\n]{0,200}E2\s?(?:\.\.|–|-)\s?E7'),
    ('token_occurrence_index.tsv (קובץ שהאלגוריתם מבקש)', r'token_occurrence_index'),
]
for name, rx in A7:
    c, nfil, loc = find_regex(rx)
    add('A7', name, name, ['A7'], 'לא מסווג', c > 0, f"{loc} ({c} הופעות ב-{nfil} קבצים; regex {rx})" if c else f"regex {rx}",
        c > 0, ('מופיע ב-29 הקבצים' if c else 'לא נמצא ב-29 הקבצים'),
        'מתועד בקובץ' if c else 'דורש בירור')

# ------------------------------------------- 8. branches named in section 7
refs_mor = git('for-each-ref', '--format=%(refname)').decode().split()
refs_99 = git('for-each-ref', '--format=%(refname)', repo=args.mor99).decode().split()
for b in ['Mor', 'Mor99', 'admiring-babbage-6frgmj', 'fix-dynamic-system-state-1749-lbkkhg', 'titi2',
          'simplex-merge', 'mathematical-spaces', 'determined-hamilton']:
    c, nfil, loc = find_regex(r'(?<![\w\-])' + re.escape(b) + r'(?![\w])')
    rm = [r for r in refs_mor if b in r]
    r9 = [r for r in refs_99 if b in r]
    note = f"refs ב-Mor: {len(rm)}; refs ב-mor99: {len(r9)}"
    if rm or r9:
        note += ' (' + ', '.join((rm + r9)[:3]) + ')'
    add('BR', b, b, ['BR'], 'לא מסווג', c > 0, f"{loc} ({c} הופעות ב-{nfil} קבצים)" if c else '', c > 0,
        ('שם מופיע ב-29 הקבצים; ' if c else 'לא נמצא ב-29 הקבצים; ') + note,
        'מתועד בקובץ' if c else 'דורש בירור')

# ------------------------------------------- 9. numbers in totals.json
TOT = json.loads(next(x for x in FILES if x['rel'] == 'totals.json')['text'])
for k, v in TOT.items():
    if isinstance(v, dict):
        for kk, vv in v.items():
            add('NUM', f"{k}.{kk}", f"{k}[{kk}] = {vv}", ['NUM'], 'לא מסווג', True, 'totals.json', True,
                'מספר שהמבקר הקודם חישב; יחושב מחדש בשלב 2 מהקבצים הגולמיים', 'מתועד בקובץ')
    else:
        add('NUM', k, f"{k} = {v}", ['NUM'], 'לא מסווג', True, 'totals.json', True,
            'מספר שהמבקר הקודם חישב; יחושב מחדש בשלב 2 מהקבצים הגולמיים', 'מתועד בקובץ')

# ------------------------------------------- fix 4: one row per string
# A string that has a row in a dedicated section (CID/TAG/A7/BR) keeps only that row;
# its LAB/TOK row (automatic layer, or curated layer) is dropped and noted in `extra`.
# An automatic-layer string that also has a curated LAB/TOK row keeps the curated row.
DEDUP_REMOVED = []  # (id, item, section, layer, kept_id, kept_section)
dedicated = {r['item']: r for r in ROWS if r['section'] in ('CID', 'TAG', 'A7', 'BR')}
curated_rows = {r['item']: r for r in ROWS if r['section'] in ('LAB', 'TOK') and 'layer=curated' in r['extra']}
keep = []
for r in ROWS:
    if r['section'] in ('LAB', 'TOK'):
        layer = 'auto' if 'layer=auto' in r['extra'] else 'curated'
        k = dedicated.get(r['item']) or (curated_rows.get(r['item']) if layer == 'auto' else None)
        if k is not None and k is not r:
            DEDUP_REMOVED.append((r['id'], r['item'], r['section'], layer, k['id'], k['section']))
            note = f"גם מחרוזת בשכבה {'המאומתת' if layer == 'curated' else 'האוטומטית'} ({r['extra']}); שורת {r['section']} {r['id']} אוחדה לכאן"
            k['extra'] = (k['extra'] + '; ' if k['extra'] else '') + note
            continue
    keep.append(r)
ROWS[:] = keep
n_auto = sum(1 for r in ROWS if 'layer=auto' in r['extra'] and r['section'] in ('LAB', 'TOK'))
with open(os.path.join(RAW, 'dedup_removed.tsv'), 'w', newline='') as fh:
    w = csv.writer(fh, delimiter='\t', lineterminator='\n')
    w.writerow(['removed_id', 'item', 'section', 'layer', 'kept_id', 'kept_section'])
    w.writerows(DEDUP_REMOVED)

# ------------------------------------------- write INVENTORY.tsv
ids = [r['id'] for r in ROWS]
assert len(ids) == len(set(ids)), 'id collision'
COLS = ['n', 'id', 'section', 'item', 'group', 'label', 'found_in_29', 'location', 'included', 'reason', 'registry_status', 'extra']
with open(os.path.join(OUT, 'INVENTORY.tsv'), 'w', newline='') as fh:
    w = csv.writer(fh, delimiter='\t', lineterminator='\n')
    w.writerow(COLS)
    for i, r in enumerate(ROWS, 1):
        w.writerow([i] + [r[c].replace('\t', ' ').replace('\n', ' ') for c in COLS[1:]])

# ------------------------------------------- LABELS.json (closed dictionary)
NOT_FOUND = 'לא נמצא'
attempt = ('ניסיון שליפה ב-2026-12-06 נחסם ברשת הסשן: en.wikipedia.org, encyclopediaofmath.org, '
           'mathworld.wolfram.com, ncatlab.org (proxy 403 / DNS). בקורפוס של המאגר אין ציטוט מילולי של הגדרה מספר/מאמר עבור המונח.')
LABELS = {
    'closed': True,
    'policy': 'אסור להמציא תווית. פריט שלא מתאים מסומן "לא מסווג" ואינו מקבל שם חדש. ההגדרות מצוטטות מילולית מהקורפוס המתמטי בלבד; כשאין ציטוט נכתב "לא נמצא".',
    'labels': [
        {'label': 'חוק', 'en': 'law', 'definition_verbatim': NOT_FOUND, 'source': None, 'attempt': attempt},
        {'label': 'אילוץ', 'en': 'constraint', 'definition_verbatim': NOT_FOUND, 'source': None, 'attempt': attempt},
        {'label': 'אסימון', 'en': 'token', 'definition_verbatim': NOT_FOUND, 'source': None, 'attempt': attempt},
        {'label': 'דטרמיניסטיות', 'en': 'determinism', 'definition_verbatim': NOT_FOUND, 'source': None, 'attempt': attempt},
    ],
    'fallback': {'label': 'לא מסווג', 'is_label': False, 'meaning': 'פריט שלא מתאים לאף תווית במילון'},
    'assignment_rules_builder_decision': {
        'meaning_rows': 'חוק אם בשם המשמעות מופיע /חוק|law/; אחרת אילוץ אם /אילוץ|constraint/; אחרת דטרמיניסטיות אם /דטרמיניסט|determinis/; אחרת אסימון אם kind=token; אחרת לא מסווג',
        'string_rows': 'אסימון אם kind=token (לפי METHOD.md §2 של המבקר הקודם); אחרת לא מסווג',
        'all_other_rows': 'לא מסווג',
    },
    'not_requested_candidates_seen_in_repo': [
        'הקורפוס מזכיר את Sipser Def. 1.5 ואת Hopcroft–Motwani–Ullman ch. 2 (אוטומט דטרמיניסטי) ואת Kalman–Falb–Arbib §1.2, אבל רק בניסוח של סוכן, לא כציטוט מילולי.'
    ],
}
json.dump(LABELS, open(os.path.join(OUT, 'LABELS.json'), 'w'), ensure_ascii=False, indent=1)

# ------------------------------------------- SCHEMA.json
STATUS_ALL = SM_TAGS + ORIGIN + VALID + AUTO
SCHEMA = {
    'schema_version': 2,
    'source_commit': COMMIT,
    'source_files_count': 29,
    'label_enum': [l['label'] for l in LABELS['labels']] + ['לא מסווג'],
    'group_enum': list(HEB_GROUPS),
    'group_names': HEB_GROUPS,
    'included_enum': ['נכלל', 'לא נכלל'],
    'registry_status_enum': REGT,
    'claim_status_tag_enum': STATUS_ALL,
    'sm_tags_for_differences': SM_TAGS,
    'inventory_required_columns': COLS,
    'required_item_ids': ids,
    'required_ids_by_section': {s: [r['id'] for r in ROWS if r['section'] == s] for s in sorted({r['section'] for r in ROWS})},
    'required_law_ids': [r['id'] for r in ROWS if r['label'] == 'חוק'],
    'law_basis_enum': ['[מחושב]', '[נקבע]', '[הגדרה]'],
    'required_token_ids': [r['id'] for r in ROWS if r['label'] == 'אסימון'],
    'truth_entry_required_fields': ['id', 'item', 'group', 'label', 'included', 'reason', 'registry_status'],
    'truth_entry_conditional': {
        'if label == חוק and included == נכלל': 'law_basis ∈ law_basis_enum חובה',
        'if law_basis == [מחושב], or section == NUM and included == נכלל':
            'computational_source = {script, output_file, locator} חובה, וכל שלושת השדות לא ריקים; output_file חייב להיות קיים תחת mapping/truth/',
        'if law_basis ∈ {[נקבע], [הגדרה]}':
            'formal_source = {repo, ref, path, line, tag, quote} חובה; computational_source לא נדרש; tag == law_basis; quote מכיל את tag',
        'if differences': 'difference_tags ⊆ sm_tags_for_differences; סתירה אמיתית רק כשחמשת התגים זהים והערך שונה',
    },
    'rules': [
        'כל מזהה ב-required_item_ids מופיע פעם אחת בדיוק בתוצר (N נכנסו = N יצאו).',
        'label ∈ label_enum; תווית אחרת נדחית.',
        'group: רשימה מופרדת ב-; שכל איבר בה ∈ group_enum.',
        'חוק [מחושב] בלי computational_source נדחה; חוק [נקבע]/[הגדרה] בלי formal_source נדחה; חוק נכלל בלי law_basis נדחה.',
        'מזהה שאינו ב-required_item_ids נדחה (אין פריטים חדשים בלי עדכון המלאי).',
    ],
}
json.dump(SCHEMA, open(os.path.join(OUT, 'SCHEMA.json'), 'w'), ensure_ascii=False, indent=1)

# ------------------------------------------- REGISTRY.tsv (cumulative) + diff
REG = os.path.join(OUT, 'REGISTRY.tsv')
run_id = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
old = {}
if os.path.exists(REG):
    with open(REG, newline='') as fh:
        for r in csv.DictReader(fh, delimiter='\t'):
            old[r['reg_id']] = r
diff = []
new_reg = []
for r in ROWS:
    o = old.get(r['id'])
    first = o['first_seen_run'] if o else run_id
    if not o:
        diff.append(('חדש', r['id'], r['item'][:120], '', ''))
    else:
        for fld in ('label', 'group', 'registry_status', 'included'):
            if o[fld] != r[fld]:
                diff.append(('שונה', r['id'], r['item'][:120], fld, f"{o[fld]} → {r[fld]}"))
    new_reg.append(dict(reg_id=r['id'], item=r['item'], section=r['section'], label=r['label'], group=r['group'],
                        included=r['included'], registry_status=r['registry_status'], first_seen_run=first, last_run=run_id,
                        active='כן', removal_reason=''))
removed_reason = {d[0]: f"כפילות בין מקטעים: המחרוזת נשמרה בשורה {d[4]} ({d[5]})" for d in DEDUP_REMOVED}
for rid, o in old.items():
    if rid not in ids:
        why = removed_reason.get(rid)
        if not why and o['section'] == 'CID' and re.fullmatch(r'G[1-8]\.\d+', o['item']):
            why = 'מזהה רפאים מהפריסה הקרטזית G1.1..G8.3; הוחלף בטווחי המשנה שקבעה בעלת המחקר (תיקון 3)'
        why = why or 'לא נוצר בריצה זו'
        diff.append(('הוסר', rid, o['item'][:120], 'reason', why))
        o = dict(o)
        o['active'] = 'לא'
        o['removal_reason'] = why
        new_reg.append(o)
    elif old[rid].get('active') == 'לא':
        diff.append(('הוחזר', rid, o['item'][:120], '', ''))
RCOLS = ['reg_id', 'item', 'section', 'label', 'group', 'included', 'registry_status', 'first_seen_run', 'last_run', 'active', 'removal_reason']
with open(REG, 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=RCOLS, delimiter='\t', lineterminator='\n')
    w.writeheader()
    for r in new_reg:
        w.writerow({k: str(r.get(k, '')).replace('\t', ' ').replace('\n', ' ') for k in RCOLS})
with open(os.path.join(RAW, args.diff_name), 'w', newline='') as fh:
    w = csv.writer(fh, delimiter='\t', lineterminator='\n')
    w.writerow(['change', 'reg_id', 'item', 'field', 'old_to_new'])
    w.writerows(diff)

# ------------------------------------------- counts
cnt = collections.OrderedDict()
cnt['run'] = run_id
cnt['source_commit'] = COMMIT
cnt['files_read'] = len(FILES)
cnt['files_identical_to_worktree'] = sum(f['same_as_worktree'] == 'yes' for f in FILES)
cnt['inventory_rows'] = len(ROWS)
sec = collections.Counter(r['section'] for r in ROWS)
cnt['by_section'] = dict(sorted(sec.items()))
cnt['by_section_found'] = {s: sum(1 for r in ROWS if r['section'] == s and r['found_in_29'] == 'כן') for s in sorted(sec)}
cnt['by_section_included'] = {s: sum(1 for r in ROWS if r['section'] == s and r['included'] == 'נכלל') for s in sorted(sec)}
gc = collections.Counter()
for r in ROWS:
    for g in r['group'].split(';'):
        gc[g] += 1
cnt['by_group_membership'] = dict(sorted(gc.items()))
cnt['by_label'] = dict(collections.Counter(r['label'] for r in ROWS))
cnt['laws'] = sum(1 for r in ROWS if r['label'] == 'חוק')
cnt['dedup_removed'] = dict(collections.Counter(f'{d[2]}/{d[3]}→{d[5]}' for d in DEDUP_REMOVED))
cnt['curated_strings'] = len(by_string)
cnt['auto_strings_ge2_uncurated'] = n_auto
cnt['claim_id_families'] = [dict(spec=s, expanded=n, extras_found=e, found=f) for s, n, e, f in fam_stats]
cnt['registry_diff'] = dict(collections.Counter(d[0] for d in diff))
json.dump(cnt, open(os.path.join(RAW, 'phase1_counts.json'), 'w'), ensure_ascii=False, indent=1)
print(json.dumps(cnt, ensure_ascii=False, indent=1))
