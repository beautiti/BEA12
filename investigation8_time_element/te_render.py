"""Render the report from results/time_element.json.

Every data number is written through N(path). In REPORT_marked.md it appears
as ⟦text|path⟧ so that te_check.py can compare it with the JSON value.
REPORT.md is the same text without the markers.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(HERE, 'results', 'time_element.json'), encoding='utf-8'))


def get(path):
    v = R
    for p in path.split('.'):
        v = v[int(p)] if isinstance(v, list) else v[p]
    return v


def fmt(v, kind):
    if kind == 'int':
        return '{:,}'.format(int(v))
    if kind == 'f1':
        return '{:.1f}'.format(v)
    if kind == 'f3':
        return '{:.3f}'.format(v)
    if kind == 'raw':
        return str(v)
    raise ValueError(kind)


def B(v):
    return 'כן' if v else 'לא'


def N(path, kind='int'):
    return '⟦%s|%s|%s⟧' % (fmt(get(path), kind), path, kind)


P, D, T, V, VA, X = '0_preparation', '1_regime_map', '3_time_column', '4_values_vs_clocks', '5_validation', 'derived'
WD = {1: 'שני', 2: 'שלישי', 3: 'רביעי', 4: 'חמישי', 5: 'שישי', 6: 'שבת', 7: 'ראשון'}
REL = {'grows': 'מתרחב: המרחב הקודם מוכל בבא', 'shrinks': 'מצטמצם: המרחב הבא מוכל בקודם', 'incomparable': 'לא בר־השוואה', 'equal': 'זהה'}
CLK = {'C1_days': 'ש1 ימים', 'C2_events': 'ש2 אירועים (סדר)', 'C3_schedule': 'ש3 לוח זמנים', 'C5_calendar': 'ש5 לוח שנה'}
dec = R['7_decision']
out = []
w = out.append

w('# איבר הזמן של המערכת הנצפית, S1–S11: זיהוי, הכרעה, נימוק והוכחה')
w('')
w('- **קלט:** `stage2_colex_formal.csv`, כל המקטעים S1–S11, %s רשומות. חתימת sha256: `%s`.' % (N(P + '.n_records'), get(P + '.input_sha256')))
w('- **קוד:** `te_run.py` מפיק את `results/time_element.json`. הדוח הזה נוצר ממנו על ידי `te_render.py`, ו־`te_check.py` מוודא שכל מספר בדוח זהה לערך ב־JSON.')
w('- **כללי העבודה:** בלי מודל הסתברותי, בלי ערבוב ובלי דגימה. נקודות הייחוס הן ספירה מדויקת, עובדה אלגברית ואורך תיאור עם מחיר בחירה.')
w('- **מעמד:** חקירה נפרדת. היא לא משנה את המפרט המוקפא של `investigation7` ולא מחליפה אותו.')
w('')
w('## 1. ההכרעה')
w('')
w('**איבר הזמן של המערכת הוא אובייקט בשתי שכבות.**')
w('')
w('| שכבה | מהו איבר הזמן | סוג הסקאלה (Stevens) | הוכחה |')
w('|---|---|---|---|')
w('| נשא הזמן | מספר היום d ∈ ℤ (Rata Die). הקבוצה T ⊂ ℤ של %s ימים היא שרשרת: סדר מלא וחזק | — | 3.1 |' % N(P + '.n_records'))
w('| הזמן כפי שהוא פועל על **הערכים** (המצב במרחב הסימפלקס) | **אינדקס משטר סדור** π : T → {S1 < … < S11}: פונקציה מונוטונית על, כלומר חלוקה סדורה של השרשרת ל־%s קטעים. כל רשומה t שייכת למרחב D_π(t). בתוך משטר, אף שעון שנבדק לא מקצר את תיאור הערכים | **סדורה (אורדינלית)** | 3.2–3.4, 3.6–3.7 |' % N(X + '.n_segments'))
w('| הזמן כפי שהוא פועל על **עמודת הזמן עצמה** (מתי יש רשומה) | **שעון לוח זמנים** (שבוע, משבצת) עם %s משטרי תדירות | **אינטרוול** (הפרשי ימים נושאים מידע) | 3.5 |' % N(T + '.weekly_best_k'))
w('')
w('**בניסוח פורמלי:** המערכת היא מכפלה מעוותת (skew product). הבסיס הוא השרשרת (T, <) עם ההטלה המונוטונית π על שרשרת המשטרים. הסיב מעל t הוא המרחב `D_π(t) = C([N_A],6) × [K]`. הזמן **חיצוני** למצב: הוא לא קואורדינטה של (x, Abc). הוא משפיע על הערכים רק דרך בחירת הסיב, וזה דורש סדר בלבד.')
w('')
w('ההכרעה כפי שהקוד חישב אותה: `value_time_scale = %s`, `time_column_scale = %s`.' % (dec['value_time_scale'], dec['time_column_scale']))
w('')
w('## 2. הקריטריונים להכרעה')
w('')
w('| קריטריון | מה נדרש כדי להכריע "סדורה" | איפה נבדק |')
w('|---|---|---|')
w('| סוג הסקאלה (Stevens; Krantz ועמיתיו) | כל טענה על הערכים שנתמכת בנתונים נשמרת תחת **כל** העתקה עולה ממש של הזמן | 3.3 |')
w('| זמן פנימי מול חיצוני | הזמן אינו רכיב של המצב, ומשפיע רק דרך הפרמטרים של המרחב | 3.2 |')
w('| סינון (filtration) או אינדקס | האם המרחבים מקוננים לאורך הזמן. אם לא, הזמן אינו פרמטר סינון אלא אינדקס סדור | 3.4 |')
w('| ראיה לסקאלה עשירה יותר | חוק שתלוי בהפרשי ימים, בלוח הזמנים או בלוח השנה, ומקצר את תיאור הערכים אחרי מחיר הבחירה | 3.6 |')
w('| רגישות | השיטה מוצאת חוק שתול מכל שעון | 3.7 |')
w('| חסכנות (MDL; Rissanen) | אם אין ראיה לסקאלה עשירה, בוחרים את הסקאלה המינימלית שמספיקה | 4 |')
w('')
w('## 3. ההוכחה')
w('')
w('### 3.1 נשא הזמן הוא מספר היום, והמזהה אינו זמן')
w('')
w('- **המרה ובדיקה הפוכה:** %s שגיאות.' % N(P + '.roundtrip_errors'))
w('- **סדר חזק:** מספר הזוגות העוקבים שבהם d לא עולה ממש: %s. מספר הימים הכפולים: %s. לכן (T, <) היא שרשרת של %s איברים.' % (N(P + '.strict_increase_violations'), N(P + '.duplicate_days'), N(P + '.n_records')))
w('- **טווח:** מיום %s עד יום %s, טווח של %s ימים.' % (N(P + '.day_first'), N(P + '.day_last'), N(P + '.day_span')))
inv = get(P + '.id_inversions')[0]
w('- **המזהה id אינו קואורדינטת זמן:** הוא לא שומר על הסדר. יש %s היפוך: %s ב־%s, ואחריו %s ב־%s.' % (
    N(P + '.n_id_inversions'), N(P + '.id_inversions.0.id_before'), N(P + '.id_inversions.0.date_before', 'raw'), N(P + '.id_inversions.0.id_after'), N(P + '.id_inversions.0.date_after', 'raw')))
w('- **רשומות שמוינו:** %s, כי הששייה היא קבוצה ולסדר שלה בקובץ אין משמעות.' % N(P + '.rows_resorted'))
w('')
w('### 3.2 מפת המשטרים π היא פונקציית מדרגות מונוטונית של הסדר')
w('')
w('- **π מונוטונית לא יורדת לאורך השרשרת:** %s.' % B(dec['D3_regime_is_monotone_step_of_order']))
w('- **כל מקטע הוא בלוק רציף אחד:** %s. מספר נקודות החיתוך: %s.' % (B(get(P + '.every_segment_one_block')), N(D + '.n_regime_cuts')))
w('- **המקטעים הם בדיוק הריצות המקסימליות של פרמטרים קבועים (N_A, K):** מספר הריצות הוא %s, וההתאמה מלאה: %s.' % (N(D + '.n_runs_of_constant_params'), B(get(D + '.runs_equal_segments'))))
w('- **הזמן אינו רכיב של המצב.** המצב הוא (x, Abc). הזמן קובע רק את (N_A, K), כלומר את המרחב D_s. יש %s זוגות מקטעים עם מרחב זהה (%s), שמובחנים זה מזה רק במיקומם בשרשרת.' % (
    N(X + '.n_segment_pairs_identical_space'), ', '.join('%s–%s' % tuple(p) for p in get(D + '.pairs_of_segments_with_identical_space'))))
w('')
w('| מקטע | רשומות | מתאריך | עד תאריך | N_A | K | \\|D_s\\| |')
w('|---|---|---|---|---|---|---|')
for j, s in enumerate(get(P + '.segments')):
    b = P + '.segments.%d.' % j
    w('| %s | %s | %s | %s | %s | %s | %s |' % (s['seg'], N(b + 'n'), N(b + 'first', 'raw'), N(b + 'last', 'raw'), N(b + 'N_A'), N(b + 'K'), N(b + 'space_size')))
w('')
w('### 3.3 אינווריאנטיות תחת העתקה מונוטונית (המבחן של סוג הסקאלה)')
w('')
w('**טענה.** לכל h : ℤ → ℝ עולה ממש, הסדר שמושרה על T לא משתנה. לכן גם החלוקה π לא משתנה. **הוכחה:** h שומרת על הסדר, ו־π מוגדרת רק דרך הסדר וערכי (N_A, K).')
w('')
w('**אימות חישובי** על ארבע העתקות עולות של d:')
w('')
w('| העתקה | עולה ממש | הסדר זהה | חלוקת המשטרים זהה | מספר ערכי פער שונים |')
w('|---|---|---|---|---|')
for j, t in enumerate(get('2_monotone_invariance.transforms')):
    b = '2_monotone_invariance.transforms.%d.' % j
    w('| %s | %s | %s | %s | %s |' % (t['transform'], B(t['strictly_increasing']), B(t['order_identical']), B(t['regime_cuts_identical']), N(b + 'distinct_gap_values')))
w('')
w('**מה רואים בטבלה:** חלוקת המשטרים נשמרת תחת כל ההעתקות. מילת הפערים לא נשמרת: תחת העתקת הדירוג (rank) נשאר ערך פער אחד בלבד. כלומר, המידע שבהפרשי הימים הוא מידע מסקאלת אינטרוול, וסדר בלבד מוחק אותו.')
w('')
w('### 3.4 המשטרים אינם סינון: הזמן כאן הוא אינדקס סדור, לא פרמטר סינון')
w('')
w('| מעבר | פרמטרים לפני | פרמטרים אחרי | יחס בין המרחבים |')
w('|---|---|---|---|')
for j, t in enumerate(get(D + '.transitions')):
    b = D + '.transitions.%d.' % j
    w('| %s→%s | (%s, %s) | (%s, %s) | %s |' % (t['frm'], t['to'], N(b + 'frm_params.0'), N(b + 'frm_params.1'), N(b + 'to_params.0'), N(b + 'to_params.1'), REL[t['relation']]))
w('')
w('- **ספירה:** %s מעברים מתרחבים, %s מצטמצמים ו־%s לא ברי השוואה.' % (N(D + '.n_grows'), N(D + '.n_shrinks'), N(D + '.n_incomparable')))
w('- **הסינון הארוך ביותר:** %s צעדים, מ־%s עד %s. מכאן ואילך המרחבים מצטמצמים או לא ברי השוואה.' % (N(D + '.longest_filtration_steps'), *get(D + '.longest_filtration_span')))
w('- **N_A מונוטוני לאורך הזמן:** %s.' % B(get(D + '.N_A_monotone')))
w('- **המסקנה:** הזמן אינו פרמטר של סינון (כמו בהומולוגיה מתמידה) על פני כל התקופה. הוא אינדקס סדור של סדרת מרחבים.')
w('')
w('### 3.5 עמודת הזמן לבדה: לוח זמנים, כלומר מידע מסקאלת אינטרוול')
w('')
w('- **מילת הפערים:** %s ערכי פער שונים על פני כל הקובץ.' % N(X + '.gap_alphabet_size'))
w('- **מילת הספירות השבועית:** מספר הרשומות בכל שבוע שמתחיל ביום שני, באורך %s שבועות. החלוקה האופטימלית המדויקת (תכנון דינמי, עד %s בלוקים) בוחרת **%s בלוקים**, וחוסכת %s ביטים לעומת בלוק אחד.' % (
    N(T + '.weekly_word_length'), N(T + '.kmax'), N(T + '.weekly_best_k'), N(T + '.weekly_saving_bits', 'f1')))
w('')
w('| בלוק | משבוע | עד שבוע | שבועות | ספירות: רשומות בשבוע → מספר שבועות |')
w('|---|---|---|---|---|')
for j, b_ in enumerate(get(T + '.weekly_blocks')):
    b = T + '.weekly_blocks.%d.' % j
    cnt = ', '.join('`%s`→%s' % (k, N(b + 'counts.' + k)) for k in b_['counts'])
    w('| %s | %s | %s | %s | %s |' % ('א' if j == 0 else 'ב' if j == 1 else 'ג' if j == 2 else str(j), N(b + 'from_monday', 'raw'), N(b + 'to_sunday', 'raw'), N(b + 'weeks'), cnt))
w('')
for j, c in enumerate(get(T + '.weekly_cuts')):
    b = T + '.weekly_cuts.%d.' % j
    hit = ('**חופף בדיוק לתחילת %s**' % c['coincides_with_segment_start'][0]) if c['coincides_with_segment_start'] else ('לא חופף לגבול מקטע. הגבול הקרוב ביותר הוא תחילת %s, במרחק %s שבועות' % (c['nearest_segment_start'], N(b + 'distance_weeks')))
    w('- **חיתוך בשבוע של %s:** %s.' % (N(b + 'monday', 'raw'), hit))
w('')
w('**מילת ימי השבוע** (יום בשבוע של כל רשומה): החלוקה האופטימלית בוחרת %s בלוקים, וחוסכת %s ביטים.' % (N(T + '.weekday_best_k'), N(T + '.weekday_saving_bits', 'f1')))
w('')
w('| בלוק | מתאריך | עד תאריך | רשומות | ימים קנוניים | רשומות מחוץ לימים הקנוניים |')
w('|---|---|---|---|---|---|')
for j, b_ in enumerate(get(T + '.weekday_blocks')):
    b = T + '.weekday_blocks.%d.' % j
    w('| %s | %s | %s | %s | %s | %s |' % ('אבגדהוזחטי'[j], N(b + 'first', 'raw'), N(b + 'last', 'raw'), N(b + 'records'), ', '.join(WD[k] for k in b_['canonical_weekdays']), N(b + 'off_canonical_records')))
w('')
w('- **גבולות מקטע שהם גם חיתוך בלוח הזמנים:** %s. %s מתוך %s גבולות המקטע אינם שינוי בלוח הזמנים.' % (
    ', '.join(get(T + '.segment_starts_that_are_schedule_cuts')), N(T + '.n_segment_starts_not_schedule_cuts'), N(T + '.n_segment_starts')))
w('- **המסקנה:** לעמודת הזמן יש מבנה מסקאלת אינטרוול (לוח זמנים שבועי שמשתנה). החלוקה שלו שונה מחלוקת המשטרים של הערכים. החיתוך המשותף היחיד הוא תחילת S8.')
w('')
w('### 3.6 הערכים מול כל השעונים, בתוך כל מקטע')
w('')
w('- **ההיטלים:** %s.' % ', '.join(get(V + '.projections')))
w('- **תכונות הזמן (%s):** פער מהרשומה הקודמת, `d mod m` ו־`t mod m` לכל `m = 2..14`, משבצת בשבוע, זוגיות השבוע, חודש, יום בחודש, שנה, וזיכרון של צעד אחד.' % N(X + '.n_features'))
w('- **הייחוס:** התיאור הטוב ביותר **בלי זמן**, כלומר הקצר מבין קוד הספירה האחיד n·log2|A| והקוד המנייתי (Cover). חוק זמן נחשב רק אם הוא קצר משניהם.')
w('- **החוק:** קוד מנייתי נפרד לכל מחלקת זמן. מחלקות הזמן ידועות, כי עמודת הזמן נתונה.')
w('- **מחיר הבחירה:** τ = log2(%s) = %s ביטים. כאן %s הוא מספר כל הבדיקות: %s בתוך מקטעים ועוד %s מאוחדות.' % (
    N(V + '.n_tried'), N(V + '.tau_bits', 'f3'), N(V + '.n_tried'), N(V + '.n_segment_tests'), N(V + '.n_pooled_tests')))
w('')
w('| שעון | בדיקות | חיוביות אחרי τ | הרווח הגולמי הגבוה ביותר | איפה |')
w('|---|---|---|---|---|')
for k in ['C1_days', 'C2_events', 'C3_schedule', 'C5_calendar']:
    b = V + '.by_clock.' + k + '.'
    w('| %s | %s | %s | %s | %s |' % (CLK[k], N(b + 'tests'), N(b + 'positive'), N(b + 'max_raw_gain', 'f3'), get(b + 'argmax')))
w('')
w('| מקטע | רשומות | בדיקות | חיוביות | הרווח הגולמי הגבוה ביותר | היטל/תכונה |')
w('|---|---|---|---|---|---|')
for j, q in enumerate(get(V + '.per_segment')):
    b = V + '.per_segment.%d.' % j
    w('| %s | %s | %s | %s | %s | %s |' % (q['seg'], N(b + 'n'), N(b + 'tests'), N(b + 'positive'), N(b + 'max_raw_gain', 'f3'), q['argmax']))
w('')
w('- **סך הבדיקות החיוביות:** %s. בשעונים המטריים (ימים, לוח זמנים, לוח שנה): %s מתוך %s. בשעון האירועים: %s מתוך %s.' % (
    N(V + '.n_positive'), N(V + '.n_positive_metric_clocks'), N(X + '.n_tests_metric_clocks'), N(V + '.n_positive_event_clock'), N(X + '.n_tests_event_clock')))
w('- **הרווח הגולמי הגבוה ביותר בכל הבדיקות:** %s ביטים. זה קטן מ־τ ב־%s ביטים.' % (N(V + '.max_raw_gain', 'f3'), N(X + '.tau_minus_max_raw_gain', 'f3')))
w('')
a = V + '.artifact_of_first_reference.'
w('**תיקון שיטתי שנעשה במהלך העבודה, ומדווח כאן במלואו.** בריצה הראשונה הייחוס היה הקוד המנייתי לבדו. ריצה כזו נותנת %s בדיקות "חיוביות", כולן בהיטל %s, ורק במקטעים %s, שבהם K = N_A. הסיבה: בהיטל שכמעט אחיד על א"ב גדול, הקוד המנייתי ארוך מקוד הספירה האחיד, וזה קרה ב־%s מתוך %s המקרים. החוקים "ניצחו" ייחוס מנופח. מול קוד הספירה האחיד, החוק הטוב ביותר מבין המקרים האלה קצר ממנו ב־%s ביטים בלבד, פחות מ־τ. הייחוס הנכון הוא התיאור הטוב ביותר בלי זמן, וזה הייחוס שבטבלאות.' % (
    N(a + 'n_positive_enumerative_only'), ', '.join(get(a + 'projections')), ', '.join(get(a + 'segments')),
    N(a + 'n_where_enumerative_exceeds_uniform'), N(a + 'n_positive_enumerative_only'), N(X + '.artifact_best_saving_vs_uniform', 'f3')))
w('')
w('### 3.7 אימות: השיטה מוצאת חוק שתול מכל שעון')
w('')
w('- **מה נעשה:** על אותה T בדיוק, ובמקטעים S3 (משטר שבועי) ו־S11 (יותר מרשומה אחת בשבוע), נשתל חוק דטרמיניסטי: טבלה קבועה מתכונת הזמן לערך, או מעבר קבוע מהערך הקודם.')
w('- **איך נבחרו הרשומות השתולות:** לפי תוכן הרשומה, `(13·sum(x) + x1) mod den < num`. הבחירה לא תלויה במיקום בזמן, ולכן לא יוצרת מחזוריות באף שעון.')
w('- **קריטריון הזיהוי:** הרווח של התכונה השתולה עולה על τ.')
w('')
w('| מקטע | היטל | תכונה | השיעור הקטן ביותר שזוהה, ברצף משתילה מלאה |')
w('|---|---|---|---|')
for j, v in enumerate(get(VA + '.rows')):
    b = VA + '.rows.%d.' % j
    if v['applicable']:
        w('| %s | %s | %s | %s |' % (v['seg'], v['proj'], v['feature'], N(b + 'smallest_fraction_found_contiguously', 'raw')))
    else:
        w('| %s | %s | %s | לא ישים: מחלקה אחת מכסה `90%%` מהרשומות או יותר |' % (v['seg'], v['proj'], v['feature']))
w('')
w('- **תוצאה:** %s מתוך %s החוקים הישימים זוהו בשתילה מלאה. הרגישות נעה בין %s%% ל־%s%% מהרשומות.' % (
    N(VA + '.n_found_at_full'), N(VA + '.n_applicable'), N(X + '.validation_sensitivity_best_pct'), N(X + '.validation_sensitivity_worst_pct')))
w('- **המשמעות:** "אין מידע" בסעיף `3.6` אינו חוסר רגישות. חוק זמן שמתקיים ברבע מהרשומות או יותר היה מתגלה.')
w('')
w('### 3.8 המצב המלא כמעט אינו חוזר')
w('')
w('- **מצבים (x, Abc) שחוזרים בתוך מקטע:** %s. **ששיות x שחוזרות:** %s.' % (N('6_state_repetition.total_repeated_states'), N('6_state_repetition.total_repeated_x')))
w('- **המשמעות:** חוק מעבר מהצורה "המצב הבא כפונקציה של הנוכחי" כמעט לא ניתן לבדיקה ברמת המצב המלא. לכן הבדיקה נעשתה על היטלים, שבהם ערכים כן חוזרים.')
w('')
w('## 4. נימוק ההכרעה: שרשרת ההסקה')
w('')
w('1. **(3.1)** הזמן הוא שרשרת T ⊂ ℤ. המזהה אינו זמן.')
w('2. **(3.2)** הערכים תלויים בזמן רק דרך π, שהיא פונקציית מדרגות מונוטונית של הסדר. הזמן חיצוני למצב.')
w('3. **(3.3)** π וכל מה שנגזר ממנה נשמרים תחת כל העתקה עולה ממש. לכן **סקאלה סדורה מספיקה** לכל מה שהזמן עושה לערכים דרך המשטרים.')
w('4. **(3.6 + 3.7)** כדי להצדיק סקאלה עשירה יותר (אינטרוול), צריך חוק שתלוי בהפרשי ימים, בלוח הזמנים או בלוח השנה, ומקצר את תיאור הערכים. נמצאו %s כאלה מתוך %s בדיקות, בשיטה שמזהה חוק שתול ב־%s%%–%s%% מהרשומות. **אין ראיה לסקאלה עשירה יותר עבור הערכים.**' % (
    N(V + '.n_positive_metric_clocks'), N(X + '.n_tests_metric_clocks'), N(X + '.validation_sensitivity_best_pct'), N(X + '.validation_sensitivity_worst_pct')))
w('5. **(חסכנות)** לפי Stevens ו־MDL, בוחרים את הסקאלה המינימלית שמספיקה. **לכן, עבור הערכים, הזמן הוא סקאלה סדורה.** יתרה מזו: גם הסדר בתוך מקטע לא קיצר אף תיאור (%s חיוביות מתוך %s בשעון האירועים). לכן, ביחס למחלקות שנבדקו, התפקיד של הזמן לגבי הערכים מצטמצם לשרשרת המשטרים.' % (N(V + '.n_positive_event_clock'), N(X + '.n_tests_event_clock')))
w('6. **(3.4)** המרחבים לא מקוננים לאורך כל התקופה. לכן הזמן אינו פרמטר סינון, אלא אינדקס סדור של סדרת מרחבים.')
w('7. **(3.5)** לעמודת הזמן עצמה יש מבנה מסקאלת אינטרוול (לוח זמנים), שתחת העתקת הדירוג נמחק. המבנה הזה נפרד מחלוקת הערכים: רק גבול S8 משותף לשתיהן. **המידע המטרי של הזמן קיים, אבל הוא מידע על מתי יש רשומה, לא על מה יש בה.**')
w('')
w('## 5. גבולות ההכרעה, ומה לא נבדק')
w('')
w('- **ההכרעה יחסית למחלקות שנבדקו.** לפי Kolmogorov ו־Chaitin, אי אפשר להוכיח שאין שום תיאור קצר.')
w('- **מה לא נבדק:**')
w('  - חוקים על המצב המלא דרך פעולות מבניות: סריג, `AGL(1,p)`, μ.')
w('  - צירופים של כמה היטלים יחד.')
w('  - זיכרון ארוך מצעד אחד.')
w('  - אוטומטים ו־Mealy (ראו `investigation7`).')
w('  - ביטי שייכות בודדים.')
w('- **גבולות המקטעים נלקחו מעמודת segment שבקובץ.** הפרמטרים N_A ו־K שבקובץ שווים למקסימום שנצפה (ממצא G5 ב־`discrete_combinatorial_system/SEGMENTS.md`). לכן π היא חלוקה **נתונה**, והיא לא נגזרה כאן מחדש.')
w('- **מקטע S2** כולל רק שלוש רשומות. הבדיקות בו כמעט ריקות מתוכן.')
w('')
w('## 6. שחזור')
w('')
w('```')
w('cd investigation8_time_element')
w('python3 -I te_tests.py                      # unit tests, brute-force comparisons')
w('python3 -I te_run.py > results/run_output.txt')
w('python3 -I te_render.py && python3 -I te_check.py')
w('```')
w('')
w('## מקורות')
w('')
w('- Stevens, S. S. (1946). On the theory of scales of measurement. *Science* 103.')
w('- Krantz, Luce, Suppes, Tversky (1971). *Foundations of Measurement, Vol. I*. Academic Press.')
w('- Cover, T. M. (1973). Enumerative source encoding. *IEEE Trans. Information Theory* 19.')
w('- Rissanen, J. (1978). Modeling by shortest data description. *Automatica* 14.')
w('- Dershowitz & Reingold. *Calendrical Calculations* (Rata Die).')
w('- Edelsbrunner & Harer (2010). *Computational Topology*. AMS (סינון כפרמטר זמן).')

marked = '\n'.join(out) + '\n'
clean = re.sub(r'⟦([^|⟧]*)\|[^⟧]*⟧', r'\1', marked)
os.makedirs(os.path.join(HERE, 'results'), exist_ok=True)
open(os.path.join(HERE, 'results', 'REPORT_marked.md'), 'w', encoding='utf-8').write(marked)
open(os.path.join(HERE, 'REPORT.md'), 'w', encoding='utf-8').write(clean)
print('markers:', marked.count('⟦'))
