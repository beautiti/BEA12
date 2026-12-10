# איבר הזמן של המערכת הנצפית, S1–S11: זיהוי, הכרעה, נימוק והוכחה

- **קלט:** `stage2_colex_formal.csv`, כל המקטעים S1–S11, ⟦4,558|0_preparation.n_records|int⟧ רשומות. חתימת sha256: `fd6e00da249cae3b6180d43fc2f699ec4bda6b2554977912154485831871eb7e`.
- **קוד:** `te_run.py` מפיק את `results/time_element.json`. הדוח הזה נוצר ממנו על ידי `te_render.py`, ו־`te_check.py` מוודא שכל מספר בדוח זהה לערך ב־JSON.
- **כללי העבודה:** בלי מודל הסתברותי, בלי ערבוב ובלי דגימה. נקודות הייחוס הן ספירה מדויקת, עובדה אלגברית ואורך תיאור עם מחיר בחירה.
- **מעמד:** חקירה נפרדת. היא לא משנה את המפרט המוקפא של `investigation7` ולא מחליפה אותו.

## 1. ההכרעה

**איבר הזמן של המערכת הוא אובייקט בשתי שכבות.**

| שכבה | מהו איבר הזמן | סוג הסקאלה (Stevens) | הוכחה |
|---|---|---|---|
| נשא הזמן | מספר היום d ∈ ℤ (Rata Die). הקבוצה T ⊂ ℤ של ⟦4,558|0_preparation.n_records|int⟧ ימים היא שרשרת: סדר מלא וחזק | — | 3.1 |
| הזמן כפי שהוא פועל על **הערכים** (המצב במרחב הסימפלקס) | **אינדקס משטר סדור** π : T → {S1 < … < S11}: פונקציה מונוטונית על, כלומר חלוקה סדורה של השרשרת ל־⟦11|derived.n_segments|int⟧ קטעים. כל רשומה t שייכת למרחב D_π(t). בתוך משטר, אף שעון שנבדק לא מקצר את תיאור הערכים | **סדורה (אורדינלית)** | 3.2–3.4, 3.6–3.7 |
| הזמן כפי שהוא פועל על **עמודת הזמן עצמה** (מתי יש רשומה) | **שעון לוח זמנים** (שבוע, משבצת) עם ⟦3|3_time_column.weekly_best_k|int⟧ משטרי תדירות | **אינטרוול** (הפרשי ימים נושאים מידע) | 3.5 |

**בניסוח פורמלי:** המערכת היא מכפלה מעוותת (skew product). הבסיס הוא השרשרת (T, <) עם ההטלה המונוטונית π על שרשרת המשטרים. הסיב מעל t הוא המרחב `D_π(t) = C([N_A],6) × [K]`. הזמן **חיצוני** למצב: הוא לא קואורדינטה של (x, Abc). הוא משפיע על הערכים רק דרך בחירת הסיב, וזה דורש סדר בלבד.

ההכרעה כפי שהקוד חישב אותה: `value_time_scale = ordinal`, `time_column_scale = interval (schedule)`.

## 2. הקריטריונים להכרעה

| קריטריון | מה נדרש כדי להכריע "סדורה" | איפה נבדק |
|---|---|---|
| סוג הסקאלה (Stevens; Krantz ועמיתיו) | כל טענה על הערכים שנתמכת בנתונים נשמרת תחת **כל** העתקה עולה ממש של הזמן | 3.3 |
| זמן פנימי מול חיצוני | הזמן אינו רכיב של המצב, ומשפיע רק דרך הפרמטרים של המרחב | 3.2 |
| סינון (filtration) או אינדקס | האם המרחבים מקוננים לאורך הזמן. אם לא, הזמן אינו פרמטר סינון אלא אינדקס סדור | 3.4 |
| ראיה לסקאלה עשירה יותר | חוק שתלוי בהפרשי ימים, בלוח הזמנים או בלוח השנה, ומקצר את תיאור הערכים אחרי מחיר הבחירה | 3.6 |
| רגישות | השיטה מוצאת חוק שתול מכל שעון | 3.7 |
| חסכנות (MDL; Rissanen) | אם אין ראיה לסקאלה עשירה, בוחרים את הסקאלה המינימלית שמספיקה | 4 |

## 3. ההוכחה

### 3.1 נשא הזמן הוא מספר היום, והמזהה אינו זמן

- **המרה ובדיקה הפוכה:** ⟦0|0_preparation.roundtrip_errors|int⟧ שגיאות.
- **סדר חזק:** מספר הזוגות העוקבים שבהם d לא עולה ממש: ⟦0|0_preparation.strict_increase_violations|int⟧. מספר הימים הכפולים: ⟦0|0_preparation.duplicate_days|int⟧. לכן (T, <) היא שרשרת של ⟦4,558|0_preparation.n_records|int⟧ איברים.
- **טווח:** מיום ⟦718,678|0_preparation.day_first|int⟧ עד יום ⟦739,927|0_preparation.day_last|int⟧, טווח של ⟦21,249|0_preparation.day_span|int⟧ ימים.
- **המזהה id אינו קואורדינטת זמן:** הוא לא שומר על הסדר. יש ⟦1|0_preparation.n_id_inversions|int⟧ היפוך: ⟦9,934|0_preparation.id_inversions.0.id_before|int⟧ ב־⟦1999-08-24|0_preparation.id_inversions.0.date_before|raw⟧, ואחריו ⟦1,035|0_preparation.id_inversions.0.id_after|int⟧ ב־⟦1999-08-31|0_preparation.id_inversions.0.date_after|raw⟧.
- **רשומות שמוינו:** ⟦1|0_preparation.rows_resorted|int⟧, כי הששייה היא קבוצה ולסדר שלה בקובץ אין משמעות.

### 3.2 מפת המשטרים π היא פונקציית מדרגות מונוטונית של הסדר

- **π מונוטונית לא יורדת לאורך השרשרת:** כן.
- **כל מקטע הוא בלוק רציף אחד:** כן. מספר נקודות החיתוך: ⟦10|1_regime_map.n_regime_cuts|int⟧.
- **המקטעים הם בדיוק הריצות המקסימליות של פרמטרים קבועים (N_A, K):** מספר הריצות הוא ⟦11|1_regime_map.n_runs_of_constant_params|int⟧, וההתאמה מלאה: כן.
- **הזמן אינו רכיב של המצב.** המצב הוא (x, Abc). הזמן קובע רק את (N_A, K), כלומר את המרחב D_s. יש ⟦2|derived.n_segment_pairs_identical_space|int⟧ זוגות מקטעים עם מרחב זהה (S1–S3, S6–S8), שמובחנים זה מזה רק במיקומם בשרשרת.

| מקטע | רשומות | מתאריך | עד תאריך | N_A | K | \|D_s\| |
|---|---|---|---|---|---|---|
| S1 | ⟦170|0_preparation.segments.0.n|int⟧ | ⟦1968-09-03|0_preparation.segments.0.first|raw⟧ | ⟦1971-11-30|0_preparation.segments.0.last|raw⟧ | ⟦39|0_preparation.segments.0.N_A|int⟧ | ⟦39|0_preparation.segments.0.K|int⟧ | ⟦127,242,297|0_preparation.segments.0.space_size|int⟧ |
| S2 | ⟦3|0_preparation.segments.1.n|int⟧ | ⟦1971-12-07|0_preparation.segments.1.first|raw⟧ | ⟦1971-12-21|0_preparation.segments.1.last|raw⟧ | ⟦36|0_preparation.segments.1.N_A|int⟧ | ⟦8|0_preparation.segments.1.K|int⟧ | ⟦15,582,336|0_preparation.segments.1.space_size|int⟧ |
| S3 | ⟦521|0_preparation.segments.2.n|int⟧ | ⟦1972-01-04|0_preparation.segments.2.first|raw⟧ | ⟦1982-01-12|0_preparation.segments.2.last|raw⟧ | ⟦39|0_preparation.segments.2.N_A|int⟧ | ⟦39|0_preparation.segments.2.K|int⟧ | ⟦127,242,297|0_preparation.segments.2.space_size|int⟧ |
| S4 | ⟦230|0_preparation.segments.3.n|int⟧ | ⟦1982-01-19|0_preparation.segments.3.first|raw⟧ | ⟦1986-06-10|0_preparation.segments.3.last|raw⟧ | ⟦40|0_preparation.segments.3.N_A|int⟧ | ⟦40|0_preparation.segments.3.K|int⟧ | ⟦153,535,200|0_preparation.segments.3.space_size|int⟧ |
| S5 | ⟦230|0_preparation.segments.4.n|int⟧ | ⟦1986-06-17|0_preparation.segments.4.first|raw⟧ | ⟦1990-11-06|0_preparation.segments.4.last|raw⟧ | ⟦42|0_preparation.segments.4.N_A|int⟧ | ⟦42|0_preparation.segments.4.K|int⟧ | ⟦220,323,012|0_preparation.segments.4.space_size|int⟧ |
| S6 | ⟦147|0_preparation.segments.5.n|int⟧ | ⟦1990-11-13|0_preparation.segments.5.first|raw⟧ | ⟦1993-09-07|0_preparation.segments.5.last|raw⟧ | ⟦45|0_preparation.segments.5.N_A|int⟧ | ⟦45|0_preparation.segments.5.K|int⟧ | ⟦366,527,700|0_preparation.segments.5.space_size|int⟧ |
| S7 | ⟦354|0_preparation.segments.6.n|int⟧ | ⟦1993-09-14|0_preparation.segments.6.first|raw⟧ | ⟦2000-07-04|0_preparation.segments.6.last|raw⟧ | ⟦49|0_preparation.segments.6.N_A|int⟧ | ⟦49|0_preparation.segments.6.K|int⟧ | ⟦685,206,984|0_preparation.segments.6.space_size|int⟧ |
| S8 | ⟦384|0_preparation.segments.7.n|int⟧ | ⟦2000-07-08|0_preparation.segments.7.first|raw⟧ | ⟦2004-03-09|0_preparation.segments.7.last|raw⟧ | ⟦45|0_preparation.segments.7.N_A|int⟧ | ⟦45|0_preparation.segments.7.K|int⟧ | ⟦366,527,700|0_preparation.segments.7.space_size|int⟧ |
| S9 | ⟦549|0_preparation.segments.8.n|int⟧ | ⟦2004-03-12|0_preparation.segments.8.first|raw⟧ | ⟦2009-02-24|0_preparation.segments.8.last|raw⟧ | ⟦34|0_preparation.segments.8.N_A|int⟧ | ⟦10|0_preparation.segments.8.K|int⟧ | ⟦13,449,040|0_preparation.segments.8.space_size|int⟧ |
| S10 | ⟦221|0_preparation.segments.9.n|int⟧ | ⟦2009-02-28|0_preparation.segments.9.first|raw⟧ | ⟦2011-03-01|0_preparation.segments.9.last|raw⟧ | ⟦37|0_preparation.segments.9.N_A|int⟧ | ⟦8|0_preparation.segments.9.K|int⟧ | ⟦18,598,272|0_preparation.segments.9.space_size|int⟧ |
| S11 | ⟦1,749|0_preparation.segments.10.n|int⟧ | ⟦2011-03-05|0_preparation.segments.10.first|raw⟧ | ⟦2026-11-07|0_preparation.segments.10.last|raw⟧ | ⟦37|0_preparation.segments.10.N_A|int⟧ | ⟦7|0_preparation.segments.10.K|int⟧ | ⟦16,273,488|0_preparation.segments.10.space_size|int⟧ |

### 3.3 אינווריאנטיות תחת העתקה מונוטונית (המבחן של סוג הסקאלה)

**טענה.** לכל h : ℤ → ℝ עולה ממש, הסדר שמושרה על T לא משתנה. לכן גם החלוקה π לא משתנה. **הוכחה:** h שומרת על הסדר, ו־π מוגדרת רק דרך הסדר וערכי (N_A, K).

**אימות חישובי** על ארבע העתקות עולות של d:

| העתקה | עולה ממש | הסדר זהה | חלוקת המשטרים זהה | מספר ערכי פער שונים |
|---|---|---|---|---|
| identity | כן | כן | כן | ⟦15|2_monotone_invariance.transforms.0.distinct_gap_values|int⟧ |
| rank | כן | כן | כן | ⟦1|2_monotone_invariance.transforms.1.distinct_gap_values|int⟧ |
| square | כן | כן | כן | ⟦4,541|2_monotone_invariance.transforms.2.distinct_gap_values|int⟧ |
| cube | כן | כן | כן | ⟦4,557|2_monotone_invariance.transforms.3.distinct_gap_values|int⟧ |

**מה רואים בטבלה:** חלוקת המשטרים נשמרת תחת כל ההעתקות. מילת הפערים לא נשמרת: תחת העתקת הדירוג (rank) נשאר ערך פער אחד בלבד. כלומר, המידע שבהפרשי הימים הוא מידע מסקאלת אינטרוול, וסדר בלבד מוחק אותו.

### 3.4 המשטרים אינם סינון: הזמן כאן הוא אינדקס סדור, לא פרמטר סינון

| מעבר | פרמטרים לפני | פרמטרים אחרי | יחס בין המרחבים |
|---|---|---|---|
| S1→S2 | (⟦39|1_regime_map.transitions.0.frm_params.0|int⟧, ⟦39|1_regime_map.transitions.0.frm_params.1|int⟧) | (⟦36|1_regime_map.transitions.0.to_params.0|int⟧, ⟦8|1_regime_map.transitions.0.to_params.1|int⟧) | מצטמצם: המרחב הבא מוכל בקודם |
| S2→S3 | (⟦36|1_regime_map.transitions.1.frm_params.0|int⟧, ⟦8|1_regime_map.transitions.1.frm_params.1|int⟧) | (⟦39|1_regime_map.transitions.1.to_params.0|int⟧, ⟦39|1_regime_map.transitions.1.to_params.1|int⟧) | מתרחב: המרחב הקודם מוכל בבא |
| S3→S4 | (⟦39|1_regime_map.transitions.2.frm_params.0|int⟧, ⟦39|1_regime_map.transitions.2.frm_params.1|int⟧) | (⟦40|1_regime_map.transitions.2.to_params.0|int⟧, ⟦40|1_regime_map.transitions.2.to_params.1|int⟧) | מתרחב: המרחב הקודם מוכל בבא |
| S4→S5 | (⟦40|1_regime_map.transitions.3.frm_params.0|int⟧, ⟦40|1_regime_map.transitions.3.frm_params.1|int⟧) | (⟦42|1_regime_map.transitions.3.to_params.0|int⟧, ⟦42|1_regime_map.transitions.3.to_params.1|int⟧) | מתרחב: המרחב הקודם מוכל בבא |
| S5→S6 | (⟦42|1_regime_map.transitions.4.frm_params.0|int⟧, ⟦42|1_regime_map.transitions.4.frm_params.1|int⟧) | (⟦45|1_regime_map.transitions.4.to_params.0|int⟧, ⟦45|1_regime_map.transitions.4.to_params.1|int⟧) | מתרחב: המרחב הקודם מוכל בבא |
| S6→S7 | (⟦45|1_regime_map.transitions.5.frm_params.0|int⟧, ⟦45|1_regime_map.transitions.5.frm_params.1|int⟧) | (⟦49|1_regime_map.transitions.5.to_params.0|int⟧, ⟦49|1_regime_map.transitions.5.to_params.1|int⟧) | מתרחב: המרחב הקודם מוכל בבא |
| S7→S8 | (⟦49|1_regime_map.transitions.6.frm_params.0|int⟧, ⟦49|1_regime_map.transitions.6.frm_params.1|int⟧) | (⟦45|1_regime_map.transitions.6.to_params.0|int⟧, ⟦45|1_regime_map.transitions.6.to_params.1|int⟧) | מצטמצם: המרחב הבא מוכל בקודם |
| S8→S9 | (⟦45|1_regime_map.transitions.7.frm_params.0|int⟧, ⟦45|1_regime_map.transitions.7.frm_params.1|int⟧) | (⟦34|1_regime_map.transitions.7.to_params.0|int⟧, ⟦10|1_regime_map.transitions.7.to_params.1|int⟧) | מצטמצם: המרחב הבא מוכל בקודם |
| S9→S10 | (⟦34|1_regime_map.transitions.8.frm_params.0|int⟧, ⟦10|1_regime_map.transitions.8.frm_params.1|int⟧) | (⟦37|1_regime_map.transitions.8.to_params.0|int⟧, ⟦8|1_regime_map.transitions.8.to_params.1|int⟧) | לא בר־השוואה |
| S10→S11 | (⟦37|1_regime_map.transitions.9.frm_params.0|int⟧, ⟦8|1_regime_map.transitions.9.frm_params.1|int⟧) | (⟦37|1_regime_map.transitions.9.to_params.0|int⟧, ⟦7|1_regime_map.transitions.9.to_params.1|int⟧) | מצטמצם: המרחב הבא מוכל בקודם |

- **ספירה:** ⟦5|1_regime_map.n_grows|int⟧ מעברים מתרחבים, ⟦4|1_regime_map.n_shrinks|int⟧ מצטמצמים ו־⟦1|1_regime_map.n_incomparable|int⟧ לא ברי השוואה.
- **הסינון הארוך ביותר:** ⟦5|1_regime_map.longest_filtration_steps|int⟧ צעדים, מ־S2 עד S7. מכאן ואילך המרחבים מצטמצמים או לא ברי השוואה.
- **N_A מונוטוני לאורך הזמן:** לא.
- **המסקנה:** הזמן אינו פרמטר של סינון (כמו בהומולוגיה מתמידה) על פני כל התקופה. הוא אינדקס סדור של סדרת מרחבים.

### 3.5 עמודת הזמן לבדה: לוח זמנים, כלומר מידע מסקאלת אינטרוול

- **מילת הפערים:** ⟦15|derived.gap_alphabet_size|int⟧ ערכי פער שונים על פני כל הקובץ.
- **מילת הספירות השבועית:** מספר הרשומות בכל שבוע שמתחיל ביום שני, באורך ⟦3,036|3_time_column.weekly_word_length|int⟧ שבועות. החלוקה האופטימלית המדויקת (תכנון דינמי, עד ⟦12|3_time_column.kmax|int⟧ בלוקים) בוחרת **⟦3|3_time_column.weekly_best_k|int⟧ בלוקים**, וחוסכת ⟦2851.3|3_time_column.weekly_saving_bits|f1⟧ ביטים לעומת בלוק אחד.

| בלוק | משבוע | עד שבוע | שבועות | ספירות: רשומות בשבוע → מספר שבועות |
|---|---|---|---|---|
| א | ⟦1968-09-02|3_time_column.weekly_blocks.0.from_monday|raw⟧ | ⟦2000-07-02|3_time_column.weekly_blocks.0.to_sunday|raw⟧ | ⟦1,661|3_time_column.weekly_blocks.0.weeks|int⟧ | `0`→⟦9|3_time_column.weekly_blocks.0.counts.0|int⟧, `1`→⟦1,650|3_time_column.weekly_blocks.0.counts.1|int⟧, `2`→⟦2|3_time_column.weekly_blocks.0.counts.2|int⟧ |
| ב | ⟦2000-07-03|3_time_column.weekly_blocks.1.from_monday|raw⟧ | ⟦2017-03-19|3_time_column.weekly_blocks.1.to_sunday|raw⟧ | ⟦872|3_time_column.weekly_blocks.1.weeks|int⟧ | `1`→⟦3|3_time_column.weekly_blocks.1.counts.1|int⟧, `2`→⟦810|3_time_column.weekly_blocks.1.counts.2|int⟧, `3`→⟦59|3_time_column.weekly_blocks.1.counts.3|int⟧ |
| ג | ⟦2017-03-20|3_time_column.weekly_blocks.2.from_monday|raw⟧ | ⟦2026-11-08|3_time_column.weekly_blocks.2.to_sunday|raw⟧ | ⟦503|3_time_column.weekly_blocks.2.weeks|int⟧ | `0`→⟦10|3_time_column.weekly_blocks.2.counts.0|int⟧, `1`→⟦8|3_time_column.weekly_blocks.2.counts.1|int⟧, `2`→⟦359|3_time_column.weekly_blocks.2.counts.2|int⟧, `3`→⟦126|3_time_column.weekly_blocks.2.counts.3|int⟧ |

- **חיתוך בשבוע של ⟦2000-07-03|3_time_column.weekly_cuts.0.monday|raw⟧:** **חופף בדיוק לתחילת S8**.
- **חיתוך בשבוע של ⟦2017-03-20|3_time_column.weekly_cuts.1.monday|raw⟧:** לא חופף לגבול מקטע. הגבול הקרוב ביותר הוא תחילת S11, במרחק ⟦316|3_time_column.weekly_cuts.1.distance_weeks|int⟧ שבועות.

**מילת ימי השבוע** (יום בשבוע של כל רשומה): החלוקה האופטימלית בוחרת ⟦6|3_time_column.weekday_best_k|int⟧ בלוקים, וחוסכת ⟦1248.9|3_time_column.weekday_saving_bits|f1⟧ ביטים.

| בלוק | מתאריך | עד תאריך | רשומות | ימים קנוניים | רשומות מחוץ לימים הקנוניים |
|---|---|---|---|---|---|
| א | ⟦1968-09-03|3_time_column.weekday_blocks.0.first|raw⟧ | ⟦1985-09-10|3_time_column.weekday_blocks.0.last|raw⟧ | ⟦886|3_time_column.weekday_blocks.0.records|int⟧ | שלישי | ⟦1|3_time_column.weekday_blocks.0.off_canonical_records|int⟧ |
| ב | ⟦1985-09-19|3_time_column.weekday_blocks.1.first|raw⟧ | ⟦2000-07-04|3_time_column.weekday_blocks.1.last|raw⟧ | ⟦769|3_time_column.weekday_blocks.1.records|int⟧ | שלישי | ⟦67|3_time_column.weekday_blocks.1.off_canonical_records|int⟧ |
| ג | ⟦2000-07-08|3_time_column.weekday_blocks.2.first|raw⟧ | ⟦2004-01-06|3_time_column.weekday_blocks.2.last|raw⟧ | ⟦366|3_time_column.weekday_blocks.2.records|int⟧ | שלישי, שבת | ⟦11|3_time_column.weekday_blocks.2.off_canonical_records|int⟧ |
| ד | ⟦2004-01-09|3_time_column.weekday_blocks.3.first|raw⟧ | ⟦2004-03-12|3_time_column.weekday_blocks.3.last|raw⟧ | ⟦19|3_time_column.weekday_blocks.3.records|int⟧ | שלישי, שישי | ⟦0|3_time_column.weekday_blocks.3.off_canonical_records|int⟧ |
| ה | ⟦2004-03-16|3_time_column.weekday_blocks.4.first|raw⟧ | ⟦2017-06-13|3_time_column.weekday_blocks.4.last|raw⟧ | ⟦1,442|3_time_column.weekday_blocks.4.records|int⟧ | שלישי, שבת | ⟦129|3_time_column.weekday_blocks.4.off_canonical_records|int⟧ |
| ו | ⟦2017-06-15|3_time_column.weekday_blocks.5.first|raw⟧ | ⟦2026-11-07|3_time_column.weekday_blocks.5.last|raw⟧ | ⟦1,076|3_time_column.weekday_blocks.5.records|int⟧ | שלישי, שבת | ⟦177|3_time_column.weekday_blocks.5.off_canonical_records|int⟧ |

- **גבולות מקטע שהם גם חיתוך בלוח הזמנים:** S8. ⟦9|3_time_column.n_segment_starts_not_schedule_cuts|int⟧ מתוך ⟦10|3_time_column.n_segment_starts|int⟧ גבולות המקטע אינם שינוי בלוח הזמנים.
- **המסקנה:** לעמודת הזמן יש מבנה מסקאלת אינטרוול (לוח זמנים שבועי שמשתנה). החלוקה שלו שונה מחלוקת המשטרים של הערכים. החיתוך המשותף היחיד הוא תחילת S8.

### 3.6 הערכים מול כל השעונים, בתוך כל מקטע

- **ההיטלים:** x1, x2, x3, x4, x5, x6, abc, sum, odd_count, sum_parity.
- **תכונות הזמן (⟦33|derived.n_features|int⟧):** פער מהרשומה הקודמת, `d mod m` ו־`t mod m` לכל `m = 2..14`, משבצת בשבוע, זוגיות השבוע, חודש, יום בחודש, שנה, וזיכרון של צעד אחד.
- **הייחוס:** התיאור הטוב ביותר **בלי זמן**, כלומר הקצר מבין קוד הספירה האחיד n·log2|A| והקוד המנייתי (Cover). חוק זמן נחשב רק אם הוא קצר משניהם.
- **החוק:** קוד מנייתי נפרד לכל מחלקת זמן. מחלקות הזמן ידועות, כי עמודת הזמן נתונה.
- **מחיר הבחירה:** τ = log2(⟦3,960|4_values_vs_clocks.n_tried|int⟧) = ⟦11.951|4_values_vs_clocks.tau_bits|f3⟧ ביטים. כאן ⟦3,960|4_values_vs_clocks.n_tried|int⟧ הוא מספר כל הבדיקות: ⟦3,630|4_values_vs_clocks.n_segment_tests|int⟧ בתוך מקטעים ועוד ⟦330|4_values_vs_clocks.n_pooled_tests|int⟧ מאוחדות.

| שעון | בדיקות | חיוביות אחרי τ | הרווח הגולמי הגבוה ביותר | איפה |
|---|---|---|---|---|
| ש1 ימים | ⟦1,680|4_values_vs_clocks.by_clock.C1_days.tests|int⟧ | ⟦0|4_values_vs_clocks.by_clock.C1_days.positive|int⟧ | ⟦0.415|4_values_vs_clocks.by_clock.C1_days.max_raw_gain|f3⟧ | S2/sum_parity/d_mod_2 |
| ש2 אירועים (סדר) | ⟦1,680|4_values_vs_clocks.by_clock.C2_events.tests|int⟧ | ⟦0|4_values_vs_clocks.by_clock.C2_events.positive|int⟧ | ⟦8.082|4_values_vs_clocks.by_clock.C2_events.max_raw_gain|f3⟧ | S1/abc/memory1 |
| ש3 לוח זמנים | ⟦240|4_values_vs_clocks.by_clock.C3_schedule.tests|int⟧ | ⟦0|4_values_vs_clocks.by_clock.C3_schedule.positive|int⟧ | ⟦1.039|4_values_vs_clocks.by_clock.C3_schedule.max_raw_gain|f3⟧ | S5/sum/slot_in_week |
| ש5 לוח שנה | ⟦360|4_values_vs_clocks.by_clock.C5_calendar.tests|int⟧ | ⟦0|4_values_vs_clocks.by_clock.C5_calendar.positive|int⟧ | ⟦5.106|4_values_vs_clocks.by_clock.C5_calendar.max_raw_gain|f3⟧ | S4/sum_parity/year |

| מקטע | רשומות | בדיקות | חיוביות | הרווח הגולמי הגבוה ביותר | היטל/תכונה |
|---|---|---|---|---|---|
| S1 | ⟦170|4_values_vs_clocks.per_segment.0.n|int⟧ | ⟦330|4_values_vs_clocks.per_segment.0.tests|int⟧ | ⟦0|4_values_vs_clocks.per_segment.0.positive|int⟧ | ⟦8.082|4_values_vs_clocks.per_segment.0.max_raw_gain|f3⟧ | abc/memory1 |
| S2 | ⟦3|4_values_vs_clocks.per_segment.1.n|int⟧ | ⟦330|4_values_vs_clocks.per_segment.1.tests|int⟧ | ⟦0|4_values_vs_clocks.per_segment.1.positive|int⟧ | ⟦0.415|4_values_vs_clocks.per_segment.1.max_raw_gain|f3⟧ | sum_parity/d_mod_2 |
| S3 | ⟦521|4_values_vs_clocks.per_segment.2.n|int⟧ | ⟦330|4_values_vs_clocks.per_segment.2.tests|int⟧ | ⟦0|4_values_vs_clocks.per_segment.2.positive|int⟧ | ⟦0.000|4_values_vs_clocks.per_segment.2.max_raw_gain|f3⟧ | x1/d_mod_7 |
| S4 | ⟦230|4_values_vs_clocks.per_segment.3.n|int⟧ | ⟦330|4_values_vs_clocks.per_segment.3.tests|int⟧ | ⟦0|4_values_vs_clocks.per_segment.3.positive|int⟧ | ⟦5.106|4_values_vs_clocks.per_segment.3.max_raw_gain|f3⟧ | sum_parity/year |
| S5 | ⟦230|4_values_vs_clocks.per_segment.4.n|int⟧ | ⟦330|4_values_vs_clocks.per_segment.4.tests|int⟧ | ⟦0|4_values_vs_clocks.per_segment.4.positive|int⟧ | ⟦1.039|4_values_vs_clocks.per_segment.4.max_raw_gain|f3⟧ | sum/slot_in_week |
| S6 | ⟦147|4_values_vs_clocks.per_segment.5.n|int⟧ | ⟦330|4_values_vs_clocks.per_segment.5.tests|int⟧ | ⟦0|4_values_vs_clocks.per_segment.5.positive|int⟧ | ⟦0.341|4_values_vs_clocks.per_segment.5.max_raw_gain|f3⟧ | abc/d_mod_13 |
| S7 | ⟦354|4_values_vs_clocks.per_segment.6.n|int⟧ | ⟦330|4_values_vs_clocks.per_segment.6.tests|int⟧ | ⟦0|4_values_vs_clocks.per_segment.6.positive|int⟧ | ⟦0.000|4_values_vs_clocks.per_segment.6.max_raw_gain|f3⟧ | x1/slot_in_week |
| S8 | ⟦384|4_values_vs_clocks.per_segment.7.n|int⟧ | ⟦330|4_values_vs_clocks.per_segment.7.tests|int⟧ | ⟦0|4_values_vs_clocks.per_segment.7.positive|int⟧ | ⟦-2.311|4_values_vs_clocks.per_segment.7.max_raw_gain|f3⟧ | abc/memory1 |
| S9 | ⟦549|4_values_vs_clocks.per_segment.8.n|int⟧ | ⟦330|4_values_vs_clocks.per_segment.8.tests|int⟧ | ⟦0|4_values_vs_clocks.per_segment.8.positive|int⟧ | ⟦-7.077|4_values_vs_clocks.per_segment.8.max_raw_gain|f3⟧ | sum_parity/t_mod_2 |
| S10 | ⟦221|4_values_vs_clocks.per_segment.9.n|int⟧ | ⟦330|4_values_vs_clocks.per_segment.9.tests|int⟧ | ⟦0|4_values_vs_clocks.per_segment.9.positive|int⟧ | ⟦-4.394|4_values_vs_clocks.per_segment.9.max_raw_gain|f3⟧ | sum_parity/memory1 |
| S11 | ⟦1,749|4_values_vs_clocks.per_segment.10.n|int⟧ | ⟦330|4_values_vs_clocks.per_segment.10.tests|int⟧ | ⟦0|4_values_vs_clocks.per_segment.10.positive|int⟧ | ⟦-4.276|4_values_vs_clocks.per_segment.10.max_raw_gain|f3⟧ | sum_parity/slot_in_week |

- **סך הבדיקות החיוביות:** ⟦0|4_values_vs_clocks.n_positive|int⟧. בשעונים המטריים (ימים, לוח זמנים, לוח שנה): ⟦0|4_values_vs_clocks.n_positive_metric_clocks|int⟧ מתוך ⟦2,280|derived.n_tests_metric_clocks|int⟧. בשעון האירועים: ⟦0|4_values_vs_clocks.n_positive_event_clock|int⟧ מתוך ⟦1,680|derived.n_tests_event_clock|int⟧.
- **הרווח הגולמי הגבוה ביותר בכל הבדיקות:** ⟦8.082|4_values_vs_clocks.max_raw_gain|f3⟧ ביטים. זה קטן מ־τ ב־⟦3.869|derived.tau_minus_max_raw_gain|f3⟧ ביטים.

**תיקון שיטתי שנעשה במהלך העבודה, ומדווח כאן במלואו.** בריצה הראשונה הייחוס היה הקוד המנייתי לבדו. ריצה כזו נותנת ⟦76|4_values_vs_clocks.artifact_of_first_reference.n_positive_enumerative_only|int⟧ בדיקות "חיוביות", כולן בהיטל abc, ורק במקטעים S1, S3, S4, S5, S6, S7, S8, שבהם K = N_A. הסיבה: בהיטל שכמעט אחיד על א"ב גדול, הקוד המנייתי ארוך מקוד הספירה האחיד, וזה קרה ב־⟦76|4_values_vs_clocks.artifact_of_first_reference.n_where_enumerative_exceeds_uniform|int⟧ מתוך ⟦76|4_values_vs_clocks.artifact_of_first_reference.n_positive_enumerative_only|int⟧ המקרים. החוקים "ניצחו" ייחוס מנופח. מול קוד הספירה האחיד, החוק הטוב ביותר מבין המקרים האלה קצר ממנו ב־⟦8.082|derived.artifact_best_saving_vs_uniform|f3⟧ ביטים בלבד, פחות מ־τ. הייחוס הנכון הוא התיאור הטוב ביותר בלי זמן, וזה הייחוס שבטבלאות.

### 3.7 אימות: השיטה מוצאת חוק שתול מכל שעון

- **מה נעשה:** על אותה T בדיוק, ובמקטעים S3 (משטר שבועי) ו־S11 (יותר מרשומה אחת בשבוע), נשתל חוק דטרמיניסטי: טבלה קבועה מתכונת הזמן לערך, או מעבר קבוע מהערך הקודם.
- **איך נבחרו הרשומות השתולות:** לפי תוכן הרשומה, `(13·sum(x) + x1) mod den < num`. הבחירה לא תלויה במיקום בזמן, ולכן לא יוצרת מחזוריות באף שעון.
- **קריטריון הזיהוי:** הרווח של התכונה השתולה עולה על τ.

| מקטע | היטל | תכונה | השיעור הקטן ביותר שזוהה, ברצף משתילה מלאה |
|---|---|---|---|
| S3 | abc | gap_prev | לא ישים: מחלקה אחת מכסה `90%` מהרשומות או יותר |
| S3 | abc | d_mod_5 | ⟦0.25|5_validation.rows.1.smallest_fraction_found_contiguously|raw⟧ |
| S3 | abc | t_mod_3 | ⟦0.25|5_validation.rows.2.smallest_fraction_found_contiguously|raw⟧ |
| S3 | abc | slot_in_week | לא ישים: מחלקה אחת מכסה `90%` מהרשומות או יותר |
| S3 | abc | month | ⟦0.25|5_validation.rows.4.smallest_fraction_found_contiguously|raw⟧ |
| S3 | abc | memory1 | ⟦0.25|5_validation.rows.5.smallest_fraction_found_contiguously|raw⟧ |
| S3 | x1 | gap_prev | לא ישים: מחלקה אחת מכסה `90%` מהרשומות או יותר |
| S3 | x1 | d_mod_5 | ⟦0.5|5_validation.rows.7.smallest_fraction_found_contiguously|raw⟧ |
| S3 | x1 | t_mod_3 | ⟦0.5|5_validation.rows.8.smallest_fraction_found_contiguously|raw⟧ |
| S3 | x1 | slot_in_week | לא ישים: מחלקה אחת מכסה `90%` מהרשומות או יותר |
| S3 | x1 | month | ⟦0.5|5_validation.rows.10.smallest_fraction_found_contiguously|raw⟧ |
| S3 | x1 | memory1 | ⟦0.5|5_validation.rows.11.smallest_fraction_found_contiguously|raw⟧ |
| S11 | abc | gap_prev | ⟦0.25|5_validation.rows.12.smallest_fraction_found_contiguously|raw⟧ |
| S11 | abc | d_mod_5 | ⟦0.25|5_validation.rows.13.smallest_fraction_found_contiguously|raw⟧ |
| S11 | abc | t_mod_3 | ⟦0.1|5_validation.rows.14.smallest_fraction_found_contiguously|raw⟧ |
| S11 | abc | slot_in_week | ⟦0.1|5_validation.rows.15.smallest_fraction_found_contiguously|raw⟧ |
| S11 | abc | month | ⟦0.25|5_validation.rows.16.smallest_fraction_found_contiguously|raw⟧ |
| S11 | abc | memory1 | ⟦0.25|5_validation.rows.17.smallest_fraction_found_contiguously|raw⟧ |
| S11 | x1 | gap_prev | ⟦0.25|5_validation.rows.18.smallest_fraction_found_contiguously|raw⟧ |
| S11 | x1 | d_mod_5 | ⟦0.25|5_validation.rows.19.smallest_fraction_found_contiguously|raw⟧ |
| S11 | x1 | t_mod_3 | ⟦0.25|5_validation.rows.20.smallest_fraction_found_contiguously|raw⟧ |
| S11 | x1 | slot_in_week | ⟦0.25|5_validation.rows.21.smallest_fraction_found_contiguously|raw⟧ |
| S11 | x1 | month | ⟦0.25|5_validation.rows.22.smallest_fraction_found_contiguously|raw⟧ |
| S11 | x1 | memory1 | ⟦0.25|5_validation.rows.23.smallest_fraction_found_contiguously|raw⟧ |

- **תוצאה:** ⟦20|5_validation.n_found_at_full|int⟧ מתוך ⟦20|5_validation.n_applicable|int⟧ החוקים הישימים זוהו בשתילה מלאה. הרגישות נעה בין ⟦10|derived.validation_sensitivity_best_pct|int⟧% ל־⟦50|derived.validation_sensitivity_worst_pct|int⟧% מהרשומות.
- **המשמעות:** "אין מידע" בסעיף `3.6` אינו חוסר רגישות. חוק זמן שמתקיים ברבע מהרשומות או יותר היה מתגלה.

### 3.8 המצב המלא כמעט אינו חוזר

- **מצבים (x, Abc) שחוזרים בתוך מקטע:** ⟦1|6_state_repetition.total_repeated_states|int⟧. **ששיות x שחוזרות:** ⟦3|6_state_repetition.total_repeated_x|int⟧.
- **המשמעות:** חוק מעבר מהצורה "המצב הבא כפונקציה של הנוכחי" כמעט לא ניתן לבדיקה ברמת המצב המלא. לכן הבדיקה נעשתה על היטלים, שבהם ערכים כן חוזרים.

## 4. נימוק ההכרעה: שרשרת ההסקה

1. **(3.1)** הזמן הוא שרשרת T ⊂ ℤ. המזהה אינו זמן.
2. **(3.2)** הערכים תלויים בזמן רק דרך π, שהיא פונקציית מדרגות מונוטונית של הסדר. הזמן חיצוני למצב.
3. **(3.3)** π וכל מה שנגזר ממנה נשמרים תחת כל העתקה עולה ממש. לכן **סקאלה סדורה מספיקה** לכל מה שהזמן עושה לערכים דרך המשטרים.
4. **(3.6 + 3.7)** כדי להצדיק סקאלה עשירה יותר (אינטרוול), צריך חוק שתלוי בהפרשי ימים, בלוח הזמנים או בלוח השנה, ומקצר את תיאור הערכים. נמצאו ⟦0|4_values_vs_clocks.n_positive_metric_clocks|int⟧ כאלה מתוך ⟦2,280|derived.n_tests_metric_clocks|int⟧ בדיקות, בשיטה שמזהה חוק שתול ב־⟦10|derived.validation_sensitivity_best_pct|int⟧%–⟦50|derived.validation_sensitivity_worst_pct|int⟧% מהרשומות. **אין ראיה לסקאלה עשירה יותר עבור הערכים.**
5. **(חסכנות)** לפי Stevens ו־MDL, בוחרים את הסקאלה המינימלית שמספיקה. **לכן, עבור הערכים, הזמן הוא סקאלה סדורה.** יתרה מזו: גם הסדר בתוך מקטע לא קיצר אף תיאור (⟦0|4_values_vs_clocks.n_positive_event_clock|int⟧ חיוביות מתוך ⟦1,680|derived.n_tests_event_clock|int⟧ בשעון האירועים). לכן, ביחס למחלקות שנבדקו, התפקיד של הזמן לגבי הערכים מצטמצם לשרשרת המשטרים.
6. **(3.4)** המרחבים לא מקוננים לאורך כל התקופה. לכן הזמן אינו פרמטר סינון, אלא אינדקס סדור של סדרת מרחבים.
7. **(3.5)** לעמודת הזמן עצמה יש מבנה מסקאלת אינטרוול (לוח זמנים), שתחת העתקת הדירוג נמחק. המבנה הזה נפרד מחלוקת הערכים: רק גבול S8 משותף לשתיהן. **המידע המטרי של הזמן קיים, אבל הוא מידע על מתי יש רשומה, לא על מה יש בה.**

## 5. גבולות ההכרעה, ומה לא נבדק

- **ההכרעה יחסית למחלקות שנבדקו.** לפי Kolmogorov ו־Chaitin, אי אפשר להוכיח שאין שום תיאור קצר.
- **מה לא נבדק:**
  - חוקים על המצב המלא דרך פעולות מבניות: סריג, `AGL(1,p)`, μ.
  - צירופים של כמה היטלים יחד.
  - זיכרון ארוך מצעד אחד.
  - אוטומטים ו־Mealy (ראו `investigation7`).
  - ביטי שייכות בודדים.
- **גבולות המקטעים נלקחו מעמודת segment שבקובץ.** הפרמטרים N_A ו־K שבקובץ שווים למקסימום שנצפה (ממצא G5 ב־`discrete_combinatorial_system/SEGMENTS.md`). לכן π היא חלוקה **נתונה**, והיא לא נגזרה כאן מחדש.
- **מקטע S2** כולל רק שלוש רשומות. הבדיקות בו כמעט ריקות מתוכן.

## 6. שחזור

```
cd investigation8_time_element
python3 -I te_tests.py                      # unit tests, brute-force comparisons
python3 -I te_run.py > results/run_output.txt
python3 -I te_render.py && python3 -I te_check.py
```

## מקורות

- Stevens, S. S. (1946). On the theory of scales of measurement. *Science* 103.
- Krantz, Luce, Suppes, Tversky (1971). *Foundations of Measurement, Vol. I*. Academic Press.
- Cover, T. M. (1973). Enumerative source encoding. *IEEE Trans. Information Theory* 19.
- Rissanen, J. (1978). Modeling by shortest data description. *Automatica* 14.
- Dershowitz & Reingold. *Calendrical Calculations* (Rata Die).
- Edelsbrunner & Harer (2010). *Computational Topology*. AMS (סינון כפרמטר זמן).
