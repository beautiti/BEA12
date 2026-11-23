#!/usr/bin/env python3
"""Mapping tool: inventory, ordered log, checklist, findings register.

Order is enforced: a file can be logged only if it is the next one in the
spec order (mapping/SPEC.md section 2). Nothing is ever deleted from state.

Subcommands:
  inventory                      build mapping/inventory.json (ordered)
  next                           print next file to open
  show PATH [START [END]]        print file with line numbers (does not log)
  open PATH --mode M --summary S log the opened file (must be next in order)
  item PATH --text T [--kind K]  add checklist item (test/measurement/claim) for a file
  done PATH                      mark file fully read and registered
  finding --src P:L --quote Q --domain D --kind K --topic T [--status S] [--related R]
  note --text T                  free note in the log (e.g. entering a folder)
  render                         regenerate LOG.md / CHECKLIST.md / FINDINGS.md
"""
import argparse, hashlib, json, os, sys, datetime

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
MAP = os.path.join(ROOT, 'mapping')
INV = os.path.join(MAP, 'inventory.json')
STATE = os.path.join(MAP, 'state.json')
FOLDER_ORDER = ['R1', 'analysis_scripts', 'discrete_combinatorial_system',
                'examiner_recomputation', 'examiner_review', 'investigation3',
                'investigation6', 'investigation7']
DOMAINS = {'algebra': 'אלגברה', 'geometry': 'גאומטריה', 'combinatorics': 'קומבינטוריקה',
           'none': 'ללא שפה (מתודולוגיה/נתונים)'}
KINDS = {'measurement': 'מדידה', 'test': 'בדיקה', 'definition': 'הגדרה',
         'interpretation': 'פרשנות', 'claim': 'טענה', 'data': 'נתונים', 'method': 'שיטה'}
STATUSES = {'documented': 'מתועד בקובץ', 'reproduced': 'שוחזר', 'clarify': 'דורש בירור'}


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def walk_sorted(d):
    out = []
    names = sorted(os.listdir(d))
    for n in names:
        p = os.path.join(d, n)
        if os.path.isfile(p):
            out.append(p)
    for n in names:
        p = os.path.join(d, n)
        if os.path.isdir(p):
            out.extend(walk_sorted(p))
    return out


def ordered_files():
    files = []
    for n in sorted(os.listdir(ROOT)):
        p = os.path.join(ROOT, n)
        if os.path.isfile(p):
            files.append(p)
    extra = sorted(n for n in os.listdir(ROOT) if os.path.isdir(os.path.join(ROOT, n))
                   and n not in FOLDER_ORDER and n not in ('.git', 'mapping'))
    if extra:
        sys.exit(f'unexpected folders not in spec order: {extra}')
    for d in FOLDER_ORDER:
        files.extend(walk_sorted(os.path.join(ROOT, d)))
    return [os.path.relpath(p, ROOT) for p in files]


def ftype(p):
    ext = os.path.splitext(p)[1].lower()
    return ext or '(none)'


def count_lines(p):
    try:
        with open(p, 'rb') as f:
            data = f.read()
        if b'\0' in data[:4096]:
            return None
        return data.count(b'\n') + (0 if data.endswith(b'\n') or not data else 1)
    except Exception:
        return None


def load(p, default):
    if os.path.exists(p):
        with open(p, encoding='utf-8') as f:
            return json.load(f)
    return default


def save(p, obj):
    tmp = p + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    os.replace(tmp, p)


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M:%SZ')


def get_state():
    return load(STATE, {'log': [], 'items': {}, 'done': [], 'opened': [], 'findings': []})


def cmd_inventory(a):
    rows = []
    for i, rel in enumerate(ordered_files(), 1):
        p = os.path.join(ROOT, rel)
        rows.append({'n': i, 'path': rel, 'sha256': sha(p), 'bytes': os.path.getsize(p),
                     'type': ftype(rel), 'lines': count_lines(p)})
    save(INV, rows)
    print(f'{len(rows)} files')


def inv():
    rows = load(INV, None)
    if rows is None:
        sys.exit('run inventory first')
    return rows


def next_row(st):
    opened = set(st['opened'])
    for r in inv():
        if r['path'] not in opened:
            return r
    return None


def cmd_next(a):
    st = get_state()
    r = next_row(st)
    if r is None:
        print('ALL FILES OPENED')
        return
    pending = [p for p in st['opened'] if p not in st['done']]
    if pending:
        print('NOT DONE (finish first):', pending)
    print(json.dumps(r, ensure_ascii=False))


def cmd_show(a):
    p = os.path.join(ROOT, a.path)
    with open(p, encoding='utf-8', errors='replace') as f:
        lines = f.read().split('\n')
    s = int(a.start) if a.start else 1
    e = int(a.end) if a.end else len(lines)
    for i in range(s, min(e, len(lines)) + 1):
        print(f'{i:6d}\t{lines[i-1]}')


def cmd_open(a):
    st = get_state()
    pending = [p for p in st['opened'] if p not in st['done']]
    if pending:
        sys.exit(f'previous file not marked done: {pending}')
    r = next_row(st)
    if r is None or r['path'] != a.path:
        sys.exit(f'out of order: next is {r and r["path"]}')
    cur = sha(os.path.join(ROOT, a.path))
    if cur != r['sha256']:
        sys.exit('hash changed since inventory')
    st['opened'].append(a.path)
    st['log'].append({'t': now(), 'type': 'open', 'n': r['n'], 'path': a.path,
                      'sha256': r['sha256'], 'lines': r['lines'], 'bytes': r['bytes'],
                      'mode': a.mode, 'summary': a.summary})
    save(STATE, st)
    render(st)
    print(f'logged #{r["n"]} {a.path}')


def cmd_item(a):
    st = get_state()
    if a.path not in st['opened']:
        sys.exit('file not opened')
    st['items'].setdefault(a.path, []).append({'text': a.text, 'kind': a.kind})
    save(STATE, st)
    render(st)


def cmd_done(a):
    st = get_state()
    if a.path not in st['opened']:
        sys.exit('file not opened')
    if a.path not in st['done']:
        st['done'].append(a.path)
    save(STATE, st)
    render(st)


def cmd_finding(a):
    st = get_state()
    src_path = a.src.rsplit(':', 1)[0]
    if src_path not in st['opened']:
        sys.exit('source file not opened yet')
    assert a.domain in DOMAINS and a.kind in KINDS and a.status in STATUSES
    fid = f'F{len(st["findings"]) + 1:04d}'
    st['findings'].append({'id': fid, 'src': a.src, 'quote': a.quote, 'domain': a.domain,
                           'kind': a.kind, 'topic': a.topic, 'status': a.status,
                           'related': a.related or '', 't': now()})
    save(STATE, st)
    render(st)
    print(fid)


def cmd_batch(a):
    """JSON: {"path": P, "items": [[kind, text],...], "findings": [{src,quote,domain,kind,topic,status?,related?}]}"""
    with open(a.file, encoding='utf-8') as f:
        b = json.load(f)
    st = get_state()
    if b['path'] not in st['opened']:
        sys.exit('file not opened')
    if b['path'] != st['opened'][-1]:
        sys.exit(f"batch path {b['path']} is not the file opened last ({st['opened'][-1]})")
    for k, t in b.get('items', []):
        assert k in KINDS, k
    for x in b.get('findings', []):
        assert x['src'].rsplit(':', 1)[0] in st['opened'], x['src']
        assert x['domain'] in DOMAINS and x['kind'] in KINDS and x.get('status', 'documented') in STATUSES, x
    for k, t in b.get('items', []):
        st['items'].setdefault(b['path'], []).append({'text': t, 'kind': k})
    for x in b.get('findings', []):
        assert x['src'].rsplit(':', 1)[0] in st['opened'], x['src']
        assert x['domain'] in DOMAINS and x['kind'] in KINDS and x.get('status', 'documented') in STATUSES, x
        fid = f'F{len(st["findings"]) + 1:04d}'
        st['findings'].append({'id': fid, 'src': x['src'], 'quote': x['quote'], 'domain': x['domain'],
                               'kind': x['kind'], 'topic': x['topic'], 'status': x.get('status', 'documented'),
                               'related': x.get('related', ''), 't': now()})
    save(STATE, st)
    render(st)
    print(f'{len(b.get("items", []))} items, {len(b.get("findings", []))} findings')


def cmd_adone(a):
    st = get_state()
    st.setdefault('archive_done', [])
    k = a.archive + '::' + a.member
    if k not in st['archive_done']:
        st['archive_done'].append(k)
    st['log'].append({'t': now(), 'type': 'note', 'text': f'חבר ארכיון נקרא: `{k}` – {a.summary}'})
    save(STATE, st)
    render(st)


def cmd_fid(a):
    """Print finding ids whose src matches (substring) – use before writing a cross-reference."""
    for f in get_state()['findings']:
        if a.q in f['src'] or a.q in f['quote']:
            print(f['id'], f['src'], '|', f['quote'][:70])


def cmd_dup(a):
    """Log a file that is byte-identical (sha256) to a file already opened and done."""
    st = get_state(); rows = {r['path']: r for r in inv()}
    me = rows[a.path]
    src = next((p for p in st['done'] if rows[p]['sha256'] == me['sha256'] and p != a.path), None)
    if src is None:
        sys.exit('no identical file already read')
    import filecmp
    if not filecmp.cmp(os.path.join(ROOT, src), os.path.join(ROOT, a.path), shallow=False):
        sys.exit('byte comparison failed')
    n = rows[src]['n']
    a.mode = f'השוואה בייט לבייט (sha256 ו־filecmp) לקובץ שנקרא במלואו ב־#{n}'
    a.summary = f'עותק זהה בייט לבייט של `{src}` (#{n}). התוכן, הבדיקות והממצאים נרשמו שם.'
    cmd_open(a)
    st = get_state()
    st['items'].setdefault(a.path, []).append({'text': f'זהה בייט לבייט ל־{src} (#{n})', 'kind': 'test'})
    if a.path not in st['done']:
        st['done'].append(a.path)
    save(STATE, st); render(st)


def cmd_note(a):
    st = get_state()
    st['log'].append({'t': now(), 'type': 'note', 'text': a.text})
    save(STATE, st)
    render(st)


def esc(s):
    return str(s).replace('|', '\\|').replace('\n', ' ')


def render(st):
    rows = inv()
    total = len(rows)
    L = ['# יומן רישום', '', f'נפתחו {len(st["opened"])} מתוך {total} קבצים. '
         f'נקראו ונרשמו במלואם: {len(st["done"])}.', '']
    for e in st['log']:
        if e['type'] == 'note':
            L.append(f'- `{e["t"]}` **הערה:** {e["text"]}')
        else:
            L.append(f'- `{e["t"]}` **#{e["n"]}** `{e["path"]}` · {e["lines"]} שורות · '
                     f'{e["bytes"]} בתים · sha256 `{e["sha256"][:12]}` · קריאה: {e["mode"]}  ')
            L.append(f'  {e["summary"]}')
    with open(os.path.join(MAP, 'LOG.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')

    opened, done = set(st['opened']), set(st['done'])
    C = ['# צ׳קליסט', '', f'קבצים: {len(done)}/{total} הושלמו. '
         f'פריטי בדיקה/מדידה/טענה שנרשמו: {sum(len(v) for v in st["items"].values())}.', '']
    cur = None
    for r in rows:
        top = r['path'].split('/')[0] if '/' in r['path'] else '(שורש)'
        if top != cur:
            cur = top
            C += ['', f'## {cur}', '']
        mark = 'x' if r['path'] in done else ' '
        state = '' if r['path'] in done else (' (נפתח, בתהליך)' if r['path'] in opened else '')
        C.append(f'- [{mark}] #{r["n"]} `{r["path"]}`{state}')
        for it in st['items'].get(r['path'], []):
            C.append(f'  - [x] ({KINDS.get(it["kind"], it["kind"])}) {it["text"]}')
    import glob
    adone = set(st.get('archive_done', []))
    for aj in sorted(glob.glob(os.path.join(MAP, 'archives', '*.json'))):
        d = load(aj, {})
        um = d.get('unmatched', [])
        C += ['', f'## תור: חברי הארכיון `{d["archive"]}` ללא עותק פרוס במאגר',
              '', f'{d["members"]} חברים; {len(d["matched"])} זהים בגיבוב לקובץ פרוס; '
              f'{len(um)} ללא עותק. אלה ייקראו אחרי 761 הקבצים הפרוסים (SPEC סעיף 3). '
              f'נקראו: {sum(1 for n, *_ in um if d["archive"] + "::" + n in adone)}/{len(um)}', '']
        for n, size, h in um:
            k = d['archive'] + '::' + n
            C.append(f'- [{"x" if k in adone else " "}] `{n}` ({size} בתים)')
    with open(os.path.join(MAP, 'CHECKLIST.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(C) + '\n')

    F = ['# מרשם ממצאים', '', 'סטטוסים אפשריים: מתועד בקובץ · שוחזר · דורש בירור (אין סטטוס "נפסל", ראו SPEC.md סעיף 6).', '',
         f'סה״כ ממצאים: {len(st["findings"])}', '',
         '| מזהה | מקור | שפה | סוג | נושא | סטטוס | ציטוט | קשור |', '|---|---|---|---|---|---|---|---|']
    for x in st['findings']:
        F.append(f'| {x["id"]} | `{esc(x["src"])}` | {DOMAINS[x["domain"]]} | {KINDS[x["kind"]]} | '
                 f'{esc(x["topic"])} | {STATUSES[x["status"]]} | {esc(x["quote"])} | {esc(x["related"])} |')
    with open(os.path.join(MAP, 'FINDINGS.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(F) + '\n')


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest='c', required=True)
    sp.add_parser('inventory')
    sp.add_parser('next')
    s = sp.add_parser('show'); s.add_argument('path'); s.add_argument('start', nargs='?'); s.add_argument('end', nargs='?')
    s = sp.add_parser('open'); s.add_argument('path'); s.add_argument('--mode', required=True); s.add_argument('--summary', required=True)
    s = sp.add_parser('item'); s.add_argument('path'); s.add_argument('--text', required=True); s.add_argument('--kind', default='test')
    s = sp.add_parser('done'); s.add_argument('path')
    s = sp.add_parser('finding'); s.add_argument('--src', required=True); s.add_argument('--quote', required=True)
    s.add_argument('--domain', required=True); s.add_argument('--kind', required=True); s.add_argument('--topic', required=True)
    s.add_argument('--status', default='documented'); s.add_argument('--related')
    s = sp.add_parser('dup'); s.add_argument('path')
    s = sp.add_parser('fid'); s.add_argument('q')
    s = sp.add_parser('adone'); s.add_argument('archive'); s.add_argument('member'); s.add_argument('--summary', required=True)
    s = sp.add_parser('batch'); s.add_argument('file')
    s = sp.add_parser('note'); s.add_argument('--text', required=True)
    sp.add_parser('render')
    a = ap.parse_args()
    {'inventory': cmd_inventory, 'next': cmd_next, 'show': cmd_show, 'open': cmd_open, 'item': cmd_item,
     'done': cmd_done, 'batch': cmd_batch, 'adone': cmd_adone, 'fid': cmd_fid, 'dup': cmd_dup, 'finding': cmd_finding, 'note': cmd_note, 'render': lambda a: render(get_state())}[a.c](a)


if __name__ == '__main__':
    main()
