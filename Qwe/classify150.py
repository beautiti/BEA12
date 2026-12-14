#!/usr/bin/env python3
"""classify150.py - derives, for each of the 150 templates, its top-level mathematical
relations (outside every bracket/sub/superscript). Pure function of patterns_150_def.py."""
import sys
import patterns_150_def as D

REL = {'=': 'EQ', 'EQUIV': 'EQUIV', 'IFF': 'IFF', 'CONG': 'CONG', 'LE': 'LE', 'GE': 'GE',
       '<': 'LT', '>': 'GT', 'NE': 'NE', 'IN': 'IN', 'NOTIN': 'NOTIN', 'SUBSET': 'SUBSET',
       'SUPSET': 'SUPSET', 'MAPSTO': 'MAPSTO', 'TO': 'TO', ':': 'COLON'}
OPEN = {'(', '?(', '{', 'LSQ', '_[', '^[', 'CL[', 'CASES['}
CLOSE = {')', '?)', '}', 'RSQ', ']'}


def top_relations(tpl):
    """relations at nesting level 0. The two branches of CASES[ .. ;; .. ] are level 0
    (each branch is an equation of the system). A template that begins with a closing
    brace is the continuation of a set expression and starts at level 1."""
    toks = tpl.split()
    stack = ['CONT'] if toks and toks[0] in CLOSE else []
    rels = []
    for t in toks:
        if t in OPEN:
            stack.append(t)
        elif t in CLOSE:
            if not stack:
                raise ValueError('unbalanced template: ' + tpl)
            stack.pop()
        elif t in REL and all(x == 'CASES[' for x in stack):
            rels.append(REL[t])
    if stack:
        raise ValueError('unbalanced template: ' + tpl)
    return rels


def kind(rels):
    s = set(rels)
    if 'COLON' in s and 'TO' in s:
        return 'SIGNATURE'
    if 'MAPSTO' in s:
        return 'ASSIGNMENT_RULE'
    for k in ('IFF', 'EQUIV', 'EQ', 'CONG'):
        if k in s:
            return 'EQUATION'
    if s & {'LE', 'GE', 'LT', 'GT'}:
        return 'INEQUALITY'
    if 'NE' in s:
        return 'NONEQUALITY'
    if s & {'IN', 'NOTIN'}:
        return 'MEMBERSHIP'
    if s & {'SUBSET', 'SUPSET'}:
        return 'INCLUSION'
    return 'OBJECT'


if __name__ == '__main__':
    out = sys.stdout
    out.write('id\titem\tkind\ttop_relations\n')
    for pid, item, frag, tpl in D.PATTERNS:
        r = top_relations(tpl)
        out.write('%s\t%d\t%s\t%s\n' % (pid, item, kind(r), ' '.join(r) or '-'))
