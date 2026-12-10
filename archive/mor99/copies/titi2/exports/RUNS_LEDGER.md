# יומן ההרצות בפועל (Runs Ledger)

**מה יש כאן:** כל הרצה שביצעתי בפועל על הקבצים שסיפקת, וכל קוד שסופק ולא הורץ, יחד עם הסיבה.
- **טביעות אצבע:** SHA-256, 16 התווים הראשונים.
- **המניפסט המלא** (194 קבצים): `master_synthesis/out/03_MANIFEST.json`.

## א. הרצות של **הקוד שלך** (קודי v5 של הסוכן), ועל אותם קלטים

**איפה:** `investigation8_v5_audit/rerun/`.
**איך:** ההרצה נעשתה עם `OUT=rerun/out`, על אותם קלטים (`01_states.csv`, `03_P128.json`, `06_state_geometry.json`), שזהים בייט אחר בייט לקלטים של v4.
**ההשוואה:** בוצעה גודל אחר גודל ב-`code/compare_rerun.py`, והתוצאה ב-`out/compare_rerun.json`.

| # | קוד | sha הקוד | פלט ההרצה | sha הפלט | מה מחושב | מול הפלט שסיפקת |
|---|---|---|---|---|---|---|
| A1 | `investigation8_v5_audit/agent_code/05_permutations.py` | `1c699728862d0e8d` | `investigation8_v5_audit/rerun/out/05_permutations.npz` | `ff28ce3ab57b7f6b` | Σ_N: ‏999 תמורות, seed 20261121, במלא ובבלוקים | זהה בייט אחר בייט ✔ זהה לקובץ שלך |
| A2 | `investigation8_v5_audit/agent_code/07_facets_boundary.py` | `fe3c9a82435ce140` | `investigation8_v5_audit/rerun/out/07_facets_boundary.json` | `d6967fe2fe01b23e` | פאות ושפה מול Σ_N | 120/120 ערכים זהים ✔ זהה לקובץ שלך |
| A3 | `investigation8_v5_audit/agent_code/08_hulls_barycenter.py` | `9c2c57ca7c1bb1b4` | `investigation8_v5_audit/rerun/out/08_hulls_barycenter.json` | `a78d9e577dd9b201` | קליפות, בריצנטרים ואינרציה מול Σ_N | 192/192 (32 דקות; ההרצה הראשונה נעצרה על מגבלת זמן) ✔ זהה לקובץ שלך |
| A4 | `investigation8_v5_audit/agent_code/09_steps_lags.py` | `6f4ff8b51cfcf429` | `investigation8_v5_audit/rerun/out/09_steps_lags.json` | `ed2cbab4f84bfdb0` | צעדים, פיגורים, D1 מול Σ_N | 1,493/1,493 ✔ זהה לקובץ שלך |
| A5 | `investigation8_v5_audit/agent_code/10_skeleton.py` | `616774ffad2b0abe` | `investigation8_v5_audit/rerun/out/10_skeleton.json` | `5626b1f62511f5ba` | מרחקי שלד מול Σ_N | 101/101 ✔ זהה לקובץ שלך |
| A6 | `investigation8_v5_audit/agent_code/11_cells_fibers_rho.py` | `a2f0c826defbf792` | `investigation8_v5_audit/rerun/out/11_cells_fibers_rho.json` | `67ca6a8adef04300` | תאי j, סיבים, ρ מול Σ_N | 336/336 ✔ זהה לקובץ שלך |
| A7 | `investigation8_v5_audit/agent_code/12_transition_operator.py` | `c86e085403d65129` | `investigation8_v5_audit/rerun/out/12_transition_operator.json` | `7e235963ba2bd671` | אופרטור מעבר ומרקוביות מול Σ_N | 45/45 ✔ זהה לקובץ שלך |
| A8 | `investigation8_v5_audit/agent_code/13_theta_caseB.py` | `16e19e269509dfb3` | `investigation8_v5_audit/rerun/out/13_theta_caseB.json` | `75432d5f9a7fbce7` | Θ (מקרה B) מול Σ_N | 20/20 ✔ זהה לקובץ שלך |
| A9 | `investigation8_v5_audit/agent_code/14_feedback_caseC.py` | `c02f5d491b46d2bc` | `investigation8_v5_audit/rerun/out/14_feedback_caseC.json` | `b51797105909b3ff` | משוב (מקרה C) מול Σ_N | 25/25 ✔ זהה לקובץ שלך |

**סיכום א':** קודים 07–14 הורצו כולם. **2,332 מתוך 2,332 ערכים זהים לפלטים שסיפקת.** ההכרעה שמחושבת מתוך ההרצה: 495 גדלים, 0 חריגות עקביות, כלומר **A** לפי המפרט המקורי (`out/compare_rerun.json`, sha `2dc8d7a746e82f26`).

**לא הורץ מתוך v5:**
- **`15_decision.py`:** הלוגיקה שלו מומשה מחדש ב-`compare_rerun.py`, והתוצאה זהה לקובץ ההכרעה. הקוד עצמו לא הורץ.
- **`02`, `03`, `06`:** זהים בייט אחר בייט, או בתוכן, לקודי v4, ולכן לא הורצו.
- **`01`, `04`:** הקודים לא נמסרו. התקבלו רק הפלטים, והם זהים בייט אחר בייט.

## ב. הרצות של **קוד שכתבתי** על הקבצים שסיפקת

| # | קוד | sha הקוד | פלטים (sha) | מה מחושב | תוצאה מרכזית |
|---|---|---|---|---|---|
| B1 | `investigation8_v5_audit/code/verify_nonaffinity.py` | `e8aa5010d9f6b447` | `investigation8_v5_audit/out/verify_nonaffinity.json` `5cd4645d37537046` | אימות מידע הצ'אט על אי-אפיניות (V12/V13) | נכון בעיקרו. טעות אחת (y של C = 2) ודיוק אחד בדרגה |
| B2 | `investigation8_v5_audit/code/compare_rerun.py` | `eae259e8942c062a` | `investigation8_v5_audit/out/compare_rerun.json` `2dc8d7a746e82f26` | השוואת ההרצה העצמאית לפלטים שלך, וחישוב ההכרעה מחדש | 2,332/2,332; ‏A |
| B3 | `system_report/code/01_space.py` | `1b682cd644904994` | `system_report/out/01_space.json` `999b202f155cb3e0` | מנייה ממצה של D, ‏S, שכבות, תאים, סיבים | כל המשפטים מתקיימים |
| B4 | `system_report/code/02_polytope.py` | `1617d1c85044ac8c` | `system_report/out/02_polytope.json` `22048a2ac9ab3bdc`<br>`system_report/out/02_vertex_facet_incidence.csv` `07cf7adf62db3e72` | P₁₂₈: חלות, גרף, טריאנגולציה, משפחות פאות, עידון צבעים | Aut = {id} |
| B5 | `system_report/code/03_S_strata.py` | `cfc6ec472651cd9a` | `system_report/out/03_S_strata.json` `7abfc396e65e4cca` | ריבוד כל S לפי סריג הפאות | 954 פאות נושאות; פנים = h*₇ |
| B6 | `system_report/code/04_data.py` | `3758cce75d90550a` | `system_report/out/04_data.json` `ffdd76816a936a36`<br>`system_report/out/04_fibres.csv` `8118b289b8431c47`<br>`system_report/out/04_state_facet_incidence.csv` `a2b8b01915c16aaa` | שיכון S11, סיבים, מרחקים, גרפי מעבר | 1,749 שונים; 77 פאות |
| B7 | `system_report/code/05_findings.py` | `f23c8e04a6243491` | `system_report/out/05_findings.json` `e20255e47b48cf68`<br>`system_report/out/05_incidence_B.csv` `057d23a126c19fc9`<br>`system_report/out/05_relation_G.csv` `6118a12e298fb828` | מטריצות B ו-G, ורישום הממצאים | ΣB = tr G |
| B8 | `investigation8_v6/code/01_time.py` | `30370234868388e7` | `investigation8_v6/out/01_time.json` `fabb2e2a91c1587a` | זהות הזמן, 22 מחלקות, 7 מעברים עם h ≥ 7 | ✔ |
| B9 | `investigation8_v6/code/02_supports.py` | `83c079614f06b619` | `investigation8_v6/out/02_supports.json` `62c1cbeaa3dd68fc` | תומכים, הדרות ופריטים בלעדיים, 9 תתי-קטעים | 326 עקביים, כולם הדרות |
| B10 | `investigation8_v6/code/03_separation_hulls.py` | `781edecc3cfc9946` | `investigation8_v6/out/03_separation_hulls.json` `c50e64cd754247a1` | 63+31+3 חלוקות, הפרדה מדויקת עם סף לכל צד, הכלות | 0 הפרדות מעל הסף |
| B11 | `investigation8_v6/code/04_cones.py` | `47f2e10feaecedcb` | `investigation8_v6/out/04_cones.json` `e52564a80ad9dfa6` | קונוסים על 6 חלקים | אין קונוס אמיתי מעל הסף |
| B12 | `investigation8_v6/code/05_theta.py` | `d4840dba089ca4ac` | `investigation8_v6/out/05_theta.json` `2ffbccabf550e3c5` | הדרות Θ בהקשר (חלק, j_n) | 80 עקביות |
| B13 | `investigation8_v6/code/06_decision.py` | `7091f22bdcfa9f40` | `investigation8_v6/out/06_decision.json` `b4e727a41f9c7bb9` | הכרעה מכנית | C |
| B14 | `investigation8_v6/code/07_pigeonhole.py` | `3af9a4c55d87d62c` | `investigation8_v6/out/07_pigeonhole.json` `f5e3fbc272a64bf6` | כפייה מעוצמה | 307/307 כפויות |
| B15 | `investigation8_v6/code/08_gate.py` | `14dc987a3159037f` | `investigation8_v6/out/08_gate.json` `65223bd380701c2e` | כלל השער | A |
| B16 | `investigation8_v6/code/09_fine_classes.py` | `3ca81e32e9a5cb67` | `investigation8_v6/out/09_fine_classes.json` `be5d7a058cd96aaa` | 22 מחלקות, סף לכל צד | 4 קונוסים ו-2 הפרדות |
| B17 | `investigation8_v6/code/10_functional.py` | `9cd97c439c509a19` | `investigation8_v6/out/10_functional.json` `dbaba1ace8b9b6e8` | האם המעבר הוא פונקציה במנות גסות | לא, בשום מנה |
| B18 | `master_synthesis/code/01_verify_S11_claims.py` | `70c7184bd721d34f` | `master_synthesis/out/01_verify_S11_claims.json` `5731e14fb1753357` | אימות כל מספר שמופיע בהנחיה למסמך המאסטר | 3 אי-התאמות (Σv, ‏d_M, ‏1.85) |
| B19 | `master_synthesis/code/02_ledger.py` | `7c4815863516767e` | `master_synthesis/out/02_ledger.json` `39389ea22ea7862b` | ספר הזהויות | 45/45 |
| B20 | `master_synthesis/code/03_manifest.py` | `4201ac06d2e151a4` | `master_synthesis/out/03_MANIFEST.json` `4e6ec80cfebfc8c3` | מניפסט SHA-256 | 194 קבצים |

**קודים משותפים ומוחלפים ב-v6:**
- `investigation8_v6/code/common.py` (sha `30f2e2504d749862`): טעינה וכלי LP מדויקים, ללא פלט משלו.
- `config_v6.json` (sha `e55daad742f09b03`).
- `superseded_05_theta_trans.py` ו-`out/superseded_*`: העיצוב הקודם, עם חסמי מנייה. הוחלף ואינו חלק מההכרעה.
- **שחזור של system_report:** קודי 01–05 הורצו שוב ב-2026-11-22, ו-10/10 הפלטים יצאו זהים בייט אחר בייט.

## ג. קבצים שסיפקת **ולא הורצו** (והסיבה)

| קבצים | סיבה | מה נעשה במקום |
|---|---|---|
| `geometric_study/1_hull_certificate.py`, `2_verify_certificate.py`, `3_space_identity.py`, `4_time_layer.py` | כולם קוראים את `R1/data/jspreadsheet.xlsx`, שלא נמסר. ‏(2 משתמש בו רק לשורת ה-sha, אבל דורש גם lrs ו-Normaliz, שלא מותקנים כאן) | קריאה מלאה. בדיקת טביעות אצבע ושרשרת משמורת. **התעודה אומתה בעקיפין:** הקודקודים זהים, ו-system_report שחזר כל ספירה ממצה |
| `comparison_v6/other/4_time_layer_v6.py` | אותו קובץ נתונים חסר | קריאה מלאה. **4 הקונוסים ו-2 ההפרדות שוחזרו באופן בלתי-תלוי** (B, ‏`09_fine_classes`) |
| `simplex_identity/hull_convS.py`, `space_identity_E2505_fragment.py` | נתונים חסרים, וקטע של קוד בלבד | התעודה שוחזרה מהתעודה הקיימת, בלי הרצה (sha `6138ff19…`) |
| `investigation8_v4/code/01–18` (קודי v4) | לא הורצו מחדש. הפלטים שלהם (01, 03, 05) שימשו כקלט לכל העבודה, ואומתו מול `18_MANIFEST.json` ומול v5 (זהים) | ניתוח קוד מול פלט ב-`investigation8_v4/SUMMARY.md` |
| `investigation8_v5_audit/agent_code/15_decision.py`, ‏02, ‏03, ‏06 | ראו סעיף א' | — |

