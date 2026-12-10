# A6, ‏b02: אישורים

1. "אני מאשר: אשתמש רק בשפה ובפורמליזם של שלושת התחומים (מערכות דינמיות בדידות; פוליטופים קמורים, גאומטריה בדידה ונקודות סריג; אופטימיזציה קומבינטורית ואלגוריתמים), ללא תיאור ביצוע טכני."
2. "אני מאשר: האובייקט הוא S11 (משנית S1–S11), N=37, K=7, k_6=6, 𝒟={(x,C)}, x=(x_1<…<x_6)∈{1..37}^6, C∈{1..7}, |𝒟|=7·C(37,6)=16,273,488, Q=36·Δ_7, ו-abc הוא איבר יחד עם QWERTY."
3. "אני מאשר: לא אציג מידע על K=31 או K=36 בגוף הדוח. ממצא כזה יתויג ויוצג רק בטבלת האובייקטים האחרים."
4. "אני מאשר: לא אעבוד מהזיכרון, ואפעל רק לפי המסננים שבקובץ SP/v2/filters.py."
5. "אני מאשר: לא אחשב, לא אבדוק נכונות ולא אמחק שורה."

---
**הערות לבאץ' b02:**
- **מקור ה-batch:** כל 520 השורות מהענף ‏Mor:claude/simplex-merge-identity-iilny6 (SHA קפוא 9a14cdf).
- **סטטוס קוד:** לכל קובץ קוד בבאץ' יש פלט במאגר. הקבצים וקבצי הפלט שלהם:
  - `time_layer_v3/v4/v5/*.py` ← `report.txt`;
  - `verify_certificate.py` ← `verify_certificate_output.txt`;
  - `verify_36D7.py` ← `verify_36D7_output.txt`;
  - `geometric_study/1_hull_certificate.py` ← `1_hull_certificate.json`;
  - `geometric_study/2_verify_certificate.py` ← `2_verify_certificate.txt`.

  לכן אף שורה לא סומנה "קיים חלקית – קוד בלבד". זה עקבי עם b01.
- **תווית האובייקט:** ‏S11 ניתן לפי מה שכתוב במקור: ‏"1749 observations"; ‏"S11 = 1749 records" ב-verify_36D7_output.txt:23; ‏P_128 = conv(S), ‏S = Φ(D) ⊆ 36Δ_7 = Q. בשורת ה-MANIFEST שבתוך ה-zip האוכלוסייה לא כתובה, ולכן היא סומנה "לא מצוין במקור".
- **הכרעה פתוחה:** שורה אחת, ‏P1-007253. המקור עצמו כותב שם "too small to decide".
- **תג המקור:** ‏source_tag מעתיק את מיקום הקובץ (archive_superseded) ואת מזהי הבדיקה או התגים כפי שהם כתובים במקור, למשל ‏[A1] PASS, ‏Theorem 4, ‏claimed, ‏Lemma.
- **תיקון A6_language.md:** הסעיף של github-documentation-system-29xco7 נכתב מחדש. כל 761 הקבצים הלא-נגזרים בענף זהים לקבצים של simplex-merge-identity-iilny6, ו-758 מהם זהים גם לקבצים של stoic-cannon-9xo0uh. מהמילון הוסרו 2 כינויים שמקורם היחיד היה domain_filter_documentation/.
