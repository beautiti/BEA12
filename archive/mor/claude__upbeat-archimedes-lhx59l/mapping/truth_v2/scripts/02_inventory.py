#!/usr/bin/env python3
"""Phase 1 / step 2: numbered input inventory, closed label dictionary, population attribution,
token occurrence index, cumulative registry with stable IDs, and the diff against the earlier registry.

Reads ONLY:
  * the 29 files of mapping/duplicates/ at commit 27199f9 (git ls-tree + git cat-file, never the worktree);
  * raw/populations_check.json written by 01_populations.py (the population dictionary);
  * `git for-each-ref` / `git grep` over all refs of /home/user/Mor and /home/user/mor99, ONLY to say where an
    item that is absent from the 29 files does appear (stage 1 = "נמצא", never "אומת");
  * mapping/truth/REGISTRY.tsv (earlier attempt) ONLY to print the diff of IDs; nothing is copied from it.
Writes into mapping/truth_v2/. Every rule below is a decision of this builder and is printed in README_PHASE1.md.

ID formula (kept from the earlier registry so that IDs stay constant across runs):
  id = SECTION + '-' + sha1(SECTION + '|' + key)[:8]
  e.g. MEA-0d27d610 = sha1('MEA|token|z|z.mod7').
Population pairs: MP-sha1('MP|' + meaning_id + '|' + population_id)[:8].
"""
import collections, csv, datetime, gzip, hashlib, io, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, '..'))
RAW = os.path.join(OUT, 'raw'); BYP = os.path.join(OUT, 'by_population')
os.makedirs(RAW, exist_ok=True); os.makedirs(BYP, exist_ok=True)
REPO, MOR99 = '/home/user/Mor', '/home/user/mor99'
COMMIT, SRC_DIR = '27199f9', 'mapping/duplicates'
OLD_REGISTRY = os.path.join(REPO, 'mapping/truth/REGISTRY.tsv')
csv.field_size_limit(1 << 30)
NOT_FOUND = 'לא נמצא'
STAGE2 = 'טרם אומת (שלב 2 לא בוצע; ממתין לאישורך)'


def git(*a, repo=REPO):
    return subprocess.run(['git', '-C', repo, *a], check=True, stdout=subprocess.PIPE).stdout


def h8(s):
    return hashlib.sha1(s.encode()).hexdigest()[:8]


def pid(section, key):
    return f"{section}-{h8(section + '|' + key)}"


# ============================================================ 1. the 29 files
FILES = []
for ln in git('ls-tree', '-r', COMMIT, '--', SRC_DIR).decode().splitlines():
    meta, path = ln.split('\t', 1)
    b = meta.split()[2]
    data = git('cat-file', 'blob', b)
    disk = os.path.join(REPO, path)
    same = os.path.exists(disk) and open(disk, 'rb').read() == data
    txt = (gzip.decompress(data) if path.endswith('.gz') else data).decode('utf-8', 'replace')
    FILES.append(dict(rel=path[len(SRC_DIR) + 1:], blob=b, sha256=hashlib.sha256(data).hexdigest(), bytes=len(data),
                      text=txt, lines=txt.split('\n'), same=same))
assert len(FILES) == 29, len(FILES)
FBY = {f['rel']: f for f in FILES}
with open(os.path.join(RAW, 'files29.tsv'), 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh, delimiter='\t', lineterminator='\n')
    w.writerow(['n', 'path', 'blob', 'sha256_of_blob', 'bytes', 'text_lines', 'identical_to_worktree'])
    for i, f in enumerate(FILES, 1):
        w.writerow([i, f['rel'], f['blob'], f['sha256'], f['bytes'], len(f['lines']), 'yes' if f['same'] else 'no'])


def tsv(rel):
    f = FBY[rel]
    rd = csv.reader(io.StringIO(f['text']), delimiter='\t')
    hdr = next(rd)
    return [(i, dict(zip(hdr, row))) for i, row in enumerate(rd, 2)]


def find_rx(rx):
    """occurrences of compiled regex in the 29 files: count, n_files, first 'file:line', list of (file,line)"""
    n, nf, first, locs = 0, 0, '', []
    for f in FILES:
        hit = False
        for i, line in enumerate(f['lines'], 1):
            ms = rx.findall(line)
            if ms:
                n += len(ms); hit = True
                locs.append((f['rel'], i))
                if not first:
                    first = f"{f['rel']}:{i}"
        nf += hit
    return n, nf, first, locs


# ============================================================ 2. population dictionary + attribution
PC = json.load(open(os.path.join(RAW, 'populations_check.json'), encoding='utf-8'))
SEGS = [t['seg'] for t in PC['table06']]
POPDICT = collections.OrderedDict()
POPDICT['POP-ALL'] = dict(predicate='כל הרשומות במשטרים S1..S11 (input_from_raw_S.csv)', n=PC['total'], file='populations/POP_ALL_4558.tsv')
for t in PC['table06']:
    POPDICT[f"POP-{t['seg']}"] = dict(predicate=f"segment == {t['seg']} (תאריך ב-[{t['frm']}, {t['to']}], 06 §3.2 שורה {t['line']})",
                                      n=PC['counts'][t['seg']], file=f"populations/POP_{t['seg']}.tsv")
POPDICT['POP-Z1966'] = dict(predicate='z mod 7 = C−1, z = K_r·colex(sorted x) + (C−1), על כל 4,558', n=PC['z1966_total'],
                            file='populations/POP_Z1966.tsv')
POPDICT['GRP-S9-S7-S2'] = dict(predicate='segment ∈ {S9, S7, S2} (ערבוב משטרים)', n=PC['group_S9_S7_S2']['n'],
                               file='populations/GROUP_S9_S7_S2.tsv')
# tokens that name a population in a text line (builder's decision). They are candidates only (stage 1).
SUB = str.maketrans('₀₁₂₃₄₅₆₇₈₉', '0123456789')
RX_RANGE = re.compile(r'(?<![A-Za-z0-9_])S(1[01]|[1-9])\s?(?:–|-|\.\.|…|\.\.\.)\s?S(1[01]|[1-9])(?![0-9])')
RX_SEG = re.compile(r'(?<![A-Za-z0-9_\-])S(1[01]|[1-9])(?![0-9_.]?\d)(?![A-Za-z_])')
RX_ALL = re.compile(r'(?<![\d,.])4,?558(?![\d,])')
RX_1749 = re.compile(r'(?<![\d,.])1,?749(?![\d,])')
RX_1966 = re.compile(r'(?<![\d,.])1,?966(?![\d,])')
OTHER = [('OTHER:1748-מעברים-ב-S11', re.compile(r'(?<![\d,.])1,?748(?![\d,])')),
         ('OTHER:4547-מעברים-בתוך-משטרים', re.compile(r'(?<![\d,.])4,?547(?![\d,])')),
         ('OTHER:4557-מעברים', re.compile(r'(?<![\d,.])4,?557(?![\d,])')),
         ('OTHER:W328/328', re.compile(r'W328|(?<![\d,.])328(?![\d,])')),
         ('OTHER:327', re.compile(r'(?<![\d,.])327(?![\d,])')),
         ('OTHER:SYS/2505', re.compile(r'\bSYS\b|(?<![\d,.])2,?505(?![\d,])')),
         ('OTHER:R1..R9', re.compile(r'(?<![A-Za-z0-9_\-])R[1-9](?![0-9A-Za-z_])'))]


def pops_in(text):
    t = text.translate(SUB)
    out = collections.Counter()
    for m in RX_RANGE.finditer(t):
        a, b = int(m.group(1)), int(m.group(2))
        if a < b:
            if a == 1 and b == 11:
                out['POP-ALL'] += 1
            for k in range(a, b + 1):
                out[f'POP-S{k}'] += 1
    t2 = RX_RANGE.sub(' ', t)
    for m in RX_SEG.finditer(t2):
        out[f'POP-S{m.group(1)}'] += 1
    if RX_ALL.search(t): out['POP-ALL'] += 1
    if RX_1749.search(t): out['POP-S11'] += 1
    if RX_1966.search(t): out['POP-Z1966'] += 1
    for name, rx in OTHER:
        if rx.search(t):
            out[name] += 1
    return out


# ============================================================ 3. rows
ROWS = []
GROUPS = collections.OrderedDict([
    ('G1', 'אסימוני רשומה, מצב ומשתני יסוד'), ('G2', 'אסימוני זמן, לוח שנה ומזהים'), ('G3', 'אסימוני מסגרת ומשטרים'),
    ('G4', 'אסימוני מרחבי מצבים, פוליטופים וקידודים'), ('G5', 'אסימוני חוקים, אקסיומות, ספים ומפעילי אוטומט'),
    ('G6', 'תוויות ביקורת, מזהי טענות ותגי סטטוס')])
SECT = collections.OrderedDict([
    ('MEA', 'משמעות נספרת בשכבה המאומתת (curated_meanings.tsv, counted=yes)'),
    ('LAB', 'תווית (מחרוזת) מהשכבה המאומתת או האוטומטית'), ('TOK', 'אסימון (מחרוזת) מהשכבה המאומתת או האוטומטית'),
    ('CID', 'מזהה טענה/פריט מסעיף א'), ('TAG', 'תג מסעיפים ב-ג'), ('A7', 'פריט שהאלגוריתם בסעיף 7 מונה בשמו'),
    ('BR', 'ענף לסריקה (סעיף 7, שלב 1)'), ('NUM', 'מספר מסוכם ב-totals.json'), ('POP', 'אוכלוסייה/משטר (מהקובץ הגולמי)'),
    ('LBL', 'תווית במילון הסגור')])


def add(section, key, item, groups, label, found, location, included, reason, status, pops=None, extra='',
        verbatim='', law_basis=''):
    pops = pops or collections.Counter()
    main = [p for p in pops if p.startswith('POP-')]
    other = [p for p in pops if p.startswith('OTHER:')]
    ROWS.append(dict(id=pid(section, key), section=section, item=item, group=';'.join(groups) if groups else 'UNC',
                     label=label, population=';'.join(sorted(main, key=popkey)) if main else NOT_FOUND,
                     population_other=';'.join(sorted(other)) if other else '',
                     found_in_29='כן' if found else 'לא', location=location, found_elsewhere='',
                     included='נכלל' if included else 'לא נכלל', reason=reason, registry_status=status,
                     stage2=STAGE2, law_basis_candidate=law_basis, verbatim_quote=verbatim, extra=extra,
                     _pops=pops))


def popkey(p):
    order = list(POPDICT)
    return order.index(p) if p in order else 99


# ---------------------------------------------------- 3a. curated meanings (MEA) and strings
CM = tsv('raw/curated_meanings.tsv')
CQ = tsv('raw/curated_quotes.tsv')
quotes_by = collections.defaultdict(list)
for ln, q in CQ:
    quotes_by[(q['kind'], q['string'], q['meaning_id'])].append((ln, q))

# group rules (owner's fixes applied): G6 bracket only for the closed list of status tags; G4 adds שריג|סריג, דרג(ה|ות)
CLOSED_BRACKET = r'\[(?:נקבע|מחושב|מוכח|נשלל|הגדרה|נתון|אמפירי|מסגרת|עיקרון|אובייקט|קידוד|נורמה|אוכלוסייה|מוסכמה)\]'
GROUP_RX = {
    'G1': r'רשומה|מצב|הרכיב|רכיב|עמודת|השישייה|x_|x₁|x₂|x₅|x₆|Abc|s_n|וקטור ה|sort\(x|קואורדינט|\(x,\s?C\)|C ∈ x|C∉x|ההיסטוריה|H_n',
    'G2': r'זמן|יום|ימים|שבוע|תאריך|לוח|mod 7|φ|ראשון|שלישי|שני =|מרווח|\bid\b|מונ(?:ה|י)|added|replaced|משבצ|19\d\d|20\d\d|\bh_n|d_n|t_n|Tue|Sat|cal|מניית',
    'G3': r'משטר|מסגרת|מקטע|S1\.\.S11|S1\s?<|S11|R1–R9|N_A|K_r|שכבה|השליש|SYS',
    'G4': r'מרחב|פוליטופ|פאה|פאות|סימפלקס|Δ|שריג|סריג|colex|lex|rank|דרג(?:ה|ות)|קידוד|\bz\b|Ω|P_128|conv|קונוס|חרוט|קליפ|Ehrhart|ממד|חבורה|AGL|S_7|ℤ|36Δ|Λ|מטריק|נורמה|\bL1\b|ℓ1|הטלה|ביג׳קציה|Ψ|Φ|\bתא\b|Cell|f-וקטור|על-מישור|אוטומורפיזמ|שיקוף|רטרקציה|סיב',
    'G5': r'חוק|אקסיומ|סף|מסנן|E1–E7|E2–E7|אוטומט|Mealy|δ|כלל המעבר|פונקציית המעבר|פונקציית הפלט|אלפבית|Γ|Θ|איפוס|שימור|התכנסות|מעבר|כלל|פרדיקט|אילוץ|MDL',
    'G6': r'בדיקה|ביקורת|ממצא|פריט|טענה|שאלה|קריטריון|מזהה|מזהי|קוד |תג|סטטיסטיקה|מדד|חומר|תרחיש|יחידה|נושא|סעיף|שגיאה|תיקון|סיכום מקור|החלטה|הכרעה|עובדה|עיקרון|לסוכן|אישור|MATCH|TAUT|' + CLOSED_BRACKET + r'|בטבלת|הנחה|מבחן|סתירה|תעודה|אופרטור ביקורת|תיקיית|שם קטע|נתיב קובץ|הסוכן|נפסל|פסולה|נשלל',
}
GROUP_RE = {g: re.compile(rx) for g, rx in GROUP_RX.items()}

# label rules (owner's fixes applied):
#  (a) word opens the meaning name; (b) word opens the text after an ID prefix and a colon: ^[^:]+:\s*(?:חוק|אילוץ|דטרמיניסטי);
#  (c) explicit law named in a token meaning, "(חוק X ...)", beats the default אסימון;
#  (d) אילוץ as a whole word, one Hebrew prefix letter allowed. No other word yields a label. No new label exists.
LABEL_WORDS = [('חוק', r'חוק|law'), ('אילוץ', r'אילוץ|constraint'), ('דטרמיניסטיות', r'דטרמיניסטי\w*|determinis\w*')]


def label_for_meaning(kind, text):
    t = text.strip()
    for lab, wd in LABEL_WORDS:
        if re.match(r'^\W*(?:%s)(?![א-תA-Za-z])' % wd, t, re.I) or re.match(r'^[^:]+:\s*(?:%s)(?![א-תA-Za-z])' % wd, t, re.I):
            return lab, 'a/b'
    if kind == 'token' and re.search(r'\(חוק [A-Z]', t):
        return 'חוק', 'c'
    if re.search(r'(?<![א-ת])[בוהלמשכ]?אילוץ(?![א-ת])', t):
        return 'אילוץ', 'd'
    return ('אסימון', 'default-token') if kind == 'token' else ('לא מסווג', 'none')


BASIS_RX = re.compile(r'\[(מחושב|נקבע|הגדרה|הגדרת משתמשת)[^\]]{0,40}\]')
by_string = collections.OrderedDict()
for ln, r in CM:
    by_string.setdefault((r['kind'], r['string']), []).append((ln, r))
MP = []  # meaning x population pairs
for (kind, s), rows in by_string.items():
    counted = [(ln, r) for ln, r in rows if r['counted'] == 'yes']
    sgroups, spops = set(), collections.Counter()
    for ln, r in counted:
        mk = f"{kind}|{s}|{r['meaning_id']}"
        mg = sorted(g for g, rx in GROUP_RE.items() if rx.search(r['meaning']))
        sgroups.update(mg)
        lab, rule = label_for_meaning(kind, r['meaning'])
        qs = quotes_by.get((kind, s, r['meaning_id']), [])
        pops = pops_in(r['meaning'])
        per_pop_q = collections.defaultdict(list)
        for qln, q in qs:
            for p in pops_in(q['quote']):
                per_pop_q[p].append(f"raw/curated_quotes.tsv:{qln} → {q['location']}:{q['line']}")
        allp = collections.Counter(pops)
        for p, l in per_pop_q.items():
            allp[p] += len(l)
        spops.update(allp)
        basis = collections.Counter()
        for qln, q in qs:
            for m in BASIS_RX.finditer(q['quote']):
                basis[f'[{m.group(1)}]'] += 1
        lb = ''
        if lab == 'חוק':
            lb = '; '.join(f'{k}×{v}' for k, v in basis.most_common()) or 'לא נמצא תג בסיס בציטוטים'
        v = qs[0][1] if qs else None
        verb = (f"{v['quote'][:400]} @ {v['location']}:{v['line']}" if v else NOT_FOUND)
        mid = pid('MEA', mk)
        add('MEA', mk, f"{s} :: {r['meaning_id']} :: {r['meaning']}", mg, lab, True, f"raw/curated_meanings.tsv:{ln}", True,
            f"משמעות נספרת בשכבה המאומתת ({r['n_lines']} שורות ב-{r['n_files']} קבצים); כלל תווית {rule}. שם המשמעות הוא ניסוח של המבקר הקודם, לא ציטוט; הציטוט המילולי בעמודה verbatim_quote",
            'מתועד בקובץ', pops=allp, extra=f"string={s};kind={kind};quotes={len(qs)}", verbatim=verb, law_basis=lb)
        srcs = {p: ('שם המשמעות' if p in pops else '') for p in allp}
        for p in sorted(allp, key=lambda p: (popkey(p), p)):
            MP.append(dict(mp_id='MP-' + h8(f'MP|{mid}|{p}'), meaning_row_id=mid, string=s, meaning_id=r['meaning_id'],
                           meaning_name=r['meaning'], label=lab, population=p,
                           population_n=POPDICT[p]['n'] if p in POPDICT else '',
                           evidence=('שם המשמעות; ' if srcs.get(p) else '') + ' | '.join(per_pop_q.get(p, [])[:6]),
                           n_quotes_with_population=len(per_pop_q.get(p, [])), n_quotes_total=len(qs),
                           stage='נמצא (שלב 1) — שיוך לפי מחרוזת בטקסט, לא אומת'))
        if not allp:
            MP.append(dict(mp_id='MP-' + h8(f'MP|{mid}|UNSCOPED'), meaning_row_id=mid, string=s, meaning_id=r['meaning_id'],
                           meaning_name=r['meaning'], label=lab, population='UNSCOPED', population_n='',
                           evidence='אין אף מחרוזת אוכלוסייה בשם המשמעות ובציטוטים שלה', n_quotes_with_population=0,
                           n_quotes_total=len(qs), stage='אוכלוסייה לא מפורשת'))
    add('TOK' if kind == 'token' else 'LAB', f"curated|{s}", s, sorted(sgroups),
        'אסימון' if kind == 'token' else 'לא מסווג', True, f"raw/curated_meanings.tsv:{rows[0][0]}", True,
        f"שכבה מאומתת (curated); ריבוי {len(counted)}; {len(rows) - len(counted)} דליים לא נספרים", 'מתועד בקובץ',
        pops=spops, extra=f"layer=curated;multiplicity={len(counted)}")

# ---------------------------------------------------- 3b. automatic layer (not read by anyone)
AM = tsv('raw/auto_multiplicity.tsv')
AQ = tsv('raw/auto_quotes.tsv')
aq_by = collections.defaultdict(list)
for ln, q in AQ:
    aq_by[(q['kind'], q['string'])].append((ln, q))
cur = {s for (_, s) in by_string}
MQ = 'המספרים בשכבה הזו לא נקראו בידי אדם'
assert MQ in FBY['METHOD.md']['text']
for ln, r in AM:
    if int(r['mult_all']) >= 2 and r['string'] not in cur:
        pops = collections.Counter()
        for _, q in aq_by.get((r['kind'], r['string']), []):
            pops.update(pops_in(q['quote']))
        add('TOK' if r['kind'] == 'token' else 'LAB', f"auto|{r['kind']}|{r['string']}", r['string'], [],
            'אסימון' if r['kind'] == 'token' else 'לא מסווג', True, f"raw/auto_multiplicity.tsv:{ln}", False,
            f"שכבה אוטומטית, {r['mult_all']} אשכולות; METHOD.md §3: \"{MQ}\"", 'דורש בירור', pops=pops,
            extra=f"layer=auto;mult_all={r['mult_all']}")


# ---------------------------------------------------- 3c. claim-ID families (section א)
def rng(prefix, a, b, width=0):
    return [f"{prefix}{str(i).zfill(width)}" for i in range(a, b + 1)]


SHAPE = re.compile(r'(?<![\w.\-])((?:G\d-D\d{1,3})|(?:[A-ZΓ]{1,3}(?:-[A-Z]{0,2})?\d{1,3}(?:[.\-]\d{1,3})?))(?![\w])')
IDSEEN = collections.defaultdict(lambda: [0, set(), '', []])
for f in FILES:
    for i, line in enumerate(f['lines'], 1):
        for m in SHAPE.finditer(line):
            e = IDSEEN[m.group(1)]
            e[0] += 1; e[1].add(f['rel'])
            if not e[2]:
                e[2] = f"{f['rel']}:{i}"
            if len(e[3]) < 400:
                e[3].append((f['rel'], i))
G_FOUND = sorted({t for t in IDSEEN if re.fullmatch(r'G[1-8]\.\d+', t)}, key=lambda t: (int(t[1]), int(t.split('.')[1])))
FAMILIES = [
    ('P-001 .. P-200+', rng('P-', 1, 200, 3), lambda t: re.fullmatch(r'P-(\d{3})', t) and int(t[2:]) > 200),
    ('P001..P189', rng('P', 1, 189, 3), None),
    ('RX01 .. RX44', rng('RX', 1, 44, 2), None),
    ('COP-1 .. COP-9', rng('COP-', 1, 9), None), ('CO-M1..M4', rng('CO-M', 1, 4), None), ('CO-C3', ['CO-C3'], None),
    ('M-B001..M-B146', rng('M-B', 1, 146, 3), None), ('M-O001..M-O047', rng('M-O', 1, 47, 3), None),
    ('G1.1..G8.3', sorted(set(G_FOUND) | {'G1.1', 'G8.3', 'G5.2', 'G5.4'}, key=lambda t: (int(t[1]), int(t.split('.')[1]))), None),
    ('G003', ['G003'], None), ('G5-D17', ['G5-D17'], None),
    ('N01..N29', rng('N', 1, 29, 2), None), ('Z01..Z19', rng('Z', 1, 19, 2), None), ('Γ-01..Γ-23', rng('Γ-', 1, 23, 2), None),
    ('S001..S016', rng('S', 1, 16, 3), None), ('U004', ['U004'], None), ('K001..K013', rng('K', 1, 13, 3), None),
    ('C001..C006', rng('C', 1, 6, 3), None), ('B009..B017', rng('B', 9, 17, 3), None), ('F001..F015', rng('F', 1, 15, 3), None),
    ('T2-18', ['T2-18'], None), ('T2-41', ['T2-41'], None), ('NG3, NG4, NG7', ['NG3', 'NG4', 'NG7'], None),
    ('NP8..NP11', rng('NP', 8, 11), None)]
FAM_STATS = []
for spec, ids, extra_ok in FAMILIES:
    extras = sorted(t for t in IDSEEN if extra_ok and extra_ok(t) and t not in ids)
    nf = 0
    for tok in ids + extras:
        e = IDSEEN.get(tok)
        c = e[0] if e else 0
        pops = collections.Counter()
        if e:
            for rel, i in e[3]:
                pops.update(pops_in(FBY[rel]['lines'][i - 1]))
        m = re.match(r'^(.*?)(0+)(\d+)$', tok)
        alt = (m.group(1) + m.group(3)) if m else None
        altinfo = ''
        if alt and alt != tok:
            ae = IDSEEN.get(alt)
            altinfo = f"צורה ללא אפסים {alt}: {ae[0] if ae else 0} הופעות"
        nf += c > 0
        add('CID', tok, tok, ['G6'], 'לא מסווג', c > 0, f"{e[2]} ({c} הופעות ב-{len(e[1])} קבצים)" if c else '', c > 0,
            (f"מזהה מתוך הטווח '{spec}' מופיע ב-29 הקבצים" if c else f"לא נמצא ב-29 הקבצים (טווח '{spec}')") +
            ('; נוסף: נמצא בקבצים מעבר לטווח' if tok in extras else ''),
            'מתועד בקובץ' if c else 'דורש בירור', pops=pops, extra=altinfo)
    FAM_STATS.append(dict(spec=spec, n_ids=len(ids), extras=len(extras), found=nf))

# ---------------------------------------------------- 3d. tags (sections ב, ג)
SM = ['[אובייקט]', '[קידוד]', '[נורמה]', '[אוכלוסייה]', '[מוסכמה]']
ORIGIN = ['[נקבע]', '[מחושב]', '[הגדרת משתמשת]', '[נתון]', '[עיקרון]', '[מסגרת]', '[טקסט מודבק]']
VALID = ['[מוכח]', '[ממצה]', '[אימות בלתי תלוי]', '[אמפירי]', '[נשלל]', '[הוכרע]']
AUTO = ['MATCH', 'PARTIAL', 'OPEN', 'REFUTED', 'ANALYTIC IDENTITY', 'CONFLICT KEPT SIDE BY SIDE', 'DECISION AS WRITTEN']
REGT = ['מתועד בקובץ', 'שוחזר', 'דורש בירור']
TAGSETS = [('ב: תג טענה (SM, P-026)', SM), ('ג: תג מקור והיווצרות', ORIGIN), ('ג: תג תוקף מתמטי', VALID),
           ('ג: תג ביקורת אוטומטית', AUTO), ('ג: תג מרשם מחייב (P-027)', REGT)]


def tag_rx(t):
    if re.fullmatch(r'[A-Z ]+', t):
        return re.compile(r'(?<![A-Za-z_])' + re.escape(t) + r'(?![A-Za-z_])')
    if t.startswith('['):
        return re.compile(re.escape(t))
    return re.compile(r'(?<![א-ת])[והבלמשכ]?' + re.escape(t) + r'(?![א-ת])')


for setname, tags in TAGSETS:
    for t in tags:
        c, nf, first, locs = find_rx(tag_rx(t))
        pops = collections.Counter()
        for rel, i in locs[:400]:
            pops.update(pops_in(FBY[rel]['lines'][i - 1]))
        bare = ''
        if t.startswith('['):
            bc = find_rx(re.compile(re.escape(t[1:-1])))[0]
            bare = f"המילה בלי סוגריים: {bc} הופעות"
        add('TAG', f"{setname}|{t}", t, ['G6'], 'לא מסווג', c > 0, f"{first} ({c} הופעות ב-{nf} קבצים)" if c else '', c > 0,
            f"{setname}; " + ('מופיע ב-29 הקבצים' if c else 'לא נמצא ב-29 הקבצים בצורה המדויקת'),
            'מתועד בקובץ' if c else 'דורש בירור', pops=pops, extra=bare)

# ---------------------------------------------------- 3e. items named in section 7 and in the owner's text
A7 = [
    ('δ (אופרטור בלי מימוש/הגדרה סגורה)', r'δ'), ('λ (אופרטור בלי מימוש/הגדרה סגורה)', r'λ'),
    ('I_{j_n}', r'I_\{?j_\{?n\}?\}?'), ('Ψ_Θ', r'Ψ_\{?Θ\}?|\\Psi_\{?\\Theta'),
    ('מספר הסיביות של המפתח הנסתר מעל 519', r'(?<![\d,.])519(?![\d,.]\d)[^\n]{0,80}(?:bit|ביט|סיבי)|(?:bit|ביט|סיבי)[^\n]{0,80}(?<![\d,.])519(?![\d,.]\d)'),
    ('סקאלת z בקובץ 63 מול colex', r'(?<![\w])63_[^\n]{0,200}colex|colex[^\n]{0,200}(?<![\w])63_'),
    ('ספירת 9 מול 11 משטרים', r'(?<!\d)9 משטרים|(?<!\d)11 משטרים|R1–R9|R1\.\.R9'),
    ('התנגשות הסימון Γ בין B017 ל-SMF §9', r'B017[^\n]{0,300}SMF|SMF[^\n]{0,300}B017'),
    ('Δz ≡ ΔC (mod 7)', r'Δz\s*≡\s*ΔC|ΔC\s*≡\s*Δz'),
    ('ספים E2..E7 בעלי 6 חריגות', r'E2\s?(?:\.\.|–|-)\s?E7[^\n]{0,200}(?<!\d)6 חריג|6 חריג[^\n]{0,200}E2\s?(?:\.\.|–|-)\s?E7'),
    ('token_occurrence_index.tsv (קובץ שהאלגוריתם מבקש)', r'token_occurrence_index'),
    ('LABEL_RULES (שם שמופיע בהנחיה שלך)', r'LABEL_RULES'), ('GROUP_RX (שם שמופיע בהנחיה שלך)', r'GROUP_RX'),
    ('SCHEMA.json (שם שמופיע בהנחיה שלך)', r'SCHEMA\.json'),
    ('computational_source = {script, output_file, locator}', r'computational_source'),
]
for name, rx in A7:
    c, nf, first, locs = find_rx(re.compile(rx))
    pops = collections.Counter()
    for rel, i in locs[:400]:
        pops.update(pops_in(FBY[rel]['lines'][i - 1]))
    add('A7', name, name, ['A7'], 'לא מסווג', c > 0, f"{first} ({c} הופעות ב-{nf} קבצים; regex {rx})" if c else f"regex {rx}",
        c > 0, 'מופיע ב-29 הקבצים' if c else 'לא נמצא ב-29 הקבצים', 'מתועד בקובץ' if c else 'דורש בירור', pops=pops)

# ---------------------------------------------------- 3f. branches (section 7 step 1)
refs_mor = git('for-each-ref', '--format=%(refname)').decode().split()
refs_99 = git('for-each-ref', '--format=%(refname)', repo=MOR99).decode().split()
for b in ['Mor', 'Mor99', 'admiring-babbage-6frgmj', 'fix-dynamic-system-state-1749-lbkkhg', 'titi2', 'simplex-merge',
          'mathematical-spaces', 'determined-hamilton']:
    c, nf, first, _ = find_rx(re.compile(r'(?<![\w\-])' + re.escape(b) + r'(?![\w])'))
    rm = [r for r in refs_mor if b in r]; r9 = [r for r in refs_99 if b in r]
    note = f"refs ב-Mor: {len(rm)}; refs ב-mor99: {len(r9)}" + (' (' + ', '.join((rm + r9)[:3]) + ')' if rm or r9 else '')
    add('BR', b, b, ['BR'], 'לא מסווג', c > 0, f"{first} ({c} הופעות ב-{nf} קבצים)" if c else '', c > 0,
        ('שם מופיע ב-29 הקבצים; ' if c else 'לא נמצא ב-29 הקבצים; ') + note, 'מתועד בקובץ' if c else 'דורש בירור')

# ---------------------------------------------------- 3g. totals.json numbers
TOT = json.loads(FBY['totals.json']['text'])
for k, v in TOT.items():
    items = [(f"{k}.{kk}", f"{k}[{kk}] = {vv}") for kk, vv in v.items()] if isinstance(v, dict) else [(k, f"{k} = {v}")]
    for key, item in items:
        add('NUM', key, item, ['NUM'], 'לא מסווג', True, 'totals.json', True,
            'מספר שהמבקר הקודם חישב; יחושב מחדש בשלב 2 מהפלטים הגולמיים', 'מתועד בקובץ')

# ---------------------------------------------------- 3h. populations (from the raw file) and labels
for p, d in POPDICT.items():
    add('POP', p, f"{p}: {d['predicate']} | n={d['n']}", ['POP'], 'לא מסווג', True, d['file'], True,
        'אוכלוסייה מחושבת מהקובץ הגולמי (01_populations.py); לא מתוך 29 הקבצים', 'שוחזר', pops=collections.Counter({p: 1}) if p.startswith('POP-') else collections.Counter({'POP-S9': 1, 'POP-S7': 1, 'POP-S2': 1}))
for lab in ['חוק', 'אילוץ', 'אסימון', 'דטרמיניסטיות', 'לא מסווג']:
    add('LBL', lab, lab, ['LBL'], 'לא מסווג', True, 'LABELS.json', True, 'תווית במילון הסגור (מהנחייתך)', 'מתועד בקובץ')

# ============================================================ 4. one row per string (approved fix 4)
DEDUP = []
dedicated = {r['item']: r for r in ROWS if r['section'] in ('CID', 'TAG', 'A7', 'BR')}
curated_rows = {r['item']: r for r in ROWS if r['section'] in ('LAB', 'TOK') and 'layer=curated' in r['extra']}
keep = []
for r in ROWS:
    if r['section'] in ('LAB', 'TOK'):
        layer = 'auto' if 'layer=auto' in r['extra'] else 'curated'
        k = dedicated.get(r['item']) or (curated_rows.get(r['item']) if layer == 'auto' else None)
        if k is not None and k is not r:
            DEDUP.append((r['id'], r['item'], r['section'], layer, k['id'], k['section']))
            k['extra'] = (k['extra'] + '; ' if k['extra'] else '') + f"גם מחרוזת בשכבה {'המאומתת' if layer == 'curated' else 'האוטומטית'} ({r['extra']}); שורת {r['section']} {r['id']} אוחדה לכאן"
            continue
    keep.append(r)
ROWS[:] = keep
with open(os.path.join(RAW, 'dedup_removed.tsv'), 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh, delimiter='\t', lineterminator='\n')
    w.writerow(['removed_id', 'item', 'section', 'layer', 'kept_id', 'kept_section']); w.writerows(DEDUP)

# ============================================================ 5. found elsewhere (repos, all refs) for items absent from the 29 files
absent = [r for r in ROWS if r['found_in_29'] == 'לא' and r['section'] in ('CID', 'TAG', 'A7', 'BR')]
pat_items = {}
for r in absent:
    if r['section'] in ('CID', 'TAG'):
        pat_items[r['item']] = r
pfile = os.path.join(RAW, '_absent_patterns.txt')
open(pfile, 'w', encoding='utf-8').write('\n'.join(pat_items) + '\n')
ELSE = {}
for repo, refs in ((REPO, refs_mor), (MOR99, refs_99)):
    p = subprocess.run(['git', '-C', repo, 'grep', '-I', '-n', '-o', '-F', '-f', pfile, *refs], stdout=subprocess.PIPE)
    for line in p.stdout.decode('utf-8', 'replace').splitlines():
        parts = line.split(':')
        if len(parts) < 4:
            continue
        ref, path, lno, match = parts[0], parts[1], parts[2], ':'.join(parts[3:])
        if 'mapping/truth' in path or 'mapping/duplicates' in path:
            continue
        e = ELSE.setdefault(match, dict(n=0, first='', refs=set()))
        e['n'] += 1; e['refs'].add(f"{os.path.basename(repo)}:{ref.replace('refs/heads/', '').replace('refs/remotes/', '')}")
        if not e['first']:
            e['first'] = f"{os.path.basename(repo)}:{ref}:{path}:{lno}"
os.remove(pfile)
# word-boundary check for CIDs (git grep -F -o also matches inside longer IDs): re-verify each first hit
for item, r in pat_items.items():
    e = ELSE.get(item)
    if e:
        r['found_elsewhere'] = f"נמצא (שלב 1, לא אומת) מחוץ ל-29 הקבצים: {e['n']} הופעות (כולל חלקיות בתוך מחרוזת ארוכה יותר) ב-{len(e['refs'])} refs; ראשונה {e['first']}"
    else:
        r['found_elsewhere'] = 'לא נמצא גם בשום ref של Mor ו-mor99 (מחוץ ל-mapping/truth ו-mapping/duplicates)'
for r in absent:
    if r['section'] in ('A7', 'BR') and not r['found_elsewhere']:
        r['found_elsewhere'] = 'לא נבדק מחוץ ל-29 הקבצים (פריט שאינו מחרוזת מילולית אחת)'

# ============================================================ 6. outputs
ids = [r['id'] for r in ROWS]
assert len(ids) == len(set(ids)), 'id collision'
COLS = ['n', 'id', 'section', 'item', 'group', 'label', 'population', 'population_other', 'found_in_29', 'location',
        'found_elsewhere', 'included', 'reason', 'registry_status', 'stage2', 'law_basis_candidate', 'verbatim_quote', 'extra']


def clean(v):
    return str(v).replace('\t', ' ').replace('\n', ' ').replace('\r', ' ')


with open(os.path.join(OUT, 'INVENTORY.tsv'), 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh, delimiter='\t', lineterminator='\n'); w.writerow(COLS)
    for i, r in enumerate(ROWS, 1):
        r['n'] = i
        w.writerow([clean(r[c]) for c in COLS])

MPCOLS = ['mp_id', 'meaning_row_id', 'string', 'meaning_id', 'meaning_name', 'label', 'population', 'population_n',
          'evidence', 'n_quotes_with_population', 'n_quotes_total', 'stage']
assert len({m['mp_id'] for m in MP}) == len(MP)
with open(os.path.join(OUT, 'MEANING_POPULATION_PAIRS.tsv'), 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh, delimiter='\t', lineterminator='\n'); w.writerow(MPCOLS)
    for m in MP:
        w.writerow([clean(m[c]) for c in MPCOLS])

# per population files: no mixing. A pair row lives in exactly one file (its population).
pop_files = collections.OrderedDict()
for p in list(POPDICT) + sorted({m['population'] for m in MP if m['population'].startswith('OTHER:')}) + ['UNSCOPED']:
    rows = [m for m in MP if m['population'] == p]
    fn = re.sub(r'[^A-Za-z0-9_\-א-ת]', '_', p) + '.tsv'
    with open(os.path.join(BYP, fn), 'w', newline='', encoding='utf-8') as fh:
        d = POPDICT.get(p)
        fh.write(f"# אוכלוסייה: {p}" + (f" | פרדיקט: {d['predicate']} | n={d['n']}" if d else '') + '\n')
        fh.write('# שורה = זוג (משמעות, אוכלוסייה) שבו מחרוזת האוכלוסייה נמצאה בשם המשמעות או בציטוטים שלה. שלב 1: נמצא, לא אומת.\n')
        w = csv.writer(fh, delimiter='\t', lineterminator='\n'); w.writerow(MPCOLS)
        for m in rows:
            w.writerow([clean(m[c]) for c in MPCOLS])
    pop_files[p] = dict(file=f'by_population/{fn}', pairs=len(rows),
                        laws=sum(1 for m in rows if m['label'] == 'חוק'), constraints=sum(1 for m in rows if m['label'] == 'אילוץ'),
                        tokens=sum(1 for m in rows if m['label'] == 'אסימון'), determinism=sum(1 for m in rows if m['label'] == 'דטרמיניסטיות'),
                        unclassified=sum(1 for m in rows if m['label'] == 'לא מסווג'))

# token occurrence index: (repo/branch, file, line, token, context, status tag)
TAGS_IN_LINE = re.compile(CLOSED_BRACKET + r'|\[(?:מוכח|ממצה|אימות בלתי תלוי|אמפירי|נשלל|הוכרע|הגדרת משתמשת|טקסט מודבק)\]|\b(?:MATCH|PARTIAL|OPEN|REFUTED|ANALYTIC IDENTITY|TAUT)\b')
n_occ = 0
with open(os.path.join(OUT, 'token_occurrence_index.tsv'), 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh, delimiter='\t', lineterminator='\n')
    w.writerow(['inventory_id', 'token', 'repo', 'branch_or_commit', 'file', 'line', 'context', 'status_tag', 'population_in_line', 'via'])
    for r in ROWS:
        if r['section'] != 'MEA':
            continue
        s = r['extra'].split(';')[0][7:]
        kind = r['extra'].split(';')[1][5:]
        mid_ = r['item'].split(' :: ')[1]
        for qln, q in quotes_by.get((kind, s, mid_), []):
            loc = q['location']
            parts = loc.split(':', 2)
            repo_, br, path = (parts + ['', '', ''])[:3]
            if br.startswith('commit '):
                pass
            tags = ';'.join(sorted(set(TAGS_IN_LINE.findall(q['quote']))))
            pp = ';'.join(sorted(pops_in(q['quote'])))
            w.writerow([r['id'], s, repo_, br, path, q['line'], clean(q['quote'][:300]), tags, pp, f'raw/curated_quotes.tsv:{qln}'])
            n_occ += 1
    for r in ROWS:
        if r['section'] not in ('CID', 'TAG') or r['found_in_29'] != 'כן':
            continue
        rx = re.compile(r'(?<![\w\-])' + re.escape(r['item']) + r'(?![\w])') if r['section'] == 'CID' else tag_rx(r['item'])
        for f in FILES:
            for i, line in enumerate(f['lines'], 1):
                if r['item'] in line and rx.search(line):
                    tags = ';'.join(sorted(set(TAGS_IN_LINE.findall(line))))
                    pp = ';'.join(sorted(pops_in(line)))
                    w.writerow([r['id'], r['item'], 'Mor', f'commit {COMMIT}', f'{SRC_DIR}/{f["rel"]}', i, clean(line[:300]), tags, pp, '29 הקבצים'])
                    n_occ += 1

# ============================================================ 7. closed label dictionary (verbatim candidates from the corpus)
SD = []
with gzip.open(io.BytesIO(git('cat-file', 'blob', next(f['blob'] for f in FILES if f['rel'] == 'raw/strong_defs.tsv.gz'))), 'rt', encoding='utf-8') as g:
    rd = csv.reader(g, delimiter='\t'); hdr = next(rd)
    for i, row in enumerate(rd, 2):
        d = dict(zip(hdr, row))
        if d.get('string') in ('חוק', 'אילוץ', 'אסימון', 'דטרמיניסטית', 'דטרמיניסטיות', 'דטרמיניסטי'):
            SD.append((i, d))
cands = collections.defaultdict(dict)
for i, d in SD:
    key = d['quote'].strip()
    lab = {'דטרמיניסטית': 'דטרמיניסטיות', 'דטרמיניסטי': 'דטרמיניסטיות'}.get(d['string'], d['string'])
    e = cands[lab].setdefault(key, dict(quote_verbatim=key, first_location=f"{d['location']}:{d['line']}",
                                        n_occurrences=0, defined_string=d['string'], row_in_strong_defs=f'raw/strong_defs.tsv.gz:{i}'))
    e['n_occurrences'] += 1
ATTEMPT = ('נוסה ב-2026-12-06 מהסשן: en.wikipedia.org, encyclopediaofmath.org, mathworld.wolfram.com, ncatlab.org, proofwiki.org, '
           'planetmath.org, oeis.org, dlmf.nist.gov — חסומים (קוד 000). נגישים: plato.stanford.edu, arxiv.org (לא ספרות מתמטית סטנדרטית למונח).')
LABELS = dict(
    closed=True,
    policy='אסור להמציא תווית. פריט שלא מתאים מסומן "לא מסווג" ולא מקבל שם חדש. הגדרות מצוטטות מילולית בלבד; כשאין ציטוט נכתב "לא נמצא".',
    labels=[], fallback=dict(label='לא מסווג', is_label=False),
    assignment_rules=dict(
        a='המילה פותחת את שם המשמעות',
        b=r'המילה פותחת את הטקסט אחרי מזהה ונקודתיים: ^[^:]+:\s*(?:חוק|אילוץ|דטרמיניסטי)',
        c='משמעות של אסימון שמגדירה חוק מפורש "(חוק X …)" מקבלת חוק ולא את ברירת המחדל אסימון (למשל MEA-0d27d610)',
        d='אילוץ כמילה שלמה, עם אות שימוש אחת לכל היותר',
        default='אסימון אם kind=token, אחרת לא מסווג; כל שורה שאינה MEA: לא מסווג, חוץ ממחרוזת kind=token: אסימון'),
    population_rule='אין תווית בלי אוכלוסייה מפורשת: לכל שורה עמודת population (מזהה ממילון האוכלוסיות, או "לא נמצא"). שורה עם תווית ואוכלוסייה "לא נמצא" עוברת לקובץ by_population/UNSCOPED.tsv ולא תיכלל כעובדה במסמך האמת.')
for lab, en in (('חוק', 'law'), ('אילוץ', 'constraint'), ('אסימון', 'token'), ('דטרמיניסטיות', 'determinism')):
    cl = sorted(cands.get(lab, {}).values(), key=lambda e: -e['n_occurrences'])
    LABELS['labels'].append(dict(
        label=lab, en=en,
        definition_external_math_literature=NOT_FOUND, external_attempt=ATTEMPT,
        definition_candidates_in_repo_corpus_verbatim=cl if cl else NOT_FOUND,
        note='המועמדים מהקורפוס של המאגר מצוטטים מילה במילה מ-raw/strong_defs.tsv.gz. לא בחרתי ביניהם; הבחירה ממתינה לאישורך.'))
json.dump(LABELS, open(os.path.join(OUT, 'LABELS.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(dict(populations=POPDICT, other_population_tokens=[n for n, _ in OTHER],
               note='POP-* = אוכלוסיות שחושבו מהקובץ הגולמי. OTHER:* = מחרוזות בטקסט שמציינות אוכלוסייה אחרת (מעברים, מדגם W328, SYS, חלוקת R1..R9); הן לא אוחדו עם אף POP-*.'),
          open(os.path.join(OUT, 'POPULATIONS.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ============================================================ 8. schema
LAWS = [r for r in ROWS if r['label'] == 'חוק']
SCHEMA = dict(
    schema_version='v2-phase1', source_commit=COMMIT, source_files_count=29,
    label_enum=['חוק', 'אילוץ', 'אסימון', 'דטרמיניסטיות', 'לא מסווג'],
    group_enum=list(GROUPS) + ['UNC', 'A7', 'BR', 'NUM', 'POP', 'LBL'], group_names=dict(GROUPS, UNC='לא מסווג'),
    section_enum=list(SECT), section_names=SECT,
    population_enum=list(POPDICT) + [NOT_FOUND], population_other_prefix='OTHER:', populations=POPDICT,
    included_enum=['נכלל', 'לא נכלל'], registry_status_enum=REGT, status_tag_enum=SM + ORIGIN + VALID + AUTO,
    sm_tags_for_differences=SM, law_basis_enum=['[מחושב]', '[נקבע]', '[הגדרה]'],
    inventory_required_columns=COLS, required_item_ids=ids,
    required_ids_by_section={s: [r['id'] for r in ROWS if r['section'] == s] for s in SECT},
    required_law_ids=[r['id'] for r in LAWS], required_token_ids=[r['id'] for r in ROWS if r['label'] == 'אסימון'],
    required_meaning_population_pair_ids=[m['mp_id'] for m in MP],
    truth_entry_required_fields=['id', 'item', 'group', 'label', 'population', 'population_predicate', 'population_n', 'included', 'reason', 'registry_status', 'merge_key'],
    truth_entry_conditional={
        'label == חוק and included == נכלל': 'law_basis ∈ law_basis_enum חובה',
        'law_basis == [מחושב]': 'computational_source = {script, output_file, locator} חובה, שלושתם לא ריקים, output_file קיים תחת mapping/truth_v2/',
        'law_basis ∈ {[נקבע], [הגדרה]}': 'formal_source = {repo, ref, path, line, tag, quote} חובה; tag == law_basis; quote מכיל את tag; computational_source לא נדרש ולא נדחה בהיעדרו',
        'label ≠ לא מסווג and included == נכלל': 'population ∈ population_enum ושונה מ-"לא נמצא"; population_predicate ו-population_n תואמים ל-populations',
        'merge': 'שתי רשומות מתאחדות רק כש-merge_key זהה בית-בבית; merge_key = sha256 של (object, encoding, norm, population, convention) — חמשת תגי SM',
        'difference': 'difference_tags ⊆ sm_tags_for_differences; "סתירה אמיתית" רק כשחמשת התגים זהים והערך או הנוסחה שונים',
    })
json.dump(SCHEMA, open(os.path.join(OUT, 'SCHEMA.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ============================================================ 9. registry (cumulative) + diff against the earlier registry
run_id = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
REG = os.path.join(OUT, 'REGISTRY.tsv')
mine = {}
if os.path.exists(REG):
    for r in csv.DictReader(open(REG, encoding='utf-8'), delimiter='\t'):
        mine[r['reg_id']] = r
RCOLS = ['reg_id', 'item', 'section', 'label', 'group', 'population', 'included', 'registry_status', 'first_seen_run', 'last_run', 'active', 'removal_reason']
newreg, diff_self = [], []
for r in ROWS:
    o = mine.get(r['id'])
    if not o:
        diff_self.append(('חדש', r['id'], r['item'][:120], '', ''))
    else:
        for fld in ('label', 'group', 'population', 'included', 'registry_status'):
            if o.get(fld) != r[fld]:
                diff_self.append(('שונה', r['id'], r['item'][:120], fld, f"{o.get(fld)} → {r[fld]}"))
    newreg.append(dict(reg_id=r['id'], item=r['item'], section=r['section'], label=r['label'], group=r['group'],
                       population=r['population'], included=r['included'], registry_status=r['registry_status'],
                       first_seen_run=o['first_seen_run'] if o else run_id, last_run=run_id, active='כן', removal_reason=''))
for rid, o in mine.items():
    if rid not in set(ids):
        if o.get('active') == 'כן':
            diff_self.append(('הוסר', rid, o['item'][:120], '', 'לא נוצר בריצה זו'))
        o = dict(o, active='לא', removal_reason=o.get('removal_reason') or 'לא נוצר בריצה זו')
        newreg.append(o)
with open(REG, 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, fieldnames=RCOLS, delimiter='\t', lineterminator='\n'); w.writeheader()
    for r in newreg:
        w.writerow({k: clean(r.get(k, '')) for k in RCOLS})
with open(os.path.join(RAW, 'registry_diff_self.tsv'), 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh, delimiter='\t', lineterminator='\n'); w.writerow(['change', 'reg_id', 'item', 'field', 'old_to_new']); w.writerows(diff_self)
# diff against the earlier attempt's registry (read only; nothing merged)
diff_old = []
if os.path.exists(OLD_REGISTRY):
    old = {r['reg_id']: r for r in csv.DictReader(open(OLD_REGISTRY, encoding='utf-8'), delimiter='\t')}
    cur_ = {r['id']: r for r in ROWS}
    for rid, r in cur_.items():
        o = old.get(rid)
        if not o:
            diff_old.append(('חדש מול mapping/truth', rid, r['item'][:120], '', ''))
        else:
            for fld in ('label', 'group', 'included', 'registry_status'):
                if o.get(fld) != r[fld]:
                    diff_old.append(('שונה מול mapping/truth', rid, r['item'][:120], fld, f"{o.get(fld)} → {r[fld]}"))
            if o.get('active') == 'לא':
                diff_old.append(('הוחזר מול mapping/truth', rid, r['item'][:120], 'active', 'לא → כן'))
    for rid, o in old.items():
        if rid not in cur_ and o.get('active') == 'כן':
            diff_old.append(('חסר מול mapping/truth', rid, o['item'][:120], '', ''))
with open(os.path.join(RAW, 'registry_diff_vs_mapping_truth.tsv'), 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh, delimiter='\t', lineterminator='\n'); w.writerow(['change', 'reg_id', 'item', 'field', 'old_to_new']); w.writerows(diff_old)

# ============================================================ 10. counts
C = collections.OrderedDict()
C['run'] = run_id; C['source_commit'] = COMMIT; C['files_read'] = len(FILES)
C['files_identical_to_worktree'] = sum(f['same'] for f in FILES)
C['inventory_rows_N_in'] = len(ROWS)
C['by_section'] = dict(collections.Counter(r['section'] for r in ROWS))
C['by_label'] = dict(collections.Counter(r['label'] for r in ROWS))
C['by_included'] = dict(collections.Counter(r['included'] for r in ROWS))
C['found_in_29'] = dict(collections.Counter(r['found_in_29'] for r in ROWS))
C['absent_from_29_but_found_in_repos'] = sum(1 for r in ROWS if r['found_elsewhere'].startswith('נמצא'))
C['absent_everywhere'] = sum(1 for r in ROWS if r['found_elsewhere'].startswith('לא נמצא גם'))
C['MEA_by_group'] = dict(collections.Counter(g for r in ROWS if r['section'] == 'MEA' for g in r['group'].split(';')))
C['MEA_by_label'] = dict(collections.Counter(r['label'] for r in ROWS if r['section'] == 'MEA'))
C['MEA_with_population'] = sum(1 for r in ROWS if r['section'] == 'MEA' and r['population'] != NOT_FOUND)
C['MEA_without_population'] = sum(1 for r in ROWS if r['section'] == 'MEA' and r['population'] == NOT_FOUND)
C['meaning_population_pairs'] = len(MP)
C['pairs_by_population'] = pop_files
C['laws'] = [dict(id=r['id'], item=r['item'], population=r['population'], law_basis_candidate=r['law_basis_candidate']) for r in LAWS]
C['determinism_rows'] = [dict(id=r['id'], item=r['item']) for r in ROWS if r['label'] == 'דטרמיניסטיות']
C['label_definition_candidates'] = {l['label']: (len(l['definition_candidates_in_repo_corpus_verbatim']) if isinstance(l['definition_candidates_in_repo_corpus_verbatim'], list) else 0) for l in LABELS['labels']}
C['families'] = FAM_STATS
C['G_found_in_29'] = G_FOUND
C['dedup_removed'] = len(DEDUP)
C['token_occurrence_rows'] = n_occ
C['registry_diff_self'] = dict(collections.Counter(d[0] for d in diff_self))
C['registry_diff_vs_mapping_truth'] = dict(collections.Counter(d[0] for d in diff_old))
C['check_MEA-0d27d610'] = next((dict(item=r['item'], label=r['label'], population=r['population']) for r in ROWS if r['id'] == 'MEA-0d27d610'), NOT_FOUND)
json.dump(C, open(os.path.join(RAW, 'phase1_counts.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in C.items() if k not in ('laws', 'pairs_by_population', 'families')}, ensure_ascii=False, indent=1))
print('families', json.dumps(FAM_STATS, ensure_ascii=False))
print('pairs_by_population', json.dumps({k: v['pairs'] for k, v in pop_files.items()}, ensure_ascii=False))
