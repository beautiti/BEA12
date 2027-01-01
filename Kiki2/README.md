# Kiki2: סקריפטים ופלטים של "מצבי מכונה"

## סריקה ראשית (Claude)
| קובץ | מה בו |
|---|---|
| `MACHINE_STATES_LIST.md` | רשימת הסקריפטים והפלטים של מצבי מכונה. לכל פריט לינק לחיץ, ולצדו סימון חתימה ✍️ |
| `EXCLUSIONS.md` | מסמך החרגות: ענפים, שאילתות וביטויים, מה לא נקרא ולמה, פערים וסטיות |
| `JOURNAL.md` | יומן העבודה |
| `code/ms_scan.py` | הסריקה: כל ה-refs, כל ההיסטוריה, כל הארכיונים, ביטויים עם `re.I` |
| `code/ms_classify.py` | סיווג לקטגוריות, והחרגה של סיכומים, דוחות וסורקים |
| `code/ms_exclusions.py` | בונה את `EXCLUSIONS.md` ובודק שמות קבצים שהסקריפטים מזכירים ולא נמצאו |
| `out/ms_candidates.tsv` | כל מועמד, עם כל המאפיינים שלו |
| `out/ms_classified.tsv` | כל מועמד, עם ההחלטה, הקטגוריה והנימוק |
| `out/refs.tsv` | כל הענפים שנסרקו |
| `out/manifests.tsv` | קבצי ה-hash התיעודי |

**הרצה חוזרת:**
```
python3 -I code/ms_scan.py
python3 -I code/ms_classify.py
python3 -I code/ms_exclusions.py
```

## סוכן עוקב
המסמכים של הסוכן נמצאים ב-`agent/`:
- `AGENT_COMPLEMENT_LIST.md`
- `AGENT_EXCLUSIONS.md`
