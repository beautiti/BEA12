# אימות: כל רישום טקסטואלי מכל הענפים נמצא בענף Titi (מאגר Mor)

**נבדק:** 2026-12-02, ענף-ענף: 27 הענפים המקוריים של מאגר Mor (בלי `Titi` עצמו ובלי `limor`, שהוא העתק) ו-6 הענפים של מאגר Mor99. סה"כ 33 ענפים.

**מה נחשב רישום טקסטואלי:** כל קובץ ‏.md, ‏.txt, ‏.tsv, ‏.csv, ‏.json, ‏.jsonl, ‏.log, ‏.out, ‏.html, ‏.yml, ‏.sha256, ‏.done, ‏.cnf, ‏.drat, קבצים בלי סיומת, וקבצי מסמכים ‏.docx, ‏.pdf, ‏.xlsx, ‏.zip. בנוסף: **כל** הקבצים של הסוכנים העיוורים וסוכני המיפוי (גם קוד ופלטים).

**מה לא נכלל:** קוד (‏.py, ‏.sh, ‏.c) שאינו של הסוכנים העיוורים או סוכני המיפוי (מתועד בקטלוג החישובים), פלטים דחוסים ‏.gz (בעיקר `angel33/limit/out/qa`, ‏726 הפניות, ‏364MB), העתקי הוכחות SAT דחוסות בתוך ה-corpus של ריצה 1 (המקור נמצא ב-Mor), תמונות ‏.png שאינן של סוכני המיפוי, וקבצים בינאריים (‏.npz, ‏.pkl, ‏.pyc, ‏.bin).

**איך האימות נעשה:** לכל קובץ שנכלל חושב מזהה התוכן (git blob hash) של העותק שנמצא בענף Titi, והושווה למזהה התוכן של הקובץ בענף המקור. "מאומת" = התוכן זהה בדיוק, בית-בית.

**תוצאה:** 3,337 קבצים ייחודיים; ‏3,337 מאומתים; ‏0 לא מאומתים.

הרשימה המלאה, שורה לכל קובץ בכל ענף, עם המיקום בענף Titi ותוצאת האימות: [ALL_TEXT_FILES_VERIFICATION.tsv](ALL_TEXT_FILES_VERIFICATION.tsv)

| מאגר | ענף | כל הקבצים בענף | רישומים טקסטואליים | נמצאים בענף Titi (תוכן זהה) | לא נכללו (לפי סוג) |
|---|---|---|---|---|---|
| Mor | `claude/R1-blind` | 522 | 521 | 521 ✔ | .py: 1 |
| Mor | `claude/admiring-babbage-6frgmj` | 781 | 660 | 660 ✔ | .py: 116, .sh: 4, .png: 1 |
| Mor | `claude/blissful-gauss-a9wsla` | 806 | 691 | 691 ✔ | .py: 110, .sh: 4, .png: 1 |
| Mor | `claude/branch2-scientific-protocol-6m3gms` | 805 | 676 | 676 ✔ | .py: 124, .sh: 4, .png: 1 |
| Mor | `claude/brave-brown-zobtpd` | 178 | 147 | 147 ✔ | .py: 30, .sh: 1 |
| Mor | `claude/dazzling-edison-5c0ijv` | 928 | 743 | 743 ✔ | .py: 168, .sh: 16, .png: 1 |
| Mor | `claude/determined-hamilton-qg6l05` | 860 | 744 | 744 ✔ | .py: 110, .sh: 4, .png: 1, .npz: 1 |
| Mor | `claude/epic-gauss-vc5clg` | 770 | 652 | 652 ✔ | .py: 111, .sh: 6, .png: 1 |
| Mor | `claude/fervent-knuth-gd0wpk` | 761 | 646 | 646 ✔ | .py: 110, .sh: 4, .png: 1 |
| Mor | `claude/festive-brown-05zgwx` | 877 | 723 | 723 ✔ | .py: 148, .sh: 5, .png: 1 |
| Mor | `claude/fix-dynamic-system-state-1749-lbkkhg` | 882 | 724 | 724 ✔ | .py: 152, .sh: 5, .png: 1 |
| Mor | `claude/focused-ramanujan-rznyro` | 609 | 537 | 537 ✔ | .py: 68, .sh: 3, .png: 1 |
| Mor | `claude/github-documentation-system-29xco7` | 790 | 675 | 675 ✔ | .py: 110, .sh: 4, .png: 1 |
| Mor | `claude/github-documentation-system-pm8w4q` | 1,025 | 892 | 892 ✔ | .py: 123, .gz: 5, .sh: 4, .png: 1 |
| Mor | `claude/hopeful-darwin-6rj5pd` | 162 | 99 | 99 ✔ | .py: 61, .sh: 2 |
| Mor | `claude/mathematical-spaces-dynamics-22ca8g` | 784 | 661 | 661 ✔ | .py: 118, .sh: 4, .png: 1 |
| Mor | `claude/merge-combinatorial-topological-identities-9u7csw` | 766 | 649 | 649 ✔ | .py: 112, .sh: 4, .png: 1 |
| Mor | `claude/nice-pasteur-w3a30u` | 251 | 220 | 220 ✔ | .py: 30, .sh: 1 |
| Mor | `claude/serene-meitner-ufbwlj` | 927 | 761 | 761 ✔ | .py: 135, .gz: 22, .sh: 7, .png: 1, .c: 1 |
| Mor | `claude/simplex-merge-identity-iilny6` | 863 | 717 | 717 ✔ | .py: 137, .sh: 7, (ללא): 1, .png: 1 |
| Mor | `claude/statistical-order-file-y5yu17` | 803 | 683 | 683 ✔ | .py: 115, .sh: 4, .png: 1 |
| Mor | `claude/stoic-cannon-9xo0uh` | 943 | 822 | 822 ✔ | .py: 110, .bin: 6, .sh: 4, .png: 1 |
| Mor | `claude/upbeat-brown-osjnq5` | 803 | 672 | 672 ✔ | .py: 124, .sh: 5, .png: 1, .pkl: 1 |
| Mor | `claude/upbeat-davinci-lmgylr` | 772 | 651 | 651 ✔ | .py: 116, .sh: 4, .png: 1 |
| Mor | `claude/vigilant-einstein-4kjf2y` | 761 | 646 | 646 ✔ | .py: 110, .sh: 4, .png: 1 |
| Mor | `claude/youthful-lamport-vkt3vv` | 776 | 655 | 655 ✔ | .py: 115, .sh: 5, .png: 1 |
| Mor | `simplx` | 896 | 729 | 729 ✔ | .py: 156, .sh: 10, .png: 1 |
| Mor99 | `Titi` | 1,685 | 1,546 | 1,546 ✔ | .py: 102, .gz: 27, .bin: 6, .npz: 2, .c: 1, .pyc: 1 |
| Mor99 | `claude/fervent-bell-fnpcy4` | 307 | 224 | 224 ✔ | .py: 80, .npz: 2, .pyc: 1 |
| Mor99 | `claude/three-agents-system-analysis-23x08h` | 1,569 | 1,453 | 1,453 ✔ | .py: 80, .gz: 27, .bin: 6, .npz: 2, .pyc: 1 |
| Mor99 | `claude/vigilant-einstein-4kjf2y` | 308 | 225 | 225 ✔ | .py: 80, .npz: 2, .pyc: 1 |
| Mor99 | `pm8w4q` | 307 | 224 | 224 ✔ | .py: 80, .npz: 2, .pyc: 1 |
| Mor99 | `titi2` | 2,980 | 2,080 | 2,080 ✔ | .gz: 704, .py: 188, .sh: 5, .npz: 2, .pyc: 1 |
