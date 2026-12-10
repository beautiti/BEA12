#!/usr/bin/env python3
"""Token collisions in 06: one source token (family) used with more than one meaning.
Each meaning is identified by an explicit regex (listed below, visible); evidence = the 06 line numbers it matches.
A line counts for a meaning only by its regex; nothing is assigned by judgement. The context column quotes the match.
Laws/regimes S1–S5: law meaning = lines inside §0 (33–66), §1.1 (69–105) and §7 (578–590) table rows, or '{S1–S5}';
regime meaning = every other S<n> occurrence (the source's own rule, §1.1 line 95 / §1.1א line 103).
usage: collisions.py <06_LAWS_DEFINITIONS_S.md>"""
import re, sys, csv
L = open(sys.argv[1], encoding='utf-8').read().split('\n')
B = r'(?<![A-Za-z0-9_])'; E = r'(?![A-Za-z0-9_])'
FAM = [  # family, meaning, regex, line filter (None = all lines). Line 192 (list of chk-* code test names) is its own meaning.
 ('chk-*', 'code test names chk-S1–S2, chk-E2..E7, chk-P1–P2, chk-[I0]..[I5], chk-V0–V2, chk-F1–F3, chk-Q-A/B/C, chk-H0–H4, chk-C1 …', r'chk-', None),
 ('B', 'evidence grade [A]/[B]/[C] (§16.1 legend)', r'\*\*\[B\]\*\*|\| B( \+ A)? \|', None),
 ('S1–S5', 'conservation law (≡SH1–SH5)', B + r'S[1-5]' + E, lambda i: 33 <= i <= 105 or 578 <= i <= 590),
 ('S1–S5', 'regime (S1..S11)', B + r'S[1-5]' + E, lambda i: not (33 <= i <= 105 or 578 <= i <= 590)),
 ('T', 'time layer (≡𝒯)', r'T \(שכבה\)|𝓢 = \( T|\bT\b(?= ?,)', None),
 ('T', 'x₅ (chain component)', r'Q, W, E, R, T, Y|\bH_T\b', None),
 ('T', 'T1–T9 (robot findings)', B + r'T[1-9]' + E, None),
 ('Γ', 'transition function (≡Θ)', r'Γ(?![\^{]|\^)', None),
 ('Γ', 'Γ^{out} automaton output alphabet', r'Γ\^\{?\\?(text\{)?out', None),
 ('Γ', 'Γ^{pairs} transition pairs', r'Γ\^\{?\\?(text\{)?pairs', None),
 ('Θ', 'transition function (≡Γ)', r'Θ', None),
 ('D1', 'dynamics law (≡DN1)', B + r'D1' + E, None),
 ('D1', 'decision D-1..D-5 (04_DECISIONS)', B + r'D-[1-5]' + E, None),
 ('D1', 'D_j cell / D₇ dihedral', r'\bD_j\b|D₇|D₃₇', None),
 ('E1–E23', 'errata row (§14)', B + r'E([1-9]|1[0-9]|2[0-3])' + E, lambda i: 990 <= i <= 1030),
 ('E1–E23', 'other E<n> (outside §14 table, e.g. FCA extents §13.4)', B + r'E([1-9]|1[0-9]|2[0-3])' + E, lambda i: not 990 <= i <= 1030),
 ('P1–P15', 'open decision (§15)', B + r'P([1-9]|1[0-5])' + E, None),
 ('P1–P15', 'P₁₂₈ polytope / P042,P072 / P_j', r'P₁₂₈|\bP0[0-9]{2}\b|\bP_j\b', None),
 ('L1–L4', 'lemma L1–L4', B + r'L[1-4]' + E, None),
 ('L1–L4', 'L_{r,k} / L_max / L(·)', r'L_\{|L_max|\bL\(', None),
 ('N#', 'N1/N2 (AUDIT)', B + r'N[12]' + E, None),
 ('N#', 'N05..N23 (negative results)', B + r'N[0-9]{2}' + E, None),
 ('N#', 'N_A', r'N_A', None),
 ('I1–I5', 'robot00 items I0–I5', B + r'I[0-5]' + E, None),
 ('I1–I5', 'I_{j_n} (selection)', r'I_\{', None),
 ('V', 'V-check / V<n> ids', B + r'V0?[0-9]{1,3}' + E, None),
 ('V', 'V₀', r'V₀', None),
 ('C', 'C (record component)', B + r'C_n|C_\{n|\bC ≤|≤ C\b', None),
 ('C', 'C1 / C003 (Tomi2 ids)', B + r'C1b?|C1c|C003' + E, None),
 ('Q', 'Q (=x₁)', r'Q, W, E', None),
 ('Q', 'Q5/Q6/Q9', B + r'Q[0-9]' + E, None),
 ('F1–F7', 'facet families (≡Fac1–Fac7)', B + r'F[1-7]' + E, None),
 ('W2', 'W2 script', B + r'W2' + E, None),
 ('W2', 'W (=x₂)', r'Q, W, E|\bH_W\b', None),
 ('Y1–Y2', 'stability law (≡YC1–YC2)', B + r'Y[12]' + E, None),
 ('Y1–Y2', 'Y (=x₆) / y encoding', r'R, T, Y|\by_n\b|\by\b', None),
 ('Z1–Z4', 'time law (≡ZT1–ZT4)', B + r'Z[1-4]' + E, None),
 ('Z1–Z4', 'Z01..Z19 ids / z encoding', B + r'Z[0-9]{2}' + E + r'|\bz\b', None),
 ('R1–R3', 'base classes of S11 (≡Bas1–Bas3, §1.1)', r'R1–R3|r1–r3', None),
 ('R1–R3', 'other R<n> (e.g. identity.py partition)', B + r'R[1-9]' + E, lambda i: i != 86),
 ('B', 'hd_n version (B)', r'\(B\)|גרסה B|hd_n \(B', None),
 ('B', 'B<n> ids / [B: V…] inline grade', B + r'B[0-9]+' + E + r'|\[B:', None),
 ('A1', 'reset law (≡AP1) incl. A1a/A1b', B + r'A1[ab]?' + E, None),
 ('A1', 'A7 script / A₆, A₇ lattices', B + r'A7' + E + r'|A₆|A₇', None),
 ('J', 'J2/J3 ids', B + r'J[23]' + E, None),
 ('J', 'J(37,6) Johnson graph', r'J\(37', None),
 ('H', 'H_n memory', r'H_n', None),
 ('H', 'H_{r,k} holes (≡Hol)', r'H_\{r', None),
]
rows = []
for fam, mean, rx, flt in FAM:
    hits = [(i, m.group(0), L[i - 1]) for i in range(1, len(L) + 1) if (fam == 'chk-*' or i != 192) and (flt is None or flt(i)) for m in [re.search(rx, L[i - 1])] if m]
    ctx = ''
    if hits:
        i, g, s = hits[0]; k = s.find(g); ctx = s[max(0, k - 30):k + len(g) + 30].strip()
    rows.append([fam, mean, rx, len(hits), ' '.join(str(h[0]) for h in hits[:15]) + (' …' if len(hits) > 15 else ''), ctx])
with open('collisions.tsv', 'w', encoding='utf-8') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n'); w.writerow(['family', 'meaning', 'regex', 'lines_matched', 'line_numbers', 'first_context']); w.writerows(rows)
fams = {}
for r in rows: fams.setdefault(r[0], []).append(r[3])
print('families with >=2 meanings present:', [f for f, c in fams.items() if sum(1 for x in c if x) >= 2])
print('families where a listed meaning has 0 lines:', [(r[0], r[1]) for r in rows if r[3] == 0])
