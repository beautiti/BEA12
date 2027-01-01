"""Classify the machine-state candidates (Kiki2/out/ms_candidates.tsv) into custom categories, keep only scripts and
outputs that performed machine-state computations, exclude summaries / reports / scanners, and write:
  Kiki2/out/ms_classified.tsv   every candidate with decision + category + reason
  Kiki2/MACHINE_STATES_LIST.md  the list (clickable links only, signature column)
Rules are explicit below; every excluded candidate keeps its reason.
"""
import csv, re, collections, os, sys
csv.field_size_limit(10**9)
OUT = '/home/user/Mor/Kiki2/out'
rows = list(csv.DictReader(open(f'{OUT}/ms_candidates.tsv', encoding='utf-8'), delimiter='\t'))

REPORT_NAME = re.compile(r'(report|summary|synthesis|audit|ledger|readme|index|inventory|registry|claims?\b|catalog|manifest'
                         r'|journal|answers|handoff|changelog|overview|status|notes|review|verdict|findings|conclusion|map_formal|'
                         r'system_map|toc|digest|recap|protocol|plan\b|todo)', re.I)
SCANNER_SRC = re.compile(r'(UNSAT\|SAT|re\.compile\([^)]*(UNSAT|clauses|cnf)|scan_v2|ledger|git\s+(log|ls-tree|cat-file|grep)|rev-list)', re.I)
CORE_AUTOMATON = re.compile(r'(mealy|moore|dfa|nfa|finite[\s_-]*state|state[\s_-]*machine|automat|myhill|nerode|reset[\s_-]*conflict'
                            r'|no\s+machine\s+with|machine\s+with\s+k|k_states|n_states|num_states|q0|free[\s_-]*start|sat_states)', re.I)
SOLVER_MODS = {'pysat', 'pycosat', 'z3', 'pulp', 'ortools'}
# a concrete machine-state construct (not just the word "mealy"/"automaton")
CONSTRUCT = re.compile(r'(\bq0\b|reset[\s_-]*conflict|myhill|nerode|\bn_states\b|\bnum_states\b|\bk_states\b|states\s*=\s*\d'
                       r'|no\s+machine\s+with|machine\s+with\s+k|k\s*<=\s*\d+\s+states|free[\s_-]*start|sat_states|input\s+prefix|different\s+output|output\s+alphabet'
                       r'|minimal\s+(?:machine|automaton))', re.I)
KIND = re.compile(r'(mealy|moore|dfa|nfa|automat|finite[\s_-]*state|state[\s_-]*machine|reset[\s_-]*conflict|no\s+machine|input\s+prefix|output\s+alphabet|מכונ|אוטומט|מצבים)', re.I)
# files ABOUT the repository / conversation, not computations: inventories, scans, duplicate dumps, labelled
# tables of other files, commit lists, conversation-export messages and tool-call records
META_PATH = re.compile(r'(inventor|scan|duplicates|strings_scanned|_labeled|COMMITS|user_messages|assistant_messages|other_tools'
                       r'|tool_calls|tool_results|conversation|registry|catalog|corpus_index|meanings|/mapping/truth/|claims|ledger'
                       r'|dedup|tree_before|tree_after|verification|move_log|docs_index|/raw/|evidence|file_?list|listing|vocab'
                       r'|relevance|statements|templates|links\.json|(?:^|/)mapping/state\.json'
                       r'|/maps\d*/|/items/|spec|aspects|decisions|disposition|defs\d*|truth|tokens|collisions|signature|gamma/roots|agent_scratch|direction|render|agents_out|_files\.tsv)', re.I)
# constructs that are results inside an output (not filenames such as 07_reset_conflict.out / sat_states_ledger.out)
CONSTRUCT_OUT = re.compile(r'(\bq0\b|reset\s+conflict|myhill|nerode|\bn_states\b|\bnum_states\b|\bk_states\b|states\s*=\s*\d'
                           r'|no\s+machine\s+with|machine\s+with\s+k|k\s*<=\s*\d+\s+states|free\s+start|input\s+prefix|different\s+output|output\s+alphabet'
                           r'|minimal\s+(?:machine|automaton))', re.I)
TEXT_OUT = {'.out', '.txt', '.log', '.tsv', '.csv', '.json', '(none)', '.err', '.res'}

def decide(x):
    e = x['ext']; name = (x['member'] or x['path']).rsplit('/', 1)[-1]
    mods = set(filter(None, x['mods'].split(','))); calls = set(filter(None, x['calls'].split(',')))
    ms, msx, runs = int(x['ms']), int(x['ms_ext']), int(x['runs'])
    core = bool(CORE_AUTOMATON.search(x['ext_terms']))
    fiber, base = int(x['fiber']), int(x['base'])
    k_tag = '+'.join(t for t, v in (('states', ms + msx), ('fiber', fiber), ('base', base)) if v)
    # --- solver artefacts ---
    if e == '.cnf' or (x['dimacs'] == 'True' and e != '.drat'):
        return 'INCLUDE', 'O4 CNF formula (DIMACS)', 'DIMACS header p cnf', k_tag
    if e == '.drat':
        return 'INCLUDE', 'O5 DRAT proof', 'drat proof artefact', k_tag
    # --- meta files about the repository / conversation ---
    loc = (x['path'] + '!/' + x['member']) if x['member'] else x['path']
    if META_PATH.search(loc) and not (mods & SOLVER_MODS) and not runs:
        return 'EXCLUDE', '', f'meta file about the repository/conversation ({META_PATH.search(loc).group(0)}), not a computation', k_tag
    # --- reports / summaries ---
    if e in ('.md', '.html', '.svg', '.dot', '.tex'):
        return 'EXCLUDE', '', f'report/document type {e}', k_tag
    if REPORT_NAME.search(name) and not (mods & SOLVER_MODS):
        return 'EXCLUDE', '', f'summary/report by name ({REPORT_NAME.search(name).group(0)})', k_tag
    # --- scripts ---
    if e in ('.py', '.sh', '.ipynb'):
        if x['py_ok'] == 'syntax_error' and not (mods & SOLVER_MODS):
            return 'EXCLUDE', '', 'python does not parse and no solver import', k_tag
        solver = bool(mods & SOLVER_MODS) or bool(calls & {'Solver', 'IDPool', 'add_clause', 'append_formula', 'CardEnc', 'PBEnc',
                                                          'solve_limited', 'get_model', 'Cadical153', 'Cadical195', 'Glucose4',
                                                          'Glucose3', 'Minisat22', 'Lingeling', 'MapleChrono', 'Optimize'})
        cnfwriter = re.search(r'p cnf', x['ms_terms'] + x['ext_terms'], re.I) is not None
        if e == '.sh' and re.search(r'(cadical|kissat|minisat|glucose|picosat|cryptominisat|z3|drat-trim)', x['ext_terms'] + x['ms_terms'], re.I):
            return 'INCLUDE', 'S5 shell driver of a SAT solver', 'calls a solver binary', k_tag
        if solver or cnfwriter:
            t = (x['ms_terms'] + ',' + x['ext_terms']).lower()
            if 'planted' in t: cat = 'S3 SAT encoding - planted control (known machine)'
            elif re.search(r'free[\s_-]*start|reset\s*=\s*free', t): cat = 'S2 SAT encoding - free start state'
            elif re.search(r'mealy|q0|reset', t): cat = 'S1 SAT encoding - Mealy machine, reset to q0'
            elif re.search(r'dfa|automat|finite', t): cat = 'S4 SAT encoding - DFA / automaton'
            else: cat = 'S6 SAT/solver computation on states (other encoding)'
            return 'INCLUDE', cat, f'solver api: {",".join(sorted(mods & SOLVER_MODS | calls))}', k_tag
        if SCANNER_SRC.search(x['ms_terms'] + x['ext_terms']) or re.search(r'scan|ledger|registry|inventory|audit|report|summar', name, re.I):
            return 'EXCLUDE', '', 'scanner / report generator (reads other files, no state computation)', k_tag
        if e == '.py' and CONSTRUCT.search(x['ext_terms']) and KIND.search(x['ext_terms']):
            return 'INCLUDE', 'S7 automaton / state computation without solver', 'construct in code: ' + x['ext_terms'][:80], k_tag
        return 'EXCLUDE', '', 'machine-state regex hit only (no solver, no automaton construct): ' + x['ms_terms'][:80], k_tag
    # --- outputs ---
    if e in TEXT_OUT:
        if runs:
            t = (x['ms_terms'] + ',' + x['ext_terms']).lower()
            cat = 'O1 SAT/UNSAT run output (K = machine states)'
            if 'planted' in t: cat = 'O2 run output that includes a planted control'
            return 'INCLUDE', cat, f'{runs} run lines K=n..SAT/UNSAT', k_tag
        if CONSTRUCT_OUT.search(x['ext_terms']) and KIND.search(x['ext_terms']):
            return 'INCLUDE', 'O3 automaton / state-count output (no solver run line)', 'construct in output: ' + x['ext_terms'][:80], k_tag
        return 'EXCLUDE', '', 'regex hit only, no run line, no automaton output: ' + (x['ms_terms'] + ' ' + x['ext_terms'])[:80], k_tag
    return 'EXCLUDE', '', f'file type {e} not a script or computation output', k_tag

for x in rows:
    x['decision'], x['category'], x['reason'], x['k_meanings'] = decide(x)

cols = list(rows[0].keys())
with open(f'{OUT}/ms_classified.tsv', 'w', encoding='utf-8') as f:
    f.write('\t'.join(cols) + '\n')
    for x in rows: f.write('\t'.join(str(x[c]) for c in cols) + '\n')

inc = [x for x in rows if x['decision'] == 'INCLUDE']
# group by content (sha256): one entry per distinct content, all locations listed
groups = collections.OrderedDict()
for x in sorted(inc, key=lambda x: (x['category'], (x['member'] or x['path']).lower())):
    groups.setdefault((x['category'], x['sha256']), []).append(x)

def md_link(x):
    if x['member']:
        return f"[{x['repo']}:{x['path']}]({x['link']}) → `{x['member']}`"
    return f"[{x['repo']}:{x['path']}]({x['link']})"

bycat = collections.OrderedDict()
for (cat, h), xs in groups.items(): bycat.setdefault(cat, []).append(xs)
L = []
L.append('# רשימת סקריפטים ופלטים של "מצבי מכונה": Kiki2, סריקה ראשית\n')
L.append('**מה ברשימה:** רק סקריפטים ופלטים שביצעו חישוב של מצבי מכונה (K = מספר מצבי מכונה). סיכומים, דוחות וסורקים מוחרגים, והם מפורטים ב-`EXCLUSIONS.md`.\n')
L.append('**לינקים:** כל לינק מקובע לקומיט שבו הקובץ נכנס, ולכן הוא עובד גם לקבצים שנמחקו. קובץ שנמצא בתוך ארכיון מקבל לינק לארכיון, ואחריו נתיב הקובץ בתוך הארכיון.\n')
L.append('**חתימה ✍️:** יש לקובץ hash תיעודי. `sha256` פירושו שה-sha256 של התוכן רשום ב-`SHA256SUMS`, `*.sha256` או `MANIFEST`. `sig-sha512` פירושו שה-sha512 של התוכן רשום בקובץ `.sig`. הבדיקה כוללת את שני המאגרים ואת כל הארכיונים.\n')
L.append('**נמחק:** התוכן לא נמצא באף קצה ענף (כולל ענפים שנמחקו מהשרת אך שמורים מקומית).\n')
L.append('**K נוסף:** משמעויות K נוספות שה-regex שלהן נדלק על אותו קובץ (fiber = רדיוס הסיב, base = בסיס אוטומט).\n')
L.append(f'**סה"כ:** {len(groups)} תכנים שונים, ב-{len(inc)} מיקומים.\n')
L.append('| קטגוריה | תכנים שונים |\n|---|---|')
for cat, gs in bycat.items(): L.append(f'| {cat} | {len(gs)} |')
L.append('')
for cat, gs in bycat.items():
    L.append(f'\n## {cat} ({len(gs)})\n')
    L.append('| # | קובץ (לינק) | ✍️ | נמחק | K נוסף | עוד מיקומים |\n|---|---|---|---|---|---|')
    for i, xs in enumerate(gs, 1):
        x = xs[0]
        kinds = sorted({k for y in xs for k in y['signed'].split('+') if k != 'no'})
        sig = ('✍️ כן (' + ', '.join(kinds) + ')') if kinds else 'לא'
        dele = 'כן' if all(y['deleted_everywhere'] == 'True' for y in xs) else 'לא'
        extra = '+'.join(t for t in x['k_meanings'].split('+') if t != 'states') or '-'
        others = '<br>'.join(md_link(y) for y in xs[1:6]) + (f'<br>(+{len(xs)-6})' if len(xs) > 6 else '')
        L.append(f'| {i} | {md_link(x)} | {sig} | {dele} | {extra} | {others or "-"} |')
open('/home/user/Mor/Kiki2/MACHINE_STATES_LIST.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
c = collections.Counter((x['decision'], x['category'] or x['reason'].split(':')[0].split('(')[0].strip()) for x in rows)
for k, v in sorted(c.items()): print(v, *k)
print('distinct included contents', len(groups), 'locations', len(inc))
