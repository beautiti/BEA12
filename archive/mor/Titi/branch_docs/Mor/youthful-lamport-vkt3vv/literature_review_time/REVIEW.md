# סקירת ספרות: הזמן במערכות דינמיות על נקודות שריג בסימפלקס

**שאלת הסקירה.** האם קיים בספרות המדעית קריטריון מוסכם שקובע מהו איבר הזמן במערכת בדידה וקומבינטורית שמצביה הם נקודות שריג בסימפלקס? ואם אין קריטריון כזה, מה הספרות כן אומרת על הזמן במערכות כאלה?

**מה יש כאן:** רק מה שנמצא בפועל, עם מקור לכל טענה. אין כאן הכרעה, השערה או המלצה, ואין החלה על נתוני המאגר.

---

## 1. פרוטוקול החיפוש

| פריט | פירוט |
|---|---|
| כלי | מנוע חיפוש אינטרנטי, בגרסה רגילה ובגרסה מורחבת. ארכיון ‏arXiv ואתרי הוצאות לאור הופיעו בתוצאות |
| תאריך | ‏2026-11-20 |
| מספר שאילתות | ‏16 |
| תחומים שכוסו | מערכות דינמיות בזמן בדיד; שרשראות מרקוב על הסימפלקס הבדיד (גנטיקה של אוכלוסיות); הילוכים על נקודות שריג בפוליטופים (בסיסי מרקוב); דינמיקה קומבינטורית על קומפלקסים סימפליציאליים (Forman, ‏Conley); דינמיקת רפליקטור באוכלוסייה סופית; שרשראות על הרכבים ועל תת־קבוצות בגודל k; קומבינטוריקה אלגברית דינמית; מערכות לא אוטונומיות; דינמיקה סימבולית ואוטומטים תאיים; סדרות עתיות של הרכבים; זמן אירועים מול זמן לוח; חשבון על סקאלות זמן; חיפוש ישיר אחר "קריטריון מוסכם להגדרת זמן" |
| הכללה | מקור שמגדיר או מתאר את הזמן במערכת שמרחב המצבים שלה בדיד, קומבינטורי או סימפלקס (רציף או בדיד) |

**השאילתות**, כלשונן (באנגלית):
1. time in discrete dynamical systems on lattice points of a simplex combinatorial definition
2. definition discrete-time dynamical system time index iteration textbook Katok Hasselblatt
3. Markov chain state space lattice points of simplex discrete simplex Wright-Fisher Moran process time step definition
4. Diaconis Sturmfels Markov bases random walk lattice points polytope contingency tables
5. combinatorial dynamical systems simplicial complex Forman combinatorial vector field multivector field Mrozek time discrete
6. discrete replicator dynamics finite population integer simplex grid best response dynamics lattice points
7. dynamics on integer compositions or k-subsets Markov chain sequence of subsets time series of sets
8. event time versus calendar time irregularly sampled time series choice of time index criteria
9. Bernoulli-Laplace diffusion random walk on k-subsets Johnson graph Diaconis Shahshahani time to stationarity
10. dynamical algebraic combinatorics rowmotion promotion lattice points polytope orbit iteration time
11. nonautonomous discrete dynamical system time-varying state space switched system definition Kloeden Rasmussen
12. consensus criteria for defining time in discrete combinatorial systems scientific community standard
13. cellular automata time discrete step definition symbolic dynamics shift map time index Lind Marcus
14. time series of compositions on the simplex compositional time series Aitchison discrete time index
15. time scales calculus Hilger Bohner Peterson arbitrary closed subset of reals graininess function dynamic equations
16. (שאילתה 1 נשלחה פעם נוספת בגרסה המורחבת)

**מגבלות החיפוש:**
- **רמת הקריאה:** החיפוש מחזיר תקצירים וקטעים, לא טקסט מלא. הטענות כאן מבוססות על הקטעים שהוחזרו. מקורות מאחורי חומת תשלום (Cambridge, ‏Springer, ‏AMS) לא נקראו במלואם.
- **מנוע אחד:** לא נבדקו מאגרים ייעודיים כמו MathSciNet, ‏zbMATH ו־Scopus. לכן הסקירה אינה ממצה את כל הספרות.

---

## 2. הממצאים לפי תחום

### 2.1 מערכות דינמיות בזמן בדיד: ההגדרה הכללית
- **שלושה מרכיבים:** מערכת דינמית מוגדרת על ידי מרחב מצבים, זמן וחוק התפתחות.
- **סוגי זמן:** הזמן יכול להיות בדיד או רציף. בתהליך הפיך בזמן בדיד הוא רץ על כל השלמים, ובתהליך שאינו הפיך על השלמים האי־שליליים.
- **הנחה על החוק:** באותו מקור מניחים שחוק ההתפתחות קבוע ולא תלוי בזמן. ([Katok–Hasselblatt, *Introduction to the Modern Theory of Dynamical Systems*, פרק המבוא](https://www.cambridge.org/core/books/introduction-to-the-modern-theory-of-dynamical-systems/introduction/B1E86AEBAEAD07CF09DAB6443539A310))
- **הניסוח הבדיד:** x_{t+1} = Φ(x_t), עם t ∈ ℤ. ([הרצאות, Bristol](https://people.maths.bris.ac.uk/~macpd/ads/snotes.pdf))

### 2.2 שרשראות מרקוב שמרחב המצבים שלהן הוא הסימפלקס הבדיד
- **Wright–Fisher:** שרשרת בזמן בדיד, שבה צעד זמן אחד הוא דור אחד. במקרה הרב־אללי המצב הוא וקטור ספירות על הסימפלקס. ([arXiv 1705.03781](https://arxiv.org/pdf/1705.03781))
- **Moran:** מוגדר כגרסה בזמן רציף של Wright–Fisher. ([עבודת גמר, Leiden](https://math.leidenuniv.nl/scripties/CarsouwBach.pdf); [הרצאות, Leiden](https://prob.math.leidenuniv.nl/lecturenotes/BioStoch.pdf))
- **מרחב המצבים של Moran:** מתואר כ"הסימפלקס הבדיד", ומספר המצבים הוא מקדם בינומי. ([arXiv 2010.08809](https://arxiv.org/html/2010.08809); [arXiv 2107.10794](https://arxiv.org/pdf/2107.10794))
- **Moran בזמן בדיד:** נבנה כמודל נפרד, עם מטריצת מעבר ופרמטר ערבוב. ([arXiv 2010.08809](https://arxiv.org/html/2010.08809))
- **מה רואים כאן:** באותה מערכת על אותו מרחב מצבים, הזמן מוגדר בספרות **גם כבדיד וגם כרציף**. הוא נקבע בבניית המודל, ולא נגזר מהמרחב.

### 2.3 הילוכים על נקודות שריג של פוליטופים (בסיסי מרקוב)
- **המבנה:** המהלכים מגדירים גרף שקודקודיו הם נקודות השריג של הפוליטופ. הזמן הוא מספר הצעדים של ההילוך. ([Windisch, arXiv 1505.03018](https://ar5iv.arxiv.org/html/1505.03018); [Markov bases: a 25 year update, arXiv 2306.06270](https://arxiv.org/pdf/2306.06270.pdf))
- **התוצאות הנחקרות:** זמני ערבוב, כלומר מספר הצעדים שנדרש כדי להתקרב להתפלגות הגבולית. ([arXiv 1505.03018](https://ar5iv.arxiv.org/html/1505.03018))

### 2.4 דינמיקה קומבינטורית על קומפלקסים סימפליציאליים
- **Forman:** שדות וקטוריים קומבינטוריים על קומפלקסים סימפליציאליים מוצגים כמקבילה בדידה של זרימות. ([Mrozek ועמיתיו, arXiv 1506.00018](https://arxiv.org/pdf/1506.00018))
- **Mrozek ו־Wanner:** לכל שדה כזה קיימת מערכת בזמן רציף על הפוליטופ, עם אותם פירוקי מורס. ([Mrozek–Wanner](https://ww2.ii.uj.edu.pl/~mrozek/papers/flowfill.pdf))
- **מרחבים סופיים:** העתקות רב־ערכיות על מרחבים טופולוגיים סופיים מתוארות כמקבילה קומבינטורית של מערכות בזמן בדיד. ([arXiv 2310.03099](https://arxiv.org/pdf/2310.03099))

### 2.5 דינמיקת רפליקטור באוכלוסייה סופית: שריג בתוך הסימפלקס
- **השריג:** באוכלוסייה סופית בגודל M, מרחב המצבים הוא שריג בתוך הסימפלקס עם מרווח 1/M. ([van Nimwegen ועמיתיו, adap-org/9903001](https://arxiv.org/pdf/adap-org/9903001); [Royal Road GA](https://csc.ucdavis.edu/~evca/Papers/StatDynRRGA.pdf))
- **זמן בדיד:** גרסאות בזמן בדיד של דינמיקת הרפליקטור נחקרות. אורך הצעד חייב להיות חסום כדי שהאיטרציות יישארו בתוך הסימפלקס. ([arXiv 2402.09824](https://arxiv.org/pdf/2402.09824))

### 2.6 שרשראות על תת־קבוצות בגודל k ועל הרכבים
- **Bernoulli–Laplace:** שקול להילוך על גרף ג'ונסון J(n,k), שקודקודיו הם כל תת־הקבוצות בגודל k. הזמן הוא מספר ההחלפות, ונחקרת "תופעת הקטיעה" (cutoff). ([arXiv 1805.07803](https://arxiv.org/pdf/1805.07803); [Donnelly, Lloyd, Sudbury](https://www.chg.ox.ac.uk/publications/69551); [arXiv 2203.08647](https://arxiv.org/pdf/2203.08647))
- **הרכבים של מספר שלם:** שרשראות מרקוב על הרכבים מופיעות גם הן. ([arXiv 1005.1957](https://arxiv.org/pdf/1005.1957); [arXiv 1309.0112](https://arxiv.org/pdf/1309.0112))

### 2.7 קומבינטוריקה אלגברית דינמית
- **מה נחקר:** אופרטורים הפיכים על אובייקטים קומבינטוריים, כמו rowmotion על אידאלים של סדר חלקי ו־promotion על הרחבות ליניאריות. גם בפוליטופ הסדר (order polytope) נחקרות גרסאות כאלה.
- **הזמן:** מספר האיטרציות של האופרטור. מה שנחקר הוא אורך המסלולים והסדר של האופרטור. ([Hopkins ועמיתיו, arXiv 2006.01568](https://arxiv.org/pdf/2006.01568v4); [Einstein–Propp, arXiv 1310.5294](https://arxiv.org/pdf/1310.5294))

### 2.8 מערכות לא אוטונומיות: חוק שתלוי בזמן
- **Kloeden ו־Rasmussen:** מערכת לא אוטונומית מנוסחת כתהליך (process) או כזרימת מכפלה מעוותת (skew product). מערכות ממותגות הן אחד מתחומי היישום. ([Kloeden–Rasmussen, AMS Surveys 176](https://bookstore.ams.org/SURV/176))
- **זמן בדיד:** קיים ספר נפרד, של Kloeden ו־Pötzsche, על מערכות לא אוטונומיות בזמן בדיד. ([Springer](https://link.springer.com/10.1007/978-3-642-14258-1))
- **מה לא נמצא:** הגדרה פורמלית של מערכת שגם **מרחב המצבים** שלה משתנה עם הזמן.

### 2.9 דינמיקה סימבולית ואוטומטים תאיים
- **Lind ו־Marcus:** איטרציה של מפת ההזזה מספקת את "הדינמיקה". ([Lind–Marcus, Cambridge](https://www.cambridge.org/core/books/abs/an-introduction-to-symbolic-dynamics-and-coding/shift-spaces/4AD567A7C722F48E29861312D2CEFA83))
- **אוטומט תאי:** העתקה רציפה שמתחלפת עם ההזזה. הזמן הוא חזקת האיטרציה. ([Pivato, arXiv math/0506417](https://arxiv.org/pdf/math/0506417); [Harvard](https://abel.math.harvard.edu/archive/118r_spring_05/handouts/symbolic.pdf))

### 2.10 סדרות עתיות של הרכבים על הסימפלקס
- **המבנה:** כל תצפית היא הרכב על הסימפלקס, ממוספרת בזמן בדיד.
- **המודלים:** VARMA על טרנספורמציות לוג־יחס, ו־Dirichlet ARMA. ([Brunsdon–Smith, JOS 1998](https://www.scb.se/contentassets/ca21efb41fee47d293bbee5bf7be7fb3/the-time-series-analysis-of-compositional-data.pdf); [arXiv 2302.00519](https://arxiv.org/pdf/2302.00519); [Larrosa 2005](https://econwpa.ub.uni-muenchen.de/econ-wp/em/papers/0510/0510002.pdf))

### 2.11 זמן אירועים מול זמן לוח, בסדרות עם מרווחים לא אחידים
- **שני השעונים:** הספרות מבחינה בין זמן לוח לבין זמן אירועים, שמתקדם צעד אחד בכל אירוע. סדרות אירועים הן בדרך כלל עם מרווחים לא אחידים.
- **הבחירה ביניהם:** נדונה לפי מטרת הניתוח. ([סקירה, arXiv 2012.00168](https://arxiv.org/pdf/2012.00168); [Epps effect, arXiv 2011.11281](https://arxiv.org/pdf/2011.11281); [ניתוח חזרות של סדרות אירועים](https://www.researchgate.net/publication/369137618_Challenges_and_perspectives_in_recurrence_analyses_of_event_time_series))
- **מה לא נמצא:** כלל כללי ומחייב לבחירה בין השעונים.

### 2.12 חשבון על סקאלות זמן (Hilger)
- **ההגדרה:** סקאלת זמן היא תת־קבוצה סגורה ולא ריקה כלשהי של הממשיים. התיאוריה מאחדת משוואות דיפרנציאליות ומשוואות הפרשים.
- **הגרעיניות:** μ(t) היא המרחק לנקודה הבאה. היא יכולה להיות לא קבועה, כלומר המרווחים בין נקודות הזמן יכולים להשתנות. ([Time-scale calculus](https://www.Wikipedia.org/wiki/Time-scale_calculus); [Hilger](https://www.ku.de/fileadmin/150109/Hilger/TimeScale.pdf); [Bohner](https://web.mst.edu/bohner/papers/deotsas.pdf))

### 2.13 חיפוש ישיר אחר קריטריון מוסכם
- **השאילתה** "consensus criteria for defining time in discrete combinatorial systems" החזירה רק ספרות על "קונצנזוס" במובן של בקרת רשתות סוכנים, כלומר הסכמה של סוכנים על ערך משותף. זה לא עונה על השאלה. ([דוגמה, arXiv 0912.2425](https://arxiv.org/pdf/0912.2425))

---

## 3. מה נמצא בפועל

1. **בכל התחומים שנסקרו, הזמן מוגדר כחלק מבניית המודל.** הוא לא נגזר ממרחב המצבים:
   - מספר האיטרציה: סעיפים 2.1, ‏2.3, ‏2.4, ‏2.6, ‏2.7, ‏2.9.
   - דור: סעיף 2.2.
   - זמן רציף: Moran, וזרימות על הפוליטופ (סעיפים 2.2, ‏2.4).
   - אינדקס של סדרה עתית: סעיף 2.10.
   - תת־קבוצה סגורה של הממשיים עם מרווחים משתנים: סעיף 2.12.
2. **על אותו מרחב מצבים** (הסימפלקס הבדיד) מופיעים בספרות מודלים בזמן בדיד ומודלים בזמן רציף (סעיף 2.2).
3. **ההגדרה הכללית מניחה חוק קבוע** (סעיף 2.1). כשהחוק תלוי בזמן, יש מסגרת נפרדת (סעיף 2.8). לא נמצאה הגדרה פורמלית למערכת שגם מרחב המצבים שלה משתנה עם הזמן.
4. **הבחירה בין זמן אירועים לזמן לוח** נדונה לפי מטרת הניתוח, בלי כלל כללי (סעיף 2.11).

## 4. התשובה לשאלת הסקירה

**לא נמצא בספרות קריטריון מוסכם שקובע מהו איבר הזמן במערכת נצפית בדידה וקומבינטורית על נקודות שריג בסימפלקס.**

מה שנמצא:
- **הגדרות של זמן בתוך מסגרות שונות** (סעיפים 2.1–2.12). כל מסגרת קובעת את הזמן כחלק מהגדרת המודל שלה.
- **אין מסגרת שמכריעה ביניהן.** לא נמצא מקור שקובע איזו מהמסגרות חלה על מערכת נצפית נתונה.

## 5. מגבלות הסקירה
- **רמת הקריאה:** הסקירה מבוססת על תקצירים וקטעים שהוחזרו מהחיפוש. לא נקרא טקסט מלא, ובמיוחד לא ספרי הלימוד מאחורי חומת תשלום.
- **היקף:** לא נבדקו מאגרים ייעודיים (MathSciNet, ‏zbMATH, ‏Scopus). לכן ייתכן שקיים מקור שלא אותר.
- **מה המשמעות של "לא נמצא":** זה דיווח על תוצאת החיפוש הזה. זו לא הוכחה שאין מקור כזה.
