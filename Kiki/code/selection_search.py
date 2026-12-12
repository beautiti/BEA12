"""Search for scripts and outputs on the selection function, its weights and the fibre transition.

Reads every blob of type .py/.out/.txt/.json/.log in the whole git history of both repositories
(git rev-list --all --objects; each blob once), searches it case-insensitively, classifies the hits
by topic, and writes:
  Kiki/out/selection_search_hits.tsv    every matching line (repo, blob, path, line, text)
  Kiki/out/selection_search_topics.tsv  per topic: one row per distinct file name (kind, copies, first hit)
  Kiki/out/selection_search.out         counts
No raw records are read and no repository code is run.
usage: python3 -I Kiki/code/selection_search.py [/home/user/Mor] [/home/user/Mor99]
"""
import sys, os, re, subprocess, collections

REPOS = [('Mor', sys.argv[1] if len(sys.argv) > 1 else '/home/user/Mor'),
         ('Mor99', sys.argv[2] if len(sys.argv) > 2 else '/home/user/Mor99')]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'out')
EXT = ('.py', '.out', '.txt', '.json', '.log')
PATTERN = re.compile(r'w_k|w\[k\]|weights?\b|\blam\b|lambda|λ|psi_?theta|Ψ_Θ|arg ?extr|argmin|argmax|nearest|closest'
                     r'|I_\{?j|cell_?j|isometr|contraction|successor|functional.rule|garp|objective', re.I)
TOPICS = {
    '1 selection function / objective / weights': r'argmin|argmax|arg ?extr|nearest|closest|psi_?theta|ψ_θ|objective|garp|\bw_k\b|w\[k\]|\bweights?\b',
    '2 weight-vector structure': r'weight.?vector|w\^t|a\^t|a = \(a_0',
    '3 isometry / contraction on transitions': r'isometr|contraction|rho_?n?\s*<=',
    '4 cell pairs (j_n, j_n+1) / I_j': r'\(j_n,\s*j_n\+1\)|j_n\+1|j_\{n\+1\}|i_\{?j|cell_?j|cells? j',
    '5 transition function (successor / functional rule)': r'successor|nn_succ|functional.rule|\[FR\]|transfer',
}
NOISE = re.compile(r'Kiki2/tree/out/content|tree\.json|ledger|registry|inventory|tokens|truth|state\.json|INDEX|manifest'
                   r'|scan_unique|vocab|labeled|file_status|zero_hit|tails|G1_outputs_notes|build_(tree|doc|phase1|export)'
                   r'|topics\.py|kim3/audit/scan\.py|Kiki/out/selection_search', re.I)
OUTRX = re.compile(r'(^|/)(out|outputs?|results?|logs?)(/|$)|_out\b|_out\.|output|\.out$|\.log$|result', re.I)


def kind(p):
    if p.endswith('.py'):
        return 'script'
    if p.endswith(('.out', '.log')) or OUTRX.search(p):
        return 'output'
    return 'other'


def blobs(path):
    r = subprocess.run(['git', '-C', path, 'rev-list', '--all', '--objects'], capture_output=True, text=True, check=True)
    seen = {}
    for line in r.stdout.splitlines():
        p = line.split(' ', 1)
        if len(p) == 2 and p[1].endswith(EXT) and p[0] not in seen:
            seen[p[0]] = p[1]
    return seen


rows = []
nblobs = {}
for name, path in REPOS:
    B = blobs(path); nblobs[name] = len(B)
    cat = subprocess.Popen(['git', '-C', path, 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    for sha, p in B.items():
        cat.stdin.write((sha + '\n').encode()); cat.stdin.flush()
        hdr = cat.stdout.readline().split(); n = int(hdr[2]); data = cat.stdout.read(n); cat.stdout.read(1)
        try:
            t = data.decode('utf-8')
        except UnicodeDecodeError:
            continue
        for i, line in enumerate(t.splitlines(), 1):
            if PATTERN.search(line):
                rows.append((name, sha, p, i, line.strip()[:200].replace('\t', ' ')))
    cat.stdin.close(); cat.wait()

with open(os.path.join(OUT, 'selection_search_hits.tsv'), 'w') as f:
    f.write('repo\tblob\tpath\tline\ttext\n')
    for r in rows:
        f.write('%s\t%s\t%s\t%d\t%s\n' % r)

topic = {t: collections.defaultdict(list) for t in TOPICS}
for repo, sha, p, i, txt in rows:
    if NOISE.search(p) or p.endswith('.md'):
        continue
    if p.endswith('.py') and re.search(r'meet|join', txt, re.I):
        continue
    for t, rx in TOPICS.items():
        if re.search(rx, txt, re.I):
            topic[t][(kind(p), os.path.basename(p))].append((repo, sha, p, i, txt))

with open(os.path.join(OUT, 'selection_search_topics.tsv'), 'w') as f:
    f.write('topic\tkind\tname\thits\tcopies\trepo\tblob\tpath\tline\ttext\n')
    for t, d in topic.items():
        for (k, b), v in sorted(d.items(), key=lambda kv: (kv[0][0], -len(kv[1]), kv[0][1])):
            r = v[0]
            f.write('%s\t%s\t%s\t%d\t%d\t%s\t%s\t%s\t%d\t%s\n' % (t, k, b, len(v), len({x[2] for x in v}), r[0], r[1], r[2], r[3], r[4]))

with open(os.path.join(OUT, 'selection_search.out'), 'w') as f:
    def say(*a):
        print(*a); print(*a, file=f)
    say('blobs searched (.py .out .txt .json .log, whole history, each blob once):', nblobs)
    say('matching lines:', len(rows), '; blobs with a match:', len({(r[0], r[1]) for r in rows}),
        '; distinct (repo, path):', len({(r[0], r[2]) for r in rows}))
    c = collections.Counter(kind(p) for p in {(r[0], r[2]) for r in rows} for p in [p[1]])
    say('distinct (repo, path) by kind:', dict(c))
    for t, d in topic.items():
        k = collections.Counter(x for x, _ in d)
        say('%s: distinct names %d ; scripts %d ; outputs %d ; other %d' % (t, len(d), k['script'], k['output'], k['other']))
