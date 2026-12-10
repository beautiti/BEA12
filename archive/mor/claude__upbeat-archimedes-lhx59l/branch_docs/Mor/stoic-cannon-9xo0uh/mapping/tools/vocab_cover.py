#!/usr/bin/env python3
"""Coverage of the vocabulary over the corpus (every line of every text file and archive member). Read-only.
Usage: python3 -I mapping/tools/vocab_cover.py <vocab_dir>"""
import sys, os, re, json, zipfile, tarfile, importlib.util
D = sys.argv[1]
spec = importlib.util.spec_from_file_location("vocab", os.path.join(D, "vocab.py")); vm = importlib.util.module_from_spec(spec); spec.loader.exec_module(vm)
inv = json.load(open('mapping/inventory.json')); TEXT = {'.json','.py','.txt','.md','.csv','.sh','(none)','.sha256'}
def dec(b):
    for e in ('utf-8','cp1255','latin-1'):
        try: return b.decode(e)
        except UnicodeDecodeError: pass
docs = {}
for r in inv:
    p = r['path']
    if r['type'] in TEXT: docs[p] = dec(open(p,'rb').read()).lower()
    elif r['type'] == '.zip':
        with zipfile.ZipFile(p) as z:
            for m in z.infolist():
                if not m.is_dir() and (os.path.splitext(m.filename)[1].lower() or '(none)') in TEXT: docs[p+'!'+m.filename] = dec(z.read(m)).lower()
    elif r['type'] == '.gz':
        with tarfile.open(p) as t:
            for m in t.getmembers():
                if m.isfile() and (os.path.splitext(m.name)[1].lower() or '(none)') in TEXT: docs[p+'!'+m.name] = dec(t.extractfile(m).read()).lower()
def pat(a):
    a = a.lower()
    if re.search('[a-z]', a): return re.compile(r'(?<![a-z])' + re.escape(a))
    return re.compile(re.escape(a))
res = {}; zero = []
for sec, terms in vm.V.items():
    for he, al in terms:
        files = set()
        for a in al:
            P = pat(a); files |= {d for d, t in docs.items() if P.search(t)}
        res[f"{sec} | {he}"] = len(files)
        if not files: zero.append(f"{sec} | {he}")
EXTRA = [('9 תרגום ערכים מחושבים', [(a,al) for a,_,al in vm.TRANSLATE]), ('10 רשומת תהליך (ליומן)', [(w,[w]) for w in vm.PROCESS])]
for sec, terms in EXTRA:
    for he, al in terms:
        files = set()
        for a in al:
            P = pat(a); files |= {d for d, t in docs.items() if P.search(t)}
        res[f"{sec} | {he}"] = len(files)
        if not files: zero.append(f"{sec} | {he}")
aliases = [a.lower() for _,_,al in vm.TRANSLATE for a in al] + [w for w in vm.PROCESS] + [a.lower() for terms in vm.V.values() for _, al in terms for a in al if re.search('[a-z]', a)]
unc = []
for line in open(os.path.join(D, 'cand_en.tsv')):
    w, c, f = line.rstrip('\n').split('\t')
    if not any(w.startswith(a.split()[0]) or a.split()[0].startswith(w) for a in aliases): unc.append((w, int(c), int(f)))
json.dump(dict(documents=len(docs), term_file_counts=res, terms_with_zero_files=zero), open(os.path.join(D,'coverage.json'),'w'), ensure_ascii=False, indent=1)
open(os.path.join(D,'uncovered_en.tsv'),'w').write(''.join(f"{w}\t{c}\t{f}\n" for w,c,f in unc))
print("documents", len(docs), "terms", len(res), "zero", len(zero), "uncovered candidates", len(unc))
for z in zero: print("ZERO", z)
