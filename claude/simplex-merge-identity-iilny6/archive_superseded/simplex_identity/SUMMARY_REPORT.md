# דו"ח סיכום: מה רץ בפועל, מה לא רץ מעולם, ולאילו פלטים אין קוד

**היקף:** התיקייה `simplex_identity/`, ובנוסף `.github/workflows/simplex_identity_reproduce.yml`, בענף `claude/simplex-merge-identity-iilny6`. כל הנתונים שלמטה נבדקו מול הקבצים עצמם: commit אחרון לכל קובץ, ובדיקת sha256.

---

## 1. סקריפטים שרצו בפועל עד הסוף, ותקפים

| סקריפט | גרסה (commit) | הרצה במחשב המארח | הרצה בקונטיינר הנקי (8e408aa) | פלט |
|---|---|---|---|---|
| `tests/test_analogues.py` | bce8f52 | `make all` (2422149): עבר | עבר | ‏– (הדפסה בלבד) |
| `verify_36D7.py` | bce8f52 | `make all` (2422149): קוד יציאה 0, ‏23 PASS | 23 PASS, ‏0 FAIL | `verify_36D7_output.txt` |
| `hull_convS.py` | bce8f52 | `make all` (2422149): קוד יציאה 0, ‏19 PASS | 19 PASS, ‏0 FAIL | `hull_convS_output.txt`, ‏`certificates/convS_certificate.json`, ‏`.sha256` |
| `verify_certificate.py` | bce8f52 | `make all` (2422149): קוד יציאה 0, ‏23 PASS | 23 PASS, ‏0 FAIL | `verify_certificate_output.txt` |
| `independent_check.py` | 16a7e78 | `make all` (2422149): קוד יציאה 0, ‏11 PASS | 11 PASS, ‏0 FAIL | `independent_check_output.txt` |
| `time_layer_v2/time_layer_v2.py` | ccb6433 | הרצה (202ea09), קוד יציאה 0, ‏178 שניות. **הרצה חיה בחזית**, 14:35:46–14:38:42, קוד יציאה 0. | קוד יציאה 0, ‏180 שניות | `time_layer_v2/report.txt`, ‏`states.csv`, ‏`transitions.csv` |
| `compare_reproduction.py` | 8e408aa | רץ: השוואה בין המחשב המארח לקונטיינר | ‏– | `REPRODUCTION_REPORT.md` (חלקית) |
| `Makefile` | bce8f52 | `make all`: קוד יציאה 0 (2422149) | קוד יציאה 0 | `SHA256SUMS` (יעד `record`) |
| `Dockerfile` | 8e408aa | נבנה, והגרסאות בתוכו אומתו | הריץ את כל הצינור, קוד יציאה 0 | `reproduction_container_outputs/` |

**תוצאת השחזור:** כל הפלטים זהים בין המחשב המארח לקונטיינר. ההבדל היחיד הוא שורה 1 ב־`verify_36D7_output.txt` וב־`hull_convS_output.txt`, שבה רשומה גרסת Python (‏3.13.18 מול 3.12.3).

**`SHA256SUMS`** (יעד `record`): כל טביעות האצבע בו תקפות כרגע.
**`time_layer_v2/SHA256SUMS`**: כל טביעות האצבע בו תקפות כרגע.

---

## 2. סקריפטים שרצו אבל נפסלו (בתיקייה `rejected/`)

| סקריפט | הרצות | מצב |
|---|---|---|
| `rejected/time_layer_S11.py` (הגרסה של 76b9a9b) | רץ עד הסוף, קוד יציאה 0 (6c25567). הפלט ב־`rejected/time_layer_S11_output.txt` שייך לגרסה הזו. | **נפסל.** כלים סטטיסטיים שלא התבקשו, וההכרעה נשענה על Σ_N. |
| גרסאות קודמות של אותו קובץ (9e59b01, 0599d7d, 3338a79) | חלקן רצו עד הסוף (3338a79, שהפלט שלו ב־4f6c728). חלקן נעצרו. | **נפסלו.** קיימות רק בהיסטוריה של גיט. |
| `rejected/stats_core.py`, `rejected/test_stats_core.py` | הבדיקות עברו (7 עברו) | **נפסל**, יחד עם הכלים שהוא שירת |

---

## 3. סקריפטים וקבצים שמעולם לא רצו

| קובץ | הסבר |
|---|---|
| `.github/workflows/simplex_identity_reproduce.yml` | **מעולם לא רץ.** הוא דורש הפעלה ידנית בלשונית Actions ב־GitHub. |
| הפקודות ב־`REPRODUCE.md` | הורצו על ידי (`make all`), אבל **לא על ידי גורם חיצוני** |
| V11–V17 בענף `claude/festive-brown-05zgwx` | הורצו בסשן קודם. **בסשן הזה לא הורצו מחדש**, והם לא חלק מהחבילה הזו. |

---

## 4. פלטים שאין להם קוד בריפו (נוצרו בפקודות שורה ולא בסקריפט שמור)

| פלט | איך נוצר | מצב |
|---|---|---|
| `time_layer_v2/SHA256SUMS` | פקודת `sha256sum` בשורה | תקף |
| `REPRODUCTION_REPORT.md` | פקודות שורה, ועוד `compare_reproduction.py` | תקף |
| `ENVIRONMENT.lock` | פקודות שורה (`python3`, ‏`pip show`, ‏`dpkg-query`) | תקף לגרסאות שבהן נעשה שימוש |
| `RUN_RECORD.txt` | פקודות שורה | **מיושן:** 7 מתוך 9 טביעות האצבע בו כבר לא תואמות, כי הקבצים נוצרו מחדש אחרי שנכתב |
| `rejected/time_layer_S11.SHA256SUMS` | פקודת `sha256sum` בשורה | **מיושן:** שייך לגרסה 3338a79, והנתיבים בו שבורים מאז שהקובץ הועבר |
| `reproduction_container_outputs/container.log` | `run_repro.sh` מתיקיית העבודה הזמנית | הקוד הועתק עכשיו ל־`session_scripts/` |

---

## 5. טענות במסמך `IDENTITY_36D7_FORMAL.md` שהקוד שלהן לא היה בריפו, או שההפניה שלהן מיושנת

| מקום במסמך | בעיה |
|---|---|
| סעיף 7, טבלת המטריקות: ההפניה "[E6]" (‏1,211 רשומות עם אפס) | **מיושן.** E6 כבר לא קיים בפלט, כי הרשומות מדווחות עכשיו לפי משטר: E3-pre ‏331 ועוד E3-S11 ‏880, ובסך הכול 1,211. |
| סעיף 7, אורכי הצלעות בקואורדינטות y (‏36·√k) | חושב ב־`metric_checks.py`, שרץ בתיקיית העבודה הזמנית. הקוד הועתק עכשיו ל־`session_scripts/`. |
| סעיף 8, ההפניה ל־2,505 רשומות כקבוצה אחת | **מיושן.** האיחוד נפסל, וההפרדה לפי משטרים מיושמת ב־E2–E4. |

---

## 6. סקריפטים שרצו רק בתיקיית העבודה הזמנית (הועתקו עכשיו ל־`session_scripts/`)

`verify_identity.py`, ‏`verify_data.py`, ‏`metric_checks.py`, ‏`sym.py`, ‏`run_final.sh`, ‏`run_v2.sh`, ‏`run_repro.sh`. התוצאות שלהם הופיעו רק בשיחה, וכולן חושבו מחדש בסקריפטים הרשמיים. יוצאי הדופן הם אורכי הצלעות ש־`metric_checks.py` חישב: אף סקריפט רשמי לא חישב אותם מחדש. את חסם ה־Lipschitz על הרשומות, לעומת זאת, `verify_36D7.py` חישב מחדש (E4). הפירוט ב־`session_scripts/README.md`.
