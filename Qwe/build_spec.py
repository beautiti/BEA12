#!/usr/bin/env python3
"""build_spec.py - assembles SPEC_CONTRACT.md = spec_body.md + Appendix A (generated from
PATTERNS_150.tsv and classify150.py, one row per pattern) + Appendix B (file list)."""
import sys
import classify150 as C
import patterns_150_def as D

AST = {
    'EQUATION': 'Compare(Eq) / allclose·isclose·array_equal / Assign',
    'INEQUALITY': 'Compare(Lt·LtE·Gt·GtE), chained',
    'NONEQUALITY': 'Compare(NotEq) / len·size > 0',
    'MEMBERSHIP': 'Compare(In·NotIn) / a <= x <= b',
    'INCLUSION': '<= on sets / issubset / isin(...).all()',
    'SIGNATURE': 'FunctionDef·Lambda: arity = domain factors',
    'ASSIGNMENT_RULE': 'FunctionDef·Lambda: args ↦ return',
    'OBJECT': 'Tuple / constructor of same arity',
}
DATA = {
    'EQUATION': 'both sides equal at every point (tolerance only as declared in the rule)',
    'INEQUALITY': 'relation holds at every point',
    'NONEQUALITY': 'sides differ at every point / set non-empty',
    'MEMBERSHIP': 'every value lies in the set or interval',
    'INCLUSION': 'every element of the left set lies in the right set',
    'SIGNATURE': 'array dimensions = domain factors; values in the codomain',
    'ASSIGNMENT_RULE': 'same arguments → same value at every row',
    'OBJECT': '— (NO_INVARIANT; decided only by CERT)',
}
NEG = {'EQ': '≠', 'EQUIV': '≢ (≠)', 'IFF': 'XOR', 'LE': '>', 'GE': '<', 'LT': '≥', 'GT': '≤',
       'NE': '=', 'IN': '∉', 'NOTIN': '∈', 'SUBSET': '⊄', 'SUPSET': '⊅'}


def esc(s):
    return s.replace('|', '\\|')


def main(argv):
    if len(argv) != 4:
        sys.stderr.write('usage: build_spec.py spec_body.md PATTERNS_150.tsv OUTPUT.md\n'); return 2
    with open(argv[1], encoding='utf-8') as fh:
        body = fh.read()
    with open(argv[2], encoding='utf-8', newline='') as fh:
        lines = fh.read().split('\n')
    if lines[-1] != '':
        sys.stderr.write('TSV must end with a newline\n'); return 2
    rows = {f[0]: f for f in (l.split('\t') for l in lines[1:-1])}
    if sorted(rows) != ['P%03d' % k for k in range(1, 151)]:
        sys.stderr.write('TSV ids must be P001..P150\n'); return 2
    out = [body.rstrip('\n'), '',
           '| id | item | fragment (verbatim) | relation type | AST nodes | data check | negation | alpha class |',
           '|---|---|---|---|---|---|---|---|']
    for pid, item, frag, tpl in D.PATTERNS:
        rels = C.top_relations(tpl)
        k = C.kind(rels)
        main_rel = next((r for r in rels if r in NEG), None)
        neg = NEG[main_rel] if (main_rel and k not in ('SIGNATURE', 'ASSIGNMENT_RULE', 'OBJECT')) else '—'
        alpha = rows[pid][4] or pid
        out.append('| %s | %d | `%s` | %s | %s | %s | %s | %s |'
                   % (pid, item, esc(frag), k, AST[k], DATA[k], neg, alpha))
    out += ['', '## Appendix B — Draft files', '',
            '| file | role |', '|---|---|',
            '| `SOURCE_27.txt` | the 27 items, byte for byte as pasted |',
            '| `patterns_150_def.py` | the 150 definitions: verbatim fragment + structure template |',
            '| `gen150.py` | template → PCRE2 compiler; writes `PATTERNS_150.tsv` |',
            '| `PATTERNS_150.tsv` | the 150 patterns |',
            '| `classify150.py` | derives the relation type of each pattern |',
            '| `validate150.py` | pattern tests T0–T5, fail-loud |',
            '| `CROSS_MATRIX.tsv` | overlaps between patterns |',
            '| `spec_body.md` + `build_spec.py` | source and assembler of this document |',
            '| `LOCK.sha256` | SHA-256 of all of the above |', '']
    with open(argv[3], 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('\n'.join(out))
    print('wrote %s with %d pattern rows' % (argv[3], len(D.PATTERNS)))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
