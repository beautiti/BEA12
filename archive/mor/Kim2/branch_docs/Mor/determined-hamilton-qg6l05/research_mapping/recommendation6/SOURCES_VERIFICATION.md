# אימות מקורות (המלצה 6, חלק א')

**השיטה:** שאילתה ל-API של arXiv (export.arxiv.org) לפי הכותרת המדויקת. כל תוצאה הושוותה לשם המחבר הראשון. הפלט הגולמי נמצא ב-[`arxiv_verify.json`](arxiv_verify.json).

**מה האימות כולל ומה לא:** הוא מאמת **קיום, כותרת, מחברים ושנה**. הוא **לא** מאמת ציטוט מילולי או מספר משפט. לשם כך צריך לקרוא את הטקסט המלא, כמו שנעשה בענף `youthful-lamport`.

## מאומתים ב-arXiv

| מקור כפי שצוטט | arXiv | מחברים (נמצאו) | journal_ref ב-arXiv | הערה |
|---|---|---|---|---|
| Fasy et al., 2014 | 1303.7117 | Fasy, Lecci, Rinaldo, Wasserman, Balakrishnan, Singh | Annals of Statistics 42(6), 2301–2339 (2014) | ✔ תואם |
| Bick, Gross, Harrington & Schaub, 2023 | 2104.11329 | ✔ | SIAM Review 65(3), 686–731 (2023) | ✔ תואם |
| Battiston et al., 2020 | 2006.01764 | Battiston, Cencetti, Iacopini, Latora, Lucas, Patania, … | Physics Reports 874, 1 (2020) | ✔ תואם |
| Benson et al., 2018 | 1802.06916 | Benson, Abebe, Schaub, Jadbabaie, Kleinberg | PNAS 115(48), E11221–E11230 (2018) | ✔ תואם |
| Bauer, 2021 | 1908.02518 | Bauer | J. Appl. Comput. Topol. (2021) | ✔ תואם |
| Chazal, de Silva, Glisse & Oudot, 2016 | 1207.3674 | ✔ | — | הגרסה המוקדמת עלתה ב-2012. השנה 2016 מתייחסת לגרסת הספר, וזה לא אומת |
| Crawley-Boevey, 2015 | 1210.0819 | ✔ | — | הגרסה המוקדמת עלתה ב-2012. כתב העת של 2015 לא אומת |
| Lipiński, Kubica, Mrozek & Wanner, 2023 | 1911.12698 | ✔ | — | הגרסה המוקדמת עלתה ב-2019. פרסום 2023 לא אומת |
| Lim, 2020 | 1507.05379 | Lim | — | הגרסה המוקדמת עלתה ב-2015. פרסום 2020 לא אומת |

## לא אומתו

- **Boissonnat & Pritam, 2020 (edge collapse):** לא נמצא ב-arXiv באף אחת משתי השאילתות.
- **ספרים:** Ziegler 1995, ‏Munkres 1984, ‏Hatcher 2002, ‏Stanley 2012, ‏Knuth 2011, ‏Beck & Robins 2015, ‏Katok & Hasselblatt 1995, ‏Liberzon 2003, ‏Goebel, Sanfelice & Teel 2012, ‏Edelsbrunner & Harer 2010, ‏Kozlov 2008, ‏Spanier 1966, ‏Berge 1973. אין להם רשומה ב-arXiv, ולא נבדקו כאן.
- **מאמרים שאינם ב-arXiv:** Zomorodian & Carlsson 2005, ‏Cohen-Steiner, Edelsbrunner & Harer 2007, ‏Pachner 1991, ‏Markov 1958, ‏Brown 1957, ‏Forman 1998, ‏Björner 1995, ‏Gelman & Loken 2014.
- **לכולם:** צריך אימות מול המו"ל או מול עותק מלא. ספר Hatcher זמין חופשית באתר המחבר, וכדי לגשת אליו צריך להוסיף את האתר לרשת הסביבה.
