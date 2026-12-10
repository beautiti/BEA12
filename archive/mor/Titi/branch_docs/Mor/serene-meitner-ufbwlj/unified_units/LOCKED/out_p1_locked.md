## P1-cycle: ‏233 המעברים לא שויכו לאף ערך של cls
**מתחום הבדיקה:** במפתחות שמכילים cls נבדקו 1,515 מעברים, ובשאר המפתחות 1,748.

| מפתח | מטרה | מעברים | הקשרים | חוזרים (מעברים) | סותרים | ביקורת |
|---|---|---|---|---|---|---|
| B_year_kind | I_edge(n+1) | 1748 | 3 | 3 (1748) | 3 | עברה |
| B_year_kind | I_ΔC=0 | 1748 | 3 | 3 (1748) | 3 | עברה |
| B_year_kind | j_{n+1} | 1748 | 3 | 3 (1748) | 3 | עברה |
| B_leap | I_edge(n+1) | 1748 | 2 | 2 (1748) | 2 | עברה |
| B_leap | I_ΔC=0 | 1748 | 2 | 2 (1748) | 2 | עברה |
| B_leap | j_{n+1} | 1748 | 2 | 2 (1748) | 2 | עברה |
| B_heb_month_no | I_edge(n+1) | 1748 | 13 | 13 (1748) | 13 | עברה |
| B_heb_month_no | I_ΔC=0 | 1748 | 13 | 13 (1748) | 13 | עברה |
| B_heb_month_no | j_{n+1} | 1748 | 13 | 13 (1748) | 13 | עברה |
| B_holiday_flag | I_edge(n+1) | 1748 | 2 | 2 (1748) | 2 | עברה |
| B_holiday_flag | I_ΔC=0 | 1748 | 2 | 2 (1748) | 2 | עברה |
| B_holiday_flag | j_{n+1} | 1748 | 2 | 2 (1748) | 2 | עברה |
| B_weekday | I_edge(n+1) | 1748 | 7 | 6 (1747) | 6 | עברה |
| B_weekday | I_ΔC=0 | 1748 | 7 | 6 (1747) | 5 | עברה |
| B_weekday | j_{n+1} | 1748 | 7 | 6 (1747) | 6 | עברה |
| cls_{n+1} | I_edge(n+1) | 1515 | 3 | 3 (1515) | 3 | עברה |
| cls_{n+1} | I_ΔC=0 | 1515 | 3 | 3 (1515) | 3 | עברה |
| cls_{n+1} | j_{n+1} | 1515 | 3 | 3 (1515) | 3 | עברה |
| B_year_kind + B_leap | I_edge(n+1) | 1748 | 6 | 6 (1748) | 6 | עברה |
| B_year_kind + B_leap | I_ΔC=0 | 1748 | 6 | 6 (1748) | 6 | עברה |
| B_year_kind + B_leap | j_{n+1} | 1748 | 6 | 6 (1748) | 6 | עברה |
| B_year_kind + B_heb_month_no | I_edge(n+1) | 1748 | 39 | 39 (1748) | 39 | עברה |
| B_year_kind + B_heb_month_no | I_ΔC=0 | 1748 | 39 | 39 (1748) | 39 | עברה |
| B_year_kind + B_heb_month_no | j_{n+1} | 1748 | 39 | 39 (1748) | 39 | עברה |
| B_year_kind + B_holiday_flag | I_edge(n+1) | 1748 | 6 | 6 (1748) | 6 | עברה |
| B_year_kind + B_holiday_flag | I_ΔC=0 | 1748 | 6 | 6 (1748) | 6 | עברה |
| B_year_kind + B_holiday_flag | j_{n+1} | 1748 | 6 | 6 (1748) | 6 | עברה |
| B_year_kind + B_weekday | I_edge(n+1) | 1748 | 19 | 18 (1747) | 15 | עברה |
| B_year_kind + B_weekday | I_ΔC=0 | 1748 | 19 | 18 (1747) | 12 | עברה |
| B_year_kind + B_weekday | j_{n+1} | 1748 | 19 | 18 (1747) | 17 | עברה |
| B_year_kind + cls_{n+1} | I_edge(n+1) | 1515 | 9 | 9 (1515) | 9 | עברה |
| B_year_kind + cls_{n+1} | I_ΔC=0 | 1515 | 9 | 9 (1515) | 9 | עברה |
| B_year_kind + cls_{n+1} | j_{n+1} | 1515 | 9 | 9 (1515) | 9 | עברה |
| B_leap + B_heb_month_no | I_edge(n+1) | 1748 | 25 | 25 (1748) | 25 | עברה |
| B_leap + B_heb_month_no | I_ΔC=0 | 1748 | 25 | 25 (1748) | 25 | עברה |
| B_leap + B_heb_month_no | j_{n+1} | 1748 | 25 | 25 (1748) | 25 | עברה |
| B_leap + B_holiday_flag | I_edge(n+1) | 1748 | 4 | 4 (1748) | 4 | עברה |
| B_leap + B_holiday_flag | I_ΔC=0 | 1748 | 4 | 4 (1748) | 4 | עברה |
| B_leap + B_holiday_flag | j_{n+1} | 1748 | 4 | 4 (1748) | 4 | עברה |
| B_leap + B_weekday | I_edge(n+1) | 1748 | 13 | 12 (1747) | 11 | עברה |
| B_leap + B_weekday | I_ΔC=0 | 1748 | 13 | 12 (1747) | 10 | עברה |
| B_leap + B_weekday | j_{n+1} | 1748 | 13 | 12 (1747) | 12 | עברה |
| B_leap + cls_{n+1} | I_edge(n+1) | 1515 | 6 | 6 (1515) | 6 | עברה |
| B_leap + cls_{n+1} | I_ΔC=0 | 1515 | 6 | 6 (1515) | 6 | עברה |
| B_leap + cls_{n+1} | j_{n+1} | 1515 | 6 | 6 (1515) | 6 | עברה |
| B_heb_month_no + B_holiday_flag | I_edge(n+1) | 1748 | 26 | 26 (1748) | 23 | עברה |
| B_heb_month_no + B_holiday_flag | I_ΔC=0 | 1748 | 26 | 26 (1748) | 26 | עברה |
| B_heb_month_no + B_holiday_flag | j_{n+1} | 1748 | 26 | 26 (1748) | 26 | עברה |
| B_heb_month_no + B_weekday | I_edge(n+1) | 1748 | 52 | 49 (1745) | 43 | עברה |
| B_heb_month_no + B_weekday | I_ΔC=0 | 1748 | 52 | 49 (1745) | 38 | עברה |
| B_heb_month_no + B_weekday | j_{n+1} | 1748 | 52 | 49 (1745) | 49 | עברה |
| B_heb_month_no + cls_{n+1} | I_edge(n+1) | 1515 | 34 | 33 (1514) | 29 | עברה |
| B_heb_month_no + cls_{n+1} | I_ΔC=0 | 1515 | 34 | 33 (1514) | 25 | עברה |
| B_heb_month_no + cls_{n+1} | j_{n+1} | 1515 | 34 | 33 (1514) | 31 | עברה |
| B_holiday_flag + B_weekday | I_edge(n+1) | 1748 | 13 | 12 (1747) | 12 | עברה |
| B_holiday_flag + B_weekday | I_ΔC=0 | 1748 | 13 | 12 (1747) | 8 | עברה |
| B_holiday_flag + B_weekday | j_{n+1} | 1748 | 13 | 12 (1747) | 12 | עברה |
| B_holiday_flag + cls_{n+1} | I_edge(n+1) | 1515 | 6 | 6 (1515) | 6 | עברה |
| B_holiday_flag + cls_{n+1} | I_ΔC=0 | 1515 | 6 | 6 (1515) | 5 | עברה |
| B_holiday_flag + cls_{n+1} | j_{n+1} | 1515 | 6 | 6 (1515) | 6 | עברה |
| B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 8 | 7 (1514) | 7 | עברה |
| B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 8 | 7 (1514) | 6 | עברה |
| B_weekday + cls_{n+1} | j_{n+1} | 1515 | 8 | 7 (1514) | 7 | עברה |
| B_year_kind + B_leap + B_heb_month_no | I_edge(n+1) | 1748 | 75 | 75 (1748) | 69 | עברה |
| B_year_kind + B_leap + B_heb_month_no | I_ΔC=0 | 1748 | 75 | 75 (1748) | 70 | עברה |
| B_year_kind + B_leap + B_heb_month_no | j_{n+1} | 1748 | 75 | 75 (1748) | 73 | עברה |
| B_year_kind + B_leap + B_holiday_flag | I_edge(n+1) | 1748 | 12 | 12 (1748) | 12 | עברה |
| B_year_kind + B_leap + B_holiday_flag | I_ΔC=0 | 1748 | 12 | 12 (1748) | 12 | עברה |
| B_year_kind + B_leap + B_holiday_flag | j_{n+1} | 1748 | 12 | 12 (1748) | 12 | עברה |
| B_year_kind + B_leap + B_weekday | I_edge(n+1) | 1748 | 35 | 29 (1742) | 23 | עברה |
| B_year_kind + B_leap + B_weekday | I_ΔC=0 | 1748 | 35 | 29 (1742) | 21 | עברה |
| B_year_kind + B_leap + B_weekday | j_{n+1} | 1748 | 35 | 29 (1742) | 26 | עברה |
| B_year_kind + B_leap + cls_{n+1} | I_edge(n+1) | 1515 | 18 | 18 (1515) | 18 | עברה |
| B_year_kind + B_leap + cls_{n+1} | I_ΔC=0 | 1515 | 18 | 18 (1515) | 15 | עברה |
| B_year_kind + B_leap + cls_{n+1} | j_{n+1} | 1515 | 18 | 18 (1515) | 18 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag | I_edge(n+1) | 1748 | 76 | 74 (1746) | 58 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag | I_ΔC=0 | 1748 | 76 | 74 (1746) | 62 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag | j_{n+1} | 1748 | 76 | 74 (1746) | 73 | עברה |
| B_year_kind + B_heb_month_no + B_weekday | I_edge(n+1) | 1748 | 144 | 132 (1736) | 103 | עברה |
| B_year_kind + B_heb_month_no + B_weekday | I_ΔC=0 | 1748 | 144 | 132 (1736) | 91 | עברה |
| B_year_kind + B_heb_month_no + B_weekday | j_{n+1} | 1748 | 144 | 132 (1736) | 125 | עברה |
| B_year_kind + B_heb_month_no + cls_{n+1} | I_edge(n+1) | 1515 | 96 | 88 (1507) | 69 | עברה |
| B_year_kind + B_heb_month_no + cls_{n+1} | I_ΔC=0 | 1515 | 96 | 88 (1507) | 57 | עברה |
| B_year_kind + B_heb_month_no + cls_{n+1} | j_{n+1} | 1515 | 96 | 88 (1507) | 82 | עברה |
| B_year_kind + B_holiday_flag + B_weekday | I_edge(n+1) | 1748 | 35 | 29 (1742) | 21 | עברה |
| B_year_kind + B_holiday_flag + B_weekday | I_ΔC=0 | 1748 | 35 | 29 (1742) | 18 | עברה |
| B_year_kind + B_holiday_flag + B_weekday | j_{n+1} | 1748 | 35 | 29 (1742) | 27 | עברה |
| B_year_kind + B_holiday_flag + cls_{n+1} | I_edge(n+1) | 1515 | 17 | 17 (1515) | 16 | עברה |
| B_year_kind + B_holiday_flag + cls_{n+1} | I_ΔC=0 | 1515 | 17 | 17 (1515) | 13 | עברה |
| B_year_kind + B_holiday_flag + cls_{n+1} | j_{n+1} | 1515 | 17 | 17 (1515) | 17 | עברה |
| B_year_kind + B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 22 | 21 (1514) | 18 | עברה |
| B_year_kind + B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 22 | 21 (1514) | 13 | עברה |
| B_year_kind + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 22 | 21 (1514) | 20 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag | I_edge(n+1) | 1748 | 49 | 48 (1747) | 42 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag | I_ΔC=0 | 1748 | 49 | 48 (1747) | 43 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag | j_{n+1} | 1748 | 49 | 48 (1747) | 48 | עברה |
| B_leap + B_heb_month_no + B_weekday | I_edge(n+1) | 1748 | 98 | 94 (1744) | 73 | עברה |
| B_leap + B_heb_month_no + B_weekday | I_ΔC=0 | 1748 | 98 | 94 (1744) | 63 | עברה |
| B_leap + B_heb_month_no + B_weekday | j_{n+1} | 1748 | 98 | 94 (1744) | 87 | עברה |
| B_leap + B_heb_month_no + cls_{n+1} | I_edge(n+1) | 1515 | 64 | 61 (1512) | 46 | עברה |
| B_leap + B_heb_month_no + cls_{n+1} | I_ΔC=0 | 1515 | 64 | 61 (1512) | 37 | עברה |
| B_leap + B_heb_month_no + cls_{n+1} | j_{n+1} | 1515 | 64 | 61 (1512) | 57 | עברה |
| B_leap + B_holiday_flag + B_weekday | I_edge(n+1) | 1748 | 25 | 24 (1747) | 19 | עברה |
| B_leap + B_holiday_flag + B_weekday | I_ΔC=0 | 1748 | 25 | 24 (1747) | 15 | עברה |
| B_leap + B_holiday_flag + B_weekday | j_{n+1} | 1748 | 25 | 24 (1747) | 21 | עברה |
| B_leap + B_holiday_flag + cls_{n+1} | I_edge(n+1) | 1515 | 12 | 12 (1515) | 11 | עברה |
| B_leap + B_holiday_flag + cls_{n+1} | I_ΔC=0 | 1515 | 12 | 12 (1515) | 9 | עברה |
| B_leap + B_holiday_flag + cls_{n+1} | j_{n+1} | 1515 | 12 | 12 (1515) | 12 | עברה |
| B_leap + B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 15 | 14 (1514) | 13 | עברה |
| B_leap + B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 15 | 14 (1514) | 12 | עברה |
| B_leap + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 15 | 14 (1514) | 14 | עברה |
| B_heb_month_no + B_holiday_flag + B_weekday | I_edge(n+1) | 1748 | 88 | 83 (1743) | 64 | עברה |
| B_heb_month_no + B_holiday_flag + B_weekday | I_ΔC=0 | 1748 | 88 | 83 (1743) | 58 | עברה |
| B_heb_month_no + B_holiday_flag + B_weekday | j_{n+1} | 1748 | 88 | 83 (1743) | 77 | עברה |
| B_heb_month_no + B_holiday_flag + cls_{n+1} | I_edge(n+1) | 1515 | 58 | 53 (1510) | 42 | עברה |
| B_heb_month_no + B_holiday_flag + cls_{n+1} | I_ΔC=0 | 1515 | 58 | 53 (1510) | 38 | עברה |
| B_heb_month_no + B_holiday_flag + cls_{n+1} | j_{n+1} | 1515 | 58 | 53 (1510) | 49 | עברה |
| B_heb_month_no + B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 59 | 54 (1510) | 46 | עברה |
| B_heb_month_no + B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 59 | 54 (1510) | 40 | עברה |
| B_heb_month_no + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 59 | 54 (1510) | 51 | עברה |
| B_holiday_flag + B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 15 | 14 (1514) | 13 | עברה |
| B_holiday_flag + B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 15 | 14 (1514) | 9 | עברה |
| B_holiday_flag + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 15 | 14 (1514) | 13 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag | I_edge(n+1) | 1748 | 140 | 129 (1737) | 92 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag | I_ΔC=0 | 1748 | 140 | 129 (1737) | 94 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag | j_{n+1} | 1748 | 140 | 129 (1737) | 117 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_weekday | I_edge(n+1) | 1748 | 253 | 212 (1707) | 135 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_weekday | I_ΔC=0 | 1748 | 253 | 212 (1707) | 124 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_weekday | j_{n+1} | 1748 | 253 | 212 (1707) | 179 | עברה |
| B_year_kind + B_leap + B_heb_month_no + cls_{n+1} | I_edge(n+1) | 1515 | 168 | 132 (1479) | 89 | עברה |
| B_year_kind + B_leap + B_heb_month_no + cls_{n+1} | I_ΔC=0 | 1515 | 168 | 132 (1479) | 84 | עברה |
| B_year_kind + B_leap + B_heb_month_no + cls_{n+1} | j_{n+1} | 1515 | 168 | 132 (1479) | 117 | עברה |
| B_year_kind + B_leap + B_holiday_flag + B_weekday | I_edge(n+1) | 1748 | 59 | 46 (1735) | 35 | עברה |
| B_year_kind + B_leap + B_holiday_flag + B_weekday | I_ΔC=0 | 1748 | 59 | 46 (1735) | 33 | עברה |
| B_year_kind + B_leap + B_holiday_flag + B_weekday | j_{n+1} | 1748 | 59 | 46 (1735) | 42 | עברה |
| B_year_kind + B_leap + B_holiday_flag + cls_{n+1} | I_edge(n+1) | 1515 | 34 | 32 (1513) | 27 | עברה |
| B_year_kind + B_leap + B_holiday_flag + cls_{n+1} | I_ΔC=0 | 1515 | 34 | 32 (1513) | 21 | עברה |
| B_year_kind + B_leap + B_holiday_flag + cls_{n+1} | j_{n+1} | 1515 | 34 | 32 (1513) | 28 | עברה |
| B_year_kind + B_leap + B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 40 | 33 (1508) | 25 | עברה |
| B_year_kind + B_leap + B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 40 | 33 (1508) | 21 | עברה |
| B_year_kind + B_leap + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 40 | 33 (1508) | 30 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag + B_weekday | I_edge(n+1) | 1748 | 222 | 185 (1711) | 119 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag + B_weekday | I_ΔC=0 | 1748 | 222 | 185 (1711) | 111 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag + B_weekday | j_{n+1} | 1748 | 222 | 185 (1711) | 164 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag + cls_{n+1} | I_edge(n+1) | 1515 | 150 | 127 (1492) | 83 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag + cls_{n+1} | I_ΔC=0 | 1515 | 150 | 127 (1492) | 76 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag + cls_{n+1} | j_{n+1} | 1515 | 150 | 127 (1492) | 113 | עברה |
| B_year_kind + B_heb_month_no + B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 154 | 135 (1496) | 102 | עברה |
| B_year_kind + B_heb_month_no + B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 154 | 135 (1496) | 91 | עברה |
| B_year_kind + B_heb_month_no + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 154 | 135 (1496) | 123 | עברה |
| B_year_kind + B_holiday_flag + B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 39 | 33 (1509) | 24 | עברה |
| B_year_kind + B_holiday_flag + B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 39 | 33 (1509) | 19 | עברה |
| B_year_kind + B_holiday_flag + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 39 | 33 (1509) | 30 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag + B_weekday | I_edge(n+1) | 1748 | 155 | 142 (1735) | 98 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag + B_weekday | I_ΔC=0 | 1748 | 155 | 142 (1735) | 87 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag + B_weekday | j_{n+1} | 1748 | 155 | 142 (1735) | 119 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag + cls_{n+1} | I_edge(n+1) | 1515 | 100 | 92 (1507) | 67 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag + cls_{n+1} | I_ΔC=0 | 1515 | 100 | 92 (1507) | 56 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag + cls_{n+1} | j_{n+1} | 1515 | 100 | 92 (1507) | 84 | עברה |
| B_leap + B_heb_month_no + B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 106 | 98 (1507) | 73 | עברה |
| B_leap + B_heb_month_no + B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 106 | 98 (1507) | 61 | עברה |
| B_leap + B_heb_month_no + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 106 | 98 (1507) | 89 | עברה |
| B_leap + B_holiday_flag + B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 29 | 27 (1513) | 21 | עברה |
| B_leap + B_holiday_flag + B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 29 | 27 (1513) | 17 | עברה |
| B_leap + B_holiday_flag + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 29 | 27 (1513) | 22 | עברה |
| B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 97 | 85 (1503) | 65 | עברה |
| B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 97 | 85 (1503) | 58 | עברה |
| B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 97 | 85 (1503) | 76 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag + B_weekday | I_edge(n+1) | 1748 | 361 | 272 (1659) | 148 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag + B_weekday | I_ΔC=0 | 1748 | 361 | 272 (1659) | 140 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag + B_weekday | j_{n+1} | 1748 | 361 | 272 (1659) | 217 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag + cls_{n+1} | I_edge(n+1) | 1515 | 243 | 181 (1453) | 102 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag + cls_{n+1} | I_ΔC=0 | 1515 | 243 | 181 (1453) | 102 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag + cls_{n+1} | j_{n+1} | 1515 | 243 | 181 (1453) | 154 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 259 | 208 (1464) | 125 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 259 | 208 (1464) | 118 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 259 | 208 (1464) | 173 | עברה |
| B_year_kind + B_leap + B_holiday_flag + B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 65 | 51 (1501) | 37 | עברה |
| B_year_kind + B_leap + B_holiday_flag + B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 65 | 51 (1501) | 32 | עברה |
| B_year_kind + B_leap + B_holiday_flag + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 65 | 51 (1501) | 44 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 230 | 181 (1466) | 115 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 230 | 181 (1466) | 107 | עברה |
| B_year_kind + B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 230 | 181 (1466) | 158 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 163 | 142 (1494) | 95 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 163 | 142 (1494) | 83 | עברה |
| B_leap + B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 163 | 142 (1494) | 119 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | I_edge(n+1) | 1515 | 356 | 260 (1419) | 132 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | I_ΔC=0 | 1515 | 356 | 260 (1419) | 129 | עברה |
| B_year_kind + B_leap + B_heb_month_no + B_holiday_flag + B_weekday + cls_{n+1} | j_{n+1} | 1515 | 356 | 260 (1419) | 201 | עברה |
**הביקורות:** כולן עברו. **מפתחות עם 0 סתירות:** אין.
