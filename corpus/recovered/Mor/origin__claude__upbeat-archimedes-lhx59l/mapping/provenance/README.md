# שרשרת המקור: מהקובץ הגולמי ועד הקלט של verify.py

| קובץ | מה הוא עושה | הפלט |
|---|---|---|
| check_raw.py | בודק את stage2_colex_formal.csv מול jspreadsheet.xlsx: תאריך, id, ‏x, ‏Abc, ‏rank ו-z | 0 אי-התאמות. ‏N_A ו-K שווים למקסימום הנצפה בכל מקטע |
| inputs_vs_raw.py | בודק את קובצי הקלט של §11.1 ואת REC מול הגולמי | 0 אי-התאמות |
| snf_from_raw.py | ‏SNF של הצעדים בכל משטר, מהגולמי | ‏S2: גורמים [1, 2] |
| manifest.py | sha256 של כל חוליה בשרשרת | MANIFEST.tsv; השורש (root) ב-MANIFEST.root |
| vcheck_inputs.py | ניתוח AST: באיזה קלט כל בדיקת V משתמשת | 14 בדיקות: גולמי בלבד. 67: ‏segment/N_A/K נגזרים. 3: ‏REC/R06 עם segment. 19: לא קוראות נתונים |
| regimes_side_by_side.py | ‏PARAMS R1–R9 מ-stage1 מול S1–S11, עם המקסימום הנצפה בגולמי | regimes_side_by_side.tsv |
| e6_sensitivity.py | ‏E6 בשני הגבולות | 8 בלוקים בשני הגבולות |

**הגבלה:** ‏vcheck_inputs.py הוא ניתוח סטטי. הוא לא אומת בהרצה דינמית.
**לא נבדק מול הגולמי:** ‏R06 (‏06_records_full.csv).
