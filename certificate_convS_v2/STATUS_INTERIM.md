# מצב ביניים: זו עדיין לא התעודה הסופית

**מצב נכון ל־2026-12-21, ‏17:45 UTC.** ה־commit הזה הוא תמונת מצב של עבודה שעוד נמשכת. הוא נשמר כדי ששום ממצא לא יישאר רק בסביבת ההרצה.

- **עדיין רץ:** ‏Normaliz ‎-B ‏EhrhartSeries. אחריו תרוץ בדיקת IDP (‏HilbertBasis על קלט polytope).
- **קבצים לא סופיים:**
  - `integrality_report.txt` / `.json`: נוצרו לפני ריצות Normaliz החדשות. ‏I7a ו־I7b מסומנות בהם FAIL כי הפלט עוד לא היה קיים. הם יופקו מחדש.
  - `engines/verify_normaliz.txt`: ‏S1 (‏Ehrhart) ממתינה לסיום הריצה.
  - `engines/run_metadata.json`: ייכתב בסוף run_engines.py.
- **עוד לא קיימים:** `certificate.json`, ‏`verification_report.*`, ‏`verify_independent.txt`, ‏`negative_controls.txt`, ‏`SHA256SUMS`.
- **המצב הסופי:** ייקבע רק ב־commit הבא. הוא יכלול את כל הדוחות שהופקו מחדש, וקובץ זה יוסר ממנו.

## עדכון 17:45 UTC
- **שינוי בעקבות הבקשה שלך:** הורדו כל מגבלות הזמן והזיכרון מ־Ehrhart ומ־IDP. סקריפט שמירת הזיכרון (idp_memory_watchdog.sh) נמחק. ‏IDP עבר לסקריפט נפרד, `engines/run_idp.py`, בלי שום מגבלה.
- **הריצה המלאה התחילה מחדש ב־17:40 UTC.** ‏`engines/inputs/` ו־`engines/outputs/` נוצרים עכשיו מחדש. בקומיט הזה הם חלקיים.
