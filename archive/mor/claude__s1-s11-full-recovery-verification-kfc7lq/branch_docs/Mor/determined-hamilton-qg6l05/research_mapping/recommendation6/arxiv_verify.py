#!/usr/bin/env python3
"""Queries the arXiv API by exact title and matches the first author; writes arxiv_verify.json.
Verifies existence, title, authors, year and journal_ref (when arXiv has it). Does NOT verify quotes."""
import json, os, re, time, urllib.parse, urllib.request
Q = [("Confidence sets for persistence diagrams", "Fasy", 2014), ("What are higher-order networks", "Bick", 2023),
     ("Networks beyond pairwise interactions: structure and dynamics", "Battiston", 2020),
     ("Simplicial closure and higher-order link prediction", "Benson", 2018),
     ("Ripser: efficient computation of Vietoris-Rips persistence barcodes", "Bauer", 2021),
     ("The structure and stability of persistence modules", "Chazal", 2016),
     ("Decomposition of pointwise finite-dimensional persistence modules", "Crawley-Boevey", 2015),
     ("Edge collapse and persistence of flag complexes", "Boissonnat", 2020),
     ("Conley-Morse-Forman theory for generalized combinatorial multivector fields on finite topological spaces", "Lipiński", 2023),
     ("Hodge Laplacians on graphs", "Lim", 2020)]
out = []
for t, a, y in Q:
    url = "http://export.arxiv.org/api/query?" + urllib.parse.urlencode({"search_query": f'ti:"{t}"', "max_results": 3})
    x = urllib.request.urlopen(url, timeout=30).read().decode(); hit = None
    for e in re.findall(r"<entry>(.*?)</entry>", x, re.S):
        auths = re.findall(r"<name>(.*?)</name>", e)
        if any(a.split("-")[0].lower()[:5] in au.lower() for au in auths):
            jr = re.search(r"<arxiv:journal_ref[^>]*>(.*?)</arxiv:journal_ref>", e, re.S)
            hit = dict(title=re.sub(r"\s+", " ", re.search(r"<title>(.*?)</title>", e, re.S).group(1)).strip(), authors=auths[:6],
                       arxiv=re.search(r"<id>(.*?)</id>", e).group(1), first_posted=re.search(r"<published>(\d{4})", e).group(1),
                       journal_ref=jr.group(1).strip() if jr else None); break
    out.append(dict(query=t, expected_author=a, cited_year=y, found=hit)); time.sleep(3)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "arxiv_verify.json"), "w"), ensure_ascii=False, indent=1)
