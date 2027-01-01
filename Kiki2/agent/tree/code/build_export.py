"""Round 5: self-contained export of the tree: TREE.md followed by a table of every node and the output it cites
(repo, commit, path, blob, sha256, status, ✍️, quoted line).
usage: python3 -I build_export.py <tree_nodes.json> <TREE.md> <out.md>"""
import sys, json
NJ, TM, OUT = sys.argv[1:4]
N = json.load(open(NJ, encoding='utf-8'))
tree = open(TM, encoding='utf-8').read().replace('](code/', '](../code/').replace('](out/', '](../out/')
def esc(t): return (t or '').replace('|', '\\|').replace('\n', ' ')
rows = ['| # | צומת | מאגר | קומיט | קובץ פלט | blob | sha256 | מצב | ✍️ | השורה המצוטטת |', '|---|---|---|---|---|---|---|---|---|---|']
for i, (k, n) in enumerate(N.items(), 1):
    if n.get('missing'):
        rows.append(f"| {i} | `{k}` | — | — | — | — | — | MISSING | — | {esc(n['text'])} |"); continue
    path = f"[{esc(n['path'])}]({n['link']})" if not n.get('local') else f"`Kiki2/agent/tree/{n['path']}`"
    rows.append(f"| {i} | `{k}` | {n['repo']} | `{n['commit']}` | {path} | `{(n.get('blob') or '')[:12]}` | `{n['sha'][:16]}` | {n['status']} | "
                f"{esc(n['signed'])} | {('`' + esc(n['key']) + '`') if n.get('key') else ''} |")
ev = [k for k in N if k.startswith('ev_')]
head = (f"# ייצוא העץ של הסוכן העוקב (עצמאי)\n\n"
        f"קובץ זה עומד בפני עצמו: העץ המלא, ואחריו טבלה של כל {len(N)} הצמתים עם קובץ הפלט שכל צומת מצטט "
        f"(מאגר, קומיט, נתיב, blob, sha256, מצב, ✍️ והשורה המצוטטת, שנבדקה מילה במילה). "
        f"צמתי הראיות של סבב 5 (קידומת `ev_`): {len(ev)}.\n\n---\n\n")
open(OUT, 'w', encoding='utf-8').write(head + tree + '\n\n---\n\n## נספח: כל הצמתים והפלטים שהם מצטטים\n\n' + '\n'.join(rows) + '\n')
print('written', OUT, 'nodes', len(N), 'ev', len(ev))
