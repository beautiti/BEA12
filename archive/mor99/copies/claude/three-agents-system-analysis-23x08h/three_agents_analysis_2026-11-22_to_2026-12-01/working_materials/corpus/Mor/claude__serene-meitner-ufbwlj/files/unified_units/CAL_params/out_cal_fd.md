## A. תלות פונקציונלית: האם המפתח קובע את המטרה?
**הנקודה:** הפרמטר נלקח בתאריך היעד n+1. "פרמטר ו־C_n" מוסיף את המצב הנוכחי. "פרמטר ומחלקת B" מוסיף את מחלקת המעבר ואת cls.

**קריאת התוצאה:**
- **"סותרים" > 0:** המפתח **אינו** קובע את המטרה.
- **"חוזרים" = 0:** אי אפשר להכריע. כל הקשר מופיע פעם אחת, ולכן אין במה לבדוק.

| מפתח | מטרה | הקשרים | חוזרים | סותרים |
|---|---|---|---|---|
| heb_day | C_{n+1} | 30 | 30 | 30 |
| heb_day | ΔC | 30 | 30 | 30 |
| heb_day | j_{n+1} | 30 | 30 | 30 |
| heb_day | Q_{n+1} | 30 | 30 | 30 |
| heb_day | Y_{n+1} | 30 | 30 | 30 |
| heb_day | m_{n+1} | 30 | 30 | 30 |
| heb_day + C_n | C_{n+1} | 210 | 210 | 210 |
| heb_day + C_n | ΔC | 210 | 210 | 210 |
| heb_day + C_n | j_{n+1} | 210 | 210 | 197 |
| heb_day + C_n | Q_{n+1} | 210 | 210 | 209 |
| heb_day + C_n | Y_{n+1} | 210 | 210 | 210 |
| heb_day + C_n | m_{n+1} | 210 | 210 | 210 |
| heb_day + מחלקת B | C_{n+1} | 196 | 158 | 155 |
| heb_day + מחלקת B | ΔC | 196 | 158 | 155 |
| heb_day + מחלקת B | j_{n+1} | 196 | 158 | 137 |
| heb_day + מחלקת B | Q_{n+1} | 196 | 158 | 154 |
| heb_day + מחלקת B | Y_{n+1} | 196 | 158 | 157 |
| heb_day + מחלקת B | m_{n+1} | 196 | 158 | 158 |
| heb_month_no | C_{n+1} | 13 | 13 | 13 |
| heb_month_no | ΔC | 13 | 13 | 13 |
| heb_month_no | j_{n+1} | 13 | 13 | 13 |
| heb_month_no | Q_{n+1} | 13 | 13 | 13 |
| heb_month_no | Y_{n+1} | 13 | 13 | 13 |
| heb_month_no | m_{n+1} | 13 | 13 | 13 |
| heb_month_no + C_n | C_{n+1} | 91 | 91 | 91 |
| heb_month_no + C_n | ΔC | 91 | 91 | 91 |
| heb_month_no + C_n | j_{n+1} | 91 | 91 | 91 |
| heb_month_no + C_n | Q_{n+1} | 91 | 91 | 91 |
| heb_month_no + C_n | Y_{n+1} | 91 | 91 | 91 |
| heb_month_no + C_n | m_{n+1} | 91 | 91 | 91 |
| heb_month_no + מחלקת B | C_{n+1} | 101 | 79 | 79 |
| heb_month_no + מחלקת B | ΔC | 101 | 79 | 78 |
| heb_month_no + מחלקת B | j_{n+1} | 101 | 79 | 74 |
| heb_month_no + מחלקת B | Q_{n+1} | 101 | 79 | 78 |
| heb_month_no + מחלקת B | Y_{n+1} | 101 | 79 | 79 |
| heb_month_no + מחלקת B | m_{n+1} | 101 | 79 | 79 |
| day_of_heb_year | C_{n+1} | 333 | 320 | 303 |
| day_of_heb_year | ΔC | 333 | 320 | 315 |
| day_of_heb_year | j_{n+1} | 333 | 320 | 264 |
| day_of_heb_year | Q_{n+1} | 333 | 320 | 317 |
| day_of_heb_year | Y_{n+1} | 333 | 320 | 312 |
| day_of_heb_year | m_{n+1} | 333 | 320 | 320 |
| day_of_heb_year + C_n | C_{n+1} | 1188 | 395 | 365 |
| day_of_heb_year + C_n | ΔC | 1188 | 395 | 365 |
| day_of_heb_year + C_n | j_{n+1} | 1188 | 395 | 235 |
| day_of_heb_year + C_n | Q_{n+1} | 1188 | 395 | 367 |
| day_of_heb_year + C_n | Y_{n+1} | 1188 | 395 | 357 |
| day_of_heb_year + C_n | m_{n+1} | 1188 | 395 | 395 |
| day_of_heb_year + מחלקת B | C_{n+1} | 747 | 417 | 392 |
| day_of_heb_year + מחלקת B | ΔC | 747 | 417 | 399 |
| day_of_heb_year + מחלקת B | j_{n+1} | 747 | 417 | 290 |
| day_of_heb_year + מחלקת B | Q_{n+1} | 747 | 417 | 397 |
| day_of_heb_year + מחלקת B | Y_{n+1} | 747 | 417 | 399 |
| day_of_heb_year + מחלקת B | m_{n+1} | 747 | 417 | 417 |
| months_since_epoch | C_{n+1} | 192 | 192 | 192 |
| months_since_epoch | ΔC | 192 | 192 | 192 |
| months_since_epoch | j_{n+1} | 192 | 192 | 187 |
| months_since_epoch | Q_{n+1} | 192 | 192 | 192 |
| months_since_epoch | Y_{n+1} | 192 | 192 | 192 |
| months_since_epoch | m_{n+1} | 192 | 192 | 192 |
| months_since_epoch + C_n | C_{n+1} | 1031 | 507 | 451 |
| months_since_epoch + C_n | ΔC | 1031 | 507 | 451 |
| months_since_epoch + C_n | j_{n+1} | 1031 | 507 | 307 |
| months_since_epoch + C_n | Q_{n+1} | 1031 | 507 | 474 |
| months_since_epoch + C_n | Y_{n+1} | 1031 | 507 | 469 |
| months_since_epoch + C_n | m_{n+1} | 1031 | 507 | 507 |
| months_since_epoch + מחלקת B | C_{n+1} | 743 | 461 | 441 |
| months_since_epoch + מחלקת B | ΔC | 743 | 461 | 448 |
| months_since_epoch + מחלקת B | j_{n+1} | 743 | 461 | 333 |
| months_since_epoch + מחלקת B | Q_{n+1} | 743 | 461 | 445 |
| months_since_epoch + מחלקת B | Y_{n+1} | 743 | 461 | 454 |
| months_since_epoch + מחלקת B | m_{n+1} | 743 | 461 | 461 |
| leap | C_{n+1} | 2 | 2 | 2 |
| leap | ΔC | 2 | 2 | 2 |
| leap | j_{n+1} | 2 | 2 | 2 |
| leap | Q_{n+1} | 2 | 2 | 2 |
| leap | Y_{n+1} | 2 | 2 | 2 |
| leap | m_{n+1} | 2 | 2 | 2 |
| leap + C_n | C_{n+1} | 14 | 14 | 14 |
| leap + C_n | ΔC | 14 | 14 | 14 |
| leap + C_n | j_{n+1} | 14 | 14 | 14 |
| leap + C_n | Q_{n+1} | 14 | 14 | 14 |
| leap + C_n | Y_{n+1} | 14 | 14 | 14 |
| leap + C_n | m_{n+1} | 14 | 14 | 14 |
| leap + מחלקת B | C_{n+1} | 37 | 26 | 24 |
| leap + מחלקת B | ΔC | 37 | 26 | 26 |
| leap + מחלקת B | j_{n+1} | 37 | 26 | 23 |
| leap + מחלקת B | Q_{n+1} | 37 | 26 | 26 |
| leap + מחלקת B | Y_{n+1} | 37 | 26 | 26 |
| leap + מחלקת B | m_{n+1} | 37 | 26 | 26 |
| year_length | C_{n+1} | 6 | 6 | 6 |
| year_length | ΔC | 6 | 6 | 6 |
| year_length | j_{n+1} | 6 | 6 | 6 |
| year_length | Q_{n+1} | 6 | 6 | 6 |
| year_length | Y_{n+1} | 6 | 6 | 6 |
| year_length | m_{n+1} | 6 | 6 | 6 |
| year_length + C_n | C_{n+1} | 42 | 42 | 42 |
| year_length + C_n | ΔC | 42 | 42 | 42 |
| year_length + C_n | j_{n+1} | 42 | 42 | 42 |
| year_length + C_n | Q_{n+1} | 42 | 42 | 42 |
| year_length + C_n | Y_{n+1} | 42 | 42 | 42 |
| year_length + C_n | m_{n+1} | 42 | 42 | 42 |
| year_length + מחלקת B | C_{n+1} | 77 | 53 | 50 |
| year_length + מחלקת B | ΔC | 77 | 53 | 51 |
| year_length + מחלקת B | j_{n+1} | 77 | 53 | 45 |
| year_length + מחלקת B | Q_{n+1} | 77 | 53 | 53 |
| year_length + מחלקת B | Y_{n+1} | 77 | 53 | 50 |
| year_length + מחלקת B | m_{n+1} | 77 | 53 | 53 |
| year_kind | C_{n+1} | 3 | 3 | 3 |
| year_kind | ΔC | 3 | 3 | 3 |
| year_kind | j_{n+1} | 3 | 3 | 3 |
| year_kind | Q_{n+1} | 3 | 3 | 3 |
| year_kind | Y_{n+1} | 3 | 3 | 3 |
| year_kind | m_{n+1} | 3 | 3 | 3 |
| year_kind + C_n | C_{n+1} | 21 | 21 | 21 |
| year_kind + C_n | ΔC | 21 | 21 | 21 |
| year_kind + C_n | j_{n+1} | 21 | 21 | 21 |
| year_kind + C_n | Q_{n+1} | 21 | 21 | 21 |
| year_kind + C_n | Y_{n+1} | 21 | 21 | 21 |
| year_kind + C_n | m_{n+1} | 21 | 21 | 21 |
| year_kind + מחלקת B | C_{n+1} | 47 | 37 | 36 |
| year_kind + מחלקת B | ΔC | 47 | 37 | 36 |
| year_kind + מחלקת B | j_{n+1} | 47 | 37 | 32 |
| year_kind + מחלקת B | Q_{n+1} | 47 | 37 | 37 |
| year_kind + מחלקת B | Y_{n+1} | 47 | 37 | 35 |
| year_kind + מחלקת B | m_{n+1} | 47 | 37 | 37 |
| rosh_hashana_weekday | C_{n+1} | 4 | 4 | 4 |
| rosh_hashana_weekday | ΔC | 4 | 4 | 4 |
| rosh_hashana_weekday | j_{n+1} | 4 | 4 | 4 |
| rosh_hashana_weekday | Q_{n+1} | 4 | 4 | 4 |
| rosh_hashana_weekday | Y_{n+1} | 4 | 4 | 4 |
| rosh_hashana_weekday | m_{n+1} | 4 | 4 | 4 |
| rosh_hashana_weekday + C_n | C_{n+1} | 28 | 28 | 28 |
| rosh_hashana_weekday + C_n | ΔC | 28 | 28 | 28 |
| rosh_hashana_weekday + C_n | j_{n+1} | 28 | 28 | 28 |
| rosh_hashana_weekday + C_n | Q_{n+1} | 28 | 28 | 28 |
| rosh_hashana_weekday + C_n | Y_{n+1} | 28 | 28 | 28 |
| rosh_hashana_weekday + C_n | m_{n+1} | 28 | 28 | 28 |
| rosh_hashana_weekday + מחלקת B | C_{n+1} | 59 | 41 | 40 |
| rosh_hashana_weekday + מחלקת B | ΔC | 59 | 41 | 39 |
| rosh_hashana_weekday + מחלקת B | j_{n+1} | 59 | 41 | 34 |
| rosh_hashana_weekday + מחלקת B | Q_{n+1} | 59 | 41 | 41 |
| rosh_hashana_weekday + מחלקת B | Y_{n+1} | 59 | 41 | 40 |
| rosh_hashana_weekday + מחלקת B | m_{n+1} | 59 | 41 | 41 |
| metonic_year | C_{n+1} | 17 | 17 | 17 |
| metonic_year | ΔC | 17 | 17 | 17 |
| metonic_year | j_{n+1} | 17 | 17 | 17 |
| metonic_year | Q_{n+1} | 17 | 17 | 17 |
| metonic_year | Y_{n+1} | 17 | 17 | 17 |
| metonic_year | m_{n+1} | 17 | 17 | 17 |
| metonic_year + C_n | C_{n+1} | 119 | 117 | 116 |
| metonic_year + C_n | ΔC | 119 | 117 | 116 |
| metonic_year + C_n | j_{n+1} | 119 | 117 | 115 |
| metonic_year + C_n | Q_{n+1} | 119 | 117 | 116 |
| metonic_year + C_n | Y_{n+1} | 119 | 117 | 117 |
| metonic_year + C_n | m_{n+1} | 119 | 117 | 117 |
| metonic_year + מחלקת B | C_{n+1} | 143 | 94 | 92 |
| metonic_year + מחלקת B | ΔC | 143 | 94 | 91 |
| metonic_year + מחלקת B | j_{n+1} | 143 | 94 | 85 |
| metonic_year + מחלקת B | Q_{n+1} | 143 | 94 | 94 |
| metonic_year + מחלקת B | Y_{n+1} | 143 | 94 | 92 |
| metonic_year + מחלקת B | m_{n+1} | 143 | 94 | 94 |
| omer_day | C_{n+1} | 45 | 45 | 44 |
| omer_day | ΔC | 45 | 45 | 45 |
| omer_day | j_{n+1} | 45 | 45 | 41 |
| omer_day | Q_{n+1} | 45 | 45 | 43 |
| omer_day | Y_{n+1} | 45 | 45 | 44 |
| omer_day | m_{n+1} | 45 | 45 | 45 |
| omer_day + C_n | C_{n+1} | 166 | 64 | 58 |
| omer_day + C_n | ΔC | 166 | 64 | 58 |
| omer_day + C_n | j_{n+1} | 166 | 64 | 44 |
| omer_day + C_n | Q_{n+1} | 166 | 64 | 60 |
| omer_day + C_n | Y_{n+1} | 166 | 64 | 60 |
| omer_day + C_n | m_{n+1} | 166 | 64 | 64 |
| omer_day + מחלקת B | C_{n+1} | 111 | 73 | 67 |
| omer_day + מחלקת B | ΔC | 111 | 73 | 72 |
| omer_day + מחלקת B | j_{n+1} | 111 | 73 | 57 |
| omer_day + מחלקת B | Q_{n+1} | 111 | 73 | 70 |
| omer_day + מחלקת B | Y_{n+1} | 111 | 73 | 72 |
| omer_day + מחלקת B | m_{n+1} | 111 | 73 | 73 |
| heb_year | C_{n+1} | 17 | 17 | 17 |
| heb_year | ΔC | 17 | 17 | 17 |
| heb_year | j_{n+1} | 17 | 17 | 17 |
| heb_year | Q_{n+1} | 17 | 17 | 17 |
| heb_year | Y_{n+1} | 17 | 17 | 17 |
| heb_year | m_{n+1} | 17 | 17 | 17 |
| heb_year + C_n | C_{n+1} | 119 | 117 | 116 |
| heb_year + C_n | ΔC | 119 | 117 | 116 |
| heb_year + C_n | j_{n+1} | 119 | 117 | 115 |
| heb_year + C_n | Q_{n+1} | 119 | 117 | 116 |
| heb_year + C_n | Y_{n+1} | 119 | 117 | 117 |
| heb_year + C_n | m_{n+1} | 119 | 117 | 117 |
| heb_year + מחלקת B | C_{n+1} | 143 | 94 | 92 |
| heb_year + מחלקת B | ΔC | 143 | 94 | 91 |
| heb_year + מחלקת B | j_{n+1} | 143 | 94 | 85 |
| heb_year + מחלקת B | Q_{n+1} | 143 | 94 | 94 |
| heb_year + מחלקת B | Y_{n+1} | 143 | 94 | 92 |
| heb_year + מחלקת B | m_{n+1} | 143 | 94 | 94 |
| כל 11 הפרמטרים (n+1) | C_{n+1} | 1748 | 0 | 0 |
| כל 11 הפרמטרים (n+1) | ΔC | 1748 | 0 | 0 |
| כל 11 הפרמטרים (n+1) | j_{n+1} | 1748 | 0 | 0 |
| כל 11 הפרמטרים (n+1) | Q_{n+1} | 1748 | 0 | 0 |
| כל 11 הפרמטרים (n+1) | Y_{n+1} | 1748 | 0 | 0 |
| כל 11 הפרמטרים (n+1) | m_{n+1} | 1748 | 0 | 0 |
| כל 11 הפרמטרים (n+1) + C_n | C_{n+1} | 1748 | 0 | 0 |
| כל 11 הפרמטרים (n+1) + C_n | ΔC | 1748 | 0 | 0 |
| כל 11 הפרמטרים (n+1) + C_n | j_{n+1} | 1748 | 0 | 0 |
| כל 11 הפרמטרים (n+1) + C_n | Q_{n+1} | 1748 | 0 | 0 |
| כל 11 הפרמטרים (n+1) + C_n | Y_{n+1} | 1748 | 0 | 0 |
| כל 11 הפרמטרים (n+1) + C_n | m_{n+1} | 1748 | 0 | 0 |
| כל הפרמטרים ב־n וב־n+1 + C_n + מחלקת B | C_{n+1} | 1748 | 0 | 0 |
| כל הפרמטרים ב־n וב־n+1 + C_n + מחלקת B | ΔC | 1748 | 0 | 0 |
| כל הפרמטרים ב־n וב־n+1 + C_n + מחלקת B | j_{n+1} | 1748 | 0 | 0 |
| כל הפרמטרים ב־n וב־n+1 + C_n + מחלקת B | Q_{n+1} | 1748 | 0 | 0 |
| כל הפרמטרים ב־n וב־n+1 + C_n + מחלקת B | Y_{n+1} | 1748 | 0 | 0 |
| כל הפרמטרים ב־n וב־n+1 + C_n + מחלקת B | m_{n+1} | 1748 | 0 | 0 |

**מפתחות שקובעים מטרה, כלומר עם הקשרים חוזרים ו־0 סתירות:** 0.
**מפתחות שאי אפשר להכריע בהם, כלומר 0 הקשרים חוזרים:** 18: כל 11 הפרמטרים (n+1); כל 11 הפרמטרים (n+1) + C_n; כל הפרמטרים ב־n וב־n+1 + C_n + מחלקת B

## B. קשר אפיני: האם יש נוסחה ליניארית מדויקת לכל 1,748 המעברים?
**המשתנים:** 11 הפרמטרים בתאריך n ובתאריך n+1, ועוד φ_n, ‏φ_{n+1}, ‏h, ‏C_n וקבוע. בסך הכול 27 מקדמים.

| המשוואה | ‏GF(7) | ‏ℚ | דרגת המערכת |
|---|---|---|---|
| C_{n+1} = Σ aᵢ·pᵢ + b | **אין פתרון** | **אין פתרון** | 22 / 25 |
| ΔC = Σ aᵢ·pᵢ + b | **אין פתרון** | **אין פתרון** | 22 / 25 |
| j_{n+1} = Σ aᵢ·pᵢ + b | **אין פתרון** | **אין פתרון** | 22 / 25 |
| Q_{n+1} = Σ aᵢ·pᵢ + b | **אין פתרון** | **אין פתרון** | 22 / 25 |
