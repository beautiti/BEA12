"""colex_steps.py — שלב 2 בפירוט מלא: כל צעד ביניים של Ranking ו־Unranking לכל שורה.
שימוש: python3 colex_steps.py <jspreadsheet_mapped.csv> <out_dir>
פלט: colex_steps.csv (4,558 שורות, כל איברי הביניים) + STAGE2_STEPS.md (דוגמאות מפורטות)"""
import sys, csv
from math import comb
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from colex_codec import regime

def rank_steps(six):
    xs = sorted(six)
    terms = [(k, x, comb(x - 1, k)) for k, x in enumerate(xs, start=1)]   # (k, x_k, C(x_k-1,k))
    return terms, sum(t[2] for t in terms)

def unrank_steps(r, NA):
    steps = []; rem = r
    for k in range(6, 0, -1):
        x = k
        while comb(x, k) <= rem: x += 1                     # x = הגדול ביותר עם C(x-1,k) <= rem
        c = comb(x - 1, k); nxt = comb(x, k)                # c <= rem < nxt  (עדות לבחירה)
        steps.append(dict(k=k, rem_before=rem, x=x, C_used=c, C_next=nxt, rem_after=rem - c))
        rem -= c
    vec = tuple(sorted(s['x'] for s in steps))
    ax = dict(order=all(a < b for a, b in zip(vec, vec[1:])), low=vec[0] >= 1, high=vec[-1] <= NA, final_rem_zero=rem == 0)
    return steps, vec, ax

def trace(six, abc, date):
    name, NA, K = regime(date)
    terms, rk = rank_steps(six)
    z = K * rk + (abc - 1)
    abc_back = z % K + 1; rk_back = z // K
    steps, vec, ax = unrank_steps(rk_back, NA)
    ax['abc_range'] = 1 <= abc_back <= K
    return dict(regime=name, NA=NA, K=K, terms=terms, rank=rk, K_rank=K * rk, abc_minus_1=abc - 1, z=z,
                z_mod_K=z % K, abc_back=abc_back, rank_back=rk_back, steps=steps, vec=vec, axioms=ax,
                ok=(vec == tuple(sorted(six)) and abc_back == abc))

def md_example(r, t):
    six = tuple(sorted(int(r[c]) for c in ('Q', 'W', 'E', 'R', 'T', 'y'))); abc = int(r['Abc'])
    L = [f"### {r['date']} · משטר {t['regime']} (N_A = {t['NA']}, K = {t['K']})", '',
         f"**וקטור:** (Q, W, E, R, T, y) = {six} · Abc = {abc}", '',
         '**1. Ranking: ה־rank הקומבינטורי של ששת המספרים**', '', '| k | x_k | C(x_k − 1, k) | ערך |', '|---|---|---|---|']
    L += [f"| {k} | {x} | C({x - 1}, {k}) | {c:,} |" for k, x, c in t['terms']]
    L += [f"| | | **rank = Σ** | **{t['rank']:,}** |", '',
          f"rank = {t['rank']:,} < C({t['NA']}, 6) = {comb(t['NA'], 6):,} ✓ (בתוך הסימפלקס)", '',
          '**2. Ranking: שילוב Abc בבסיס K**', '',
          f"z = K · rank + (Abc − 1) = {t['K']} · {t['rank']:,} + ({abc} − 1) = {t['K_rank']:,} + {t['abc_minus_1']} = **{t['z']:,}**", '',
          '**3. Unranking: חילוץ Abc בשארית חלוקה**', '',
          f"z mod K = {t['z']:,} mod {t['K']} = {t['z_mod_K']} → Abc = {t['z_mod_K']} + 1 = **{t['abc_back']}**", '',
          '**4. Unranking: rank בחלוקה שלמה**', '',
          f"rank = z div K = {t['z']:,} div {t['K']} = **{t['rank_back']:,}**", '',
          '**5. Unranking: פענוח חמדני (k = 6 עד 1)**', '',
          'לכל k: x_k הוא הגדול ביותר כך ש־C(x_k − 1, k) ≤ שארית. העדות לבחירה: C(x_k − 1, k) ≤ שארית < C(x_k, k).', '',
          '| k | שארית לפני | x_k | C(x_k − 1, k) | C(x_k, k) | שארית אחרי |', '|---|---|---|---|---|---|']
    L += [f"| {s['k']} | {s['rem_before']:,} | **{s['x']}** | {s['C_used']:,} | {s['C_next']:,} | {s['rem_after']:,} |" for s in t['steps']]
    a = t['axioms']
    L += ['', f"**וקטור מפוענח:** {t['vec']} · Abc = {t['abc_back']}", '',
          f"**אקסיומות:** סדר חזק {'✓' if a['order'] else '✗'} · x_1 ≥ 1 {'✓' if a['low'] else '✗'} · x_6 ≤ {t['NA']} {'✓' if a['high'] else '✗'} · 1 ≤ Abc ≤ {t['K']} {'✓' if a['abc_range'] else '✗'} · שארית סופית 0 {'✓' if a['final_rem_zero'] else '✗'}", '',
          f"**הלוך־חזור:** {'זהה לקלט ✓' if t['ok'] else 'שונה ✗'}", '', '---', '']
    return L

if __name__ == '__main__':
    SRC, OUT = sys.argv[1], sys.argv[2]
    rows = list(csv.DictReader(open(SRC, encoding='utf-8')))
    hdr = ['date', 'id', 'regime', 'N_A', 'K', 'Q', 'W', 'E', 'R', 'T', 'y', 'Abc']
    hdr += [f'C(x{k}-1,{k})' for k in range(1, 7)] + ['rank', 'C(N_A,6)', 'K*rank', 'Abc-1', 'z', 'z_mod_K', 'Abc_back', 'rank_back']
    for k in range(6, 0, -1): hdr += [f'u{k}_rem_before', f'u{k}_x', f'u{k}_C_used', f'u{k}_rem_after']
    hdr += ['dec_Q', 'dec_W', 'dec_E', 'dec_R', 'dec_T', 'dec_y', 'dec_Abc', 'ax_order', 'ax_low', 'ax_high', 'ax_abc', 'ax_rem0', 'roundtrip']
    traces = []; nok = 0; nax = 0
    with open(f'{OUT}/colex_steps.csv', 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh); w.writerow(hdr)
        for r in rows:
            six = tuple(int(r[c]) for c in ('Q', 'W', 'E', 'R', 'T', 'y')); abc = int(r['Abc'])
            t = trace(six, abc, r['date']); traces.append((r, t))
            nok += t['ok']; nax += all(t['axioms'].values())
            line = [r['date'], r['id'], t['regime'], t['NA'], t['K'], *six, abc] + [c for _, _, c in t['terms']]
            line += [t['rank'], comb(t['NA'], 6), t['K_rank'], t['abc_minus_1'], t['z'], t['z_mod_K'], t['abc_back'], t['rank_back']]
            for s in t['steps']: line += [s['rem_before'], s['x'], s['C_used'], s['rem_after']]
            a = t['axioms']
            line += [*t['vec'], t['abc_back'], int(a['order']), int(a['low']), int(a['high']), int(a['abc_range']), int(a['final_rem_zero']),
                     'exact' if (t['ok'] and six == tuple(sorted(six))) else ('sorted' if t['ok'] else 'FAIL')]
            w.writerow(line)
    # דוגמאות: השורה הראשונה בכל משטר + השורה האחרונה בקובץ + השורה הלא־ממוינת
    seen = set(); ex = []
    for r, t in traces:
        if t['regime'] not in seen: seen.add(t['regime']); ex.append((r, t))
    ex.append(traces[-1])
    ex += [(r, t) for r, t in traces if r['date'] == '1983-04-19']
    md = ['# שלב 2: מיפוי קולקסגרפי, כל צעדי החישוב', '',
          f"> קוד: `generator/colex_steps.py` · פלט מלא: `generator/colex_steps.csv` ({len(rows):,} שורות × {len(hdr)} עמודות: כל איבר ביניים של Ranking ו־Unranking)", '',
          f"**תוצאה על כל {len(rows):,} השורות:** הלוך־חזור תקין ב־{nok:,} שורות (שורה אחת חוזרת ממוינת), וכל חמש בדיקות האקסיומות עוברות ב־{nax:,} שורות.", '',
          '## מקרא עמודות ב־colex_steps.csv', '',
          '| עמודות | משמעות |', '|---|---|',
          '| `C(x1-1,1)` … `C(x6-1,6)` | ששת איברי ה־rank הקומבינטורי |',
          '| `rank`, `C(N_A,6)` | הסכום, וגודל הסימפלקס של המשטר |',
          '| `K*rank`, `Abc-1`, `z` | שילוב Abc בבסיס K |',
          '| `z_mod_K`, `Abc_back` | חילוץ Abc בשארית חלוקה |',
          '| `rank_back` | rank בחלוקה שלמה |',
          '| `u6_*` … `u1_*` | פענוח חמדני: שארית לפני, x_k שנבחר, C(x_k−1, k), שארית אחרי |',
          '| `dec_*` | הווקטור המפוענח |',
          '| `ax_*` | אקסיומות: סדר, ≥ 1, ≤ N_A, טווח Abc, שארית סופית 0 |', '',
          '## דוגמאות מפורטות: השורה הראשונה בכל משטר, השורה האחרונה בקובץ, והשורה הלא־ממוינת', '']
    for r, t in ex: md += md_example(r, t)
    open(f'{OUT}/STAGE2_STEPS.md', 'w', encoding='utf-8').write('\n'.join(md))
    print('rows', len(rows), 'roundtrip ok', nok, 'axioms all ok', nax, 'examples', len(ex))
