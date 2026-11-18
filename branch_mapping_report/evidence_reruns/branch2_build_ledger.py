# Branch-2 check ledger: one row per individual check, parsed from the actual outputs.
import re, json, csv, os
S = os.path.dirname(os.path.abspath(__file__))
B = f'{S}/b2/analysis_scripts'
LG = f'{S}/rr/A/logs'
R = []  # (source, id, text, result, scope, cat)

CAT = {
 'V-SPACE': ('✅', 'עובדה על המרחב Δ/D, במנייה מלאה או משפט. תקף, אבל אינו ממצא על הנתונים'),
 'V-DATA':  ('✅', 'עובדה על הנתונים שאינה נובעת מההגדרות. תקף'),
 'DESC':    ('✅', 'תיאור (ספירה, מינימום, ממוצע). תקף כתיאור, בלי הכרעה'),
 'ARITH':   ('✅', 'חשבון. תקף וטריוויאלי'),
 'IMPL':    ('➖', 'התאמה בין מימושים או זהות קבצים. בקרת עקביות, לא ממצא'),
 'CATCH':   ('✅', 'הפרכה נכונה של טענה שהוגשה (✗ שנמצא בצדק)'),
 'TAUT':    ('🟥', 'טאוטולוגיה: נובע מהגדרת המרחב, מהמיון או מהשייכות ל־D. מוצג כממצא'),
 'SORT':    ('🟥', 'מתאם, PCA או דעיכה על Q..y ממוינים: מודד את אילוץ המיון (K5)'),
 'ENC':     ('🟥', 'מדד על z או rank, תלוי קידוד. מתאמי z ו־dz הם פונקציות של r₁ ו־r₂ (B11)'),
 'REV':     ('⛔', 'רץ על table7 בסדר זמן הפוך (K4)'),
 'STAT':    ('⛔', 'הכרעה במבחן הסתברותי: p, χ², ‏F, ‏KS, ‏LR, ‏BIC, ‏Poisson, ‏Ljung–Box, ייחוס אחיד (K1, K2)'),
 'SAMPLE':  ('⛔', 'דגימה במקום מנייה מלאה (K1)'),
 'POOL':    ('⛔', 'חושב על 4,558 שורות כסדרה אחת, על פני משטרים שונים'),
 'HARD':    ('⛔', 'ערך מוקלד או צפי קבוע, לא חישוב'),
 'BUG':     ('⛔', 'הבדיקה ריקה מתוכן או שגויה בקוד'),
 'FALSE':   ('⛔', 'הטענה שקרית: נבדקה ונמצאה לא נכונה, או שהיא מופרכת על S11'),
}
def add(src, cid, text, res, scope, cat):
    assert cat in CAT, cat
    R.append((src, cid, re.sub(r'\s+', ' ', text).strip()[:170], str(res)[:40], scope, cat))

def pf_lines(path):
    for l in open(path, encoding='utf-8'):
        m = re.match(r'\[(PASS|FAIL)\]\s*(\S+)\s*\|\s*(.*)', l.strip())
        if m: yield m.group(2), m.group(3), m.group(1)

# ---------- 1. math_structure (88) ----------
for sec, t, res in pf_lines(f'{LG}/math_structure.txt'):
    if sec == '0-ENUM': c = 'V-SPACE'
    elif sec == '1-COUNT': c = 'ARITH'
    elif re.match(r'P[123]:|data subset of D', t): c = 'V-DATA'
    else: c = 'TAUT'
    add('math_structure.py', sec, t, res, 'D' if sec != '2-DATA' else 'W328', c)

# ---------- 2. math_axioms (74) ----------
for sec, t, res in pf_lines(f'{LG}/math_axioms.txt'):
    c = 'TAUT'
    if sec == 'G-SHAPE': c = 'V-SPACE'
    elif 'distinctness between points' in t: c = 'V-DATA'
    elif re.search(r'local => global|nesting identity|no dead ends|mu\(mu\(A\)\)|exactly 7 vertices|logical break|combinatorial number system', t): c = 'V-SPACE'
    elif 'degrees of freedom' in t: c = 'DESC'
    elif re.search(r'data breaks S7|ABC breaks every|break point is absent', t): c = 'V-DATA'
    add('math_axioms.py', sec, t, res, 'D' if c == 'V-SPACE' else 'W328', c)

# ---------- 3. structure_log (84) ----------
for sec, t, res in pf_lines(f'{LG}/structure_log.txt'):
    if sec == '1-STRUCTURE':
        if re.search(r'identical|agreed|Excel|integer fields', t): c = 'IMPL'
        elif re.search(r'\|Delta\||\|D\|', t): c = 'V-SPACE'
        elif re.search(r'lies in D|points distinct|six-sets distinct', t): c = 'V-DATA'
        elif 'exactly 6 distinct' in t: c = 'TAUT'
        else: c = 'DESC'
    elif sec == '2-CONSTRAINTS':
        if re.match(r'P[123]:', t): c = 'V-DATA'
        elif re.match(r'bits removed|log2\(6!\)', t): c = 'ARITH'
        else: c = 'TAUT'
    else:
        if t.startswith('A3'): c = 'SORT'
        elif t.startswith('A4'): c = 'DESC'
        elif t.startswith('E1') or t.startswith('E3') or t.startswith('E5'): c = 'V-DATA'
        else: c = 'FALSE'   # E2, E4, E7: hold on W328, violated on S11 (T05)
    add('structure_log.py', sec, t + (' [מופר ב־S11: T05]' if c == 'FALSE' else ''), res, 'W328', c)

# ---------- 4. recheck_table (45) ----------
for l in open(f'{LG}/recheck_table.txt', encoding='utf-8'):
    m = re.match(r'\[(PASS|FAIL)\]\s*(\S+)\s+(.*)', l.strip())
    if m: add('recheck_table.py', m.group(2), 'חישוב חוזר של שורת טבלת האילוצים: ' + m.group(3), m.group(1), 'W328', 'IMPL')

# ---------- 5. verify_answers (47) ----------
for sec, t, res in pf_lines(f'{LG}/verify_answers.txt'):
    if res == 'FAIL': c = 'CATCH'
    elif sec == '0-ENGINE': c = 'IMPL' if 'implementation' in t or 'agree' in t else 'V-SPACE'
    elif sec == '1-CHI_D': c = 'V-DATA' if 'data rows' in t else 'V-SPACE'
    elif sec in ('2-CONTINUE', '3-LOOP', '5-COUNTER'): c = 'ENC' if 'gate rejects' not in t else 'V-SPACE'
    elif sec == '6-SORT': c = 'TAUT' if 'within-row' in t else 'ENC'
    elif sec == '4-SIEVE':
        if 'z increases' in t: c = 'REV'
        elif 'holds in 57' in t: c = 'DESC'
        elif 'no point passes' in t: c = 'V-SPACE'
        else: c = 'TAUT'
    else: c = 'DESC'
    add('verify_answers.py', sec, t, res, 'W328', c)

# ---------- 6. codec (2 runs) ----------
for f in ('codec_sorted', 'codec_file_order'):
    for l in open(f'{LG}/{f}.txt', encoding='utf-8'):
        m = re.match(r'\[\s*(\d+)\]\s*(.*?)\s+got=(.*?)\s+expect=(.*?)\s{2,}(\S*)', l.rstrip())
        if not m: continue
        n = int(m.group(1)); t = m.group(2); res = m.group(5) or 'PASS'
        if 'FAIL' in l: c = 'HARD'
        elif 'rank(unrank(r)) == r על 234' in t: c = 'SAMPLE'
        elif n in (40, 41, 42, 43, 44, 45, 46, 50, 51, 56, 57): c = 'ARITH'
        else: c = 'IMPL'
        add(f'verify_codec.py ({f})', f'[{n}]', t + (' [הצפי קבוע מהסדר הממוין]' if c == 'HARD' else ''), 'FAIL' if 'FAIL' in l else res, 'W328', c)

# ---------- 7. constraints (rows) ----------
for l in open(f'{LG}/constraints.txt', encoding='utf-8'):
    l = l.strip()
    m = re.match(r'^(P\d|D\d+(\.\w+)?)\s+(.*)', l)
    if m: add('constraints.py', m.group(1), 'אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: ' + m.group(3), 'holds', 'W328', 'TAUT'); continue
    if l.startswith('{'):
        code = re.search(r"'code': '([^']+)'", l); step = re.search(r"'step': '([^']+)'", l)
        if code:
            k = code.group(1)
            if k == 'E1': c = 'HARD'
            elif k in ('E2', 'E4', 'E6', 'E7'): c = 'FALSE'
            elif k in ('E3', 'E5'): c = 'V-DATA'
            else: c = 'TAUT'
            note = {'HARD': ' [holds ו־survive מוקלדים ביד]', 'FALSE': ' [מופר ב־S11: T05]'}.get(c, '')
            add('constraints.py', k, re.search(r"'name': '([^']+)'", l).group(1) + note, 'holds', 'W328', c)
        elif step: add('constraints.py', 'bits', step.group(1), 'computed', 'D', 'ARITH')

# ---------- 8. filter_enum, answer4q, facts4q, why_329, chi_D ----------
for l in open(f'{LG}/filter_enum.txt', encoding='utf-8'):
    l = l.strip()
    if re.match(r'^\[F[01]\]|^order |^all 328', l):
        c = 'V-SPACE' if 'points passing the filter' in l or 'passing point #' in l else ('REV' if 'transitions' in l else 'V-DATA')
        add('filter_enum.py', l.split(']')[0].strip('[') if l.startswith('[') else 'order', l, '', 'W328', c)
for f, src in (('answer4q', 'answer4q.py'), ('facts4q', 'facts4q.py'), ('why_329', 'why_329.py')):
    for l in open(f'{LG}/{f}.txt', encoding='utf-8'):
        l = l.strip()
        if not l or l.startswith('test log') or l.startswith('sha256'): continue
        if re.search(r'sum gaps|sum slack|703|228|z mod 7|dz mod 7|nested chain|invariants|within-row|sum dz =|f reproduces|row index', l): c = 'TAUT'
        elif re.search(r'corr|order by|up |forward|repeat previous|mean dz so far|linear dz|below N/2|sign runs|rank in z order|increases', l): c = 'REV'
        else: c = 'ENC'
        add(src, l.split()[0], l, '', 'W328 (table7, הפוך)', c)
for l in open(f'{LG}/chi_D.txt', encoding='utf-8'):
    if 'מותרות' in l: add('chi_D.py', 'chi_D', l.strip(), '328/328', 'W328', 'V-DATA')

# ---------- 9. verify_structure / structure_tests (JSON) ----------
def flat(d, p=''):
    out = []
    if isinstance(d, dict):
        for k, v in d.items(): out += flat(v, p + '.' + k if p else k)
    else: out.append((p, d))
    return out
for k, v in flat(json.load(open(f'{LG}/verify_structure.txt'))):
    if re.search(r'identical|all_agree|n_checks|rank_chain_strict_B', k): c = 'IMPL'
    elif re.search(r'size_D|allowed|struct_zero|colval_cells_total', k): c = 'V-SPACE'
    elif 'abc_pearson' in k: c = 'DESC'
    elif re.search(r'corr|spear|pearson|eig|decay', k): c = 'SORT'
    elif re.search(r'in_D|distinct_rows|distinct_6sets|missing', k): c = 'V-DATA'
    elif re.search(r'cdf_chain|rank_chain|mean_gap_identity|value_total_sum|abc_pos_le_abc|n_distinct', k): c = 'TAUT'
    else: c = 'DESC'
    add('verify_structure.py', k, f'{k} = {v}', '', 'W328', c)
for k, v in flat(json.load(open(f'{LG}/structure_tests.txt'))):
    if k.startswith('kol.completions') or k.startswith('kol.H_bound') or k in ('kol.space_raw', 'kol.space_constrained', 'kol.bits_raw_row', 'kol.bits_constrained_row', 'kol.bits_saved_row', 'kol.log2_6fact', 'kol.fraction_space_allowed', 'kol.H_any_column_bound_unsorted', 'kol.bits_A_unconditional'): c = 'V-SPACE'
    elif k.startswith('kol.'): c = 'DESC'
    elif 'abc_absmax' in k: c = 'DESC'
    elif re.search(r'pearson|spearman|kendall|qy_pos|decay|adj_|far|abc_absmax|mirror_corr', k): c = 'SORT'
    elif re.search(r'identical|excel|S_matches|roundtrip', k): c = 'IMPL'
    elif re.search(r'\.dup$|\.n$', k) and k.startswith('full'): c = 'V-DATA'
    else: c = 'TAUT'
    add('structure_tests.py', k, f'{k} = {v}', '', 'W328 + 342 תת־קבוצות', c)

# ---------- 10. claim verifiers ----------
SEC_CAT = {'01': 'V-SPACE', '02': 'V-SPACE', '03': 'V-SPACE', '04': 'TAUT', '05': 'V-SPACE', '06': 'DESC', '07': 'ENC', '08': 'DESC',
           '09': 'V-SPACE', '10': 'ENC', '11': 'V-SPACE', '12': 'ARITH', '13': 'DESC', '14': 'V-SPACE', '15': 'V-SPACE'}
sec = '00'
for l in open(f'{B}/math_compute/compute_all_output.txt', encoding='utf-8'):
    m = re.match(r'=== (\d\d)', l)
    if m: sec = m.group(1); continue
    if l[:1] in '✓✗—':
        parts = [p.strip() for p in l.split('|')]
        c = 'CATCH' if parts[0] == '✗' else SEC_CAT[sec]
        if sec == '02' and parts[0] != '✗': c = 'SAMPLE'           # 997 / 50 tuples
        if sec == '14' and 'Π(y' in parts[1]: c = 'SAMPLE'          # 3 intervals
        add('math_compute/compute_all.py', f'§{sec}', parts[1], parts[0], 'S11/D', c)
for l in open(f'{B}/math_corrected/self_check.txt', encoding='utf-8'):
    if l[:1] in '✓✗':
        p = [x.strip() for x in l.split('|')]
        c = 'SAMPLE' if ('בדגימה' in p[1] or 'מוביוס' in p[1]) else ('ARITH' if 'Vol' in p[1] or 'אנטרופיות' in p[1] else 'V-SPACE')
        add('math_corrected/recompute_and_correct.py', 'self_check', p[1] + ' · ' + p[2], p[0], 'D', c)
for l in open(f'{B}/math_corrected/comparison.txt', encoding='utf-8'):
    p = [x.strip() for x in l.split('|')]
    if len(p) >= 4 and p[0] != 'סעיף': add('math_corrected/recompute_and_correct.py', 'תיקון ' + p[0], p[1], 'תוקן', 'S11/D', 'CATCH')
for f, src in (('signature/verify_signature_output.txt', 'signature/verify_signature.py'), ('verify_claims/verify_formulas_output.txt', 'verify_claims/verify_formulas.py')):
    for l in open(f'{B}/{f}', encoding='utf-8'):
        if l[:1] in '✓✗—':
            p = [x.strip() for x in l.split('|')]
            if p[0] == '✗': c = 'CATCH'
            elif re.search(r'S11|1749', l): c = 'V-DATA'
            elif re.search(r'ΣG|ΣS|Gap_Sum|Slack_Sum|Internal_Gaps|Boolean_Filter', l): c = 'TAUT'
            elif re.search(r'meet|סריג', l): c = 'V-SPACE'
            else: c = 'V-SPACE'
            add(src, p[1] if len(p) > 1 else '', ' · '.join(p[1:3]), p[0], 'D/S11', c)
hdr = True
for l in open(f'{B}/verify_claims/verify_s11_output.txt', encoding='utf-8'):
    p = [x.strip() for x in l.split('|')]
    if len(p) == 4 and p[0] != 'טענה':
        if 'בלתי תלויים' in p[0] or 'יום הולדת' in p[0]: c = 'STAT'
        elif p[3] == '✗': c = 'CATCH'
        elif re.search(r'Δz|corr|rank: |ממוצע rank', p[0]): c = 'ENC'
        elif re.search(r'סכום מרווחים|סכום slack|z = 7', p[0]): c = 'TAUT'
        else: c = 'DESC'
        add('verify_claims/verify_s11_claims.py', 'S11', p[0] + ' = ' + p[2], p[3], 'S11', c)

# ---------- 11. blind agent T01-T19 ----------
TDEF = {1: 'V-SPACE', 2: 'ARITH', 3: 'DESC', 4: 'V-DATA', 5: 'V-DATA', 6: 'V-SPACE', 7: 'TAUT', 8: 'V-SPACE', 9: 'V-SPACE', 10: 'ENC',
        11: 'DESC', 12: 'V-SPACE', 13: 'ENC', 14: 'V-SPACE', 15: 'ARITH', 16: 'DESC', 17: 'V-SPACE', 18: 'V-SPACE', 19: 'TAUT'}
for t in range(1, 20):
    lines = open(f'{B}/blind_audit/agent_workspace/outputs/T{t:02d}.txt', encoding='utf-8').read().split('\n')
    inrep = False
    for l in lines:
        s = l.strip()
        if s.startswith('=== PARSING'): inrep = True; continue
        if inrep:
            if s.startswith('======'): inrep = False
            continue
        if not s or re.match(r'^T\d\d --|^---|^\[|^\]|^[\[\d\s\-\]]+$|^(J_rev|D2|A_gap|first 7 rows)', s): continue
        if t == 7 and s.startswith('idx'): continue
        if t == 16 and s.startswith('sigma_'): continue
        c = TDEF[t]
        if t == 1 and 'enumeration-based' in s: c = 'TAUT'
        if t == 5 and s.startswith('Phi'): c = 'TAUT'
        if t == 6 and s.startswith('n_S11'): c = 'ARITH'
        if t == 9 and s.startswith('S11'): c = 'DESC'
        if t == 12 and re.search(r'not strictly increasing|example|any error|x error', s): c = 'V-DATA'
        if t == 13 and 'steps with 1^T' in s: c = 'TAUT'
        if t == 14:
            if 'commute' in s: c = 'BUG'
            elif 'dual-rank' in s or '39-x' in s or '39 - x' in s: c = 'CATCH'
            elif s.startswith('S11'): c = 'TAUT'
        if t == 16 and re.search(r'det first 7', s): c = 'DESC'
        if t == 17:
            if s.startswith('(b)'): c = 'SAMPLE'
            elif s.startswith('(a)'): c = 'TAUT'
            elif 'disagreements' in s or s.startswith('x='): c = 'CATCH'
        if t == 18:
            if s.startswith('omit') or s.startswith('T(z)'): c = 'TAUT'
            elif s.startswith('D2 x'): c = 'DESC'
            elif s.startswith('repeated') or s.startswith('distinct'): c = 'V-DATA'
        add(f'blind_audit T{t:02d}', f'T{t:02d}', s, '', 'S11/D' if t not in (3, 4, 12) else '4558', c)

# ---------- 12. statistical-test suites ----------
for l in open(f'{B}/relations/relations_output.txt', encoding='utf-8'):
    s = l.strip()
    for tok in re.findall(r'(?:p=|p ≈ )[0-9.e\-]+', s):
        add('relations/relations_space.py', s.split(':')[0][:20], s[:120], tok, 'לפי מקטע', 'STAT')
    if 'Abc ∉ Q..y' in s: add('relations/relations_space.py', 'rule', s, '', 'לפי מקטע', 'V-DATA')
add('relations/relations_space.py', 'scan Abc mod m', 'סריקת m = 2..400 (399 מבחני χ²), Abc מול d mod m, S11', '399 p', 'S11', 'STAT')
add('relations/relations_space.py', 'scan rank mod m', 'סריקת m = 2..400 (399 מבחני ANOVA), rank מול d mod m, S11', '399 p', 'S11', 'STAT')
seg = ''
for l in open(f'{B}/lattice_path/lattice_path_output.txt', encoding='utf-8'):
    s = l.strip(); m = re.match(r'=== (S\d+)', s)
    if m: seg = m.group(1); continue
    m = re.match(r'(M\d)', s)
    if m:
        c = {'M4': 'V-DATA', 'M7': 'ENC'}.get(m.group(1), 'STAT')
        add('lattice_path/lattice_path.py', f'{seg} {m.group(1)}', s, '', seg, c)
for l in open(f'{B}/abc_clock/abc_periodicity_output.txt', encoding='utf-8'):
    s = l.strip()
    if re.match(r'S\d+', s) or s.startswith('g=') or s.startswith('התדר'):
        c = 'POOL' if (s.startswith('g=') or s.startswith('התדר')) else 'STAT'
        add('abc_clock/abc_periodicity.py', s.split(':')[0][:12], s, '', s.split(':')[0][:4], c)
for l in open(f'{B}/stage1_time/stage1_time_output.txt', encoding='utf-8'):
    s = l.strip()
    if re.match(r'R\d \|', s): add('stage1_time/stage1_time_analysis.py', s[:2], s, '', s[:2], 'STAT' if ('p=' in s or 'צפוי' in s) else 'DESC')
    elif re.match(r'\d{4}: \d+ שורות', s): add('stage1_time/stage1_time_analysis.py', 'year', s, '', 'שנה', 'DESC')
    elif re.match(r'R\d: ', s): add('stage1_time/stage1_time_analysis.py', s[:2], 'מרווחי ימים: ' + s, '', s[:2], 'DESC')
for l in open(f'{B}/structural_breaks/structural_breaks_output.txt', encoding='utf-8'):
    s = l.strip()
    if 'LR =' in s or 'BIC' in s: add('structural_breaks/structural_breaks.py', 'break', s, '', '4558', 'STAT')

# ---------- 13. generator ----------
g = json.load(open(f'{B}/generator/generator_results.json'))
for k, v in g['axioms'].items(): add('generator/analyze_generator.py', 'axioms.' + k, f'{k} = {v}', '', '4558', 'V-DATA')
for r in g['regimes']:
    nm = r['name']
    add('generator/analyze_generator.py', nm + ' boundary', f"{nm}: {r['start']}…{r['end']} לפי הופעה ראשונה/אחרונה של ערך קצה", '', nm, 'V-DATA')
    for k in ('chi2_A', 'chi2_c', 'ljungbox20_rank', 'ljungbox20_c', 'overlap_z'): add('generator/analyze_generator.py', f'{nm} {k}', f'{nm}: {k} = {r[k]}', '', nm, 'STAT')
    for k in ('c_in_A_expected', 'expected_mean_rank', 'overlap_expected'): add('generator/analyze_generator.py', f'{nm} {k}', f'{nm}: {k} = {r[k]} (צפי לפי בחירה אחידה)', '', nm, 'STAT')
    for k in ('acf1_rank', 'acf1_z', 'acf1_drank'): add('generator/analyze_generator.py', f'{nm} {k}', f'{nm}: {k} = {r[k]}', '', nm, 'ENC')
    for k in ('acf1_c', 'acf1_cols', 'mean_rank', 'c_in_A', 'dup_states', 'min_A', 'max_A', 'min_c', 'max_c'): add('generator/analyze_generator.py', f'{nm} {k}', f'{nm}: {k} = {r[k]}', '', nm, 'DESC')
for k, v in g['pooled'].items(): add('generator/analyze_generator.py', 'pooled.' + k, f'pooled {k} = {v}', '', '4558', 'POOL')
add('generator/analyze_generator.py', '4ג', 'המסקנה "האופרטור: A ~ אחיד, P = 1/N_viable"', '', '4558', 'STAT')

# ---------- 14. stage2 / stage2_formal ----------
for l in open(f'{B}/stage2_formal/stage2_formal_output.txt', encoding='utf-8'):
    p = [x.strip() for x in l.split('|')]
    if len(p) >= 9 and re.match(r'S\d+$', p[0]):
        add('stage2_formal/stage2_colex_formal.py', p[0] + ' decode', f'{p[0]}: אילוצים בפענוח {p[5]}', p[5], p[0], 'IMPL')
        add('stage2_formal/stage2_colex_formal.py', p[0] + ' equals', f'{p[0]}: "זהה לקלט" {p[6]} (מול הקלט הממוין)', p[6], p[0], 'BUG' if p[0] == 'S4' else 'IMPL')

# ---------- 15. full_4558 ----------
F = f'{B}/full_4558'
for row in list(csv.reader(open(f'{F}/final_lag_autocorrelations_1_20.csv')))[1:]:
    for col, v in zip(['Q', 'W', 'E', 'R', 'T', 'y', 'Abc', 'z'], row[1:]): add('full_4558/*lag*.csv', row[0] + ' ' + col, f'autocorr {row[0]} {col} = {float(v):.4f}', '', '4558', 'POOL')
rows = list(csv.reader(open(f'{F}/final_pearson_correlation_matrix.csv')))
for i in range(1, 8):
    for j in range(i + 1, 8): add('full_4558/*pearson*.csv', f'{rows[0][i]}-{rows[0][j]}', f'Pearson {rows[0][i]},{rows[0][j]} = {float(rows[i][j]):.4f}', '', '4558', 'POOL')
rows = list(csv.reader(open(f'{F}/final_spearman_correlation_matrix.csv')))
for i in range(1, 8):
    for j in range(i + 1, 8): add('full_4558/*spearman*.csv', f'{rows[0][i]}-{rows[0][j]}', f'Spearman {rows[0][i]},{rows[0][j]} = {float(rows[i][j]):.4f}', '', '4558', 'POOL')
for row in list(csv.reader(open(f'{F}/time_trend_correlations_full.csv')))[1:]: add('full_4558/time_trend*.csv', row[0], f'מגמת זמן {row[0]} = {float(row[1]):.4f}', '', '4558', 'POOL')
for row in list(csv.reader(open(f'{F}/final_transition_rules_by_column.csv')))[1:]: add('full_4558/*transition_rules_by_column.csv', row[0], f'"חוק מעבר" {row[0]}: a = {float(row[1]):.4f}, R² = {float(row[4]):.4f}', '', '4558', 'POOL')
for row in list(csv.reader(open(f'{F}/final_overall_transition_rules.csv')))[1:]: add('full_4558/final_overall_transition_rules.csv', row[0][:30], row[0] + ': ' + row[1], '', '4558', 'POOL')
for row in list(csv.reader(open(f'{F}/overall_transition_rules_summary.csv', encoding='utf-8-sig')))[1:]:
    c = 'FALSE' if ('Modular' in row[0] or 'Resonance' in row[0]) else ('TAUT' if 'Slack' in row[0] else 'POOL')
    add('full_4558/overall_transition_rules_summary.csv', row[0], f'{row[0]}: {row[1]} — {row[2]}', row[2], '4558', c)
for row in list(csv.reader(open(f'{F}/final_descriptive_statistics.csv')))[1:]: add('full_4558/*descriptive*.csv', row[0], f'סטטיסטיקה תיאורית {row[0]}: mean {float(row[2]):.3f}', '', '4558', 'POOL')
for row in list(csv.reader(open(f'{F}/transition_regression_parameters.csv')))[1:]: add('full_4558/transition_regression_parameters.csv', row[0][:20], ', '.join(row)[:150], '', '4558', 'POOL')
for k, t in [('63', 'קובץ 63: 4 תאריכי דגימה (3 לא קיימים בנתונים), rank 2,140 מול 1,434,151 אמיתי'), ('63', 'קובץ 63: טווח z 1,270–45,600 (בלתי אפשרי)'),
             ('63', 'קובץ 63: "2,045 שורות עם K = 49" (בפועל שישה משטרים)'), ('63', 'קובץ 63: Lyapunov −0.636, ‏FSM (בלי שיטה)'),
             ('60', 'קובץ 60: טבלת ΔAbc mod 7 שסכומה 4,558 (יש רק 4,557 הפרשים)'), ('C3', 'Lyapunov = ln(שיפוע רגרסיה)'),
             ('C3', 'V(z) מרגרסיה'), ('C3', 'Pulse(t) עם פרמטרים בלי מקור'), ('C3', 'Shapiro–Wilk'), ('C3', '"לא מרקובי" מ־R² של 28% מול 33.2%'),
             ('FFT', 'complete_fft_spectrum_4558.csv: ספקטרום z המאוחד (לא משתחזר)')]:
    add('full_4558/pasted_*.md', k, t, '', '4558', 'FALSE' if k in ('63', '60') else 'POOL')

# ---------- write ----------
OUT = '/home/user/Mor/branch_mapping_report'
with open(f'{OUT}/02_brave-brown_CHECK_LEDGER.csv', 'w', newline='', encoding='utf-8-sig') as fh:
    w = csv.writer(fh); w.writerow(['#', 'מקור', 'מזהה', 'הבדיקה', 'תוצאה', 'היקף', 'קטגוריה', 'פסיקה', 'הסבר'])
    for i, r in enumerate(R, 1): w.writerow([i, *r, CAT[r[5]][0], CAT[r[5]][1]])
from collections import Counter, defaultdict
tot = Counter(r[5] for r in R); by = defaultdict(Counter)
for r in R: by[r[0].split(' (')[0] if r[0].startswith('verify_codec') else (r[0] if not r[0].startswith('blind_audit T') else 'blind_audit T01–T19')][r[5]] += 1
order = ['V-SPACE', 'V-DATA', 'DESC', 'ARITH', 'CATCH', 'IMPL', 'TAUT', 'SORT', 'ENC', 'REV', 'STAT', 'SAMPLE', 'POOL', 'HARD', 'BUG', 'FALSE']
json.dump({'total': len(R), 'cats': dict(tot), 'by': {k: dict(v) for k, v in by.items()}}, open(f'{S}/ledger_summary.json', 'w'), ensure_ascii=False, indent=1)
print(len(R)); print(dict(tot))
for k, v in by.items(): print(f'{sum(v.values()):5d}  {k}: ' + ', '.join(f'{c}={v[c]}' for c in order if v[c]))
