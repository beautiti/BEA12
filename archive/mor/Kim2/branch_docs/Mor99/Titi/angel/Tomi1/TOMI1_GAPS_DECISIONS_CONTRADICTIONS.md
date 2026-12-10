# הפערים, ההכרעות והסתירות של המערכת S1–S11, ואיך איפסתי אותם בפועל — Tomi1

**מי כתב:** Tomi1 (סוכן 1). **ענף:** Titi (ריפו Mor99). **תיקייה:** angel/Tomi1. **עובר לסוכן 2** יחד עם `TOMI1_REPORT_POSITIVE.md`.

**הצהרה:** "אני, Tomi1, מציין במפורש שהבנתי: קודם וידאתי אם ההעתקות שנשללו על S11 נשללות גם עבור המערכת כולה S1–S11 (חלק ג), ורק אחר כך ביצעתי את ההמלצות להעתקות שברשימה, 3א.1–3א.3 ו־3ב.1–3ב.5 (חלק ד). הקוד והתוצאות של כל אימות ושל כל העתקה מתועדים כאן (נספח א). מידע בשפת הסטטיסטיקה וההסתברות אינני מתעד ואינני פותח."

**מקרא המקורות** זהה לזה שבראש הדוח החיובי ([U19], ‏[U18], ‏[U01], ‏[U02] = unified_units/02_GAP_UNITS_v2.md בקומיט c3aa0fd, ‏[U08], ‏[SU], ‏[SL], ‏[TE], ‏[CL], ‏[DATA], ‏[T1-Ck]).

---

## חלק א: איך איפסתי — כללי ההכרעה
1. **סדר קדימות בין מקורות** (כפי שנקבע במאגר, [SU] ראש המסמך): המילים של המשתמשת → החוזים שלה → מסמכי הסיכום → דוחות החקירות. כשמקורות סותרים, המקור הגבוה גובר, והסתירה מתועדת.
2. **הכרעה בחישוב מדויק** כשהשאלה ניתנת לחישוב על [DATA]: אריתמטיקה שלמה ורציונלית, שדות סופיים, מנייה ממצה, זיווג דו־צדדי. בלי דגימה ובלי אקראיות. **לכל מבחן הורצה בקרה חיובית שתולה, והמבחן זיהה אותה.**
3. **משפט הצמצום:** אם F הוא חוק אחד (אותה צורה ואותם פרמטרים) על כל S1–S11, הצמצום שלו לרצף S11 הוא חוק באותה משפחה על S11. לכן שלילה על S11 גוררת שלילה גלובלית. המשפט **אינו** חל על (א) חוקים שהפרמטרים שלהם משתנים לפי משטר, (ב) חוקים שמתאפסים בפערים. לשני המקרים האלה הרצתי חישוב ישיר.
4. **משפט המונוטוניות:** סתירה לתלות פונקציונלית (שני מעברים עם אותו מפתח ופלט שונה) נשמרת בכל הרחבה של הנתונים.
5. **הפרדת שפות:** הכרעות במאגר שנשענו על ערבוב, תמורות כקבוצת ייחוס או מדדים הסתברותיים — הוצאו מהתיעוד לפי תוספת ההבהרה, ולא שימשו להכרעה.

---

## חלק ב: הכרעות וסתירות לפי שמונת הנושאים

### 1. מרחב המצבים, דרגת colex, חבורת הסימטריה ℤ₂×ℤ₂
| # | הסתירה / הפער | איך אופס | מעמד |
|---|---|---|---|
| G1.1 | **‏C נפרד מ־x (חוק 3 של המשתמשת; [U18] 3א.2) מול "ABC מצטרף כאיבר שמיני" (FRAMEWORK; ‏[SU] §3)** | ‏Ψ = (Φ, j) חח"ע על כל D ([U01] §4). לכן המכפלה D = Δ × [7] (שני רכיבים נפרדים) והמפה (m, j) הן **שני קידודים של אותו מרחב**. רק Φ לבדה (בלי j) היא מנה שמאבדת מידע. **הכרעה:** המצב הקנוני הוא הזוג (x, C), כחוקים 2–3; ‏(m, j) הוא קידוד שקול; מבחנים על m לבדו הם מבחנים על מנה. ביצעתי את המבחנים הנפרדים (חלק ד, 3א.2) | אופס |
| G1.2 | **חוזה 2026.3 "disjoint_from_x / Abc ∉ x" ([CL] C006) מול 294 רשומות ב־S11 עם C ∈ x ([CL] X001)** | חישוב C1 על כל S1–S11: ב־7 המשטרים שבהם K = N_A (‏S1, ‏S3–S8) ‏**C ∉ x בכל 2,036 הרשומות**; ב־4 המשטרים שבהם K < N_A (‏S2, ‏S9, ‏S10, ‏S11) ‏C ∈ x מתרחש (1/95/54/294). **הכרעה:** ההפרדה (C ∉ x) היא חוק של משטרי סוג I; ב־S11 (סוג II) C נלקח ממאגר נפרד {1..7}, והחוק הוא R ≥ C (‏C ∉ {R,T,Y}) | אופס בחישוב (C1) |
| G1.3 | **"Aut ≅ ℤ₂×ℤ₂" (תיעוד ישן) מול Aut(Δ,≤) = {id}** | ‏ℤ₂×ℤ₂ = ⟨μx, μK⟩ היא חבורת העתקות שנוצרת מאנטי־אוטומורפיזם (μx הופך סדר) ומשיקוף של C. היא **אינה** Aut של הסדר ([U01] §3). בנוסף, חישוב C4: בסוג II ‏ℤ₂×ℤ₂ שומרת את המרחב; בסוג I רק האלכסון μx·μK שומר אותו (ℤ₂) | אופס (C4) |
| G1.4 | **‏z ו־rank כמאפיין מול עקרון 9 / ENC (אינווריאנטיות לקידוד)** | חישוב C5: דרגת colex אינה תלויה ב־N (C([N],6) הוא רישא של colex), ולכן היא הקידוד האחיד של x בכל S1–S11; רק z תלוי ב־K. **הכרעה:** colex הוא קידוד קנוני (אטלס), לא מאפיין. מבחנים על אובייקטים שאינם תלויים בקידוד (תמורות של איברים, תמורות קואורדינטות, j) בוצעו (חלק ד, 3ב.5) | אופס |
| G1.5 | **36Δ₇ מול 31Δ₆ × {1..7} כייצוג קנוני** | שני קידודים של אותן 16,273,488 נקודות ([U01] §4, ‏CORRECTIONS #4). לפי G1.1, המכפלה תואמת את חוקי המשתמשת; 36Δ₇ עם j שקול | אופס |
| G1.6 | **מוסכמת E3: ‏R ≥ C מול R > C** ([SU] §9 #4) | חוק R ≥ C מתקיים ב־1,749/1,749 (S11) וב־221/221 (S10), ונשבר ב־S9 (547/549). השוויון R = C מתרחש ב־S11 (נכלל ב־294 רשומות C ∈ x). **הכרעה:** R ≥ C (עם שוויון) הוא החוק הנכון של S10–S11 | אופס (C1) |
| G1.7 | **שתי מערכות ספים (המפרט / R1) ל־E2–E7** | לפי חוק 2 של המשתמשת, החסמים המתמטיים k ≤ x_k ≤ 31+k **מגדירים** את המרחב; הטווחים הנצפים הם תיאור של המסלול, לא אילוץ על המרחב. **הכרעה:** אף מערכת ספים אינה חלק מהגדרת D; ‏E3 ו־E5 הם חוקים אמפיריים של S11 (סוג III, [U19]); ‏E2, E4, E6, E7 הם ספים | הוכרע לפי חוקי המשתמשת |

### 2. השעונים המחזוריים
| # | הסתירה / הפער | איך אופס | מעמד |
|---|---|---|---|
| G2.1 | **מוסכמת φ:** ראשון = 0 (S001) מול שלישי = 0 או ימים מ־2011-03-01 בקבצים ישנים | ההבדל הוא הזזה בקבוע ב־ℤ/7. חוק הפאזה φ_{n+1} = φ_n + h (mod 7) אינווריאנטי להזזה. **הכרעה:** S001 (ראשון = 0) | אופס |
| G2.2 | **ימי חמישי: הזזת חג (C002) מול "תוספת עונתית" (T001)** | חוק 1 של המשתמשת: "חמישי לסירוגין" — חמישי הוא **משבצת של לוח הזמנים**, לא הזזה. חישוב C2: חמישי ב־2012 (16), אפס ב־2013–2016, ו־12–17 בכל שנה 2017–2026. **הכרעה:** חמישי הוא רכיב של חוק הזמן; **פתוח:** כלל הסירוגין המדויק | אופס חלקית |
| G2.3 | **הזמן: רכיב של המצב (D2) מול קלט (SYSTEM_MODEL §2.3)** | במכפלה מעוותת Θ(b,x) = (θ(b), T_b(x)) שני הניסוחים נכונים: (φ,h) קואורדינטות של X ומתקדמים בחוק משלהם θ. לפי סדר הקדימות D2 גובר ([SU] §9 #1) | אופס |

### 3. איפוס הפערים
| # | הסתירה / הפער | איך אופס | מעמד |
|---|---|---|---|
| G3.1 | **"בדיוק 5 פערים" ([U18] 3א.1, ‏[U19] IV.6) מול חוזה C003: 7 מעברי פער (t = 1000, 1001, 1049, 1394, 1585, 1586, 1668)** | חישוב C2: יש 7 מעברים עם h ≥ 7; שניים מהם עם h = 7 בדיוק (2020-04-25→05-02, 2025-06-21→06-28), וחמשת האחרים עם h > 7. **הכרעה:** לפי C003 (חוזה של המשתמשת, קדימות גבוהה) — 7 מעברי איפוס, **8 בלוקים**: 1,001 / 1 / 48 / 345 / 191 / 1 / 82 / 80 רשומות. "5" הוא מספר המעברים עם h > 7 | אופס בחישוב (C2) |
| G3.2 | **כל המבחנים רצו ברצף אחד, בלי איפוס** ([U18] 3א.1) | הרצתי LCG, ‏QCG, ‏GF(2), אפיני על m (ℚ, ‏GF(7), ‏GF(37)) ו־Berlekamp–Massey על C בכל בלוק בנפרד (חלק ד, 3א.1). כולם נשללים בכל 6 הבלוקים עם ≥ 6 רשומות | אופס (C3, C6) |
| G3.3 | **מתמר Mealy שמתאפס ל־q₀ בכל בלוק** | **לא אופס.** אין פותר SAT בסביבה, והתקנה מ־PyPI נחסמה. מה שידוע: תעודת k = 13 על 1,400 הצעדים הראשונים כוללת את בלוק 1 (1,000 מעברים) ועוד, ולכן **אינה** חלה ישירות על בלוק 1 לבדו | פתוח |
| G3.4 | **שני בלוקים בני רשומה אחת** (2020-04-25, 2025-06-21) | אין בהם מעבר; כל חוק עם איפוס פועל בהם באופן ריק. מתועד | עובדה |
| G3.5 | **מחוץ ל־S11:** ב־S1–S7 ‏h = 7 הוא המרווח הנומינלי (שלישי בלבד) | C003 מוגדר על S11. לכן ההגדרה "פער = h ≥ 7" **אינה** עוברת כמו שהיא ל־S1–S7; שם פער הוא h > 7 (14, 21 וכו'). **פתוח:** הגדרה אחידה של פער לכל המשטרים — מוצעת: h גדול מהמרווח הנומינלי של המשטר | פתוח (הוגדרה הצעה) |

### 4. איפוס המערכת
| # | הסתירה / הפער | איך אופס | מעמד |
|---|---|---|---|
| G4.1 | **תחילת R9 ב־2011-03-03 מול הרשומה הראשונה ב־2011-03-05** | "03.03.2011" היא תווית גבול בין רשומות; הרשומה 2233 (2011-03-01) עם C = 8 שייכת ל־S10 ([U01] §1) | אופס |
| G4.2 | **גבולות המקטעים "נתונים" מעמודת segment ו־(N_A, K) = המקסימום הנצפה** ([TE] §5) | המקטעים הם בדיוק הריצות המקסימליות של (N_A, K) קבוע (11 ריצות, התאמה מלאה, [TE] §3.2). **פתוח:** גזירה של (N_A, K) שאינה מהמקסימום הנצפה | פתוח חלקית |

### 5–6. הפלט והקלט
| # | הסתירה / הפער | איך אופס | מעמד |
|---|---|---|---|
| G5.1 | **‏C כפלט של מתמר (T4) מול C כאיבר של המצב (D2)** | במתמר Mealy על המצב המלא, C הוא גם רכיב מצב וגם סמל פלט. אין סתירה | אופס |
| G5.2 | **מרחב בסיס {שלישי, שבת} בלבד** נדחה (232 רשומות בימים אחרים) | חוק 1 כולל חמישי והזזות לפי הלוח העברי; 232 הרשומות הן חלק מהקלט (added 144 + replaced 88) | אופס |
| G5.3 | **"232 = 232" (הקפאות ΔC = 0 מול רשומות חריגות)** | רק 22 אינדקסים משותפים ([U01] ב.2 NP3). **הכרעה:** שני המספרים שווים במקרה; אין ביניהם התאמה ברמת הרשומה | אופס |
| G5.4 | **חוק הזמן כחוק (בדיקה T0: האם התאריך הבא נקבע מהנוכחי ומהלוח)** | **לא אופס.** חסר כלל הסירוגין של חמישי וכלל ההזזות לפי חג (22 מתוך 68 הזזות בלי מועד סמוך, [U19] V.2) | פתוח |

### 7. הסגירות
| # | הסתירה / הפער | איך אופס | מעמד |
|---|---|---|---|
| G7.1 | **‏Ω_S = 14,821,216 (חוזה 2026.2)** — אין מקור במאגר; ‏|{j ≤ 3}| = 16,263,286 | לא נמצא מקור. **לא אופס**; לא משמש | פתוח |
| G7.2 | **‏M_t ≥ 51,965** — מקור לא ידוע | לא נמצא מקור. **לא אופס** | פתוח |
| G7.3 | **"Abc ∉ x" כסגירות של D** | ראה G1.2 | אופס |

### 8. ההתרחבות
| # | הסתירה / הפער | איך אופס | מעמד |
|---|---|---|---|
| G8.1 | **האם המרחבים מקוננים לאורך הזמן** | לא: 5 מרחיבים, 4 מצמצמים, 1 לא בר השוואה ([TE] §3.4). הזמן הוא אינדקס סדור של סדרת מרחבים | אופס |
| G8.2 | **"K = 49 עד 2004, 7 מ־2012" ([SU] §6) מול טבלת המקטעים** | טבלת המקטעים מדויקת: K = 49 רק ב־S7 (1993-09-14..2000-07-04); ‏S8 ‏K = 45; ‏S9 ‏K = 10; ‏S10 ‏K = 8; ‏S11 ‏K = 7 מ־2011-03-05. **הכרעה:** הטבלה ([TE] §3.2) גוברת על הטקסט המודבק | אופס |
| G8.3 | **ספירות המשטרים בטקסט "ארגז הכלים" (2,045 / 851 / 1,662) ו־z בטווח 1,270–45,600** | אינן תואמות את הנתונים ([U02] §6). **הכרעה:** הנתונים גוברים | אופס |

### סתירות שהוצאו מהתיעוד לפי תוספת ההבהרה
- **הכרעות הצימוד לזמן Θ (A / B / C / NOT A, גרסאות v2–v6, ‏MASTER, ‏comparison):** נשענות על כללי ספירה מול ערבוב או מול הזזות מעגליות של תוויות. לפי תוספת ההבהרה הן אינן מתועדות. מה שנשאר בשפה הנדרשת: 4 קונוסים ו־2 הפרדות בתעודת LP מדויקת (P155 בדוח החיובי). **פתוח:** הכרעה גאומטרית־אלגברית טהורה על Θ.

---

## חלק ג: האם ההעתקות שנשללו על S11 נשללות גם עבור S1–S11
| # | ההעתקה (רשימת המשתמשת) | שיטה | תוצאה עבור S1–S11 |
|---|---|---|---|
| 1 | מתמר Mealy על C, ‏k ≤ 13 [תעודה], ‏14–17 [פותר] | משפט הצמצום. התעודה נבדקה גם בלי שבירת סימטריה, כלומר לכל מצב התחלה ([U08] §2–4) | **נשלל** לכל מתמר גלובלי שאינו מתאפס. **לא כוסה:** מתמר שמתאפס בפערים או שמחליף טבלה בגבול משטר (חישוב ישיר לא בוצע — אין פותר SAT) |
| 2 | ‏LCG בכל מודולוס, ‏QCG בכל מודולוס > 2, על z ועל rank | **חישוב ישיר** על כל מקטע (z המותאם משטר) | **נשלל בכל מקטע** S1, ‏S3–S11: ‏gcd = 1, ‏G₂ = 2. ‏S2 (3 רשומות) אינו ניתן להכרעה |
| 3 | ‏GF(2): ליניארי או אפיני על ביטי z | **חישוב ישיר**, b = אורך הביטים של |D_s| − 1 (24–30) | **נשלל בכל מקטע**: 0 ביטי פלט עקביים |
| 4 | אפיני על m מעל ℚ, ‏GF(7), ‏GF(37) | **חישוב ישיר** על כל מקטע (m מוגדר עם N_A של המשטר); ב־S11 גם לפי 9 מחלקות ימים ו־3 מחלקות cls | **נשלל בכל מקטע ובכל מחלקה**: 0/8 |
| 5 | פונקציית תועלת (argmax) על N_J1 | משפט הצמצום (מחזור העדפות ב־S11 הוא מחזור בכל המערכת) | **נשלל** לכל פונקציית תועלת גלובלית |
| 6 | 12 כללי בחירה בתוך הסיב | צמצום + מונוטוניות | **נשלל** לכל כלל גלובלי |
| 7 | מפתחות לוח מחזוריים | מונוטוניות + **חישוב ישיר** למפתח (יום→יום, ‏h, ‏C_n) | **נשלל**: ‏225/360 מפתחות סותרים ב־S1–S11 |
| 8 | ‏id mod q, ‏q ∈ {2,3,7,14,49}, לבד או עם C_n | **חישוב ישיר** על כל המעברים בתוך המקטעים | **נשלל**: לבד — כל q מפתחות סותרים; עם C_n — ‏98/98, ‏143/147, ‏316/333, ‏539/620, ‏811/1,521 |
| 9 | המונים (233 מצבים) כמצב חבוי | מונוטוניות | **נשלל** לכל מונה גלובלי מאותה הגדרה |

**הערה על ההיקף:** בכל השורות 2–4, החישוב הישיר מכסה גם את המקרה שבו הפרמטרים משתנים לפי משטר (כל מקטע נבדק בנפרד).

---

## חלק ד: ביצוע ההמלצות (3א.1–3א.3, ‏3ב.1–3ב.5)
| המלצה | מה בוצע | תוצאה | פער שנשאר |
|---|---|---|---|
| **3א.1 העתקות שמתאפסות בכל פער** | בכל בלוק E_valid עם ≥ 6 רשומות: LCG, ‏QCG, ‏GF(2) על 24 ביטים, אפיני על m (ℚ, ‏GF(7), ‏GF(37)), ‏BM מעל GF(7) על C | בכל 6 הבלוקים: gcd = 1, ‏G₂ = 2 בלי פתרון ל־M > 2, ‏0/24, ‏0/8, ‏L = ⌈n/2⌉ | מתמר Mealy עם איפוס (G3.3) |
| **3א.2 ‏C בנפרד מ־x** | ‏BM מעל GF(p) על C בכל מקטע; תמורה של [N_A] על x (מבחן זיווג מדויק); אפיני על x (ℚ, ‏GF(37)); אפיני על g (ℚ); תמורת קואורדינטות של g | ‏L = ⌈n/2⌉ בכל מקטע; אין תמורה באף מקטע (כל קבוצות המועמדים ריקות); 0/6, ‏0/7; אין תמורת קואורדינטות | — |
| **3א.3 ‏F^{h_n}** | ‏C: כל 5,040 התמורות F ∈ S₇; ‏x: כל 1,332 ההעתקות F ∈ AGL(1,37); ‏F ∈ S₃₇: תנאי הכרחי (ρ = F³ על h = 3, ‏ρ = F⁴ על h = 4); ‏F אפינית mod M על z ועל rank לכל h | מקסימום 293/1,748 (C); ‏0/1,748 (x, AGL); ‏ρ אינה קיימת ⇒ F ∈ S₃₇ אינה קיימת; ‏gcd = 1 לכל h ∈ {2,3,4,5} | ‏F^h במשפחות אחרות (פולינומי, סריג) |
| **3ב.1 מכפלה מעוותת T_b** | לכל מצב בסיס b (9 מחלקות יום עם ≥ 10 מעברים; 3 מחלקות cls): תמורה של [37] על x, אפיני על m (ℚ), תמורה ב־S₈ על m | אין באף מחלקה | מחלקות עם פחות מ־10 מעברים לא הוכרעו (מעט אילוצים) |
| **3ב.2 ‏x_{n+1} = T_{C_n}(x_n)** | לכל c ∈ {1..7} (236–265 מעברים): אותם שלושה מבחנים | אין באף c | — |
| **3ב.3 ‏Unrank → תמורה → Rank, תלוי לוח** | לכל מפתח (מחלקת יום, ‏cls, ‏C_n), 28 מחלקות עם 12–123 מעברים: תמורה של {1..37}, תמורה ב־S₈ על m, אפיני על m | אין באף מחלקה | מחלקות קטנות |
| **3ב.4 שני משטרי בסיס על 4,558 השורות** | הבחנה בין סוג I (K = N_A) לסוג II (K < N_A); LCG/QCG/GF(2)/אפיני בכל מקטע (חלק ג); תמורה אחת של [49] לכל סוג, על x ועל x ∪ {C} | שני הסוגים מוגדרים במדויק (G1.2); אין תמורה באף סוג | — |
| **3ב.5 אובייקטים שאינם תלויים בקידוד** | תמורות איברים וקואורדינטות (למעלה); ‏j_{n+1} כפונקציה של (j_n, לוח) ושל (j_n, C_n, לוח) | אינה פונקציה (S11: ‏30/47, ‏89/168; ‏S1–S11: ‏89/130, ‏368/743) | פאות כמפתח עם לוח לא נבדקו מחדש (ב־[U01] §10: אינן פונקציה) |

---

## חלק ה: פערים שנשארו פתוחים (לא אופסו)
1. **הצורה הסגורה של רכיב ה־x של חוק המעבר T, וכלל הבחירה g** ([U02] §1).
2. **מתמר Mealy עם איפוס בפערים או לפי משטר** (G3.3) — דורש פותר SAT.
3. **כלל הסירוגין של חמישי וכלל ההזזות לפי חג** (G2.2, ‏G5.4).
4. **הגדרה אחידה של "פער" לכל המשטרים** (G3.5).
5. **‏Ω_S = 14,821,216 ו־51,965** — בלי מקור (G7.1, ‏G7.2).
6. **הכרעה גאומטרית־אלגברית טהורה על הצימוד לזמן Θ.**
7. **משפחות שלא נבדקו:** זיכרון מסדר 3 על C עם קלט לוח (S004); פולינומים ממעלה 4–5; פעולות סריג עם פרמטר; ‏z_n = G(id_n) כפולינום ב־id; רצף Weyl.
8. **מחלקות לוח עם פחות מ־10 מעברים** במבחני 3ב.1–3ב.3.
9. **קומיטים שלא נדחפו** אינם נגישים בסשן הזה.

---

## נספח א: הקוד והתוצאות של כל חישוב
כל הקבצים נמצאים גם ב־`angel/Tomi1/computations/`. הנתונים: [DATA] (sha256 fd6e00da249cae3b6180d43fc2f699ec4bda6b2554977912154485831871eb7e) ו־[U06T] לתוויות cls של S11. הרצה: `python3 -I <script> ...` (הנתיבים בכל קובץ פלט).

**הערה על בקרה ב־C3:** הבקרה הראשונה (רקורסיה עם הפולינום x³ − 3x² − 2x − 6) החזירה L = 2: לפולינום יש שורש 2 מעל GF(7), ולכן הוא מתפרק, וערכי ההתחלה שנבחרו נמצאים בתת־מרחב אינווריאנטי מסדר 2 (בדיקת שורשים: [2]). זו אינה תקלה במימוש. הבקרה השנייה (x³ − 3, אי־פריק מעל GF(7)) החזירה L = 3 כנדרש.

### c1_segments.py
```python
# tomi1 computation C1: per-segment structural facts on S1-S11 (4,558 rows)
import csv,sys,datetime
from collections import Counter,defaultdict
rows=list(csv.DictReader(open(sys.argv[1])))
rows.sort(key=lambda r:r['date'])
seg=defaultdict(list)
for r in rows: seg[r['segment']].append(r)
print("total",len(rows))
for s in sorted(seg,key=lambda k:int(k[1:])):
    R=seg[s]; NA={r['N_A'] for r in R}; K={r['K'] for r in R}
    xs=[[int(r[c]) for c in 'QWERTy'] for r in R]; C=[int(r['Abc']) for r in R]
    inc=sum(all(x[i]<x[i+1] for i in range(5)) for x in xs)
    cin=sum(c in x for x,c in zip(xs,C))
    mx=[max(x[i] for x in xs) for i in range(6)]; mn=[min(x[i] for x in xs) for i in range(6)]
    j=Counter(sum(v<c for v in x) for x,c in zip(xs,C))
    RgeC=sum(x[3]>=c for x,c in zip(xs,C))
    ids=[int(r['id']) for r in R]
    print(s,len(R),"NA",NA,"K",K,"incr",inc,"C_in_x",cin,"Cmin",min(C),"Cmax",max(C),"xmin",mn,"xmax",mx,"j",dict(sorted(j.items())),"R>=C",RgeC,"dates",R[0]['date'],R[-1]['date'])
```
**פלט (`c1_out.txt`):**
```
total 4558
S1 170 NA {'39'} K {'39'} incr 170 C_in_x 0 Cmin 1 Cmax 39 xmin [1, 2, 5, 7, 11, 17] xmax [24, 28, 31, 37, 38, 39] j {0: 20, 1: 26, 2: 27, 3: 21, 4: 27, 5: 32, 6: 17} R>=C 94 dates 1968-09-03 1971-11-30
S2 3 NA {'36'} K {'8'} incr 3 C_in_x 1 Cmin 1 Cmax 8 xmin [2, 16, 21, 24, 28, 34] xmax [22, 23, 28, 32, 34, 36] j {0: 2, 1: 1} R>=C 3 dates 1971-12-07 1971-12-21
S3 521 NA {'39'} K {'39'} incr 521 C_in_x 0 Cmin 1 Cmax 39 xmin [1, 2, 3, 6, 10, 16] xmax [22, 32, 33, 37, 38, 39] j {0: 85, 1: 73, 2: 80, 3: 64, 4: 62, 5: 85, 6: 72} R>=C 302 dates 1972-01-04 1982-01-12
S4 230 NA {'40'} K {'40'} incr 229 C_in_x 0 Cmin 1 Cmax 40 xmin [1, 2, 5, 10, 12, 21] xmax [25, 33, 36, 38, 39, 40] j {0: 28, 1: 30, 2: 30, 3: 33, 4: 42, 5: 35, 6: 32} R>=C 121 dates 1982-01-19 1986-06-10
S5 230 NA {'42'} K {'42'} incr 230 C_in_x 0 Cmin 1 Cmax 42 xmin [1, 3, 4, 7, 13, 16] xmax [31, 33, 36, 40, 41, 42] j {0: 40, 1: 28, 2: 25, 3: 35, 4: 34, 5: 39, 6: 29} R>=C 128 dates 1986-06-17 1990-11-06
S6 147 NA {'45'} K {'45'} incr 147 C_in_x 0 Cmin 1 Cmax 45 xmin [1, 3, 4, 9, 12, 17] xmax [22, 29, 37, 43, 44, 45] j {0: 22, 1: 16, 2: 17, 3: 26, 4: 16, 5: 25, 6: 25} R>=C 81 dates 1990-11-13 1993-09-07
S7 354 NA {'49'} K {'49'} incr 354 C_in_x 0 Cmin 1 Cmax 49 xmin [1, 2, 4, 7, 15, 20] xmax [29, 37, 44, 46, 48, 49] j {0: 42, 1: 55, 2: 58, 3: 48, 4: 50, 5: 43, 6: 58} R>=C 203 dates 1993-09-14 2000-07-04
S8 384 NA {'45'} K {'45'} incr 384 C_in_x 0 Cmin 1 Cmax 45 xmin [1, 2, 3, 8, 10, 16] xmax [25, 37, 38, 40, 44, 45] j {0: 51, 1: 42, 2: 53, 3: 68, 4: 58, 5: 54, 6: 58} R>=C 214 dates 2000-07-08 2004-03-09
S9 549 NA {'34'} K {'10'} incr 549 C_in_x 95 Cmin 1 Cmax 10 xmin [1, 2, 3, 5, 7, 13] xmax [20, 28, 29, 32, 33, 34] j {0: 232, 1: 179, 2: 108, 3: 28, 4: 2} R>=C 547 dates 2004-03-12 2009-02-24
S10 221 NA {'37'} K {'8'} incr 221 C_in_x 54 Cmin 1 Cmax 8 xmin [1, 2, 4, 7, 10, 14] xmax [21, 27, 31, 35, 36, 37] j {0: 134, 1: 69, 2: 17, 3: 1} R>=C 221 dates 2009-02-28 2011-03-01
S11 1749 NA {'37'} K {'7'} incr 1749 C_in_x 294 Cmin 1 Cmax 7 xmin [1, 2, 3, 4, 7, 11] xmax [24, 32, 34, 35, 36, 37] j {0: 1073, 1: 526, 2: 126, 3: 24} R>=C 1749 dates 2011-03-05 2026-11-07
```

### c2_time.py
```python
# tomi1 computation C2: time layer facts on S1-S11, gaps>=7 and E_valid blocks
import csv,sys,datetime
from collections import Counter,defaultdict
rows=list(csv.DictReader(open(sys.argv[1]))); rows.sort(key=lambda r:r['date'])
D=lambda s:datetime.date.fromisoformat(s)
wd=['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
seg=defaultdict(list)
for r in rows: seg[r['segment']].append(r)
# gaps across whole file
allg=[(rows[i-1]['date'],rows[i]['date'],(D(rows[i]['date'])-D(rows[i-1]['date'])).days,rows[i-1]['segment'],rows[i]['segment']) for i in range(1,len(rows))]
print("h values whole file:",dict(sorted(Counter(g[2] for g in allg).items())))
for s in sorted(seg,key=lambda k:int(k[1:])):
    R=seg[s]; w=Counter(wd[D(r['date']).weekday()] for r in R)
    g=[(D(R[i]['date'])-D(R[i-1]['date'])).days for i in range(1,len(R))]
    big=[(R[i-1]['date'],R[i]['date'],g[i-1],R[i-1]['id'],R[i]['id']) for i in range(1,len(R)) if g[i-1]>=7]
    ids=[int(r['id']) for r in R]; cont=all(ids[i]==ids[i-1]+1 for i in range(1,len(ids)))
    print(s,"weekdays",dict(w),"h",dict(sorted(Counter(g).items())),"id_contiguous",cont,"n_gaps>=7",len(big))
    if s=='S11':
        for b in big: print("  S11 gap>=7:",b)
        # blocks
        cuts=[0]+[i for i in range(1,len(R)) if g[i-1]>=7]+[len(R)]
        for a,b in zip(cuts,cuts[1:]): print("  block",R[a]['date'],R[b-1]['date'],"records",b-a,"transitions",b-a-1,"ids",R[a]['id'],R[b-1]['id'])
        th=Counter(D(r['date']).year for r in R if D(r['date']).weekday()==3)
        print("  Thursday per year:",dict(sorted(th.items())))
```
**פלט (`c2_out.txt`):**
```
h values whole file: {2: 449, 3: 1279, 4: 1092, 5: 99, 6: 21, 7: 1560, 8: 20, 9: 25, 11: 1, 12: 1, 13: 1, 14: 5, 21: 2, 33: 1, 39: 1}
S1 weekdays {'Tue': 170} h {7: 169} id_contiguous False n_gaps>=7 169
S2 weekdays {'Tue': 3} h {7: 2} id_contiguous True n_gaps>=7 2
S3 weekdays {'Tue': 521} h {7: 518, 14: 1, 21: 1} id_contiguous False n_gaps>=7 520
S4 weekdays {'Tue': 222, 'Fri': 1, 'Thu': 4, 'Wed': 1, 'Mon': 2} h {3: 1, 4: 1, 5: 1, 6: 2, 7: 220, 8: 2, 9: 1, 14: 1} id_contiguous False n_gaps>=7 224
S5 weekdays {'Tue': 213, 'Thu': 9, 'Wed': 6, 'Mon': 2} h {2: 1, 5: 5, 6: 6, 7: 204, 8: 8, 9: 4, 12: 1} id_contiguous False n_gaps>=7 217
S6 weekdays {'Tue': 135, 'Wed': 6, 'Mon': 1, 'Thu': 5} h {5: 3, 6: 6, 7: 128, 8: 4, 9: 4, 14: 1} id_contiguous False n_gaps>=7 137
S7 weekdays {'Tue': 323, 'Thu': 23, 'Wed': 7, 'Mon': 1} h {5: 14, 6: 7, 7: 309, 8: 6, 9: 15, 13: 1, 14: 1} id_contiguous False n_gaps>=7 332
S8 weekdays {'Sat': 177, 'Tue': 187, 'Sun': 3, 'Fri': 11, 'Wed': 5, 'Thu': 1} h {2: 5, 3: 188, 4: 186, 5: 3, 7: 1} id_contiguous True n_gaps>=7 1
S9 weekdays {'Fri': 6, 'Tue': 246, 'Sat': 246, 'Wed': 12, 'Sun': 4, 'Thu': 34, 'Mon': 1} h {2: 72, 3: 250, 4: 218, 5: 6, 7: 2} id_contiguous True n_gaps>=7 2
S10 weekdays {'Sat': 102, 'Tue': 101, 'Thu': 11, 'Wed': 4, 'Sun': 3} h {2: 25, 3: 102, 4: 90, 5: 3} id_contiguous True n_gaps>=7 0
S11 weekdays {'Sat': 757, 'Tue': 760, 'Wed': 21, 'Sun': 37, 'Thu': 164, 'Mon': 9, 'Fri': 1} h {2: 346, 3: 737, 4: 594, 5: 64, 7: 2, 9: 1, 11: 1, 21: 1, 33: 1, 39: 1} id_contiguous True n_gaps>=7 7
  S11 gap>=7: ('2020-03-17', '2020-04-25', 39, '3234', '3235')
  S11 gap>=7: ('2020-04-25', '2020-05-02', 7, '3235', '3236')
  S11 gap>=7: ('2020-09-17', '2020-10-20', 33, '3283', '3284')
  S11 gap>=7: ('2023-10-03', '2023-10-24', 21, '3628', '3629')
  S11 gap>=7: ('2025-06-12', '2025-06-21', 9, '3819', '3820')
  S11 gap>=7: ('2025-06-21', '2025-06-28', 7, '3820', '3821')
  S11 gap>=7: ('2026-02-24', '2026-03-07', 11, '3902', '3903')
  block 2011-03-05 2020-03-17 records 1001 transitions 1000 ids 2234 3234
  block 2020-04-25 2020-04-25 records 1 transitions 0 ids 3235 3235
  block 2020-05-02 2020-09-17 records 48 transitions 47 ids 3236 3283
  block 2020-10-20 2023-10-03 records 345 transitions 344 ids 3284 3628
  block 2023-10-24 2025-06-12 records 191 transitions 190 ids 3629 3819
  block 2025-06-21 2025-06-21 records 1 transitions 0 ids 3820 3820
  block 2025-06-28 2026-02-24 records 82 transitions 81 ids 3821 3902
  block 2026-03-07 2026-11-07 records 80 transitions 79 ids 3903 3982
  Thursday per year: {2012: 16, 2017: 12, 2018: 14, 2019: 15, 2020: 13, 2021: 16, 2022: 16, 2023: 16, 2024: 15, 2025: 17, 2026: 14}
```

### c3_lcg_bm.py
```python
# tomi1 computation C3:
#  (a) LCG modulus recovery z_{n+1} = a z_n + c (mod M): M must divide every
#      d_n = t_{n+2} t_n - t_{n+1}^2, t_n = z_{n+1}-z_n. gcd = 1 => no M > 1.
#      Run per segment S1..S11 (regime-adapted z = K*rank+(Abc-1) from the csv) and
#      per E_valid block of S11 (C003: reset at every transition with h >= 7).
#      Same for rank_colex.
#  (b) Berlekamp-Massey over GF(7) on c_n = C_n - 1 (S11 whole and per block).
import csv,sys,datetime
from math import gcd
from collections import defaultdict
rows=list(csv.DictReader(open(sys.argv[1]))); rows.sort(key=lambda r:r['date'])
D=lambda s:datetime.date.fromisoformat(s)
def lcg_gcd(z):
    t=[z[i+1]-z[i] for i in range(len(z)-1)]
    g=0
    for i in range(len(t)-2): g=gcd(g,t[i+2]*t[i]-t[i+1]**2)
    return g, max(0,len(t)-2)
def bm(s,p):
    C=[1];B=[1];L=0;m=1;b=1
    for n in range(len(s)):
        d=s[n]
        for i in range(1,L+1): d=(d+C[i]*s[n-i])%p
        if d==0: m+=1; continue
        T=C[:]; coef=d*pow(b,p-2,p)%p
        C=C+[0]*(len(B)+m-len(C))
        for i in range(len(B)): C[i+m]=(C[i+m]-coef*B[i])%p
        if 2*L<=n: L=n+1-L; B=T; b=d; m=1
        else: m+=1
    return L
seg=defaultdict(list)
for r in rows: seg[r['segment']].append(r)
print("== (a) LCG gcd per segment: segment, records, #determinants, gcd(z), gcd(rank)")
for s in sorted(seg,key=lambda k:int(k[1:])):
    R=seg[s]; z=[int(r['z=K*rank+d']) for r in R]; rk=[int(r['rank']) for r in R]
    gz,nz=lcg_gcd(z); gr,_=lcg_gcd(rk)
    print(s,len(R),nz,gz,gr)
R=seg['S11']; h=[(D(R[i]['date'])-D(R[i-1]['date'])).days for i in range(1,len(R))]
cuts=[0]+[i for i in range(1,len(R)) if h[i-1]>=7]+[len(R)]
print("== (a') LCG gcd per S11 E_valid block (C003): start,end,records,#det,gcd(z),gcd(rank)")
for a,b in zip(cuts,cuts[1:]):
    B=R[a:b]; z=[int(r['z=K*rank+d']) for r in B]; rk=[int(r['rank']) for r in B]
    gz,nz=lcg_gcd(z); gr,_=lcg_gcd(rk)
    print(B[0]['date'],B[-1]['date'],len(B),nz,gz if nz else 'n/a',gr if nz else 'n/a')
print("== (b) Berlekamp-Massey over GF(7) on C-1: segment/block, length, linear complexity L")
c=[int(r['Abc'])-1 for r in R]
print("S11 whole",len(c),bm(c,7))
for a,b in zip(cuts,cuts[1:]):
    if b-a>1: print("block",R[a]['date'],b-a,bm(c[a:b],7))
# control: planted order-3 recurrence over GF(7) must give L=3
ctl=[1,5,2]
for i in range(1746): ctl.append((3*ctl[-1]+2*ctl[-2]+6*ctl[-3])%7)
print("control planted order-3 recurrence, L =",bm(ctl,7))
# controls (added): irreducible x^3-3 over GF(7): s_n = 3 s_{n-3}; expect L=3
ctl=[1,5,2]
for i in range(1746): ctl.append((3*ctl[-3])%7)
print("control2 planted s_n=3s_{n-3} over GF(7) (x^3-3 irreducible), L =",bm(ctl,7))
# planted mixed-length: first 1000 by recurrence, then free C-1 values -> L should jump
# LCG control: z_{n+1} = 12345 z_n + 678 mod 1000003, 200 terms; gcd must be multiple of 1000003
z=[42]
for i in range(199): z.append((12345*z[-1]+678)%1000003)
g,_=lcg_gcd(z); print("control LCG mod 1000003: gcd =",g,"divisible:",g%1000003==0)
```
**פלט (`c3_out.txt`):**
```
== (a) LCG gcd per segment: segment, records, #determinants, gcd(z), gcd(rank)
S1 170 167 1 1
S2 3 0 0 0
S3 521 518 1 1
S4 230 227 1 1
S5 230 227 1 1
S6 147 144 1 1
S7 354 351 1 1
S8 384 381 1 1
S9 549 546 1 1
S10 221 218 1 1
S11 1749 1746 1 1
== (a') LCG gcd per S11 E_valid block (C003): start,end,records,#det,gcd(z),gcd(rank)
2011-03-05 2020-03-17 1001 998 1 1
2020-04-25 2020-04-25 1 0 n/a n/a
2020-05-02 2020-09-17 48 45 1 1
2020-10-20 2023-10-03 345 342 1 1
2023-10-24 2025-06-12 191 188 1 1
2025-06-21 2025-06-21 1 0 n/a n/a
2025-06-28 2026-02-24 82 79 1 1
2026-03-07 2026-11-07 80 77 1 1
== (b) Berlekamp-Massey over GF(7) on C-1: segment/block, length, linear complexity L
S11 whole 1749 875
block 2011-03-05 1001 501
block 2020-05-02 48 24
block 2020-10-20 345 173
block 2023-10-24 191 96
block 2025-06-28 82 41
block 2026-03-07 80 41
control planted order-3 recurrence, L = 2
control planted order-3 recurrence, L = 2
control2 planted s_n=3s_{n-3} over GF(7) (x^3-3 irreducible), L = 3
control LCG mod 1000003: gcd = 1000003 divisible: True
```

### c4_symmetry.py
```python
# tomi1 computation C4: Z2xZ2 = <mu_x, mu_K> on the two regime types.
# Type I (K = N_A): space D_I(N) = {(x,C): x in C([N],6), C in [N], C not in x}.
# Type II (K < N_A): space D_II = C([N],6) x [K] (product).
# mu_x(x) = N+1 - x (reversed), mu_K(C) = K+1-C.
from math import comb
from itertools import combinations
def check(N,K,typeI,limit=None):
    tot=0; inv_x=inv_k=inv_j=0
    for x in combinations(range(1,N+1),6):
        mx=set(N+1-v for v in x)
        for C in range(1,K+1):
            if typeI and C in x: continue
            tot+=1
            mC=K+1-C
            # image under mu_x alone: (mx, C); under mu_K alone: (x, mC); joint: (mx, mC)
            if not typeI or C not in mx: inv_x+=1
            if not typeI or mC not in x: inv_k+=1
            if not typeI or mC not in mx: inv_j+=1
    return tot,inv_x,inv_k,inv_j
for N in (39,40,42,45,49):
    print("type I N=K=",N,"|D_I| =",comb(N,6)*(N-6),"= 7*C(N,7) =",7*comb(N,7))
print("exhaustive N=K=12 (type I):",check(12,12,True))
print("exhaustive N=12,K=5 (type II):",check(12,5,False))
print("exhaustive N=K=39 (type I, S1/S3):",check(39,39,True))
```
**פלט (`c4_out.txt`):**
```
type I N=K= 39 |D_I| = 107666559 = 7*C(N,7) = 107666559
type I N=K= 40 |D_I| = 130504920 = 7*C(N,7) = 130504920
type I N=K= 42 |D_I| = 188848296 = 7*C(N,7) = 188848296
type I N=K= 45 |D_I| = 317657340 = 7*C(N,7) = 317657340
type I N=K= 49 |D_I| = 601304088 = 7*C(N,7) = 601304088
exhaustive N=K=12 (type I): (5544, 2520, 2520, 5544)
exhaustive N=12,K=5 (type II): (4620, 4620, 4620, 4620)
exhaustive N=K=39 (type I, S1/S3): (107666559, 91102473, 91102473, 107666559)
```

### c5_colex.py
```python
# tomi1 computation C5: colex rank is ambient-independent; check on all 4,558 rows
import csv,sys
from math import comb
rows=list(csv.DictReader(open(sys.argv[1])))
ok_formula=ok_bound=ok_z=0
for r in rows:
    x=sorted(int(r[c]) for c in 'QWERTy'); N=int(r['N_A']); K=int(r['K']); C=int(r['Abc'])
    rk=sum(comb(x[k]-1,k+1) for k in range(6))
    ok_formula+= rk==int(r['rank'])
    ok_bound+= (rk<comb(N,6)) == (x[-1]<=N)
    ok_z+= int(r['z=K*rank+d'])==K*rk+C-1
print("rows",len(rows),"rank formula ok",ok_formula,"rank<C(N_A,6) iff max<=N_A",ok_bound,"z=K*rank+C-1 ok",ok_z)
# exhaustive small check of the prefix property: colex ranks of C([N],k) are exactly 0..C(N,k)-1
from itertools import combinations
for N in range(6,16):
    rs=sorted(sum(comb(x[k]-1,k+1) for k in range(6)) for x in combinations(range(1,N+1),6))
    assert rs==list(range(comb(N,6))),N
print("prefix property verified exhaustively for N=6..15")
```
**פלט (`c5_out.txt`):**
```
rows 4558 rank formula ok 4558 rank<C(N_A,6) iff max<=N_A 4558 z=K*rank+C-1 ok 4558
prefix property verified exhaustively for N=6..15
```

### c6_lib.py
```python
# tomi1 library for computation C6 (exact algebra only; no randomness)
import csv,datetime
from fractions import Fraction
from math import gcd
D=lambda s:datetime.date.fromisoformat(s)
WD=['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
def load(path):
    rows=list(csv.DictReader(open(path))); rows.sort(key=lambda r:r['date'])
    out=[]
    for r in rows:
        x=tuple(int(r[c]) for c in 'QWERTy'); C=int(r['Abc']); N=int(r['N_A']); K=int(r['K'])
        out.append(dict(date=r['date'],id=int(r['id']),seg=r['segment'],N=N,K=K,x=x,C=C,
            rank=int(r['rank']),z=int(r['z=K*rank+d']),wd=WD[D(r['date']).weekday()]))
    for i,r in enumerate(out):
        r['h']=(D(r['date'])-D(out[i-1]['date'])).days if i else None
        y=sorted(list(r['x'])+[r['C']]); r['m']=tuple([y[0]-1]+[y[i]-y[i-1] for i in range(1,7)]+[r['N']-y[6]])
        r['g']=tuple([r['x'][0]-1]+[r['x'][i]-r['x'][i-1] for i in range(1,6)]+[r['N']-r['x'][5]])
        r['j']=sum(v<r['C'] for v in r['x'])
    return out
def lcg_gcd(z):
    t=[z[i+1]-z[i] for i in range(len(z)-1)]; g=0
    for i in range(len(t)-2): g=gcd(g,t[i+2]*t[i]-t[i+1]**2)
    return g
def det(M):
    M=[[Fraction(v) for v in row] for row in M]; n=len(M); d=Fraction(1)
    for c in range(n):
        p=next((r for r in range(c,n) if M[r][c]!=0),None)
        if p is None: return 0
        if p!=c: M[c],M[p]=M[p],M[c]; d=-d
        d*=M[c][c]
        for r in range(c+1,n):
            f=M[r][c]/M[c][c]
            for k in range(c,n): M[r][k]-=f*M[c][k]
    return int(d)
def qcg_G2(z):
    g=0
    for i in range(len(z)-4):
        M=[[z[k]**2,z[k],1,z[k+1]] for k in range(i,i+4)]
        g=gcd(g,det(M))
    return g
def qcg_solvable_mod(z,M):
    # brute force over Z/M (only for small M)
    pairs=set((a%M,b%M) for a,b in zip(z,z[1:]))
    for a2 in range(M):
        for a1 in range(M):
            for c in range(M):
                if all((a2*u*u+a1*u+c)%M==v for u,v in pairs): return (a2,a1,c)
    return None
def affine_consistent(A,B,p=None):
    """exists matrix L, vector b with B_n = L A_n + b for all n (over Q if p None, else GF(p))?
    returns number of target coordinates that are consistent (all must be for existence)."""
    na=len(A[0])+1; nb=len(B[0])
    if p is None: R=[[Fraction(v) for v in list(a)+[1]+list(b)] for a,b in zip(A,B)]
    else: R=[[v%p for v in list(a)+[1]+list(b)] for a,b in zip(A,B)]
    row=0
    for c in range(na):
        piv=next((r for r in range(row,len(R)) if R[r][c]!=0),None)
        if piv is None: continue
        R[row],R[piv]=R[piv],R[row]
        inv=(1/R[row][c]) if p is None else pow(R[row][c],p-2,p)
        R[row]=[(v*inv) if p is None else (v*inv)%p for v in R[row]]
        for r in range(len(R)):
            if r!=row and R[r][c]!=0:
                f=R[r][c]
                R[r]=[(u-f*w) if p is None else (u-f*w)%p for u,w in zip(R[r],R[row])]
        row+=1
    bad=set()
    for r in range(row,len(R)):
        for k in range(nb):
            if R[r][na+k]!=0: bad.add(k)
    return nb-len(bad), row
def gf2_affine(zs,zt,b):
    """exists affine L over GF(2) on b-bit vectors with bits(zt)=L bits(zs)+c? returns #consistent output bits"""
    rows=[]
    for u,v in zip(zs,zt): rows.append(((u<<1)|1, v))
    basis={}  # pivot bit -> (vec,target)
    bad=0
    for vec,t in rows:
        while vec:
            hb=vec.bit_length()-1
            if hb in basis: bv,bt=basis[hb]; vec^=bv; t^=bt
            else: basis[hb]=(vec,t); break
        if vec==0: bad|=t
    return b-bin(bad).count('1'), len(basis)
def matching(cand):
    """cand: dict a -> set of b. perfect matching exists? (Kuhn)"""
    match={}
    def aug(a,seen):
        for b in cand[a]:
            if b in seen: continue
            seen.add(b)
            if b not in match or aug(match[b],seen): match[b]=a; return True
        return False
    return all(aug(a,set()) for a in cand)
def perm_exists(pairs,U):
    """exists bijection s of U with s(X)=Y for all (X,Y) in pairs?"""
    cand={a:set(U) for a in U}
    for X,Y in pairs:
        X=set(X);Y=set(Y)
        for a in U:
            cand[a]&= Y if a in X else (set(U)-Y)
    empty=sum(1 for a in U if not cand[a])
    if empty: return False,empty
    return matching(cand),0
def coordperm_exists(pairs,n):
    cand={i:set(range(n)) for i in range(n)}
    for a,b in pairs:
        for i in range(n): cand[i]={j for j in cand[i] if b[i]==a[j]}
    empty=sum(1 for i in range(n) if not cand[i])
    if empty: return False,empty
    return matching(cand),0
def bm(s,p):
    C=[1];B=[1];L=0;m=1;b=1
    for n in range(len(s)):
        d=s[n]
        for i in range(1,L+1): d=(d+C[i]*s[n-i])%p
        if d==0: m+=1; continue
        T=C[:]; coef=d*pow(b,p-2,p)%p
        C=C+[0]*(len(B)+m-len(C))
        for i in range(len(B)): C[i+m]=(C[i+m]-coef*B[i])%p
        if 2*L<=n: L=n+1-L; B=T; b=d; m=1
        else: m+=1
    return L
def fd_contradictions(keys,vals):
    seen={};bad=set()
    for k,v in zip(keys,vals):
        if k in seen and seen[k]!=v: bad.add(k)
        seen.setdefault(k,v)
    return len(bad),len(seen)
```

### c6_controls.py
```python
# tomi1 C6 controls: every test must detect a planted law
import sys; sys.path.insert(0,sys.argv[1])
from c6_lib import *
import itertools
# planted QCG mod 1009
z=[5]
for i in range(60): z.append((7*z[-1]**2+3*z[-1]+11)%1009)
print("QCG planted mod 1009: G2 % 1009 == 0:",qcg_G2(z)%1009==0)
# planted affine over GF(37) on 8-vectors
A=[[ (3*i+j*j)%37 for j in range(8)] for i in range(1,40)]
L=[[(i*7+j*3+1)%37 for j in range(8)] for i in range(8)]
B=[[ (sum(L[i][k]*a[k] for k in range(8))+5)%37 for i in range(8)] for a in A]
print("affine GF(37) planted: consistent coords",affine_consistent(A,B,37)[0],"of 8")
print("affine over Q, same data (not affine over Q): consistent",affine_consistent(A,B)[0],"of 8")
# planted GF(2) affine on 24 bits: v -> v xor (v<<1 & mask) xor c
mask=(1<<24)-1; zs=[(i*2654435761)&mask for i in range(1,300)]; zt=[(v^((v<<1)&mask)^0xABCDE)&mask for v in zs]
print("GF2 planted: consistent bits",gf2_affine(zs,zt,24)[0],"of 24")
# planted permutation of {1..37}
s={a:((a*5)%37)+1 for a in range(1,38)}
xs=[tuple(sorted(((i*k)%37)+1 for k in (1,2,3,5,8,13))) for i in range(1,60)]
xs=[x for x in xs if len(set(x))==6]
pairs=[(x,tuple(sorted(s[a] for a in x))) for x in xs]
print("S37 planted: exists",perm_exists(pairs,range(1,38)))
m=[(1,2,3,4,5,6,7,8),(8,7,6,5,4,3,2,1),(1,1,2,2,3,3,4,20)]
P=[3,0,1,2,7,4,5,6]; pr=[(a,tuple(a[P[i]] for i in range(8))) for a in m]
print("S8 planted: exists",coordperm_exists(pr,8))
```
**פלט (`c6_controls_out.txt`):**
```
QCG planted mod 1009: G2 % 1009 == 0: True
affine GF(37) planted: consistent coords 8 of 8
affine over Q, same data (not affine over Q): consistent 1 of 8
GF2 planted: consistent bits 24 of 24
S37 planted: exists (True, 0)
S8 planted: exists (True, 0)
```

### c6_main.py
```python
# tomi1 computation C6: Part A = do the S11 rejections hold for all of S1-S11;
# Part B = execute the recommended mappings 3a.1-3a.3, 3b.1-3b.5. Exact arithmetic only.
import sys,csv; sys.path.insert(0,sys.argv[1])
from c6_lib import *
from collections import defaultdict
from itertools import permutations
R=load(sys.argv[2])
tr=[(R[i],R[i+1]) for i in range(len(R)-1) if R[i]['seg']==R[i+1]['seg']]  # within-segment transitions
segs=defaultdict(list)
for r in R: segs[r['seg']].append(r)
order=sorted(segs,key=lambda s:int(s[1:]))
def P(*a): print(*a); sys.stdout.flush()
S11=segs['S11']
# S11 extra calendar labels from 06_transitions_full.csv
T6=list(csv.DictReader(open(sys.argv[3],encoding='utf-8-sig')))
assert len(T6)==1748 and all(T6[n]['date_n']==S11[n]['date'] for n in range(1748))
cls=[t['cls_n1'] for t in T6]
cl=lambda a,b:(a['wd'],b['wd'],b['h']//7)
small=lambda M:[q for q in range(3,65) if M%q==0]
P("############ PART A: S11 rejections tested on every segment S1..S11")
P("A2 LCG/QCG on regime-adapted z=K*rank+C-1 and on rank (per segment)")
for s in order:
    X=segs[s]; z=[r['z'] for r in X]; rk=[r['rank'] for r in X]
    if len(X)<6: P(s,"records",len(X),"too short (undecidable)"); continue
    gz=lcg_gcd(z); gr=lcg_gcd(rk); G2=qcg_G2(z); G2r=qcg_G2(rk)
    sol=[(M,qcg_solvable_mod(z,M)) for M in small(G2)]
    P(s,"LCG gcd z",gz,"rank",gr,"| QCG G2 z",G2,"rank",G2r,"| small M>2 dividing G2(z) with solution:",[(M,v) for M,v in sol if v])
P("A3 GF(2) affine map on the b-bit binary vector of z (b = bitlength(|D_s|-1)), per segment")
for s in order:
    X=segs[s]
    if len(X)<6: continue
    b=(X[0]['N']*0+ (len(bin(X[0]['K']*__import__('math').comb(X[0]['N'],6)-1))-2))
    zs=[r['z'] for r in X[:-1]]; zt=[r['z'] for r in X[1:]]
    ok,rk=gf2_affine(zs,zt,b); P(s,"bits",b,"consistent output bits",ok,"of",b,"rank[v|1]",rk)
P("A4 affine m_{n+1}=A m_n+b over Q, GF(7), GF(37) (m = 8 gaps of sort(x+{C}) in [0,N_A])")
for s in order:
    X=segs[s]
    if len(X)<12: continue
    A=[r['m'] for r in X[:-1]]; B=[r['m'] for r in X[1:]]
    P(s,"Q",affine_consistent(A,B)[0],"GF7",affine_consistent(A,B,7)[0],"GF37",affine_consistent(A,B,37)[0],"(consistent coords of 8)")
P("A4b same, S11 split by 22 weekday classes and by Hebrew cls (classes with >=20 transitions)")
grp=defaultdict(list)
for n,(a,b) in enumerate(zip(S11,S11[1:])): grp[('c',cl(a,b))].append((a['m'],b['m'])); grp[('cls',cls[n])].append((a['m'],b['m']))
for k,v in sorted(grp.items(),key=lambda kv:-len(kv[1])):
    if len(v)>=20:
        A=[p[0] for p in v];B=[p[1] for p in v]
        P(k,len(v),"Q",affine_consistent(A,B)[0],"GF7",affine_consistent(A,B,7)[0],"GF37",affine_consistent(A,B,37)[0])
P("A8 id mod q (alone / with C_n) -> C_{n+1}: functional-dependency contradictions; S11 and all within-segment transitions of S1..S11")
for q in (2,3,7,14,49):
    for name,T in (("S11",[(a,b) for a,b in tr if a['seg']=='S11']),("S1-S11",tr)):
        k1=[a['id']%q for a,b in T]; k2=[(a['id']%q,a['C']) for a,b in T]; v=[b['C'] for a,b in T]
        P("q",q,name,"alone: contradicting keys",fd_contradictions(k1,v),"with C_n:",fd_contradictions(k2,v))
P("A7 cyclic calendar keys (weekday_n, weekday_n+1, h, C_n) -> C_{n+1}, all S1..S11")
for name,T in (("S11",[(a,b) for a,b in tr if a['seg']=='S11']),("S1-S11",tr)):
    k=[(a['wd'],b['wd'],b['h'],a['C']) for a,b in T]; v=[b['C'] for a,b in T]
    P(name,"contradicting keys / keys",fd_contradictions(k,v))
P("############ PART B: recommended mappings")
h=[b['h'] for a,b in zip(S11,S11[1:])]
cuts=[0]+[i for i in range(1,len(S11)) if h[i-1]>=7]+[len(S11)]
blocks=[S11[a:b] for a,b in zip(cuts,cuts[1:])]
P("3a.1 mappings that reset at every gap (C003: 7 reset transitions, 8 E_valid blocks)")
for Bk in blocks:
    n=len(Bk)
    if n<6: P(Bk[0]['date'],"records",n,"(no test possible: fewer than 6 records)"); continue
    z=[r['z'] for r in Bk]; c=[r['C']-1 for r in Bk]
    G2=qcg_G2(z); sol=[(M,qcg_solvable_mod(z,M)) for M in small(G2)]
    g2=gf2_affine(z[:-1],z[1:],24)[0]
    A=[r['m'] for r in Bk[:-1]]; B=[r['m'] for r in Bk[1:]]
    aq=affine_consistent(A,B)[0]; a7=affine_consistent(A,B,7)[0]; a37=affine_consistent(A,B,37)[0]
    P(Bk[0]['date'],"..",Bk[-1]['date'],"records",n,"LCG gcd",lcg_gcd(z),"QCG G2",G2,"QCG sol M>2",[x for x in sol if x[1]],"GF2 bits ok",g2,"/24","m-affine Q/7/37",aq,a7,a37,"/8","BM-GF7(C) L",bm(c,7))
P("3a.2 C separately from x")
pr={'S1':41,'S3':41,'S4':41,'S5':43,'S6':47,'S7':53,'S8':47,'S9':11,'S10':11,'S11':7}
for s in order:
    if s in pr: c=[r['C']-1 for r in segs[s]]; P(s,"BM over GF(%d) on C-1: length"%pr[s],len(c),"linear complexity",bm(c,pr[s]))
for s in order:
    X=segs[s]
    if len(X)<12: continue
    pairs=[(a['x'],b['x']) for a,b in zip(X,X[1:])]
    ex,emp=perm_exists(pairs,range(1,X[0]['N']+1))
    A=[a for a,b in pairs];B=[b for a,b in pairs]
    G=[(a['g'],b['g']) for a,b in zip(X,X[1:])]
    P(s,"x alone: permutation of [N_A] with s(x_n)=x_{n+1}:",ex,"(elements with empty candidate set:",emp,")",
      "| affine x over Q",affine_consistent(A,B)[0],"/6 GF37",affine_consistent(A,B,37)[0],"/6",
      "| affine gap vector g over Q",affine_consistent([a for a,b in G],[b for a,b in G])[0],"/7",
      "| coordinate permutation of g:",coordperm_exists(G,7)[0])
P("whole system, one permutation of [49] for all within-segment transitions of S1..S11:",perm_exists([(a['x'],b['x']) for a,b in tr],range(1,50)))
P("3a.3 F^{h_n}: generator advancing by days")
best=(0,None);best1=(0,None)
for p in permutations(range(7)):
    def pw(v,k):
        for _ in range(k): v=p[v]
        return v
    cnt=sum(pw(a['C']-1,b['h'])==b['C']-1 for a,b in zip(S11,S11[1:]))
    cnt1=sum(p[a['C']-1]==b['C']-1 for a,b in zip(S11,S11[1:]))
    if cnt>best[0]: best=(cnt,p)
    if cnt1>best1[0]: best1=(cnt1,p)
P("C_{n+1}=F^{h_n}(C_n), F in S7 (all 5040): max transitions satisfied",best,"of 1748; for F^1:",best1)
bestx=(0,None)
for a_ in range(1,37):
    for b_ in range(37):
        f=lambda v:((a_*(v-1)+b_)%37)+1
        def fh(x,k):
            for _ in range(k): x=tuple(f(v) for v in x)
            return tuple(sorted(x))
        cnt=sum(fh(a['x'],b['h'])==b['x'] for a,b in zip(S11,S11[1:]))
        if cnt>bestx[0]: bestx=(cnt,(a_,b_))
P("x_{n+1}=F^{h_n}(x_n), F in AGL(1,37) (1332 maps): max transitions satisfied",bestx,"of 1748")
for hh in (3,4):
    pairs=[(a['x'],b['x']) for a,b in zip(S11,S11[1:]) if b['h']==hh]
    P("necessary condition for F in S37: exists rho=F^%d with rho(x_n)=x_{n+1} on all %d transitions with h=%d:"%(hh,len(pairs),hh),perm_exists(pairs,range(1,38)))
P("3b.1 skew product T_b per base state b (one permutation of [37] / affine map on m per b)")
def perclass(keyf,label,minn=10):
    g=defaultdict(list)
    for n,(a,b) in enumerate(zip(S11,S11[1:])): g[keyf(n,a,b)].append((a,b))
    res=[]
    for k,v in g.items():
        if len(v)<minn: continue
        ex=perm_exists([(a['x'],b['x']) for a,b in v],range(1,38))[0]
        mq=affine_consistent([a['m'] for a,b in v],[b['m'] for a,b in v])[0] if len(v)>=12 else None
        s8=coordperm_exists([(a['m'],b['m']) for a,b in v],8)[0]
        res.append((len(v),k,ex,mq,s8))
    res.sort(key=lambda t:-t[0])
    P(label,": classes with >=%d transitions:"%minn,len(res),"| S37 exists in",sum(r[2] for r in res),"| affine-m over Q exists in",sum(1 for r in res if r[3]==8),"| S8 on m exists in",sum(r[4] for r in res))
    for r in res: P("   ",r)
perclass(lambda n,a,b:cl(a,b),"base b = (weekday_n, weekday_n+1, floor(h/7))")
perclass(lambda n,a,b:cls[n],"base b = Hebrew cls_{n+1} (regular/added/replaced)")
P("3b.2 IFS x_{n+1}=T_{C_n}(x_n)")
perclass(lambda n,a,b:a['C'],"symbol C_n")
P("3b.3 calendar-dependent permutations inside the simplex (Unrank->perm->Rank)")
perclass(lambda n,a,b:(cl(a,b),cls[n],a['C']),"key (class, cls, C_n)",minn=10)
P("3b.4 two base regimes: type I (K=N_A) vs type II (K<N_A), all 4,558 rows")
for typ,ss in (("I",['S1','S3','S4','S5','S6','S7','S8']),("II",['S2','S9','S10','S11'])):
    T=[(a,b) for a,b in tr if a['seg'] in ss]
    P("type",typ,"transitions",len(T),"one permutation of [49] for x:",perm_exists([(a['x'],b['x']) for a,b in T],range(1,50)),
      "| one permutation of [49] on the 7-set x+{C}:",perm_exists([(set(a['x'])|{a['C']},set(b['x'])|{b['C']}) for a,b in T],range(1,50)) if typ=="I" else "")
P("3b.5 encoding-invariant objects")
for name,T in (("S11",[(a,b) for a,b in tr if a['seg']=='S11']),("S1-S11",tr)):
    k=[(a['j'],a['wd'],b['wd'],b['h']) for a,b in T]; v=[b['j'] for a,b in T]
    k2=[(a['j'],a['C'],a['wd'],b['wd'],b['h']) for a,b in T]
    P(name,"j_{n+1} from (j_n, calendar):",fd_contradictions(k,v),"from (j_n,C_n,calendar):",fd_contradictions(k2,v))
```
**פלט (`c6_out.txt`):**
```
############ PART A: S11 rejections tested on every segment S1..S11
A2 LCG/QCG on regime-adapted z=K*rank+C-1 and on rank (per segment)
S1 LCG gcd z 1 rank 1 | QCG G2 z 2 rank 2 | small M>2 dividing G2(z) with solution: []
S2 records 3 too short (undecidable)
S3 LCG gcd z 1 rank 1 | QCG G2 z 2 rank 2 | small M>2 dividing G2(z) with solution: []
S4 LCG gcd z 1 rank 1 | QCG G2 z 2 rank 2 | small M>2 dividing G2(z) with solution: []
S5 LCG gcd z 1 rank 1 | QCG G2 z 2 rank 2 | small M>2 dividing G2(z) with solution: []
S6 LCG gcd z 1 rank 1 | QCG G2 z 2 rank 2 | small M>2 dividing G2(z) with solution: []
S7 LCG gcd z 1 rank 1 | QCG G2 z 2 rank 2 | small M>2 dividing G2(z) with solution: []
S8 LCG gcd z 1 rank 1 | QCG G2 z 2 rank 2 | small M>2 dividing G2(z) with solution: []
S9 LCG gcd z 1 rank 1 | QCG G2 z 2 rank 2 | small M>2 dividing G2(z) with solution: []
S10 LCG gcd z 1 rank 1 | QCG G2 z 2 rank 2 | small M>2 dividing G2(z) with solution: []
S11 LCG gcd z 1 rank 1 | QCG G2 z 2 rank 2 | small M>2 dividing G2(z) with solution: []
A3 GF(2) affine map on the b-bit binary vector of z (b = bitlength(|D_s|-1)), per segment
S1 bits 27 consistent output bits 0 of 27 rank[v|1] 28
S3 bits 27 consistent output bits 0 of 27 rank[v|1] 28
S4 bits 28 consistent output bits 0 of 28 rank[v|1] 29
S5 bits 28 consistent output bits 0 of 28 rank[v|1] 29
S6 bits 29 consistent output bits 0 of 29 rank[v|1] 30
S7 bits 30 consistent output bits 0 of 30 rank[v|1] 31
S8 bits 29 consistent output bits 0 of 29 rank[v|1] 30
S9 bits 24 consistent output bits 0 of 24 rank[v|1] 25
S10 bits 25 consistent output bits 0 of 25 rank[v|1] 26
S11 bits 24 consistent output bits 0 of 24 rank[v|1] 25
A4 affine m_{n+1}=A m_n+b over Q, GF(7), GF(37) (m = 8 gaps of sort(x+{C}) in [0,N_A])
S1 Q 0 GF7 0 GF37 0 (consistent coords of 8)
S3 Q 0 GF7 0 GF37 0 (consistent coords of 8)
S4 Q 0 GF7 0 GF37 0 (consistent coords of 8)
S5 Q 0 GF7 0 GF37 0 (consistent coords of 8)
S6 Q 0 GF7 0 GF37 0 (consistent coords of 8)
S7 Q 0 GF7 0 GF37 0 (consistent coords of 8)
S8 Q 0 GF7 0 GF37 0 (consistent coords of 8)
S9 Q 0 GF7 0 GF37 0 (consistent coords of 8)
S10 Q 0 GF7 0 GF37 0 (consistent coords of 8)
S11 Q 0 GF7 0 GF37 0 (consistent coords of 8)
A4b same, S11 split by 22 weekday classes and by Hebrew cls (classes with >=20 transitions)
('cls', 'regular') 1516 Q 0 GF7 0 GF37 0
('c', ('Sat', 'Tue', 0)) 712 Q 0 GF7 0 GF37 0
('c', ('Tue', 'Sat', 0)) 571 Q 0 GF7 0 GF37 0
('c', ('Tue', 'Thu', 0)) 151 Q 0 GF7 0 GF37 0
('c', ('Thu', 'Sat', 0)) 150 Q 0 GF7 0 GF37 0
('cls', 'added') 144 Q 0 GF7 0 GF37 0
('cls', 'replaced') 88 Q 0 GF7 0 GF37 0
('c', ('Sun', 'Tue', 0)) 36 Q 0 GF7 0 GF37 0
('c', ('Tue', 'Sun', 0)) 34 Q 0 GF7 0 GF37 0
('c', ('Sat', 'Wed', 0)) 21 Q 0 GF7 0 GF37 0
('c', ('Wed', 'Sat', 0)) 21 Q 0 GF7 0 GF37 0
A8 id mod q (alone / with C_n) -> C_{n+1}: functional-dependency contradictions; S11 and all within-segment transitions of S1..S11
q 2 S11 alone: contradicting keys (2, 2) with C_n: (14, 14)
q 2 S1-S11 alone: contradicting keys (2, 2) with C_n: (98, 98)
q 3 S11 alone: contradicting keys (3, 3) with C_n: (21, 21)
q 3 S1-S11 alone: contradicting keys (3, 3) with C_n: (143, 147)
q 7 S11 alone: contradicting keys (7, 7) with C_n: (49, 49)
q 7 S1-S11 alone: contradicting keys (7, 7) with C_n: (316, 333)
q 14 S11 alone: contradicting keys (14, 14) with C_n: (98, 98)
q 14 S1-S11 alone: contradicting keys (14, 14) with C_n: (539, 620)
q 49 S11 alone: contradicting keys (49, 49) with C_n: (329, 341)
q 49 S1-S11 alone: contradicting keys (49, 49) with C_n: (811, 1521)
A7 cyclic calendar keys (weekday_n, weekday_n+1, h, C_n) -> C_{n+1}, all S1..S11
S11 contradicting keys / keys (62, 92)
S1-S11 contradicting keys / keys (225, 360)
############ PART B: recommended mappings
3a.1 mappings that reset at every gap (C003: 7 reset transitions, 8 E_valid blocks)
2011-03-05 .. 2020-03-17 records 1001 LCG gcd 1 QCG G2 2 QCG sol M>2 [] GF2 bits ok 0 /24 m-affine Q/7/37 0 0 0 /8 BM-GF7(C) L 501
2020-04-25 records 1 (no test possible: fewer than 6 records)
2020-05-02 .. 2020-09-17 records 48 LCG gcd 1 QCG G2 2 QCG sol M>2 [] GF2 bits ok 0 /24 m-affine Q/7/37 0 0 0 /8 BM-GF7(C) L 24
2020-10-20 .. 2023-10-03 records 345 LCG gcd 1 QCG G2 2 QCG sol M>2 [] GF2 bits ok 0 /24 m-affine Q/7/37 0 0 0 /8 BM-GF7(C) L 173
2023-10-24 .. 2025-06-12 records 191 LCG gcd 1 QCG G2 2 QCG sol M>2 [] GF2 bits ok 0 /24 m-affine Q/7/37 0 0 0 /8 BM-GF7(C) L 96
2025-06-21 records 1 (no test possible: fewer than 6 records)
2025-06-28 .. 2026-02-24 records 82 LCG gcd 1 QCG G2 2 QCG sol M>2 [] GF2 bits ok 0 /24 m-affine Q/7/37 0 0 0 /8 BM-GF7(C) L 41
2026-03-07 .. 2026-11-07 records 80 LCG gcd 1 QCG G2 2 QCG sol M>2 [] GF2 bits ok 0 /24 m-affine Q/7/37 0 0 0 /8 BM-GF7(C) L 41
3a.2 C separately from x
S1 BM over GF(41) on C-1: length 170 linear complexity 85
S3 BM over GF(41) on C-1: length 521 linear complexity 261
S4 BM over GF(41) on C-1: length 230 linear complexity 115
S5 BM over GF(43) on C-1: length 230 linear complexity 115
S6 BM over GF(47) on C-1: length 147 linear complexity 74
S7 BM over GF(53) on C-1: length 354 linear complexity 178
S8 BM over GF(47) on C-1: length 384 linear complexity 192
S9 BM over GF(11) on C-1: length 549 linear complexity 275
S10 BM over GF(11) on C-1: length 221 linear complexity 111
S11 BM over GF(7) on C-1: length 1749 linear complexity 875
S1 x alone: permutation of [N_A] with s(x_n)=x_{n+1}: False (elements with empty candidate set: 39 ) | affine x over Q 0 /6 GF37 0 /6 | affine gap vector g over Q 0 /7 | coordinate permutation of g: False
S3 x alone: permutation of [N_A] with s(x_n)=x_{n+1}: False (elements with empty candidate set: 39 ) | affine x over Q 0 /6 GF37 0 /6 | affine gap vector g over Q 0 /7 | coordinate permutation of g: False
S4 x alone: permutation of [N_A] with s(x_n)=x_{n+1}: False (elements with empty candidate set: 40 ) | affine x over Q 0 /6 GF37 0 /6 | affine gap vector g over Q 0 /7 | coordinate permutation of g: False
S5 x alone: permutation of [N_A] with s(x_n)=x_{n+1}: False (elements with empty candidate set: 42 ) | affine x over Q 0 /6 GF37 0 /6 | affine gap vector g over Q 0 /7 | coordinate permutation of g: False
S6 x alone: permutation of [N_A] with s(x_n)=x_{n+1}: False (elements with empty candidate set: 45 ) | affine x over Q 0 /6 GF37 0 /6 | affine gap vector g over Q 0 /7 | coordinate permutation of g: False
S7 x alone: permutation of [N_A] with s(x_n)=x_{n+1}: False (elements with empty candidate set: 49 ) | affine x over Q 0 /6 GF37 0 /6 | affine gap vector g over Q 0 /7 | coordinate permutation of g: False
S8 x alone: permutation of [N_A] with s(x_n)=x_{n+1}: False (elements with empty candidate set: 45 ) | affine x over Q 0 /6 GF37 0 /6 | affine gap vector g over Q 0 /7 | coordinate permutation of g: False
S9 x alone: permutation of [N_A] with s(x_n)=x_{n+1}: False (elements with empty candidate set: 34 ) | affine x over Q 0 /6 GF37 0 /6 | affine gap vector g over Q 0 /7 | coordinate permutation of g: False
S10 x alone: permutation of [N_A] with s(x_n)=x_{n+1}: False (elements with empty candidate set: 37 ) | affine x over Q 0 /6 GF37 0 /6 | affine gap vector g over Q 0 /7 | coordinate permutation of g: False
S11 x alone: permutation of [N_A] with s(x_n)=x_{n+1}: False (elements with empty candidate set: 37 ) | affine x over Q 0 /6 GF37 0 /6 | affine gap vector g over Q 0 /7 | coordinate permutation of g: False
whole system, one permutation of [49] for all within-segment transitions of S1..S11: (False, 49)
3a.3 F^{h_n}: generator advancing by days
C_{n+1}=F^{h_n}(C_n), F in S7 (all 5040): max transitions satisfied (293, (5, 6, 1, 0, 2, 4, 3)) of 1748; for F^1: (304, (1, 0, 2, 4, 3, 6, 5))
x_{n+1}=F^{h_n}(x_n), F in AGL(1,37) (1332 maps): max transitions satisfied (0, None) of 1748
necessary condition for F in S37: exists rho=F^3 with rho(x_n)=x_{n+1} on all 737 transitions with h=3: (False, 37)
necessary condition for F in S37: exists rho=F^4 with rho(x_n)=x_{n+1} on all 594 transitions with h=4: (False, 37)
3b.1 skew product T_b per base state b (one permutation of [37] / affine map on m per b)
base b = (weekday_n, weekday_n+1, floor(h/7)) : classes with >=10 transitions: 9 | S37 exists in 0 | affine-m over Q exists in 0 | S8 on m exists in 0
    (712, ('Sat', 'Tue', 0), False, 0, False)
    (571, ('Tue', 'Sat', 0), False, 0, False)
    (151, ('Tue', 'Thu', 0), False, 0, False)
    (150, ('Thu', 'Sat', 0), False, 0, False)
    (36, ('Sun', 'Tue', 0), False, 0, False)
    (34, ('Tue', 'Sun', 0), False, 0, False)
    (21, ('Sat', 'Wed', 0), False, 0, False)
    (21, ('Wed', 'Sat', 0), False, 0, False)
    (12, ('Sat', 'Thu', 0), False, 0, False)
base b = Hebrew cls_{n+1} (regular/added/replaced) : classes with >=10 transitions: 3 | S37 exists in 0 | affine-m over Q exists in 0 | S8 on m exists in 0
    (1516, 'regular', False, 0, False)
    (144, 'added', False, 0, False)
    (88, 'replaced', False, 0, False)
3b.2 IFS x_{n+1}=T_{C_n}(x_n)
symbol C_n : classes with >=10 transitions: 7 | S37 exists in 0 | affine-m over Q exists in 0 | S8 on m exists in 0
    (265, 6, False, 0, False)
    (262, 5, False, 0, False)
    (256, 3, False, 0, False)
    (248, 2, False, 0, False)
    (242, 1, False, 0, False)
    (239, 7, False, 0, False)
    (236, 4, False, 0, False)
3b.3 calendar-dependent permutations inside the simplex (Unrank->perm->Rank)
key (class, cls, C_n) : classes with >=10 transitions: 28 | S37 exists in 0 | affine-m over Q exists in 0 | S8 on m exists in 0
    (123, (('Sat', 'Tue', 0), 'regular', 6), False, 0, False)
    (111, (('Sat', 'Tue', 0), 'regular', 1), False, 0, False)
    (106, (('Sat', 'Tue', 0), 'regular', 7), False, 0, False)
    (99, (('Sat', 'Tue', 0), 'regular', 3), False, 0, False)
    (96, (('Sat', 'Tue', 0), 'regular', 5), False, 0, False)
    (95, (('Tue', 'Sat', 0), 'regular', 2), False, 0, False)
    (95, (('Tue', 'Sat', 0), 'regular', 5), False, 0, False)
    (94, (('Sat', 'Tue', 0), 'regular', 2), False, 0, False)
    (85, (('Tue', 'Sat', 0), 'regular', 4), False, 0, False)
    (83, (('Sat', 'Tue', 0), 'regular', 4), False, 0, False)
    (81, (('Tue', 'Sat', 0), 'regular', 3), False, 0, False)
    (74, (('Tue', 'Sat', 0), 'regular', 1), False, 0, False)
    (72, (('Tue', 'Sat', 0), 'regular', 6), False, 0, False)
    (69, (('Tue', 'Sat', 0), 'regular', 7), False, 0, False)
    (32, (('Tue', 'Thu', 0), 'added', 6), False, 0, False)
    (28, (('Thu', 'Sat', 0), 'regular', 5), False, 0, False)
    (27, (('Thu', 'Sat', 0), 'regular', 2), False, 0, False)
    (23, (('Thu', 'Sat', 0), 'regular', 4), False, 0, False)
    (23, (('Tue', 'Thu', 0), 'added', 3), False, 0, False)
    (21, (('Tue', 'Thu', 0), 'added', 5), False, 0, False)
    (20, (('Thu', 'Sat', 0), 'regular', 3), False, 0, False)
    (20, (('Tue', 'Thu', 0), 'added', 1), False, 0, False)
    (19, (('Tue', 'Thu', 0), 'added', 7), False, 0, False)
    (19, (('Thu', 'Sat', 0), 'regular', 7), False, 0, False)
    (17, (('Thu', 'Sat', 0), 'regular', 1), False, 0, False)
    (16, (('Thu', 'Sat', 0), 'regular', 6), False, 0, False)
    (16, (('Tue', 'Thu', 0), 'added', 4), False, 0, False)
    (12, (('Tue', 'Thu', 0), 'added', 2), False, 0, False)
3b.4 two base regimes: type I (K=N_A) vs type II (K<N_A), all 4,558 rows
type I transitions 2029 one permutation of [49] for x: (False, 49) | one permutation of [49] on the 7-set x+{C}: (False, 49)
type II transitions 2518 one permutation of [49] for x: (False, 37) | one permutation of [49] on the 7-set x+{C}: 
3b.5 encoding-invariant objects
S11 j_{n+1} from (j_n, calendar): (30, 47) from (j_n,C_n,calendar): (89, 168)
S1-S11 j_{n+1} from (j_n, calendar): (89, 130) from (j_n,C_n,calendar): (368, 743)
```

### c7_affine_h.py
```python
# tomi1 computation C7 (3a.3 for affine generators): if F(z)=a z+c mod M then F^h(z)=A_h z+B_h mod M.
# On the transitions with a fixed h, (z_n, z_{n+1}) must satisfy one affine map mod M:
# M divides det[[u_i-u_0, v_i-v_0],[u_k-u_0, v_k-v_0]] for all i,k. gcd = 1 => no M > 1.
import sys; sys.path.insert(0,sys.argv[1])
from c6_lib import *
from math import gcd
R=[r for r in load(sys.argv[2]) if r['seg']=='S11']
for key in ('z','rank'):
    for hh in (2,3,4,5):
        P=[(a[key],b[key]) for a,b in zip(R,R[1:]) if b['h']==hh]
        u0,v0=P[0]; g=0
        for i in range(1,len(P)-1):
            a1,b1=P[i][0]-u0,P[i][1]-v0; a2,b2=P[i+1][0]-u0,P[i+1][1]-v0
            g=gcd(g,a1*b2-a2*b1)
        print(key,"h =",hh,"transitions",len(P),"gcd",g)
# control: planted F^h with F(z)=12345 z+678 mod 1000003
Fz=lambda z:(12345*z+678)%1000003
pairs=[]; z=7
for i in range(50):
    w=z
    for _ in range(3): w=Fz(w)
    pairs.append((z,w)); z=(z*31+5)%1000003
u0,v0=pairs[0]; g=0
for i in range(1,len(pairs)-1):
    a1,b1=pairs[i][0]-u0,pairs[i][1]-v0; a2,b2=pairs[i+1][0]-u0,pairs[i+1][1]-v0; g=gcd(g,a1*b2-a2*b1)
print("control planted F^3 mod 1000003: gcd divisible",g%1000003==0)
```
**פלט (`c7_out.txt`):**
```
z h = 2 transitions 346 gcd 1
z h = 3 transitions 737 gcd 1
z h = 4 transitions 594 gcd 1
z h = 5 transitions 64 gcd 1
rank h = 2 transitions 346 gcd 1
rank h = 3 transitions 737 gcd 1
rank h = 4 transitions 594 gcd 1
rank h = 5 transitions 64 gcd 1
control planted F^3 mod 1000003: gcd divisible True
```
