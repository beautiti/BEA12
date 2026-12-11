# -*- coding: utf-8 -*-
"""פנקס ריצות ה-PB-SAT במאגר על מספר מצבי מכונת Mealy ל-S11.
כאן K = מספר מצבי המכונה. זו משמעות שלישית של האסימון K."""
import os, re, sys, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAT = re.compile(r'K=(\d+)(?P<mid>[^\n]*?)(?:->\s*)?(UNSAT|SAT|TIMEOUT)', re.I)
runs = []
for dp, dn, fn in os.walk(ROOT):
    if '.git' in dp.split(os.sep): continue
    for f in fn:
        if not f.lower().endswith(('.txt', '.out')): continue
        p = os.path.join(dp, f)
        try: s = open(p, encoding='utf-8', errors='ignore').read()
        except Exception: continue
        if 'steps' not in s and 'steps_constrained' not in s: continue
        for ln in s.split('\n'):
            m = PAT.search(ln)
            if not m: continue
            if 'blocks=8' not in ln and 'steps_constrained' not in ln: continue
            K = int(m.group(1)); mid = m.group('mid'); res = m.group(3).upper()
            runs.append(dict(K=K, res=res, rel=os.path.relpath(p, ROOT),
                             planted='planted=True' in ln,
                             free=('reset=free' in ln or 'freestart' in ln or 'free ' in mid),
                             v='v2' if 'v2' in ln else ('v0' if 'v0' in ln else '?')))
print('ריצות שנמצאו: %d, בקבצים: %d' % (len(runs), len({r['rel'] for r in runs})))
print()
agg = collections.defaultdict(set)
for r in runs: agg[r['K']].add((r['res'], r['planted'], r['free']))
print('%3s  %-9s %-9s %s' % ('K', 'שתול', 'התחלה-חופשית', 'תוצאות'))
for K in sorted(agg):
    rs = agg[K]
    print('%3d  %-9s %-9s %s' % (K,
        'כן' if any(p for _, p, _ in rs) else 'לא',
        'כן' if any(fr for _, _, fr in rs) else 'לא',
        sorted({x for x, _, _ in rs})))
print()
honest = [r for r in runs if not r['planted']]
uns = sorted({r['K'] for r in honest if r['res'] == 'UNSAT'})
sat = sorted({r['K'] for r in honest if r['res'] == 'SAT'})
to  = sorted({r['K'] for r in honest if r['res'] == 'TIMEOUT'})
print('ללא חוק שתול (planted=False):')
print('  UNSAT  ב-K = %s' % uns)
print('  SAT    ב-K = %s' % (sat if sat else 'אין. אף אחד.'))
print('  TIMEOUT ב-K = %s' % to)
print()
psat = sorted({r['K'] for r in runs if r['planted'] and r['res'] == 'SAT'})
print('SAT היחיד בכל המאגר הוא עם חוק שתול, ב-K = %s  (AUDIT_77 פסל את השורות האלה)' % psat)
print()
print('=== המסקנה, מול מה שדיווחתי קודם ===')
print('דיווחתי מ-B13.json: מספר מצבי Mealy מינימלי ל-S11 בין 7 ל-1748.')
print('החסם התחתון 7 חלש מדי. המאגר עצמו כבר שולל כל K עד %d.' % max(uns))
print('חסם תחתון מתוקן, לפי מעמד הקידוד ב-AUDIT_77:')
print('  >= 18  בקידוד התחלה-חופשית (K=1..17 UNSAT)   מעמד: "חלקי", שלוש השגות פתוחות')
print('  >= 31  בקידוד reset=q0     (גם K=30 UNSAT)    מעמד: "פסול" — ולכן אינו נספר')
print('הכותרת היא 18, לא 31.')
print()
print('=== מגבלה, לפי הנחיה 8.6 ===')
print('UNSAT לבדו אינו הוכחה על המערכת, רק על הקידוד.')
print('AUDIT_77 מסמן את הריצות האלה "חלקי" עם שלוש השגות פתוחות:')
print('  1. ZT3 + הגדרה 2.4: קלט הזמן (phi_n,h_{n+1}) משמיט את hd_{n+1} — 465 מעברים מוזזים מתוך 1748')
print('  2. הגדרה 2.6: מחלקה לפי comp1 — 22 רשומות')
print('  3. DN1 + M4: הפלט C מנותק מ-x — 1741-1748 פלטים')
print('ולכן זהו חסם על הקידוד הזה, לא על המערכת.')
