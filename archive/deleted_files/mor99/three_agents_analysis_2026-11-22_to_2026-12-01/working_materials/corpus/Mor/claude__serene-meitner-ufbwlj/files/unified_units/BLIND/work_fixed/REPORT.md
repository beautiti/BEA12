# Blind replication report (S11)

Definition checks (all expected counts reproduced: yes). |D|=16273488, |S|=10898616, |D_bounded|=16211398, image in S=10855528, edge=294, nominal=1283, cls={'regular': 1517, 'replaced': 88, 'added': 144}, regimes={'TUE': 760, 'SAT': 756, 'SHIFTED_OTHER': 232}, train/test=1400/348, dC=0: 232, mod-7 invariant violations=0, colex z mismatches=0.

## (1) Planted controls

| sub-module | control | result |
|---|---|---|
| P3-ext.1 | LCG M=2,324,784; TUE (a1,c1)=(1567631,12345), others (a2,c2)=(69073,298399) | PASS: g=M in TUE/SAT/SO/non-TUE, unique (a,c) recovered |
| P3-ext.2 | QCG M=16,211,383; TUE(3,5,7) SAT(11,13,17) SO(19,23,29) | PASS: G2=32422766 (=2*M), only consistent divisor > max z is M, coefficients unique |
| P3-ext.3 | Xorshift24 (7,9,8) and LFSR24 (x^24+x^23+x^22+x^17+1) | PASS: matrices recovered exactly; BM lane LCM = minpoly(L): xorshift x^24+x^20+x^19+x^17+x^16+x^15+x^13+x^9+x^5+x^4+x^3+x^2+1; LFSR x^24+x^7+x^2+x+1 (reciprocal of tap polynomial) |
| P2-fiber | planted chain TUE->rule 9, SAT->rule 8, SO->rule 12 | PASS: planted rule 100% correct train+test in each regime |
| P1-cycle | planted target = fixed hash of key, same contexts, 189 rows | PASS: 0 contradictions on all rows |

## (2) S11 results

max z = 16271725

### P3-ext.1 LCG

| regime | pairs | quads | g | divisors > max z | consistent M |
|---|---|---|---|---|---|
| TUE | 760 | 757 | 1 | 0 | none |
| SAT | 756 | 753 | 1 | 0 | none |
| SHIFTED_OTHER | 232 | 229 | 1 | 0 | none |
| all | 1748 | 1745 | 1 | 0 | none |
| cls_regular | 1283 | 1280 | 1 | 0 | none |
| cls_added | 144 | 141 | 1 | 0 | none |
| cls_replaced | 88 | 85 | 1 | 0 | none |

### P3-ext.2 QCG

| regime | quads | G2 | consistent M > max z | mod 2 | mod 4 | mod 8 | mod 16 | mod 3 | mod 7 | mod 49 | mod 11 | mod 17 | mod 37 | mod 613 | mod 1889 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TUE | 5000 | 2 | none | no | no | no | no | no | no | no | no | no | no | no | no |
| SAT | 5000 | 2 | none | no | no | no | no | no | no | no | no | no | no | no | no |
| SHIFTED_OTHER | 229 | 2 | none | no | no | no | no | no | no | no | no | no | no | no | no |
| all | 1745 | 2 | none | no | no | no | no | no | no | no | no | no | no | no | no |
| cls_regular | 1280 | 2 | none | no | no | no | no | no | no | no | no | no | no | no | no |
| cls_added | 141 | 2 | none | no | no | no | no | no | no | no | no | no | no | no | no |
| cls_replaced | 85 | 2 | none | no | no | no | no | no | no | no | no | no | no | no | no |

### P3-ext.3 GF(2)

BM linear complexities of the 24 bit lanes (bit 0..23): [873, 874, 875, 877, 875, 874, 875, 875, 872, 875, 872, 874, 875, 875, 874, 875, 875, 875, 873, 876, 874, 875, 876, 874] (LCM degree 20923; random-sequence expectation ~875).

| regime | n | rank[v_t] | rank[v_t|v_t+1] | L exists |
|---|---|---|---|---|
| TUE | 760 | 24 | 48 | False |
| SAT | 756 | 24 | 48 | False |
| SHIFTED_OTHER | 232 | 24 | 48 | False |
| all | 1748 | 24 | 48 | False |
| cls_regular | 1283 | 24 | 48 | False |
| cls_added | 144 | 24 | 48 | False |
| cls_replaced | 88 | 24 | 48 | False |

### P2-fiber

f_valid distribution: edge {'1': 294}; interior {'4': 1454}. Domain (f_valid>=2) = 1454 transitions (train 1166, test 288); actual record in valid fiber on all 1454. Note: condition (iii) is identically true (z = 7r + C - 1), D_bounded removes 4,362 of the 10,472 raw fiber candidates (mostly via R >= C), after which j<=3 removes nothing more (R >= C implies j <= 3); every interior record keeps exactly 4 of its 7 candidates. Rules 2, 5 and 11 make identical choices on every transition (tied best).

Cells: correct/undecided/total (train ; test).

| rule | TUE | SAT | SHIFTED_OTHER | all | cls_regular | cls_added | cls_replaced |
|---|---|---|---|---|---|---|---|
| 1 | 12/0/507 ; 0/0/120 | 8/0/517 ; 1/0/123 | 1/0/142 ; 0/0/45 | 21/0/1166 ; 1/0/288 | 17/0/877 ; 1/0/192 | 0/0/87 ; 0/0/28 | 1/0/55 ; 0/0/17 |
| 2 | 299/0/507 ; 67/0/120 | 325/0/517 ; 74/0/123 | 94/0/142 ; 25/0/45 | 718/0/1166 ; 166/0/288 | 531/0/877 ; 110/0/192 | 60/0/87 ; 15/0/28 | 34/0/55 ; 10/0/17 |
| 3 | 106/27/507 ; 28/9/120 | 119/30/517 ; 21/3/123 | 36/5/142 ; 10/2/45 | 261/62/1166 ; 59/14/288 | 186/48/877 ; 42/8/192 | 22/3/87 ; 6/1/28 | 14/2/55 ; 4/1/17 |
| 4 | 0/504/507 ; 0/119/120 | 1/516/517 ; 0/122/123 | 0/141/142 ; 0/45/45 | 1/1161/1166 ; 0/286/288 | 1/873/877 ; 0/190/192 | 0/86/87 ; 0/28/28 | 0/55/55 ; 0/17/17 |
| 5 | 299/0/507 ; 67/0/120 | 325/0/517 ; 74/0/123 | 94/0/142 ; 25/0/45 | 718/0/1166 ; 166/0/288 | 531/0/877 ; 110/0/192 | 60/0/87 ; 15/0/28 | 34/0/55 ; 10/0/17 |
| 6 | 274/37/507 ; 66/10/120 | 311/40/517 ; 70/5/123 | 71/10/142 ; 22/7/45 | 656/87/1166 ; 158/22/288 | 500/61/877 ; 102/14/192 | 45/9/87 ; 18/5/28 | 26/1/55 ; 4/2/17 |
| 7 | 110/0/507 ; 29/0/120 | 126/0/517 ; 21/0/123 | 36/0/142 ; 10/0/45 | 272/0/1166 ; 60/0/288 | 194/0/877 ; 43/0/192 | 22/0/87 ; 6/0/28 | 14/0/55 ; 4/0/17 |
| 8 | 115/0/507 ; 32/0/120 | 131/0/517 ; 21/0/123 | 37/0/142 ; 11/0/45 | 283/0/1166 ; 64/0/288 | 203/0/877 ; 45/0/192 | 23/0/87 ; 7/0/28 | 14/0/55 ; 4/0/17 |
| 9 | 18/0/507 ; 2/0/120 | 13/0/517 ; 2/0/123 | 2/0/142 ; 0/0/45 | 33/0/1166 ; 4/0/288 | 27/0/877 ; 4/0/192 | 1/0/87 ; 0/0/28 | 1/0/55 ; 0/0/17 |
| 10 | 259/0/507 ; 70/0/120 | 297/0/517 ; 67/0/123 | 87/0/142 ; 28/0/45 | 643/0/1166 ; 165/0/288 | 467/0/877 ; 110/0/192 | 55/0/87 ; 17/0/28 | 32/0/55 ; 11/0/17 |
| 11 | 299/0/507 ; 67/0/120 | 325/0/517 ; 74/0/123 | 94/0/142 ; 25/0/45 | 718/0/1166 ; 166/0/288 | 531/0/877 ; 110/0/192 | 60/0/87 ; 15/0/28 | 34/0/55 ; 10/0/17 |
| 12 | 288/0/507 ; 68/0/120 | 321/0/517 ; 71/0/123 | 75/0/142 ; 23/0/45 | 684/0/1166 ; 162/0/288 | 520/0/877 ; 104/0/192 | 49/0/87 ; 19/0/28 | 26/0/55 ; 4/0/17 |

Best rule per regime:

- TUE: rule 2, 366/627 correct (train 299/507, test 67/120), zero-contradiction: False
- SAT: rule 2, 399/640 correct (train 325/517, test 74/123), zero-contradiction: False
- SHIFTED_OTHER: rule 2, 119/187 correct (train 94/142, test 25/45), zero-contradiction: False
- all: rule 2, 884/1454 correct (train 718/1166, test 166/288), zero-contradiction: False
- cls_regular: rule 2, 641/1069 correct (train 531/877, test 110/192), zero-contradiction: False
- cls_added: rule 2, 75/115 correct (train 60/87, test 15/28), zero-contradiction: False
- cls_replaced: rule 2, 44/72 correct (train 34/55, test 10/17), zero-contradiction: False

### P1-cycle

Rows (63 keys x 3 targets): #contexts / #repeated contexts (transitions covered) / #contradictory. Rows with 0 contradictions: 0.

| key | n | I_edge | I[dC=0] | j |
|---|---|---|---|---|
| year_kind | 1748 | 3 / 3 (1748) / 3 | 3 / 3 (1748) / 3 | 3 / 3 (1748) / 3 |
| leap | 1748 | 2 / 2 (1748) / 2 | 2 / 2 (1748) / 2 | 2 / 2 (1748) / 2 |
| month | 1748 | 13 / 13 (1748) / 13 | 13 / 13 (1748) / 13 | 13 / 13 (1748) / 13 |
| holiday | 1748 | 2 / 2 (1748) / 2 | 2 / 2 (1748) / 2 | 2 / 2 (1748) / 2 |
| weekday | 1748 | 7 / 6 (1747) / 6 | 7 / 6 (1747) / 5 | 7 / 6 (1747) / 6 |
| cls | 1515 | 3 / 3 (1515) / 3 | 3 / 3 (1515) / 3 | 3 / 3 (1515) / 3 |
| year_kind+leap | 1748 | 6 / 6 (1748) / 6 | 6 / 6 (1748) / 6 | 6 / 6 (1748) / 6 |
| year_kind+month | 1748 | 39 / 39 (1748) / 39 | 39 / 39 (1748) / 39 | 39 / 39 (1748) / 39 |
| year_kind+holiday | 1748 | 6 / 6 (1748) / 6 | 6 / 6 (1748) / 6 | 6 / 6 (1748) / 6 |
| year_kind+weekday | 1748 | 19 / 18 (1747) / 15 | 19 / 18 (1747) / 12 | 19 / 18 (1747) / 17 |
| year_kind+cls | 1515 | 9 / 9 (1515) / 9 | 9 / 9 (1515) / 9 | 9 / 9 (1515) / 9 |
| leap+month | 1748 | 25 / 25 (1748) / 25 | 25 / 25 (1748) / 25 | 25 / 25 (1748) / 25 |
| leap+holiday | 1748 | 4 / 4 (1748) / 4 | 4 / 4 (1748) / 4 | 4 / 4 (1748) / 4 |
| leap+weekday | 1748 | 13 / 12 (1747) / 11 | 13 / 12 (1747) / 10 | 13 / 12 (1747) / 12 |
| leap+cls | 1515 | 6 / 6 (1515) / 6 | 6 / 6 (1515) / 6 | 6 / 6 (1515) / 6 |
| month+holiday | 1748 | 26 / 26 (1748) / 23 | 26 / 26 (1748) / 26 | 26 / 26 (1748) / 26 |
| month+weekday | 1748 | 52 / 49 (1745) / 43 | 52 / 49 (1745) / 38 | 52 / 49 (1745) / 49 |
| month+cls | 1515 | 34 / 33 (1514) / 29 | 34 / 33 (1514) / 25 | 34 / 33 (1514) / 31 |
| holiday+weekday | 1748 | 13 / 12 (1747) / 12 | 13 / 12 (1747) / 8 | 13 / 12 (1747) / 12 |
| holiday+cls | 1515 | 6 / 6 (1515) / 6 | 6 / 6 (1515) / 5 | 6 / 6 (1515) / 6 |
| weekday+cls | 1515 | 8 / 7 (1514) / 7 | 8 / 7 (1514) / 6 | 8 / 7 (1514) / 7 |
| year_kind+leap+month | 1748 | 75 / 75 (1748) / 69 | 75 / 75 (1748) / 70 | 75 / 75 (1748) / 73 |
| year_kind+leap+holiday | 1748 | 12 / 12 (1748) / 12 | 12 / 12 (1748) / 12 | 12 / 12 (1748) / 12 |
| year_kind+leap+weekday | 1748 | 35 / 29 (1742) / 23 | 35 / 29 (1742) / 21 | 35 / 29 (1742) / 26 |
| year_kind+leap+cls | 1515 | 18 / 18 (1515) / 18 | 18 / 18 (1515) / 15 | 18 / 18 (1515) / 18 |
| year_kind+month+holiday | 1748 | 76 / 74 (1746) / 58 | 76 / 74 (1746) / 62 | 76 / 74 (1746) / 73 |
| year_kind+month+weekday | 1748 | 144 / 132 (1736) / 103 | 144 / 132 (1736) / 91 | 144 / 132 (1736) / 125 |
| year_kind+month+cls | 1515 | 96 / 88 (1507) / 69 | 96 / 88 (1507) / 57 | 96 / 88 (1507) / 82 |
| year_kind+holiday+weekday | 1748 | 35 / 29 (1742) / 21 | 35 / 29 (1742) / 18 | 35 / 29 (1742) / 27 |
| year_kind+holiday+cls | 1515 | 17 / 17 (1515) / 16 | 17 / 17 (1515) / 13 | 17 / 17 (1515) / 17 |
| year_kind+weekday+cls | 1515 | 22 / 21 (1514) / 18 | 22 / 21 (1514) / 13 | 22 / 21 (1514) / 20 |
| leap+month+holiday | 1748 | 49 / 48 (1747) / 42 | 49 / 48 (1747) / 43 | 49 / 48 (1747) / 48 |
| leap+month+weekday | 1748 | 98 / 94 (1744) / 73 | 98 / 94 (1744) / 63 | 98 / 94 (1744) / 87 |
| leap+month+cls | 1515 | 64 / 61 (1512) / 46 | 64 / 61 (1512) / 37 | 64 / 61 (1512) / 57 |
| leap+holiday+weekday | 1748 | 25 / 24 (1747) / 19 | 25 / 24 (1747) / 15 | 25 / 24 (1747) / 21 |
| leap+holiday+cls | 1515 | 12 / 12 (1515) / 11 | 12 / 12 (1515) / 9 | 12 / 12 (1515) / 12 |
| leap+weekday+cls | 1515 | 15 / 14 (1514) / 13 | 15 / 14 (1514) / 12 | 15 / 14 (1514) / 14 |
| month+holiday+weekday | 1748 | 88 / 83 (1743) / 64 | 88 / 83 (1743) / 58 | 88 / 83 (1743) / 77 |
| month+holiday+cls | 1515 | 58 / 53 (1510) / 42 | 58 / 53 (1510) / 38 | 58 / 53 (1510) / 49 |
| month+weekday+cls | 1515 | 59 / 54 (1510) / 46 | 59 / 54 (1510) / 40 | 59 / 54 (1510) / 51 |
| holiday+weekday+cls | 1515 | 15 / 14 (1514) / 13 | 15 / 14 (1514) / 9 | 15 / 14 (1514) / 13 |
| year_kind+leap+month+holiday | 1748 | 140 / 129 (1737) / 92 | 140 / 129 (1737) / 94 | 140 / 129 (1737) / 117 |
| year_kind+leap+month+weekday | 1748 | 253 / 212 (1707) / 135 | 253 / 212 (1707) / 124 | 253 / 212 (1707) / 179 |
| year_kind+leap+month+cls | 1515 | 168 / 132 (1479) / 89 | 168 / 132 (1479) / 84 | 168 / 132 (1479) / 117 |
| year_kind+leap+holiday+weekday | 1748 | 59 / 46 (1735) / 35 | 59 / 46 (1735) / 33 | 59 / 46 (1735) / 42 |
| year_kind+leap+holiday+cls | 1515 | 34 / 32 (1513) / 27 | 34 / 32 (1513) / 21 | 34 / 32 (1513) / 28 |
| year_kind+leap+weekday+cls | 1515 | 40 / 33 (1508) / 25 | 40 / 33 (1508) / 21 | 40 / 33 (1508) / 30 |
| year_kind+month+holiday+weekday | 1748 | 222 / 185 (1711) / 119 | 222 / 185 (1711) / 111 | 222 / 185 (1711) / 164 |
| year_kind+month+holiday+cls | 1515 | 150 / 127 (1492) / 83 | 150 / 127 (1492) / 76 | 150 / 127 (1492) / 113 |
| year_kind+month+weekday+cls | 1515 | 154 / 135 (1496) / 102 | 154 / 135 (1496) / 91 | 154 / 135 (1496) / 123 |
| year_kind+holiday+weekday+cls | 1515 | 39 / 33 (1509) / 24 | 39 / 33 (1509) / 19 | 39 / 33 (1509) / 30 |
| leap+month+holiday+weekday | 1748 | 155 / 142 (1735) / 98 | 155 / 142 (1735) / 87 | 155 / 142 (1735) / 119 |
| leap+month+holiday+cls | 1515 | 100 / 92 (1507) / 67 | 100 / 92 (1507) / 56 | 100 / 92 (1507) / 84 |
| leap+month+weekday+cls | 1515 | 106 / 98 (1507) / 73 | 106 / 98 (1507) / 61 | 106 / 98 (1507) / 89 |
| leap+holiday+weekday+cls | 1515 | 29 / 27 (1513) / 21 | 29 / 27 (1513) / 17 | 29 / 27 (1513) / 22 |
| month+holiday+weekday+cls | 1515 | 97 / 85 (1503) / 65 | 97 / 85 (1503) / 58 | 97 / 85 (1503) / 76 |
| year_kind+leap+month+holiday+weekday | 1748 | 361 / 272 (1659) / 148 | 361 / 272 (1659) / 140 | 361 / 272 (1659) / 217 |
| year_kind+leap+month+holiday+cls | 1515 | 243 / 181 (1453) / 102 | 243 / 181 (1453) / 102 | 243 / 181 (1453) / 154 |
| year_kind+leap+month+weekday+cls | 1515 | 259 / 208 (1464) / 125 | 259 / 208 (1464) / 118 | 259 / 208 (1464) / 173 |
| year_kind+leap+holiday+weekday+cls | 1515 | 65 / 51 (1501) / 37 | 65 / 51 (1501) / 32 | 65 / 51 (1501) / 44 |
| year_kind+month+holiday+weekday+cls | 1515 | 230 / 181 (1466) / 115 | 230 / 181 (1466) / 107 | 230 / 181 (1466) / 158 |
| leap+month+holiday+weekday+cls | 1515 | 163 / 142 (1494) / 95 | 163 / 142 (1494) / 83 | 163 / 142 (1494) / 119 |
| year_kind+leap+month+holiday+weekday+cls | 1515 | 356 / 260 (1419) / 132 | 356 / 260 (1419) / 129 | 356 / 260 (1419) / 201 |

## (3) Epistemic decision

All planted controls pass 100% (P3-ext.1, P3-ext.2, P3-ext.3, P2-fiber, P1-cycle), and every S11 check fails: no LCG modulus (g = 1 in every regime), no QCG modulus (G2 = 2 in every regime; the QCG system is unsolvable modulo every one of 2, 4, 8, 16, 3, 7, 49, 11, 17, 37, 613, 1889 in every regime), no GF(2)-linear map (rank[v_t|v_t+1] = 48 > rank[v_t] = 24 in every regime; lane BM complexities 872-877 ~ n/2), no visible fiber rule with zero contradictions (best: rule 2 "max z'" at ~61%), and no calendar key (P1) with zero contradictions (0 of 189 rows). Therefore the family of low-degree generators (affine, quadratic congruential, GF(2)-linear on the 24 bits of z) and of visible fiber-selection rules is closed for S11: given 1,749 observations without access to the hidden internal state of the generator (register/seed wider than the 24 bits of z_n), the decidability boundary of reconstructing the full mechanism from the observed series alone has been crossed.
