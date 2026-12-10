## P1-cycle: מפתחות לוח מחזוריים
**המפתחות:** כל 63 הצירופים של (סוג שנה, מעוברת, חודש עברי, דגל מועד, יום בשבוע של n+1, ‏cls_{n+1}). אין בהם מונים רצים, ‏x_n או months_since_epoch.

**הביקורת בכל שורה:** מטרה שתולה שהיא פונקציה קבועה של המפתח, על אותם הקשרים בדיוק. היא חייבת לתת 0 סתירות.

| מפתח | מטרה | הקשרים | חוזרים (מעברים) | סותרים | ביקורת |
|---|---|---|---|---|---|
| year_kind | I_edge(n+1) | 3 | 3 (1748) | 3 | עברה |
| year_kind | I_ΔC=0 | 3 | 3 (1748) | 3 | עברה |
| year_kind | j_{n+1} | 3 | 3 (1748) | 3 | עברה |
| leap | I_edge(n+1) | 2 | 2 (1748) | 2 | עברה |
| leap | I_ΔC=0 | 2 | 2 (1748) | 2 | עברה |
| leap | j_{n+1} | 2 | 2 (1748) | 2 | עברה |
| month | I_edge(n+1) | 13 | 13 (1748) | 13 | עברה |
| month | I_ΔC=0 | 13 | 13 (1748) | 13 | עברה |
| month | j_{n+1} | 13 | 13 (1748) | 13 | עברה |
| holiday | I_edge(n+1) | 2 | 2 (1748) | 2 | עברה |
| holiday | I_ΔC=0 | 2 | 2 (1748) | 2 | עברה |
| holiday | j_{n+1} | 2 | 2 (1748) | 2 | עברה |
| weekday | I_edge(n+1) | 7 | 6 (1747) | 6 | עברה |
| weekday | I_ΔC=0 | 7 | 6 (1747) | 5 | עברה |
| weekday | j_{n+1} | 7 | 6 (1747) | 6 | עברה |
| cls | I_edge(n+1) | 3 | 3 (1748) | 3 | עברה |
| cls | I_ΔC=0 | 3 | 3 (1748) | 3 | עברה |
| cls | j_{n+1} | 3 | 3 (1748) | 3 | עברה |
| year_kind + leap | I_edge(n+1) | 6 | 6 (1748) | 6 | עברה |
| year_kind + leap | I_ΔC=0 | 6 | 6 (1748) | 6 | עברה |
| year_kind + leap | j_{n+1} | 6 | 6 (1748) | 6 | עברה |
| year_kind + month | I_edge(n+1) | 39 | 39 (1748) | 39 | עברה |
| year_kind + month | I_ΔC=0 | 39 | 39 (1748) | 39 | עברה |
| year_kind + month | j_{n+1} | 39 | 39 (1748) | 39 | עברה |
| year_kind + holiday | I_edge(n+1) | 6 | 6 (1748) | 6 | עברה |
| year_kind + holiday | I_ΔC=0 | 6 | 6 (1748) | 6 | עברה |
| year_kind + holiday | j_{n+1} | 6 | 6 (1748) | 6 | עברה |
| year_kind + weekday | I_edge(n+1) | 19 | 18 (1747) | 15 | עברה |
| year_kind + weekday | I_ΔC=0 | 19 | 18 (1747) | 12 | עברה |
| year_kind + weekday | j_{n+1} | 19 | 18 (1747) | 17 | עברה |
| year_kind + cls | I_edge(n+1) | 9 | 9 (1748) | 9 | עברה |
| year_kind + cls | I_ΔC=0 | 9 | 9 (1748) | 9 | עברה |
| year_kind + cls | j_{n+1} | 9 | 9 (1748) | 9 | עברה |
| leap + month | I_edge(n+1) | 25 | 25 (1748) | 25 | עברה |
| leap + month | I_ΔC=0 | 25 | 25 (1748) | 25 | עברה |
| leap + month | j_{n+1} | 25 | 25 (1748) | 25 | עברה |
| leap + holiday | I_edge(n+1) | 4 | 4 (1748) | 4 | עברה |
| leap + holiday | I_ΔC=0 | 4 | 4 (1748) | 4 | עברה |
| leap + holiday | j_{n+1} | 4 | 4 (1748) | 4 | עברה |
| leap + weekday | I_edge(n+1) | 13 | 12 (1747) | 11 | עברה |
| leap + weekday | I_ΔC=0 | 13 | 12 (1747) | 10 | עברה |
| leap + weekday | j_{n+1} | 13 | 12 (1747) | 12 | עברה |
| leap + cls | I_edge(n+1) | 6 | 6 (1748) | 6 | עברה |
| leap + cls | I_ΔC=0 | 6 | 6 (1748) | 6 | עברה |
| leap + cls | j_{n+1} | 6 | 6 (1748) | 6 | עברה |
| month + holiday | I_edge(n+1) | 26 | 26 (1748) | 23 | עברה |
| month + holiday | I_ΔC=0 | 26 | 26 (1748) | 26 | עברה |
| month + holiday | j_{n+1} | 26 | 26 (1748) | 26 | עברה |
| month + weekday | I_edge(n+1) | 52 | 49 (1745) | 43 | עברה |
| month + weekday | I_ΔC=0 | 52 | 49 (1745) | 38 | עברה |
| month + weekday | j_{n+1} | 52 | 49 (1745) | 49 | עברה |
| month + cls | I_edge(n+1) | 34 | 33 (1747) | 29 | עברה |
| month + cls | I_ΔC=0 | 34 | 33 (1747) | 25 | עברה |
| month + cls | j_{n+1} | 34 | 33 (1747) | 31 | עברה |
| holiday + weekday | I_edge(n+1) | 13 | 12 (1747) | 12 | עברה |
| holiday + weekday | I_ΔC=0 | 13 | 12 (1747) | 8 | עברה |
| holiday + weekday | j_{n+1} | 13 | 12 (1747) | 12 | עברה |
| holiday + cls | I_edge(n+1) | 6 | 6 (1748) | 6 | עברה |
| holiday + cls | I_ΔC=0 | 6 | 6 (1748) | 5 | עברה |
| holiday + cls | j_{n+1} | 6 | 6 (1748) | 6 | עברה |
| weekday + cls | I_edge(n+1) | 8 | 7 (1747) | 7 | עברה |
| weekday + cls | I_ΔC=0 | 8 | 7 (1747) | 6 | עברה |
| weekday + cls | j_{n+1} | 8 | 7 (1747) | 7 | עברה |
| year_kind + leap + month | I_edge(n+1) | 75 | 75 (1748) | 69 | עברה |
| year_kind + leap + month | I_ΔC=0 | 75 | 75 (1748) | 70 | עברה |
| year_kind + leap + month | j_{n+1} | 75 | 75 (1748) | 73 | עברה |
| year_kind + leap + holiday | I_edge(n+1) | 12 | 12 (1748) | 12 | עברה |
| year_kind + leap + holiday | I_ΔC=0 | 12 | 12 (1748) | 12 | עברה |
| year_kind + leap + holiday | j_{n+1} | 12 | 12 (1748) | 12 | עברה |
| year_kind + leap + weekday | I_edge(n+1) | 35 | 29 (1742) | 23 | עברה |
| year_kind + leap + weekday | I_ΔC=0 | 35 | 29 (1742) | 21 | עברה |
| year_kind + leap + weekday | j_{n+1} | 35 | 29 (1742) | 26 | עברה |
| year_kind + leap + cls | I_edge(n+1) | 18 | 18 (1748) | 18 | עברה |
| year_kind + leap + cls | I_ΔC=0 | 18 | 18 (1748) | 15 | עברה |
| year_kind + leap + cls | j_{n+1} | 18 | 18 (1748) | 18 | עברה |
| year_kind + month + holiday | I_edge(n+1) | 76 | 74 (1746) | 58 | עברה |
| year_kind + month + holiday | I_ΔC=0 | 76 | 74 (1746) | 62 | עברה |
| year_kind + month + holiday | j_{n+1} | 76 | 74 (1746) | 73 | עברה |
| year_kind + month + weekday | I_edge(n+1) | 144 | 132 (1736) | 103 | עברה |
| year_kind + month + weekday | I_ΔC=0 | 144 | 132 (1736) | 91 | עברה |
| year_kind + month + weekday | j_{n+1} | 144 | 132 (1736) | 125 | עברה |
| year_kind + month + cls | I_edge(n+1) | 96 | 88 (1740) | 69 | עברה |
| year_kind + month + cls | I_ΔC=0 | 96 | 88 (1740) | 57 | עברה |
| year_kind + month + cls | j_{n+1} | 96 | 88 (1740) | 82 | עברה |
| year_kind + holiday + weekday | I_edge(n+1) | 35 | 29 (1742) | 21 | עברה |
| year_kind + holiday + weekday | I_ΔC=0 | 35 | 29 (1742) | 18 | עברה |
| year_kind + holiday + weekday | j_{n+1} | 35 | 29 (1742) | 27 | עברה |
| year_kind + holiday + cls | I_edge(n+1) | 17 | 17 (1748) | 16 | עברה |
| year_kind + holiday + cls | I_ΔC=0 | 17 | 17 (1748) | 13 | עברה |
| year_kind + holiday + cls | j_{n+1} | 17 | 17 (1748) | 17 | עברה |
| year_kind + weekday + cls | I_edge(n+1) | 22 | 21 (1747) | 18 | עברה |
| year_kind + weekday + cls | I_ΔC=0 | 22 | 21 (1747) | 13 | עברה |
| year_kind + weekday + cls | j_{n+1} | 22 | 21 (1747) | 20 | עברה |
| leap + month + holiday | I_edge(n+1) | 49 | 48 (1747) | 42 | עברה |
| leap + month + holiday | I_ΔC=0 | 49 | 48 (1747) | 43 | עברה |
| leap + month + holiday | j_{n+1} | 49 | 48 (1747) | 48 | עברה |
| leap + month + weekday | I_edge(n+1) | 98 | 94 (1744) | 73 | עברה |
| leap + month + weekday | I_ΔC=0 | 98 | 94 (1744) | 63 | עברה |
| leap + month + weekday | j_{n+1} | 98 | 94 (1744) | 87 | עברה |
| leap + month + cls | I_edge(n+1) | 64 | 61 (1745) | 46 | עברה |
| leap + month + cls | I_ΔC=0 | 64 | 61 (1745) | 37 | עברה |
| leap + month + cls | j_{n+1} | 64 | 61 (1745) | 57 | עברה |
| leap + holiday + weekday | I_edge(n+1) | 25 | 24 (1747) | 19 | עברה |
| leap + holiday + weekday | I_ΔC=0 | 25 | 24 (1747) | 15 | עברה |
| leap + holiday + weekday | j_{n+1} | 25 | 24 (1747) | 21 | עברה |
| leap + holiday + cls | I_edge(n+1) | 12 | 12 (1748) | 11 | עברה |
| leap + holiday + cls | I_ΔC=0 | 12 | 12 (1748) | 9 | עברה |
| leap + holiday + cls | j_{n+1} | 12 | 12 (1748) | 12 | עברה |
| leap + weekday + cls | I_edge(n+1) | 15 | 14 (1747) | 13 | עברה |
| leap + weekday + cls | I_ΔC=0 | 15 | 14 (1747) | 12 | עברה |
| leap + weekday + cls | j_{n+1} | 15 | 14 (1747) | 14 | עברה |
| month + holiday + weekday | I_edge(n+1) | 88 | 83 (1743) | 64 | עברה |
| month + holiday + weekday | I_ΔC=0 | 88 | 83 (1743) | 58 | עברה |
| month + holiday + weekday | j_{n+1} | 88 | 83 (1743) | 77 | עברה |
| month + holiday + cls | I_edge(n+1) | 58 | 53 (1743) | 42 | עברה |
| month + holiday + cls | I_ΔC=0 | 58 | 53 (1743) | 38 | עברה |
| month + holiday + cls | j_{n+1} | 58 | 53 (1743) | 49 | עברה |
| month + weekday + cls | I_edge(n+1) | 59 | 54 (1743) | 46 | עברה |
| month + weekday + cls | I_ΔC=0 | 59 | 54 (1743) | 40 | עברה |
| month + weekday + cls | j_{n+1} | 59 | 54 (1743) | 51 | עברה |
| holiday + weekday + cls | I_edge(n+1) | 15 | 14 (1747) | 13 | עברה |
| holiday + weekday + cls | I_ΔC=0 | 15 | 14 (1747) | 9 | עברה |
| holiday + weekday + cls | j_{n+1} | 15 | 14 (1747) | 13 | עברה |
| year_kind + leap + month + holiday | I_edge(n+1) | 140 | 129 (1737) | 92 | עברה |
| year_kind + leap + month + holiday | I_ΔC=0 | 140 | 129 (1737) | 94 | עברה |
| year_kind + leap + month + holiday | j_{n+1} | 140 | 129 (1737) | 117 | עברה |
| year_kind + leap + month + weekday | I_edge(n+1) | 253 | 212 (1707) | 135 | עברה |
| year_kind + leap + month + weekday | I_ΔC=0 | 253 | 212 (1707) | 124 | עברה |
| year_kind + leap + month + weekday | j_{n+1} | 253 | 212 (1707) | 179 | עברה |
| year_kind + leap + month + cls | I_edge(n+1) | 170 | 134 (1712) | 94 | עברה |
| year_kind + leap + month + cls | I_ΔC=0 | 170 | 134 (1712) | 86 | עברה |
| year_kind + leap + month + cls | j_{n+1} | 170 | 134 (1712) | 119 | עברה |
| year_kind + leap + holiday + weekday | I_edge(n+1) | 59 | 46 (1735) | 35 | עברה |
| year_kind + leap + holiday + weekday | I_ΔC=0 | 59 | 46 (1735) | 33 | עברה |
| year_kind + leap + holiday + weekday | j_{n+1} | 59 | 46 (1735) | 42 | עברה |
| year_kind + leap + holiday + cls | I_edge(n+1) | 34 | 32 (1746) | 27 | עברה |
| year_kind + leap + holiday + cls | I_ΔC=0 | 34 | 32 (1746) | 21 | עברה |
| year_kind + leap + holiday + cls | j_{n+1} | 34 | 32 (1746) | 28 | עברה |
| year_kind + leap + weekday + cls | I_edge(n+1) | 40 | 33 (1741) | 25 | עברה |
| year_kind + leap + weekday + cls | I_ΔC=0 | 40 | 33 (1741) | 21 | עברה |
| year_kind + leap + weekday + cls | j_{n+1} | 40 | 33 (1741) | 30 | עברה |
| year_kind + month + holiday + weekday | I_edge(n+1) | 222 | 185 (1711) | 119 | עברה |
| year_kind + month + holiday + weekday | I_ΔC=0 | 222 | 185 (1711) | 111 | עברה |
| year_kind + month + holiday + weekday | j_{n+1} | 222 | 185 (1711) | 164 | עברה |
| year_kind + month + holiday + cls | I_edge(n+1) | 151 | 127 (1724) | 84 | עברה |
| year_kind + month + holiday + cls | I_ΔC=0 | 151 | 127 (1724) | 78 | עברה |
| year_kind + month + holiday + cls | j_{n+1} | 151 | 127 (1724) | 115 | עברה |
| year_kind + month + weekday + cls | I_edge(n+1) | 154 | 135 (1729) | 105 | עברה |
| year_kind + month + weekday + cls | I_ΔC=0 | 154 | 135 (1729) | 91 | עברה |
| year_kind + month + weekday + cls | j_{n+1} | 154 | 135 (1729) | 123 | עברה |
| year_kind + holiday + weekday + cls | I_edge(n+1) | 39 | 33 (1742) | 24 | עברה |
| year_kind + holiday + weekday + cls | I_ΔC=0 | 39 | 33 (1742) | 19 | עברה |
| year_kind + holiday + weekday + cls | j_{n+1} | 39 | 33 (1742) | 30 | עברה |
| leap + month + holiday + weekday | I_edge(n+1) | 155 | 142 (1735) | 98 | עברה |
| leap + month + holiday + weekday | I_ΔC=0 | 155 | 142 (1735) | 87 | עברה |
| leap + month + holiday + weekday | j_{n+1} | 155 | 142 (1735) | 119 | עברה |
| leap + month + holiday + cls | I_edge(n+1) | 100 | 92 (1740) | 67 | עברה |
| leap + month + holiday + cls | I_ΔC=0 | 100 | 92 (1740) | 56 | עברה |
| leap + month + holiday + cls | j_{n+1} | 100 | 92 (1740) | 84 | עברה |
| leap + month + weekday + cls | I_edge(n+1) | 106 | 98 (1740) | 73 | עברה |
| leap + month + weekday + cls | I_ΔC=0 | 106 | 98 (1740) | 63 | עברה |
| leap + month + weekday + cls | j_{n+1} | 106 | 98 (1740) | 89 | עברה |
| leap + holiday + weekday + cls | I_edge(n+1) | 29 | 27 (1746) | 21 | עברה |
| leap + holiday + weekday + cls | I_ΔC=0 | 29 | 27 (1746) | 17 | עברה |
| leap + holiday + weekday + cls | j_{n+1} | 29 | 27 (1746) | 22 | עברה |
| month + holiday + weekday + cls | I_edge(n+1) | 97 | 86 (1737) | 65 | עברה |
| month + holiday + weekday + cls | I_ΔC=0 | 97 | 86 (1737) | 59 | עברה |
| month + holiday + weekday + cls | j_{n+1} | 97 | 86 (1737) | 76 | עברה |
| year_kind + leap + month + holiday + weekday | I_edge(n+1) | 361 | 272 (1659) | 148 | עברה |
| year_kind + leap + month + holiday + weekday | I_ΔC=0 | 361 | 272 (1659) | 140 | עברה |
| year_kind + leap + month + holiday + weekday | j_{n+1} | 361 | 272 (1659) | 217 | עברה |
| year_kind + leap + month + holiday + cls | I_edge(n+1) | 249 | 185 (1684) | 108 | עברה |
| year_kind + leap + month + holiday + cls | I_ΔC=0 | 249 | 185 (1684) | 108 | עברה |
| year_kind + leap + month + holiday + cls | j_{n+1} | 249 | 185 (1684) | 158 | עברה |
| year_kind + leap + month + weekday + cls | I_edge(n+1) | 261 | 211 (1698) | 134 | עברה |
| year_kind + leap + month + weekday + cls | I_ΔC=0 | 261 | 211 (1698) | 124 | עברה |
| year_kind + leap + month + weekday + cls | j_{n+1} | 261 | 211 (1698) | 177 | עברה |
| year_kind + leap + holiday + weekday + cls | I_edge(n+1) | 65 | 51 (1734) | 37 | עברה |
| year_kind + leap + holiday + weekday + cls | I_ΔC=0 | 65 | 51 (1734) | 33 | עברה |
| year_kind + leap + holiday + weekday + cls | j_{n+1} | 65 | 51 (1734) | 44 | עברה |
| year_kind + month + holiday + weekday + cls | I_edge(n+1) | 232 | 185 (1701) | 120 | עברה |
| year_kind + month + holiday + weekday + cls | I_ΔC=0 | 232 | 185 (1701) | 110 | עברה |
| year_kind + month + holiday + weekday + cls | j_{n+1} | 232 | 185 (1701) | 161 | עברה |
| leap + month + holiday + weekday + cls | I_edge(n+1) | 163 | 144 (1729) | 98 | עברה |
| leap + month + holiday + weekday + cls | I_ΔC=0 | 163 | 144 (1729) | 87 | עברה |
| leap + month + holiday + weekday + cls | j_{n+1} | 163 | 144 (1729) | 119 | עברה |
| year_kind + leap + month + holiday + weekday + cls | I_edge(n+1) | 367 | 269 (1650) | 147 | עברה |
| year_kind + leap + month + holiday + weekday + cls | I_ΔC=0 | 367 | 269 (1650) | 140 | עברה |
| year_kind + leap + month + holiday + weekday + cls | j_{n+1} | 367 | 269 (1650) | 214 | עברה |

**ביקורות:** כולן עברו.
**מפתחות עם 0 סתירות, כשיש לפחות הקשר חוזר אחד:** אין.
