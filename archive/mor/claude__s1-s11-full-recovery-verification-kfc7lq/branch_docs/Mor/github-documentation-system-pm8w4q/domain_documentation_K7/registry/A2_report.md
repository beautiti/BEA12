# דו"ח ענף A2: focused-ramanujan-rznyro · github-documentation-system-pm8w4q · fervent-knuth-gd0wpk · blissful-gauss-a9wsla

## אישורים

- "אני מאשר: אשתמש רק בשפה ובפורמליזם של שלושת התחומים כפי שהוגדרו, ללא תיאור ביצוע טכני."
- "אני מאשר: האובייקט הוא S11 (S1–S11), N=37, K=7, k_6=6, |𝒟|=16,273,488, Q=36·Δ_7; abc הוא איבר יחד עם QWERTY; לא אציג ממצאים על K=31 או K=36."
- "אני מאשר: לא אעבוד מהזיכרון; כל טענה מעוגנת בקובץ ובשורה."

הערת היקף (לפי כלל המתאם): גוף הממצאים עוסק רק ב־𝒟 = Δ×[7] (x יחד עם C), ב־D_eff, במסלולי S11 וב־36·Δ_7. כל טענה שהאובייקט שלה הוא Δ של x בלבד (סימפלקס בהרחבה 31, |Δ| = C(37,6), L(31), Vol = 31⁶/6!, det = 31⁶, וקטור הפערים G של x לבד, סריג הסדר (Δ,≤), μx על Δ, הפרעות ±e_k ב־Δ) הועברה לטבלת other_objects בסוף. 91 טענות הועברו כך, ו־84 נשארו בגוף.

## מחקר אישי ראשוני: איך כל תחום מופיע במאגר

**DS (מערכות דינמיות בדידות).** המאגר מגדיר מצב x_t = (A_t, c_t) ∈ D = Δ × [7], עם A = (Q,W,E,R,T,Y) ("וקטור אורדינלי") ו־c = ABC/Abc ("משתנה מחזורי", "שעון פנימי"). המסלול נקרא γ: t ↦ x_t, ופונקציית המעבר נקראת "פונקציית הניווט F" (FRAMEWORK) או "העתקת המעבר f" (חקירות 1–2, KNOWLEDGE_MAP). הקידוד z = 7·rank_colex(A) + (c−1) נותן מסלול z_1..z_n במרחב [0, |D|−1]. "שמורות" (Σg = 36, Σg′ = 31, 703, 228, z mod 7 = c−1) הן פונקציות קבועות על D. "מגבלות תוחמות" (P1–P3, D1–D11, ובמילים אחרות χ_D) הן הקבוצה המותרת. ההיפוך נקרא μx(x) = 38 − (x6,…,x1), ועל c נקרא μK(c) = 8 − c. העוקב הקנוני הוא T_can(z) = (z+1) mod |D|. המילים "מחזור", "טרום־מחזור", "נקודת שבת", "זיכרון מסדר k", "מכפלה מעוותת" ו"מכונת Mealy" מופיעות. המונח "ליפשיץ" לא מופיע בקבצים שלי. במקומו מופיעות מטריקות המבנה d_J = 6 − |A∩B|, d_L1x = Σ|x_k − y_k| ו־d_L1S, יחד עם "קפיצת colex לצעד כיסוי".

**PG (פוליטופים קמורים, גאומטריה בדידה, נקודות סריג).** P = {x ∈ ℝ⁶ : x1 ≥ 1, x(k+1) − x(k) ≥ 1, x6 ≤ 37} נקרא "סימפלקס סדר 6־ממדי". המאגר כותב אותו כ־Hx ≤ b עם 7 שורות, ואת הרפיונות כ־g′ (או s, S, "slack"). הקודקודים נקראים V0..V6 ("inequality j dropped"). וקטור הפערים G = (Q−1, W−Q, …, 37−Y) עם ΣG = 36, ובתנאי G ≥ (0,1,1,1,1,1,0), הוא הצגת 36·Δ_7. מונחים נוספים: "ארהרט L(t) = C(t+6,6)", "E_supp" ("מטריצת התמיכה", שנקראה בטעות "מטריצת ארהארט"), "חלונות מיקום וזוג", ו־D_eff (המסננים E2–E7). המונחים f-vector, χ, h*, חרוט נורמלי וטריאנגולציה לא מופיעים בקבצים שלי.

**CO (אופטימיזציה קומבינטורית ואלגוריתמים).** המונח "שורות הדוקות" (tight rows) מופיע לכל אי־שוויון D3 (x_j − x_i ≥ j−i). מופיעים גם A_gap, b_gap ו־b_slack עם rank(A_gap) = 6, "חסמים" k ≤ x_k ≤ 31+k, "שובך היונים" (F-3, K18), חסמי קיצון (Erdős–Szekeres, Schönheim, van der Waerden, Dilworth/Mirsky), "מונוטוניות לפי 6 מפתחות" ו"det של 7 השורות הראשונות". TUM, TDI, integrality gap, הרפיית LP ואינדוקציית אינווריאנט לולאה לא מופיעים בקבצים שלי.

## מטריצת שאילתות (מספר קבצי ה־manifest התואמים לכל ענף)

| תחום | קטגוריה | זווית | focused-ramanujan | github-documentation | fervent-knuth | blissful-gauss |
|---|---|---|---|---|---|---|
| DS | מדד | (א) מונח | 33 | 40 | 40 | 53 |
| DS | מדד | (ב) סימון | 0 | 0 | 0 | 0 |
| DS | מדד | (ג) תפקיד | 18 | 23 | 23 | 31 |
| DS | מדד | (ד) שם קובץ | 0 | 0 | 0 | 0 |
| DS | חישוב | (א) מונח | 15 | 16 | 16 | 20 |
| DS | חישוב | (ב) סימון | 0 | 0 | 0 | 0 |
| DS | חישוב | (ג) תפקיד | 0 | 0 | 0 | 0 |
| DS | חישוב | (ד) שם קובץ | 0 | 0 | 0 | 0 |
| DS | בדיקה | (א) מונח | 9 | 10 | 10 | 16 |
| DS | בדיקה | (ב) סימון | 0 | 0 | 0 | 0 |
| DS | בדיקה | (ג) תפקיד | 5 | 6 | 6 | 8 |
| DS | בדיקה | (ד) שם קובץ | 0 | 0 | 0 | 0 |
| PG | מדד | (א) מונח | 4 | 9 | 9 | 17 |
| PG | מדד | (ב) סימון | 4 | 8 | 8 | 16 |
| PG | מדד | (ג) תפקיד | 2 | 7 | 7 | 8 |
| PG | מדד | (ד) שם קובץ | 2 | 2 | 2 | 2 |
| PG | חישוב | (א) מונח | 25 | 31 | 31 | 35 |
| PG | חישוב | (ב) סימון | 0 | 0 | 0 | 0 |
| PG | חישוב | (ג) תפקיד | 57 | 68 | 68 | 74 |
| PG | חישוב | (ד) שם קובץ | 0 | 0 | 0 | 0 |
| PG | בדיקה | (א) מונח | 42 | 49 | 49 | 60 |
| PG | בדיקה | (ב) סימון | 3 | 3 | 3 | 3 |
| PG | בדיקה | (ג) תפקיד | 0 | 0 | 0 | 0 |
| PG | בדיקה | (ד) שם קובץ | 1 | 2 | 2 | 6 |
| CO | מדד | (א) מונח | 43 | 50 | 50 | 62 |
| CO | מדד | (ב) סימון | 3 | 3 | 3 | 3 |
| CO | מדד | (ג) תפקיד | 29 | 33 | 33 | 37 |
| CO | מדד | (ד) שם קובץ | 2 | 2 | 2 | 2 |
| CO | חישוב | (א) מונח | 21 | 26 | 26 | 34 |
| CO | חישוב | (ב) סימון | 9 | 9 | 9 | 11 |
| CO | חישוב | (ג) תפקיד | 37 | 41 | 41 | 48 |
| CO | חישוב | (ד) שם קובץ | 3 | 3 | 3 | 3 |
| CO | בדיקה | (א) מונח | 0 | 1 | 1 | 3 |
| CO | בדיקה | (ב) סימון | 0 | 3 | 3 | 4 |
| CO | בדיקה | (ג) תפקיד | 0 | 0 | 0 | 0 |
| CO | בדיקה | (ד) שם קובץ | 0 | 0 | 0 | 0 |

הספירות הן לפי מסנני הביטוי של זוויות (א)–(ד). 82 קבצים משותפים לכל ארבעת הענפים, ולכן הספירות כמעט זהות בין הענפים. ההבדל העיקרי הוא ב־blissful-gauss, שבו 14 קבצי מיפוי בלעדיים. זווית (ב), הסימון המתמטי, מחזירה כמעט אפס בכל התחומים: הקבצים משתמשים בסימון משלהם (ראו המחקר האישי למעלה).

## ממצאים עיקריים (גוף: 𝒟, D_eff ומסלולי S11)

מזהי הטענות מתייחסים ל־A2_claims.tsv.

### DS

**מדד**
- **f(x*)=x*:** טבלת המעברים f חד־חד־ערכית, "בלי נקודות שבת, ו־z₃₂₈ לא בתחום שלה" (FRAMEWORK F-2). על S11, "f ידועה על 1,748 נקודות… לא ידועה ב־16,271,740 הנקודות האחרות" (user_messages/0008). F14.2: "כשכל הכתובות שונות, תמיד קיימת פונקציה מכתובת לכתובת הבאה (טבלה). לכן 'קיום' אינו מבחן".
- **f^p(x)=x:** ‏"T(z) = (z + 1) mod |D| הוא מחזור אחד… זה נכון לכל n, ולכן אינו מידע על המערכת" (REPORT_corrected_research §15, corrected_spec §15). ‏"Q2 periods p in 1..163 with dz_i==dz_(i+p): []" (answer4q, על table7 בסדר הפוך). ‏"0 repeated z states (1,749 distinct addresses) -> 0 closed sub-orbits of length <= 1748" (blind_audit). מבנה המחזור של f מסומן "לא ידוע" (U13).
- **π∘f = g∘π:** הטענה "ΔRank mod 7 = ΔAbc mod 7" מסומנת שקרית: היא מתקיימת ב־248/1,748 צעדים ב־S11. "הזהות האמיתית היא Δz mod 7 = ΔAbc mod 7". השאלה אם המעברים שומרים על הסדר (אנדומורפיזם מונוטוני) מסומנת "לא נבדק".

**חישוב**
- **x_{n+1}=f(x_n):** ‏F "טרם זוהתה". הופרכו:
  - כל רקורסיה אפינית מסדר 1 ומסדר 2 מודולו |D|, מודולו גורמיו, על השלמים ומעל GF(2) (חקירה 2, בקידוד z).
  - חוק אפיני v_{t+1} = M v_t + c מעל GF(p) על b, x ו־S: "סך הכול רכיבים עם חוק עקבי: 0" (חקירה 5).
  - "S3_2_projections_with_zero_contradictions = []" (חקירה 6).
  - נשאר פתוח: "F מסדר k > 1, F שתלויה בזמן, או F על המצב המלא".
  - מחלקות שהוגדרו ולא הוכרעו: (x∧a)∨b, AGL(1,37) (1,332 איברים), זיכרון k ו־Mealy (מפרטים, DRAFT/PROPOSED).
- **admissible set A:** ‏"χ_D(x) = 1 אם ורק אם 1 ≤ Q < … < Y ≤ 37 וגם 1 ≤ ABC ≤ 7" (chi_D).
- **Lyapunov V(x_n):** ‏"Σgaps=36 / Σslack=31 / ΣA+ΣAᶜ=703 / z mod 7 = c−1 holds on all of D ⇒ constant function on the state space; it separates no states and no orbits" (hd_struct). ההגדרה "Lyapunov = ln(שיפוע רגרסיה ליניארית)" ו־V(z) = 0.23545·z² − … פסולות ("אינו הגדרה של מעריך ליאפונוב"). הן נכתבו על 4,558 שורות מאוחדות, ולכן מופיעות ב־other_objects.
- **d(f(x),f(y)):** מטריקות על זוגות S11: d_J בטווח 1..6, d_L1x בטווח 1..148, d_L1S בטווח 2..62, עם אקסיומות מטריקה מאומתות (REPORT_investigation3 U1).
- **{f^n(x_0)}:** "המשך לשורות 329–350 הוא מנייה של D בסדר colex, ולא תחזית". חיזוי קדימה של 4 כללים: "0/326, 0/326, 0/325, 0/324". בכיוון הזמן הנכון, z±1, חזרה על Δz וממוצע Δz נותנים 0 התאמות.

**בדיקה**
- **x_n∈A ⟹ f(x_n)∈A** (מעטפת E2–E7 על S11, A = D_E): חריגות פרקוונציאליות E2 = 2, E3 = 0, E4 = 6, E5 = 4, E6 = 1, E7 = 9. המסקנה בקובץ: "אף אחד מהם אינו חוק… תיאור של טווח שנצפה" (תיעוד נגזר, ענף 2).
- **סגירת דיאגרמת צמידות/גורם:** ‏"mu_x and mu_K commute on D: failures = 0". ‏"z(μx x, μK a) = (|D| − 1) − (7·lex(x) + a − 1). כשלים על כל D: 0". ‏"rank_colex(μx x) = C − 1 − rank_lex(x)".
- **אי־התרחבות Lip(f)≤1:** ההיפוך μ הוא איזומטריה על כל זוגות S11: "אי־התאמות: d_J: 0, d_L1x: 0, d_L1S: 0". זה מקרה של Lip = 1.

### PG
**מדד**
- **|tP∩ℤ^d|:** ‏|D| = C(37,6) × 7 = 16,273,488. ‏|D_eff| = 16,202,683 (נדחו 70,805).
- נקודות D המפרות את E2–E7: 16,506, ‏10,202, ‏21,021, ‏1,470, ‏7,168 ו־31,164.
- ‏"D10: #points of D with c in A = 2,638,944 = 7·C(36,5); with 7 distinct = 13,634,544".
- ‏"product structure: every pair (A, c) with A∈Δ, c∈[7] is in D (no constraint links c to A except the derived D5–D9)".
- ‏n_S11/|D| = 53/493,136.
- הממדים f(P), ‏χ, ‏h* וספירת אי־יתירות של 36·Δ_7 לא נמצאו בקבצים שלי. ראו "מה נשאר פתוח".

**חישוב**
- ‏"Aut(D) = {id}, והאנטי־אוטומורפיזם היחיד של D הוא μx×μK" (192 איברים בלתי פריקים).
- ‏"⟨mu_x, mu_K⟩ ≅ Z_2 × Z_2 (מאומת). שזו כל Aut(Δ × K): לא הוכח" (corrected_spec). טענה זו סותרת את קודמתה. ראו סעיף הסתירות.

**בדיקה:** בדיקות ארהרט ושלמות P∩ℤ^d בקבצים שלי הן כולן על Δ של x בלבד, ולכן הועברו ל־other_objects.

### CO
**מדד**
- **ערך מטרה / monovariant:**
  - "החלק מזוגות ברי ההשוואה בסריג שגם מכבדים את סדר הזמן: 0.504081" (Dilworth/Mirsky; time_and_lattice: 260,162 זוגות, גובה 12, רוחב 475).
  - מונוטוניות לפי מפתחות: z ב־156/327, ‏Q ב־186, ‏Y ב־178, ‏ABC ב־190, הסכום ב־161, lex ב־166 (table7 בסדר הפוך).
  - אין monovariant לאורך המסלול.

**חישוב**
- **s_t→s_{t+1} בקבוצה חוקית:** "המגבלות (P1–P3, D1–D11) קובעות xₜ ∈ D לכל t; 328/328". ‏"F0 מעביר 16,273,488 נקודות, F1 מעביר 16,178,162. עלייה במעבר רק ב־166/327".
- **דטרמיננטות תת־מטריצות:** בקבצים שלי מופיעה רק דטרמיננטה של מטריצת הנתונים X_coord = [Q..y, Abc]: ‏"det של 7 השורות הראשונות = 41,688 (Bareiss)". הקובץ עצמו מסמן אותה "שרירותי", ובמקום אחר: "לא צוין מאילו 7 שורות נבנתה". אין בקבצים שלי דטרמיננטות של מערכת האי־שוויונות של 36·Δ_7.

**בדיקה: חסמים ושובך היונים**
- "כל מסלול של העתקה F: D → D מחזורי בסופו של דבר, טרום־מחזור + מחזור ≤ |D| = 16,273,488". אם המצב הוא z והכלל קבוע, האורך הוא "לפחות 1,749" (K18).
- ‏"counter with sum(slack)==36: no point passes (0 of 16,273,488)".
- Erdős–Szekeres על z: ‏LIS = 74, ‏LDS = 79, המכפלה 5,846 ≥ n.
- Schönheim: ‏t2: 666 תת־קבוצות, חסם 50, הרישא הראשונה שמכסה הכול 316, כיסוי חמדני 74. ‏t3: חסם 401, כיסוי חמדני 964.
- van der Waerden: ‏W(2,6) מחייב 6, ונמצאו 6–8.

## גרסאות שהוחלפו או תוקנו
- F-2, ‏F-7, ‏T1, ‏T14 ו־T18 בוטלו, כי רצו על table7 בסדר זמן הפוך (F-13). F-12 מחליף אותם בכיוון הזמן הנכון.
- "Modular Synchronization: ΔRank mod 7" תוקן ל־Δz mod 7 = ΔAbc mod 7. גרסה קודמת של הדוח קראה לזה "זהות של הקידוד".
- חקירה 6 נפסלה בכללותה (K7), וחקירה 7 נבנתה מחדש. בדיקת היחידה 1.6 נכשלה בגרסה מוקדמת (00233.output), ובגרסה הסופית "ALL 53 UNIT TESTS PASSED".
- מפרט חקירה 7 גרסה 1 (spec_v1.json, "PROPOSED") הוחלף במפרט החתום.
- ב־SPEC_DRAFT_S11 הגדרת S11 היא 1,749 רשומות. היא מחליפה את W328 (328 רשומות, table7) כאוכלוסייה הראשית.
- תיקונים על Δ בלבד (נפח, ‏C(14,6), נוסחת מוביוס, הדירוג הדואלי, השם "מטריצת ארהארט") מופיעים ב־other_objects.

## סתירות בתוך הענפים שלי
1. **Aut:**
   - REPORT_corrected_research §11.6 מוכיח Aut(D) = {id}.
   - corrected_spec §11 כותב "שזו כל Aut(Δ × K): לא הוכח".
   - הממצאים שהוגשו טוענים Aut(Δ×K) ≅ Z₂×Z₂, וזה סומן שקר.
   - BRANCH_MAPPING מכריע: "א מדבר על סימטריות של הפוליטופ, וב… על אוטומורפיזמים של הסדר".
2. **"דטרמיניסטי":**
   - REPORT_corrected_research §21.3–21.4 קובע "האם המערכת דטרמיניסטית: כן".
   - המיפוי (P9) וחקירה 2 (F14.2) קובעים שהקיום של f כטבלה הוא טאוטולוגיה, ולכן אינו מבחן.
3. **ממצאים כיווניים:** ב־FINDINGS_TABLE (hopeful-darwin) הממצאים הכיווניים T3, ‏T8, ‏T11 ו־T13–T21 עדיין מוצגים בסטטוס תקף, אף ש־N1–N2 ו־F-13 קובעים שהם רצו אחורה בזמן.
4. **אוכלוסייה:** ממצאי O (W328, 328 שורות) מוצגים כממצאים על הנתונים. המיפוי מגביל אותם ל־W328 בלבד, ולא ל־S11 המלא (1,749 שורות).
5. **"Lyapunov":** מוגדר בטקסט המודבק (λ < 0, "אטרקטור"). ענף 2 קובע שזו אינה הגדרה של מעריך ליאפונוב.

## מה נשאר פתוח (ספציפי)
- **DS:** זיהוי F מסדר k > 1 או F תלוית d על (A, c). המחלקות (x∧a)∨b, ‏μ, ‏AGL(1,37), Mealy ומכפלה מעוותת מוגדרות במפרט חקירה 7. הן הורצו רק על 150 רשומות ובשלבים 0–2 בלבד, ושלבים 3–10 לא בוצעו.
- **DS, אנדומורפיזם מונוטוני:** הבדיקה אם f שומרת את הסדר על 𝒟 לא בוצעה (מסומן במפורש "לא נבדק").
- **DS, Lip:** חסם Lip(f) ביחס ל־d_J, d_L1x או d_L1S על צעדי S11 לא חושב. קיים רק הנתון שצעד כיסוי אחד מזיז את כתובת colex בין 1 ל־324,632 (על Δ, ראו other_objects).
- **PG:** וקטור הפאות f(36·Δ_7), ‏χ, ‏h*־vector, חרוטים נורמליים וטריאנגולציה לא חושבו באף קובץ שלי, אחרי חיפוש בכל 12 הכינויים. על 𝒟 = Δ×[7] כמכפלה (ℤ⁷ / ℤ⁸) לא נמצאה הצגת H משותפת.
- **CO:** ‏TUM/TDI של מטריצת האי־שוויונות (A_gap או H), ‏integrality gap ואינדוקציית אינווריאנט לולאה לא מופיעים בקבצים שלי. הדטרמיננטה היחידה היא של מטריצת נתונים.
- **גבולות:** הגבול בין S10 ל־S11 תלוי במודל ("breaks_dependence"). העובדה הבלתי תלויה במודל היא: "Abc = 8 לא מופיע אחרי 2011-03-01".

## other_objects ("שני מקורות מספרים שונים")

| # | אובייקט | הרחבה / K | abc עם QWERTY? | אוכלוסייה | הטענה (מצוטטת) | קובץ | שורה |
|---|---|---|---|---|---|---|---|
| 1 | G_s(A) מסדר ראשון | K לפי המקטע / לא S11 | ראו הטענה | S9,S10 (לא S11) | אותו A חזר ב־S9 וב־S10 ואחריו המשכים שונים ⇒ הווקטור האורדינלי לבד לא מנווט את עצמו בסדר ראשון | discrete_combinatorial_system/FRAMEWORK.md | 87 |
| 2 | F(x) מסדר ראשון על המצב המלא | K לפי המקטע / לא S11 | ראו הטענה | 1981 (לא S11) | כפילות רצופה ב־1981 גוררת F(x)=x אבל המצב הבא שונה — סתירה בתנאי שהרישום נכון | discrete_combinatorial_system/FRAMEWORK.md | 88 |
| 3 | z±1, חזרה על Δz, ממוצע Δz, lookup | K לפי המקטע / לא S11 | ראו הטענה | S1–S11 | בכיוון הזמן הנכון בכל המקטעים: 0 התאמות ; אין מחזור ב־Δz | discrete_combinatorial_system/FRAMEWORK.md | 89 |
| 4 | Δ (x בלבד): A=(Q,W,E,R,T,Y) ∈ Δ | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 abc∈QWERTY | 1 ≤ Q < W < E < R < T < Y ≤ 37 ; A ∈ Δ נקודת שריג בסימפלקס 6 (M12) | discrete_combinatorial_system/FRAMEWORK.md | 27 |
| 5 | Δ (x בלבד): Δ (סימפלקס סדר 6־ממדי) | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 abc∈QWERTY | "סימפלקס סדר 6־ממדי, 7 קודקודים, ארהרט, נפח, אי־שוויונות הדוקים, נקודות פנימיות" (M12–M16) ; "יצוג H, קודקודים, L(t)" | discrete_combinatorial_system/DOMAINS_MAP.md | 15,34 |
| 6 | Δ (x בלבד): Hx ≤ b | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 (W328) K=7 | "Hx ≤ b. דרגת המטריצה 328×7" | discrete_combinatorial_system/DOMAINS_MAP.md | 14 |
| 7 | Δ (x בלבד): D3 (x_j − x_i ≥ j−i) | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 (W328) K=7 abc∈QWERTY | שורות הדוקות: D3.QW 53, D3.WE 44, D3.ER 65, D3.RT 65, D3.TY 55, D1.3 1 (שורה 291), D3.QR 1 (שורה 62), D5 1 (שורה 72), D11 0 ; 0 הפרות, נשמרות ב־342/342 | discrete_combinatorial_system/REGISTRY_LOG.md | 99 |
| 8 | Δ (x בלבד): Δ | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 abc∈QWERTY | "הצורה (סימפלקס, ארהרט, נפח, 7 קודקודים), AX1–AX4, L1–L4: יצוג H" — 74/74 PASS | discrete_combinatorial_system/REGISTRY_LOG.md | 81,105 |
| 9 | Δ (x בלבד): G (וקטור הפערים) — Q=36·Δ_7 | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 abc∈QWERTY | "gap map Delta->G: all images satisfy g0,g6>=0, g1..g5>=1, sum=36; injective (2,324,784 distinct images)" | branch2_direction_report/02_brave-brown_CHECK_LEDGER.csv | 3 |
| 10 | Δ (x בלבד): G | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 abc∈QWERTY | "¦G¦ by stars-and-bars = C(31+6,6) = 2,324,784 = ¦Delta¦ => gap map is a bijection" | branch2_direction_report/02_brave-brown_CHECK_LEDGER.csv | 4 |
| 11 | Δ (x בלבד): Δ | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 abc∈QWERTY (הזזה אפינית של Q=36·Δ_7) | "Delta = lattice points of 6-simplex {g in Z^7: g>=0, sum g = 31} (affine image); 7 vertices = [(32,33,34,35,36,37), (1,33,34,35,36,37), (1,2,34,35,36,37), …" | branch2_direction_report/02_brave-brown_CHECK_LEDGER.csv | 90 |
| 12 | Δ (x בלבד): Δ | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 abc∈QWERTY | "bounded: Delta inside box [1,32]x[2,33]x...x[6,37]; every coordinate window has width 32" | branch2_direction_report/02_brave-brown_CHECK_LEDGER.csv | 93 |
| 13 | Δ (x בלבד): 7 אי־שוויונות סמוכים | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 abc∈QWERTY | "local => global: 7 adjacent inequalities imply x_j - x_i >= j-i and k <= x_k <= 31+k (telescoping; exhaustive over Delta)" | branch2_direction_report/02_brave-brown_CHECK_LEDGER.csv | 104 |
| 14 | Δ (x בלבד): צעד יחידה בחלון המקומי | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 (W328) K=7 | "every unit move from a data row that respects the local window stays in Delta (all rows, all k, both directions)" | branch2_direction_report/02_brave-brown_CHECK_LEDGER.csv | 106 |
| 15 | Δ (x בלבד): Hx ≤ b | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 (W328) K=7 | "H-representation Hx <= b (7 rows) holds for all 328 rows" | branch2_direction_report/02_brave-brown_CHECK_LEDGER.csv | 123 |
| 16 | Δ (x בלבד): Hx ≤ b | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 (W328) K=7 (הזזה של Q=36·Δ_7) | "slack of row j of Hx<=b equals g'_j; slacks sum to 31 (one equality), all rows" | branch2_direction_report/02_brave-brown_CHECK_LEDGER.csv | 124 |
| 17 | Δ (x בלבד): ext(Δ) | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 abc∈QWERTY | "exactly 7 vertices; each is a lattice point of Delta; no data row is a vertex" | branch2_direction_report/02_brave-brown_CHECK_LEDGER.csv | 126 |
| 18 | Δ (x בלבד): חלונות מיקום וזוג | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 (W328) K=7 | "position window Q in [1,32]… Y in [6,37] (width 32)"; "sum window [21,207]; observed [41,182]" | branch2_direction_report/02_brave-brown_CHECK_LEDGER.csv | 127-148 |
| 19 | Δ (x בלבד): S₇ על 7 הרפיונות | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 (W328) K=7 | "shape symmetry: all 5040 permutations of the 7 slacks map every data row into Delta (S7 preserves g>=0, sum=31)" | branch2_direction_report/02_brave-brown_CHECK_LEDGER.csv | 151 |
| 20 | Δ (x בלבד): D3 (x_j−x_i ≥ j−i) | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 (W328) K=7 | "D3.QW: W-Q >= 1; min 1, max 21, tight rows 53" … "D3.TY: Y-T >= 1; min 1, max 21, tight rows 55" ; D3.QT, D3.QY, D3.WY: tight rows 0 | branch2_direction_report/02_brave-brown_CHECK_LEDGER.csv | 190-204 |
| 21 | Δ (x בלבד): L_Δ(31) | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 abc∈QWERTY | "Ehrhart L(31) = C(37,6) formula = 2324784 ; DP lattice count = 2324784" | branch2_direction_report/02_brave-brown_CHECK_LEDGER.csv | 1113 |
| 22 | Δ (x בלבד): נפח הסימפלקס | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "Simplex_Volume = 31^6/6! = 108,211.77" מול "1,232,644.00" — ✗ (תוקן) | branch2_direction_report/02_brave-brown_CHECK_LEDGER.csv | 944 |
| 23 | dz | K לפי המקטע / לא S11 | ראו הטענה | 4,558 שורות מאוחדות (לא S11) | "Delta Momentum Rule G_momentum(dz): dz_t = -0.4728 * dz_{t-1} + -1180.64" | branch2_direction_report/02_brave-brown_CHECK_LEDGER.csv | 2263 |
| 24 | Σ slack | K לפי המקטע / לא S11 | ראו הטענה | 4,558 שורות מאוחדות | "Slack Invariant: Sum of slack values g_i = 31 — Active & Verified" | branch2_direction_report/02_brave-brown_CHECK_LEDGER.csv | 2264 |
| 25 | Δ (x בלבד): ext(Δ) | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 abc∈QWERTY | "exactly 7 vertices; each is a lattice point of Delta; no data row is a vertex" (מרחב ✅) | branch_mapping_report.zip!MOR_mapping/╫ó╫á╫ú_2_brave-brown-zobtpd/02_brave-brown_ALL_CHECKS.md | 239 |
| 26 | Δ (x בלבד): 7 אי־שוויונות סמוכים | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 abc∈QWERTY | "local => global: 7 adjacent inequalities imply x_j - x_i >= j-i and k <= x_k <= 31+k" | branch_mapping_report.zip!MOR_mapping/╫ó╫á╫ú_2_brave-brown-zobtpd/02_brave-brown_ALL_CHECKS.md | 217 |
| 27 | Δ (x בלבד): L_Δ(31) | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 abc∈QWERTY | "Ehrhart L(31) = C(37,6) formula = 2324784 ; DP lattice count = 2324784" | branch_mapping_report.zip!MOR_mapping/╫ó╫á╫ú_2_brave-brown-zobtpd/02_brave-brown_ALL_CHECKS.md | 1316 |
| 28 | Δ (x בלבד): Vol(Δ) מול ארהרט | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "Vol = 108,211.779" שהוגש ❌ ; T02: 887,503,681/720 = 1,232,644.0014 ; "נפח רציף אינו תכונה של מערכת בדידה. מספר הנקודות השלמות (ארהרט) הוא הגודל הנכון" | branch_mapping_report.zip!MOR_mapping/╫ó╫á╫ú_2_brave-brown-zobtpd/02_brave-brown-zobtpd_CHECK_BY_CHECK.md | 43 |
| 29 | Δ (x בלבד): Δ ∩ {Q > 23} | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "Q > 23 = C(13,6) = 1,716" ❌ ; נכון: C(14,6) = 3,003 ; "y < 11 = 210" ✅ | branch_mapping_report.zip!MOR_mapping/╫ó╫á╫ú_2_brave-brown-zobtpd/02_brave-brown-zobtpd_CHECK_BY_CHECK.md | 75-76 |
| 30 | Δ (x בלבד): חסמי Δ | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "[1..32] … [6..37], סכום [21, 207]" ✅ | branch_mapping_report.zip!MOR_mapping/╫ó╫á╫ú_2_brave-brown-zobtpd/02_brave-brown-zobtpd_CHECK_BY_CHECK.md | 73 |
| 31 | Δ (x בלבד): G, S | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 (Q=36·Δ_7) | "ΣG = 36, ΣS = 31, [0,1,1,1,1,1,0]·G = y−Q" — TAUT (זהויות אלגבריות) | branch_mapping_report.zip!MOR_mapping/╫ó╫á╫ú_2_brave-brown-zobtpd/02_brave-brown-zobtpd_CHECK_BY_CHECK.md | 66 |
| 32 | Δ (x בלבד): μ_x על Δ | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "μ_x מעביר את Δ לעצמו, והיא אינבולוציה" (0 כשלים) ; "הזזה מעגלית של ה־slack שומרת על Δ" ; ביחס לסדר Aut(Δ,≤) = {id} | branch_mapping_report.zip!MOR_mapping/╫ó╫á╫ú_2_brave-brown-zobtpd/02_brave-brown-zobtpd_CHECK_BY_CHECK.md | 117-119 |
| 33 | Δ (x בלבד): L(31) | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "הגודל המתאים למערכת בדידה הוא מספר הנקודות השלמות, L(31) = C(37,6) (ארהרט), ולא נפח רציף" | branch_mapping_report.zip!MOR_mapping/╫ó╫á╫ú_2_brave-brown-zobtpd/02_brave-brown-zobtpd_WHAT_SHOULD_HAVE_BEEN_DONE.md | 45 |
| 34 | Δ (x בלבד): (Δ, ≤) | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "min ו־max רכיביים של וקטורים עולים ממש נשארים עולים ממש. ולכן (Δ, ≤) הוא תת־סריג של ℤ⁶, ואיזומורפי ל־J([6]×[31])" — הוכחה במקום דגימה | branch_mapping_report.zip!MOR_mapping/╫ó╫á╫ú_2_brave-brown-zobtpd/02_brave-brown-zobtpd_WHAT_SHOULD_HAVE_BEEN_DONE.md | 143 |
| 35 | Δ (x בלבד): E(x_k) על Δ | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "להראות שהממוצעים k·38/7 הם ממוצע מדויק על Δ (משפט)" | branch_mapping_report.zip!MOR_mapping/╫ó╫á╫ú_2_brave-brown-zobtpd/02_brave-brown-zobtpd_WHAT_SHOULD_HAVE_BEEN_DONE.md | 93 |
| 36 | "Lyapunov", V(z) | K לפי המקטע / לא S11 | ראו הטענה | 4,558 שורות מאוחדות (לא S11) | "Lyapunov = ln(שיפוע רגרסיה ליניארית) אינו הגדרה של מעריך ליאפונוב. V(z) נבנה מרגרסיה" — פסול מהיסוד | branch_mapping_report.zip!MOR_mapping/╫ó╫á╫ú_2_brave-brown-zobtpd/02_brave-brown_FULL_178_FILES.md | 208 |
| 37 | Δ (x בלבד): Δ | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "Δ ≅ J([6]×[31]): סריג חלוקתי, בגובה 186" ; "Ehrhart L(t) = C(t+6,6)" ; "הנפח הרציף 31⁶/6! אינו גודל של המערכת הבדידה. לדווח במקומו על L(31) = C(37,6)" | branch_mapping_report.zip!MOR_mapping/╫ó╫á╫ú_2_brave-brown-zobtpd/02_brave-brown_PROPER_PROTOCOL_2026.md | 97,239-241 |
| 38 | מחלקות f (כיול בשתילה) | K לפי המקטע / לא S11 | ראו הטענה | נתונים סינתטיים (כיול השיטה ל־S11) | "PASS 3.3c planted join with c: law found" ; "PASS 5.1 planted g = (5, 11) on every step: found with exact images" ; "PASS 3.6 planted memory-2 rule: C2 with k = 2 gains more than k = 1" ; "ALL 53 UNIT TESTS PASSED" | branch_mapping_report.zip!MOR_mapping/╫ó╫á╫ú_4_focused-ramanujan-rznyro/inv7_tests.txt | 35,49,53,56 |
| 39 | חסם Schönheim | K לפי המקטע / לא S11 | ראו הטענה | נתונים סינתטיים (כיול) | "PASS 7.3 Schonheim bound for the Fano plane C(7,3,2) = 7" ; "PASS 7.3 Kruskal-Katona: m = C(10,6) sets have minimum 2-shadow C(10,2)" | branch_mapping_report.zip!MOR_mapping/╫ó╫á╫ú_4_focused-ramanujan-rznyro/inv7_tests.txt | 46-47 |
| 40 | Δ (x בלבד): Vol(Δ) | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "Vol = 31⁶/6! ¦ 108,211.779 ¦ 887,503,681/720 = 1,232,644.001388…" ❌ שקר ; "הנפח הרציף של {1≤x₁≤…≤x₆≤37} הוא 36⁶/6! = 3,023,308.8" | AUDIT_REPORT_blind_audit.md | 47 |
| 41 | Δ (x בלבד): A_gap, b_gap, b_slack | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 (1,749) K=7 (Q=36·Δ_7) | "A_gap, rank=6, 1ᵀA_gap=0, b_gap, b_slack, ΣG=36 ו־ΣS=31 ב־1,749/1,749 שורות וב־2,324,784/2,324,784 שישיות, וגם [0,1,1,1,1,1,0]·G = y−Q" — זהויות אלגבריות | AUDIT_REPORT_blind_audit.md | 75 |
| 42 | Δ (x בלבד): E_supp (6×37), L(31) | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "כל 222 התאים זהים בין הנוסחה למנייה. כל סכומי השורות שווים ל־2,324,784, וכל סכומי העמודות ל־376,992 = C(36,5). L(31)=C(37,6)" | AUDIT_REPORT_blind_audit.md | 79 |
| 43 | Δ (x בלבד): μ_x על Δ | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "μ_x(x) = −J_rev·x + 38·1 ממפה את Δ ל־Δ, אינבולוציה, G(μx)=J₇G(x), S(μx)=J₇S(x)" (0 כשלים על כל Δ) ; "39−x ממפה את Δ ל־{2..38}… רק 1,441/1,749 שורות S11 נשארות ב־[1,37]" | AUDIT_REPORT_blind_audit.md | 129,134 |
| 44 | Δ (x בלבד): סימטריות הסימפלקס | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 abc∈QWERTY | "ב־slack, Δ שקול ל־{s∈ℤ₊⁷ : Σs=31}, וכל תמורה של 7 קואורדינטות ה־slack היא סימטריה שלמה (lattice‑preserving) של הסימפלקס… מכילה עותק של S₇ (סדר 5,040)" ; "Aut(Δ×K) ≅ Z₂×Z₂" ❌ | AUDIT_REPORT_blind_audit.md | 131 |
| 45 | Δ (x בלבד): (Δ,≤) | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "סריג דיסטריבוטיבי חסום, גובה 186, 0̂=[1..6] (rank 0), 1̂=[32..37] (rank 2,324,783), סגירות meet/join" (1,530,375 זוגות מ־S11 ועוד 10⁶ זוגות אקראיים) ; "¦[x,y]¦ = Π(y_k−x_k+1) כאשר x_{k+1}>y_k" 1,170/1,170 | AUDIT_REPORT_blind_audit.md | 159,161 |
| 46 | Δ (x בלבד): d_L1x על (Δ,≤) | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "d_L1x = Σ¦x_k − y_k¦ … המרחק בסריג (Δ, ≤): מספר צעדי הכיסוי הקצר ביותר" ; "r(x) = Σ(x_k − k), והסריג מודולרי. לכן מרחק הכיסוי הוא r(x∨y) − r(x∧y) = Σ¦x_k − y_k¦" ; גרף הכיסוי: 2,324,784 צירופים, 11,686,752 זוגות כיסוי ; | MOR_complete_export_all_scripts_and_outputs.zip!complete_export/B_repository_files_final_state/investigation3/REPORT_investigation3_U1_U2.md | 27,34-44 |
| 47 | Δ (x בלבד): כתובת colex מול d_L1x | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "צעד כיסוי אחד, כלומר d_L1x שווה ל־1, משנה את דירוג colex בין 1 ל־324,632. הפרש בכתובת לא מודד קרבה" | MOR_complete_export_all_scripts_and_outputs.zip!complete_export/B_repository_files_final_state/investigation3/REPORT_investigation3_U1_U2.md | 48 |
| 48 | Δ (x בלבד): (Δ, ≤) | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "(Δ, ≤) הוא סריג דיסטריבוטיבי. פונקציית הדרגה היא r(x) = Σ(x_k − k), בטווח [0, 186]. נספרו 11,686,752 זוגות כיסוי" ; "Aut(Δ) = Aut(D) = {id}" | MOR_complete_export_all_scripts_and_outputs.zip!complete_export/A_conversation_message_by_message/user_messages/0008.txt | 55-56 |
| 49 | Δ (x בלבד): P = {x ∈ R^6 : x1≥1, x_{k+1}−x_k≥1 (k=1..5), x6≤37} | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 abc∈QWERTY | "vertex V0 (inequality 0 dropped) = [32,33,34,35,36,37] ; slack of dropped inequality = 31" … "vertex V6 (inequality 6 dropped) = [1,2,3,4,5,6] ; slack of dropped inequality = 31" ; "all_vertices_in_Delta = True" | MOR_complete_export_all_scripts_and_outputs.zip!complete_export/B_repository_files_final_state/inputs_investigation2_original_branch/investigation2_original/examiner_recomputation/results/stage0_core_output.txt | 52-62 |
| 50 | Δ (x בלבד): ext(P) | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "all_vertices_integer = True" | MOR_complete_export_all_scripts_and_outputs.zip!complete_export/B_repository_files_final_state/inputs_investigation2_original_branch/investigation2_original/examiner_recomputation/results/stage0_core_output.txt | 60 |
| 51 | Δ (x בלבד): Vol(P) | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "det(V1-V0,...,V6-V0) = 887503681" ; "affinely_independent_(det!=0) = True" ; "Vol(P)_exact = 887503681/720" ; "Vol(P)==31^6/6! = True" | MOR_complete_export_all_scripts_and_outputs.zip!complete_export/B_repository_files_final_state/inputs_investigation2_original_branch/investigation2_original/examiner_recomputation/results/stage0_core_output.txt | 63-68 |
| 52 | Δ (x בלבד): s(x) (וקטור ה־slack של 7 האי־שוויונות) | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 (הזזה אפינית של Q=36·Δ_7) | "slack_map: all s >= 0 = True" ; "slack_map: all sum(s)==31 = True" ; "slack_map: injective on Delta = True" ; "slack_of_vertices_equals_31*identity = True" | MOR_complete_export_all_scripts_and_outputs.zip!complete_export/B_repository_files_final_state/inputs_investigation2_original_branch/investigation2_original/examiner_recomputation/results/stage0_core_output.txt | 49-51,69 |
| 53 | Δ (x בלבד): ייצוג בריצנטרי | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "31*x == sum_j s_j(x) V_j for all x in Delta = True" | MOR_complete_export_all_scripts_and_outputs.zip!complete_export/B_repository_files_final_state/inputs_investigation2_original_branch/investigation2_original/examiner_recomputation/results/stage0_core_output.txt | 70 |
| 54 | Δ (x בלבד): Δ, תיבה | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "Delta_count_by_exhaustive_enumeration = 2324784" = C(37,6) ; "count_of_s_in_Z7_nonneg_sum_31_by_DP = 2324784" ; "Delta_inside_box_prod[k,31+k] = True" ; "lattice_points_of_box_prod[k,31+k] (=32^6) = 1073741824" ; "Delta | MOR_complete_export_all_scripts_and_outputs.zip!complete_export/B_repository_files_final_state/inputs_investigation2_original_branch/investigation2_original/examiner_recomputation/results/stage0_core_output.txt | 44-48,72-81 |
| 55 | Δ (x בלבד): P (JSON של stage0) | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | אותם ערכים כ־stage0_core_output.txt: vertices, det = 887503681, Vol = 887503681/720, slack sum 31 | MOR_complete_export_all_scripts_and_outputs.zip!complete_export/B_repository_files_final_state/inputs_investigation2_original_branch/investigation2_original/examiner_recomputation/results/stage0_core.json | — |
| 56 | Δ (x בלבד): P = {x ∈ ℝ^6 : x1 ≥ 1, x(k+1) − x(k) ≥ 1, x6 ≤ 37} | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 abc∈QWERTY | "עבור x שלם, התנאי x(k+1) − x(k) ≥ 1 שקול ל־x(k+1) > x(k). לכן P ∩ ℤ^6 = Δ" ; "Δ היא בדיוק קבוצת הנקודות השלמות של סימפלקס בממד 6" | MOR_complete_export_all_scripts_and_outputs.zip!complete_export/B_repository_files_final_state/inputs_investigation2_original_branch/investigation2_original/examiner_recomputation/REPORT_corrected_research.md | 78-79 |
| 57 | Δ (x בלבד): ext(P), conv | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 abc∈QWERTY | קודקודים מ־7 מערכות משוואות: [[32..37],[1,33..37],…,[1..6]], כולם שלמים וב־Δ ; "det(V1−V0, …, V6−V0) = 887503681… P הוא סימפלקס בממד 6" ; "s(V_j) = 31·e_j… x = Σ (s_j/31)·V_j… 31·x = Σ s_j(x)·V_j אומתה בשלמים על כל Δ" | MOR_complete_export_all_scripts_and_outputs.zip!complete_export/B_repository_files_final_state/inputs_investigation2_original_branch/investigation2_original/examiner_recomputation/REPORT_corrected_research.md | 80-82 |
| 58 | Δ (x בלבד): Vol(P) מול ¦P∩ℤ^6¦ | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "Vol(P) = ¦det¦/6! = 887503681/720 = 31^6/6!" ; ¦Δ¦ = C(37,6) = 2,324,784 ; ספירת DP של s ≥ 0, Σs = 31: 2,324,784 | MOR_complete_export_all_scripts_and_outputs.zip!complete_export/B_repository_files_final_state/inputs_investigation2_original_branch/investigation2_original/examiner_recomputation/REPORT_corrected_research.md | 73-75,83 |
| 59 | Δ (x בלבד): x(k) | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "x(k) ≥ x1 + (k−1) ≥ k ו־x(k) ≤ x6 − (6−k) ≤ 31 + k. כל החסמים מושגים: x1 [1, 32] … x6 [6, 37]. סכום הששייה נע בין [21, 207]" | MOR_complete_export_all_scripts_and_outputs.zip!complete_export/B_repository_files_final_state/inputs_investigation2_original_branch/investigation2_original/examiner_recomputation/REPORT_corrected_research.md | 84 |
| 60 | Δ (x בלבד): ספירות בנוסחה סגורה | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "E4: Q > 23… C(14,6) = 3,003" ; "E5: C(10,6) = 210" ; "E6: … בהכלה והפרדה: 1,024" ; "E7: … Σx < 41: 1,231 ; Σx > 182: 3,221" ; "μx שולח סכום s ל־228 − s" | MOR_complete_export_all_scripts_and_outputs.zip!complete_export/B_repository_files_final_state/inputs_investigation2_original_branch/investigation2_original/examiner_recomputation/REPORT_corrected_research.md | 164-171 |
| 61 | Δ (x בלבד): A_gap, b_gap, b_slack | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 (Q=36·Δ_7) | "rank(A_gap) = 6… 1_7ᵀ·A_gap = 0" ; "ΣG = (x1−1) + Σ(x(k+1)−x(k)) + (37−x6) = 36… לכל x ∈ ℤ^6" ; "התוכן האמיתי נמצא באי־השוויונות: x ∈ Δ אם ורק אם G ≥ (0,1,1,1,1,1,0)" — 0 אי־התאמות על כל Δ ; A_gap = [[1,0,0,0,0,0],[-1,1 | MOR_complete_export_all_scripts_and_outputs.zip!complete_export/B_repository_files_final_state/inputs_investigation2_original_branch/investigation2_original/examiner_recomputation/REPORT_corrected_research.md | 175-181 |
| 62 | Δ (x בלבד): G על S11 | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 (1,749) K=7 abc∈QWERTY | "המינימום בכל עמודה של G: [0, 1, 1, 1, 1, 1, 0]. של S: [0, 0, 0, 0, 0, 0, 0]. המקסימום בכל עמודה של G: [23, 27, 30, 25, 27, 22, 26]" (כל אחד משבעת האי־שוויונות הדוק בשורה כלשהי של S11) | MOR_complete_export_all_scripts_and_outputs.zip!complete_export/B_repository_files_final_state/inputs_investigation2_original_branch/investigation2_original/examiner_recomputation/REPORT_corrected_research.md | 184 |
| 63 | Δ (x בלבד): E_supp | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "E[k, v−1] = C(v−1, k)·C(37−v, 5−k)" ; 0 תאים שונים מהספירה ; סכומי עמודות C(36,5) = 376,992 ; "תיקון שם: זו לא 'מטריצת ארהארט'" | MOR_complete_export_all_scripts_and_outputs.zip!complete_export/B_repository_files_final_state/inputs_investigation2_original_branch/investigation2_original/examiner_recomputation/REPORT_corrected_research.md | 188-194 |
| 64 | Δ (x בלבד): μx על Δ | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "μx שולח את Δ לתוך עצמו, והוא אינבולוציה" — כשלים 0 ; "G(μx x) = J7·G(x)… S(μx x) = J7·S(x)" כשלים 0 | MOR_complete_export_all_scripts_and_outputs.zip!complete_export/B_repository_files_final_state/inputs_investigation2_original_branch/investigation2_original/examiner_recomputation/REPORT_corrected_research.md | 371-374 |
| 65 | Δ (x בלבד): הפרעות x ↦ x ± e_k | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 (1,749) K=7 | "בסך הכול 20,988 ניסיונות: 17,605 נשארים ב־Δ, ו־3,383 יוצאים" ; "ΔG = A_gap·(±e_k) משנה בדיוק שני מרווחים סמוכים… גם מחוץ ל־Δ" | MOR_complete_export_all_scripts_and_outputs.zip!complete_export/B_repository_files_final_state/inputs_investigation2_original_branch/investigation2_original/examiner_recomputation/REPORT_corrected_research.md | 555-557 |
| 66 | Δ (x בלבד): P | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 abc∈QWERTY | "נגדיר P = { x ∈ ℝ^6 : x1 ≥ 1, x(k+1) − x(k) ≥ 1, x6 ≤ 37 }… לכן P ∩ ℤ^6 = Δ" (גרסה מסומנת של אותו דוח) | MOR_complete_export_all_scripts_and_outputs.zip!complete_export/B_repository_files_final_state/inputs_investigation2_original_branch/investigation2_original/examiner_recomputation/results/report_marked.md | 79 |
| 67 | Δ (x בלבד): G | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 (Q=36·Δ_7) | "x ∈ Δ אם ורק אם G ≥ (0,1,1,1,1,1,0)" | MOR_complete_export_all_scripts_and_outputs.zip!complete_export/B_repository_files_final_state/inputs_investigation2_original_branch/investigation2_original/examiner_recomputation/results/report_marked.md | 179 |
| 68 | Δ (x בלבד): הפרעות ±e_k | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 (1,749) K=7 | "20,988 ניסיונות: 17,605 נשארים ב־Δ, ו־3,383 יוצאים" | MOR_complete_export_all_scripts_and_outputs.zip!complete_export/B_repository_files_final_state/inputs_investigation2_original_branch/investigation2_original/examiner_recomputation/results/report_marked.md | 556 |
| 69 | Δ (x בלבד): הפרעות ±e_k | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 (1,749) K=7 | "perturb_total": 20988 ; "perturb_stay": 17605 ; "perturb_leave": 3383 ; "perturb_sumG36_incl_outside_Delta": 20988 (PROOF) | MOR_complete_export_all_scripts_and_outputs.zip!complete_export/B_repository_files_final_state/inputs_investigation2_original_branch/investigation2_original/examiner_recomputation/results/c3.json | 474 |
| 70 | Δ (x בלבד): אינווריאנטים אפיניים a·b_t = c | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 (1,749) K=7 — זמן כאינדקס | "אינווריאנט אחד ידוע מראש מהגדרת המרחב: סכום הביטים הוא שש" ; p2, p3, p5, p7, p37: דרגה 37, "ממד מרחב האינווריאנטים" 1 ; "אין אינווריאנט מעבר לזה שידוע מהגדרת המרחב" | MOR_complete_export_all_scripts_and_outputs.zip!complete_export/B_repository_files_final_state/investigation3/REPORT_investigation5_structures.md | 11-19,124 |
| 71 | Δ (x בלבד): I1 אינווריאנטים אפיניים | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 (1,749) K=7 | "rank_of_B_with_constant": 37, "affine_invariants_dimension": 1 (p2,p3,p5,p7,p37) ; "I1_note_known_invariant": "sum of the 37 membership bits = 6 for every record (definition of the space)" | MOR_complete_export_all_scripts_and_outputs.zip!complete_export/B_repository_files_final_state/investigation3/results/structures.json | 3-24 |
| 72 | Δ (x בלבד): L(31), E_supp | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "Ehrhart L(31) = C(37,6) formula = 2324784 ; DP lattice count = 2324784" ; "¦Delta¦ (enumeration) = 2324784 ; L(31)==¦Delta¦: True" ; "differing cells = 0" ; column sums = C(36,5) = 376992 | agent2_examiner_package/earlier_runs/blind_agent_scripts_rerun_outputs/T08.txt | 16-24 |
| 73 | Δ (x בלבד): Simplex_Volume | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "✗ ¦ Simplex_Volume = 31^6/6! = 108,211.77 ¦ 1,232,644.00" | analysis_scripts/verify_claims/verify_formulas_output.txt | 2 |
| 74 | Δ (x בלבד): זהויות המרווחים | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 (1,749) K=7 (Q=36·Δ_7) | "Gap_Sum_Identity = 36 ¦ כל 2,324,784 השישיות: True ¦ S11: 1749/1749" ; "Slack_Sum_Identity = 31 ¦ כל המרחב: True" ; "Internal_Gaps_Sum = y − Q" | analysis_scripts/verify_claims/verify_formulas_output.txt | 4-6 |
| 75 | Δ (x בלבד): mu(x) = 38 − x | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "Complement_Operator mu(x) = 38 − x: אינוולוציה וסגור במרחב ¦ כל המרחב: אינוולוציה True, נשאר ב־1..37 True ¦ S11: 1749/1749" | analysis_scripts/verify_claims/verify_formulas_output.txt | 11 |
| 76 | G_linear(z) | K לפי המקטע / לא S11 | ראו הטענה | 4,558 שורות מאוחדות (אובייקט אחר) | "z_{t+1} = 0.5291 * z_t + 6792207.38" (r = 0.5291, R² = 0.27999) ; "dz_t = -0.4728 * dz_{t-1} + -1180.64" | analysis_scripts/full_4558/final_overall_transition_rules.csv | 2-3 |
| 77 | "שלושה סוגי הדוקות" | K לפי המקטע / לא S11 | ראו הטענה | 4,558 שורות מאוחדות (אובייקט אחר) | "הדוקות קצה (Edge Constraints): מגבלות התוחמות את גבולות הסימפלקס…" ; "הדוקות פנימיות… חוקי האינרציה, התנופה Δz" ; "הדוקות גורפות… N_viable" ; "מנגנוני־על… לאורך 4,558 התצפיות" | analysis_scripts/full_4558/pasted_tightenings_and_meta_mechanisms.md | 3-13 |
| 78 | Δ (x בלבד): גרף השכנות | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 (W328) K=7 | "math_axioms.txt: מינימום 4, מקסימום 12, התפלגות {4:1, 6:13, 7:8, 8:45, 9:43, 10:100, 11:46, 12:72}" (מספר השכנים) | analysis_scripts/GAPS.md | 117 |
| 79 | Δ (x בלבד): Δ | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "[השם 'ארהארט' תוקן ל'מטריצת התמיכה'; ארהארט: L(t) = C(t+6,6)]" ; "פולינום ארהארט הוא L(t) = C(t+6, 6), ספירת נק…" | analysis_scripts/math_corrected/corrected_spec.txt | 43,144 |
| 80 | Δ (x בלבד): Vol(Δ) | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "Continuous_Simplex_Volume_Vol(Delta) = 31^6 / 6! = 887,503,681 / 720 = 1,232,644.0013888888 [תוקן]" | analysis_scripts/math_corrected/corrected_spec.txt | 7 |
| 81 | Δ (x בלבד): A_gap | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 (1,749) K=7 (Q=36·Δ_7) | "Rank(A_gap) = 6 · 1_7^T @ A_gap = 0 · b_gap = [-1,0,0,0,0,0,37] · b_slack = [-1,-1,-1,-1,-1,-1,37]" ; "1^T G = 36 (1749/1749) · 1^T S = 31 (1749/1749)" | analysis_scripts/math_corrected/corrected_spec.txt | 37-38 |
| 82 | Δ (x בלבד): (Δ,≤) | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 abc∈QWERTY (סריג הסדר) | "Distributive lattice, גובה 6·(37−6) = 186 · Meet/Join רכיביים סגורים ב־Δ · Bottom = [1..6] (rank 0) · Top = [32..37] (rank 2,324,783)" ; "⟨mu_x, mu_K⟩ ≅ Z_2 × Z_2 (מאומת). שזו כל Aut(Δ × K) — לא הוכח" | analysis_scripts/math_corrected/corrected_spec.txt | 106,128 |
| 83 | V(z), λ | K לפי המקטע / לא S11 | ראו הטענה | 4,558 שורות מאוחדות (אובייקט אחר) | "V(z) = - integral ( G(z) - z ) dz… V(z) = 0.23545 * z^2 - 6,792,207.38 * z + C" ; "מכיוון שמעריך ליאפונוב שלילי (λ < 0), המערכת יציבה… ומתכנסת לאטרקטור" ; G(z) = 0.5291·z + 6,792,207.38 | analysis_scripts/full_4558/pasted_formulas_7_components.md | 6-10,41-45 |
| 84 | Δ (x בלבד): הפרעות ±1 (T19) | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 (1,749) K=7 | "total perturbed vectors = 20988 ; remain in Delta = 17605 ; leave = 3383" | analysis_scripts/blind_audit.tar.gz | 1956 |
| 85 | Δ (x בלבד): L(31) (T08) | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "Ehrhart L(31) = C(37,6) formula = 2324784 ; DP lattice count = 2324784" | analysis_scripts/blind_audit.tar.gz | 1996 |
| 86 | F על נקודות הסריג | K לפי המקטע / לא S11 | ראו הטענה | S1–S11 לפי מקטע (Σg = N_A − 6) | "x_{t+1} = F(x_t, x_{t−1}, …), כאשר F פועלת על נקודות הסריג והאילוצים רק מגבילים את התחום שלה" ; מדדים: "M1 מרחק שריג L1: Σ_i ¦x_i(t+1) − x_i(t)¦" ; ייחוס: כל הזוגות הלא־עוקבים באותו מקטע | analysis_scripts/lattice_path/lattice_path.py | 1-8 |
| 87 | Δ (x בלבד): λ_k = x_k − k | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "λ_k = x_k − k maps Δ bijectively onto partitions in a 6×31 box (0≤λ1≤…≤λ6≤31) ¦ 2,324,784 images" ; "row-sum count N(s), s=21..207, equals the coefficients of the Gaussian binomial [37 choose 6]_q ¦ 187 coefficients" ;  | branch_mapping_report.zip!MOR_mapping/╫ó╫á╫ú_1_hopeful-darwin-6rj5pd/hd_struct.txt | 2-4 |
| 88 | Δ (x בלבד): Hx ≤ b (7 שורות) | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 abc∈QWERTY | "המערכת היא Hx ≤ b, עם 7 אי־שוויונות לינאריים על x. נוספים עליהם שני אי־שוויונות על c: 1 ≤ c ≤ 7" ; שורות H: (−1,0,0,0,0,0) b=−1 [x₁−1] ; (1,−1,0,0,0,0) b=−1 [x₂−x₁−1] … (0,0,0,0,0,1) b=37 [37−x₆] ; "מספר הקודקודים 7… אף | discrete_combinatorial_system/sources/zip_B_scripts_all/scripts/build_axioms_report.py | 45-49,85-88 |
| 89 | Δ (x בלבד): g′ (רפיונות של Hx ≤ b) | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 (W328) K=7 (ערך הספירה בקובץ JSON חיצוני) | "הזהות: סכום שבעת המרווחים תמיד 31. מספר אי־השוויונות ההדוקים (שמתקיימים בשוויון) בכל שורה: {J['tight']}. שורה עם 0 אי־שוויונות הדוקים היא נקודה פנימית של הצורה" ; חלון לזוג קואורדינטות [j−i, 31+j−i] | discrete_combinatorial_system/sources/zip_B_scripts_all/scripts/build_axioms_report.py | 89-94 |
| 90 | Δ (x בלבד): מוסכמת המרווחים | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "אצלך g1 = Q−1. אצל הסוכן g1 = Q. לכן ΣG = 36 מול 38" ; "היסט של 1. ΣS = 31 בשתיהן" | branch_mapping_report.zip!MOR_mapping/00_╫í╫Ö╫¢╫ò╫¥_╫ò╫º╫¿╫Ö╫ÿ╫¿╫Ö╫ò╫á╫Ö╫¥/BRANCH_MAPPING_REPORT_ALL_5_BRANCHES.md | 559,666 |
| 91 | Δ (x בלבד): חבורת הסימטריה | הרחבה 31 (K לא רלוונטי) | לא כלול | S11 K=7 | "brave-brown ו־R1 (11.1): מכילה S₇ (תמורות slack). R1: סדר 10,080" מול "nice-pasteur: Aut(Δ,≤) = {id}… א מדבר על סימטריות של הפוליטופ, וב… על אוטומורפיזמים של הסדר. שתיהן נכונות. 'Z₂×Z₂' מהממצאים שגוי בשתי ההגדרות" | branch_mapping_report.zip!MOR_mapping/00_╫í╫Ö╫¢╫ò╫¥_╫ò╫º╫¿╫Ö╫ÿ╫¿╫Ö╫ò╫á╫Ö╫¥/BRANCH_MAPPING_REPORT_ALL_5_BRANCHES.md | 665 |
