# חקירה 4: האם הזמן נושא מידע במרחב, בניסוח דטרמיניסטי

בלי מודל הסתברותי, בלי ערבוב ובלי מבחני אפס. כל מספר בקובץ הזה נלקח מ־`results/rules.json`, שמופק על ידי `i4_rules.py`.

## א. השאלה בניסוח בדיד

- **רצף ההיטלים.** לכל היטל של הרשומה יש רצף לפי סדר הזמן. ההיטלים הם: רכיב של x, רכיב של S, Abc, הדרגה בסריג, ביט שייכות של מספר אחד, או גודל מעבר מהרשומה הקודמת.
- **מספר הסידורים.** לערכים של הרצף יש מספר סופי של סידורים אפשריים: המולטינום. הסדר בפועל הוא אחד מהם. כדי לציין איזה מהם, צריך log2 של מספר הסידורים ביטים.
- **מהו כלל.** כלל אומר שהערך בזמן t נקבע, כולו או חלקו, על ידי משהו שידוע מהזמן: הערכים הקודמים (זיכרון באורך עד ארבעה צעדים), או התאריך (יום בשבוע, חודש, יום בחודש, שנה, שבוע בשנה, תאריך בשנה, שארית של מספר הימים או של מספר הרשומה).
- **ההגדרה.** **הזמן נושא מידע בהיטל** אם יש כלל שמתאר את כל הרצף, כולל הערכים, בפחות ביטים מאשר ציון הסידור. זאת אחרי שמשלמים גם את הביטים על בחירת הכלל מתוך כל הכללים שנוסו.
- **ספירה בלבד.** לפי אי־שוויון Kraft, רק חלק קטן מהסידורים אפשר לתאר כך בקיצור. לכן רווח חיובי הוא עובדת ספירה על הסדר בפועל, ולא טענה על מקריות.

- נבדקו ⟦rules.json|T0_projections|56⟧ היטלים.
- לכל היטל נבדקו ⟦rules.json|T0_rules_per_projection|30⟧ כללים, כל אחד בשני קידודים.
- סך הכול ⟦rules.json|T0_rules_total_R|3,360⟧ כללים מקודדים. מחיר הבחירה ביניהם הוא ⟦rules.json|T0_selection_cost_bits_3dp|11.714⟧ ביטים.

## ב. עובדה בסיסית: המצב המלא אף פעם לא חוזר

- מתוך ⟦rules.json|T0_records|1,749⟧ רשומות יש ⟦rules.json|T1_distinct_states_x|1,749⟧ מצבים x שונים. מספר החזרות המדויקות הוא ⟦rules.json|T1_exact_state_repeats|0⟧.
- **המשמעות.** ברמת המצב המלא, כל כלל מהצורה "המצב הבא נקבע מהמצב הנוכחי" מתקיים באופן ריק. אין אף מקום שבו אותו מצב הופיע פעמיים, ולכן אין מקום שבו הכלל היה יכול להיכשל.
- **מסקנה.** ברמה הזאת הנתונים לבדם לא יכולים לאשר כלל וגם לא להפריך כלל. כל "כלל" שנמצא שם הוא טבלת חיפוש, כלומר המלכודת של חקירה 2. לכן הבדיקה נעשית על היטלים, שבהם ערכים כן חוזרים.

## ג. התוצאות לפי היטל

| היטל | ביטים לציון הסידור | הכלל הטוב ביותר | ביטים בכלל | רווח אחרי מחיר הבחירה | הזמן נושא מידע |
|---|---|---|---|---|---|
| x1 | ⟦rules.json|T2_projection_results.x1.L_arrangements_3dp|6443.842⟧ | ⟦rules.json|T2_projection_results.x1.best_rule|date:index_mod_2⟧ | ⟦rules.json|T2_projection_results.x1.L_best_3dp|6751.328⟧ | ⟦rules.json|T2_projection_results.x1.gain_3dp|-319.200⟧ | ⟦rules.json|T2_projection_results.x1.time_carries_information|שקר⟧ |
| x2 | ⟦rules.json|T2_projection_results.x2.L_arrangements_3dp|7594.147⟧ | ⟦rules.json|T2_projection_results.x2.best_rule|date:index_mod_2⟧ | ⟦rules.json|T2_projection_results.x2.L_best_3dp|7882.175⟧ | ⟦rules.json|T2_projection_results.x2.gain_3dp|-299.743⟧ | ⟦rules.json|T2_projection_results.x2.time_carries_information|שקר⟧ |
| x3 | ⟦rules.json|T2_projection_results.x3.L_arrangements_3dp|7969.623⟧ | ⟦rules.json|T2_projection_results.x3.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.x3.L_best_3dp|8243.251⟧ | ⟦rules.json|T2_projection_results.x3.gain_3dp|-285.342⟧ | ⟦rules.json|T2_projection_results.x3.time_carries_information|שקר⟧ |
| x4 | ⟦rules.json|T2_projection_results.x4.L_arrangements_3dp|7906.049⟧ | ⟦rules.json|T2_projection_results.x4.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.x4.L_best_3dp|8176.237⟧ | ⟦rules.json|T2_projection_results.x4.gain_3dp|-281.902⟧ | ⟦rules.json|T2_projection_results.x4.time_carries_information|שקר⟧ |
| x5 | ⟦rules.json|T2_projection_results.x5.L_arrangements_3dp|7559.955⟧ | ⟦rules.json|T2_projection_results.x5.best_rule|date:index_mod_2⟧ | ⟦rules.json|T2_projection_results.x5.L_best_3dp|7846.826⟧ | ⟦rules.json|T2_projection_results.x5.gain_3dp|-298.585⟧ | ⟦rules.json|T2_projection_results.x5.time_carries_information|שקר⟧ |
| x6 | ⟦rules.json|T2_projection_results.x6.L_arrangements_3dp|6379.477⟧ | ⟦rules.json|T2_projection_results.x6.best_rule|date:index_mod_2⟧ | ⟦rules.json|T2_projection_results.x6.L_best_3dp|6686.503⟧ | ⟦rules.json|T2_projection_results.x6.gain_3dp|-318.740⟧ | ⟦rules.json|T2_projection_results.x6.time_carries_information|שקר⟧ |
| S1 | ⟦rules.json|T2_projection_results.S1.L_arrangements_3dp|6443.842⟧ | ⟦rules.json|T2_projection_results.S1.best_rule|date:index_mod_2⟧ | ⟦rules.json|T2_projection_results.S1.L_best_3dp|6751.328⟧ | ⟦rules.json|T2_projection_results.S1.gain_3dp|-319.200⟧ | ⟦rules.json|T2_projection_results.S1.time_carries_information|שקר⟧ |
| S2 | ⟦rules.json|T2_projection_results.S2.L_arrangements_3dp|6408.402⟧ | ⟦rules.json|T2_projection_results.S2.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.S2.L_best_3dp|6705.354⟧ | ⟦rules.json|T2_projection_results.S2.gain_3dp|-308.666⟧ | ⟦rules.json|T2_projection_results.S2.time_carries_information|שקר⟧ |
| S3 | ⟦rules.json|T2_projection_results.S3.L_arrangements_3dp|6392.029⟧ | ⟦rules.json|T2_projection_results.S3.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.S3.L_best_3dp|6696.904⟧ | ⟦rules.json|T2_projection_results.S3.gain_3dp|-316.589⟧ | ⟦rules.json|T2_projection_results.S3.time_carries_information|שקר⟧ |
| S4 | ⟦rules.json|T2_projection_results.S4.L_arrangements_3dp|6368.501⟧ | ⟦rules.json|T2_projection_results.S4.best_rule|date:index_mod_2⟧ | ⟦rules.json|T2_projection_results.S4.L_best_3dp|6677.288⟧ | ⟦rules.json|T2_projection_results.S4.gain_3dp|-320.502⟧ | ⟦rules.json|T2_projection_results.S4.time_carries_information|שקר⟧ |
| S5 | ⟦rules.json|T2_projection_results.S5.L_arrangements_3dp|6444.600⟧ | ⟦rules.json|T2_projection_results.S5.best_rule|date:index_mod_2⟧ | ⟦rules.json|T2_projection_results.S5.L_best_3dp|6748.091⟧ | ⟦rules.json|T2_projection_results.S5.gain_3dp|-315.206⟧ | ⟦rules.json|T2_projection_results.S5.time_carries_information|שקר⟧ |
| S6 | ⟦rules.json|T2_projection_results.S6.L_arrangements_3dp|6410.994⟧ | ⟦rules.json|T2_projection_results.S6.best_rule|date:index_mod_2⟧ | ⟦rules.json|T2_projection_results.S6.L_best_3dp|6721.242⟧ | ⟦rules.json|T2_projection_results.S6.gain_3dp|-321.962⟧ | ⟦rules.json|T2_projection_results.S6.time_carries_information|שקר⟧ |
| S7 | ⟦rules.json|T2_projection_results.S7.L_arrangements_3dp|6379.477⟧ | ⟦rules.json|T2_projection_results.S7.best_rule|date:index_mod_2⟧ | ⟦rules.json|T2_projection_results.S7.L_best_3dp|6686.503⟧ | ⟦rules.json|T2_projection_results.S7.gain_3dp|-318.740⟧ | ⟦rules.json|T2_projection_results.S7.time_carries_information|שקר⟧ |
| Abc | ⟦rules.json|T2_projection_results.Abc.L_arrangements_3dp|4877.305⟧ | ⟦rules.json|T2_projection_results.Abc.best_rule|date:days_mod_10⟧ | ⟦rules.json|T2_projection_results.Abc.L_best_3dp|4912.246⟧ | ⟦rules.json|T2_projection_results.Abc.gain_3dp|-46.655⟧ | ⟦rules.json|T2_projection_results.Abc.time_carries_information|שקר⟧ |
| rank | ⟦rules.json|T2_projection_results.rank.L_arrangements_3dp|11130.988⟧ | ⟦rules.json|T2_projection_results.rank.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.rank.L_best_3dp|12198.434⟧ | ⟦rules.json|T2_projection_results.rank.gain_3dp|-1079.160⟧ | ⟦rules.json|T2_projection_results.rank.time_carries_information|שקר⟧ |
| b1 | ⟦rules.json|T2_projection_results.b1.L_arrangements_3dp|1169.085⟧ | ⟦rules.json|T2_projection_results.b1.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.b1.L_best_3dp|1181.297⟧ | ⟦rules.json|T2_projection_results.b1.gain_3dp|-23.927⟧ | ⟦rules.json|T2_projection_results.b1.time_carries_information|שקר⟧ |
| b2 | ⟦rules.json|T2_projection_results.b2.L_arrangements_3dp|1106.911⟧ | ⟦rules.json|T2_projection_results.b2.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.b2.L_best_3dp|1114.403⟧ | ⟦rules.json|T2_projection_results.b2.gain_3dp|-19.206⟧ | ⟦rules.json|T2_projection_results.b2.time_carries_information|שקר⟧ |
| b3 | ⟦rules.json|T2_projection_results.b3.L_arrangements_3dp|1109.291⟧ | ⟦rules.json|T2_projection_results.b3.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.b3.L_best_3dp|1121.555⟧ | ⟦rules.json|T2_projection_results.b3.gain_3dp|-23.978⟧ | ⟦rules.json|T2_projection_results.b3.time_carries_information|שקר⟧ |
| b4 | ⟦rules.json|T2_projection_results.b4.L_arrangements_3dp|1065.501⟧ | ⟦rules.json|T2_projection_results.b4.best_rule|date:index_mod_3⟧ | ⟦rules.json|T2_projection_results.b4.L_best_3dp|1075.870⟧ | ⟦rules.json|T2_projection_results.b4.gain_3dp|-22.083⟧ | ⟦rules.json|T2_projection_results.b4.time_carries_information|שקר⟧ |
| b5 | ⟦rules.json|T2_projection_results.b5.L_arrangements_3dp|1104.525⟧ | ⟦rules.json|T2_projection_results.b5.best_rule|date:index_mod_2⟧ | ⟦rules.json|T2_projection_results.b5.L_best_3dp|1110.791⟧ | ⟦rules.json|T2_projection_results.b5.gain_3dp|-17.980⟧ | ⟦rules.json|T2_projection_results.b5.time_carries_information|שקר⟧ |
| b6 | ⟦rules.json|T2_projection_results.b6.L_arrangements_3dp|1111.665⟧ | ⟦rules.json|T2_projection_results.b6.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.b6.L_best_3dp|1123.129⟧ | ⟦rules.json|T2_projection_results.b6.gain_3dp|-23.177⟧ | ⟦rules.json|T2_projection_results.b6.time_carries_information|שקר⟧ |
| b7 | ⟦rules.json|T2_projection_results.b7.L_arrangements_3dp|1099.734⟧ | ⟦rules.json|T2_projection_results.b7.best_rule|memory_1⟧ | ⟦rules.json|T2_projection_results.b7.L_best_3dp|1107.946⟧ | ⟦rules.json|T2_projection_results.b7.gain_3dp|-19.926⟧ | ⟦rules.json|T2_projection_results.b7.time_carries_information|שקר⟧ |
| b8 | ⟦rules.json|T2_projection_results.b8.L_arrangements_3dp|1132.760⟧ | ⟦rules.json|T2_projection_results.b8.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.b8.L_best_3dp|1147.627⟧ | ⟦rules.json|T2_projection_results.b8.gain_3dp|-26.581⟧ | ⟦rules.json|T2_projection_results.b8.time_carries_information|שקר⟧ |
| b9 | ⟦rules.json|T2_projection_results.b9.L_arrangements_3dp|1104.525⟧ | ⟦rules.json|T2_projection_results.b9.best_rule|memory_2⟧ | ⟦rules.json|T2_projection_results.b9.L_best_3dp|1117.394⟧ | ⟦rules.json|T2_projection_results.b9.gain_3dp|-24.583⟧ | ⟦rules.json|T2_projection_results.b9.time_carries_information|שקר⟧ |
| b10 | ⟦rules.json|T2_projection_results.b10.L_arrangements_3dp|1114.033⟧ | ⟦rules.json|T2_projection_results.b10.best_rule|date:index_mod_3⟧ | ⟦rules.json|T2_projection_results.b10.L_best_3dp|1126.115⟧ | ⟦rules.json|T2_projection_results.b10.gain_3dp|-23.796⟧ | ⟦rules.json|T2_projection_results.b10.time_carries_information|שקר⟧ |
| b11 | ⟦rules.json|T2_projection_results.b11.L_arrangements_3dp|1175.732⟧ | ⟦rules.json|T2_projection_results.b11.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.b11.L_best_3dp|1187.938⟧ | ⟦rules.json|T2_projection_results.b11.gain_3dp|-23.921⟧ | ⟦rules.json|T2_projection_results.b11.time_carries_information|שקר⟧ |
| b12 | ⟦rules.json|T2_projection_results.b12.L_arrangements_3dp|1144.271⟧ | ⟦rules.json|T2_projection_results.b12.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.b12.L_best_3dp|1156.506⟧ | ⟦rules.json|T2_projection_results.b12.gain_3dp|-23.949⟧ | ⟦rules.json|T2_projection_results.b12.time_carries_information|שקר⟧ |
| b13 | ⟦rules.json|T2_projection_results.b13.L_arrangements_3dp|1123.445⟧ | ⟦rules.json|T2_projection_results.b13.best_rule|memory_2⟧ | ⟦rules.json|T2_projection_results.b13.L_best_3dp|1136.315⟧ | ⟦rules.json|T2_projection_results.b13.gain_3dp|-24.585⟧ | ⟦rules.json|T2_projection_results.b13.time_carries_information|שקר⟧ |
| b14 | ⟦rules.json|T2_projection_results.b14.L_arrangements_3dp|1019.627⟧ | ⟦rules.json|T2_projection_results.b14.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.b14.L_best_3dp|1031.961⟧ | ⟦rules.json|T2_projection_results.b14.gain_3dp|-24.048⟧ | ⟦rules.json|T2_projection_results.b14.time_carries_information|שקר⟧ |
| b15 | ⟦rules.json|T2_projection_results.b15.L_arrangements_3dp|1067.987⟧ | ⟦rules.json|T2_projection_results.b15.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.b15.L_best_3dp|1080.284⟧ | ⟦rules.json|T2_projection_results.b15.gain_3dp|-24.012⟧ | ⟦rules.json|T2_projection_results.b15.time_carries_information|שקר⟧ |
| b16 | ⟦rules.json|T2_projection_results.b16.L_arrangements_3dp|1075.408⟧ | ⟦rules.json|T2_projection_results.b16.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.b16.L_best_3dp|1087.699⟧ | ⟦rules.json|T2_projection_results.b16.gain_3dp|-24.006⟧ | ⟦rules.json|T2_projection_results.b16.time_carries_information|שקר⟧ |
| b17 | ⟦rules.json|T2_projection_results.b17.L_arrangements_3dp|1099.734⟧ | ⟦rules.json|T2_projection_results.b17.best_rule|date:days_mod_3⟧ | ⟦rules.json|T2_projection_results.b17.L_best_3dp|1105.532⟧ | ⟦rules.json|T2_projection_results.b17.gain_3dp|-17.512⟧ | ⟦rules.json|T2_projection_results.b17.time_carries_information|שקר⟧ |
| b18 | ⟦rules.json|T2_projection_results.b18.L_arrangements_3dp|1097.330⟧ | ⟦rules.json|T2_projection_results.b18.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.b18.L_best_3dp|1109.604⟧ | ⟦rules.json|T2_projection_results.b18.gain_3dp|-23.988⟧ | ⟦rules.json|T2_projection_results.b18.time_carries_information|שקר⟧ |
| b19 | ⟦rules.json|T2_projection_results.b19.L_arrangements_3dp|1085.214⟧ | ⟦rules.json|T2_projection_results.b19.best_rule|memory_1⟧ | ⟦rules.json|T2_projection_results.b19.L_best_3dp|1095.813⟧ | ⟦rules.json|T2_projection_results.b19.gain_3dp|-22.314⟧ | ⟦rules.json|T2_projection_results.b19.time_carries_information|שקר⟧ |
| b20 | ⟦rules.json|T2_projection_results.b20.L_arrangements_3dp|1121.101⟧ | ⟦rules.json|T2_projection_results.b20.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.b20.L_best_3dp|1133.355⟧ | ⟦rules.json|T2_projection_results.b20.gain_3dp|-23.968⟧ | ⟦rules.json|T2_projection_results.b20.time_carries_information|שקר⟧ |
| b21 | ⟦rules.json|T2_projection_results.b21.L_arrangements_3dp|1144.271⟧ | ⟦rules.json|T2_projection_results.b21.best_rule|memory_1⟧ | ⟦rules.json|T2_projection_results.b21.L_best_3dp|1154.949⟧ | ⟦rules.json|T2_projection_results.b21.gain_3dp|-22.391⟧ | ⟦rules.json|T2_projection_results.b21.time_carries_information|שקר⟧ |
| b22 | ⟦rules.json|T2_projection_results.b22.L_arrangements_3dp|1102.133⟧ | ⟦rules.json|T2_projection_results.b22.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.b22.L_best_3dp|1114.403⟧ | ⟦rules.json|T2_projection_results.b22.gain_3dp|-23.984⟧ | ⟦rules.json|T2_projection_results.b22.time_carries_information|שקר⟧ |
| b23 | ⟦rules.json|T2_projection_results.b23.L_arrangements_3dp|1106.911⟧ | ⟦rules.json|T2_projection_results.b23.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.b23.L_best_3dp|1119.177⟧ | ⟦rules.json|T2_projection_results.b23.gain_3dp|-23.980⟧ | ⟦rules.json|T2_projection_results.b23.time_carries_information|שקר⟧ |
| b24 | ⟦rules.json|T2_projection_results.b24.L_arrangements_3dp|1090.079⟧ | ⟦rules.json|T2_projection_results.b24.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.b24.L_best_3dp|1102.358⟧ | ⟦rules.json|T2_projection_results.b24.gain_3dp|-23.994⟧ | ⟦rules.json|T2_projection_results.b24.time_carries_information|שקר⟧ |
| b25 | ⟦rules.json|T2_projection_results.b25.L_arrangements_3dp|1186.698⟧ | ⟦rules.json|T2_projection_results.b25.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.b25.L_best_3dp|1198.894⟧ | ⟦rules.json|T2_projection_results.b25.gain_3dp|-23.911⟧ | ⟦rules.json|T2_projection_results.b25.time_carries_information|שקר⟧ |
| b26 | ⟦rules.json|T2_projection_results.b26.L_arrangements_3dp|1148.835⟧ | ⟦rules.json|T2_projection_results.b26.best_rule|memory_1⟧ | ⟦rules.json|T2_projection_results.b26.L_best_3dp|1159.518⟧ | ⟦rules.json|T2_projection_results.b26.gain_3dp|-22.397⟧ | ⟦rules.json|T2_projection_results.b26.time_carries_information|שקר⟧ |
| b27 | ⟦rules.json|T2_projection_results.b27.L_arrangements_3dp|1148.835⟧ | ⟦rules.json|T2_projection_results.b27.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.b27.L_best_3dp|1161.065⟧ | ⟦rules.json|T2_projection_results.b27.gain_3dp|-23.945⟧ | ⟦rules.json|T2_projection_results.b27.time_carries_information|שקר⟧ |
| b28 | ⟦rules.json|T2_projection_results.b28.L_arrangements_3dp|1121.101⟧ | ⟦rules.json|T2_projection_results.b28.best_rule|date:days_mod_3⟧ | ⟦rules.json|T2_projection_results.b28.L_best_3dp|1134.095⟧ | ⟦rules.json|T2_projection_results.b28.gain_3dp|-24.709⟧ | ⟦rules.json|T2_projection_results.b28.time_carries_information|שקר⟧ |
| b29 | ⟦rules.json|T2_projection_results.b29.L_arrangements_3dp|1162.386⟧ | ⟦rules.json|T2_projection_results.b29.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.b29.L_best_3dp|1174.605⟧ | ⟦rules.json|T2_projection_results.b29.gain_3dp|-23.933⟧ | ⟦rules.json|T2_projection_results.b29.time_carries_information|שקר⟧ |
| b30 | ⟦rules.json|T2_projection_results.b30.L_arrangements_3dp|1106.911⟧ | ⟦rules.json|T2_projection_results.b30.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.b30.L_best_3dp|1119.177⟧ | ⟦rules.json|T2_projection_results.b30.gain_3dp|-23.980⟧ | ⟦rules.json|T2_projection_results.b30.time_carries_information|שקר⟧ |
| b31 | ⟦rules.json|T2_projection_results.b31.L_arrangements_3dp|1060.509⟧ | ⟦rules.json|T2_projection_results.b31.best_rule|memory_1⟧ | ⟦rules.json|T2_projection_results.b31.L_best_3dp|1071.074⟧ | ⟦rules.json|T2_projection_results.b31.gain_3dp|-22.279⟧ | ⟦rules.json|T2_projection_results.b31.time_carries_information|שקר⟧ |
| b32 | ⟦rules.json|T2_projection_results.b32.L_arrangements_3dp|1058.003⟧ | ⟦rules.json|T2_projection_results.b32.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.b32.L_best_3dp|1070.308⟧ | ⟦rules.json|T2_projection_results.b32.gain_3dp|-24.019⟧ | ⟦rules.json|T2_projection_results.b32.time_carries_information|שקר⟧ |
| b33 | ⟦rules.json|T2_projection_results.b33.L_arrangements_3dp|1104.525⟧ | ⟦rules.json|T2_projection_results.b33.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.b33.L_best_3dp|1116.793⟧ | ⟦rules.json|T2_projection_results.b33.gain_3dp|-23.982⟧ | ⟦rules.json|T2_projection_results.b33.time_carries_information|שקר⟧ |
| b34 | ⟦rules.json|T2_projection_results.b34.L_arrangements_3dp|1125.782⟧ | ⟦rules.json|T2_projection_results.b34.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.b34.L_best_3dp|1138.033⟧ | ⟦rules.json|T2_projection_results.b34.gain_3dp|-23.964⟧ | ⟦rules.json|T2_projection_results.b34.time_carries_information|שקר⟧ |
| b35 | ⟦rules.json|T2_projection_results.b35.L_arrangements_3dp|1160.142⟧ | ⟦rules.json|T2_projection_results.b35.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.b35.L_best_3dp|1172.363⟧ | ⟦rules.json|T2_projection_results.b35.gain_3dp|-23.935⟧ | ⟦rules.json|T2_projection_results.b35.time_carries_information|שקר⟧ |
| b36 | ⟦rules.json|T2_projection_results.b36.L_arrangements_3dp|1080.323⟧ | ⟦rules.json|T2_projection_results.b36.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.b36.L_best_3dp|1092.611⟧ | ⟦rules.json|T2_projection_results.b36.gain_3dp|-24.002⟧ | ⟦rules.json|T2_projection_results.b36.time_carries_information|שקר⟧ |
| b37 | ⟦rules.json|T2_projection_results.b37.L_arrangements_3dp|1125.782⟧ | ⟦rules.json|T2_projection_results.b37.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.b37.L_best_3dp|1138.033⟧ | ⟦rules.json|T2_projection_results.b37.gain_3dp|-23.964⟧ | ⟦rules.json|T2_projection_results.b37.time_carries_information|שקר⟧ |
| meet_prev_common | ⟦rules.json|T2_projection_results.meet_prev_common.L_arrangements_3dp|2986.580⟧ | ⟦rules.json|T2_projection_results.meet_prev_common.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.meet_prev_common.L_best_3dp|3069.357⟧ | ⟦rules.json|T2_projection_results.meet_prev_common.gain_3dp|-94.492⟧ | ⟦rules.json|T2_projection_results.meet_prev_common.time_carries_information|שקר⟧ |
| L1_prev | ⟦rules.json|T2_projection_results.L1_prev.L_arrangements_3dp|10106.754⟧ | ⟦rules.json|T2_projection_results.L1_prev.best_rule|date:days_mod_2⟧ | ⟦rules.json|T2_projection_results.L1_prev.L_best_3dp|11268.446⟧ | ⟦rules.json|T2_projection_results.L1_prev.gain_3dp|-1173.407⟧ | ⟦rules.json|T2_projection_results.L1_prev.time_carries_information|שקר⟧ |
| x_full | ⟦rules.json|T2_projection_results.x_full.L_arrangements_3dp|16324.217⟧ | ⟦rules.json|T2_projection_results.x_full.best_rule|memory_1⟧ | ⟦rules.json|T2_projection_results.x_full.L_best_3dp|36989.016⟧ | ⟦rules.json|T2_projection_results.x_full.gain_3dp|-20676.513⟧ | ⟦rules.json|T2_projection_results.x_full.time_carries_information|שקר⟧ |
| x_abc_full | ⟦rules.json|T2_projection_results.x_abc_full.L_arrangements_3dp|16324.217⟧ | ⟦rules.json|T2_projection_results.x_abc_full.best_rule|memory_1⟧ | ⟦rules.json|T2_projection_results.x_abc_full.L_best_3dp|41899.079⟧ | ⟦rules.json|T2_projection_results.x_abc_full.gain_3dp|-25586.577⟧ | ⟦rules.json|T2_projection_results.x_abc_full.time_carries_information|שקר⟧ |

- היטלים שבהם הזמן נושא מידע: ⟦rules.json|T2_projections_where_time_carries_information|[]⟧.
- הרווח הגבוה ביותר הוא ⟦rules.json|T2_max_gain_3dp|-17.512⟧, בהיטל ⟦rules.json|T2_projection_with_max_gain|b17⟧.

## ד. האם השיטה מסוגלת למצוא כלל דטרמיניסטי

- **מה נבנה.** לתוך הרצף האמיתי נשתל כלל קבוע (טבלה קבועה), כך שהוא מתקיים בחלק מוגדר מהצעדים.
- **סוגי הכללים:** זיכרון של צעד אחד, יום בשבוע, ותאריך בשנה.
- **מה נבדק.** האם השיטה מוצאת בדיוק את הכלל שנשתל, עם רווח חיובי.
- **מה מופיע בטבלה.** האחוז הקטן ביותר של צעדים שמקיימים את הכלל שעדיין זוהה.

| היטל וכלל | אחוז הצעדים הקטן ביותר שזוהה |
|---|---|
| Abc / memory_1 | ⟦rules.json|V1_smallest_percent_of_steps_detected.Abc~memory_1|25⟧ |
| Abc / date:weekday | ⟦rules.json|V1_smallest_percent_of_steps_detected.Abc~date:weekday|15⟧ |
| Abc / date:month_day | ⟦rules.json|V1_smallest_percent_of_steps_detected.Abc~date:month_day|35⟧ |
| x1 / memory_1 | ⟦rules.json|V1_smallest_percent_of_steps_detected.x1~memory_1|25⟧ |
| x1 / date:weekday | ⟦rules.json|V1_smallest_percent_of_steps_detected.x1~date:weekday|35⟧ |
| x1 / date:month_day | ⟦rules.json|V1_smallest_percent_of_steps_detected.x1~date:month_day|50⟧ |
| S4 / memory_1 | ⟦rules.json|V1_smallest_percent_of_steps_detected.S4~memory_1|35⟧ |
| S4 / date:weekday | ⟦rules.json|V1_smallest_percent_of_steps_detected.S4~date:weekday|25⟧ |
| S4 / date:month_day | ⟦rules.json|V1_smallest_percent_of_steps_detected.S4~date:month_day|50⟧ |
| b7 / memory_1 | ⟦rules.json|V1_smallest_percent_of_steps_detected.b7~memory_1|25⟧ |
| b7 / date:weekday | ⟦rules.json|V1_smallest_percent_of_steps_detected.b7~date:weekday|15⟧ |
| b7 / date:month_day | ⟦rules.json|V1_smallest_percent_of_steps_detected.b7~date:month_day|50⟧ |
| rank / memory_1 | ⟦rules.json|V1_smallest_percent_of_steps_detected.rank~memory_1|50⟧ |
| rank / date:weekday | ⟦rules.json|V1_smallest_percent_of_steps_detected.rank~date:weekday|75⟧ |
| rank / date:month_day | ⟦rules.json|V1_smallest_percent_of_steps_detected.rank~date:month_day|50⟧ |

## ה. מה זה אומר, ומה עוד לא נבדק

- **התוצאה.** באף היטל אין כלל מהמחלקות שנבדקו שמתאר את סדר הזמן בקיצור. זה כולל כללים שמתקיימים רק בחלק מהצעדים, בטווח שטבלה ד מראה שהשיטה מזהה.
- **מה לא נבדק:**
  - כללים על המצב המלא שהם פעולה מבנית. דוגמאות: המצב הבא כפונקציה של הקודם דרך פעולת סריג, פעולה מודולו `37`, או μ, עם מעט פרמטרים.
  - כללים שמשלבים כמה היטלים.
  - כללים שתלויים גם בתאריך וגם בעבר, מעבר לצירוף שנבדק כאן.
- **למה הם נבדקים אחרת.** אי אפשר לבדוק אותם דרך חזרות, כי המצב לא חוזר. בודקים אותם כמשפחות כללים עם מספר סופי של פרמטרים: לכל פרמטר מחשבים במדויק כמה רשומות הכלל מסביר, ואת מחיר התיאור.

