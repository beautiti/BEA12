#!/usr/bin/env python3
"""00: verify that every input file in short2/inputs is bit-for-bit identical
to the git blob in the commit it was taken from.  The expected git blob ids are
hard-coded below (copied from `git ls-tree -r --long <commit>`), so this check
does not need git or network: it recomputes sha1("blob <len>\\0" + bytes).
Output: outputs/00_inputs_manifest.json"""
import hashlib, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
EXPECTED = {  # path -> (commit, git blob id, size)
 "analysis_scripts/raw/jspreadsheet.xlsx": ("e7abe80d723f1d1858ef8b56f302cec069bc0141", "cd3e22b4e72c5bf6d070eea1030786a122d5293d", 236785),
}
D = "27199f9e687fade2296aeb8b89798e6152652357"
for line in """077a532bcdfe5a9898ee4a9e82ec2709a6cf1e0c 447180 DUPLICATES.md
03f64ac7ffd1cd948a68f8e20bb562871ded5aa6 12583 METHOD.md
0d3314fe6a8044bffeeabb91b310adc458f612c4 101471 aliases.tsv
6536b4fe5ccc2d22d4ca5ec74ac40f215985d789 3151992 labels_meanings.tsv
a1cd3fa576736df7f255f6bf98e80b209cb1d56c 5683 raw/alias_groups.tsv
f778fb3ab1a071b319eda5549c9937f061f7be55 553814 raw/alias_pairs.tsv
5d3410820f9f6fad93f529c1d3ff779774a095f6 3333804 raw/auto_meanings.tsv
d75c2880e51e6bb8fbe5955b746beef22d9073fa 327071 raw/auto_multiplicity.tsv
55caa454544630a7fb281065caa5c0dfd783872b 10126403 raw/auto_quotes.tsv
695d726fd19c2f98af79339651c3dbf067815105 3070244 raw/blob_index.tsv.gz
c986f638bf3e0ede0b1f30818566ffea914c924e 339655 raw/curated_meanings.tsv
ecaf0a3b0fd4b7eb4b828c2c995a90cdeb3b42f7 2214908 raw/curated_quotes.tsv
4d0a5fd4144458a0c61e89e404933c5d2d888f54 63250 raw/dump1.txt
5f9f06e6070f6fd9d87ec0c857d363d63b140104 74394 raw/dump2.txt
6353935be0df7b9064931c1c1652a8a139814800 1908377 raw/strings_scanned.tsv
2873faef56eacbd55c61e3ff81403d1870d6e86b 4988262 raw/strong_defs.tsv.gz
086e72bb97e514cce68faefd7c80cbdfbf6ca1c2 3194653 raw/weak_usage.tsv
7e22cb1221504370f73014de514d3ec41c8f913d 5826 scripts/01_build_corpus.py
9e29f9ee82271e328918a092c2500d4cf894477d 12562 scripts/02_extract.py
5d780cddaf56199f4610a2893cbe726e5b7d6d2e 9346 scripts/03_group.py
f4a4dd7af451dd84132762d25561bcc8286622c8 6236 scripts/04_curated.py
6e38e8e602dab27bb1a20bbca1a0bb472dcd005c 4320 scripts/05_aliases.py
f80017f9de64b51665cb818cda708ccb5dca1878 18955 scripts/06_report.py
be4f36b3b889145952a064f8c9f2fa9e64077400 376 scripts/ctx.sh
71611b19c612c52e38130833e7bde44e8df0ffe3 224 scripts/dump.sh
707d8c07c0ae4614f427806ea1b5824a78e1b432 823 scripts/show.py
68112d83bcdc07d278cc0dbe536759fdc7c7921f 52181 scripts/spec.py
7c60cfc7eb3dc4b61b8d7c55eb5ba7bab9d6cbed 853802 tokens_meanings.tsv
a3da1932030bd885eb3ba4fc874fbcec01eae3a4 1305 totals.json""".splitlines():
    b, s, p = line.split(" ", 2)
    EXPECTED["mapping/duplicates/" + p] = (D, b, int(s))

def blob_id(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()

def main():
    inp = os.path.join(ROOT, "inputs"); res = []; ok = True
    found = sorted(os.path.relpath(os.path.join(dp, f), inp) for dp, _, fs in os.walk(inp) for f in fs)
    for p, (commit, bid, size) in sorted(EXPECTED.items()):
        fp = os.path.join(inp, p)
        if not os.path.exists(fp):
            res.append(dict(path=p, status="MISSING")); ok = False; continue
        data = open(fp, "rb").read(); got = blob_id(data)
        st = "IDENTICAL" if (got == bid and len(data) == size) else "DIFFERENT"
        ok &= st == "IDENTICAL"
        res.append(dict(path=p, commit=commit, expected_blob=bid, got_blob=got, size=len(data),
                        sha256=hashlib.sha256(data).hexdigest(), status=st))
    extra = sorted(set(found) - set(EXPECTED))
    out = dict(n_expected=len(EXPECTED), n_mapping_duplicates=sum(p.startswith("mapping/duplicates/") for p in EXPECTED),
               n_identical=sum(r["status"] == "IDENTICAL" for r in res), extra_files=extra, all_identical=ok and not extra, files=res)
    os.makedirs(os.path.join(ROOT, "outputs"), exist_ok=True)
    json.dump(out, open(os.path.join(ROOT, "outputs", "00_inputs_manifest.json"), "w"), ensure_ascii=False, indent=1)
    print("inputs: %d/%d identical; mapping/duplicates files = %d; extra = %s" % (out["n_identical"], len(EXPECTED), out["n_mapping_duplicates"], extra))
    sys.exit(0 if out["all_identical"] else 1)

if __name__ == "__main__":
    main()
