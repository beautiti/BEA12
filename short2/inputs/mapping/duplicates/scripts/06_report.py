#!/usr/bin/env python3
"""06_report.py  (auditor script)
Build the deliverables from raw outputs:
  labels_meanings.tsv, tokens_meanings.tsv, aliases.tsv, DUPLICATES.md, totals.json
usage: 06_report.py DUPDIR OUTDIR
"""
import os, re, sys, csv, json, collections, subprocess, importlib.util
csv.field_size_limit(10**9)
D, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location('spec', os.path.join(HERE, 'spec.py'))
S = importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
RAW = os.path.join(D, 'raw')
def rd(p):
    return list(csv.DictReader(open(p), delimiter='\t', quoting=csv.QUOTE_NONE))

cm = rd(os.path.join(RAW, 'cur', 'curated_meanings.tsv'))
cq = rd(os.path.join(RAW, 'cur', 'curated_quotes.tsv'))
quotes = collections.defaultdict(list)
for r in cq: quotes[(r['kind'], r['string'], r['meaning_id'])].append(r)
mean = collections.defaultdict(list)
resid = collections.defaultdict(int)
for r in cm:
    if r['counted'] == 'yes': mean[(r['kind'], r['string'])].append(r)
    else: resid[(r['kind'], r['string'])] += int(r['n_lines'])
rules = {(k, s): ms for k, s, f, ms in S.SPEC}
find = {(k, s): f for k, s, f, ms in S.SPEC}

# ---- does the source acknowledge the collision? (lines with explicit phrases)
ACK = r'שתי משמעויות|שלוש משמעויות|ארבע משמעויות|שני מובנים|two meanings|three meanings|כפל משמעות|משמעות כפולה|homonym|collision|התנגשות|אותו סימן|same symbol|שתי קריאות|קריאה A|reading A|משמעות משנית|שימוש משני|הקשר קובע|שמות שונים|מתנגש'
ack_lines = subprocess.run(['rg', '--no-filename', '-N', '-o', '.{0,200}(?:' + ACK + ').{0,200}', os.path.join(D, 'corpus')],
                           capture_output=True, text=True).stdout.splitlines()
ack_lines = list(dict.fromkeys(ack_lines))
ack = {}
for (k, s), f in find.items():
    rx = re.compile(f)
    hit = [l for l in ack_lines if rx.search(l)]
    if hit: ack[(k, s)] = (len(hit), min(hit, key=len)[:300])

# ---- TSVs
def meaning_rows(kind):
    rows = []
    for (k, s), ms in mean.items():
        if k != kind: continue
        mult = len(ms)
        for r in ms:
            rx = dict((a, c) for a, b, c in rules[(k, s)]).get(r['meaning_id'], '')
            for q in quotes[(k, s, r['meaning_id'])]:
                rows.append([s, mult, r['meaning_id'], r['meaning'], q['quote'], q['location'], q['line'], q['dates'],
                             q['sessions'], q['voice'], r['n_files'], r['first_date'], r['last_date'], r['n_sessions'],
                             'curated', f"mine (auditor): line contains the string and matches /{rx}/; first matching rule wins",
                             'yes: ' + ack[(k, s)][1] if (k, s) in ack else 'no explicit acknowledgement found'])
    # automatic layer for strings not curated
    curated = set(s for (k, s) in rules if k == kind)
    am = rd(os.path.join(RAW, 'auto_meanings.tsv'))
    mult = collections.Counter((r['kind'], r['string']) for r in am)
    for r in am:
        if r['kind'] != kind or r['string'] in curated or mult[(r['kind'], r['string'])] < 2: continue
        rows.append([r['string'], mult[(r['kind'], r['string'])], f"auto.{r['cluster']}", 'אוטומטי: ' + r['top_words'], r['rep_gloss'],
                     r['rep_loc'], '', '', '', '', r['n_files'], '', '', '', 'auto (unverified)',
                     'mine (auditor): average-linkage Jaccard>=0.2 over content words of the gloss (03_group.py); NOT read by a human', ''])
    return rows

HDR = ['string', 'multiplicity', 'meaning_id', 'meaning', 'quote', 'location(repo:branch|commit:path[:: zip member])', 'line',
       'dates(first..last of the file)', 'sessions(Claude-Session of commits touching the file)', 'voice', 'n_files_with_meaning',
       'meaning_first_date', 'meaning_last_date', 'n_sessions_with_meaning', 'layer', 'grouping_decision', 'source_acknowledges_collision']
for kind, fn in (('label', 'labels_meanings.tsv'), ('token', 'tokens_meanings.tsv')):
    rows = meaning_rows(kind)
    rows.sort(key=lambda r: (0 if r[14] == 'curated' else 1, -int(r[1]), r[0], r[2]))
    with open(os.path.join(OUT, fn), 'w') as f:
        f.write('\t'.join(HDR) + '\n')
        for r in rows: f.write('\t'.join(str(x).replace('\t', ' ').replace('\n', ' ') for x in r) + '\n')

# ---- aliases
CROSS = [
 ('משוואת היום בשבוע φ_{n+1} ≡ φ_n + h_n (mod 7)', ['label|Z1|Z1.law', 'label|Z2|Z2.phi', 'label|D2|D2.weekday_law', 'token|h|h.mod']),
 ('הביג׳קציה Ψ = (Φ, j)', ['label|S1|S1.psi', 'label|T1|T1.psi', 'token|Ψ|Psi.bij']),
 ('חוק השרשרת והטווח (x_1<…<x_6 בטווח)', ['label|M1|M1.law', 'label|G1|G1.owner_law2', 'label|P1|P1.chain']),
 ('חוק האיפוס / חוזה הבלוקים (איפוס בכל פער)', ['label|A1|A1.reset', 'label|C003|C003.contract', 'label|איפוס|reset.A1a', 'label|T1|T1.reset']),
 ('z mod 7 = C − 1', ['label|M4|M4.mod7', 'token|z|z.mod7']),
 ('מספר השבועות השלמים במרווח (⌊h/7⌋)', ['token|q|q.weeks', 'token|w|w.weeks', 'token|k|k.weeks']),
 ('מרווח הימים בין רשומות עוקבות', ['token|h|h.gap', 'token|Δ|Del.gap']),
 ('הרכיב השביעי (עמודת Abc)', ['token|C|C.abc', 'token|c|c.abc']),
 ('פונקציית המעבר', ['token|Γ|Gam.trans', 'token|Θ|Th.trans', 'label|D1|D1.dyn']),
 ('הטענה "Γ/Θ היא דחייה מטרית" (נפסלה)', ['label|E7|E7.errata', 'token|Θ|Th.metric']),
 ('φ = (t − 5) mod 7 (נפסל)', ['label|E5|E5.errata', 'token|φ|phi.t5']),
 ('נוסחת הדרגה הדואלית colex(μx x) = C − 1 − lex(x)', ['label|E2|E2.errata', 'label|F1|F1.colex', 'token|C|C.const']),
 ('P_128 = {128 אי-שוויונות}', ['label|T1|T1.P128', 'label|T4|T4.P128', 'label|P_128|P128.poly']),
 ('מוני הוספה/החלפה של id (233 מצבים)', ['label|NP13|NP13.item', 'label|G007|G007.item', 'label|added/replaced|ar.counters', 'label|F4|F4.idcounter']),
 ('המשטר האחרון (מ-2011-03-03)', ['label|S11|S11.regime', 'label|R9|R9.regime']),
 ('משפחת פאות של P_128', ['label|F1|F1.facet', 'label|F4|F4.facet']),
 ('אוכלוסיית המחקר', ['label|D1|D1.population', 'label|D4|D4.population']),
 ('מבחני מסנן Q/y/Σ (E-filters)', ['label|E4|E4.filter', 'label|E5|E5.filter', 'label|E7|E7.filter']),
]
present = {(r['kind'], r['string'], r['meaning_id']): r for r in cm if r['counted'] == 'yes'}
pairs = rd(os.path.join(RAW, 'alias_pairs.tsv'))
groups = rd(os.path.join(RAW, 'alias_groups.tsv'))
NOISE = re.compile(r'cross_correlation|sha256|descriptive_statistics')
meta = {}
for row in csv.DictReader(open(os.path.join(D, 'blob_index.tsv')), delimiter='\t', quoting=csv.QUOTE_NONE):
    br = row['branches_at_tip'].split(';')[0] if row['branches_at_tip'] else ''
    p = row['path'] + ((' :: ' + row['zip_member']) if row['zip_member'] else '')
    key = (0 if br else 1, row['first_date'] or '9')
    loc = f"{row['repo']}:{br or ('commit ' + row['first_commit'])}:{p}"
    if row['corpus_id'] not in meta or key < meta[row['corpus_id']][0]:
        meta[row['corpus_id']] = (key, loc, row['first_date'][:10], row['sessions'])
with open(os.path.join(OUT, 'aliases.tsv'), 'w') as f:
    f.write('group_id\tsource\tobject\tname\tevidence_quote\tlocation\tline\tdate\tsessions\tgrouping_decision\n')
    gi = 0
    for obj, members in CROSS:
        have = [m for m in members if tuple(m.split('|')) in present]
        if len(have) < 2: continue
        gi += 1
        for m in have:
            k, s, mid = m.split('|')
            q = quotes[(k, s, mid)][0] if quotes[(k, s, mid)] else {'quote': '', 'location': '', 'line': '', 'dates': '', 'sessions': ''}
            f.write('\t'.join(map(lambda x: str(x).replace('\t', ' '), [f'X{gi}', 'curated cross-label', obj, f'{s} ({mid})', q['quote'][:300], q['location'], q['line'], q['dates'], q['sessions'][:200],
                    'mine (auditor): same formula/object stated under different labels; judged from the quotes'])) + '\n')
    for g in groups:
        mem = g['members'].split(' | ')
        if NOISE.search(g['members']): continue
        gi += 1
        for name in mem:
            ev = next((p for p in pairs if p['a'] == name or p['b'] == name), None)
            if not ev: continue
            m = meta.get(ev['corpus_id'], ((0, ''), '?', '', ''))
            f.write('\t'.join(map(lambda x: str(x).replace('\t', ' '), [f'A{gi}', 'explicit in source (≡ / same-as / 06 §1.1 table)', g['members'], name, ev['quote'][:300], m[1], ev['line'], m[2], m[3][:200],
                    f"source statement '{ev['how']}' (pairs merged by union-find: mine)"])) + '\n')

# ---- totals
ss = rd(os.path.join(RAW, 'strings_scanned.tsv'))
am = rd(os.path.join(RAW, 'auto_multiplicity.tsv'))
tot = {'strings_scanned_total': len(ss), 'labels_scanned': sum(1 for r in ss if r['kind'] == 'label'),
       'tokens_scanned': sum(1 for r in ss if r['kind'] == 'token'),
       'strings_with_definitional_occurrence': sum(1 for r in am if int(r['files_with_defs']) > 0),
       'curated_strings': len(rules)}
def hist(kind):
    h = collections.Counter(len(ms) for (k, s), ms in mean.items() if k == kind and len(ms) >= 2)
    return {str(x): h[x] for x in sorted(h)}
tot['curated_labels_by_multiplicity'] = hist('label'); tot['curated_tokens_by_multiplicity'] = hist('token')
cur = set(s for k, s in rules)
for kind in ('label', 'token'):
    h = collections.Counter(int(r['mult_all']) for r in am if r['kind'] == kind and int(r['mult_all']) >= 2 and r['string'] not in cur)
    tot[f'auto_{kind}s_by_multiplicity_uncurated'] = {str(x): h[x] for x in sorted(h)}
    tot[f'auto_{kind}s_with_ge2_uncurated'] = sum(h.values())
alias_groups = sum(1 for g in groups if not NOISE.search(g['members']))
tot['alias_groups_explicit'] = alias_groups
tot['alias_groups_curated_cross_label'] = sum(1 for obj, m in CROSS if sum(tuple(x.split('|')) in present for x in m) >= 2)
json.dump(tot, open(os.path.join(OUT, 'totals.json'), 'w'), ensure_ascii=False, indent=1)

# ---- DUPLICATES.md
L = []
w = L.append
w('# כפילויות משמעות: תוויות ואסימונים שקיבלו יותר ממשמעות אחת\n')
w('**מה זה:** מיפוי של כל מקרה שבו אותה מחרוזת (תווית או אסימון מתמטי) קיבלה יותר ממשמעות אחת, בשני המאגרים Mor ו-mor99, בכל הענפים, בכל הגרסאות ההיסטוריות ובקובצי ZIP. כל משמעות מגובה בציטוט מילה במילה ובמיקום. לא הכרעתי איזו משמעות נכונה, ולא הוספתי חוקים. כל קיבוץ הוא החלטה שלי (המבקר), והכלל שלפיו קיבצתי מופיע ליד כל משמעות ב-TSV.\n')
w('**איך לקרוא:** בראש המסמך יש מספרים ואינדקס, ממוינים לפי ריבוי המשמעויות. אחר כך יש סעיף לכל מחרוזת: כל משמעות, מתי הופיעה, באילו שיחות (Claude-Session), מי כתב (את, או סוכן), וציטוטים. בסוף יש את הסעיף "אובייקט אחד, הרבה שמות". המתודה, וגם מה לא נסרק, מופיעים ב-[METHOD.md](METHOD.md).\n')
w('**שתי שכבות.** (1) **שכבה מאומתת** (curated): ‏%d מחרוזות שבדקתי ידנית. כתבתי לכל משמעות כלל הקשר מפורש, והמנוע שייך לפיו כל שורה בקורפוס כולו. (2) **שכבה אוטומטית**: כל שאר המחרוזות שיש להן הופעה מגדירה. הקיבוץ שם נעשה לפי דמיון מילים ב-gloss, ואף אחד לא קרא אותו. המספרים בשכבה הזו הם מועמדים בלבד, ולרוב הם מנופחים בגלל ניסוחים שונים לאותה משמעות.\n' % len(rules))
w('## 1. מספרים\n')
w('| מדד | ערך |\n|---|---|')
w(f"| קובצי טקסט ייחודיים שנסרקו (כל ההיסטוריה + חברי ZIP) | {len(os.listdir(os.path.join(D, 'corpus'))):,} |")
w(f"| מחרוזות שונות שנסרקו (תוויות + אסימונים) | {tot['strings_scanned_total']:,} (תוויות {tot['labels_scanned']:,}, אסימונים {tot['tokens_scanned']:,}) |")
w(f"| מחרוזות עם הופעה מגדירה אחת לפחות | {tot['strings_with_definitional_occurrence']:,} |")
w(f"| שכבה מאומתת: תוויות עם ≥2 משמעויות, לפי ריבוי | {tot['curated_labels_by_multiplicity']} |")
w(f"| שכבה מאומתת: אסימונים עם ≥2 משמעויות, לפי ריבוי | {tot['curated_tokens_by_multiplicity']} |")
w(f"| שכבה אוטומטית (לא נקראה): תוויות עם ≥2 אשכולות | {tot['auto_labels_with_ge2_uncurated']:,} |")
w(f"| שכבה אוטומטית (לא נקראה): אסימונים עם ≥2 אשכולות | {tot['auto_tokens_with_ge2_uncurated']:,} |")
w(f"| קבוצות כינויים מפורשות במקורות (≡, טבלת §1.1) | {tot['alias_groups_explicit']} |")
w(f"| קבוצות 'אובייקט אחד, כמה תוויות' שזיהיתי | {tot['alias_groups_curated_cross_label']} |\n")
w('## 2. אינדקס: מחרוזות עם ≥2 משמעויות (שכבה מאומתת), לפי ריבוי\n')
w('| # | מחרוזת | סוג | ריבוי | המשמעויות (בקצרה) | המקור מכיר בהתנגשות? |\n|---|---|---|---|---|---|')
idx = sorted(((len(ms), k, s, ms) for (k, s), ms in mean.items() if len(ms) >= 2), key=lambda x: (-x[0], x[1], x[2]))
for i, (n, k, s, ms) in enumerate(idx, 1):
    short = '; '.join(r['meaning'][:45] for r in sorted(ms, key=lambda r: -int(r['n_files'])))
    a = 'כן (%d שורות)' % ack[(k, s)][0] if (k, s) in ack else 'לא נמצא'
    w(f"| {i} | [`{s}`](#{re.sub(r'[^0-9A-Za-z֐-׿Ͱ-Ͽ]+', '-', s).strip('-').lower()}) | {'תווית' if k == 'label' else 'אסימון'} | **{n}** | {short.replace('|', '∣')} | {a} |")
single = sorted(s for (k, s) in rules if len(mean.get((k, s), [])) < 2)
w('\nמחרוזות שבדקתי ונמצאה להן משמעות אחת בלבד (אינן כפילות, אבל ייתכן שהן כינוי של אובייקט אחר, ראי §4): ' + ', '.join(f'`{s}`' for s in single) + '\n')
w('## 3. פירוט לפי מחרוזת\n')
w('בכל משמעות מופיעים: מספר הקבצים (blob ייחודי) שבהם יש שורה מהמשמעות, התאריך הראשון והאחרון, מספר השיחות, הקול (owner = הנתיב מכיל user_messages או pasted_, כלומר המילים שלך; claude = כתוב בידי סוכן), וציטוטים עם מיקום repo:branch:path:line. כשהקובץ לא נמצא בקצה של אף ענף, מופיע commit במקום branch.\n')
for n, k, s, ms in idx:
    w(f"### {s}\n")
    w(f"**סוג:** {'תווית' if k == 'label' else 'אסימון'} · **ריבוי:** {n} · **שורות שלא שויכו לשום משמעות:** {resid.get((k, s), 0)}")
    if (k, s) in ack: w(f"\n**המקור מכיר בהתנגשות** ({ack[(k, s)][0]} שורות). דוגמה: \"{ack[(k, s)][1]}\"")
    w('')
    for r in sorted(ms, key=lambda r: -int(r['n_files'])):
        w(f"- **{r['meaning_id']}: {r['meaning']}**. ‏{r['n_files']} קבצים, {r['n_lines']} שורות, {r['first_date']} עד {r['last_date']}, ‏{r['n_sessions']} שיחות, קול: {r['voice']}.")
        for q in quotes[(k, s, r['meaning_id'])][:3]:
            w(f"  - \"{q['quote'][:260].replace('|', '∣')}\"  \n    `{q['location']}:{q['line']}`")
    w('')
w('## 4. אובייקט אחד, הרבה שמות\n')
w('כאן אותו אובייקט מופיע בתוויות שונות, בענפים או במסמכים שונים. זה מה שהסתיר עבודה קיימת. בטבלה הראשונה יש קבוצות שזיהיתי בעצמי מתוך הציטוטים (החלטה שלי). בטבלה השנייה יש כינויים שהמקורות עצמם מצהירים עליהם (≡, ‏"same as", טבלת §1.1). הפירוט המלא, עם ציטוטים: [aliases.tsv](aliases.tsv).\n')
al = rd(os.path.join(OUT, 'aliases.tsv'))
byg = collections.OrderedDict()
for r in al: byg.setdefault(r['group_id'], []).append(r)
w('### 4.1 קבוצות שזיהיתי (curated)\n\n| קבוצה | האובייקט | השמות | ציטוט לדוגמה |\n|---|---|---|---|')
for g, rs in byg.items():
    if rs[0]['source'] != 'curated cross-label': continue
    w(f"| {g} | {rs[0]['object']} | {', '.join(r['name'] for r in rs)} | \"{rs[0]['evidence_quote'][:120].replace('|', '∣')}\" `{rs[0]['location']}` |")
w('\n### 4.2 כינויים מפורשים במקורות\n\n| קבוצה | השמות | ציטוט | מיקום |\n|---|---|---|---|')
for g, rs in byg.items():
    if rs[0]['source'] == 'curated cross-label': continue
    w(f"| {g} | {rs[0]['object'].replace('|', '∣')} | \"{rs[0]['evidence_quote'][:110].replace('|', '∣')}\" | `{rs[0]['location']}:{rs[0]['line']}` |")
w('\n## 5. השכבה האוטומטית: 60 המחרוזות עם הכי הרבה אשכולות (לא נקראו)\n')
w('אלה מועמדים בלבד. אשכול הוא קבוצת הגדרות עם מילים דומות. ניסוחים שונים של אותה משמעות מתפצלים לכמה אשכולות, ולכן המספר הוא חסם עליון גס. הרשימה המלאה: `raw/auto_meanings.tsv` ו-`raw/auto_multiplicity.tsv`.\n')
w('| מחרוזת | סוג | אשכולות | קבצים עם הגדרה |\n|---|---|---|---|')
top = sorted((r for r in am if r['string'] not in cur and int(r['mult_all']) >= 2), key=lambda r: -int(r['mult_all']))[:60]
for r in top:
    w(f"| `{r['string'].replace('|', '∣')}` | {'תווית' if r['kind'] == 'label' else 'אסימון'} | {r['mult_all']} | {r['files_with_defs']} |")
w('\n## 6. גבולות\n')
w('הפירוט המלא ב-[METHOD.md](METHOD.md). בקצרה: (א) השכבה המאומתת מכסה %d מחרוזות. כל השאר נמצאות רק בשכבה האוטומטית. (ב) כלל שיוך הוא regex על שורה אחת. שורה שלא תאמה לשום כלל נספרת כ"לא שויכה", ולא כמשמעות. (ג) משמעויות שהופיעו רק בלי הגדרה (שימוש בלבד, בלי gloss) לא נתפסו בשכבה האוטומטית. (ד) הקול נקבע לפי הנתיב בלבד. ציטוטים שלך בתוך קבצים של סוכנים מסומנים claude. (ה) התאריך והשיחה הם של הקומיטים שנגעו בקובץ, ולא של השורה עצמה.\n' % len(rules))
open(os.path.join(OUT, 'DUPLICATES.md'), 'w').write('\n'.join(L))
print(json.dumps(tot, ensure_ascii=False))
