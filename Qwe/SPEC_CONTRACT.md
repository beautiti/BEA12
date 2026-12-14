# Qwe — מפרט עבודה וחוזה

מפרט זה נבנה מתוך ההגדרות שלך (חמשת הקידודים, מבנה העץ וכללי פסק הדין) ומתוך 150 התבניות שנבנו מ-27 הפריטים. כל סעיף מממש הגדרה שלך. טבלת המעקב בסעיף 10 מראה איזו הגדרה מומשה באיזה סעיף.

סטטוס: טיוטה לאישורך. שום דבר לא רץ על המאגרים ושום דבר לא נדחף לפני אישורך.

---

## 0. מטרה

לעבור על כל המאגר מקצה לקצה ולהכריע לגבי כל טענה מתמטית שמופיעה בו אם היא **מוכחת**, **מופרכת** או **לא מוכרעת**:
- כל קומיט נפתח, ואין קובץ שלא עוברים עליו;
- לכל טענה נבנה עץ אימות;
- מוצגים סיכומים נפרדים של הוכחות, הפרכות ולא-מוכרעות.

"טענה מתמטית" היא כל מופע של אחד מ-150 האובייקטים המתמטיים (התבניות), בכל ייצוג: מסמך, קוד, נוטבוק.

## 1. מונחים

| מונח | הגדרה |
|---|---|
| אובייקט | blob, tree או commit בתוך מאגר ה-git, או איבר בתוך ארכיון שנמצא ב-blob |
| מופע תבנית | מקום בטקסט, או בביטוי שהופק מ-AST, שבו תבנית P### נתפסת |
| קשירה (binding) | המיפוי ממצייני-המקום של התבנית אל הסמלים שנתפסו בפועל, למשל `$th → \theta` או `$th → theta` |
| מחלקת אלפא | התבנית ותאומותיה בשקילות-אלפא (עמודה `alpha_equivalent_to`). שתי טענות שוות-מבנה אם הן באותה מחלקה |
| סוג יחס | נגזר מהתבנית עצמה (`classify150.py`): משוואה, אי-שוויון, אי-שוויון ≠, שייכות, הכלה, חתימה, כלל השמה (↦), אובייקט |
| צורת השלילה | התבנית שבה היחס הראשי מוחלף בשלילתו: = ↔ ≠, ∈ ↔ ∉, ≤ ↔ >, < ↔ ≥. משמשת לזיהוי התנגשות לוגית |

## 2. קלט וכיסוי

### 2.1 השלמת מאגר האובייקטים — לפני הסריקה
המאגרים הם `beautiti/Mor` ו-`beautiti/Mor99`. כל הפעולות שלהלן מוסיפות אובייקטים לתיקיית `.git` הקיימת בלבד, בלי ייצוא קבצים:
1. `git fetch --unshallow`, אם המאגר רדוד.
2. `git fetch origin '+refs/heads/*:refs/remotes/origin/*' '+refs/pull/*:refs/remotes/pull/*' '+refs/tags/*:refs/tags/*'`.
3. שליפה של כל SHA של קומיט שמופיע ב-GitHub Activity API, ב-Events API וב-Pulls API (`state=all`, כולל קומיטים של כל PR). כך נכללים גם קומיטים שנמחקו או נדרסו ב-force-push. כל SHA שלא קיים מקומית נשלף ישירות: `git fetch origin <sha>`.
4. נרשמת רשימת ה-refs המלאה, וכל SHA שלא ניתן לשלוף נרשם עם הסיבה. אף SHA לא נעלם בשקט.

### 2.2 מנייה
- `git cat-file --batch-all-objects --batch-check` מונה את **כל** האובייקטים, כולל בלתי-ישיגים.
- לכל אובייקט נרשמים:
  - סוג וגודל;
  - האם הוא ישיג מ-ref כלשהו (`git rev-list --objects --all`);
  - **כל** הנתיבים שבהם הוא מופיע, בכל tree ובכל קומיט. כך נכללים גם נתיבים חוזרים וקבצים מוסתרים, כמו קבצי נקודה ותתי-תיקיות.
- סדר העיבוד ממוין לפי מזהה אובייקט, כדי שהתוצאה תהיה דטרמיניסטית.

### 2.3 קריאה — במקום, לקריאה בלבד
- **blob:** נקרא בזרימה מתוך `git cat-file --batch`, לזיכרון. שום קובץ לא נכתב לדיסק.
- **ארכיונים** (zip, tar, gz, tar.gz, bz2, xz, ובכלל זה `.xlsx` ו-`.docx`, שהם zip):
  - נפרשים ב-RAM, איבר אחרי איבר, ברקורסיה בכל עומק;
  - כל איבר מקבל מזהה `oid!path/in/archive`;
  - מעגל נעצר לפי SHA-256 של האיבר: איבר שכבר עובד לא נפרש שוב, ונרשם כחוזר.
- **פענוח טקסט:**
  - קודם UTF-8, אחר כך UTF-16 עם BOM;
  - לאחר מכן נרמול NFD ב-RAM;
  - מה שאינו טקסט מנותב לפי סוגו (2.4).

### 2.4 ניתוב לפי סוג

| סוג | קידודים |
|---|---|
| `.py`, ותאי קוד ב-`.ipynb` | AST + Provenance (מחרוזות תיעוד והערות כטקסט) |
| `.json`, `.yaml`/`.yml`, `.md`, `.tex`, `.txt`, `.rst`, `.html`, `.ipynb` (תאי markdown), `.tsv`, וכל blob טקסטואלי אחר | Provenance |
| `.npy`, `.npz`, `.csv`, `.tsv`, `.xlsx` | Serialized |
| `.cnf`, `.drat`, `.lrat` (טקסט או בינארי) | Proof Certificates |
| כל אובייקט | Hashing |

אובייקט שלא נפתח נרשם בסיבה מתוך הרשימה הבאה, ונספר בנפרד:
- `BINARY_UNSUPPORTED`
- `ARCHIVE_CORRUPT`
- `DECODE_FAILED`
- `FETCH_FAILED`

### 2.5 יומן כיסוי
- לכל אובייקט ולכל איבר נכתבת שורה ב-`progress.jsonl`, עם הקידודים שהופעלו עליו והתוצאה.
- סך העיבוד חייב להיות שווה לסך המנייה. אחרת הריצה אינה COMPLETE (ראו 9).

## 3. מנוע התבניות

### 3.1 התאמה
- 150 התבניות (`PATTERNS_150.tsv`) רצות על PCRE2 דרך `rg -P`, על טקסט בצורת NFD.
- כל מופע מחזיר:
  - מזהה תבנית;
  - היסט התחלה וסוף;
  - הקשירות (הערכים של הקבוצות `v_*`).
- התאמה אינה תלויה באותיות: מציין-מקום תופס כל סמל, חייב לחזור כאותו סמל, ושני מצייני-מקום חייבים להיות סמלים שונים.

### 3.2 צורות שלילה
- לכל תבנית שיש לה יחס ראשי נבנית, באותו מחולל, תבנית שלילה (מוגדרת בסעיף 1).
- תבנית השלילה משמשת **רק** לזיהוי התנגשות (6.3), ולא ליצירת טענות חדשות.
- אין שלילה לתבניות מסוג חתימה, כלל השמה ואובייקט. הסיבה: אין להן יחס בינארי ראשי, והן מופרכות רק דרך דוגמה נגדית בנתונים.

### 3.3 מקומות ההפעלה
1. בכל blob ואיבר טקסטואלי, שורה-שורה וגם על פני מעברי שורה, כדי לתפוס נוסחה שנשברה בין שורות.
2. בכל ביטוי שהופק מ-AST (4.2), אחרי `ast.unparse`.

## 4. חמשת הקידודים

### 4.1 קידוד E1 — Provenance & Schema Graph
- **קלט:** כל אובייקט טקסטואלי (2.4).
- **מה מחולץ:**
  - **מופעי תבניות:** כל מופע יוצר צומת `CLAIM`.
  - **מזהים ומפתחות:**
    - ב-JSON ו-YAML: נתיבי מפתחות מלאים (`a.b[3].c`) וערכיהם;
    - ב-Markdown: כותרות, עוגנים וקישורים;
    - ב-TeX: `\label` / `\ref`.
  - **הפניות צולבות:** כל ערך או קישור שהוא נתיב קובץ, שם קובץ, שם פונקציה או מזהה שקיים במאגר.
    - הן נפתרות מול טבלת הנתיבים (2.2) ומול שמות הפונקציות (4.2).
    - כל הפניה נפתרת לאובייקט בקומיט **של המסמך המפנה**.
  - **שדות סטטוס:** מפתח בסכמה שערכו סטטוס הכרעה: PROVEN / REFUTED / UNVERIFIED, או מוכח / מופרך / לא מוכרע. השדה נקשר לטענה שבאותו רשומה או מקטע.
  - **מניפסטים:** קבצים בפורמט `sha256sum` (כמו `MANIFEST.sha256` ו-`SHA256SUMS`). כל שורה בהם היא קשת "מאומת-hash" בין שם קובץ לבין hash.
- **שימוש בתבניות:** מופע תבנית הוא השורש. ההפניות שבאותו מסמך (באותו מקטע, או בכל המסמך כשאין מקטעים) הן הקשתות שיוצאות ממנו.

### 4.2 קידוד E2 — AST (ללא הרצה)
- **קלט:** כל blob של `.py`, ותאי קוד של `.ipynb`, מכל קומיט.
- **פירוק:** `ast.parse` ב-RAM. קוד שאינו נפרק נרשם `DECODE_FAILED`, עם השגיאה המלאה.
- **צמתים שמחולצים** (נגזרים מסוגי היחס של התבניות, נספח א):

  | סוג יחס | צמתי AST נושאים |
  |---|---|
  | משוואה | `Compare` עם `Eq` (בתוך `assert`, `if`, `while`, `return`); קריאות `np.allclose`, `np.isclose`, `np.array_equal`, `math.isclose`, `np.testing.assert_*`; `Assign` שבו המטרה והערך יחד נתפסים בתבנית |
  | אי-שוויון | `Compare` עם `Lt`, `LtE`, `Gt`, `GtE`, כולל שרשרת |
  | ≠ | `Compare` עם `NotEq`; `len(·) > 0` / `.size > 0` מול ∅ |
  | שייכות | `Compare` עם `In` / `NotIn`; בדיקת תחום `a <= x <= b` |
  | הכלה | `<=` בין קבוצות, `issubset`, `np.isin(...).all()` |
  | חתימה / כלל השמה | `FunctionDef`, `Lambda`: מספר הפרמטרים מול מספר הגורמים בתחום, וה-`return` מול הצד הימני |
  | אובייקט | `Tuple` או בנאי עם אותו מספר רכיבים |
  | כל הסוגים | קבועים: `Assign` של מספר או מחרוזת ברמת מודול או פונקציה |

- **שימוש בתבניות:** כל צומת נושא עובר `ast.unparse` ואחר כך את 150 התבניות. צומת שנתפס יוצר צומת `RULE`.
- **כתיבות פלט:** קריאות `np.save`, `np.savez`, `to_csv`, `to_excel`, `open(..., 'w')`, `json.dump`, `write_text`, עם נתיב קבוע או נתיב שמורכב מקבועים. הן מקשרות את הסקריפט לפלטים שלו (4.5).
- **קריאות נתונים:** קריאות `np.load`, `read_csv`, `read_excel`, `open(...)` עם נתיב קבוע. הן קושרות את שמות המשתנים בחוק אל קובצי הנתונים (4.4).
- **השוואת גרסאות:** לכל נתיב, לאורך הקומיטים בסדר טופולוגי, נבנית קבוצת חוקים לפי (מחלקת אלפא, פונקציה מכילה). מכאן נגזרים ממצאי `FINDING`:
  - **סתירה:** חוק שהוחלף בצורת השלילה שלו.
  - **שינוי:** אותה מחלקה עם ביטוי אחר.
  - **פער:** חוק שנעלם.

### 4.3 קידוד E3 — Proof Certificates (DRAT / LRAT)
- **קלט:** כל זוג `.cnf` + `.drat`/`.lrat` שמקושר יחד. הקישור הוא לפי אותו שם בסיס באותו tree, הפניה ממסמך, או מניפסט.
- **בודק:**
  - `drat-trim` עבור DRAT, `lrat-check` עבור LRAT. שניהם נבנים מקוד מקור בתיקיית כלים מחוץ למאגר.
  - ה-SHA-256 של הקובץ הבינארי של הבודק נכנס לנעילה.
  - התעודה מוזרמת מה-blob לבודק דרך stdin או pipe.
- **פלט:** צומת `CERT` עם `VERIFIED` או `FAILED`, ועם הפלט המלא של הבודק (מצביע: hash של הפלט).
- **קישור לעץ:**
  - אם הסקריפט כתב את `.cnf` או את תעודת ההוכחה (כתיבת פלט, 4.2), `CERT` נתלה מתחת ל-`CODE_VERSION` של אותו סקריפט.
  - אחרת `CERT` נתלה ישירות מתחת לטענה שמפנה אליו. במקרה הזה אין במסלול ענף AST, והמשמעות לפסק הדין מוגדרת ב-6.

### 4.4 קידוד E4 — Serialized Arrays & Tables
- **קלט:**
  - `.npy`/`.npz`: `np.load(..., mmap_mode='r')` על buffer בזיכרון;
  - `.csv`/`.tsv`: קריאה בחלקים;
  - `.xlsx`: `openpyxl` במצב `read_only`, גיליון אחרי גיליון.
- **קשירת משתנים:**
  - שמות המשתנים בביטוי של `RULE` נקשרים לנתונים דרך קריאות הנתונים שבאותו סקריפט (4.2): משתנה שהוצב מ-`np.load('x.npy')` נקשר ל-`x.npy`.
  - שמות עמודות בטבלה נקשרים לפי `df['col']` או `df.col`.
- **בדיקת אינווריאנט:**
  - ביטוי החוק נבדק על **כל** הערכים, בחלקים, לפי סוג היחס (נספח א).
  - **סובלנות:** רק מה שהחוק עצמו מצהיר עליו (`rtol`/`atol` ב-AST). בלי הצהרה, השוויון מדויק.
  - **מעריך מוגבל:** פעולות חשבון, השוואות, אינדוקס וחיתוך, ו-ufuncs של numpy. **לא מורץ קוד מהמאגר.** החוק מוערך כביטוי בלבד.
- **פלט:** צומת `DATA_CHECK` עם השדות:
  - `checked` (מספר הערכים שנבדקו);
  - `total`;
  - `violations`;
  - `first_counterexample` (קואורדינטות: קובץ, גיליון, שורה, עמודה או אינדקס, והערכים בשני צדי היחס).

### 4.5 קידוד E5 — Content-Addressable Hashing (SHA-256 / Git Merkle DAG)
- **זהות:**
  - מזהה ה-git של כל אובייקט (SHA-1, כפי שהמאגר שומר);
  - בנוסף SHA-256 של התוכן, מחושב בזרימה ב-RAM.
  - מזהי commit ו-tree יוצרים את ה-Merkle DAG.
- **כפילויות:** אותו SHA-256 בנתיבים, בקומיטים או במאגרים שונים, וגם בתוך ארכיונים.
- **גרסה קפואה:** blob שאותו נתיב מצביע עליו ללא שינוי לאורך רצף קומיטים. נרשם טווח הקומיטים.
- **פלט מגרסת קוד ספציפית:**
  - קובץ פלט מקושר לסקריפט שכתב אותו (כתיבת פלט, 4.2);
  - הקשר מאומת כשה-blob של הפלט והגרסה של הסקריפט מופיעים יחד ב-tree של הקומיט שבו הפלט נוסף או שונה.
  - צומת `CODE_VERSION` מחזיק את (commit, נתיב, SHA-1, SHA-256) של הסקריפט.

## 5. העץ (DAG)

### 5.1 צמתים
מזהה כל צומת הוא `node_id = SHA-256(JSON קנוני של שדות הזהות שלו)`.

| סוג | שדות זהות | שדות נוספים |
|---|---|---|
| `CLAIM` (שורש) | מאגר, commit, נתיב (או `oid!member`), היסט התחלה/סוף, מזהה תבנית | פריט, שורה או מפתח, SHA-1/SHA-256 של ה-blob, קשירות, שדה סטטוס אם יש |
| `RULE` (ביניים) | מאגר, commit, נתיב, `lineno`, `col_offset`, מזהה תבנית | `ast_signature = SHA-256(ast.dump(node))`, סוג הצומת, קשירות, פונקציה מכילה |
| `CODE_VERSION` (ביניים) | מאגר, commit, נתיב, SHA-1 | SHA-256, האם קפוא + טווח |
| `OUTPUT` (ביניים) | מאגר, commit, נתיב, SHA-1 | SHA-256, מזהה `RULE` של כתיבת הפלט |
| `DATA_CHECK` (עלה) | `OUTPUT`, `RULE` | checked / total / violations / first_counterexample, מקור הסובלנות |
| `CERT` (עלה) | SHA-256 של cnf, SHA-256 של התעודה, שם הבודק + SHA-256 של הבינארי | VERIFIED / FAILED, hash של פלט הבודק |
| `FINDING` | סוג (סתירה / שינוי / פער / כפילות / קפוא), אובייקטים מעורבים | — |

### 5.2 קשתות

| קשת | תנאי לקיומה |
|---|---|
| `CLAIM → RULE` | (א) הפניה מפורשת מהמסמך של הטענה אל הסקריפט, הפונקציה או הנתיב (4.1), או מניפסט; **וגם** (ב) `RULE` באותה מחלקת אלפא כמו `CLAIM` |
| `RULE → CODE_VERSION` | ה-`RULE` נמצא ב-blob של אותה גרסה |
| `CODE_VERSION → OUTPUT` | כתיבת פלט מאומתת (4.5) |
| `OUTPUT → DATA_CHECK` | קשירת משתנים (4.4) אל אותו `OUTPUT` |
| `CODE_VERSION → CERT` | הסקריפט כתב את ה-cnf או את תעודת ההוכחה |
| `CLAIM → CERT` | הפניה מפורשת מהמסמך לתעודה |
| `CLAIM — CLAIM` (קשר) | הפניה צולבת בין שני המסמכים, או אותו מפתח או מזהה בסכמה |

### 5.3 חתימת קשת
```
edge_sig = SHA-256( edge_type ‖ src.node_id ‖ dst.node_id ‖ src.content_sha256 ‖ dst.content_sha256 )
```
- `content_sha256` הוא ה-SHA-256 של ה-blob שהצומת יושב בו. עבור `DATA_CHECK` ו-`CERT` זה ה-hash של תוצאת הבדיקה.
- בסוף הריצה כל החתימות מחושבות מחדש מתוך ה-blobs.
- קשת שהחתימה שלה לא תואמת נחשבת לא קיימת, וסיבת הניתוק נרשמת: `EDGE_HASH_MISMATCH`.

## 6. פסק הדין — אלגוריתם

לכל `CLAIM`, בסדר הזה:

### 6.1 איסוף מסלולים
כל המסלולים משורש לעלה דרך קשתות תקפות:
- **מסלול עם ענף AST:** `CLAIM → RULE → CODE_VERSION → (OUTPUT → DATA_CHECK | CERT)`.
- **מסלול בלי ענף AST:** `CLAIM → CERT`.

### 6.2 הפרכה (REFUTED) — נבדקת ראשונה, כי דוגמה נגדית אחת מכריעה
הטענה **מופרכת** אם מתקיים לפחות אחד מאלה:
- **(א) דוגמה נגדית:** קיים מסלול עם ענף AST שבו ב-`DATA_CHECK` יש `violations > 0`. נרשמות הקואורדינטות.
- **(ב) התנגשות לוגית ישירה בין שני צמתים מקושרים:**
  1. `CLAIM` מקושר נתפס בצורת השלילה של אותה מחלקת אלפא, עם אותן קשירות; או
  2. שני שדות סטטוס מנוגדים (מוכח מול מופרך) על אותה טענה בצמתים מקושרים.

  נרשמים שני הצמתים.

### 6.3 הוכחה (PROVEN)
אם הטענה לא מופרכת, היא **מוכחת** אם קיים מסלול עם ענף AST, שכל הקשתות בו תקפות וחתומות, ושהעלה שלו הוא אחד מאלה:
- `CERT` = `VERIFIED`;
- `DATA_CHECK` עם `checked == total`, `total > 0` ו-`violations == 0` (כיסוי 100% ללא חריגים).

### 6.4 לא מוכרע (UNVERIFIED)
אחרת הטענה **לא מוכרעת**, ונרשמת נקודת הניתוק הראשונה מתוך הקודים הבאים:

| קוד | משמעות |
|---|---|
| `NO_AST_RULE` | אין קשת `CLAIM → RULE` |
| `NO_HASH_MATCHED_OUTPUT` | אין `OUTPUT` מאומת-hash ואין `CERT` מתחת לגרסת הקוד |
| `NO_VERIFIED_CERT` | יש רק `CERT` = `FAILED` |
| `PARTIAL_COVERAGE` | `checked < total` |
| `RULE_NOT_EVALUABLE` | הביטוי חורג מהמעריך המוגבל, או שמשתנה לא נקשר לנתונים |
| `NO_INVARIANT` | סוג "אובייקט", שאין לו אינווריאנט. מוכרע רק דרך `CERT` |
| `EDGE_HASH_MISMATCH` | חתימת קשת שלא תואמת |

### 6.5 כללים
- התאמת תבנית לבדה יוצרת שורש, ואף פעם לא פסק דין.
- טענה עם כמה מסלולים: כל המסלולים נרשמים, ופסק הדין נקבע לפי סדר הבדיקות 6.2 → 6.3 → 6.4.

## 7. ממצאים נלווים (לא פסקי דין)
- סתירות, שינויים ופערים בין גרסאות קוד (4.2).
- כפילויות וגרסאות קפואות (4.5).
- אובייקטים שלא נפתחו, עם הסיבה (2.4).

## 8. תוצרים

### 8.1 `Qwe/verdict_dag.json` — מצביעים בלבד, בלי תוכן
```
meta:      status (COMPLETE | STOPPED), lock (SHA-256 של כל קובצי הנעילה), גרסאות כלים,
           מאגרים, refs, SHA שלא נשלפו + סיבה, זמני התחלה וסיום
coverage:  objects_enumerated, objects_processed, archive_members, not_opened[{id, reason}],
           bytes_scanned
nodes:     [ צמתים לפי 5.1 ]
edges:     [ {type, src, dst, edge_sig, valid} ]
claims:    [ {claim_id, pattern, item, verdict, paths[], refutation{kind, counterexample | conflict_pair},
              break_point} ]
totals:    {PROVEN, REFUTED, UNVERIFIED}            ← סיכום נפרד לכל סטטוס
by_pattern: {P001..P150: {PROVEN, REFUTED, UNVERIFIED, claims}}
by_item:    {1..27: {PROVEN, REFUTED, UNVERIFIED, claims}}
findings:  [ ממצאים לפי 7 ]
```

### 8.2 `Qwe/verdict_dag.progress.jsonl`
- שורה לכל אובייקט שעובד, מצביעים בלבד.
- נכתב תוך כדי הריצה, ומשמש לעצירה מפורשת.

## 9. חוזה

1. **כיסוי מלא:** כל אובייקט מכל מאגר, כל קומיט, כל איבר בארכיון. `objects_processed` חייב להיות שווה ל-`objects_enumerated`.
2. **ללא מגבלת זמן:** הריצה נמשכת עד סוף העיבוד.
3. **עצירה מפורשת:**
   - הפרעה (SIGINT/SIGTERM), כשל או סיום הסשן כותבים `status: STOPPED`, עם האובייקט האחרון שעובד, הספירות והסיכומים עד אותה נקודה.
   - `COMPLETE` נכתב רק כשסעיף 1 מתקיים.
4. **אין השתקה:** כל שגיאה של כלי חיצוני (rg, git, הבודק) נרשמת במלואה. כל קוד יציאה שאינו הצלחה או "לא נמצא" עוצר את הריצה עם `STOPPED`.
5. **לקריאה בלבד:** שום קובץ במאגר לא משתנה ולא מועתק. הכתיבות היחידות הן:
   - (א) אובייקטים שנשלפו אל `.git` (2.1);
   - (ב) התוצרים ב-`Qwe/`;
   - (ג) הבינארי של הבודק בתיקיית כלים מחוץ למאגר.
6. **אסור למחוק שום דבר:** לא קבצים, לא ענפים, לא היסטוריה. אין force-push.
7. **ניתוב:** `Qwe/` בענף `pop1` של `beautiti/Mor`. דחיפה רגילה בלבד. אם הדחיפה נדחית, ממזגים ולא דורסים.
8. **נעילה:**
   - `LOCK.sha256` מכיל את ה-SHA-256 של מפרט זה, של 150 התבניות, של המחולל, של המסווג, של קובץ הבדיקות, של קוד הסורק ושל הבינארי של הבודק.
   - הסורק מאמת את הנעילה בתחילת הריצה, ועוצר אם יש אי-התאמה.
9. **דטרמיניזם:** אותו קלט ואותה נעילה נותנים אותו `verdict_dag.json`, למעט שדות הזמן.
10. **אישור:** שום דבר לא רץ על המאגרים ושום דבר לא נדחף לפני אישורך, אחרי בדיקה שורה-שורה ובסורק.

## 10. מעקב: ההגדרה שלך → המימוש

| ההגדרה שלך | סעיפים |
|---|---|
| חיפוש הוכחות והפרכות חד-משמעיות על כל המאגר, כל קומיט, כל קובץ | 0, 2, 9.1 |
| סיווג מוכח / מופרך, ציון ובניית העץ | 5, 6, 8 |
| סריקה במקום, לקריאה בלבד, בלי שכפול, ייצוא או ייבוא | 2.3, 9.5 |
| AST: פירוק `.py` לצמתים (פונקציות, תנאים, קבועים, assert), חוקים שמומשו, סתירות ופערים בין גרסאות, ללא הרצה | 4.2 |
| Proof Certificates: קובצי גזירה דרך בודק דטרמיניסטי חיצוני, הזרמה, VERIFIED / FAILED | 4.3 |
| Provenance & Schema: מזהים, מפתחות והפניות ב-`.json` / `.md` / `.yaml`, קישור טענה למקור | 4.1 |
| Serialized: טעינה ישירה (mmap או חלקים), חיתוכים, אינווריאנטים, התאמה מלאה או דוגמה נגדית | 4.4 |
| Hashing: טביעת אצבע לכל קובץ וקומיט, כפילויות, קפואות, פלט מגרסת קוד ספציפית, שימוש ב-hash ש-git כבר שומר | 4.5 |
| DAG: שורש מגרף הייחוסים, ביניים (AST + commit + SHA-256), עלים (נתונים / בודק), חתימת hash | 5 |
| PROVEN / REFUTED / UNVERIFIED | 6.2–6.4 |
| התוצר היחיד: אינדקס פסק-דין קל-משקל של מצביעים (טענה + נתיב + שורה/מפתח, hash + חתימת AST, סטטוס או דוגמה נגדית) | 8 |
| 150 תבניות מ-27 הפריטים, לפי האובייקט המתמטי ולא לפי אותיות | 3, נספח א |
| ללא מגבלת זמן, עצירה מפורשת, Qwe ב-pop1, בדיקה שורה-שורה לפני הרצה | 9 |

---

## נספח א — 150 התבניות: איך כל אחת ממומשת בכל קידוד
- **סוג היחס** נגזר אוטומטית מהתבנית (`classify150.py`).
- **צמתי AST** ו**בדיקת הנתונים** נגזרים מסוג היחס, לפי 4.2 ו-4.4.
- **שלילה** היא צורת השלילה לזיהוי התנגשות (3.2).
- כל אחת מהתבניות מופעלת ב-E1 (טקסט) וב-E2 (ביטויי AST). E3 (תעודה) ו-E5 (hash) חלים על כולן דרך המסלול.

| id | item | fragment (verbatim) | relation type | AST nodes | data check | negation | alpha class |
|---|---|---|---|---|---|---|---|
| P001 | 1 | `(X, \mathbb{T}, \Phi)` | OBJECT | Tuple / constructor of same arity | — (NO_INVARIANT; decided only by CERT) | — | P001 |
| P002 | 1 | `\Phi : \mathbb{T} \times X \to X` | SIGNATURE | FunctionDef·Lambda: arity = domain factors | array dimensions = domain factors; values in the codomain | — | P002 |
| P003 | 1 | `\dot{x}(t) = f(x(t))` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P003 |
| P004 | 1 | `x(t) \in X, \quad t \in \mathbb{T}` | MEMBERSHIP | Compare(In·NotIn) / a <= x <= b | every value lies in the set or interval | ∉ | P004 |
| P005 | 1 | `\Sigma = (M, U, \mathcal{U}, f, \varphi)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P005 |
| P006 | 1 | `\dot{x}(t) = f(x(t), u(t))` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P006 |
| P007 | 1 | `(x(t), u) \in M \times \mathcal{U}` | MEMBERSHIP | Compare(In·NotIn) / a <= x <= b | every value lies in the set or interval | ∉ | P007 |
| P008 | 2 | `\dot{x}(t) = f(t, x(t))` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P008 |
| P009 | 2 | `(t, x(t)) \in \mathbb{R} \times X` | MEMBERSHIP | Compare(In·NotIn) / a <= x <= b | every value lies in the set or interval | ∉ | P009 |
| P010 | 2 | `\dot{x}(t) = f(t, x(t), u(t))` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P010 |
| P011 | 2 | `(t, x(t), u(t)) \in \mathbb{R} \times M \times U` | MEMBERSHIP | Compare(In·NotIn) / a <= x <= b | every value lies in the set or interval | ∉ | P011 |
| P012 | 2 | `\dot{x}(t) = f(\theta_t \omega, x(t), u(t))` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P012 |
| P013 | 2 | `(\omega, x, u) \in \Omega \times M \times \mathcal{U}` | MEMBERSHIP | Compare(In·NotIn) / a <= x <= b | every value lies in the set or interval | ∉ | P013 |
| P014 | 3 | `x \in X` | MEMBERSHIP | Compare(In·NotIn) / a <= x <= b | every value lies in the set or interval | ∉ | P014 |
| P015 | 3 | `x \in M` | MEMBERSHIP | Compare(In·NotIn) / a <= x <= b | every value lies in the set or interval | ∉ | P014 |
| P016 | 3 | `\dim M = d` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P016 |
| P017 | 3 | `\pi_X^{-1}(b) = \{b\} \times X \cong X` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P017 |
| P018 | 3 | `\pi_M^{-1}(\omega) = \{\omega\} \times M \cong M` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P017 |
| P019 | 4 | `x(t_0) = x_0 \in X` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P019 |
| P020 | 4 | `\phi(t_0, t_0, x_0) = x_0` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P020 |
| P021 | 4 | `(b(0), x(0)) = (b_0, x_0) \in B \times X` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P021 |
| P022 | 4 | `\varphi(0, b_0, x_0) = x_0` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P022 |
| P023 | 4 | `(u, \omega, x) \in \mathcal{U} \times \Omega \times M` | MEMBERSHIP | Compare(In·NotIn) / a <= x <= b | every value lies in the set or interval | ∉ | P013 |
| P024 | 4 | `\varphi(0, x, \omega, u) = x` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P024 |
| P025 | 5 | `\theta : \mathbb{T} \times B \to B` | SIGNATURE | FunctionDef·Lambda: arity = domain factors | array dimensions = domain factors; values in the codomain | — | P002 |
| P026 | 5 | `(t, b) \mapsto \theta_t(b) = \theta(t, b)` | ASSIGNMENT_RULE | FunctionDef·Lambda: args ↦ return | same arguments → same value at every row | — | P026 |
| P027 | 5 | `\mathbb{T} \in \{\mathbb{R}, \mathbb{R}_{\ge 0}, \mathbb{Z}, \mathbb{Z}_{\ge 0}\}` | MEMBERSHIP | Compare(In·NotIn) / a <= x <= b | every value lies in the set or interval | ∉ | P027 |
| P028 | 5 | `\theta_0 = \mathrm{id}_B \iff \theta(0, b) = b` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P028 |
| P029 | 5 | `\theta_{t+s}(b) = \theta_t(\theta_s(b))` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P029 |
| P030 | 6 | `\varphi : \mathbb{T} \times B \times X \to X` | SIGNATURE | FunctionDef·Lambda: arity = domain factors | array dimensions = domain factors; values in the codomain | — | P030 |
| P031 | 6 | `(t, b, x_0) \mapsto \varphi(t, b, x_0)` | ASSIGNMENT_RULE | FunctionDef·Lambda: args ↦ return | same arguments → same value at every row | — | P031 |
| P032 | 6 | `\frac{\partial}{\partial t}\varphi(t, b, x_0) = f\bigl(\theta_t(b), \varphi(t, b, x_0)\bigr)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P032 |
| P033 | 6 | `\varphi(0, b, x_0) = x_0` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P033 |
| P034 | 6 | `\varphi : \mathcal{D} \to M` | SIGNATURE | FunctionDef·Lambda: arity = domain factors | array dimensions = domain factors; values in the codomain | — | P034 |
| P035 | 6 | `(t, x, \omega, u) \mapsto \varphi(t, x, \omega, u)` | ASSIGNMENT_RULE | FunctionDef·Lambda: args ↦ return | same arguments → same value at every row | — | P035 |
| P036 | 6 | `\mathcal{D} \subset \mathbb{R} \times M \times \Omega \times \mathcal{U}` | INCLUSION | <= on sets / issubset / isin(...).all() | every element of the left set lies in the right set | ⊄ | P036 |
| P037 | 6 | `\frac{\partial}{\partial t}\varphi(t, x, \omega, u) = f\bigl(\theta_t \omega, \varphi(t, x, \omega, u), u(t)\bigr)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P037 |
| P038 | 6 | `\varphi(0, x, \omega, u) = x` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P024 |
| P039 | 7 | `u \equiv u_0 \in U` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≢ (≠) | P039 |
| P040 | 7 | `u \equiv 0 \in U` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≢ (≠) | P040 |
| P041 | 7 | `\dot{x}(t) = f(\theta_t \omega, x(t), 0)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P041 |
| P042 | 7 | `\Psi : \mathcal{D}_0 \subset \mathbb{R} \times \Omega \times M \to \Omega \times M` | SIGNATURE | FunctionDef·Lambda: arity = domain factors | array dimensions = domain factors; values in the codomain | — | P042 |
| P043 | 7 | `\Psi_t(\omega, x) = \bigl(\theta_t \omega, \varphi(t, x, \omega, 0)\bigr)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P043 |
| P044 | 8 | `\theta : \mathbb{R} \times \Omega \to \Omega` | SIGNATURE | FunctionDef·Lambda: arity = domain factors | array dimensions = domain factors; values in the codomain | — | P044 |
| P045 | 8 | `(t, \omega) \mapsto \theta_t \omega` | ASSIGNMENT_RULE | FunctionDef·Lambda: args ↦ return | same arguments → same value at every row | — | P045 |
| P046 | 8 | `(\theta_t \omega)(s, x) = \omega(t + s, x)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P046 |
| P047 | 9 | `\bigl(\Omega, \{\theta_t\}_{t \in \mathbb{R}}\bigr)` | OBJECT | Tuple / constructor of same arity | — (NO_INVARIANT; decided only by CERT) | — | P047 |
| P048 | 9 | `\theta \in C^0(\mathbb{R} \times \Omega, \Omega)` | MEMBERSHIP | Compare(In·NotIn) / a <= x <= b | every value lies in the set or interval | ∉ | P048 |
| P049 | 9 | `\theta_0 = \mathrm{id}_\Omega` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P049 |
| P050 | 9 | `\theta_{t+s} = \theta_t \circ \theta_s` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P050 |
| P051 | 10 | `\Theta : \mathbb{T} \times B \times X \to B \times X` | SIGNATURE | FunctionDef·Lambda: arity = domain factors | array dimensions = domain factors; values in the codomain | — | P051 |
| P052 | 10 | `\Theta_t(b, x) = \bigl(\theta_t(b), \varphi(t, b, x)\bigr)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P052 |
| P053 | 10 | `\pi_B \circ \Theta_t(b, x) = \theta_t(b)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P053 |
| P054 | 10 | `\pi_X \circ \Theta_t(b, x) = \varphi(t, b, x)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P054 |
| P055 | 10 | `\begin{cases} \dot{b}(t) = g(b(t)) \\ \dot{x}(t) = f(b(t), x(t)) \end{cases}` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P055 |
| P056 | 10 | `D_x g(b) \equiv 0` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≢ (≠) | P056 |
| P057 | 11 | `\Phi : \mathcal{D}_\Phi \to \mathcal{U} \times \Omega \times M` | SIGNATURE | FunctionDef·Lambda: arity = domain factors | array dimensions = domain factors; values in the codomain | — | P057 |
| P058 | 11 | `\Phi_t(u, \omega, x) = \bigl(\sigma_t u, \theta_t \omega, \varphi(t, x, \omega, u)\bigr)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P058 |
| P059 | 11 | `\mathcal{D}_\Phi = \bigl\{(t, u, \omega, x) \in \mathbb{R} \times \mathcal{U} \times \Omega \times M \;\big\vert{}\; t \in I(x, \omega, u)\bigr\}` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P059 |
| P060 | 11 | `\bigr\} \supset \{0\} \times \mathcal{U} \times \Omega \times M` | INCLUSION | <= on sets / issubset / isin(...).all() | every element of the left set lies in the right set | ⊅ | P060 |
| P061 | 12 | `\frac{\partial}{\partial t}\varphi(t, b, x_0) = f\bigl(\theta_t(b), \varphi(t, b, x_0)\bigr)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P032 |
| P062 | 12 | `\phi(t + t_0, t_0, x_0) = \varphi\bigl(t, \theta_{t_0}(b_0), x_0\bigr)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P062 |
| P063 | 13 | `\varphi(0, b, x) = x` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P063 |
| P064 | 13 | `\varphi(t + s, b, x) = \varphi\bigl(t, \theta_s(b), \varphi(s, b, x)\bigr)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P064 |
| P065 | 13 | `\varphi(0, x, \omega, u) = x` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P024 |
| P066 | 13 | `\varphi(t + s, x, \omega, u) = \varphi\bigl(t, \varphi(s, x, \omega, u), \theta_s \omega, \sigma_s u\bigr)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P066 |
| P067 | 13 | `\phi(t_0, t_0, x) = x` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P067 |
| P068 | 13 | `\phi(t_2, t_0, x) = \phi\bigl(t_2, t_1, \phi(t_1, t_0, x)\bigr)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P068 |
| P069 | 13 | `t_0 \le t_1 \le t_2` | INEQUALITY | Compare(Lt·LtE·Gt·GtE), chained | relation holds at every point | > | P069 |
| P070 | 13 | `s, t + s \in I(x, \omega, u)` | MEMBERSHIP | Compare(In·NotIn) / a <= x <= b | every value lies in the set or interval | ∉ | P070 |
| P071 | 14 | `\sigma : \mathbb{R} \times \mathcal{U} \to \mathcal{U}` | SIGNATURE | FunctionDef·Lambda: arity = domain factors | array dimensions = domain factors; values in the codomain | — | P044 |
| P072 | 14 | `(t, u) \mapsto \sigma_t u` | ASSIGNMENT_RULE | FunctionDef·Lambda: args ↦ return | same arguments → same value at every row | — | P045 |
| P073 | 14 | `(\sigma_t u)(s) = u(t + s)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P073 |
| P074 | 14 | `\sigma_0 = \mathrm{id}_{\mathcal{U}}` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P049 |
| P075 | 14 | `\sigma_{t+s} = \sigma_t \circ \sigma_s` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P050 |
| P076 | 15 | `\theta : \mathbb{R} \times \Omega \to \Omega` | SIGNATURE | FunctionDef·Lambda: arity = domain factors | array dimensions = domain factors; values in the codomain | — | P044 |
| P077 | 15 | `(t, \omega) \mapsto \theta_t \omega` | ASSIGNMENT_RULE | FunctionDef·Lambda: args ↦ return | same arguments → same value at every row | — | P045 |
| P078 | 15 | `(\theta_t \omega)(s, x) = \omega(t + s, x)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P046 |
| P079 | 15 | `\theta_0 = \mathrm{id}_{\Omega}` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P049 |
| P080 | 15 | `\theta_{t+s} = \theta_t \circ \theta_s` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P050 |
| P081 | 16 | `\Theta^{\mathrm{joint}} : \mathbb{R} \times (\mathcal{U} \times \Omega) \to \mathcal{U} \times \Omega` | SIGNATURE | FunctionDef·Lambda: arity = domain factors | array dimensions = domain factors; values in the codomain | — | P081 |
| P082 | 16 | `\Theta^{\mathrm{joint}}_t(u, \omega) = (\sigma_t u, \theta_t \omega)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P082 |
| P083 | 16 | `\Theta^{\mathrm{joint}}_0 = \mathrm{id}_{\mathcal{U} \times \Omega}` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P083 |
| P084 | 16 | `\Theta^{\mathrm{joint}}_{t+s} = \Theta^{\mathrm{joint}}_t \circ \Theta^{\mathrm{joint}}_s` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P050 |
| P085 | 17 | `\mathcal{X}_{\mathrm{ext}} = B \times X` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P085 |
| P086 | 17 | `\mathcal{E} = \mathcal{U} \times \Omega \times M` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P086 |
| P087 | 17 | `\widetilde{X} = \mathbb{R} \times X` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P087 |
| P088 | 17 | `\widetilde{\Phi}_t(t_0, x_0) = \bigl(t_0 + t, \phi(t_0 + t, t_0, x_0)\bigr)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P088 |
| P089 | 18 | `\Phi_t\bigl((u, \omega), x\bigr) = \bigl((\sigma_t u, \theta_t \omega), \varphi(t, x, \omega, u)\bigr)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P089 |
| P090 | 18 | `B_1 = \mathcal{U} \times \Omega` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P090 |
| P091 | 18 | `X_1 = M` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P091 |
| P092 | 18 | `\theta^{(1)}_t(u, \omega) = (\sigma_t u, \theta_t \omega)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P092 |
| P093 | 18 | `\varphi^{(1)}\bigl(t, (u, \omega), x\bigr) = \varphi(t, x, \omega, u)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P093 |
| P094 | 18 | `\Phi_t\bigl(\omega, (u, x)\bigr) = \Bigl(\theta_t \omega, \bigl(\sigma_t u, \varphi(t, x, \omega, u)\bigr)\Bigr)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P094 |
| P095 | 18 | `B_2 = \Omega` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P095 |
| P096 | 18 | `X_2 = \mathcal{U} \times M` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P096 |
| P097 | 18 | `\theta^{(2)}_t(\omega) = \theta_t \omega` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P097 |
| P098 | 18 | `\varphi^{(2)}\bigl(t, \omega, (u, x)\bigr) = \bigl(\sigma_t u, \varphi(t, x, \omega, u)\bigr)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P098 |
| P099 | 18 | `\Phi_t\bigl(u, (\omega, x)\bigr) = \Bigl(\sigma_t u, \bigl(\theta_t \omega, \varphi(t, x, \omega, u)\bigr)\Bigr)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P099 |
| P100 | 18 | `B_3 = \mathcal{U}` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P100 |
| P101 | 18 | `X_3 = \Omega \times M` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P101 |
| P102 | 18 | `\theta^{(3)}_t(u) = \sigma_t u` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P102 |
| P103 | 18 | `\varphi^{(3)}\bigl(t, u, (\omega, x)\bigr) = \bigl(\theta_t \omega, \varphi(t, x, \omega, u)\bigr)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P103 |
| P104 | 19 | `\mathcal{U} = L^\infty(\mathbb{R}, U)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P104 |
| P105 | 19 | `= \bigl\{ u \in L^\infty(\mathbb{R}, \mathbb{R}^m) \;\big\vert{}\; \mu_L\bigl(\{t \in \mathbb{R} \mid u(t) \notin U\}\bigr) = 0 \bigr\}` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P105 |
| P106 | 19 | `U \subset \mathbb{R}^m` | INCLUSION | <= on sets / issubset / isin(...).all() | every element of the left set lies in the right set | ⊄ | P106 |
| P107 | 19 | `U = \overline{U}` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P107 |
| P108 | 19 | `\sup_{v \in U} \Vert{}v\Vert{} < \infty` | INEQUALITY | Compare(Lt·LtE·Gt·GtE), chained | relation holds at every point | ≥ | P108 |
| P109 | 19 | `\lambda v_1 + (1 - \lambda) v_2 \in U` | MEMBERSHIP | Compare(In·NotIn) / a <= x <= b | every value lies in the set or interval | ∉ | P109 |
| P110 | 19 | `\lambda \in [0, 1]` | MEMBERSHIP | Compare(In·NotIn) / a <= x <= b | every value lies in the set or interval | ∉ | P110 |
| P111 | 19 | `\langle u, \psi \rangle = \int_{\mathbb{R}} \langle u(t), \psi(t) \rangle_{\mathbb{R}^m} \, dt` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P111 |
| P112 | 19 | `\psi \in L^1(\mathbb{R}, \mathbb{R}^m)` | MEMBERSHIP | Compare(In·NotIn) / a <= x <= b | every value lies in the set or interval | ∉ | P112 |
| P113 | 20 | `\phi : \mathbb{T}_{\ge}^2 \times X \to X` | SIGNATURE | FunctionDef·Lambda: arity = domain factors | array dimensions = domain factors; values in the codomain | — | P113 |
| P114 | 20 | `\mathbb{T}_{\ge}^2 = \{(t, t_0) \in \mathbb{T}^2 \mid t \ge t_0\}` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P114 |
| P115 | 20 | `\phi(t_0, t_0, x) = x` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P067 |
| P116 | 20 | `\phi(t_2, t_0, x) = \phi\bigl(t_2, t_1, \phi(t_1, t_0, x)\bigr)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P068 |
| P117 | 20 | `t_0 \le t_1 \le t_2` | INEQUALITY | Compare(Lt·LtE·Gt·GtE), chained | relation holds at every point | > | P069 |
| P118 | 21 | `\mathcal{H}(f) = \overline{\{f_\tau \mid \tau \in \mathbb{R}\}}` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P118 |
| P119 | 21 | `\subset C(\mathbb{R} \times X, \mathbb{R}^d)` | INCLUSION | <= on sets / issubset / isin(...).all() | every element of the left set lies in the right set | ⊄ | P119 |
| P120 | 21 | `f_\tau(t, x) = f(t + \tau, x)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P120 |
| P121 | 22 | `I(x, \omega, u) = \bigl(t^-(x, \omega, u), \, t^+(x, \omega, u)\bigr)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P121 |
| P122 | 22 | `-\infty \le t^-(x, \omega, u) < 0 < t^+(x, \omega, u) \le +\infty` | INEQUALITY | Compare(Lt·LtE·Gt·GtE), chained | relation holds at every point | > | P122 |
| P123 | 22 | `\mathcal{D} = \bigl\{(t, x, \omega, u) \in \mathbb{R} \times M \times \Omega \times \mathcal{U} \;\big\vert{}\; t \in I(x, \omega, u)\bigr\}` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P123 |
| P124 | 23 | `(u_1 \diamond_\tau u_2)(t) = \begin{cases} u_1(t), & t < \tau \\ u_2(t - \tau), & t \ge \tau \end{cases}` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P124 |
| P125 | 23 | `u_1, u_2 \in \mathcal{U}, \; \tau \in \mathbb{R}` | MEMBERSHIP | Compare(In·NotIn) / a <= x <= b | every value lies in the set or interval | ∉ | P125 |
| P126 | 24 | `\mathcal{O}^+(x, \omega) = \bigl\{\varphi(t, x, \omega, u) \;\big\vert{}\; t \ge 0, \; u \in \mathcal{U}, \; t \in I(x, \omega, u)\bigr\}` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P126 |
| P127 | 24 | `\mathcal{O}^-(x, \omega) = \bigl\{y \in M \;\big\vert{}\; \exists t \ge 0, \; \exists u \in \mathcal{U} : \varphi(t, y, \omega, u) = x\bigr\}` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P127 |
| P128 | 24 | `\mathcal{O}^+_{\mathcal{E}}(u, \omega, x) = \bigl\{\Phi_t(v, \omega, x) \;\big\vert{}\; t \ge 0, \; v \in \mathcal{U}, \; v\vert{}_{[0,t]} = u\vert{}_{[0,t]}\bigr\}` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P128 |
| P129 | 24 | `v\vert{}_{[0,t]} = u\vert{}_{[0,t]}` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P129 |
| P130 | 25 | `D \subset \mathcal{E} :` | INCLUSION | <= on sets / issubset / isin(...).all() | every element of the left set lies in the right set | ⊄ | P130 |
| P131 | 25 | `D \subset \overline{\mathcal{O}^+_{\mathcal{E}}(u, \omega, x)}` | INCLUSION | <= on sets / issubset / isin(...).all() | every element of the left set lies in the right set | ⊄ | P131 |
| P132 | 25 | `E \subset \mathcal{E} :` | INCLUSION | <= on sets / issubset / isin(...).all() | every element of the left set lies in the right set | ⊄ | P130 |
| P133 | 25 | `\forall \varepsilon > 0, \; \forall T > 0 \;\; \exists k \in \mathbb{N}` | INEQUALITY | Compare(Lt·LtE·Gt·GtE), chained | relation holds at every point | ≤ | P133 |
| P134 | 25 | `\{(u_i, \omega_i, x_i)\}_{i=0}^k \subset \mathcal{E}` | INCLUSION | <= on sets / issubset / isin(...).all() | every element of the left set lies in the right set | ⊄ | P134 |
| P135 | 25 | `\{t_i\}_{i=0}^{k-1} \subset [T, \infty)` | INCLUSION | <= on sets / issubset / isin(...).all() | every element of the left set lies in the right set | ⊄ | P135 |
| P136 | 25 | `(u_0, \omega_0, x_0) = (u, \omega, x)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P136 |
| P137 | 25 | `(u_k, \omega_k, x_k) = (v, \eta, y)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P137 |
| P138 | 25 | `d_{\mathcal{E}}\bigl(\Phi_{t_i}(u_i, \omega_i, x_i), (u_{i+1}, \omega_{i+1}, x_{i+1})\bigr) < \varepsilon` | INEQUALITY | Compare(Lt·LtE·Gt·GtE), chained | relation holds at every point | ≥ | P138 |
| P139 | 25 | `\forall i \in \{0, \dots, k-1\}` | MEMBERSHIP | Compare(In·NotIn) / a <= x <= b | every value lies in the set or interval | ∉ | P139 |
| P140 | 26 | `\mathcal{A} = \{A(b)\}_{b \in B}` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P140 |
| P141 | 26 | `A(b) \subset X` | INCLUSION | <= on sets / issubset / isin(...).all() | every element of the left set lies in the right set | ⊄ | P141 |
| P142 | 26 | `A(b) \ne \emptyset` | NONEQUALITY | Compare(NotEq) / len·size > 0 | sides differ at every point / set non-empty | = | P142 |
| P143 | 26 | `A(b) = \overline{A(b)}` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P143 |
| P144 | 26 | `\varphi\bigl(t, b, A(b)\bigr) = A\bigl(\theta_t(b)\bigr)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P144 |
| P145 | 26 | `\lim_{t \to \infty} \mathrm{dist}_X\Bigl(\varphi\bigl(t, \theta_{-t}(b), D(\theta_{-t}(b))\bigr), \, A(b)\Bigr) = 0` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P145 |
| P146 | 26 | `\lim_{t \to \infty} \mathrm{dist}_X\Bigl(\varphi\bigl(t, b, D(b)\bigr), \, A\bigl(\theta_t(b)\bigr)\Bigr) = 0` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P146 |
| P147 | 27 | `D_x \varphi(t, x, \omega, u) : T_x M \to T_{\varphi(t, x, \omega, u)} M` | SIGNATURE | FunctionDef·Lambda: arity = domain factors | array dimensions = domain factors; values in the codomain | — | P147 |
| P148 | 27 | `\dot{v}(t) = D_x f\bigl(\theta_t \omega, \varphi(t, x, \omega, u), u(t)\bigr) v(t)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P148 |
| P149 | 27 | `v(0) = v_0 \in T_x M` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P149 |
| P150 | 27 | `D_x \varphi(t + s, x, \omega, u) = D_x \varphi\bigl(t, \varphi(s, x, \omega, u), \theta_s \omega, \sigma_s u\bigr) \circ D_x \varphi(s, x, \omega, u)` | EQUATION | Compare(Eq) / allclose·isclose·array_equal / Assign | both sides equal at every point (tolerance only as declared in the rule) | ≠ | P150 |

## Appendix B — Draft files

| file | role |
|---|---|
| `SOURCE_27.txt` | the 27 items, byte for byte as pasted |
| `patterns_150_def.py` | the 150 definitions: verbatim fragment + structure template |
| `gen150.py` | template → PCRE2 compiler; writes `PATTERNS_150.tsv` |
| `PATTERNS_150.tsv` | the 150 patterns |
| `classify150.py` | derives the relation type of each pattern |
| `validate150.py` | pattern tests T0–T5, fail-loud |
| `CROSS_MATRIX.tsv` | overlaps between patterns |
| `spec_body.md` + `build_spec.py` | source and assembler of this document |
| `LOCK.sha256` | SHA-256 of all of the above |
