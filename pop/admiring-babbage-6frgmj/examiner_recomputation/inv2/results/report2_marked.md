# חקירה 2: זיהוי פונקציית המעבר f וחישוב הצעד הבא

## מבוא: מטרה, מסגרת וכללים

- **נקודת המוצא:** בסעיף 21.3 בדוח המתוקן הוכח שקיימת העתקה `f: D → D` עם `f(z_t) = z_(t+1)` לכל צעד ב־S11. **המטרה כאן:** לבנות נוסחה מפורשת וקומפקטית ל־f, ולחשב את הרשומה הבאה, אם נוסחה כזו עוברת את קריטריון ההצלחה.
- **חלוקה שנקבעה מראש:** בחלק הבנייה הרשומות `t = 0..873` (⟦M0.1_train_count||1|874⟧ רשומות). בחלק הבדיקה הרשומות `t = 874..1748` (⟦M0.1_test_count||1|875⟧ רשומות).
  - זוגות מסדר `1`: ⟦M0.1_order1_train_pairs||1|873⟧ לבנייה, ⟦M0.1_order1_test_pairs||1|875⟧ לבדיקה.
  - שלשות מסדר `2`: ⟦M0.1_order2_train_triples||1|872⟧ לבנייה, ⟦M0.1_order2_test_triples||1|875⟧ לבדיקה.
  - הרשומה הבאה היא הרשומה ה־⟦M0.1_next_record_ordinal||1|1,750⟧ ברצף, כלומר האינדקס ⟦M0.1_next_record_index||1|1,749⟧.
- **קריטריון הצלחה:** נוסחה עוברת רק אם היא נבנית מחלק הבנייה בלבד, ומשחזרת במדויק את **כל** צעדי חלק הבדיקה.
- **אריתמטיקה:** שלמים, שברים מדויקים, ו־GF(2). אין שימוש בהתפלגות אחידה.
- **היקף המסקנות:** כל מסקנה שלילית מוגבלת למשפחה שנבדקה.

## 1. נתונים ואימות האלגוריתמים (מודול 0)

- **[ספירה] (M0.1)** מספר הרשומות: ⟦M0.1_n_records||1|1,749⟧, בטווח האינדקסים ⟦M0.1_t_range||1|[0, 1748]⟧.
- **[השוואה] (M0.2)** כל הערכים זהים לחקירה 1: ⟦M0.2_crosscheck_with_investigation1||1|{z_first_last: אמת, n: אמת, mean_dz: אמת, var1_dz: אמת, min_max_dz: אמת, distinct_z: אמת, first_row: אמת}⟧. כולם תואמים: ⟦M0.2_all_equal||1|אמת⟧.
- **הפירוק של |D| לגורמים, בחלוקה ניסיונית בקוד:** ⟦N_factorization||1|{2: 4, 3: 1, 7: 2, 11: 1, 17: 1, 37: 1}⟧. חזקות הראשוני: ⟦N_prime_powers||1|[16, 3, 49, 11, 17, 37]⟧. המכפלה שלהן שווה ל־|D|: ⟦N_equals_product_of_prime_powers||1|אמת⟧.

**אימות סינתטי.** כל אלגוריתם הורץ על רצף שבניתי מתשובה ידועה, ונבדק שהוא מגלה בדיוק את התשובה הזו (M0.3–M0.8):

| בדיקה | תוצאה |
|---|---|
| `M0.3_order1_planted_(5,12345)_recovered_mod_every_prime_power_and_passes_test` | ⟦M0.3_order1_planted_(5,12345)_recovered_mod_every_prime_power_and_passes_test||1|אמת⟧ |
| `M0.3_order2_planted_(3,7,1001)_recovered_mod_every_prime_power_and_passes_test` | ⟦M0.3_order2_planted_(3,7,1001)_recovered_mod_every_prime_power_and_passes_test||1|אמת⟧ |
| `M0.3_rational_order1_planted_(4,-9)_recovered` | ⟦M0.3_rational_order1_planted_(4,-9)_recovered||1|אמת⟧ |
| `M0.3_rational_order2_planted_(2,3,5)_recovered` | ⟦M0.3_rational_order2_planted_(2,3,5)_recovered||1|אמת⟧ |
| `M0.4_gf2_affine_planted_map_reproduces_all_test_bits` | ⟦M0.4_gf2_affine_planted_map_reproduces_all_test_bits||1|אמת⟧ |
| `M0.5_bm_length_recovered` | ⟦M0.5_bm_length_recovered||1|10⟧ |
| `M0.5_bm_connection_equals_planted` | ⟦M0.5_bm_connection_equals_planted||1|אמת⟧ |
| `M0.5_bm_predicts_all_500_held_out_bits` | ⟦M0.5_bm_predicts_all_500_held_out_bits||1|אמת⟧ |
| `M0.6_exhaustive_planted_(5,-6,1,0)_found` | ⟦M0.6_exhaustive_planted_(5,-6,1,0)_found||1|אמת⟧ |
| `M0.6_lll_shortest_relation` | ⟦M0.6_lll_shortest_relation||1|[5, -6, 1, 0]⟧ |
| `M0.6_lll_shortest_holds_on_all_triples` | ⟦M0.6_lll_shortest_holds_on_all_triples||1|אמת⟧ |
| `M0.6_complete_mod_q_planted_relation_found_for_every_q` | ⟦M0.6_complete_mod_q_planted_relation_found_for_every_q||1|אמת⟧ |
| `M0.6_rank_over_Q_progression_below_4` | ⟦M0.6_rank_over_Q_progression_below_4||1|אמת⟧ |
| `M0.6_rank_over_Q_cubes_equals_4` | ⟦M0.6_rank_over_Q_cubes_equals_4||1|אמת⟧ |
| `M0.7_symbolic_depth2_planted_(S2+S5)mod32_found` | ⟦M0.7_symbolic_depth2_planted_(S2+S5)mod32_found||1|אמת⟧ |
| `M0.7_symbolic_depth3_planted_max(S1-S3,G6)_found` | ⟦M0.7_symbolic_depth3_planted_max(S1-S3,G6)_found||1|אמת⟧ |
| `M0.7_expression_reevaluation_matches` | ⟦M0.7_expression_reevaluation_matches||1|אמת⟧ |
| `M0.7_planted_permutation_found` | ⟦M0.7_planted_permutation_found||1|אמת⟧ |
| `M0.8_every_compressor_below_baseline_on_repetitive_input` | ⟦M0.8_every_compressor_below_baseline_on_repetitive_input||1|אמת⟧ |

## 2. מודול 1: דחיסות ואנטרופיה (מדד מידע בלבד)

**השיטה:** משווים את גודל הקובץ הדחוס, בביטים, לרף של ייצוג קבוע. הרף של z ושל dz הוא `24` ביט לכתובת (סעיף 12 בדוח המתוקן). הרף של S הוא המינימום הקבוע של Δ, כי S נמצא בהתאמה חד־חד־ערכית עם Δ.

| רצף | רף (ביט) | zlib | bz2 | lzma | האם דחסן כלשהו ירד מתחת לרף |
|---|---|---|---|---|---|
| z | ⟦M1.1_z_baseline_bits||1|41,976⟧ | ⟦M1.1_z_compressed_bits|zlib_9|1|42,064⟧ | ⟦M1.1_z_compressed_bits|bz2_9|1|45,936⟧ | ⟦M1.1_z_compressed_bits|lzma_9e|1|42,464⟧ | ⟦M1.1_z_any_compressor_below_baseline||1|שקר⟧ |
| dz מודולו \|D\| | ⟦M1.2_dz_baseline_bits||1|41,952⟧ | ⟦M1.2_dz_compressed_bits|zlib_9|1|42,040⟧ | ⟦M1.2_dz_compressed_bits|bz2_9|1|45,760⟧ | ⟦M1.2_dz_compressed_bits|lzma_9e|1|42,432⟧ | ⟦M1.2_dz_any_compressor_below_baseline||1|שקר⟧ |
| S | ⟦M1.3_S_baseline_bits||1|38,478⟧ | ⟦M1.3_S_compressed_bits|zlib_9|1|54,096⟧ | ⟦M1.3_S_compressed_bits|bz2_9|1|50,664⟧ | ⟦M1.3_S_compressed_bits|lzma_9e|1|48,384⟧ | ⟦M1.3_S_any_compressor_below_baseline||1|שקר⟧ |

- dz מודולו |D| משחזר את z בהינתן z_0: ⟦M1.2_dz_mod_N_reconstructs_z_given_z0||1|אמת⟧.
- **הקביעה, לפי הנוסח שאושר:** לא נמצאה דחיסה של z, של dz או של S.

**אנטרופיה אמפירית [חישוב מדויק, `50` ספרות].** הנוסחה: `H = log2(n) − (1/n)·Σ c·log2(c)`, כאשר c הן הספירות שבטבלה.

| רצף | ספירות | H |
|---|---|---|
| S0 | מספר ערכים שונים: ⟦M1.4_entropy|S0.values|1|24⟧ | ⟦M1.4_entropy|S0.H|1|3.73211040345240515045198264769393986869878040323137⟧ |
| S1 | מספר ערכים שונים: ⟦M1.4_entropy|S1.values|1|25⟧ | ⟦M1.4_entropy|S1.H|1|3.71256020577522529585573786634590909045463780557322⟧ |
| S2 | מספר ערכים שונים: ⟦M1.4_entropy|S2.values|1|26⟧ | ⟦M1.4_entropy|S2.H|1|3.70424861378335842823746942397210006533445049148173⟧ |
| S3 | מספר ערכים שונים: ⟦M1.4_entropy|S3.values|1|25⟧ | ⟦M1.4_entropy|S3.H|1|3.68874974021742211776462734642275086313281917945651⟧ |
| S4 | מספר ערכים שונים: ⟦M1.4_entropy|S4.values|1|26⟧ | ⟦M1.4_entropy|S4.H|1|3.73393469655101155849487769015857757424623516158564⟧ |
| S5 | מספר ערכים שונים: ⟦M1.4_entropy|S5.values|1|22⟧ | ⟦M1.4_entropy|S5.H|1|3.71084392402818947296472864577449893357734669418060⟧ |
| S6 | מספר ערכים שונים: ⟦M1.4_entropy|S6.values|1|25⟧ | ⟦M1.4_entropy|S6.H|1|3.69553928445738350700889137813366305950146333339443⟧ |
| ביט ⟦M1.4_entropy|@z_bit0|0|0⟧ של z | אחדות: ⟦M1.4_entropy|z_bit0.ones|1|845⟧, אפסים: ⟦M1.4_entropy|z_bit0.zeros|1|904⟧ | ⟦M1.4_entropy|z_bit0.H|1|0.99917898452108279226778619082103899767562366787742⟧ |
| ביט ⟦M1.4_entropy|@z_bit1|0|1⟧ של z | אחדות: ⟦M1.4_entropy|z_bit1.ones|1|848⟧, אפסים: ⟦M1.4_entropy|z_bit1.zeros|1|901⟧ | ⟦M1.4_entropy|z_bit1.H|1|0.99933750416888465158282556086218904266936278792388⟧ |
| ביט ⟦M1.4_entropy|@z_bit2|0|2⟧ של z | אחדות: ⟦M1.4_entropy|z_bit2.ones|1|888⟧, אפסים: ⟦M1.4_entropy|z_bit2.zeros|1|861⟧ | ⟦M1.4_entropy|z_bit2.H|1|0.99982808661028797200777572070651492929436131340613⟧ |
| ביט ⟦M1.4_entropy|@z_bit3|0|3⟧ של z | אחדות: ⟦M1.4_entropy|z_bit3.ones|1|831⟧, אפסים: ⟦M1.4_entropy|z_bit3.zeros|1|918⟧ | ⟦M1.4_entropy|z_bit3.H|1|0.99821440620293792885608037426306709141904434968519⟧ |
| ביט ⟦M1.4_entropy|@z_bit4|0|4⟧ של z | אחדות: ⟦M1.4_entropy|z_bit4.ones|1|845⟧, אפסים: ⟦M1.4_entropy|z_bit4.zeros|1|904⟧ | ⟦M1.4_entropy|z_bit4.H|1|0.99917898452108279226778619082103899767562366787742⟧ |
| ביט ⟦M1.4_entropy|@z_bit5|0|5⟧ של z | אחדות: ⟦M1.4_entropy|z_bit5.ones|1|875⟧, אפסים: ⟦M1.4_entropy|z_bit5.zeros|1|874⟧ | ⟦M1.4_entropy|z_bit5.H|1|0.99999976418851783755598795889565993238987514822060⟧ |
| ביט ⟦M1.4_entropy|@z_bit6|0|6⟧ של z | אחדות: ⟦M1.4_entropy|z_bit6.ones|1|884⟧, אפסים: ⟦M1.4_entropy|z_bit6.zeros|1|865⟧ | ⟦M1.4_entropy|z_bit6.H|1|0.99991487038513989829511237015467117029767463713388⟧ |
| ביט ⟦M1.4_entropy|@z_bit7|0|7⟧ של z | אחדות: ⟦M1.4_entropy|z_bit7.ones|1|891⟧, אפסים: ⟦M1.4_entropy|z_bit7.zeros|1|858⟧ | ⟦M1.4_entropy|z_bit7.H|1|0.99974318607108508743040097192787631705032671938161⟧ |
| ביט ⟦M1.4_entropy|@z_bit8|0|8⟧ של z | אחדות: ⟦M1.4_entropy|z_bit8.ones|1|885⟧, אפסים: ⟦M1.4_entropy|z_bit8.zeros|1|864⟧ | ⟦M1.4_entropy|z_bit8.H|1|0.99989600464320479828068496177810810815844493581660⟧ |
| ביט ⟦M1.4_entropy|@z_bit9|0|9⟧ של z | אחדות: ⟦M1.4_entropy|z_bit9.ones|1|841⟧, אפסים: ⟦M1.4_entropy|z_bit9.zeros|1|908⟧ | ⟦M1.4_entropy|z_bit9.H|1|0.99894118326143128341484351069526554106721078955021⟧ |
| ביט ⟦M1.4_entropy|@z_bit10|0|10⟧ של z | אחדות: ⟦M1.4_entropy|z_bit10.ones|1|827⟧, אפסים: ⟦M1.4_entropy|z_bit10.zeros|1|922⟧ | ⟦M1.4_entropy|z_bit10.H|1|0.99787075377843146973979892950335466557070420502554⟧ |
| ביט ⟦M1.4_entropy|@z_bit11|0|11⟧ של z | אחדות: ⟦M1.4_entropy|z_bit11.ones|1|880⟧, אפסים: ⟦M1.4_entropy|z_bit11.zeros|1|869⟧ | ⟦M1.4_entropy|z_bit11.H|1|0.99997146662410304086419510479921019823619992823095⟧ |
| ביט ⟦M1.4_entropy|@z_bit12|0|12⟧ של z | אחדות: ⟦M1.4_entropy|z_bit12.ones|1|876⟧, אפסים: ⟦M1.4_entropy|z_bit12.zeros|1|873⟧ | ⟦M1.4_entropy|z_bit12.H|1|0.99999787769573548393166635841196862264364700565592⟧ |
| ביט ⟦M1.4_entropy|@z_bit13|0|13⟧ של z | אחדות: ⟦M1.4_entropy|z_bit13.ones|1|853⟧, אפסים: ⟦M1.4_entropy|z_bit13.zeros|1|896⟧ | ⟦M1.4_entropy|z_bit13.H|1|0.99956394065800778547015675284855892689637668966752⟧ |
| ביט ⟦M1.4_entropy|@z_bit14|0|14⟧ של z | אחדות: ⟦M1.4_entropy|z_bit14.ones|1|854⟧, אפסים: ⟦M1.4_entropy|z_bit14.zeros|1|895⟧ | ⟦M1.4_entropy|z_bit14.H|1|0.99960356460684553358987803502025600607996029493948⟧ |
| ביט ⟦M1.4_entropy|@z_bit15|0|15⟧ של z | אחדות: ⟦M1.4_entropy|z_bit15.ones|1|877⟧, אפסים: ⟦M1.4_entropy|z_bit15.zeros|1|872⟧ | ⟦M1.4_entropy|z_bit15.H|1|0.99999410470523713883619842779423347909769001674785⟧ |
| ביט ⟦M1.4_entropy|@z_bit16|0|16⟧ של z | אחדות: ⟦M1.4_entropy|z_bit16.ones|1|844⟧, אפסים: ⟦M1.4_entropy|z_bit16.zeros|1|905⟧ | ⟦M1.4_entropy|z_bit16.H|1|0.99912236754530725996667598352029555322914675086357⟧ |
| ביט ⟦M1.4_entropy|@z_bit17|0|17⟧ של z | אחדות: ⟦M1.4_entropy|z_bit17.ones|1|854⟧, אפסים: ⟦M1.4_entropy|z_bit17.zeros|1|895⟧ | ⟦M1.4_entropy|z_bit17.H|1|0.99960356460684553358987803502025600607996029493948⟧ |
| ביט ⟦M1.4_entropy|@z_bit18|0|18⟧ של z | אחדות: ⟦M1.4_entropy|z_bit18.ones|1|875⟧, אפסים: ⟦M1.4_entropy|z_bit18.zeros|1|874⟧ | ⟦M1.4_entropy|z_bit18.H|1|0.99999976418851783755598795889565993238987514822060⟧ |
| ביט ⟦M1.4_entropy|@z_bit19|0|19⟧ של z | אחדות: ⟦M1.4_entropy|z_bit19.ones|1|908⟧, אפסים: ⟦M1.4_entropy|z_bit19.zeros|1|841⟧ | ⟦M1.4_entropy|z_bit19.H|1|0.99894118326143128341484351069526554106721078955021⟧ |
| ביט ⟦M1.4_entropy|@z_bit20|0|20⟧ של z | אחדות: ⟦M1.4_entropy|z_bit20.ones|1|875⟧, אפסים: ⟦M1.4_entropy|z_bit20.zeros|1|874⟧ | ⟦M1.4_entropy|z_bit20.H|1|0.99999976418851783755598795889565993238987514822060⟧ |
| ביט ⟦M1.4_entropy|@z_bit21|0|21⟧ של z | אחדות: ⟦M1.4_entropy|z_bit21.ones|1|896⟧, אפסים: ⟦M1.4_entropy|z_bit21.zeros|1|853⟧ | ⟦M1.4_entropy|z_bit21.H|1|0.99956394065800778547015675284855892689637668966752⟧ |
| ביט ⟦M1.4_entropy|@z_bit22|0|22⟧ של z | אחדות: ⟦M1.4_entropy|z_bit22.ones|1|839⟧, אפסים: ⟦M1.4_entropy|z_bit22.zeros|1|910⟧ | ⟦M1.4_entropy|z_bit22.H|1|0.99881094767961428569395694298569114565669693484086⟧ |
| ביט ⟦M1.4_entropy|@z_bit23|0|23⟧ של z | אחדות: ⟦M1.4_entropy|z_bit23.ones|1|862⟧, אפסים: ⟦M1.4_entropy|z_bit23.zeros|1|887⟧ | ⟦M1.4_entropy|z_bit23.H|1|0.99985261281253526173431329719705654441872519947262⟧ |
| dz | ערכים שונים: ⟦M1.4_entropy|dz.values|1|1,748⟧, ריבוי מרבי: ⟦M1.4_entropy|dz.max_multiplicity|1|1⟧ | ⟦M1.4_entropy|dz.H|1|10.77148946950059836608766766706950326719233269510408⟧ |

## 3. מודול 2: יחסים לינאריים בשלשות עוקבות (מישורים מקבילים)

**המשפחה:** `a·z_t + b·z_(t+1) + c·z_(t+2) + d ≡ 0`. מספר השלשות בבנייה ובבדיקה: ⟦M2_triples_train_test||1|[872, 875]⟧.

**יחסים מנוונים הוצאו.** יחס שבו a, ‏b ו־c כולם אפס מודולו m מתקיים לכל רצף שהוא, ולכן אינו מידע. בריצה הראשונה יחסים כאלה נספרו בטעות, והתיקון תועד ביומן.

**M2.1–M2.2: חיפוש מלא במקדמים עד `16`:**

| מודולוס | צירופים שנבדקו | יחסים שמתקיימים בבנייה | יחסים שעוברים את הבדיקה |
|---|---|---|---|
| ⟦M2.1-2.2_exhaustive_triple_relations_bound16|@mod_N|0|mod_N⟧ | ⟦M2.1-2.2_exhaustive_triple_relations_bound16|mod_N.tried|1|35,936⟧ | ⟦M2.1-2.2_exhaustive_triple_relations_bound16|mod_N.train_relations|1|0⟧ | ⟦M2.1-2.2_exhaustive_triple_relations_bound16|mod_N.test_passing|1|0⟧ |
| ⟦M2.1-2.2_exhaustive_triple_relations_bound16|@mod_16|0|mod_16⟧ | ⟦M2.1-2.2_exhaustive_triple_relations_bound16|mod_16.tried|1|35,910⟧ | ⟦M2.1-2.2_exhaustive_triple_relations_bound16|mod_16.train_relations|1|0⟧ | ⟦M2.1-2.2_exhaustive_triple_relations_bound16|mod_16.test_passing|1|0⟧ |
| ⟦M2.1-2.2_exhaustive_triple_relations_bound16|@mod_3|0|mod_3⟧ | ⟦M2.1-2.2_exhaustive_triple_relations_bound16|mod_3.tried|1|34,606⟧ | ⟦M2.1-2.2_exhaustive_triple_relations_bound16|mod_3.train_relations|1|0⟧ | ⟦M2.1-2.2_exhaustive_triple_relations_bound16|mod_3.test_passing|1|0⟧ |
| ⟦M2.1-2.2_exhaustive_triple_relations_bound16|@mod_49|0|mod_49⟧ | ⟦M2.1-2.2_exhaustive_triple_relations_bound16|mod_49.tried|1|35,936⟧ | ⟦M2.1-2.2_exhaustive_triple_relations_bound16|mod_49.train_relations|1|0⟧ | ⟦M2.1-2.2_exhaustive_triple_relations_bound16|mod_49.test_passing|1|0⟧ |
| ⟦M2.1-2.2_exhaustive_triple_relations_bound16|@mod_11|0|mod_11⟧ | ⟦M2.1-2.2_exhaustive_triple_relations_bound16|mod_11.tried|1|35,910⟧ | ⟦M2.1-2.2_exhaustive_triple_relations_bound16|mod_11.train_relations|1|0⟧ | ⟦M2.1-2.2_exhaustive_triple_relations_bound16|mod_11.test_passing|1|0⟧ |
| ⟦M2.1-2.2_exhaustive_triple_relations_bound16|@mod_17|0|mod_17⟧ | ⟦M2.1-2.2_exhaustive_triple_relations_bound16|mod_17.tried|1|35,936⟧ | ⟦M2.1-2.2_exhaustive_triple_relations_bound16|mod_17.train_relations|1|0⟧ | ⟦M2.1-2.2_exhaustive_triple_relations_bound16|mod_17.test_passing|1|0⟧ |
| ⟦M2.1-2.2_exhaustive_triple_relations_bound16|@mod_37|0|mod_37⟧ | ⟦M2.1-2.2_exhaustive_triple_relations_bound16|mod_37.tried|1|35,936⟧ | ⟦M2.1-2.2_exhaustive_triple_relations_bound16|mod_37.train_relations|1|0⟧ | ⟦M2.1-2.2_exhaustive_triple_relations_bound16|mod_37.test_passing|1|0⟧ |
| ⟦M2.1-2.2_exhaustive_triple_relations_bound16|@integers|0|integers⟧ | ⟦M2.1-2.2_exhaustive_triple_relations_bound16|integers.tried|1|35,936⟧ | ⟦M2.1-2.2_exhaustive_triple_relations_bound16|integers.train_relations|1|0⟧ | ⟦M2.1-2.2_exhaustive_triple_relations_bound16|integers.test_passing|1|0⟧ |

**M2.4: פתרון מלא בכל גודל מקדמים [הוכחה + ספירה מלאה].**
- **המשפט:** יחס לא מנוון מודולו |D| קיים אם ורק אם קיים יחס לא מנוון מודולו חזקת ראשוני אחת לפחות של |D|.
  - **כיוון אחד:** בוחרים את היחס מודולו אותה חזקת ראשוני, ואפס בכל השאר, ומחברים בשארית הסינית.
  - **הכיוון השני:** יחס לא מנוון מודולו |D| נשאר לא מנוון מודולו גורם אחד לפחות.
- **החיפוש:** לכל חזקת ראשוני q נבדקו כל הצירופים (a, b, c) מודולו q. ‏d נקבע מהשלשה הראשונה.

| q | צירופי (a,b,c) שנבדקו | יחסים בבנייה | יחסים שעוברים את הבדיקה |
|---|---|---|---|
| ⟦M2.4_complete_relations_mod_each_prime_power|@16|0|16⟧ | ⟦M2.4_complete_relations_mod_each_prime_power|16.candidates_abc|1|4,095⟧ | ⟦M2.4_complete_relations_mod_each_prime_power|16.train_relations|1|0⟧ | ⟦M2.4_complete_relations_mod_each_prime_power|16.train_and_test_relations|1|0⟧ |
| ⟦M2.4_complete_relations_mod_each_prime_power|@3|0|3⟧ | ⟦M2.4_complete_relations_mod_each_prime_power|3.candidates_abc|1|26⟧ | ⟦M2.4_complete_relations_mod_each_prime_power|3.train_relations|1|0⟧ | ⟦M2.4_complete_relations_mod_each_prime_power|3.train_and_test_relations|1|0⟧ |
| ⟦M2.4_complete_relations_mod_each_prime_power|@49|0|49⟧ | ⟦M2.4_complete_relations_mod_each_prime_power|49.candidates_abc|1|117,648⟧ | ⟦M2.4_complete_relations_mod_each_prime_power|49.train_relations|1|0⟧ | ⟦M2.4_complete_relations_mod_each_prime_power|49.train_and_test_relations|1|0⟧ |
| ⟦M2.4_complete_relations_mod_each_prime_power|@11|0|11⟧ | ⟦M2.4_complete_relations_mod_each_prime_power|11.candidates_abc|1|1,330⟧ | ⟦M2.4_complete_relations_mod_each_prime_power|11.train_relations|1|0⟧ | ⟦M2.4_complete_relations_mod_each_prime_power|11.train_and_test_relations|1|0⟧ |
| ⟦M2.4_complete_relations_mod_each_prime_power|@17|0|17⟧ | ⟦M2.4_complete_relations_mod_each_prime_power|17.candidates_abc|1|4,912⟧ | ⟦M2.4_complete_relations_mod_each_prime_power|17.train_relations|1|0⟧ | ⟦M2.4_complete_relations_mod_each_prime_power|17.train_and_test_relations|1|0⟧ |
| ⟦M2.4_complete_relations_mod_each_prime_power|@37|0|37⟧ | ⟦M2.4_complete_relations_mod_each_prime_power|37.candidates_abc|1|50,652⟧ | ⟦M2.4_complete_relations_mod_each_prime_power|37.train_relations|1|0⟧ | ⟦M2.4_complete_relations_mod_each_prime_power|37.train_and_test_relations|1|0⟧ |

- **מסקנה:** יחס לא מנוון מודולו |D| בחלק הבנייה: ⟦M2.4_nondegenerate_relation_mod_N_exists_on_train||1|שקר⟧.
- **על המספרים השלמים:** הדרגה המדויקת מעל Q של `[z_t, z_(t+1), z_(t+2), 1]` בחלק הבנייה היא ⟦M2.4_rank_over_Q_of_train_triples_with_constant||1|4⟧. דרגה `4` פירושה שאין שום יחס אפיני על השלמים. קיים יחס כזה: ⟦M2.4_integer_relation_exists_on_train||1|שקר⟧.
- **M2.3, בדיקת LLL** על `8` שלשות הבנייה הראשונות: מספר היחסים הלא מנוונים בבסיס המצומצם הוא ⟦M2.3_lll_relations_on_first_8_train_triples||1|0⟧. זה מתיישב עם הפתרון המלא של M2.4.

## 4. מודול 3: רמת הביט

- **(M3.1)** הכתובת הגדולה ביותר היא ⟦M3.1_max_z||1|16,271,725⟧. כל הכתובות קטנות מ־`2^24`: ⟦M3.1_all_below_2^24||1|אמת⟧.
- **(M3.2) העתקה אפינית מעל GF(2) לכל ביט פלט [אלימינציה מדויקת]:**
  - הדרגה של מערכת הבנייה לכל ביט: ⟦M3.2_gf2_affine_order1|ranks|1|[24, 24, 25, 22, 24, 22, 25, 22, 24, 22, 22, 24, 22, 25, 22, 22, 22, 22, 24, 22, 25, 25, 22, 24]⟧.
  - ביטים שמערכת הבנייה שלהם עקבית: ⟦M3.2_gf2_affine_order1|consistent_bits_train|1|[]⟧.
  - ביטים שמערכת הבנייה והבדיקה יחד עקבית בהם: ⟦M3.2_gf2_affine_order1|bits_consistent_train_and_test|1|[]⟧.
- **(M3.3)** סיבובים והזזות, ועוד XOR של קבוע: ⟦M3.3_shift_rotation_family_size||1|70⟧ העתקות. מתאימות לכל צעדי הבנייה: ⟦M3.3_train_matches||1|[]⟧.
  - **[הוכחה]** כל סיבוב וכל הזזה הם העתקות לינאריות מעל GF(2). לכן המשפחה הזו מוכלת במשפחה האפינית של M3.2, והתוצאות מתיישבות.
- **(M3.4) Berlekamp–Massey לכל ביט.**
  - **הערה על השיטה:** ‏BM מוצא **תמיד** LFSR שמשחזר את חלק הבנייה. לכן ההתאמה בבנייה מתקיימת מעצם הבנייה, והשאלה היא מה האורך L של ה־LFSR, ומה קורה בבדיקה.

| ביט | L בבנייה | תחזיות נכונות בבדיקה |
|---|---|---|
| ⟦M3.4_berlekamp_massey_per_bit|0.bit|1|0⟧ | ⟦M3.4_berlekamp_massey_per_bit|0.L_train|1|437⟧ | ⟦M3.4_berlekamp_massey_per_bit|0.test_correct|1|432⟧ מתוך ⟦M3.4_berlekamp_massey_per_bit|0.test_total|1|875⟧ |
| ⟦M3.4_berlekamp_massey_per_bit|1.bit|1|1⟧ | ⟦M3.4_berlekamp_massey_per_bit|1.L_train|1|437⟧ | ⟦M3.4_berlekamp_massey_per_bit|1.test_correct|1|418⟧ מתוך ⟦M3.4_berlekamp_massey_per_bit|1.test_total|1|875⟧ |
| ⟦M3.4_berlekamp_massey_per_bit|2.bit|1|2⟧ | ⟦M3.4_berlekamp_massey_per_bit|2.L_train|1|437⟧ | ⟦M3.4_berlekamp_massey_per_bit|2.test_correct|1|441⟧ מתוך ⟦M3.4_berlekamp_massey_per_bit|2.test_total|1|875⟧ |
| ⟦M3.4_berlekamp_massey_per_bit|3.bit|1|3⟧ | ⟦M3.4_berlekamp_massey_per_bit|3.L_train|1|436⟧ | ⟦M3.4_berlekamp_massey_per_bit|3.test_correct|1|431⟧ מתוך ⟦M3.4_berlekamp_massey_per_bit|3.test_total|1|875⟧ |
| ⟦M3.4_berlekamp_massey_per_bit|4.bit|1|4⟧ | ⟦M3.4_berlekamp_massey_per_bit|4.L_train|1|437⟧ | ⟦M3.4_berlekamp_massey_per_bit|4.test_correct|1|435⟧ מתוך ⟦M3.4_berlekamp_massey_per_bit|4.test_total|1|875⟧ |
| ⟦M3.4_berlekamp_massey_per_bit|5.bit|1|5⟧ | ⟦M3.4_berlekamp_massey_per_bit|5.L_train|1|437⟧ | ⟦M3.4_berlekamp_massey_per_bit|5.test_correct|1|437⟧ מתוך ⟦M3.4_berlekamp_massey_per_bit|5.test_total|1|875⟧ |
| ⟦M3.4_berlekamp_massey_per_bit|6.bit|1|6⟧ | ⟦M3.4_berlekamp_massey_per_bit|6.L_train|1|437⟧ | ⟦M3.4_berlekamp_massey_per_bit|6.test_correct|1|441⟧ מתוך ⟦M3.4_berlekamp_massey_per_bit|6.test_total|1|875⟧ |
| ⟦M3.4_berlekamp_massey_per_bit|7.bit|1|7⟧ | ⟦M3.4_berlekamp_massey_per_bit|7.L_train|1|438⟧ | ⟦M3.4_berlekamp_massey_per_bit|7.test_correct|1|431⟧ מתוך ⟦M3.4_berlekamp_massey_per_bit|7.test_total|1|875⟧ |
| ⟦M3.4_berlekamp_massey_per_bit|8.bit|1|8⟧ | ⟦M3.4_berlekamp_massey_per_bit|8.L_train|1|437⟧ | ⟦M3.4_berlekamp_massey_per_bit|8.test_correct|1|440⟧ מתוך ⟦M3.4_berlekamp_massey_per_bit|8.test_total|1|875⟧ |
| ⟦M3.4_berlekamp_massey_per_bit|9.bit|1|9⟧ | ⟦M3.4_berlekamp_massey_per_bit|9.L_train|1|440⟧ | ⟦M3.4_berlekamp_massey_per_bit|9.test_correct|1|430⟧ מתוך ⟦M3.4_berlekamp_massey_per_bit|9.test_total|1|875⟧ |
| ⟦M3.4_berlekamp_massey_per_bit|10.bit|1|10⟧ | ⟦M3.4_berlekamp_massey_per_bit|10.L_train|1|438⟧ | ⟦M3.4_berlekamp_massey_per_bit|10.test_correct|1|444⟧ מתוך ⟦M3.4_berlekamp_massey_per_bit|10.test_total|1|875⟧ |
| ⟦M3.4_berlekamp_massey_per_bit|11.bit|1|11⟧ | ⟦M3.4_berlekamp_massey_per_bit|11.L_train|1|437⟧ | ⟦M3.4_berlekamp_massey_per_bit|11.test_correct|1|451⟧ מתוך ⟦M3.4_berlekamp_massey_per_bit|11.test_total|1|875⟧ |
| ⟦M3.4_berlekamp_massey_per_bit|12.bit|1|12⟧ | ⟦M3.4_berlekamp_massey_per_bit|12.L_train|1|437⟧ | ⟦M3.4_berlekamp_massey_per_bit|12.test_correct|1|427⟧ מתוך ⟦M3.4_berlekamp_massey_per_bit|12.test_total|1|875⟧ |
| ⟦M3.4_berlekamp_massey_per_bit|13.bit|1|13⟧ | ⟦M3.4_berlekamp_massey_per_bit|13.L_train|1|438⟧ | ⟦M3.4_berlekamp_massey_per_bit|13.test_correct|1|420⟧ מתוך ⟦M3.4_berlekamp_massey_per_bit|13.test_total|1|875⟧ |
| ⟦M3.4_berlekamp_massey_per_bit|14.bit|1|14⟧ | ⟦M3.4_berlekamp_massey_per_bit|14.L_train|1|438⟧ | ⟦M3.4_berlekamp_massey_per_bit|14.test_correct|1|440⟧ מתוך ⟦M3.4_berlekamp_massey_per_bit|14.test_total|1|875⟧ |
| ⟦M3.4_berlekamp_massey_per_bit|15.bit|1|15⟧ | ⟦M3.4_berlekamp_massey_per_bit|15.L_train|1|439⟧ | ⟦M3.4_berlekamp_massey_per_bit|15.test_correct|1|440⟧ מתוך ⟦M3.4_berlekamp_massey_per_bit|15.test_total|1|875⟧ |
| ⟦M3.4_berlekamp_massey_per_bit|16.bit|1|16⟧ | ⟦M3.4_berlekamp_massey_per_bit|16.L_train|1|436⟧ | ⟦M3.4_berlekamp_massey_per_bit|16.test_correct|1|415⟧ מתוך ⟦M3.4_berlekamp_massey_per_bit|16.test_total|1|875⟧ |
| ⟦M3.4_berlekamp_massey_per_bit|17.bit|1|17⟧ | ⟦M3.4_berlekamp_massey_per_bit|17.L_train|1|437⟧ | ⟦M3.4_berlekamp_massey_per_bit|17.test_correct|1|445⟧ מתוך ⟦M3.4_berlekamp_massey_per_bit|17.test_total|1|875⟧ |
| ⟦M3.4_berlekamp_massey_per_bit|18.bit|1|18⟧ | ⟦M3.4_berlekamp_massey_per_bit|18.L_train|1|438⟧ | ⟦M3.4_berlekamp_massey_per_bit|18.test_correct|1|402⟧ מתוך ⟦M3.4_berlekamp_massey_per_bit|18.test_total|1|875⟧ |
| ⟦M3.4_berlekamp_massey_per_bit|19.bit|1|19⟧ | ⟦M3.4_berlekamp_massey_per_bit|19.L_train|1|437⟧ | ⟦M3.4_berlekamp_massey_per_bit|19.test_correct|1|441⟧ מתוך ⟦M3.4_berlekamp_massey_per_bit|19.test_total|1|875⟧ |
| ⟦M3.4_berlekamp_massey_per_bit|20.bit|1|20⟧ | ⟦M3.4_berlekamp_massey_per_bit|20.L_train|1|436⟧ | ⟦M3.4_berlekamp_massey_per_bit|20.test_correct|1|433⟧ מתוך ⟦M3.4_berlekamp_massey_per_bit|20.test_total|1|875⟧ |
| ⟦M3.4_berlekamp_massey_per_bit|21.bit|1|21⟧ | ⟦M3.4_berlekamp_massey_per_bit|21.L_train|1|437⟧ | ⟦M3.4_berlekamp_massey_per_bit|21.test_correct|1|451⟧ מתוך ⟦M3.4_berlekamp_massey_per_bit|21.test_total|1|875⟧ |
| ⟦M3.4_berlekamp_massey_per_bit|22.bit|1|22⟧ | ⟦M3.4_berlekamp_massey_per_bit|22.L_train|1|437⟧ | ⟦M3.4_berlekamp_massey_per_bit|22.test_correct|1|438⟧ מתוך ⟦M3.4_berlekamp_massey_per_bit|22.test_total|1|875⟧ |
| ⟦M3.4_berlekamp_massey_per_bit|23.bit|1|23⟧ | ⟦M3.4_berlekamp_massey_per_bit|23.L_train|1|437⟧ | ⟦M3.4_berlekamp_massey_per_bit|23.test_correct|1|416⟧ מתוך ⟦M3.4_berlekamp_massey_per_bit|23.test_total|1|875⟧ |

- ביטים שה־LFSR שלהם משחזר במלואו את חלק הבדיקה: ⟦M3.4_bits_fully_predicted_on_test||1|[]⟧.

## 5. מודול 4: רקורסיות אפיניות מסדר 1 ו־2

**השיטה [הוכחה + ספירה מלאה]:** נוסחה מודולו m קיימת אם ורק אם היא קיימת מודולו כל חזקת ראשוני של m. זה נובע משארית סינית. לכן בכל חזקת ראשוני נבדקו **כל** המקדמים האפשריים.

**סדר `1`:**

| רצף | q | מועמדים | פתרונות בבנייה | פתרונות שעוברים גם את הבדיקה |
|---|---|---|---|---|
| z | ⟦M4.1_z_mod_prime_powers_of_N|@16|0|16⟧ | ⟦M4.1_z_mod_prime_powers_of_N|16.candidates|1|256⟧ | ⟦M4.1_z_mod_prime_powers_of_N|16.train_solutions|1|0⟧ | ⟦M4.1_z_mod_prime_powers_of_N|16.train_and_test_solutions|1|0⟧ |
| z | ⟦M4.1_z_mod_prime_powers_of_N|@3|0|3⟧ | ⟦M4.1_z_mod_prime_powers_of_N|3.candidates|1|9⟧ | ⟦M4.1_z_mod_prime_powers_of_N|3.train_solutions|1|0⟧ | ⟦M4.1_z_mod_prime_powers_of_N|3.train_and_test_solutions|1|0⟧ |
| z | ⟦M4.1_z_mod_prime_powers_of_N|@49|0|49⟧ | ⟦M4.1_z_mod_prime_powers_of_N|49.candidates|1|2,401⟧ | ⟦M4.1_z_mod_prime_powers_of_N|49.train_solutions|1|0⟧ | ⟦M4.1_z_mod_prime_powers_of_N|49.train_and_test_solutions|1|0⟧ |
| z | ⟦M4.1_z_mod_prime_powers_of_N|@11|0|11⟧ | ⟦M4.1_z_mod_prime_powers_of_N|11.candidates|1|121⟧ | ⟦M4.1_z_mod_prime_powers_of_N|11.train_solutions|1|0⟧ | ⟦M4.1_z_mod_prime_powers_of_N|11.train_and_test_solutions|1|0⟧ |
| z | ⟦M4.1_z_mod_prime_powers_of_N|@17|0|17⟧ | ⟦M4.1_z_mod_prime_powers_of_N|17.candidates|1|289⟧ | ⟦M4.1_z_mod_prime_powers_of_N|17.train_solutions|1|0⟧ | ⟦M4.1_z_mod_prime_powers_of_N|17.train_and_test_solutions|1|0⟧ |
| z | ⟦M4.1_z_mod_prime_powers_of_N|@37|0|37⟧ | ⟦M4.1_z_mod_prime_powers_of_N|37.candidates|1|1,369⟧ | ⟦M4.1_z_mod_prime_powers_of_N|37.train_solutions|1|0⟧ | ⟦M4.1_z_mod_prime_powers_of_N|37.train_and_test_solutions|1|0⟧ |
| rank | ⟦M4.1_rank_mod_prime_powers_of_C|@16|0|16⟧ | ⟦M4.1_rank_mod_prime_powers_of_C|16.candidates|1|256⟧ | ⟦M4.1_rank_mod_prime_powers_of_C|16.train_solutions|1|0⟧ | ⟦M4.1_rank_mod_prime_powers_of_C|16.train_and_test_solutions|1|0⟧ |
| rank | ⟦M4.1_rank_mod_prime_powers_of_C|@3|0|3⟧ | ⟦M4.1_rank_mod_prime_powers_of_C|3.candidates|1|9⟧ | ⟦M4.1_rank_mod_prime_powers_of_C|3.train_solutions|1|0⟧ | ⟦M4.1_rank_mod_prime_powers_of_C|3.train_and_test_solutions|1|0⟧ |
| rank | ⟦M4.1_rank_mod_prime_powers_of_C|@7|0|7⟧ | ⟦M4.1_rank_mod_prime_powers_of_C|7.candidates|1|49⟧ | ⟦M4.1_rank_mod_prime_powers_of_C|7.train_solutions|1|0⟧ | ⟦M4.1_rank_mod_prime_powers_of_C|7.train_and_test_solutions|1|0⟧ |
| rank | ⟦M4.1_rank_mod_prime_powers_of_C|@11|0|11⟧ | ⟦M4.1_rank_mod_prime_powers_of_C|11.candidates|1|121⟧ | ⟦M4.1_rank_mod_prime_powers_of_C|11.train_solutions|1|0⟧ | ⟦M4.1_rank_mod_prime_powers_of_C|11.train_and_test_solutions|1|0⟧ |
| rank | ⟦M4.1_rank_mod_prime_powers_of_C|@17|0|17⟧ | ⟦M4.1_rank_mod_prime_powers_of_C|17.candidates|1|289⟧ | ⟦M4.1_rank_mod_prime_powers_of_C|17.train_solutions|1|0⟧ | ⟦M4.1_rank_mod_prime_powers_of_C|17.train_and_test_solutions|1|0⟧ |
| rank | ⟦M4.1_rank_mod_prime_powers_of_C|@37|0|37⟧ | ⟦M4.1_rank_mod_prime_powers_of_C|37.candidates|1|1,369⟧ | ⟦M4.1_rank_mod_prime_powers_of_C|37.train_solutions|1|0⟧ | ⟦M4.1_rank_mod_prime_powers_of_C|37.train_and_test_solutions|1|0⟧ |
| Abc | ⟦M4.1_Abc_mod7|@7|0|7⟧ | ⟦M4.1_Abc_mod7|7.candidates|1|49⟧ | ⟦M4.1_Abc_mod7|7.train_solutions|1|0⟧ | ⟦M4.1_Abc_mod7|7.train_and_test_solutions|1|0⟧ |

- נוסחה עוברת: z מודולו |D|: ⟦M4.1_z_formula_mod_N_exists_passing_test||1|שקר⟧; ‏rank: ⟦M4.1_rank_formula_mod_C_exists_passing_test||1|שקר⟧; ‏Abc: ⟦M4.1_Abc_formula_mod7_exists_passing_test||1|שקר⟧.

**סדר `2`:**

| רצף | q | מועמדים | פתרונות בבנייה | פתרונות שעוברים גם את הבדיקה |
|---|---|---|---|---|
| z | ⟦M4.2_z_mod_prime_powers_of_N|@16|0|16⟧ | ⟦M4.2_z_mod_prime_powers_of_N|16.candidates|1|4,096⟧ | ⟦M4.2_z_mod_prime_powers_of_N|16.train_solutions|1|0⟧ | ⟦M4.2_z_mod_prime_powers_of_N|16.train_and_test_solutions|1|0⟧ |
| z | ⟦M4.2_z_mod_prime_powers_of_N|@3|0|3⟧ | ⟦M4.2_z_mod_prime_powers_of_N|3.candidates|1|27⟧ | ⟦M4.2_z_mod_prime_powers_of_N|3.train_solutions|1|0⟧ | ⟦M4.2_z_mod_prime_powers_of_N|3.train_and_test_solutions|1|0⟧ |
| z | ⟦M4.2_z_mod_prime_powers_of_N|@49|0|49⟧ | ⟦M4.2_z_mod_prime_powers_of_N|49.candidates|1|117,649⟧ | ⟦M4.2_z_mod_prime_powers_of_N|49.train_solutions|1|0⟧ | ⟦M4.2_z_mod_prime_powers_of_N|49.train_and_test_solutions|1|0⟧ |
| z | ⟦M4.2_z_mod_prime_powers_of_N|@11|0|11⟧ | ⟦M4.2_z_mod_prime_powers_of_N|11.candidates|1|1,331⟧ | ⟦M4.2_z_mod_prime_powers_of_N|11.train_solutions|1|0⟧ | ⟦M4.2_z_mod_prime_powers_of_N|11.train_and_test_solutions|1|0⟧ |
| z | ⟦M4.2_z_mod_prime_powers_of_N|@17|0|17⟧ | ⟦M4.2_z_mod_prime_powers_of_N|17.candidates|1|4,913⟧ | ⟦M4.2_z_mod_prime_powers_of_N|17.train_solutions|1|0⟧ | ⟦M4.2_z_mod_prime_powers_of_N|17.train_and_test_solutions|1|0⟧ |
| z | ⟦M4.2_z_mod_prime_powers_of_N|@37|0|37⟧ | ⟦M4.2_z_mod_prime_powers_of_N|37.candidates|1|50,653⟧ | ⟦M4.2_z_mod_prime_powers_of_N|37.train_solutions|1|0⟧ | ⟦M4.2_z_mod_prime_powers_of_N|37.train_and_test_solutions|1|0⟧ |
| rank | ⟦M4.2_rank_mod_prime_powers_of_C|@16|0|16⟧ | ⟦M4.2_rank_mod_prime_powers_of_C|16.candidates|1|4,096⟧ | ⟦M4.2_rank_mod_prime_powers_of_C|16.train_solutions|1|0⟧ | ⟦M4.2_rank_mod_prime_powers_of_C|16.train_and_test_solutions|1|0⟧ |
| rank | ⟦M4.2_rank_mod_prime_powers_of_C|@3|0|3⟧ | ⟦M4.2_rank_mod_prime_powers_of_C|3.candidates|1|27⟧ | ⟦M4.2_rank_mod_prime_powers_of_C|3.train_solutions|1|0⟧ | ⟦M4.2_rank_mod_prime_powers_of_C|3.train_and_test_solutions|1|0⟧ |
| rank | ⟦M4.2_rank_mod_prime_powers_of_C|@7|0|7⟧ | ⟦M4.2_rank_mod_prime_powers_of_C|7.candidates|1|343⟧ | ⟦M4.2_rank_mod_prime_powers_of_C|7.train_solutions|1|0⟧ | ⟦M4.2_rank_mod_prime_powers_of_C|7.train_and_test_solutions|1|0⟧ |
| rank | ⟦M4.2_rank_mod_prime_powers_of_C|@11|0|11⟧ | ⟦M4.2_rank_mod_prime_powers_of_C|11.candidates|1|1,331⟧ | ⟦M4.2_rank_mod_prime_powers_of_C|11.train_solutions|1|0⟧ | ⟦M4.2_rank_mod_prime_powers_of_C|11.train_and_test_solutions|1|0⟧ |
| rank | ⟦M4.2_rank_mod_prime_powers_of_C|@17|0|17⟧ | ⟦M4.2_rank_mod_prime_powers_of_C|17.candidates|1|4,913⟧ | ⟦M4.2_rank_mod_prime_powers_of_C|17.train_solutions|1|0⟧ | ⟦M4.2_rank_mod_prime_powers_of_C|17.train_and_test_solutions|1|0⟧ |
| rank | ⟦M4.2_rank_mod_prime_powers_of_C|@37|0|37⟧ | ⟦M4.2_rank_mod_prime_powers_of_C|37.candidates|1|50,653⟧ | ⟦M4.2_rank_mod_prime_powers_of_C|37.train_solutions|1|0⟧ | ⟦M4.2_rank_mod_prime_powers_of_C|37.train_and_test_solutions|1|0⟧ |
| Abc | ⟦M4.2_Abc_mod7|@7|0|7⟧ | ⟦M4.2_Abc_mod7|7.candidates|1|343⟧ | ⟦M4.2_Abc_mod7|7.train_solutions|1|0⟧ | ⟦M4.2_Abc_mod7|7.train_and_test_solutions|1|0⟧ |

- נוסחה עוברת: z מודולו |D|: ⟦M4.2_z_formula_mod_N_exists_passing_test||1|שקר⟧; ‏rank: ⟦M4.2_rank_formula_mod_C_exists_passing_test||1|שקר⟧; ‏Abc: ⟦M4.2_Abc_formula_mod7_exists_passing_test||1|שקר⟧.

**על המספרים השלמים.** הנוסחה נפתרה במדויק מהזוגות או מהשלשות הראשונים, ואז נבדקה:
- סדר `1`: המקדמים ⟦M4.1_integers_rational_fit_from_first_pairs||1|[1830362/2490351, -1062160373385/830117]⟧. מתקיימת ב־⟦M4.1_integers_fit_holds_on_train_pairs||1|2⟧ זוגות בנייה, וב־⟦M4.1_integers_fit_holds_on_test_pairs||1|0⟧ זוגות בדיקה.
- סדר `2`: המקדמים ⟦M4.2_integers_rational_fit_from_first_triples||1|[4256898876875/8313317779123, -9781560121567/8313317779123, 37904864469248963836/8313317779123]⟧. מתקיימת ב־⟦M4.2_integers_fit_holds_on_train||1|3⟧ שלשות בנייה, וב־⟦M4.2_integers_fit_holds_on_test||1|0⟧ שלשות בדיקה.
- **[הוכחה]** המספרים האלה הם בדיוק מספר המשוואות שמהן המקדמים נפתרו. כלומר, הנוסחה לא מתקיימת באף צעד מעבר לאלה שהגדירו אותה.
- **(M4.3) GF(2) מסדר `2`:** הדרגות ⟦M4.3_gf2_affine_order2|ranks|1|[49, 49, 49, 49, 47, 47, 49, 47, 47, 49, 47, 49, 47, 49, 49, 47, 49, 47, 49, 47, 49, 49, 47, 47]⟧. ביטים עקביים בבנייה: ⟦M4.3_gf2_affine_order2|consistent_bits_train|1|[]⟧. ביטים עקביים בבנייה ובבדיקה יחד: ⟦M4.3_gf2_affine_order2|bits_consistent_train_and_test|1|[]⟧.

## 6. מודול 5: רגרסיה סימבולית במרחב S ו־G

- **(M5.1) הדקדוק, שנקבע מראש:** ⟦M5.1_grammar||1|{terminals: 47, terminal_names: S0..S6, G0..G6, Abc, c0..c31, ops: + - min max, depth: 3, wraps: raw, mod 32, forms: E1=terminal; E2=op(E1,E1); E3=op(E2,E1) or E1-E2}⟧.
- **(M5.4)** הקשר `G − S = (0,1,1,1,1,1,0)` מתקיים בכל רשומה: ⟦M5.4_G_minus_S_constant||1|אמת⟧. ‏G נכלל במפורש באופרנדים ובמטרות.
- **(M5.2)** סך כל ההערכות של צמדי (ביטוי, עטיפה): ⟦M5.2_total_expression_evaluations||1|58,389,604⟧.

| רכיב יעד | הערכות | ביטויים שמתאימים לכל צעדי הבנייה | ביטויים שעוברים את הבדיקה |
|---|---|---|---|
| S0_next | ⟦M5.2_symbolic_search|S0_next.evaluations|1|4,170,686⟧ | ⟦M5.2_symbolic_search|S0_next.train_matches|1|0⟧ | ⟦M5.2_symbolic_search|S0_next.test_passing_count|1|0⟧ |
| S1_next | ⟦M5.2_symbolic_search|S1_next.evaluations|1|4,170,686⟧ | ⟦M5.2_symbolic_search|S1_next.train_matches|1|0⟧ | ⟦M5.2_symbolic_search|S1_next.test_passing_count|1|0⟧ |
| S2_next | ⟦M5.2_symbolic_search|S2_next.evaluations|1|4,170,686⟧ | ⟦M5.2_symbolic_search|S2_next.train_matches|1|0⟧ | ⟦M5.2_symbolic_search|S2_next.test_passing_count|1|0⟧ |
| S3_next | ⟦M5.2_symbolic_search|S3_next.evaluations|1|4,170,686⟧ | ⟦M5.2_symbolic_search|S3_next.train_matches|1|0⟧ | ⟦M5.2_symbolic_search|S3_next.test_passing_count|1|0⟧ |
| S4_next | ⟦M5.2_symbolic_search|S4_next.evaluations|1|4,170,686⟧ | ⟦M5.2_symbolic_search|S4_next.train_matches|1|0⟧ | ⟦M5.2_symbolic_search|S4_next.test_passing_count|1|0⟧ |
| S5_next | ⟦M5.2_symbolic_search|S5_next.evaluations|1|4,170,686⟧ | ⟦M5.2_symbolic_search|S5_next.train_matches|1|0⟧ | ⟦M5.2_symbolic_search|S5_next.test_passing_count|1|0⟧ |
| S6_next | ⟦M5.2_symbolic_search|S6_next.evaluations|1|4,170,686⟧ | ⟦M5.2_symbolic_search|S6_next.train_matches|1|0⟧ | ⟦M5.2_symbolic_search|S6_next.test_passing_count|1|0⟧ |
| G0_next | ⟦M5.2_symbolic_search|G0_next.evaluations|1|4,170,686⟧ | ⟦M5.2_symbolic_search|G0_next.train_matches|1|0⟧ | ⟦M5.2_symbolic_search|G0_next.test_passing_count|1|0⟧ |
| G1_next | ⟦M5.2_symbolic_search|G1_next.evaluations|1|4,170,686⟧ | ⟦M5.2_symbolic_search|G1_next.train_matches|1|0⟧ | ⟦M5.2_symbolic_search|G1_next.test_passing_count|1|0⟧ |
| G2_next | ⟦M5.2_symbolic_search|G2_next.evaluations|1|4,170,686⟧ | ⟦M5.2_symbolic_search|G2_next.train_matches|1|0⟧ | ⟦M5.2_symbolic_search|G2_next.test_passing_count|1|0⟧ |
| G3_next | ⟦M5.2_symbolic_search|G3_next.evaluations|1|4,170,686⟧ | ⟦M5.2_symbolic_search|G3_next.train_matches|1|0⟧ | ⟦M5.2_symbolic_search|G3_next.test_passing_count|1|0⟧ |
| G4_next | ⟦M5.2_symbolic_search|G4_next.evaluations|1|4,170,686⟧ | ⟦M5.2_symbolic_search|G4_next.train_matches|1|0⟧ | ⟦M5.2_symbolic_search|G4_next.test_passing_count|1|0⟧ |
| G5_next | ⟦M5.2_symbolic_search|G5_next.evaluations|1|4,170,686⟧ | ⟦M5.2_symbolic_search|G5_next.train_matches|1|0⟧ | ⟦M5.2_symbolic_search|G5_next.test_passing_count|1|0⟧ |
| G6_next | ⟦M5.2_symbolic_search|G6_next.evaluations|1|4,170,686⟧ | ⟦M5.2_symbolic_search|G6_next.train_matches|1|0⟧ | ⟦M5.2_symbolic_search|G6_next.test_passing_count|1|0⟧ |

- **(M5.3)** נבדקו ⟦M5.3_permutations_scanned||1|5,040⟧ תמורות של S. מתאימות לכל צעדי הבנייה: ⟦M5.3_permutations_matching_all_train||1|0⟧.
  - התמורות עם הכי הרבה התאמות בבנייה: ⟦M5.3_best_permutations_by_train_matches||1|[{pi: [3, 4, 6, 0, 1, 2, 5], train: 1, test: 0}, {pi: [0, 6, 5, 4, 1, 3, 2], train: 1, test: 0}, {pi: [0, 6, 5, 1, 4, 3, 2], train: 1, test: 0}, {pi: [0, 6, 4, 5, 1, 3, 2], train: 1, test: 0}, {pi: [0, 6, 4, 1, 5, 3, 2], train: 1, test: 0}]⟧.
  - תמורה שתלויה ב־Abc: ⟦M5.3_abc_conditioned_permutations||1|{1: {train_pairs: 121, test_pairs: 121, perms_matching_all_train: 0}, 2: {train_pairs: 125, test_pairs: 123, perms_matching_all_train: 0}, 3: {train_pairs: 128, test_pairs: 128, perms_matching_all_train: 0}, 4: {train_pairs: 121, test_pairs: 115, perms_matching_all_train: 0}, 5: {train_pairs: 121, test_pairs: 141, perms_matching_all_train: 0}, 6: {train_pairs: 135, test_pairs: 130, perms_matching_all_train: 0}, 7: {train_pairs: 122, test_pairs: 117, perms_matching_all_train: 0}}⟧.

## 7. מודול 6: טבלה מאוחדת והצעד הבא

| משפחה | מועמדים | בבנייה | בבדיקה |
|---|---|---|---|
| ⟦M6.1_table|0.family|1|M2 יחס לינארי בשלשות, מקדמים עד 16, mod_N⟧ | ⟦M6.1_table|0.candidates|1|35936⟧ | ⟦M6.1_table|0.train|1|0⟧ | ⟦M6.1_table|0.test|1|0⟧ |
| ⟦M6.1_table|1.family|1|M2 יחס לינארי בשלשות, מקדמים עד 16, mod_16⟧ | ⟦M6.1_table|1.candidates|1|35910⟧ | ⟦M6.1_table|1.train|1|0⟧ | ⟦M6.1_table|1.test|1|0⟧ |
| ⟦M6.1_table|2.family|1|M2 יחס לינארי בשלשות, מקדמים עד 16, mod_3⟧ | ⟦M6.1_table|2.candidates|1|34606⟧ | ⟦M6.1_table|2.train|1|0⟧ | ⟦M6.1_table|2.test|1|0⟧ |
| ⟦M6.1_table|3.family|1|M2 יחס לינארי בשלשות, מקדמים עד 16, mod_49⟧ | ⟦M6.1_table|3.candidates|1|35936⟧ | ⟦M6.1_table|3.train|1|0⟧ | ⟦M6.1_table|3.test|1|0⟧ |
| ⟦M6.1_table|4.family|1|M2 יחס לינארי בשלשות, מקדמים עד 16, mod_11⟧ | ⟦M6.1_table|4.candidates|1|35910⟧ | ⟦M6.1_table|4.train|1|0⟧ | ⟦M6.1_table|4.test|1|0⟧ |
| ⟦M6.1_table|5.family|1|M2 יחס לינארי בשלשות, מקדמים עד 16, mod_17⟧ | ⟦M6.1_table|5.candidates|1|35936⟧ | ⟦M6.1_table|5.train|1|0⟧ | ⟦M6.1_table|5.test|1|0⟧ |
| ⟦M6.1_table|6.family|1|M2 יחס לינארי בשלשות, מקדמים עד 16, mod_37⟧ | ⟦M6.1_table|6.candidates|1|35936⟧ | ⟦M6.1_table|6.train|1|0⟧ | ⟦M6.1_table|6.test|1|0⟧ |
| ⟦M6.1_table|7.family|1|M2 יחס לינארי בשלשות, מקדמים עד 16, integers⟧ | ⟦M6.1_table|7.candidates|1|35936⟧ | ⟦M6.1_table|7.train|1|0⟧ | ⟦M6.1_table|7.test|1|0⟧ |
| ⟦M6.1_table|8.family|1|M2 יחס אפיני בשלשות מודולו |D|, כל גודל מקדמים (שלם, לפי חזקות ראשוני)⟧ | ⟦M6.1_table|8.candidates|1|N^3⟧ | ⟦M6.1_table|8.train|1|חזקות ראשוני: 16:0, 3:0, 49:0, 11:0, 17:0, 37:0⟧ | ⟦M6.1_table|8.test|1|אין⟧ |
| ⟦M6.1_table|9.family|1|M2 יחס אפיני בשלשות על המספרים השלמים (דרגה מעל Q)⟧ | ⟦M6.1_table|9.candidates|1|כל המקדמים⟧ | ⟦M6.1_table|9.train|1|דרגה 4⟧ | ⟦M6.1_table|9.test|1|אין⟧ |
| ⟦M6.1_table|10.family|1|M3 העתקה אפינית מעל GF(2), סדר 1 (24 ביטים)⟧ | ⟦M6.1_table|10.candidates|1|24⟧ | ⟦M6.1_table|10.train|1|0⟧ | ⟦M6.1_table|10.test|1|0⟧ |
| ⟦M6.1_table|11.family|1|M3 סיבוב/הזזה ועוד XOR של קבוע⟧ | ⟦M6.1_table|11.candidates|1|70⟧ | ⟦M6.1_table|11.train|1|0⟧ | ⟦M6.1_table|11.test|1|0⟧ |
| ⟦M6.1_table|12.family|1|M3 LFSR לכל ביט (Berlekamp–Massey)⟧ | ⟦M6.1_table|12.candidates|1|24⟧ | ⟦M6.1_table|12.train|1|24⟧ | ⟦M6.1_table|12.test|1|0⟧ |
| ⟦M6.1_table|13.family|1|M4 רקורסיה אפינית מסדר 1, z מודולו |D|⟧ | ⟦M6.1_table|13.candidates|1|N^2⟧ | ⟦M6.1_table|13.train|1|כל חזקות הראשוני: 16:0, 3:0, 49:0, 11:0, 17:0, 37:0⟧ | ⟦M6.1_table|13.test|1|אין⟧ |
| ⟦M6.1_table|14.family|1|M4 רקורסיה אפינית מסדר 1, rank מודולו C(37,6)⟧ | ⟦M6.1_table|14.candidates|1|C^2⟧ | ⟦M6.1_table|14.train|1|כל חזקות הראשוני: 16:0, 3:0, 7:0, 11:0, 17:0, 37:0⟧ | ⟦M6.1_table|14.test|1|אין⟧ |
| ⟦M6.1_table|15.family|1|M4 רקורסיה אפינית מסדר 1, Abc מודולו 7⟧ | ⟦M6.1_table|15.candidates|1|49⟧ | ⟦M6.1_table|15.train|1|0⟧ | ⟦M6.1_table|15.test|1|0⟧ |
| ⟦M6.1_table|16.family|1|M4 רקורסיה אפינית מסדר 2, z מודולו |D|⟧ | ⟦M6.1_table|16.candidates|1|N^3⟧ | ⟦M6.1_table|16.train|1|כל חזקות הראשוני: 16:0, 3:0, 49:0, 11:0, 17:0, 37:0⟧ | ⟦M6.1_table|16.test|1|אין⟧ |
| ⟦M6.1_table|17.family|1|M4 רקורסיה אפינית מסדר 2, rank מודולו C(37,6)⟧ | ⟦M6.1_table|17.candidates|1|C^3⟧ | ⟦M6.1_table|17.train|1|כל חזקות הראשוני: 16:0, 3:0, 7:0, 11:0, 17:0, 37:0⟧ | ⟦M6.1_table|17.test|1|אין⟧ |
| ⟦M6.1_table|18.family|1|M4 רקורסיה אפינית מסדר 2, Abc מודולו 7⟧ | ⟦M6.1_table|18.candidates|1|343⟧ | ⟦M6.1_table|18.train|1|0⟧ | ⟦M6.1_table|18.test|1|0⟧ |
| ⟦M6.1_table|19.family|1|M4 העתקה אפינית מעל GF(2), סדר 2 (24 ביטים)⟧ | ⟦M6.1_table|19.candidates|1|24⟧ | ⟦M6.1_table|19.train|1|0⟧ | ⟦M6.1_table|19.test|1|0⟧ |
| ⟦M6.1_table|20.family|1|M5 דקדוק סימבולי, 14 רכיבי יעד (S ו־G)⟧ | ⟦M6.1_table|20.candidates|1|58389604⟧ | ⟦M6.1_table|20.train|1|0⟧ | ⟦M6.1_table|20.test|1|0⟧ |
| ⟦M6.1_table|21.family|1|M5 תמורה של S (5,040)⟧ | ⟦M6.1_table|21.candidates|1|5040⟧ | ⟦M6.1_table|21.train|1|0⟧ | ⟦M6.1_table|21.test|1|0⟧ |

- **(M6.2) האם נוסחה למצב המלא עברה את קריטריון ההצלחה:** ⟦M6.2_a_full_state_formula_passed||1|שקר⟧.
- **לכן, לפי הפרוטוקול, הרשומה ה־⟦M0.1_next_record_ordinal||1|1,750⟧ לא חושבה.** אין נוסחה שעברה, ולכן אין צעד מוכח להציג.

## 8. מה התוצאות אומרות

- **מה שנשאר מוכח:** המרחב קשיח וממוספר באופן חד־ערכי, ולרצף יש ייצוג דטרמיניסטי מלא (סעיף 21 בדוח המתוקן).
- **מה שנמצא כאן:** בתוך המשפחות שנבדקו בחקירה 2, אין נוסחה קומפקטית שעוברת את קריטריון ההצלחה. בכל המשפחות, פרט ל־BM, אין אפילו נוסחה שמתאימה לכל צעדי הבנייה. ‏BM מתאים לבנייה מעצם הבנייה, אבל אף LFSR שהוא מצא לא משחזר את חלק הבדיקה במלואו (סעיף 4).
- **מה לא נבדק:**
  - פולינומים מדרגה `2` ומעלה מודולו |D|.
  - ביטויים בעומק גדול מ־`3`.
  - פונקציות של התאריך.
  - מחוללים לא לינאריים מעל GF(2).
  - תלות בזיכרון של יותר משני צעדים.
  - טענה על משפחות אלה דורשת חקירה נפרדת.

## 9. דרך החישוב לסוכן הבודק

כל הסקריפטים נמצאים ב־`examiner_recomputation/inv2/`. ההרצה, לפי הסדר:
- `i2_data.py`: חילוץ הנתונים, ‏M0.1–M0.2.
- `i2_selftest.py`: האימות הסינתטי, ‏M0.3–M0.8.
- `i2_modules.py`: מודולים `1–5`, והטבלה המאוחדת.
- `render2.py`: יצירת הדוח הזה.
- `check2.py`: הבודק.

הסקריפט `make_inv2.sh` מריץ את כולם. כל מספר בדוח נמשך מ־`inv2/results/sources2.json`.
