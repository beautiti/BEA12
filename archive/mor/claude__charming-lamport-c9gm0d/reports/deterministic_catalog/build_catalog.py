#!/usr/bin/env python3
"""Catalog of deterministic functions / formulas / their component tokens,
taken ONLY from the truth_v2 files. No new computation on data.
Criterion (content, not label): an object is deterministic if it assigns to each
input exactly one output (function / closed formula / identity / recursion).
Populations are NEVER merged: every verdict stays on its own population row;
mixed populations (POP-ALL, GRP-*, POP-Z1966, 4557/4547 pooled transitions)
are written to a separate file and flagged."""
import csv, json, sys, os, collections
SRC = sys.argv[1]; OUT = sys.argv[2]
os.makedirs(OUT, exist_ok=True); os.makedirs(f'{OUT}/by_regime', exist_ok=True)

F = 'פונקציה דטרמיניסטית'
N = 'נוסחה דטרמיניסטית (משוואה/זהות)'
R = 'נוסחת נסיגה דטרמיניסטית (מעבר n→n+1)'
T = 'רכיב/אסימון של נוסחה דטרמיניסטית'
U = 'פונקציה דטרמיניסטית — קיימת לפי חוק, צורה מפורשת לא נקבעה בקבצים'
X = 'מוסכמה חלופית של אותה פונקציה — נפסלה/לא קנונית'
NEG = 'טענת אי-קיום של פונקציה דטרמיניסטית (מסומנת, לא מוחקת את הקיימות)'

# (cat_id, name, content_label, definition input→output, components, [meaning_row_ids])
CAT = [
 # --- time layer ---
 ('DT01','φ — היום בשבוע',F,'φ: t ↦ t mod 7 ∈ ℤ/7 (ראשון = 0, קנוני)','t (תאריך/מניית ימים), mod 7, ℤ/7',['MEA-5893cbea','MEA-80800876']),
 ('DT02','h — מרווח הימים',F,'h_n = t_{n+1} − t_n','t_n, t_{n+1}, חיסור',['MEA-a56df740','MEA-86db7901','MEA-0799a523']),
 ('DT03','Z1 / D2 — משוואת היום בשבוע',R,'φ_{n+1} ≡ φ_n + h_n (mod 7)','φ_n, φ_{n+1}, h_n, mod 7',['MEA-576a59fe','MEA-cc968b07','MEA-1a5a6d62']),
 ('DT04','Z2 — משוואת היום בשבוע (ניסוח מזהה)',R,'φ_{n+1} = (φ_n + h_{n+1}) mod 7','φ_n, h_{n+1}, mod 7',['MEA-54c6216b']),
 ('DT05','h mod 7 — שארית המרווח',N,'h ≡ φ_{n+1} − φ_n (mod 7)','h, φ_n, φ_{n+1}',['MEA-6a114e31']),
 ('DT06','פירוק h = r + 7w',N,'r_n = (φ_{n+1} − φ_n) mod 7 ; h = r + 7w','r_n, w_n, φ, 7',['MEA-280db702','MEA-7d45f7f5']),
 ('DT07','q — שבועות שלמים',F,'q = ⌊h/7⌋','h, ⌊·⌋, 7',['MEA-344defd0']),
 ('DT08','φ⁺ = φ + h⁺ − 7k',N,'φ⁺ = φ + h⁺ − 7k (k = מספר השבועות)','φ, h⁺, k',['MEA-717ecfa0']),
 ('DT09','σ — שיקוף מרווחי הימים',F,'σ(h) = 7 − h','h, 7',['MEA-38e32a14']),
 ('DT10','θ_cal — מפת לוח השנה',R,'d_{n+1} = θ_cal(d_n) (שלישי/שבת)','d_n, θ_cal',['MEA-ae8ad0cf','MEA-ca9787a0']),
 ('DT11','r — פונקטור הזמן (משטר כפונקציה של הזמן)',F,'r: t ↦ r(t) ∈ {S1..S11}','t, S1..S11',['MEA-0a92d880']),
 ('DT12','π — פונקציית מדרגות של המשטרים',F,'π: T → {S1 < … < S11}, מונוטונית','T, S1..S11, סדר',['MEA-2901d2dc','MEA-d254f832']),
 ('DT13','A1 — אירועי האיפוס כפונקציה של הזמן בלבד',F,'אירועי איפוס = פונקציה של t בלבד (A1a/A1b)','t, גבולות משטר, הפסקות h',['MEA-9f9850ad']),
 ('DT14','𝒯 — שכבת הזמן (וקטור רכיבים)',T,'(t_n, φ_n, h_n, hd_n, week, class, id_n) — כל רכיב נגזר מ-t','t_n, φ_n, h_n, hd_n, week, class, id_n',['MEA-229017e2','MEA-112895b2']),
 ('DT15','cls — מחלקת הזמן',F,'cls = (φ_n → φ_{n+1}), למשל Tue→Sat','φ_n, φ_{n+1}',['MEA-77f291bd']),
 ('DT16','g — מפת השבוע',F,'week map g','φ, שבוע',['MEA-139986f1']),
 # --- state layer ---
 ('DS01','z — קידוד המצב / M4',N,'z mod 7 = C − 1 ; ΔC ≡ Δz (mod 7)','z, C, Δ, mod 7',['MEA-439575cb','MEA-0d27d610']),
 ('DS02','Φ — המיזוג (וקטור הפערים)',F,'Φ: (x, C) ↦ m ∈ 36Δ_7 ⊂ ℤ^8','x (שישייה), C, m',['MEA-1e3175ab','MEA-6ecc62fa','MEA-8165f183']),
 ('DS03','Φ — ניסוח y',F,'Φ: (x, C) ↦ y = sort(x ∪ {C})','x, C, sort, ∪',['MEA-08367b37','MEA-4f5dbb7e','MEA-bbfca21e']),
 ('DS04','Ψ = (Φ, j) — הביג׳קציה / חוק S1',F,'Ψ: (x, C) ↦ (m, j), חח״ע ועל','Φ, j, m',['MEA-7dd89941','MEA-8a870152','MEA-8c476f16']),
 ('DS05','π — הטלה',F,'π(m, j) = m ; π∘Ψ = Φ','m, j',['MEA-cedd4f39']),
 ('DS06','τ — שחזור y מ-m',F,'τ: m ↦ y, y_k = 1 + Σ_{i<k} m_i','m, Σ',['MEA-c3a7a046']),
 ('DS07','j — מיקום C',F,'j = #{k : x_k < C}','x_k, C, #',['MEA-622a8fb3']),
 ('DS08','g — וקטור הפערים של x',F,'g: x ↦ g ∈ ℤ^7','x',['MEA-a9e440a7','MEA-d065d8ee']),
 ('DS09','s — וקטור ה-slack / Σs',N,'s_0 = x_1 − 1, …; Σs = N_A − 6','x, N_A, Σ',['MEA-9f99c57c','MEA-6b399903','MEA-d8f871a5']),
 ('DS10','μ — שיקוף הערכים',F,'μ_x(v) = N_A + 1 − v','v, N_A',['MEA-a7b388ab']),
 ('DS11','colex(μx x) — תיקון F1',N,'colex(μx x) = C − 1 − lex(x), C = |Δ|','colex, lex, μx, C=|Δ|',['MEA-7a4bea00','MEA-dc63cbec']),
 ('DS12','T_can — עוקב קנוני',F,'T_can(z) = (z + 1) mod |𝒟|','z, |𝒟|',['MEA-3dff76d6']),
 ('DS13','L1 — צעד',N,'v_n = m_{n+1} − m_n ∈ A_7 (Σv = 0)','m_n, m_{n+1}, A_7',['MEA-9acdc55a']),
 ('DS14','λ / rank — דרגה בסריג',F,'λ_k = x_k − k ; rank = Σ(x_k − k)','x_k, k, Σ',['MEA-d452a9ff','MEA-a4bdfceb','MEA-e784df0f']),
 ('DS15','ρ — סיבוב',F,'ρ: x ↦ x + 1 (mod 37)','x, mod 37',['MEA-3f137d16']),
 ('DS16','h* — וקטור Ehrhart',N,'h_k = Σ_i (−1)^i C(d+1, i) L(k − i)','d, L, C(·,·)',['MEA-f50b0bf5']),
 ('DS17','Δ / δ — אופרטור הפרש',F,'Δu = u_{n+1} − u_n (Δx, Δz, ΔC, Δg)','u_n, u_{n+1}',['MEA-37dfee0c','MEA-dc9e5742']),
 ('DS18','F4 — Gap_Sum_Identity',N,'Gap_Sum_Identity (ערך 36 מול 38 לפי מוסכמת המרווחים)','g/m, Σ',['MEA-54aafec5']),
 ('DS19','F1 — Total_Phase_Space',N,'Total_Phase_Space = |Δ|·7 = 16,273,488','|Δ|, 7',['MEA-1880022b','MEA-17919f27','MEA-31160cba']),
 ('DS20','D2 — צעד השריג e0−e6',F,'צעד e0 − e6 (wrapping)','e0, e6',['MEA-c6d1ced0']),
 # --- dynamics ---
 ('DD01','T1 — העתקת העוקב על z',F,'f = {z_i ↦ z_{i+1}}, משחזרת 327/327','z_i, z_{i+1}',['MEA-d35f7f86','MEA-16cfd0eb']),
 ('DD02','δ_A / λ_A — אוטומט',F,'δ_A: Q × Σ → Q ; q_{n+1} = δ_A(q_n, σ) ; λ_A פלט','Q, Σ, Γ=D, q, σ',['MEA-4cbb49f6','MEA-c38d701e','MEA-e5987612','MEA-22fcd516','MEA-0394e534','MEA-dc0edb0a','MEA-b04eb350']),
 ('DD03','Θ(b,x) — מכפלה משופעת',F,'Θ(b, x) = (θ(b), T_b(x)) על 𝓑 × 𝒟','b, x, θ, T_b',['MEA-528b076e']),
 ('DD04','T — אופרטור מעבר',R,'x_{n+1} = T(x_n, u_n)','x_n, u_n',['MEA-8c70e4ae']),
 ('DD05','τ_h — פעולת הזמן',F,'τ: (T, +) → End(S), h ↦ τ_h','T, S, h',['MEA-346bd3a3']),
 ('DD06','G1 — כלל המעבר על m',R,'m_{n+1} = g(m_n, c_n, cls_{n+1}, 𝒞_{n+1})','m_n, c_n, cls, 𝒞',['MEA-974301c6']),
 ('DD07','D1 / Γ ≡ Θ — פונקציית המעבר',U,'s_{n+1} = Γ(H_n, t_{n+1}) ∈ Ω','H_n, t_{n+1}, s, Ω',['MEA-465c8e58','MEA-7c387d8c','MEA-78a8c05e','MEA-5a587dfa','MEA-ecd3c37b']),
 ('DD08','T4 — "אין F עם x_{n+1}=F(x_n)"',NEG,'טענה: לא קיימת F: 𝒳 → 𝒳 על x בלבד','F, x_n',['MEA-148c938c']),
 # --- alternative conventions of φ ---
 ('DX01','φ = (t − 5) mod 7 (E5)',X,'φ = (t − 5) mod 7','t, 5, mod 7',['MEA-fe3e99d0','MEA-579ee612']),
 ('DX02','φ = d mod 7, שלישי = 0',X,'φ = d mod 7','d, mod 7',['MEA-f71fe69b']),
 ('DX03','φ לפי הגדרה 2.1, שני = 0',X,'φ, שני = 0','t, mod 7',['MEA-54cdb47d']),
 ('DX04','φ = ימים מ-2011-03-01 mod 7',X,'φ = (t − 2011-03-01) mod 7','t, mod 7',['MEA-fd4ea220']),
]

def pop_kind(p):
    if p.startswith('POP-S') : return 'משטר יחיד', p[4:]
    if p == 'OTHER:1748-מעברים-ב-S11': return 'משטר יחיד', 'S11'
    if p == 'SPACE': return 'אובייקט מתמטי (לא רשומות)', '-'
    if p in ('POP-ALL','OTHER:4557-מעברים','OTHER:4547-מעברים-בתוך-משטרים','POP-Z1966','GRP-S9-S7-S2'):
        return 'מעורבב — כמה משטרים יחד (לא בשימוש)', '-'
    if p == 'OTHER:R1..R9': return 'חלוקה אחרת R1..R9 (לא S1..S11)', '-'
    if p == 'UNSCOPED': return 'ללא אוכלוסייה (הגדרה)', '-'
    return 'לא ממופה למשטר בקבצים', '-'

MP = collections.defaultdict(list)
for r in csv.DictReader(open(f'{SRC}/MEANING_POPULATION_PAIRS.tsv'), delimiter='\t'):
    MP[r['meaning_row_id']].append(r)
INV = {}
for r in csv.DictReader(open(f'{SRC}/INVENTORY.tsv'), delimiter='\t'):
    INV.setdefault(r['id'], r)
TR = json.load(open(f'{SRC}/TRUTH.json'))
V = collections.defaultdict(list)
for sect in ('entries','not_included','separate_report_entries'):
    for e in TR[sect]:
        V[e['id'].split('/')[0]].append((sect, e))

main, verd, mixed = [], [], []
for cid, name, lab, dfn, comp, ids in CAT:
    strings, clabels, pops, quotes, missing = [], [], [], [], []
    for i in ids:
        rs = MP.get(i)
        if not rs: missing.append(i); continue
        strings.append(f"{rs[0]['string']}: {rs[0]['meaning_name']}")
        clabels.append(rs[0]['label'])
        for r in rs:
            if r['population'] not in pops: pops.append(r['population'])
        q = INV.get(i, {}).get('verbatim_quote', '')
        if q: quotes.append(f'[{i}] {q[:300]}')
        for sect, e in V.get(i, []):
            k, reg = pop_kind(e['population'])
            row = dict(cat_id=cid, name=name, meaning_row_id=i, test_id=e['id'],
                       population=e['population'], regime=reg, population_kind=k,
                       population_n=e.get('population_n',''), verdict=e.get('verdict',''),
                       hold=e.get('hold',''), n=e.get('n',''), result=str(e.get('result',''))[:300],
                       truth_section=sect)
            (mixed if k.startswith('מעורבב') else verd).append(row)
    main.append(dict(cat_id=cid, name=name, content_label=lab, definition=dfn, components=comp,
                     corpus_label_given=' | '.join(sorted(set(clabels))),
                     aliases_in_corpus=' ‖ '.join(strings), meaning_row_ids=' '.join(ids),
                     declared_populations=' ; '.join(f'{p} [{pop_kind(p)[0]}]' for p in pops),
                     verified_rows_single_regime=sum(1 for v in verd if v['cat_id']==cid),
                     verbatim_quotes=' ‖ '.join(quotes), missing_ids=' '.join(missing)))

def w(path, rows):
    with open(path, 'w', newline='') as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter='\t'); wr.writeheader(); wr.writerows(rows)
w(f'{OUT}/DETERMINISTIC_CATALOG.tsv', main)
w(f'{OUT}/VERDICTS_PER_POPULATION.tsv', verd)
w(f'{OUT}/EXCLUDED_MIXED_POPULATIONS.tsv', mixed)
byr = collections.defaultdict(list)
for v in verd: byr[v['regime'] if v['regime']!='-' else v['population']].append(v)
for k, rows in byr.items(): w(f'{OUT}/by_regime/{k}.tsv', rows)
print(len(main), 'objects;', len(verd), 'single-population verdicts;', len(mixed), 'mixed (excluded)')
print({k: len(v) for k, v in sorted(byr.items())})
print('missing ids:', [m['missing_ids'] for m in main if m['missing_ids']])
