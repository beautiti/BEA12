"""Agent classification of Kiki2/agent/out/ag_candidates.tsv, and comparison with Claude's decisions
(Kiki2/out/ms_classified.tsv), per content (sha256).

Writes:
  Kiki2/agent/out/ag_classified.tsv   every candidate location: agent decision, category, reason, Claude's status
  Kiki2/agent/out/ag_delta.tsv        one row per distinct content where agent and Claude disagree
All regexes re.I.  Manual review overrides are in REVIEW (content sha256 prefix -> decision, reason); each one was
read by hand and is logged in Kiki2/agent/AGENT_JOURNAL.md.
"""
import csv, re, collections, sys, json, os
csv.field_size_limit(10**9)
A = '/home/user/Mor/Kiki2/agent/out'
C = '/home/user/Mor/Kiki2/out'
rows = list(csv.DictReader(open(f'{A}/ag_candidates.tsv', encoding='utf-8'), delimiter='\t'))
claude = collections.defaultdict(list)
for r in csv.DictReader(open(f'{C}/ms_classified.tsv', encoding='utf-8'), delimiter='\t'):
    claude[r['sha256']].append(r)

def claude_status(h):
    xs = claude.get(h)
    if not xs: return 'NOT_CANDIDATE', ''
    inc = [x for x in xs if x['decision'] == 'INCLUDE']
    if inc: return 'INCLUDED', inc[0]['category']
    return 'EXCLUDED', xs[0]['reason'][:120]

REPORT_EXT = {'.md', '.html', '.svg', '.dot', '.tex', '.pdf', '.docx', '.pptx', '.xlsx'}
REPORT_NAME = re.compile(r'(report|summary|synthesis|readme|overview|journal|handoff|changelog|verdict|findings|conclusion'
                         r'|digest|recap|answers|decisions|_registry|registry_|categories|inventory)', re.I)
# files ABOUT other files (inventories, quote tables, token tables, commit lists, conversation exports, scans).
META = re.compile(r'(inventor|sources_inventory|registry|catalog|_categories|categories\.|tokens/|ALL_TOKENS|COMMITS|auto_quotes|strong_defs'
                  r'|statements\.tsv|hits_all|ACCOUNTING|FULL_LIST|marker_lines|(?:^|/)units\.tsv|_items\.tsv|conversation|_messages|tool_calls'
                  r'|tool_results|scope_index|scan_|_scan|duplicates_|dedup|file_?list|listing|links\.json|vocab|/raw/|corpus_index)', re.I)
SCANNER = re.compile(r'(subprocess[^\n]{0,80}\bgit\b|\bgit\s+(?:log|ls-tree|cat-file|grep|rev-list|show)|os\.walk|glob\.glob|re\.compile\([^)]*(?:UNSAT|clauses|cnf))', re.I)
MCTX = re.compile(r'(mealy|moore|\bdfa\b|\bnfa\b|automat|\bq0\b|reset|free.?start|no machine|\d+\s+states|states\s*=|n_?states|k_?states'
                  r'|myhill|nerode|clique|contradictory|lower bound on k|admissible k|machine|מכונ|אוטומט|מצבים|planted)', re.I)
SOLVER_BIN = re.compile(r'(cadical|kissat|minisat|glucose|picosat|cryptominisat|lingeling|drat.?trim|\bz3\b)', re.I)
WEEKDAY_SAT = re.compile(r'(?:Sun|Mon|Tue|Wed|Thu|Fri)[^\n]{0,40}\bSat\b|\bSat\b[^\n]{0,3}(?:→|->|\)|,\s*(?:Sun|Mon))', re.I)
OUT_EXT = {'.out', '.txt', '.log', '.tsv', '.csv', '.json', '.jsonl', '(none)', '.err', '.res'}
SCRIPT_EXT = {'.py', '.sh', '.ipynb', '.c', '.jl', '.r', '.m'}

def kmeanings(x):
    return '+'.join(t for t, v in (('states', int(x['u_ms']) + int(x['ag'])), ('fiber', int(x['u_fiber'])), ('base', int(x['u_base']))) if v)

def decide(x):
    e = x['ext']; loc = x['path'] + ('!/' + x['member'] if x['member'] else ''); name = loc.rsplit('/', 1)[-1]
    terms = (x['ag_terms'] + ',' + x['u_ms_terms']).lower()
    # machine-state context: an expansion term, the file's own path/name, or a term of the user's K=machine-states expression
    # that names a solver run (clauses= / vars= / symbols= / reset= / planted / solver / cnf)
    mctx = bool(MCTX.search(terms) or MCTX.search(loc) or re.search(r'(clauses?\s*=|vars\s*=|symbols\s*=|reset\s*=|planted|solver|cnf)', x['u_ms_terms'], re.I))
    run2, sstat, dratv, clique = int(x['run2']), int(x['sstat']), int(x['dratv']), int(x['clique'])
    if e in ('.cnf', '.cnf.gz') or (x['dimacs'] == 'True' and e not in ('.drat', '.drat.gz') and e not in SCRIPT_EXT):
        return 'INCLUDE', 'AO4 CNF formula (DIMACS) of a K-state machine question', 'DIMACS header p cnf'
    if e in ('.drat', '.drat.gz'):
        return 'INCLUDE', 'AO5 DRAT proof of a K-state UNSAT', 'drat proof artefact'
    if e in REPORT_EXT:
        return 'EXCLUDE', '', f'report/document type {e}'
    if META.search(loc) and not x['py_solver']:
        return 'EXCLUDE', '', f'meta file about other files ({META.search(loc).group(0)})'
    if REPORT_NAME.search(name) and not x['py_solver']:
        return 'EXCLUDE', '', f'summary/report by name ({REPORT_NAME.search(name).group(0)})'
    if e in ('.patch', '.diff'):
        return 'EXCLUDE', '', 'patch/diff: a change record, its scripts/outputs are scanned as blobs in their own commits'
    is_script = e in SCRIPT_EXT or (e == '(none)' and x['shebang'] == '1')
    if is_script:
        solver = bool(x['py_solver']) or x['subproc_solver'] == '1' or x['writes_pcnf'] == '1' or (e == '.sh' and SOLVER_BIN.search(terms))
        if e == '.c':
            if re.search(r'drat|rup|lemma', terms):
                return 'INCLUDE', 'AS3 RUP/DRAT checker source (verifies K-state UNSAT certificates)', 'C checker: ' + terms[:60]
            return 'EXCLUDE', '', '.c without DRAT/RUP checker terms'
        if solver and mctx:
            if e == '.sh': return 'INCLUDE', 'AS2 shell driver: solver / DRAT check on K-state CNFs', 'solver binary: ' + SOLVER_BIN.search(terms).group(0)
            return 'INCLUDE', 'AS1 SAT/SMT encoding of a K-state machine', f'solver={x["py_solver"] or "binary/p cnf"}'
        if solver and not mctx:
            return 'EXCLUDE', '', f'solver use without machine-state context (other K meaning?): {kmeanings(x)}'
        if clique or re.search(r'(myhill|nerode|reset.?conflict|minimal (?:machine|automaton)|lower bound on k|contradictory|transition function|witness simulation)', terms):
            if re.search(r'(mealy|automat|machine|states|מכונ|אוטומט|מצבים|q0|reset)', terms):
                return 'INCLUDE', 'AS4 automaton / state-count computation without solver', 'construct: ' + terms[:80]
        return 'EXCLUDE', '', 'script: machine-state words only, no solver and no state construct'
    if e in OUT_EXT or e not in SCRIPT_EXT:
        if dratv or sstat:
            return 'INCLUDE', 'AO2 solver status / DRAT verification output', f'sstat={sstat} dratv={dratv}'
        if run2 and mctx and not WEEKDAY_SAT.search(x['run_sample']):
            return 'INCLUDE', 'AO1 run output: K=n -> SAT/UNSAT' + (' (with planted control)' if 'planted' in terms else ''), 'run line: ' + x['run_sample'][:100]
        if clique and mctx:
            return 'INCLUDE', 'AO3 lower bound / consistency output on K without solver', f'clique/contradictory lines={clique}'
        return 'EXCLUDE', '', 'output with machine-state words but no run line, status, bound or verification'
    return 'EXCLUDE', '', f'type {e}'

# ---- manual review overrides (sha256 prefix, 12 hex) -> (decision, category or '', reason) ----
REVIEW = {}
try:
    for r in csv.DictReader(open('/home/user/Mor/Kiki2/agent/code/review.tsv', encoding='utf-8'), delimiter='\t'):
        REVIEW[r['sha12']] = (r['decision'], r['category'], r['reason'])
except FileNotFoundError:
    pass

for x in rows:
    d, c, r = decide(x)
    if x['sha256'][:12] in REVIEW:
        d2, c2, r2 = REVIEW[x['sha256'][:12]]
        d, c, r = d2, (c2 or c if d2 == 'INCLUDE' else ''), 'manual review: ' + r2
    x['decision'], x['category'], x['reason'] = d, c, r
    x['k_meanings'] = kmeanings(x)
    # deleted = absent from every BRANCH tip (refs/remotes/origin/* = o/, refs/heads/* = h/); the fetch refs
    # refs/agentpull/* (PR heads) and refs/agentsha/* (commits of deleted branches) are not branches
    x['deleted_everywhere'] = str(not any(t.startswith(('o/', 'h/')) for t in x['in_tips'].split(';') if t))
    x['claude_status'], x['claude_detail'] = claude_status(x['sha256'])

# ---- extras: machine-state files with no regex hit at all (e.g. clique certificates = lists of numbers), found by
# reading a commit by hand. Each gets the same columns; the link is to the commit that introduced the blob. ----
import subprocess, hashlib, urllib.parse
REPO_DIR = {'Mor': '/home/user/Mor', 'Mor99': '/home/user/mor99'}
REPO_URL = {'Mor': 'https://github.com/beautiti/Mor', 'Mor99': 'https://github.com/beautiti/Mor99'}
checks = {}
for r in csv.DictReader(open(f'{A}/ag_checksums.tsv', encoding='utf-8'), delimiter='\t'): checks[r['sha256']] = r['listed_in']
try:
    extras = list(csv.DictReader(open('/home/user/Mor/Kiki2/agent/code/extra.tsv', encoding='utf-8'), delimiter='\t'))
except FileNotFoundError:
    extras = []
for e in extras:
    g = lambda *a: subprocess.run(['git', '-c', 'core.quotePath=false', '-C', REPO_DIR[e['repo']], *a], capture_output=True, check=True).stdout
    blob = g('rev-parse', f"{e['commit']}:{e['path']}").decode().strip()
    data = g('cat-file', 'blob', blob)
    intro = g('log', '--all', '--format=%H %ad', '--date=short', '--reverse', f'--find-object={blob}').decode().split()
    tips = g('for-each-ref', '--format=%(refname)', f'--contains={intro[0]}').decode().split()
    tips = [t for t in tips if t.startswith(('refs/remotes/origin/', 'refs/heads/'))]
    in_tips = [t for t in tips if g('ls-tree', '-r', t, '--', e['path']).decode().split()[2:3] == [blob]] if tips else []
    h = hashlib.sha256(data).hexdigest()
    x = {c: '' for c in rows[0].keys()}
    x.update(repo=e['repo'], blob=blob, path=e['path'], all_paths=e['path'], commit=intro[0], date=intro[1],
             link=f"{REPO_URL[e['repo']]}/blob/{intro[0]}/{urllib.parse.quote(e['path'])}", in_tips=';'.join(in_tips),
             deleted_everywhere=str(not in_tips), ext=os.path.splitext(e['path'])[1], size=len(data), sha256=h,
             signed='sha256' if h in checks else 'no', signed_by=checks.get(h, ''), decision='INCLUDE', category=e['category'],
             reason='manual (no regex hit): ' + e['reason'], k_meanings='states')
    x['claude_status'], x['claude_detail'] = claude_status(h)
    if h not in {y['sha256'] for y in rows}: rows.append(x)

cols = list(rows[0].keys())
with open(f'{A}/ag_classified.tsv', 'w', encoding='utf-8') as f:
    f.write('\t'.join(cols) + '\n')
    for x in rows: f.write('\t'.join(str(x[c]).replace('\t', ' ') for c in cols) + '\n')

# Claude-included contents the agent never saw as candidate (should be none)
seen = {x['sha256'] for x in rows}
lost = [h for h, xs in claude.items() if any(y['decision'] == 'INCLUDE' for y in xs) and h not in seen]
by = collections.OrderedDict()
for x in sorted(rows, key=lambda x: (x['category'], x['path'], x['member'])):
    by.setdefault(x['sha256'], []).append(x)
delta = []
for h, xs in by.items():
    inc = [x for x in xs if x['decision'] == 'INCLUDE']
    st = xs[0]['claude_status']
    if inc and st != 'INCLUDED': delta.append(('AGENT_ADDS', inc[0], len(xs)))
    if not inc and st == 'INCLUDED': delta.append(('AGENT_REJECTS_CLAUDE', xs[0], len(xs)))
with open(f'{A}/ag_delta.tsv', 'w', encoding='utf-8') as f:
    f.write('kind\tsha12\tcategory\tclaude_status\tclaude_detail\tagent_reason\tlocations\tdeleted\tsigned\tloc\tlink\trun_sample\n')
    for k, x, n in delta:
        loc = x['repo'] + ':' + x['path'] + ('!/' + x['member'] if x['member'] else '')
        f.write('\t'.join([k, x['sha256'][:12], x['category'], x['claude_status'], x['claude_detail'], x['reason'][:120], str(n),
                           x['deleted_everywhere'], x['signed'], loc, x['link'], x['run_sample'][:120]]) + '\n')
c = collections.Counter((x['decision'], x['category'] or x['reason'].split(':')[0].split('(')[0].strip()) for x in rows)
for k, v in sorted(c.items()): print(v, *k)
print('distinct included contents', len({x['sha256'] for x in rows if x['decision'] == 'INCLUDE'}))
print('delta', collections.Counter(k for k, _, _ in delta))
print('Claude-included contents not among agent candidates:', len(lost), lost[:5])
