# חבילת בדיקה עיוורת

## מבנה
- `agent_workspace/`: סביבת העבודה של הסוכן העיוור, מועתקת כמות שהיא.
  - `data/`: שני הקלטים היחידים שהיו בסביבה: `jspreadsheet.xlsx` (הקובץ הגולמי) ו־`segments.csv` (החלוקה ל־11 מקטעים).
  - `tests/`: סקריפט אחד לכל מבחן, T01–T19.
  - `gen/`: קובצי המקור שמהם נבנו הסקריפטים (`common.py` ואחריו קובץ המבחן).
  - `run_all.sh`: פקודה אחת לכל מבחן.
  - `outputs/`: פלטי המכונה, T01–T19.
  - `MANIFEST.sha256`: טביעות sha256 של `data`, ‏`tests`, ‏`run_all.sh` ו־`outputs`.
- `test_specification/`: רשימת המבחנים (`TEST_SPEC.md`) וההוראה שקיבל הסוכן (`AGENT_PROMPT.txt`). אין בהן ערכים צפויים.
- `submitted_findings/SUBMITTED_FINDINGS.txt`: הממצאים שהוגשו, מועתקים כלשונם. הקובץ נוסף אחרי שהסוכן סיים, ולא היה בסביבה שלו.

## בדיקת שלמות
cd agent_workspace && sha256sum -c MANIFEST.sha256

## הרצה חוזרת
cd agent_workspace && bash run_all.sh
