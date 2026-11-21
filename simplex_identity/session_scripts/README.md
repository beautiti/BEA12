# סקריפטים שרצו בתיקיית העבודה הזמנית של הסשן (scratchpad)

הקבצים בתיקייה הזו הועתקו לריפו כדי שיהיה תיעוד לקוד שהריץ אותם. הם לא חלק מהצינור הרשמי (Makefile), וחלקם תלוי בנתיבים של הסשן.

| קובץ | מה הוא עשה | איפה התוצאות שלו |
|---|---|---|
| `verify_identity.py` | ספירה מלאה של S, הסיבים ו־Ehrhart (בדיקה ראשונית) | רק בתשובות בשיחה. הוחלף ב־`verify_36D7.py`. |
| `verify_data.py` | בדיקות על 2,505 הרשומות, מאוחדות (האיחוד נפסל אחר כך) | רק בשיחה. הוחלף ב־`verify_36D7.py`, עם הפרדת משטרים. |
| `metric_checks.py` | אורכי צלעות בקואורדינטות y ו־m, חסם Lipschitz על הרשומות | רק בשיחה, ובסעיף 7 של `IDENTITY_36D7_FORMAL.md` |
| `sym.py` | בדיקת הסימטריות של S | רק בשיחה. נכלל אחר כך ב־`verify_36D7.py` (בדיקה C1). |
| `run_final.sh`, `run_v2.sh`, `run_repro.sh` | הפעלה של הרצות כתהליכים מנותקים | `rejected/time_layer_S11_output.txt`, `time_layer_v2/report.txt`, `reproduction_container_outputs/container.log` |
| `evidence/time_layer_v2_live_run_report.txt` | הפלט של ההרצה החיה בחזית (14:35:46–14:38:42, קוד יציאה 0) | – |
| `evidence/convS.in`, `evidence/convS.out` | ההרצה הראשונה של Normaliz על 79 הקודקודים | התוצאות שוחזרו אחר כך ב־`verify_certificate.py` (N1, N2) |

## הרצה מחודשת מתוך הריפו (כדי לבדוק שהקוד באמת רץ)

| קובץ | קוד יציאה | פלט |
|---|---|---|
| `verify_data.py` | 0 | `outputs/verify_data.output.txt` |
| `metric_checks.py` | 0 | `outputs/metric_checks.output.txt` |
| `sym.py` | 0 | `outputs/sym.output.txt` |
| `verify_identity.py` | **1, שגיאת הזחה. הגרסה שבריפו לא רצה.** | `outputs/verify_identity.output.txt`. **לא נכלל בחבילה.** התוצאות שלו חושבו מחדש ב־`verify_36D7.py` (A1–A6). |
