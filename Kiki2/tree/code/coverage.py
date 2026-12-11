"""Which included contents (both lists, out/included_index.json) are NOT nodes in TREE, and why. Writes COVERAGE.md."""
import json, re, os, collections
IDX = {x['sha12']: x for x in json.load(open('out/included_index.json'))}
used = set(re.findall(r"'([0-9a-f]{12})'", open('code/build_tree.py').read())) & set(IDX)
def base(x): return re.sub(r'^[0-9a-f]{12}_', '', os.path.basename(x['locs'][0][1].split('!')[-1]))
def txt(s):
    f = f'out/content/{s}.txt'; return open(f, errors='replace').read() if os.path.exists(f) else None
byb = collections.defaultdict(list)
for s in used: byb[base(IDX[s])].append(s)
rows = []
for s, x in IDX.items():
    if s in used: continue
    b = base(x); t = txt(s); why = None
    for u in byb.get(b, []):
        tu = txt(u)
        if t is not None and tu is not None and tu.startswith(t.rstrip('\n')): why = f'גרסה מוקדמת וקצרה של `{u}` שבעץ (רישא שלה, אין תוצאה נוספת)'; break
    if why is None:
        why = 'קובץ אינדקס/קטלוג מהרשימה שלי: מפרט הרצות, אין בו תוצאה משלו (ראו round2/DISPUTED_36.md: אף מדידה לא נמצאת רק בקטלוג)' if b.endswith('.tsv') or b.endswith('COMMITS.txt') else 'לא סווג: לבדיקה'
    rows.append((why, s, x['by'], x['locs'][0][2], b))
rows.sort()
L = ['# כיסוי: תכנים מהרשימות שאינם צמתים בעץ', '', f'תכנים בשתי הרשימות: {len(IDX)}. צמתים בעץ: {len(used)}. לא בעץ: {len(rows)}.', '',
     '| סיבה | sha12 | רשימה | קובץ |', '|---|---|---|---|']
L += [f'| {w} | {s} | {by} | [{b}]({lk}) |' for w, s, by, lk, b in rows]
open('COVERAGE.md', 'w').write('\n'.join(L) + '\n')
print(len(IDX), len(used), len(rows)); print(collections.Counter(r[0][:40] for r in rows))
