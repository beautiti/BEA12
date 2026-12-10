#!/usr/bin/env python3
"""Scan every line of every text file in the inventory (and text members of zip/tar archives).
Read-only: nothing is executed. Outputs term counts (English identifiers split, Hebrew words) with file counts.
Usage: python3 -I mapping/tools/vocab_scan.py <out_dir>"""
import sys, os, json, re, zipfile, tarfile, io, collections
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
inv = json.load(open('mapping/inventory.json'))
TEXT = {'.json', '.py', '.txt', '.md', '.csv', '.sh', '(none)', '.sha256'}
en = collections.Counter(); en_f = collections.defaultdict(set)
he = collections.Counter(); he_f = collections.defaultdict(set)
lines_total = 0; files_scanned = []
EN = re.compile(r"[A-Za-z][A-Za-z0-9]*")
HE = re.compile(r"[א-ת][א-ת׳״\"'״׳־-]*")
def split_ident(w):
    for part in re.split(r'_+', w):
        for p in re.findall(r'[A-Z]+(?![a-z])|[A-Z]?[a-z]+|[A-Z]+|\d+', part):
            if not p.isdigit() and len(p) > 1: yield p.lower()
def scan_text(name, txt):
    global lines_total
    for line in txt.split('\n'):
        lines_total += 1
        for w in EN.findall(line):
            for p in split_ident(w): en[p] += 1; en_f[p].add(name)
        for w in HE.findall(line):
            w = w.strip('"\'״׳־-')
            if len(w) > 1: he[w] += 1; he_f[w].add(name)
    files_scanned.append(name)
def decode(b):
    for enc in ('utf-8', 'utf-8-sig', 'cp1255', 'latin-1'):
        try: return b.decode(enc)
        except UnicodeDecodeError: pass
for r in inv:
    p = r['path']
    if r['type'] in TEXT: scan_text(p, decode(open(p, 'rb').read()))
    elif r['type'] == '.zip':
        with zipfile.ZipFile(p) as z:
            for m in z.infolist():
                if m.is_dir(): continue
                ext = os.path.splitext(m.filename)[1].lower() or '(none)'
                if ext in TEXT: scan_text(p + '!' + m.filename, decode(z.read(m)))
    elif r['type'] == '.gz':
        with tarfile.open(p) as t:
            for m in t.getmembers():
                if not m.isfile(): continue
                ext = os.path.splitext(m.name)[1].lower() or '(none)'
                if ext in TEXT: scan_text(p + '!' + m.name, decode(t.extractfile(m).read()))
def dump(c, f, fn):
    with open(os.path.join(OUT, fn), 'w') as o:
        for w, k in c.most_common(): o.write(f"{w}\t{k}\t{len(f[w])}\n")
dump(en, en_f, 'terms_en.tsv'); dump(he, he_f, 'terms_he.tsv')
json.dump(dict(files_scanned=len(files_scanned), lines_scanned=lines_total, en_terms=len(en), he_terms=len(he)),
          open(os.path.join(OUT, 'scan_summary.json'), 'w'), ensure_ascii=False, indent=1)
open(os.path.join(OUT, 'files_scanned.txt'), 'w').write('\n'.join(files_scanned) + '\n')
print(len(files_scanned), lines_total, len(en), len(he))
