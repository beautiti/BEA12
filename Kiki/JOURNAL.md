# יומן Kiki — ענף Kim

כל רשומה: זמן (UTC), פעולה, פקודה/קובץ, תוצאה מדודה. אין רשומה בלי תוצאה שנמדדה בפועל.

## R000 — פתיחה (2026-12-11)
- ענף `Kim` נפתח מ-`origin/Kim2` (קצה `026b65c`, שהוא ה-commit שבסעיף 7 של ההנחיה). `Kim` לא היה קיים ב-remote; קיימים `Kim2`, `Kim3`.
- תיקיית עבודה: `Kiki/` (`Kiki/code` סקריפטים, `Kiki/out` פלטים).
- מאגרים: `/home/user/Mor` (origin beautiti/Mor, 27 ענפים), `/home/user/mor99` (origin beautiti/mor99, 7 ענפים). שניהם נמשכו במלואם (`git fetch +refs/heads/*`).
- ב-Kim: 7,509 קבצים במעקב.

## R001 — כלים (נמדד, לא מניח)
| כלי | מצב בסביבה זו |
|---|---|
| pysat 1.9.dev27 | **קיים**; cadical153, glucose4, minisat22, lingeling, maplechrono — כולם פותרים `[1]` |
| sympy 1.14.0 | **קיים** |
| numpy, pandas | קיימים |
| networkx, pulp, scipy, ortools, pycosat | **חסרים** |
| בינארים minisat, cadical, kissat, cryptominisat5, picosat, z3, glucose, dot (graphviz) | **כולם חסרים** |

סטייה מההנחיה: ההנחיה מציינת pysat ו-sympy חסרים — בסביבה הזו הם קיימים. פותרי SAT זמינים רק דרך pysat, לא כבינארים.
