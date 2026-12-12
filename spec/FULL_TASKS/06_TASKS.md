# 06 · משימות אימות על הנתונים הגולמיים

משימה לכל שורה ייחודית שנושאת ערך, נוסחה או פונקציה. **F** = נוסחה/פונקציה לאמת; **V** = ערך לחשב מחדש. הערך הצפוי הוא השורה עצמה, מילה במילה. קריטריון: שוויון מדויק. מקור = הקובץ שבכותרת המקטע שבו השורה מופיעה.

נתון גולמי: 4,558 הרשומות (`jspreadsheet.xlsx`), ומתוכן 1,749 של GMR11. שורות כפולות בטקסט מפנות למשימה של המופע הראשון (ראו 01_LINES, סימן `=L####`).

## N0 · המכונה: הגדרה וביטוי קצר — 19 משימות (0 מוחרגות)

**שיטה:** לבנות את רכיב המכונה מהגדרת הבעלים (נספח 02) ולהריץ אותו על 1,749 רשומות GMR11 ועל 4,558: שחזור מילה במילה של רצף המצבים, או סימון הצעד הראשון שבו נכשל

```text
N0-F0001 · L2763 · B52 · F · לביצוע · מקור: —
    צפוי: השקולה למתמר Mealy (P-001; ‏D1 ≡ DN1).
N0-F0002 · L2764 · B52 · F · לביצוע · מקור: —
    צפוי: 1. מצב: ‏(x, C). ‏x היא השרשרת העולה, ו-C הרכיב הנוסף. הקידוד m = Φ(x, C) ∈ S ⊂ 36Δ₇, יחד עם j = #{x_i < C}, ו-Ψ = (Φ, j) הפיכה.
N0-F0003 · L2765 · B52 · F · לביצוע · מקור: —
    צפוי: 2. קלט הזמן: ‏t_{n+1}, ודרכו:
N0-F0004 · L2766 · B52 · F · לביצוע · מקור: —
    צפוי: * φ_{n+1} = φ_n + h mod 7;
N0-F0005 · L2767 · B52 · F · לביצוע · מקור: —
    צפוי: * משבצות שלישי ושבת, ותוספת חמישי ב-S9–S11;
N0-F0006 · L2768 · B52 · F · לביצוע · מקור: —
    צפוי: * הזזות לפי חג;
N0-F0007 · L2769 · B52 · F · לביצוע · מקור: —
    צפוי: * מחלקת המעבר ו-cls (רגיל, הוספה, החלפה);
N0-F0008 · L2770 · B52 · F · לביצוע · מקור: —
    צפוי: * המשטר r(t) ∈ S1..S11;
N0-F0009 · L2771 · B52 · F · לביצוע · מקור: —
    צפוי: * week(t).
N0-F0010 · L2772 · B52 · F · לביצוע · מקור: —
    צפוי: 3. המרחב המותר Ω_{r(t)}: ‏S_bounded, כלומר כללי השייכות E1–E7, החסמים M1–M4, החורים והפאות של P₁₂₈.
N0-F0011 · L2773 · B52 · F · לביצוע · מקור: —
    צפוי: 4. זיכרון: ‏H_n, מנקודת האיפוס האחרונה b(n). ב-S11 יש 8 בלוקים.
N0-F0012 · L2774 · B52 · F · לביצוע · מקור: —
    צפוי: 5. מעבר: ‏s_{n+1} = Θ(H_n, t_{n+1}). הוא פועל בשני שלבים:
N0-F0013 · L2775 · B52 · F · לביצוע · מקור: —
    צפוי: * קבוצת המועמדים 𝒞_{n+1} = S ∩ (m_n + A₇) ∩ קונוסים ∩ זמן;
N0-F0014 · L2776 · B52 · F · לביצוע · מקור: —
    צפוי: * כלל הבחירה g בוחר מתוכה את (m_{n+1}, j_{n+1}).
N0-F0015 · L2777 · B52 · F · לביצוע · מקור: —
    צפוי: 6. פלט: 1,749 הרשומות של S11, ו-4,558 בכל הקובץ.
N0-V0016 · L3022 · B62 · V · לביצוע · מקור: —
    צפוי: ‎מה הסקריפט מחשב (שורות 291–293):
N0-F0017 · L3025 · B62 · F · לביצוע · מקור: —
    צפוי: * ‏dx = ‖Δx‖₁ + |ΔC|.
N0-V0018 · L3055 · B62 · V · לביצוע · מקור: DEF_KIM2.md
    צפוי: | ‏DEF_KIM2.md §14.4 (מצטט את `4_time_layer_v6` §4.10) | [OWNER_SPEC] |
N0-V0019 · L3115 · B62 · V · לביצוע · מקור: —
    צפוי: | התנאי של A(H_n, t_{n+1}) עם z, כלומר C ≤ x₄ | 1,749/1,749 | 06_LAWS:1043 |
```

## N1 · מצב וקידוד (𝒟, Φ, Ψ, Perm_j, rank, z) — 137 משימות (0 מוחרגות)

**שיטה:** על 𝒟 בספירה ב-combinadics (rank/unrank colex, O(k)) ו-DP; על הרשומות: קידוד z = 7·rank(x)+C−1 ופענוח חוזר; בלי טבלת צירופים

```text
N1-F0001 · L0064 · B04 · F · לביצוע · מקור: analysis_scripts/full_4558/pasted_formulas_7_components.md
    צפוי: N_viable	sum( combination( n + k - 1, k ) ) = 16,273,488	N_viable = sum( combination( n + k - 1, k ) ) = 16,273,488	Mor:Titi:analysis_scripts/full_4558/pasted_formulas_7_components.md
N1-V0002 · L0123 · B04 · V · לביצוע · מקור: analysis_scripts/full_4558/pasted_formulas_7_components.md
    צפוי: z	7 * rank(Q, W, E, R, T, y) + ( ABC - 1 )	z = 7 * rank(Q, W, E, R, T, y) + ( ABC - 1 )	Mor:Titi:analysis_scripts/full_4558/pasted_formulas_7_components.md
N1-V0003 · L0141 · B05 · V · לביצוע · מקור: —
    צפוי: |F| = |31*Delta_6| x 7 = 2324784 x 7 = 16273488 ; |X| = |B| x |F| = 1139144160
N1-F0004 · L0267 · B06 · F · לביצוע · מקור: —
    צפוי: 5:0. CENSUS OF ALL 4,558 ROWS UNDER THE STATED DEFINITIONS  s in 31Δ6 ∩ Z^7 (s_i >= 0),  C in {1..7}
N1-V0005 · L0452 · B09 · V · לביצוע · מקור: —
    צפוי: - `rank` שווה לדרגת colex של `x`, ומתקיים `z = 7·rank + C − 1`.
N1-F0006 · L0473 · B09 · F · לביצוע · מקור: —
    צפוי: | `Δz ≡ ΔC (mod 7)` | ‏`z = 7·rank + C − 1` |
N1-F0007 · L0802 · B16 · F · לביצוע · מקור: —
    צפוי: R1: n=1284 vertices=284 volume ratio to 31Δ6=0.9399 centroid=[4.431, 4.44, 4.447, 4.269, 4.567, 4.415, 4.431]
N1-F0008 · L0803 · B16 · F · לביצוע · מקור: —
    צפוי: R2: n=346 vertices=164 volume ratio to 31Δ6=0.7588 centroid=[4.734, 4.41, 4.306, 4.448, 4.286, 4.529, 4.286]
N1-F0009 · L0804 · B16 · F · לביצוע · מקור: —
    צפוי: R3: n=119 vertices=86 volume ratio to 31Δ6=0.4863 centroid=[4.277, 4.571, 3.933, 4.899, 4.336, 4.933, 4.05]
N1-V0010 · L1262 · B22 · V · לביצוע · מקור: —
    צפוי: 163:| **ImΦ** | ‏Φ(D_S11). ‏10,898,616 וקטורי m |
N1-F0011 · L1263 · B22 · F · לביצוע · מקור: —
    צפוי: 535:| ImΦ | Φ(D_S11), **לפני M4 ולפני M2** | binom(37, 7) − binom(30, 7) + 7·binom(36, 5) = **10,898,616** [הוכח, חושב]. ‏Φ(D_S11 אחרי M4) = ‏**10,897,972** [חושב כאן: 10,898,616 − 644; אינו מופיע במאגר]: ‏644 מצבי התלכדות עם C ∈ {x₅, x₆} יוצאים, ולכל אחד מהם תמונה ייחודית (f = 1). ‏Φ(Ω_S11) קטנה מזה בגלל M2. לא חושבה כאן |
N1-F0012 · L1309 · B23 · F · לביצוע · מקור: —
    צפוי: > ‏**Π(b, s) = { s′ ∈ Ω_{r(t_{n+1})} : Φ(s′) ∈ 𝓗_c ∩ 𝓒_c ∩ 𝓔_c, ‏M1–M4 מתקיימים, ‏s′ ∉ H_n }**
N1-F0013 · L1611 · B32 · F · לביצוע · מקור: —
    צפוי: ההחלטה על x ועל C משותפת. לא בוחר את השרשרת ואת C בנפרד. יש למזג אותם לנקודה אחת: ממיינים את x ∪ {C}, ולוקחים את וקטור הפערים m, שנמצא בסימפלקס 36Δ_7. בנוסף שומרים את j, המקום של C בתוך השרשרת. הצירוף Ψ = (Φ, j) הוא התאמה חד-חד-ערכית על כל 16,273,488 המצבים.
N1-F0014 · L1648 · B33 · F · לביצוע · מקור: —
    צפוי: m = Amat_j·(x, C) + off_j, ‏Amat_j = Dif·Perm_j
N1-F0015 · L1649 · B33 · F · לביצוע · מקור: —
    צפוי: * Perm_j היא "התמורה שמכניסה את C במקום j+1".
N1-F0016 · L1650 · B33 · F · לביצוע · מקור: —
    צפוי: * j = #{x_i < C} ∈ {0..3}.
N1-F0017 · L1656 · B33 · F · לביצוע · מקור: —
    צפוי: ** האם המקור קורא לו "תמורה עמוסה"? לא. הוא קורא לו "התמורה Perm_j" או "האופרטור בתא".
N1-V0018 · L1670 · B34 · V · לביצוע · מקור: out/units.tsv.gz
    צפוי: zcat out/units.tsv.gz | grep -E "Dif|off_j|Φ\(x, ?C\) ?=|m_k ?=|36Δ_7 ?=|S_bounded ?=|A_7 ?=|Ψ ?= ?\(Φ" | cut -f1,4,19 | cut -c1-330 | sort -u -t$'\t' -k3,3 | head -30
N1-F0019 · L1674 · B34 · F · לביצוע · מקור: —
    צפוי: U05.06050	L1	- **L1:** v_n = m_{n+1} − m_n ∈ A₇ = V₀ ∩ ℤ⁸, כלומר Σ_i v_{n,i} = 0. מתקיים ב־1,748/1,748. [מוכח]+[נתון]
N1-F0020 · L1675 · B34 · F · לביצוע · מקור: —
    צפוי: U05.15092	S_dup	- **S_dup**: נקודות של S שב-y שלהן יש ערך כפול (‏⇔ קיים k ∈ {1..6} עם m_k = 0). ‏**S_dist** = S ∖ S_dup.
N1-F0021 · L1676 · B34 · F · לביצוע · מקור: —
    צפוי: U05.20666	Ψ	- **Ψ=(Φ,j):** ההעתקה עם סימון המיקום j=#{x_k<C}.
N1-F0022 · L1677 · B34 · F · לביצוע · מקור: —
    צפוי: U05.21204	הסיב	- **הסיב**: π⁻¹(m) = {(x, C) ∈ D : Φ(x, C) = m}, ‏f(m) = |π⁻¹(m)|.
N1-F0023 · L1679 · B34 · F · לביצוע · מקור: —
    צפוי: U05.21882	משפטים	- **משפטים**: Ψ⁻¹∘Ψ = id, ו-[C ∈ x] ⇔ ∃k ∈ {1..6} עם m_k = 0. שניהם נבדקו על התצפיות.
N1-F0024 · L1680 · B34 · F · לביצוע · מקור: —
    צפוי: U05.10241	S	- S = {m ∈ Q ∩ ℤ⁸ : m₀ ≤ 6; לכל היותר אחד מ-m₁..m₆ שווה 0; אם m_t = 0 אז m₀ + … + m_{t−1} ≤ 6}; |S| = C(37,7) − C(30,7) + 7·C(36,5) = 10,898,616; Ψ = (Φ, j) חח"ע על 𝒟 (16,273,488 → 16,273,488); f על S: {1: 6795369, …, 7: 1}; |D_j| = {0: 9990681, …, 6: 1
N1-F0025 · L1681 · B34 · F · לביצוע · מקור: branch_docs/Mor/github-documentation-system-29xco7/domain_filter_documentation/agents/G5_claims.md
    צפוי: U06.27376	VERIFIED	- `Mor:claude/modest-cray-17n6ig:branch_docs/Mor/github-documentation-system-29xco7/domain_filter_documentation/agents/G5_claims.md (+3 copies):33` — | G5-D15 | DDS | בדיקה | π∘Ψ=Φ (דיאגרמה מתחלפת של קידודים) | Ψ=(Φ,j), π(m,j)=m | π∘Ψ=Φ, f(m)=|π^{-1}
N1-F0026 · L1685 · B34 · F · לביצוע · מקור: branch_docs/Mor/serene-meitner-ufbwlj/unified_units/01_POSITIVE_UNITS.md
    צפוי: U05.18319	j	- `Mor:claude/modest-cray-17n6ig:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/01_POSITIVE_UNITS.md (+3 copies):221` — - Ψ = (Φ, j), כאשר j = #{x_i < C}.
N1-F0027 · L1688 · B34 · F · לביצוע · מקור: branch_docs/Mor/statistical-order-file-y5yu17/SYSTEM_UNDERSTANDING.md
    צפוי: U05.18320	j	- `Mor:claude/modest-cray-17n6ig:branch_docs/Mor/statistical-order-file-y5yu17/SYSTEM_UNDERSTANDING.md (+3 copies):81` — | **המיזוג** | ‏`Φ(x, C) = m` אינו חד־חד־ערכי. ‏`Ψ = (Φ, j)`, כאשר `j = #{xᵢ < C}`, הוא חד־חד־ערכי על כל 𝒟 | Mor99 I.4, ‏I.5 |
N1-F0028 · L1689 · B34 · F · לביצוע · מקור: branch_docs/Mor99/Titi/three_agents_analysis_2026-11-22_to_2026-12-01/agent3_coverage_verification/AGENT3_COVERAGE_VERIFICATION.md
    צפוי: U05.18323	j	- `Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/Titi/three_agents_analysis_2026-11-22_to_2026-12-01/agent3_coverage_verification/AGENT3_COVERAGE_VERIFICATION.md (+4 copies):17` — - **ההפיכות:** ‏`Ψ = (Φ, j)` הפיכה, כאשר `j = #{x_i < C}`.
N1-F0029 · L1690 · B34 · F · לביצוע · מקור: branch_docs/Mor99/Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent1_scratch/a1short.txt
    צפוי: U05.18321	j	- `Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent1_scratch/a1short.txt (+4 copies):52` — P-076 3. המבניות (קידוד, אטלס, שימור, חוקים מבניים) **Ψ = (Φ, j)**, כאשר `j = #{xᵢ < C}`, היא התאמה ח
N1-F0030 · L1695 · B34 · F · לביצוע · מקור: —
    צפוי: U05.20664	Ψ	- Ψ = (Φ, j), כאשר j = #{x_i < C}.
N1-F0031 · L1696 · B34 · F · לביצוע · מקור: —
    צפוי: U05.18645	m	- ‏`m = Amat_j·(x, C) + off_j` נכון בכל תא j. אבל **זה תיאור של הקידוד Φ, לא של Θ.**
N1-F0032 · L1697 · B34 · F · לביצוע · מקור: —
    צפוי: U05.18767	m_k	- ‏m_k = 0 (C ∈ x) מתקיים ב־294 רשומות.
N1-F0033 · L1698 · B34 · F · לביצוע · מקור: —
    צפוי: U05.06089	L4	11. **L4:** C ∈ x ⇔ ∃k: m_k = 0 ⇔ m ∈ S_dup ⇒ f = 1 (294/294). אחרת f ≥ j + 1 (1,455/1,455) [מאגר P069].
N1-F0034 · L1701 · B34 · F · לביצוע · מקור: agent1_positive_items.tsv
    צפוי: U05.18322	j	A1-P-076 agent1_positive_items.tsv (positive inventory, read; numeric items checked on raw) AGENT1_POSITIVE_FINDINGS (three-agents, 2026-11-22..12-01) ; refs: SM §3.1; ‏MSA §1.2 (I.7), §4 (III.3); ‏M99 §1.1 (I.5) מוכח+ממצה (see statement) **P-076.** **Ψ = (Φ, j)**, כאשר `j = #{xᵢ < C}`, היא
N1-V0035 · L1705 · B35 · V · לביצוע · מקור: —
    צפוי: python3 - <<'E'
N1-V0036 · L1708 · B35 · V · לביצוע · מקור: —
    צפוי: print(comb(37,6)*7, comb(37,6))
N1-F0037 · L1709 · B35 · F · לביצוע · מקור: —
    צפוי: Dif=np.zeros((8,7),int)
N1-V0038 · L1710 · B35 · V · לביצוע · מקור: —
    צפוי: for i in range(7):
N1-V0039 · L1711 · B35 · V · לביצוע · מקור: —
    צפוי: Dif[i,i]+=1
N1-V0040 · L1712 · B35 · V · לביצוע · מקור: —
    צפוי: if i>0: Dif[i,i-1]-=1
N1-V0041 · L1713 · B35 · V · לביצוע · מקור: —
    צפוי: Dif[7,6]=-1
N1-F0042 · L1714 · B35 · F · לביצוע · מקור: —
    צפוי: off=np.zeros(8,int); off[0]=-1; off[7]=37
N1-F0043 · L1716 · B35 · F · לביצוע · מקור: —
    צפוי: P=np.zeros((7,7),int)
N1-F0044 · L1717 · B35 · F · לביצוע · מקור: —
    צפוי: order=list(range(j))+[6]+list(range(j,6))   # y = (x1..xj, C, x_{j+1}..x6)
N1-V0045 · L1718 · B35 · V · לביצוע · מקור: —
    צפוי: for r,c in enumerate(order): P[r,c]=1
N1-V0046 · L1720 · B35 · V · לביצוע · מקור: —
    צפוי: bad=0
N1-V0047 · L1721 · B35 · V · לביצוע · מקור: —
    צפוי: for _ in range(20000):
N1-F0048 · L1722 · B35 · F · לביצוע · מקור: —
    צפוי: x=sorted(random.sample(range(1,38),6)); C=random.randint(1,7)
N1-F0049 · L1723 · B35 · F · לביצוע · מקור: —
    צפוי: y=sorted(x+[C]); m=[y[0]-1]+[y[i]-y[i-1] for i in range(1,7)]+[37-y[6]]
N1-F0050 · L1724 · B35 · F · לביצוע · מקור: —
    צפוי: j=sum(xi<C for xi in x)
N1-F0051 · L1725 · B35 · F · לביצוע · מקור: —
    צפוי: mm=Dif@Perm(j)@np.array(x+[C])+off
N1-V0052 · L1726 · B35 · V · לביצוע · מקור: —
    צפוי: bad+= list(mm)!=m or sum(m)!=36
N1-F0053 · L1728 · B35 · F · לביצוע · מקור: —
    צפוי: print({j:np.round(np.linalg.svd(Dif@Perm(j),compute_uv=False),4).tolist()==np.round(np.linalg.svd(Dif@Perm(0),compute_uv=False),4).tolist() for j in range(7)})
N1-V0054 · L1734 · B35 · V · לביצוע · מקור: —
    צפוי: mismatch 0
N1-V0055 · L1735 · B35 · V · לביצוע · מקור: —
    צפוי: {0: True, 1: True, 2: True, 3: True, 4: True, 5: True, 6: True}
N1-F0056 · L1747 · B36 · F · לביצוע · מקור: —
    צפוי: סוג האובייקט (קבוצה, העתקה, מטריצה, מספר או חבורה), התחום, הטווח וההגדרה. מה שמסומן ✓ חושב מחדש כאן.
N1-F0057 · L1753 · B36 · F · לביצוע · מקור: —
    צפוי: | 𝒟 | **קבוצה סופית** של זוגות, ‏\|𝒟\| = 16,273,488 = 7·C(37,6) ✓ | (x, C): ‏x = (x₁ < … < x₆) ⊂ {1..37} השרשרת העולה, ‏C ∈ {1..7} הרכיב הנוסף |
N1-F0058 · L1754 · B36 · F · לביצוע · מקור: —
    צפוי: | j | **פונקציה** 𝒟 → {0..6}; תחת E3 הטווח הוא {0..3} | j = #{x_i < C} (U05.20664) |
N1-F0059 · L1755 · B36 · F · לביצוע · מקור: —
    צפוי: | D_j | **תא**: תת-קבוצה של 𝒟 | {(x, C) : j(x, C) = j} |
N1-F0060 · L1756 · B36 · F · לביצוע · מקור: —
    צפוי: | Φ | **העתקה** 𝒟 → ℤ⁸ | y = sort(x ∪ {C}), ‏m = (y₁−1, y₂−y₁, …, y₇−y₆, 37−y₇), ‏Σm = 36 (U05.20368) |
N1-F0061 · L1757 · B36 · F · לביצוע · מקור: —
    צפוי: | Ψ | **העתקה חח"ע** 𝒟 → ℤ⁸ × {0..6} | Ψ = (Φ, j); ‏Ψ⁻¹∘Ψ = id (U05.21882) |
N1-F0062 · L1758 · B36 · F · לביצוע · מקור: —
    צפוי: | S | **קבוצת נקודות שלמות** ב-36Δ₇ ⊂ ℤ⁸, ‏\|S\| = 10,898,616 | S = Im Φ = {m : m₀ ≤ 6; לכל היותר אחד מ-m₁..m₆ שווה 0; אם m_t = 0 אז m₀ + … + m_{t−1} ≤ 6} (U05.10241) |
N1-F0063 · L1759 · B36 · F · לביצוע · מקור: —
    צפוי: | f | **פונקציה** S → {1..7} | f(m) = \|Φ⁻¹(m)\|, גודל הסיב (U05.21204) |
N1-V0064 · L1760 · B36 · V · לביצוע · מקור: —
    צפוי: | S_bounded | **תת-קבוצה** של S, ‏10,841,258 נקודות | הנקודות שמקיימות את החסמים, את החורים ואת Θ (Y13) |
N1-F0065 · L1766 · B36 · F · לביצוע · מקור: —
    צפוי: | Perm_j | **מטריצת תמורה 7×7** | (x₁..x₆, C) ↦ (x₁..x_j, C, x_{j+1}..x₆): מכניסה את C במקום j+1 |
N1-F0066 · L1767 · B36 · F · לביצוע · מקור: —
    צפוי: | Dif | **מטריצה 8×7** | y ↦ (y₁, y₂−y₁, …, y₇−y₆, −y₇) |
N1-V0067 · L1768 · B36 · V · לביצוע · מקור: —
    צפוי: | off | **וקטור** ב-ℤ⁸ | (−1, 0, 0, 0, 0, 0, 0, 37) |
N1-F0068 · L1769 · B36 · F · לביצוע · מקור: —
    צפוי: | Amat_j | **מטריצה 8×7** | Amat_j = Dif·Perm_j |
N1-F0069 · L1771 · B36 · F · לביצוע · מקור: —
    צפוי: - **הזהות**: ב-D_j מתקיים Φ(x, C) = Amat_j·(x, C) + off.
N1-V0070 · L1772 · B36 · V · לביצוע · מקור: —
    צפוי: - ✓ אומת על 20,000 זוגות אקראיים, 0 אי-התאמות.
N1-V0071 · L1773 · B36 · V · לביצוע · מקור: —
    צפוי: - ✓ הערכים הסינגולריים של 7 המטריצות זהים, כפי שהמקור טוען (U06.25982).
N1-F0072 · L1780 · B36 · F · לביצוע · מקור: —
    צפוי: | A₇ | **סריג** (תת-חבורה של ℤ⁸) | {v ∈ ℤ⁸ : Σv = 0} (L1 U05.06050) |
N1-F0073 · L1789 · B36 · F · לביצוע · מקור: —
    צפוי: | Θ, משמעות 1 (≡ Γ) | **העתקה** (H_n, t_{n+1}) ↦ s_{n+1} ∈ Ω_{r(t_{n+1})} | הטיפוס מוגדר. **הצורה לא נקבעה במקור.** |
N1-F0074 · L1797 · B36 · F · לביצוע · מקור: —
    צפוי: | ההתאמה המונוטונית | **הצמדה** (התמורה σ) בין רכיבי a לרכיבי b ב-ℤ⁷ | הקטן ה-i ↔ הקטן ה-i. ‏Σ\|sort(a)_i − sort(b)_i\| = min_σ Σ\|a_i − b_σ(i)\| (E7 U05.16880) |
N1-F0075 · L1812 · B36 · F · לביצוע · מקור: —
    צפוי: | rank | **פונקציה חח"ע ועל** {6-תת-קבוצות של {1..37}} → [0, 2,324,783] | rank(x) = Σ C(x_k − 1, k) (A3) |
N1-F0076 · L1813 · B36 · F · לביצוע · מקור: —
    צפוי: | z | **פונקציה חח"ע ועל** 𝒟 → [0, 16,273,487] | z = 7·rank(x) + (C − 1) (A4) |
N1-V0077 · L1814 · B36 · V · לביצוע · מקור: —
    צפוי: | Δz | **סדרה של מספרים שלמים** | z_t − z_{t−1} לאורך הרשומות |
N1-V0078 · L1824 · B36 · V · לביצוע · מקור: —
    צפוי: | −0.5 | הערך התאורטי של r כש-z_t בלתי תלויים | תאורטי |
N1-F0079 · L1830 · B36 · F · לביצוע · מקור: —
    צפוי: | S₇ | **חבורה**, ‏5,040 איברים | פועלת על slack: ‏s ∈ ℤ₊⁷, ‏Σs = 31. ‏ABC נשמר רק תחת id: ‏0 מתוך 5,039 |
N1-F0080 · L1831 · B36 · F · לביצוע · מקור: —
    צפוי: | T_can | **תמורה** של 𝒟 | (z + 1) mod \|𝒟\|: מחזור אחד. באותו שם יש גם תמורה אחרת, "הזזת ערכים" |
N1-V0081 · L1833 · B36 · V · לביצוע · מקור: —
    צפוי: python3 -c "
N1-F0082 · L1835 · B36 · F · לביצוע · מקור: 06_SYNTHESIS_JOINT_DECISION.md
    צפוי: s=open('06_SYNTHESIS_JOINT_DECISION.md').read()
N1-F0083 · L1836 · B36 · F · לביצוע · מקור: out/units.tsv.gz
    צפוי: ids=set(re.findall(r'U0[56]\.\d{5}',s)); have={l.split('\t',1)[0] for l in gzip.open('out/units.tsv.gz','rt')}
N1-F0084 · L1838 · B36 · F · לביצוע · מקור: —
    צפוי: git add -A && git commit -qm "06 §9: explicit mathematical objects (type, domain, definition); verify Φ = Amat_j·(x,C)+off
N1-V0085 · L1840 · B36 · V · לביצוע · מקור: —
    צפוי: Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
N1-V0086 · L1845 · B37 · V · לביצוע · מקור: —
    צפוי: אלה האובייקטים המתמטיים עצמם מתוך שתי התשובות הקודמות. לכל אובייקט כתבתי מה סוגו, מאיפה לאיפה הוא פועל ואיך הוא מוגדר. את הנוסחה של Perm_j חישבתי מחדש, ובדרך מצאתי ששתי טענות שלי בתשובות הקודמות לא מדויקות. התיקונים מפורטים בסוף. הכל נוסף לקובץ 06 כסעיף 9, ונשמר ונדחף לענף.
N1-V0087 · L1850 · B37 · V · לביצוע · מקור: —
    צפוי: - x היא השרשרת העולה: 6 מספרים עולים מתוך 1 עד 37.
N1-V0088 · L1851 · B37 · V · לביצוע · מקור: —
    צפוי: - C הוא הרכיב הנוסף, מספר בין 1 ל-7.
N1-F0089 · L1852 · B37 · F · לביצוע · מקור: —
    צפוי: - |𝒟| = 7 · C(37,6) = 16,273,488. בדקתי את החישוב.
N1-F0090 · L1853 · B37 · F · לביצוע · מקור: —
    צפוי: - **j — מיקום C בתוך השרשרת.** פונקציה מ-𝒟 לקבוצה {0..6}: j = כמה מאיברי x קטנים מ-C. תחת E3 הטווח הוא {0..3}.
N1-F0091 · L1854 · B37 · F · לביצוע · מקור: —
    צפוי: - **Φ — המיזוג.** העתקה מ-𝒟 לוקטורים שלמים באורך 8:
N1-F0092 · L1856 · B37 · F · לביצוע · מקור: —
    צפוי: - לוקחים את המרווחים: m = (y₁−1, y₂−y₁, …, y₇−y₆, 37−y₇).
N1-V0093 · L1857 · B37 · V · לביצוע · מקור: —
    צפוי: - סכום m הוא תמיד 36, כלומר m היא נקודה שלמה בסימפלקס 36Δ₇.
N1-F0094 · L1858 · B37 · F · לביצוע · מקור: —
    צפוי: - **Ψ = (Φ, j).** העתקה חד-חד-ערכית: מ-m ו-j אפשר לשחזר את (x, C).
N1-V0095 · L1859 · B37 · V · לביצוע · מקור: —
    צפוי: - **S — קבוצת הנקודות m האפשריות.** 10,898,616 נקודות, עם הגדרה מפורשת באי-שוויונות.
N1-F0096 · L1860 · B37 · F · לביצוע · מקור: —
    צפוי: - **f — גודל הסיב.** פונקציה מ-S ל-{1..7}: לכל m, כמה זוגות (x, C) ממופים אליו.
N1-V0097 · L1861 · B37 · V · לביצוע · מקור: —
    צפוי: - **S_bounded — תת-קבוצה של S.** 10,841,258 נקודות שמקיימות את החסמים, את החורים ואת Θ.
N1-F0098 · L1864 · B37 · F · לביצוע · מקור: —
    צפוי: - **Perm_j** היא מטריצת תמורה 7×7. היא מסדרת את (x₁..x₆, C) מחדש כך: (x₁..x_j, C, x_{j+1}..x₆).
N1-F0099 · L1865 · B37 · F · לביצוע · מקור: —
    צפוי: - **Dif** היא מטריצה 8×7 שהופכת את y למרווחים.
N1-V0100 · L1866 · B37 · V · לביצוע · מקור: —
    צפוי: - **off** הוא הוקטור (−1, 0, 0, 0, 0, 0, 0, 37).
N1-F0101 · L1867 · B37 · F · לביצוע · מקור: —
    צפוי: - **הזהות:** Φ(x, C) = Dif · Perm_j · (x, C) + off.
N1-V0102 · L1868 · B37 · V · לביצוע · מקור: —
    צפוי: - בדקתי אותה על 20,000 זוגות אקראיים, ולא הייתה אף אי-התאמה.
N1-V0103 · L1869 · B37 · V · לביצוע · מקור: —
    צפוי: - בדקתי גם שהערכים הסינגולריים של 7 המטריצות זהים, כפי שהמקור טוען.
N1-V0104 · L1873 · B37 · V · לביצוע · מקור: —
    צפוי: - **A₇ — סריג.** כל הוקטורים השלמים באורך 8 שסכומם 0.
N1-V0105 · L1882 · B37 · V · לביצוע · מקור: —
    צפוי: - Θ₀ = S, כלומר החוקים L1–L4 לא מצמצמים דבר.
N1-F0106 · L1901 · B37 · F · לביצוע · מקור: —
    צפוי: - **rank** הוא פונקציה חד-חד-ערכית ועל מכל השרשראות x למספרים 0 עד 2,324,783.
N1-F0107 · L1902 · B37 · F · לביצוע · מקור: —
    צפוי: - **z** הוא פונקציה חד-חד-ערכית ועל מ-𝒟 למספרים 0 עד 16,273,487: z = 7·rank(x) + (C − 1). כלומר מספר אחד שמקודד יחד את השרשרת ואת הרכיב הנוסף.
N1-V0108 · L1917 · B37 · V · לביצוע · מקור: —
    צפוי: - **S₇** היא חבורה של 5,040 תמורות הפועלת על וקטור ה-slack. רק תמורת הזהות שומרת את ABC.
N1-F0109 · L1918 · B37 · F · לביצוע · מקור: —
    צפוי: - **T_can** היא תמורה של 𝒟, אבל במקור אותו שם מציין שתי תמורות שונות:
N1-F0110 · L1919 · B37 · F · לביצוע · מקור: —
    צפוי: - (z + 1) mod |𝒟|, שהיא מחזור אחד;
N1-V0111 · L1925 · B37 · V · לביצוע · מקור: —
    צפוי: 2. **off אינו תלוי ב-j.** המקור כותב off_j, אבל בחישוב הוקטור (−1, 0, 0, 0, 0, 0, 0, 37) נכון לכל שבעת התאים.
N1-F0112 · L1930 · B37 · F · לביצוע · מקור: —
    צפוי: * BA = analysis_scripts/blind_audit/agent_workspace
N1-V0113 · L1938 · B37 · V · לביצוע · מקור: analysis_scripts/math_axioms.py
    צפוי: S₇ על ה-slack; ‏ABC שובר את כל 5,039 התמורות שאינן הזהות	analysis_scripts/math_axioms.py	analysis_scripts/uploads/	analysis_scripts/expected_logs/math_axioms.txt, שורות 80–84, זהה
N1-V0114 · L1941 · B37 · V · לביצוע · מקור: enum_phi.py
    צפוי: * enum_phi.py סופר את כל 16,273,488 המצבים:
N1-V0115 · L1942 · B37 · V · לביצוע · מקור: —
    צפוי: * ‏|S| = 10,898,616.
N1-F0116 · L1947 · B37 · F · לביצוע · מקור: perm_j_check.py
    צפוי: * perm_j_check.py בודק את Φ = Dif·Perm_j·(x, C) + off: ‏0 אי-התאמות ב-20,000 זוגות, והערכים הסינגולריים שווים בכל 7 התאים.
N1-V0117 · L1950 · B37 · V · לביצוע · מקור: —
    צפוי: ‎3. יש סקריפט ויש פלט, והפלט אומר את הטענה, אבל לא הרצתי מחדש
N1-V0118 · L1953 · B37 · V · לביצוע · מקור: GEO/6_layer_checks.py
    צפוי: Perm_j ו-Amat_j: אפיני בכל תא, פולינומים אופייניים שווים	GEO/6_layer_checks.py	GEO_OUT/6_layer_checks.txt, שורות 12–13
N1-V0119 · L1955 · B37 · V · לביצוע · מקור: GEO/4_time_layer_v6.py
    צפוי: גודל 𝒞_{n+1} בין 80 ל-10,853,940	GEO/4_time_layer_v6.py	GEO_OUT/4_time_layer_v6.txt, שורות 1660–1663
N1-F0120 · L1957 · B37 · F · לביצוע · מקור: BA/tests/T12_bijection.py
    צפוי: rank ו-z: חד-חד-ערכי על כל 𝒟	BA/tests/T12_bijection.py	BA/outputs/T12.txt
N1-F0121 · L1965 · B37 · F · לביצוע · מקור: BA/data/jspreadsheet.xlsx
    צפוי: * BA = analysis_scripts/blind_audit/agent_workspace. כל סקריפט BA/tests/Tnn_*.py רץ על BA/data/jspreadsheet.xlsx ועל segments.csv, וכותב את הפלט ל-BA/outputs/Tnn.txt.
N1-F0122 · L1970 · B37 · F · לביצוע · מקור: BA/tests/T01_cardinality.py
    צפוי: |𝒟| = 16,273,488	BA/tests/T01_cardinality.py	"|D| = 7*C(37,6) = 16273488 … equal: True"
N1-F0123 · L1972 · B37 · F · לביצוע · מקור: GEO/3_space_identity.py
    צפוי: S = Im Φ	GEO/3_space_identity.py	שורה 6: "[A5] PASS |S| = 10898616"
N1-V0124 · L1973 · B37 · V · לביצוע · מקור: —
    צפוי: שורה 10: "[B2] PASS image of (x,C) -> m equals S exactly (set equality)"
N1-F0125 · L1975 · B37 · F · לביצוע · מקור: GEO/6_layer_checks.py
    צפוי: Perm_j, ‏Amat_j = Dif·Perm_j	GEO/6_layer_checks.py	שורה 12: "[I5] … m = A_j u + e_j with A_j = Dif * P_j … equal for all 7 cells: True" ✓
N1-F0126 · L1976 · B37 · F · לביצוע · מקור: GEO/6_layer_checks.py
    צפוי: C ∈ x ⇔ m_k = 0 ⇒ f = 1	GEO/6_layer_checks.py	שורה 11: "[I4] |S_dup| = 2638944 … every m in S_dup has f = 1 … True"
N1-V0127 · L1977 · B37 · V · לביצוע · מקור: BA/tests/T05_filters_s11.py
    צפוי: E3: ‏C ≤ R, כלומר j ≤ 3	BA/tests/T05_filters_s11.py	"E3 R>=Abc form pass = 1749 fail = 0"
N1-V0128 · L1978 · B37 · V · לביצוע · מקור: analysis_scripts/math_axioms.py
    צפוי: ‏(S, j) קובעים את (x, C)	analysis_scripts/math_axioms.py	שורה 94: "[PASS] L4-UNIQUE … determine (A,c) uniquely, all rows" ✓
N1-F0129 · L1979 · B37 · F · לביצוע · מקור: BA/tests/T12_bijection.py
    צפוי: rank ו-z חד-חד-ערכיים	BA/tests/T12_bijection.py	"|D| = 16273488 ; decode->encode mismatches = 0"
N1-V0130 · L1982 · B37 · V · לביצוע · מקור: GEO/5_dynamics_checks.py
    צפוי: כל המצבים שונים זה מזה	GEO/5_dynamics_checks.py	שורה 2: "[D0] states 1749, distinct 1749"
N1-V0131 · L1987 · B37 · V · לביצוע · מקור: —
    צפוי: ובכל שורה: "(actual m_n+1 always among them)"
N1-V0132 · L1994 · B37 · V · לביצוע · מקור: —
    צפוי: "z_{t+1} on z_t: r = 0.5222" ✓
N1-F0133 · L1997 · B37 · F · לביצוע · מקור: analysis_scripts/math_axioms.py
    צפוי: S₇ כסימטריה של ה-slack, ו-ABC ששובר אותה	analysis_scripts/math_axioms.py	שורה 80: "all 5040 permutations … map every data row into Delta"
N1-V0134 · L1998 · B37 · V · לביצוע · מקור: —
    צפוי: שורה 84: "preserved by 0 of 5039 non-identity sigma" ✓
N1-V0135 · L2000 · B37 · V · לביצוע · מקור: —
    צפוי: ‎משמעות כפולה שמצאתי: "E7" ב-T05 ("E7 pass = 1746 fail = 3") הוא מסנן. זה אובייקט אחר מ"הוכחה 2 (E7)", שהיא ההתאמה המונוטונית
N1-F0136 · L3023 · B62 · F · לביצוע · מקור: —
    צפוי: * ‏y = sort(x ∪ {C}).
N1-F0137 · L3094 · B62 · F · לביצוע · מקור: —
    צפוי: | כשדגל A1b נכלל בקלט, δ על (x, C) היא פונקציה | 4,547 הקשרים, 0 פיצולים | r5_checks |
```

## N2 · זמן, בסיס ומכפלה משופעת — 161 משימות (0 מוחרגות)

**שיטה:** מהתאריכים הגולמיים: t = toordinal, φ (מוסכמה מפורשת), h, Hset, נקודות בסיס (φ,h); ספירה מדויקת

```text
N2-F0001 · L0132 · B05 · F · לביצוע · מקור: —
    צפוי: ################ 0. THE ELEMENT X_t = (s_t, C_t, phi_t, h_t) : 7 + 1 + 1 + 1 = 10 integer coordinates ################
N2-V0002 · L0133 · B05 · V · לביצוע · מקור: —
    צפוי: s in 31*Delta_6 (s >= 0, sum = 31): 1749 / 1749
N2-V0003 · L0134 · B05 · V · לביצוע · מקור: —
    צפוי: C in {1..7}: 1749 / 1749 ; phi in Z/7: 1749 / 1749
N2-F0004 · L0135 · B05 · F · לביצוע · מקור: —
    צפוי: T (observed steps) = [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] ; |T| = 10
N2-F0005 · L0136 · B05 · F · לביצוע · מקור: —
    צפוי: phi_t = d_t mod 7 and phi_t = phi_{t-1} + h_t (mod 7): True (on all 1748 steps)
N2-V0006 · L0137 · B05 · V · לביצוע · מקור: —
    צפוי: distinct X_t: 1749 / 1749
N2-V0007 · L0139 · B05 · V · לביצוע · מקור: —
    צפוי: ################ 1. BASE B, FIBRE F, TOTAL X ################
N2-V0008 · L0140 · B05 · V · לביצוע · מקור: —
    צפוי: |B| = |Z/7| x |T| = 7 x 10 = 70 ; occupied base points: 22
N2-F0009 · L0142 · B05 · F · לביצוע · מקור: —
    צפוי: skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}
N2-F0010 · L0143 · B05 · F · לביצוע · מקור: —
    צפוי: is the next step h_{t+1} a function of the base point b_t? base points with one next step: 14 of 22
N2-V0011 · L0145 · B05 · V · לביצוע · מקור: —
    צפוי: ################ 2. REGIME PARTITION ################
N2-V0012 · L0146 · B05 · V · לביצוע · מקור: —
    צפוי: elements per regime: {'r1': 1138, 'r2': 447, 'r3': 164} ; empty weeks: 10
N2-F0013 · L0147 · B05 · F · לביצוע · מקור: —
    צפוי: is the regime a function of the base point (phi, h)? base points carrying more than one regime: 7 of 22 -> {(4, 4): ['r1', 'r2', 'r3'], (0, 3): ['r1', 'r2'], (1, 4): ['r2', 'r3'], (4, 3): ['r2', 'r3'], (0, 2): ['r2', 'r3'], (2, 2)
N2-V0014 · L0155 · B05 · V · לביצוע · מקור: —
    צפוי: ################ 4. ALGEBRAIC PROOF ################
N2-V0015 · L0162 · B05 · V · לביצוע · מקור: —
    צפוי: (c) switching through B: base points b_t that determine the next regime: 12 of 22
N2-V0016 · L0164 · B05 · V · לביצוע · מקור: —
    צפוי: ################ 5. GEOMETRIC PROOF ################
N2-V0017 · L0166 · B05 · V · לביצוע · מקור: —
    צפוי: r1: {0: 853, 1: 235, 2: 46, 3: 4}
N2-V0018 · L0167 · B05 · V · לביצוע · מקור: —
    צפוי: r2: {0: 341, 1: 88, 2: 15, 3: 3}
N2-V0019 · L0168 · B05 · V · לביצוע · מקור: —
    צפוי: r3: {0: 110, 1: 47, 2: 6, 3: 1}
N2-V0020 · L0173 · B05 · V · לביצוע · מקור: —
    צפוי: ################ 6. COMBINATORIAL PROOF ################
N2-V0021 · L0175 · B05 · V · לביצוע · מקור: —
    צפוי: r1 -> {'r1': 949, 'r2': 129, 'r3': 59}
N2-V0022 · L0176 · B05 · V · לביצוע · מקור: —
    צפוי: r2 -> {'r1': 132, 'r2': 301, 'r3': 14}
N2-V0023 · L0177 · B05 · V · לביצוע · מקור: —
    צפוי: r3 -> {'r1': 56, 'r2': 17, 'r3': 91}
N2-F0024 · L0192 · B05 · F · לביצוע · מקור: —
    צפוי: 239:7. FORBIDDEN REGIME WORDS: forced by the base law φ_t ≡ φ_{t-1}+h_t (mod 7), or only absent from this realisation?
N2-F0025 · L0276 · B06 · F · לביצוע · מקור: —
    צפוי: 98:3. REGIME PARTITION OF THE BASE B = Z/7 x H  (a rule on (phi_t,h_t) only; one system, three cells of B)
N2-V0026 · L0299 · B07 · V · לביצוע · מקור: —
    צפוי: cd "$(dirname "$0")/.."
N2-V0027 · L0303 · B07 · V · לביצוע · מקור: f.py
    צפוי: python3 -I "s11_alphabet/$f.py" > "s11_alphabet/${f}_output.txt" 2>&1
N2-V0028 · L0305 · B07 · V · לביצוע · מקור: s11_alphabet/check_1to1.py
    צפוי: python3 -I s11_alphabet/check_1to1.py > s11_alphabet/check_1to1_output.txt 2>&1
N2-F0029 · L0323 · B07 · F · לביצוע · מקור: R1/data/jspreadsheet.xlsx
    צפוי: SRC = sys.argv[1] if len(sys.argv) > 1 else "R1/data/jspreadsheet.xlsx"
N2-F0030 · L0326 · B07 · F · לביצוע · מקור: —
    צפוי: R = sorted((as_date(r[1]), tuple(int(r[k]) for k in range(2, 8)), int(r[8]))
N2-F0031 · L0349 · B07 · F · לביצוע · מקור: code/01_explore_raw.py
    צפוי: python3 -I code/01_explore_raw.py > outputs/01_explore_raw.txt 2>&1; echo "exit=$?" >> outputs/01_explore_raw.txt
N2-F0032 · L0350 · B07 · F · לביצוע · מקור: code/02_explore_segments.py
    צפוי: python3 -I code/02_explore_segments.py > outputs/02_explore_segments.txt 2>&1; echo "exit=$?" >> outputs/02_explore_segments.txt
N2-F0033 · L0351 · B07 · F · לביצוע · מקור: code/03_loader_attempt1_dateparse.py
    צפוי: python3 -I code/03_loader_attempt1_dateparse.py > outputs/03_loader_attempt1_dateparse.txt 2>&1; echo "exit=$?" >> outputs/03_loader_attempt1_dateparse.txt
N2-F0034 · L0352 · B07 · F · לביצוע · מקור: code/04_xlsx_types_check.py
    צפוי: python3 -I code/04_xlsx_types_check.py > outputs/04_xlsx_types_check.txt 2>&1; echo "exit=$?" >> outputs/04_xlsx_types_check.txt
N2-F0035 · L0353 · B07 · F · לביצוע · מקור: code/05_loader_attempt2.py
    צפוי: python3 -I code/05_loader_attempt2.py > outputs/05_loader_attempt2.txt 2>&1; echo "exit=$?" >> outputs/05_loader_attempt2.txt
N2-F0036 · L0354 · B07 · F · לביצוע · מקור: code/06_xlsx_column_types.py
    צפוי: python3 -I code/06_xlsx_column_types.py > outputs/06_xlsx_column_types.txt 2>&1; echo "exit=$?" >> outputs/06_xlsx_column_types.txt
N2-F0037 · L0355 · B07 · F · לביצוע · מקור: code/07_loader_final.py
    צפוי: python3 -I code/07_loader_final.py > outputs/07_loader_final.txt 2>&1; echo "exit=$?" >> outputs/07_loader_final.txt
N2-F0038 · L0356 · B07 · F · לביצוע · מקור: code/08_census_quick.py
    צפוי: python3 -I code/08_census_quick.py > outputs/08_census_quick.txt 2>&1; echo "exit=$?" >> outputs/08_census_quick.txt
N2-F0039 · L0357 · B07 · F · לביצוע · מקור: code/09_week_regime_explore.py
    צפוי: python3 -I code/09_week_regime_explore.py > outputs/09_week_regime_explore.txt 2>&1; echo "exit=$?" >> outputs/09_week_regime_explore.txt
N2-F0040 · L0358 · B07 · F · לביצוע · מקור: code/10_identity.py
    צפוי: python3 -I code/10_identity.py > outputs/10_identity.txt 2>&1; echo "exit=$?" >> outputs/10_identity.txt
N2-F0041 · L0359 · B07 · F · לביצוע · מקור: code/11_identity_stubbed_section7_test.py
    צפוי: python3 -I code/11_identity_stubbed_section7_test.py > outputs/11_identity_stubbed_section7_test.txt 2>&1; echo "exit=$?" >> outputs/11_identity_stubbed_section7_test.txt
N2-F0042 · L0360 · B07 · F · לביצוע · מקור: code/12_joint_geometry.py
    צפוי: python3 -I code/12_joint_geometry.py > outputs/12_joint_geometry.txt 2>&1; echo "exit=$?" >> outputs/12_joint_geometry.txt
N2-F0043 · L0361 · B07 · F · לביצוע · מקור: code/13_exact_facts.py
    צפוי: python3 -I code/13_exact_facts.py > outputs/13_exact_facts.txt 2>&1; echo "exit=$?" >> outputs/13_exact_facts.txt
N2-F0044 · L0365 · B08 · F · לביצוע · מקור: —
    צפוי: ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N2-F0045 · L0366 · B08 · F · לביצוע · מקור: —
    צפוי: OUT = {}
N2-F0046 · L0367 · B08 · F · לביצוע · מקור: —
    צפוי: def P(*a): print(*a, flush=True)
N2-V0047 · L0368 · B08 · V · לביצוע · מקור: —
    צפוי: def H(t): P("\n" + "=" * 100 + "\n" + t + "\n" + "=" * 100)
N2-F0048 · L0371 · B08 · F · לביצוע · מקור: R1/data/jspreadsheet.xlsx
    צפוי: ws = openpyxl.load_workbook(os.path.join(ROOT, "R1/data/jspreadsheet.xlsx"), read_only=True).active
N2-F0049 · L0456 · B09 · F · לביצוע · מקור: —
    צפוי: ‏`φ_n = t_n mod 7`, כאשר `t_n` הוא מניית הימים הרציפה (`date.toordinal()`). לכן ראשון = 0 … שבת = 6.
N2-F0050 · L0457 · B09 · F · לביצוע · מקור: —
    צפוי: דוגמה: ‏`φ(2026-11-07) = 6` ו־`φ(2026-11-10) = 2`.
N2-F0051 · L0458 · B09 · F · לביצוע · מקור: —
    צפוי: הקוד מאמת את ההגדרה על כל 1,749 הרשומות, וגם את החוק `φ_{n+1} = φ_n + Δ_{n+1} (mod 7)`.
N2-F0052 · L0459 · B09 · F · לביצוע · מקור: s11.json
    צפוי: השדה `phi` ב־`s11.json` שמור במוסכמה הישנה של המאגר (שלישי = 0), שהיא `φ − 2 (mod 7)`. ‏`common.py` ממיר אותו לפני כל שימוש.
N2-F0053 · L0787 · B16 · F · לביצוע · מקור: —
    צפוי: 3. REGIME PARTITION OF THE BASE B = Z/7 x H  (a rule on (phi_t,h_t) only; one system, three cells of B)
N2-V0054 · L0789 · B16 · V · לביצוע · מקור: —
    צפוי: R1 = {(0,3),(4,4)} ; R2 = {(phi,2)} ; R3 = all other occupied cells
N2-V0055 · L0790 · B16 · V · לביצוע · מקור: —
    צפוי: cells: {1: [(0, 3), (4, 4)], 2: [(0, 2), (2, 2), (4, 2), (6, 2)], 3: [(0, 4), (0, 5), (0, 21), (0, 33), (1, 4), (2, 4), (2, 5), (3, 3), (4, 3), (4, 5), (4, 7), (4, 9), (4, 11), (4, 39), (5, 3), (5, 5)]}
N2-V0056 · L0791 · B16 · V · לביצוע · מקור: —
    צפוי: members per regime: {1: 1284, 2: 346, 3: 119}
N2-V0057 · L0793 · B16 · V · לביצוע · מקור: —
    צפוי: events in week   1     2    3
N2-V0058 · L0795 · B16 · V · לביצוע · מקור: —
    צפוי: 1                4  1135  145
N2-V0059 · L0796 · B16 · V · לביצוע · מקור: —
    צפוי: 2                0    54  292
N2-V0060 · L0797 · B16 · V · לביצוע · מקור: —
    צפוי: 3               14    95   10
N2-V0061 · L0798 · B16 · V · לביצוע · מקור: —
    צפוי: weeks by number of events: {0: 10, 1: 18, 2: 642, 3: 149}
N2-V0062 · L0799 · B16 · V · לביצוע · מקור: —
    צפוי: weekly phase compositions: {'(0, 4)': 565, '(0, 2, 4)': 137, '(0, 5)': 34, '(1, 4)': 18, '(4,)': 15, '(2, 4)': 13, '(0, 2)': 11, '(0, 4, 6)': 6, '(1, 4, 6)': 3, '(0, 2, 5)': 3, '(0,)': 3, '(0, 3)': 1}
N2-V0063 · L0801 · B16 · V · לביצוע · מקור: —
    צפוי: sub-cloud of each regime in 31Δ6: hull, and fraction of other regimes' points inside it
N2-V0064 · L0805 · B16 · V · לביצוע · מקור: —
    צפוי: points of R1 inside conv(R1), conv(R2), conv(R3): [0.9977, 0.5156, 0.2671]
N2-V0065 · L0806 · B16 · V · לביצוע · מקור: —
    צפוי: points of R2 inside conv(R1), conv(R2), conv(R3): [0.7775, 1.0, 0.2832]
N2-V0066 · L0807 · B16 · V · לביצוע · מקור: —
    צפוי: points of R3 inside conv(R1), conv(R2), conv(R3): [0.7227, 0.5042, 1.0]
N2-V0067 · L0809 · B16 · V · לביצוע · מקור: —
    צפוי: k zeros    0    1    2   3  4  5
N2-V0068 · L0811 · B16 · V · לביצוע · מקור: —
    צפוי: 1        319  572  302  81  9  1
N2-V0069 · L0812 · B16 · V · לביצוע · מקור: —
    צפוי: 2         87  147   91  18  3  0
N2-V0070 · L0813 · B16 · V · לביצוע · מקור: —
    צפוי: 3         39   36   34   9  1  0
N2-V0071 · L0815 · B16 · V · לביצוע · מקור: —
    צפוי: C         1    2    3    4    5    6    7
N2-V0072 · L0817 · B16 · V · לביצוע · מקור: —
    צפוי: 1       171  179  194  165  194  211  170
N2-V0073 · L0818 · B16 · V · לביצוע · מקור: —
    צפוי: 2        55   53   49   51   51   39   48
N2-V0074 · L0819 · B16 · V · לביצוע · מקור: —
    צפוי: 3        16   16   14   20   17   15   21
N2-V0075 · L0824 · B16 · V · לביצוע · מקור: —
    צפוי: regime word length 1749 alphabet ['1', '2', '3']
N2-F0076 · L0835 · B16 · F · לביצוע · מקור: —
    צפוי: periodic points p_n = tr(A^n), n=1..8: [3, 9, 27, 81, 243, 729, 2187, 6561]
N2-V0077 · L0842 · B16 · V · לביצוע · מקור: —
    צפוי: base transition graph on occupied cells (phi,h): 22 vertices, 44 directed edges used
N2-V0078 · L0843 · B16 · V · לביצוע · מקור: —
    צפוי: (np.int64(0), np.int64(2)) -> {(np.int64(2), np.int64(2)): 2, (np.int64(4), np.int64(4)): 28, (np.int64(5), np.int64(5)): 6}
N2-V0079 · L0844 · B16 · V · לביצוע · מקור: —
    צפוי: (np.int64(0), np.int64(3)) -> {(np.int64(0), np.int64(21)): 1, (np.int64(2), np.int64(2)): 141, (np.int64(3), np.int64(3)): 1, (np.int64(4), np.int64(4)): 539, (np.int64(4), np.int64(11)): 1, (np.int64(4), np.int64(39)): 1, (np.int64(5)
N2-V0080 · L0845 · B16 · V · לביצוע · מקור: —
    צפוי: (np.int64(0), np.int64(4)) -> {(np.int64(2), np.int64(2)): 1}
N2-V0081 · L0846 · B16 · V · לביצוע · מקור: —
    צפוי: (np.int64(0), np.int64(5)) -> {(np.int64(2), np.int64(2)): 6, (np.int64(4), np.int64(4)): 3}
N2-V0082 · L0847 · B16 · V · לביצוע · מקור: —
    צפוי: (np.int64(0), np.int64(21)) -> {(np.int64(2), np.int64(2)): 1}
N2-V0083 · L0848 · B16 · V · לביצוע · מקור: —
    צפוי: (np.int64(0), np.int64(33)) -> {(np.int64(4), np.int64(4)): 1}
N2-V0084 · L0849 · B16 · V · לביצוע · מקור: —
    צפוי: (np.int64(1), np.int64(4)) -> {(np.int64(4), np.int64(3)): 21}
N2-V0085 · L0850 · B16 · V · לביצוע · מקור: —
    צפוי: (np.int64(2), np.int64(2)) -> {(np.int64(0), np.int64(5)): 9, (np.int64(0), np.int64(33)): 1, (np.int64(4), np.int64(2)): 137, (np.int64(4), np.int64(9)): 1, (np.int64(5), np.int64(3)): 3}
N2-V0086 · L0851 · B16 · V · לביצוע · מקור: —
    צפוי: (np.int64(2), np.int64(4)) -> {(np.int64(4), np.int64(2)): 1}
N2-V0087 · L0852 · B16 · V · לביצוע · מקור: —
    צפוי: (np.int64(2), np.int64(5)) -> {(np.int64(4), np.int64(2)): 12}
N2-V0088 · L0853 · B16 · V · לביצוע · מקור: —
    צפוי: (np.int64(3), np.int64(3)) -> {(np.int64(0), np.int64(4)): 1}
N2-V0089 · L0854 · B16 · V · לביצוע · מקור: —
    צפוי: (np.int64(4), np.int64(2)) -> {(np.int64(0), np.int64(3)): 145, (np.int64(1), np.int64(4)): 2, (np.int64(2), np.int64(5)): 3}
N2-V0090 · L0855 · B16 · V · לביצוע · מקור: —
    צפוי: (np.int64(4), np.int64(3)) -> {(np.int64(0), np.int64(3)): 15, (np.int64(1), np.int64(4)): 2, (np.int64(2), np.int64(5)): 1, (np.int64(6), np.int64(2)): 3}
N2-V0091 · L0856 · B16 · V · לביצוע · מקור: —
    צפוי: (np.int64(4), np.int64(4)) -> {(np.int64(0), np.int64(3)): 540, (np.int64(1), np.int64(4)): 17, (np.int64(2), np.int64(5)): 8, (np.int64(6), np.int64(2)): 6}
N2-V0092 · L0857 · B16 · V · לביצוע · מקור: —
    צפוי: (np.int64(4), np.int64(5)) -> {(np.int64(0), np.int64(3)): 9}
N2-V0093 · L0858 · B16 · V · לביצוע · מקור: —
    צפוי: (np.int64(4), np.int64(7)) -> {(np.int64(0), np.int64(3)): 2}
N2-V0094 · L0859 · B16 · V · לביצוע · מקור: —
    צפוי: (np.int64(4), np.int64(9)) -> {(np.int64(4), np.int64(7)): 1}
N2-V0095 · L0860 · B16 · V · לביצוע · מקור: —
    צפוי: (np.int64(4), np.int64(11)) -> {(np.int64(0), np.int64(3)): 1}
N2-V0096 · L0861 · B16 · V · לביצוע · מקור: —
    צפוי: (np.int64(4), np.int64(39)) -> {(np.int64(4), np.int64(7)): 1}
N2-V0097 · L0862 · B16 · V · לביצוע · מקור: —
    צפוי: (np.int64(5), np.int64(3)) -> {(np.int64(0), np.int64(2)): 3}
N2-V0098 · L0863 · B16 · V · לביצוע · מקור: —
    צפוי: (np.int64(5), np.int64(5)) -> {(np.int64(0), np.int64(2)): 33, (np.int64(2), np.int64(4)): 1}
N2-V0099 · L0864 · B16 · V · לביצוע · מקור: —
    צפוי: (np.int64(6), np.int64(2)) -> {(np.int64(4), np.int64(5)): 9}
N2-F0100 · L0870 · B16 · F · לביצוע · מקור: —
    צפוי: (undirected cycle rank of the base digraph = E - V + components = 23 )
N2-F0101 · L0881 · B16 · F · לביצוע · מקור: —
    צפוי: 7. FORBIDDEN REGIME WORDS: forced by the base law φ_t ≡ φ_{t-1}+h_t (mod 7), or only absent from this realisation?
N2-V0102 · L0883 · B16 · V · לביצוע · מקור: —
    צפוי: note on 4(c): all 1,748 step vectors are distinct, so every group of size ≥ 2 is multi-valued; single-valued groups are exactly singletons.
N2-V0103 · L0884 · B16 · V · לביצוע · מקור: —
    צפוי: (r,C_{t-1}): groups of size >= 2: 21, of which single-valued: 0 ; singletons: 0
N2-V0104 · L0885 · B16 · V · לביצוע · מקור: —
    צפוי: (r,C_{t-1},C_t): groups of size >= 2: 132, of which single-valued: 0 ; singletons: 9
N2-V0105 · L0886 · B16 · V · לביצוע · מקור: —
    צפוי: (r,C_{t-1},C_t,phi_t,h_t): groups of size >= 2: 205, of which single-valued: 0 ; singletons: 116
N2-V0106 · L0890 · B16 · V · לביצוע · מקור: —
    צפוי: base-cell pairs (a,b) on occupied cells allowed by the law: 104 ; used: 44 ; allowed but unused: 60 ; used but not allowed: 0
N2-V0107 · L0891 · B16 · V · לביצוע · מקור: —
    צפוי: allowed-but-unused pairs: [((0, 2), (0, 21)), ((0, 2), (3, 3)), ((0, 2), (4, 11)), ((0, 2), (4, 39)), ((0, 4), (0, 21)), ((0, 4), (3, 3)), ((0, 4), (4, 4)), ((0, 4), (4, 11)), ((0, 4), (4, 39)), ((0, 4), (5, 5)), ((0, 5), (0, 21)), ((0, 5),
N2-V0108 · L0893 · B16 · V · לביצוע · מקור: —
    צפוי: DONE-7
N2-F0109 · L0896 · B17 · F · לביצוע · מקור: —
    צפוי: 5:phi_t = d_t mod 7 and phi_t = phi_{t-1} + h_t (mod 7): True (on all 1748 steps)
N2-F0110 · L0897 · B17 · F · לביצוע · מקור: —
    צפוי: 12:is the next step h_{t+1} a function of the base point b_t? base points with one next step: 14 of 22
N2-F0111 · L0898 · B17 · F · לביצוע · מקור: —
    צפוי: 16:is the regime a function of the base point (phi, h)? base points carrying more than one regime: 7 of 22 -> {(4, 4): ['r1', 'r2', 'r3'], (0, 3): ['r1', 'r2'], (1, 4): ['r2', 'r3'], (4, 3): ['r2', 'r
N2-F0112 · L1074 · B20 · F · לביצוע · מקור: —
    צפוי: is the regime a function of the base point (phi, h)? base points carrying more than one regime: 7 of 22 -> {(4, 4): ['r1', 'r2', 'r3'], (0, 3): ['r1', 'r2'], (1, 4): ['r2', 'r3'], (4, 3): ['r2', 'r3'], (0, 2): ['r2', 'r3'], (2, 2): ['r2', 'r3'], (4, 2): ['r2', 'r3']}
N2-F0113 · L1115 · B20 · F · לביצוע · מקור: —
    צפוי: לפי חוק D1 של הקורפוס, ‏s_{n+1} = Θ(H_n, t_{n+1}). המעבר תלוי בזמן ובהיסטוריה, ולכן אינו מפה ‏Ω_r ⊸ Ω_r.
N2-F0114 · L1117 · B20 · F · לביצוע · מקור: —
    צפוי: **P-𝓛1.1 `[משפט, מחושב]`** יחס העוקבים הנצפה על הסיב לבדו, ‏{(s_n, s_{n+1})} עם ‏s = (x,C), **אינו חלקי-פונקציונלי ב-GMR3**: יש מצב אחד עם שני עוקבים שונים. בשאר עשרת המשטרים אין עד סותר. ב-GMR11 הסיבה היא שאף מצב אינו חוזר, ולכן זו **אינה ראיה לדטרמיניזם** (`test_observed_successor_relation_per_regime`).
N2-V0115 · L1119 · B20 · V · לביצוע · מקור: kim3/skew.py
    צפוי: **D-𝓛1.1 `[אקסיומה]` מכפלה מוטה** (‏`kim3/skew.py`):
N2-F0116 · L1120 · B20 · F · לביצוע · מקור: —
    צפוי: - בסיס ‏(B, σ): ‏σ: B → B חד-ערכית, נתונה מבחוץ (לוח השנה). היא **אינה קוראת את הסיב**.
N2-F0117 · L1122 · B20 · F · לביצוע · מקור: —
    צפוי: - חוק: ‏Π_r : B × Ω_r ⊸ Ω_r. מחזיר קבוצה, ואולי יותר מאיבר אחד.
N2-F0118 · L1123 · B20 · F · לביצוע · מקור: —
    צפוי: - מכפלה מוטה: ‏**Π̂_r(b,s) := {(σ(b), s′) : s′ ∈ Π_r(b,s)}**, ‏Π̂_r : X̂_r ⊸ X̂_r, ‏X̂_r := B × Ω_r.
N2-F0119 · L1125 · B20 · F · לביצוע · מקור: —
    צפוי: **P-𝓛1.2 `[משפט]`** ‏Π̂_r היא מפה רב-ערכית על קבוצה אחת, וזו הצורה ש-D5 דורש. ‏Π_r בלי b אינה מפה ‏Ω_r ⊸ Ω_r. לכן כל חישוב משליך  את הבסיס מחשב אובייקט אחר.
N2-V0120 · L1289 · B22 · V · לביצוע · מקור: —
    צפוי: (phi_n, Delta)                              19             13             1             0
N2-V0121 · L1290 · B22 · V · לביצוע · מקור: —
    צפוי: (phi_n, Delta, |overlap|)                   55             40             4             0
N2-V0122 · L1291 · B22 · V · לביצוע · מקור: —
    צפוי: (x_n, phi_n, Delta)                       1498              0             0             0
N2-F0123 · L1307 · B23 · F · לביצוע · מקור: —
    צפוי: לפיכך, בכתיב של ‏[A §3.5], ועם ‏b = (φ_n, φ_{n+1}, ⌊h_n/7⌋) ו-c = c(b):
N2-V0124 · L1314 · B23 · V · לביצוע · מקור: —
    צפוי: 2. **‏Π מכיל את העוקב האמיתי** בכל 1,748 המעברים של ‏S11 — זאת בדיקה שהמקור הריץ, ולא טענה.
N2-V0125 · L1331 · B23 · V · לביצוע · מקור: kim2_code/yes_no_verify.out
    צפוי: 6:PASS Q1.40 reader-states-used : 4556 | הקורא ביקר 4,556 מצבי סיכום ל-4,557 מעברים; כולם מתוך Omega x 7 סופי
N2-F0126 · L1335 · B23 · F · לביצוע · מקור: kim2_code/regularity_test.out
    צפוי: 8:R120 | PASS | Z1 phi_{n+1} = phi_n + h_n (mod 7): a 7-state counter | got (4547, 4547) | want (4547, 4547)
N2-V0127 · L1336 · B23 · V · לביצוע · מקור: kim2_code/regularity_test.out
    צפוי: 9:R121 | REPORT | window of each law | M1-M4, S1-S5, Z2, Z3, Z4, Y1 are per record; Z1, L2, L3 and the 117 Theta constraints relate record n to n+1. Window <= 2, so a summary state of (previous record, phi) suffices
N2-F0128 · L1364 · B25 · F · לביצוע · מקור: —
    צפוי: 24:    defs=sum(1 for n in nodes if re.match(r'^(Def|M\d|Z\d|SH|AP|A1|Θ|r@|t@|φ|s_n|RAW|REG|T$|C\b|X\b|G\b|E\d|N\d|K\d|B\d|F\d|S\d)',n))
N2-F0129 · L1634 · B33 · F · לביצוע · מקור: —
    צפוי: 1	פונקציית המעבר, Θ ≡ Γ	s_{n+1} = Θ(H_n, t_{n+1})	מפורש בכותרת "פונקציית המעבר Γ ≡ Θ", אבל "הצורה של Θ לא נקבעה".
N2-F0130 · L1635 · B33 · F · לביצוע · מקור: —
    צפוי: 2	פילטר מותנה מחלקה	Θ_0 = S; ‏𝒞 = S ∩ {m′−m_n ∈ A_7} ∩ 𝒞_geometry ∩ 𝒞_time	מפורש ומבצעי: בטבלת החוקים יש עמודה "L/Θ", ו"הסינון Θ מצמצם ב-39 מתוך 1,748 מעברים".
N2-F0131 · L1636 · B33 · F · לביצוע · מקור: —
    צפוי: 3	מכפלה משופעת (skew product)	Θ(b, x) = (θ(b), T_b(x)), ‏θ(φ, Δ) = φ + Δ mod 7	מפורש כנוסחה, אבל המעמד חלוק: "[מוכח כסיווג]" מול "השערת המנגנון שלך (S017)".
N2-F0132 · L1678 · B34 · F · לביצוע · מקור: —
    צפוי: U05.21419	חישוב	- **חישוב**: קריאת 1,749 שורות S11. לכל תצפית: t, φ, x, C, m = Φ(x, C), j = #{x_k < C}, f = |π⁻¹(m)| ו-inner = [C ∈ x]. הקוד בודק בעזרת `assert` ש-Ψ⁻¹ משחזר את (x, C), שסכום m הוא 36 ושכל רכיביו ≥ 0, וש-inner ⇔ קיים k פני
N2-V0133 · L1790 · B36 · V · לביצוע · מקור: —
    צפוי: | Θ, משמעות 2 | **סינון**: לכל מחלקת מעבר, תת-קבוצה של S | Θ₀ = S (L1–L4 לא מצמצמים). מצמצם ב-39 מתוך 1,748 מעברים. |
N2-F0134 · L1791 · B36 · F · לביצוע · מקור: —
    צפוי: | Θ, משמעות 3 | **העתקה** 𝓑 × 𝒟 → 𝓑 × 𝒟 (מכפלה משופעת) | Θ(b, x) = (θ(b), T_b(x)), ‏b = (φ, Δ), ‏θ(φ, Δ) = φ + Δ mod 7. ‏T_b: 𝒟 → 𝒟 לא נתונה במפורש. |
N2-F0135 · L1805 · B36 · F · לביצוע · מקור: —
    צפוי: | φ | **פונקציה** ℤ → ℤ₇ | φ = t mod 7 (ראשון = 0). בהגדרה 2.1: ‏(t − 1) mod 7 |
N2-F0136 · L1806 · B36 · F · לביצוע · מקור: —
    צפוי: | week | **פונקציה** ℤ → ℤ | week(t) = t − ((t mod 7 + 1) mod 7): ה-t של השבת האחרונה ≤ t. ✓ זהה בשתי הנוסחאות. |
N2-F0137 · L1880 · B37 · F · לביצוע · מקור: —
    צפוי: - **Θ במשמעות 1 (זהה ל-Γ) — פונקציית המעבר.** העתקה מהזיכרון הפעיל ומהזמן הבא אל המצב הבא. **המקור קובע את הקלט ואת הפלט, אבל לא את הצורה.**
N2-V0138 · L1881 · B37 · V · לביצוע · מקור: —
    צפוי: - **Θ במשמעות 2 — סינון.** לכל מחלקת מעבר, תת-קבוצה של S:
N2-V0139 · L1883 · B37 · V · לביצוע · מקור: —
    צפוי: - בפועל הסינון מצמצם רק ב-39 מתוך 1,748 מעברים.
N2-F0140 · L1884 · B37 · F · לביצוע · מקור: —
    צפוי: - **Θ במשמעות 3 — מכפלה משופעת.** העתקה מזוגות (b, x) לזוגות (b, x):
N2-F0141 · L1885 · B37 · F · לביצוע · מקור: —
    צפוי: - b = (φ, Δ) הוא חלק הזמן, והוא מתקדם לפי θ(φ, Δ) = φ + Δ mod 7.
N2-F0142 · L1896 · B37 · F · לביצוע · מקור: —
    צפוי: - **φ** הוא היום בשבוע, t mod 7, כש-ראשון = 0.
N2-F0143 · L1897 · B37 · F · לביצוע · מקור: —
    צפוי: - **week(t)** הוא מספר היום של השבת האחרונה שלפני t או שווה לו. שתי הנוסחאות שבמקור נותנות בדיוק את אותה פונקציה; בדקתי.
N2-V0144 · L1956 · B37 · V · לביצוע · מקור: GEO/4_time_layer_v6.py
    צפוי: φ: ראשון = 0 … שבת = 6	GEO/4_time_layer_v6.py	GEO_OUT/4_time_layer_v6.txt, שורה 4
N2-F0145 · L2011 · B39 · F · לביצוע · מקור: /tmp/claude-0/s/026584633241/scratchpad/comp/run/10_identity.rerun.txt
    צפוי: F=/tmp/claude-0/s/026584633241/scratchpad/comp/run/10_identity.rerun.txt; sed -n 98,131p $F | cut -c1-220; echo ....; sed -n 180,262p $F | cut -c1-240
N2-V0146 · L2813 · B54 · V · לביצוע · מקור: —
    צפוי: | ‏N_D | (φ_t, Δ) | 14 מתוך 14 | 1,740 מתוך 1,748 |
N2-V0147 · L2814 · B54 · V · לביצוע · מקור: —
    צפוי: | ‏N_D | (φ_t, Δ, חודש עברי) | 78 מתוך 78 | 1,728 |
N2-V0148 · L2815 · B54 · V · לביצוע · מקור: —
    צפוי: | ‏N_D | (φ_t, Δ, שנה מטונית) | 93 מתוך 93 | 1,700 |
N2-V0149 · L2816 · B54 · V · לביצוע · מקור: —
    צפוי: | ‏N_J1 | (φ_t, Δ) | 12 מתוך 13 | 1,222 מתוך 1,231 |
N2-V0150 · L2817 · B54 · V · לביצוע · מקור: —
    צפוי: | ‏N_J2 | (φ_t, Δ) | 8 מתוך 12 | 387 מתוך 411 |
N2-V0151 · L2872 · B56 · V · לביצוע · מקור: —
    צפוי: - **מה לא כוסה:** החיפוש עבר את מגבלת הזמן, ו**החלק של Mor99 בהרצה הזאת לא רץ בכלל**. בתשובה הקודמת לא ידעתי את זה.
N2-V0152 · L2898 · B56 · V · לביצוע · מקור: —
    צפוי: | N_D (כל D) | (φ_t, Δ) | 14 מתוך 14 | 1,740 מתוך 1,748 |
N2-V0153 · L2899 · B56 · V · לביצוע · מקור: —
    צפוי: | N_D | עם חודש עברי | 78 מתוך 78 | 1,728 |
N2-V0154 · L2901 · B56 · V · לביצוע · מקור: —
    צפוי: | N_J1 | (φ_t, Δ) | 12 מתוך 13 | 1,222 מתוך 1,231 |
N2-V0155 · L2902 · B56 · V · לביצוע · מקור: —
    צפוי: | N_J2 | (φ_t, Δ) | 8 מתוך 12 | 387 מתוך 411 |
N2-V0156 · L2995 · B60 · V · לביצוע · מקור: —
    צפוי: | מצבי התחלה | ‏"distinct X: 28 of 28" בתחילות הבלוקים | 06_regimes_clocks §4 |
N2-V0157 · L3082 · B62 · V · לביצוע · מקור: —
    צפוי: | ‏(x_n, φ_n, Δ) קובע את דפוס המקור של x_{n+1} | 1,498 הקשרים, 0 סותרים | out_11:24 |
N2-V0158 · L3093 · B62 · V · לביצוע · מקור: —
    צפוי: | מספיקים מצבים סופיים | ‏δ_φ הוא מונה בן 7 מצבים (4547/4547); חלון ≤ 2; חסם ‏\|Ω\|·7 = 113,479,786 | regularity R120–R122 |
N2-V0159 · L3095 · B62 · V · לביצוע · מקור: —
    צפוי: | מימוש לפי זיכרון של C | ‏GMR11: ‏k* = 8, ‏1,699 הקשרים, 0 סתירות. בשאר המשטרים k* בין 3 ל-6 | 04_maps |
N2-F0160 · L3098 · B62 · F · לביצוע · מקור: —
    צפוי: **ראיה תומכת: האלפבית Σ צריך לכלול לוח שנה.**
N2-V0161 · L3102 · B62 · V · לביצוע · מקור: —
    צפוי: | קלט לוח שנה מוריד סתירות | ‏GMR11: מ-15 ל-6. ‏GMR7–9: מ-3/1/3 ל-0 | 07 |
```

## N3 · צעדים: אלגברה וגאומטריה — 45 משימות (0 מוחרגות)

**שיטה:** וקטורי צעד מדויקים בשלמים על GMR11; hull/פאות בחשבון מדויק; ספירות לפי משטר

```text
N3-F0001 · L0099 · B04 · F · לביצוע · מקור: —
    צפוי: dZ_Delta	[col=קטגוריה] מדד דינמי במערכת: dz Std Dev | משמעות מתמטית / פיזיקלית במודל: עוצמת התנודתיות והסטיות בין צעדים	| dZ_Delta | dz Std Dev | 15,818,695.70 | עוצמת התנודת
N3-F0002 · L0102 · B04 · F · לביצוע · מקור: —
    צפוי: dZ_Delta	[col=קטגוריה] מדד דינמי במערכת: dz Lag-1 Autocorrelation | משמעות מתמטית / פיזיקלית במודל: אפקט תנופה והיפוך כיוון (Momentum / Repulsion): תיקון כיוון בצעד העוקב	| dZ
N3-F0003 · L0150 · B05 · F · לביצוע · מקור: —
    צפוי: ################ 3. STEP VECTORS delta s = s_{t+1} - s_t in A6, per regime of the arriving element ################
N3-F0004 · L0151 · B05 · F · לביצוע · מקור: —
    צפוי: r1: steps 1137 ; distinct delta s 1137 ; sum(delta s) = 0 on 1137 ; L1 norm min 6 max 60 ; lattice index in A6: 1
N3-F0005 · L0152 · B05 · F · לביצוע · מקור: —
    צפוי: r2: steps 447 ; distinct delta s 447 ; sum(delta s) = 0 on 447 ; L1 norm min 6 max 56 ; lattice index in A6: 1
N3-F0006 · L0153 · B05 · F · לביצוע · מקור: —
    צפוי: r3: steps 164 ; distinct delta s 164 ; sum(delta s) = 0 on 164 ; L1 norm min 8 max 52 ; lattice index in A6: 1
N3-F0007 · L0156 · B05 · F · לביצוע · מקור: —
    צפוי: r1: (a) s_{t+1} is a permutation (S7, Weyl group of A6) of s_t: 2 of 1137 steps ; most used sigma: [((3, 4, 6, 0, 1, 2, 5), 1)]
N3-F0008 · L0157 · B05 · F · לביצוע · מקור: —
    צפוי: (b) delta s is a function of C_t: cells with a single delta s 0 of 7 ; of (C_t, C_{t+1}): 0 of 49 (cells with >= 2 steps: 49, all of them carry several delta s: True)
N3-F0009 · L0158 · B05 · F · לביצוע · מקור: —
    צפוי: r2: (a) s_{t+1} is a permutation (S7, Weyl group of A6) of s_t: 1 of 447 steps ; most used sigma: [((0, 6, 3, 5, 2, 1, 4), 1)]
N3-F0010 · L0160 · B05 · F · לביצוע · מקור: —
    צפוי: r3: (a) s_{t+1} is a permutation (S7, Weyl group of A6) of s_t: 0 of 164 steps ; most used sigma: []
N3-F0011 · L0161 · B05 · F · לביצוע · מקור: —
    צפוי: (b) delta s is a function of C_t: cells with a single delta s 0 of 7 ; of (C_t, C_{t+1}): 7 of 48 (cells with >= 2 steps: 41, all of them carry several delta s: True)
N3-V0012 · L0165 · B05 · V · לביצוע · מקור: —
    צפוי: layers (lattice distance to the boundary of 31*Delta_6 = min_i s_i), per regime:
N3-V0013 · L0169 · B05 · V · לביצוע · מקור: —
    צפוי: step polytope r1: dim 6 ; vertices 254 of 1137 steps ; facets 16782 ; volume 85242702.4 ; 0 in the interior: True
N3-V0014 · L0170 · B05 · V · לביצוע · מקור: —
    צפוי: step polytope r2: dim 6 ; vertices 167 of 447 steps ; facets 8836 ; volume 38819008.0 ; 0 in the interior: True
N3-V0015 · L0171 · B05 · V · לביצוע · מקור: —
    צפוי: step polytope r3: dim 6 ; vertices 101 of 164 steps ; facets 4687 ; volume 17402549.8 ; 0 in the interior: True
N3-F0016 · L0279 · B06 · F · לביצוע · מקור: —
    צפוי: 133:4. ALGEBRAIC LAYER: step vectors δs_t = s_t − s_{t−1} in A6 = {v in Z^7 : Σv = 0}, regime of the step = regime of the arrival point
N3-F0017 · L0283 · B06 · F · לביצוע · מקור: —
    צפוי: 161:5. GEOMETRIC LAYER: step polytopes conv{δs_t : r_t = k} ⊂ A6 ⊗ R
N3-V0018 · L0301 · B07 · V · לביצוע · מקור: —
    צפוי: A6c_week_wraps A7_skew_product A8a_cloud_4558 A8b_cloud_31Delta6 A8c_cloud_31Delta6_C7 A9_identity_points_transitions V1_verdicts V2_audit_pasted_answer V3_joint_facts V4_check_three_component_premise V5_element_components; do
N3-F0019 · L0899 · B17 · F · לביצוע · מקור: —
    צפוי: 26:     (b) delta s is a function of C_t: cells with a single delta s 0 of 7 ; of (C_t, C_{t+1}): 0 of 49 (cells with >= 2 steps: 49, all of them carry several delta s: True)
N3-F0020 · L0900 · B17 · F · לביצוע · מקור: —
    צפוי: 28:     (b) delta s is a function of C_t: cells with a single delta s 0 of 7 ; of (C_t, C_{t+1}): 0 of 49 (cells with >= 2 steps: 49, all of them carry several delta s: True)
N3-F0021 · L0901 · B17 · F · לביצוע · מקור: —
    צפוי: 30:     (b) delta s is a function of C_t: cells with a single delta s 0 of 7 ; of (C_t, C_{t+1}): 7 of 48 (cells with >= 2 steps: 41, all of them carry several delta s: True)
N3-V0022 · L1208 · B21 · V · לביצוע · מקור: 06_regimes_clocks.out
    צפוי: - **6 מול 8 בלוקים ב-S11:** ‏05 משמיט בלוקים בלי צעד. לפי `06_regimes_clocks.out`, הבלוקים 1 ו-5 מכילים רשומה אחת כל אחד.
N3-V0023 · L1614 · B32 · V · לביצוע · מקור: —
    צפוי: * כללי השייכות הם פאות: תמונת S11 היא הפוליטופ P_128, עם 128 פאות, 79 קודקודים ו-465 צלעות. הפאות מתחלקות לשבע משפחות, F1–F7.
N3-V0024 · L1619 · B32 · V · לביצוע · מקור: —
    צפוי: * הצעד m_{n+1} − m_n נמצא תמיד בסריג A_7,.
N3-V0025 · L1631 · B33 · V · לביצוע · מקור: —
    צפוי: δm- פוליטופ הצעדים δm ב-A_7". זה אותו אובייקט כמו Δm.
N3-V0026 · L1645 · B33 · V · לביצוע · מקור: —
    צפוי: −0.6979	הוצג כשיפוע של "נוסחת הצעד הצפוי" (dz_{t+1} = −0.6979·dz_t − 1,328.45, "דורש בירור"). אותו מספר, −0.6978, נרשם במקום אחר כ-corr(z, Δz): מתאם בין הרמה לצעד.	W328
N3-V0027 · L1658 · B33 · V · לביצוע · מקור: —
    צפוי: * על אותה סדרה שבה r = −0.4728, שיפוע הצעד על הצעד הקודם יוצא בערך r. לכן −0.6979 אינו יכול להיות השיפוע הזה.
N3-V0028 · L1660 · B33 · V · לביצוע · מקור: —
    צפוי: * אותו מספר, −0.6978, רשום במקור כ-corr(z, Δz), מתאם בין הרמה לצעד (F0048, F0080).
N3-F0029 · L1682 · B34 · F · לביצוע · מקור: branch_docs/Mor/github-documentation-system-pm8w4q/domain_documentation_K7/registry/A6_report.md
    צפוי: U05.20367	y	- `Mor:claude/modest-cray-17n6ig:branch_docs/Mor/github-documentation-system-pm8w4q/domain_documentation_K7/registry/A6_report.md (+4 copies):11` — **DS (מערכות דינמיות בדידות).** ההעתקה הבסיסית היא Φ, ‏"המיזוג": (x, C) ↦ m. כאן y = sort(x ∪ {C}) ו-m = (y₁−1,
N3-F0030 · L1702 · B34 · F · לביצוע · מקור: —
    צפוי: U06.25982	P_j	A6-0194 CO-M4 CO מדד Φ על תא D_j m = A_j u + e_j, A_j = Dif·P_j (P_j תמורה) ; הפולינום האופייני של A_jᵀA_j זהה ב-7 התאים: מקדמים (1, −14, 78, −220, 330, −252, 84, −8) ⇒ ערכים סינגולריים זהים [I5] batch9_geometric_study/files/6_layer_check
N3-V0031 · L1774 · B36 · V · לביצוע · מקור: —
    צפוי: - **המקור** (U05.18645): "**זה תיאור של הקידוד Φ, לא של Θ**". כלומר Perm_j הוא אובייקט **מבני**: הוא אומר איך x ו-C יחד קובעים את m. הוא **לא** בוחר את הצעד הבא.
N3-F0032 · L1781 · B36 · F · לביצוע · מקור: —
    צפוי: | Δm ≡ δm | **וקטור** ב-A₇ | m_{n+1} − m_n |
N3-V0033 · L1874 · B37 · V · לביצוע · מקור: —
    צפוי: - **Δm, ובכתיב אחר δm — הצעד.** הוקטור m_{n+1} − m_n. הוא תמיד שייך ל-A₇.
N3-V0034 · L1909 · B37 · V · לביצוע · מקור: —
    צפוי: | −0.4728 | המתאם בין צעד לצעד הבא, corr(Δz_t, Δz_{t+1}) | W328 |
N3-V0035 · L1912 · B37 · V · לביצוע · מקור: —
    צפוי: | −0.6978 | המתאם בין הרמה z לצעד, corr(z, Δz) | W328 |
N3-V0036 · L1913 · B37 · V · לביצוע · מקור: —
    צפוי: | −0.5 | הערך הצפוי של המתאם בין צעדים כש-z אינו תלוי בעברו | חישוב תאורטי |
N3-V0037 · L1935 · B37 · V · לביצוע · מקור: analysis_scripts/facts4q.py
    צפוי: −0.4728 (מתאם בין צעד לצעד הבא ב-W328), ‏−0.6978 (מתאם בין z לצעד ב-W328)	analysis_scripts/facts4q.py	analysis_scripts/uploads/d20451ca-table7_sorted.csv (328 שורות)	.../scripts_14/expected_logs/facts4q.txt, זהה בבייטים
N3-F0038 · L1936 · B37 · F · לביצוע · מקור: BA/tests/T13_transitions.py
    צפוי: −0.484153 (מתאם בין צעדים ב-S11); בדיקת L1: ‏Σ של כל צעד = 0 ב-1,748 מתוך 1,748	BA/tests/T13_transitions.py	BA/data/jspreadsheet.xlsx, ‏segments.csv	BA/outputs/T13.txt, זהה
N3-V0039 · L1949 · B37 · V · לביצוע · מקור: pooled_dz.py
    צפוי: * pooled_dz.py מחשב את שיפוע ה-OLS האמיתי של צעד על הצעד הקודם ב-W328: ‏−0.4704, ולא −0.6979.
N3-V0040 · L1974 · B37 · V · לביצוע · מקור: GEO/3_space_identity.py
    צפוי: גודלי הסיבים f	GEO/3_space_identity.py	שורה 7: "[A6] PASS fibre sizes … sum to 16273488" ✓
N3-V0041 · L1983 · B37 · V · לביצוע · מקור: BA/tests/T13_transitions.py
    צפוי: L1: כל צעד שייך ל-A₇	BA/tests/T13_transitions.py	"steps = 1748", "steps with 1^T(G_{t+1}-G_t) != 0 = 0" ✓
N3-V0042 · L1984 · B37 · V · לביצוע · מקור: GEO/5_dynamics_checks.py
    צפוי: מרחק הצעד	GEO/5_dynamics_checks.py	שורה 12: "lattice move distance: min 3, max 30"
N3-V0043 · L3035 · B62 · V · לביצוע · מקור: —
    צפוי: * כשכתבתי "הכלל ל-919 הצעדים לא נמצא בפלטים", הפכתי את החלוקה הזאת לפער. זו הייתה טעות.
N3-V0044 · L3075 · B62 · V · לביצוע · מקור: —
    צפוי: | הצעדים δs יושבים בסריג A₆ ופורשים אותו | סכום 0; ‏lattice index 1 בכל אחד מ-r1, ‏r2 ו-r3 | A7 §3 |
N3-V0045 · L3076 · B62 · V · לביצוע · מקור: —
    צפוי: | נקודת הבסיס קובעת את הצעד הבא ואת המשטר הבא | ‏h הבא נקבע ב-14 מתוך 22 נקודות; המשטר הבא ב-12 מתוך 22 | A7 §1, §4(c) |
```

## N4 · שכבה קומבינטורית (SFT, מילים אסורות, הומולוגיה) — 37 משימות (0 מוחרגות)

**שיטה:** מילת המשטרים מהרשומות; ספירת בלוקים; מטריצת שכנות; פולינום אופייני fraction-free; ρ_spec מספרי ומסומן

```text
N4-V0001 · L0178 · B05 · V · לביצוע · מקור: —
    צפוי: forbidden 2-words: [] ; forbidden 3-words: 6 of 27 [('r1', 'r2', 'r1'), ('r1', 'r2', 'r3'), ('r1', 'r3', 'r1'), ('r2', 'r1', 'r2'), ('r3', 'r2', 'r1'), ('r3', 'r2', 'r3')]
N4-F0002 · L0179 · B05 · F · לביצוע · מקור: —
    צפוי: order-1 SFT on the regime alphabet: det(I - zA) = (1)z^0 + (-3)z^1 ; zeta(z) = 1/det(I - zA)
N4-F0003 · L0180 · B05 · F · לביצוע · מקור: —
    צפוי: topological entropy log2(lambda_max) = 1.584963 (lambda_max = 3.000000) [numerical eigenvalue, the only float step]
N4-F0004 · L0181 · B05 · F · לביצוע · מקור: —
    צפוי: order-2 SFT (states = allowed 2-words): entropy log2 = 1.237141
N4-V0005 · L0182 · B05 · V · לביצוע · מקור: —
    צפוי: directed path homology (GLMY, over Q) of the regime digraph: (dim H0, dim H1) = (1, 0)
N4-V0006 · L0183 · B05 · V · לביצוע · מקור: —
    צפוי: directed path homology of the base digraph on the 22 occupied base points: (dim H0, dim H1) = (1, 15)
N4-V0007 · L0185 · B05 · V · לביצוע · מקור: —
    צפוי: 180:6. COMBINATORIAL LAYER: the regime word and the base word as a subshift
N4-V0008 · L0186 · B05 · V · לביצוע · מקור: —
    צפוי: 190:minimal forbidden words (length ≤ 7): 123 ['121', '313', '1131', '1222', '1311', '2222', '2223', '2231', '2322', '2333', '3123', '3223', '3233', '12323', '12332', '13221', '13231', '13331', '21123', '21223', '21232', '21233'
N4-F0009 · L0187 · B05 · F · לביצוע · מקור: —
    צפוי: 191:  SFT of order 2 (vertices = allowed 1-blocks, 3 vertices): spectral radius λ = 3.000000, entropy log λ = 1.098612 nats (1.584963 bits), char.poly x**2*(x - 3)
N4-F0010 · L0188 · B05 · F · לביצוע · מקור: —
    צפוי: 194:  SFT of order 3 (vertices = allowed 2-blocks, 9 vertices): spectral radius λ = 2.769292, entropy log λ = 1.018592 nats (1.469517 bits), char.poly x**4*(x**2 + 1)*(x**3 - 3*x**2 + x - 1)
N4-F0011 · L0189 · B05 · F · לביצוע · מקור: —
    צפוי: 195:  SFT of order 4 (vertices = allowed 3-blocks, 25 vertices): spectral radius λ = 2.383673, entropy log λ = 0.868643 nats (1.253187 bits)
N4-F0012 · L0190 · B05 · F · לביצוע · מקור: —
    צפוי: 196:  SFT of order 5 (vertices = allowed 4-blocks, 58 vertices): spectral radius λ = 1.956432, entropy log λ = 0.671122 nats (0.968225 bits)
N4-F0013 · L0191 · B05 · F · לביצוע · מקור: —
    צפוי: 197:  SFT of order 6 (vertices = allowed 5-blocks, 97 vertices): spectral radius λ = 1.810190, entropy log λ = 0.593432 nats (0.856141 bits)
N4-V0014 · L0193 · B05 · V · לביצוע · מקור: —
    צפוי: 245:minimal forbidden words (≤7) that are IMPOSSIBLE in the full base Z/7 x H under the base law: ['121']
N4-V0015 · L0194 · B05 · V · לביצוע · מקור: —
    צפוי: 246:minimal forbidden words (≤7) that are IMPOSSIBLE on the 22 occupied cells under the base law: 1 ['121']
N4-V0016 · L0195 · B05 · V · לביצוע · מקור: —
    צפוי: 247:the remaining 122 minimal forbidden words are realisable by the base law and are absent from this realisation only
N4-V0017 · L0822 · B16 · V · לביצוע · מקור: —
    צפוי: 6. COMBINATORIAL LAYER: the regime word and the base word as a subshift
N4-V0018 · L0832 · B16 · V · לביצוע · מקור: —
    צפוי: minimal forbidden words (length ≤ 7): 123 ['121', '313', '1131', '1222', '1311', '2222', '2223', '2231', '2322', '2333', '3123', '3223', '3233', '12323', '12332', '13221', '13231', '13331', '21123', '21223', '21232', '21233', '21322', '21
N4-F0019 · L0833 · B16 · F · לביצוע · מקור: —
    צפוי: SFT of order 2 (vertices = allowed 1-blocks, 3 vertices): spectral radius λ = 3.000000, entropy log λ = 1.098612 nats (1.584963 bits), char.poly x**2*(x - 3)
N4-F0020 · L0834 · B16 · F · לביצוע · מקור: —
    צפוי: zeta function ζ(z) = 1/det(I - zA) = -1/(3*z - 1) | A = [[1, 1, 1], [1, 1, 1], [1, 1, 1]]
N4-F0021 · L0836 · B16 · F · לביצוע · מקור: —
    צפוי: SFT of order 3 (vertices = allowed 2-blocks, 9 vertices): spectral radius λ = 2.769292, entropy log λ = 1.018592 nats (1.469517 bits), char.poly x**4*(x**2 + 1)*(x**3 - 3*x**2 + x - 1)
N4-F0022 · L0837 · B16 · F · לביצוע · מקור: —
    צפוי: SFT of order 4 (vertices = allowed 3-blocks, 25 vertices): spectral radius λ = 2.383673, entropy log λ = 0.868643 nats (1.253187 bits)
N4-F0023 · L0838 · B16 · F · לביצוע · מקור: —
    צפוי: SFT of order 5 (vertices = allowed 4-blocks, 58 vertices): spectral radius λ = 1.956432, entropy log λ = 0.671122 nats (0.968225 bits)
N4-F0024 · L0839 · B16 · F · לביצוע · מקור: —
    צפוי: SFT of order 6 (vertices = allowed 5-blocks, 97 vertices): spectral radius λ = 1.810190, entropy log λ = 0.593432 nats (0.856141 bits)
N4-V0025 · L0865 · B16 · V · לביצוע · מקור: —
    צפוי: edge-shift entropy of the base graph (0/1 adjacency): λ = 2.562017, log λ = 0.940795 nats
N4-V0026 · L0867 · B16 · V · לביצוע · מקור: —
    צפוי: regime digraph (loops dropped for path homology): edges [(1, 2), (1, 3), (2, 1), (2, 3), (3, 1), (3, 2)]
N4-F0027 · L0868 · B16 · F · לביצוע · מקור: —
    צפוי: GLMY path homology over Q: dim H0, H1, H2 = [1, 0, 0] | dim Ω_k = {0: 3, 1: 6, 2: 12, 3: 24}
N4-F0028 · L0869 · B16 · F · לביצוע · מקור: —
    צפוי: base digraph on 22 occupied cells, 44 edges: GLMY dim H0, H1 = [1, 15] | dim Ω_k = {0: 22, 1: 44, 2: 14}
N4-V0029 · L0872 · B16 · V · לביצוע · מקור: —
    צפוי: weekly macro-word over 819 weeks; alphabet of weekly compositions (phase sets): 13 symbols
N4-V0030 · L0873 · B16 · V · לביצוע · מקור: —
    צפוי: distinct weekly 1-blocks: 13
N4-V0031 · L0874 · B16 · V · לביצוע · מקור: —
    צפוי: distinct weekly 2-blocks: 48
N4-V0032 · L0875 · B16 · V · לביצוע · מקור: —
    צפוי: distinct weekly 3-blocks: 99
N4-V0033 · L0876 · B16 · V · לביצוע · מקור: —
    צפוי: distinct weekly 4-blocks: 166
N4-V0034 · L0887 · B16 · V · לביצוע · מקור: —
    צפוי: minimal forbidden words (≤7) that are IMPOSSIBLE in the full base Z/7 x H under the base law: ['121']
N4-V0035 · L0888 · B16 · V · לביצוע · מקור: —
    צפוי: minimal forbidden words (≤7) that are IMPOSSIBLE on the 22 occupied cells under the base law: 1 ['121']
N4-V0036 · L0889 · B16 · V · לביצוע · מקור: —
    צפוי: the remaining 122 minimal forbidden words are realisable by the base law and are absent from this realisation only
N4-V0037 · L1615 · B32 · V · לביצוע · מקור: —
    צפוי: * הטווחים והחורים (M2) הם חיתוך של P_128 עם על-מישורים של סכומי קידומת. החורים הם ערכים אסורים, למשל Hol_x_2 = {29, 30, 31, 33}.
```

## N5 · מרחב נגזר 𝒞₁₇₄₉ ו-P₁₂₈ — 21 משימות (0 מוחרגות)

**שיטה:** מסלול B דרך unrank על 𝒟 (זרם, בלי טבלה) ומסלול A על Λ; השוואת קבוצות z

```text
N5-V0001 · L0436 · B09 · V · לביצוע · מקור: C1_build.py
    צפוי: python3 -I -u C1_build.py     > out_C1_build.txt      # כ-5 דקות
N5-V0002 · L0437 · B09 · V · לביצוע · מקור: C1_validate.py
    צפוי: python3 -I -u C1_validate.py  > out_C1_validate.txt   # כ-50 דקות על 4 ליבות
N5-V0003 · L0438 · B09 · V · לביצוע · מקור: C2_algebraic.py
    צפוי: python3 -I -u C2_algebraic.py > out_C2_algebraic.txt  # פחות מדקה
N5-V0004 · L0445 · B09 · V · לביצוע · מקור: s11.json
    צפוי: | `s11.json` | `ced0632e…` | `step1749_analysis/` (‏1,749 רשומות של S11) |
N5-V0005 · L0446 · B09 · V · לביצוע · מקור: P128_facets.csv
    צפוי: | `P128_facets.csv` | `4b8c30a7…` | `step1749_analysis/` (‏128 אי־שוויונות `a·(m₀..m₆) ≤ b`) |
N5-V0006 · L0451 · B09 · V · לביצוע · מקור: —
    צפוי: - ב־`x` יש 6 ערכים שונים בטווח 1..37, ו־`C` בטווח 1..7.
N5-V0007 · L0453 · B09 · V · לביצוע · מקור: —
    צפוי: - בקובץ הפאות יש 128 שורות, ובכל שורה 8 ערכים בדיוק.
N5-F0008 · L0463 · B09 · F · לביצוע · מקור: —
    צפוי: - **מסלול A, מהסריג.** עוברים על כל `m ∈ Λ` עם `m ≥ 0`. אלה ‏`C(43,7) = 32,224,114` נקודות.
N5-F0009 · L0466 · B09 · F · לביצוע · מקור: —
    צפוי: **בדיקת מסלול A:** ‏`|P₁₂₈ ∩ Λ|` שווה ל־10,898,616, כמו `|S|` במאגר.
N5-V0010 · L0468 · B09 · V · לביצוע · מקור: —
    צפוי: **התוצאה:** שני המסלולים נותנים את אותה קבוצת `z` בדיוק, ‏**`|𝒞₁₇₄₉| = 16,244,296` מצבים**, שהם ‏10,886,487 ערכי `m` שונים.
N5-F0011 · L0474 · B09 · F · לביצוע · מקור: —
    צפוי: | `ΔC ∈ [−6,6]` | ‏`C ∈ 1..7` |
N5-F0012 · L0475 · B09 · F · לביצוע · מקור: —
    צפוי: | `m ∈ P₁₂₈ ∩ Λ` | ‏`S = Φ(𝒟)` |
N5-V0013 · L0477 · B09 · V · לביצוע · מקור: C1_validate.py
    צפוי: **`C1_validate.py`:** החסמים נלמדים על המעברים 0..1499 בלבד ונבדקים על 1500..1747. בנוסף הקוד בודק:
N5-F0014 · L0485 · B09 · F · לביצוע · מקור: —
    צפוי: - ‏`z mod 7 = C − 1`.
N5-F0015 · L1683 · B34 · F · לביצוע · מקור: branch_docs/Mor/github-documentation-system-pm8w4q/formal_system_mapping/00_MAPPING.md
    צפוי: U05.20369	y	- `Mor:claude/modest-cray-17n6ig:branch_docs/Mor/github-documentation-system-pm8w4q/formal_system_mapping/00_MAPPING.md (+3 copies):58` — `Φ: 𝒟 → Q ∩ Λ`, ‏`Φ(x,C) = m` כאשר `y = sort(x ∪ {C})` ו-`m = (y₁−1, y₂−y₁, …, y₇−y₆, 37−y₇)`.
N5-F0016 · L1684 · B34 · F · לביצוע · מקור: branch_docs/Mor/serene-meitner-ufbwlj/unified_units/01_POSITIVE_UNITS.md
    צפוי: U05.20374	y	- `Mor:claude/modest-cray-17n6ig:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/01_POSITIVE_UNITS.md (+3 copies):219` — - Φ(x,C) = m, כאשר y = sort(x∪{C}) ו־m = (y₁−1, y₂−y₁, …, 37−y₇) ∈ Q∩Λ.
N5-F0017 · L1693 · B34 · F · לביצוע · מקור: —
    צפוי: U05.20368	y	- y = sort(x ∪ {C}), ‏m = Φ(x, C) = (y₁−1, y₂−y₁, …, y₇−y₆, 37−y₇) ∈ Q ∩ Λ, כאשר Q = 36Δ₇.
N5-F0018 · L1694 · B34 · F · לביצוע · מקור: —
    צפוי: U05.20648	Φ	- Φ: D → Λ = 36Δ₇ ∩ ℤ⁸, ו-Ψ = (Φ, j).
N5-F0019 · L1699 · B34 · F · לביצוע · מקור: —
    צפוי: U06.23908	F1	83d77e9366c4ce7aced76594a05858d97d5394fc py 64 he_theorem c("PG","בדיקה","שלמות P∩ℤ^d","S_dup ⊂ ∂P₁₂₈","m_k = 0 (k∈{1..6}) ו-m_k ≥ 0 היא פאה (F1) ; אין נקודת S_dup בממד 7","[מוכח]+[ממצה] משפט 4.2 ; [I4]",143,"213",scope=SP_)
N5-V0020 · L1700 · B34 · V · לביצוע · מקור: —
    צפוי: U06.25966	P_128	<td>929 רשומות על פאת־על של P₁₂₈ (s_k = 0, ‏m_k = 0, או רוויה של חסם),
N5-V0021 · L1971 · B37 · V · לביצוע · מקור: GEO/4_time_layer_v6.py
    צפוי: Φ ו-Ψ	GEO/4_time_layer_v6.py	שורה 3: "D, Phi, Psi, pi, P_128 validated on all 1749 observations"
```

## N6 · מכונת Mealy, SAT, MDL — 254 משימות (0 מוחרגות)

**שיטה:** קידוד PB-SAT בדיוק-אחד; SAT מאומת בהרצה חוזרת ובבדיקת פלטים כפויים; UNSAT מאומת ב-DRAT או בחסם קליקה בלתי-תלוי

```text
N6-V0001 · L0016 · B03 · V · לביצוע · מקור: —
    צפוי: 18 label	INTERRUPTED	head::	התהליך נעצר בהפעלה מחדש של המכונה (נמצא 2026-12-01 20:40 UTC)	INTERRUPTED: התהליך נעצר בהפעלה מחדש של המכונה (נמצא 2026-12-01 20:40 UTC).
N6-V0002 · L0017 · B03 · V · לביצוע · מקור: —
    צפוי: 18  λ = −0.636; Z Inertia r = 0.529; N_viable ≈ 16,273,488 במשטר המודרני; 'מכונת מצבים דטרמיניסטית (Finite State Machine)'
N6-F0003 · L0018 · B03 · F · לביצוע · מקור: —
    צפוי: 14 �ן 8, C003, E_valid). הבדיקות עצמן נעשו בשיחה הזו: העתקות שמתאפסות בכל פער; מכונת Mealy עם איפוס; r1 עד r3
N6-F0004 · L0019 · B03 · F · לביצוע · מקור: —
    צפוי: 14  ‏C003, ‏E_valid). הבדיקות עצמן נעשו בשיחה הזו: העתקות שמתאפסות בכל פער; מכונת Mealy עם איפוס; ‏r1 עד r3
N6-V0005 · L0020 · B03 · V · לביצוע · מקור: —
    צפוי: 12 ock C1: on most days there is no record, so	P2-003144 PG-C6 PG חישוב התאמה מלאה הכרעה נדרשת D3: מכונת Mealy (2.8) – סריקה מלאה אפשרית ל-1 ו-2 מצבים בכל היטל, ול-3 מצבים רק בהיטלים בינאריי
N6-F0006 · L0021 · B03 · F · לביצוע · מקור: —
    צפוי: 11 label	E14	table:c0	[col=#] הנוסח השגוי: "מכונת Mealy עם איפוס רק ב-h ≥ 7 מפרה את A1 בכל גבול שבוע" (בשיחה הזו)
N6-V0007 · L0022 · B03 · V · לביצוע · מקור: —
    צפוי: 11  ‏"מכונת Mealy עם איפוס רק ב-h ≥ 7 מפרה את A1 בכל גבול שבוע" (בשיחה הזו)
N6-V0008 · L0023 · B03 · V · לביצוע · מקור: —
    צפוי: 9 y reduced fraction with 2 <= b <= B, B = 200	P2-003136 PG-C6 PG חישוב התאמה מלאה סעיף 2.8 (שלב 2): מכונת Mealy הנקראת לפי סמל שעון (משבצת מ-C3; פער מ-C1), הפלט = ההיטל; פרמטרים: "בלתי אפשרי ב�
N6-V0009 · L0024 · B03 · V · לביצוע · מקור: —
    צפוי: 9 POSSIBLE EXACTLY for large machines - see D3	P2-003136 PG-C6 PG חישוב התאמה מלאה סעיף 2.8 (שלב 2): מכונת Mealy הנקראת לפי סמל שעון (משבצת מ-C3; פער מ-C1), הפלט = ההיטל; פרמטרים: "בלתי אפשרי ב�
N6-V0010 · L0025 · B03 · V · לביצוע · מקור: —
    צפוי: 8  מכונת מצבים דו־שכבתית שהלוח מניע אותה (Skew Product). שלושה גלגלי שיניים
N6-V0011 · L0026 · B03 · V · לביצוע · מקור: —
    צפוי: 8  מאגר: במאגר: k = 13 הוא גודל המכונה, unknown (G045)
N6-V0012 · L0027 · B03 · V · לביצוע · מקור: —
    צפוי: 8  היחידה: מכונת מצבים דו־שכבתית שהלוח מניע אותה (Skew Product). שלושה גלגלי שיניים
N6-V0013 · L0028 · B03 · V · לביצוע · מקור: —
    צפוי: 8  במאגר: k = 13 הוא גודל המכונה, ‏unknown (G045)
N6-F0014 · L0029 · B03 · F · לביצוע · מקור: —
    צפוי: 7 label	אורך התיאור	table:c0	[col=בדיקה] תוצאה: מכונה עם k = 17 מצבים וקלט של 15 סמלים: 1,758 ביט. k = 18: 1,884 ביט. k ≥ 19 חורג מ-L_max, ולכן קו ה-Mealy
N6-V0015 · L0030 · B03 · V · לביצוע · מקור: —
    צפוי: 7  פלט מכונה (R1)
N6-V0016 · L0031 · B03 · V · לביצוע · מקור: —
    צפוי: 7  מכונה עם k = 17 מצבים וקלט של 15 סמלים: 1,758 ביט. ‏k = 18: ‏1,884 ביט. ‏k ≥ 19 חורג מ-L_max, ולכן קו
N6-V0017 · L0032 · B03 · V · לביצוע · מקור: —
    צפוי: 6  סיכום מדדי הדינמיקה: "מכונת מצבים דטרמיניסטית"; λ = −0.636; אינרציית z: r = 0.529; מרחב המצבים הכשרים N_viable.
N6-V0018 · L0033 · B03 · V · לביצוע · מקור: —
    צפוי: 5  תג במקור: פלט מכונה (R1)
N6-V0019 · L0034 · B03 · V · לביצוע · מקור: —
    צפוי: 4 לטה הנדרשת: regular / added / replaced, גרסה B, ו־E3 + TOOL4 ב־Z3. (במאגר, k = 13 הוא גודל המכונה, G045)
N6-V0020 · L0035 · B03 · V · לביצוע · מקור: —
    צפוי: 4 התכונה המרכזית נשמרת: **שכבת הבקרה (הזמן) היא DFA**, ו**שכבת הערכים היא מכונת מונה או טרנסדוסר על סריג, עם מרחב מצבים קטום**. היא אינה אוטומט סופי עם זיכרון
N6-V0021 · L0036 · B03 · V · לביצוע · מקור: —
    צפוי: 4 התכונה המרכזית נשמרת: **שכבת הבקרה (הזמן) היא DFA**, ו**שכבת הערכים היא מכונת מונה או טרנסדוסר על סריג, עם מרחב מצבים קטום**.
N6-F0022 · L0037 · B03 · F · לביצוע · מקור: —
    צפוי: 4 token	k	head:=	14..26 במכונת Mealy על C:** עד הגבול הזה מכונה עדיין דוחסת את הנתונים	- **‏k = 14..26 במכונת Mealy על C:** עד הגבול הזה מכונה עדיין דו�
N6-V0023 · L0038 · B03 · V · לביצוע · מקור: —
    צפוי: 4 message":{"role":"user","content":[{"tool_use_id":"toolu_014i3BLrQMtUDob8tSmyChsv","type":"tool_result","content":"  4. מכונת מצבים או טרנסדוסר עם קלט קלנדרי.\n  5. ספרייה דלילה.\n- **הצורה לפי הטקסט המודבק:**
N6-V0024 · L0039 · B03 · V · לביצוע · מקור: —
    צפוי: 4  ‏regular / added / replaced, גרסה B, ו־E3 + TOOL4 ב־Z3. (במאגר, k = 13 הוא גודל המכונה, G045)
N6-V0025 · L0040 · B03 · V · לביצוע · מקור: stage0_core.json
    צפוי: 4  ציטוט: stage0_core.json: 62 מפתחות — פלט מכונה
N6-V0026 · L0041 · B03 · V · לביצוע · מקור: sources.json
    צפוי: 4  ציטוט: sources.json: 767 מפתחות — פלט מכונה של צינ
N6-V0027 · L0042 · B03 · V · לביצוע · מקור: report_marked.md
    צפוי: 4  ציטוט: report_marked.md: 983 שורות — פלט מכונה
N6-V0028 · L0043 · B03 · V · לביצוע · מקור: cx.json
    צפוי: 4  ציטוט: cx.json: 2 מפתחות — פלט מכונה של צינור חקירה 1
N6-V0029 · L0044 · B03 · V · לביצוע · מקור: crosscheck.json
    צפוי: 4  ציטוט: crosscheck.json: 2 מפתחות — פלט מכונה של
N6-V0030 · L0045 · B03 · V · לביצוע · מקור: c7_output.txt
    צפוי: 4  ציטוט: c7_output.txt: 19 שורות — פלט מכונה של צינ
N6-V0031 · L0046 · B03 · V · לביצוע · מקור: c7.json
    צפוי: 4  ציטוט: c7.json: 5 מפתחות — פלט מכונה של צינור חקירה 1
N6-V0032 · L0047 · B03 · V · לביצוע · מקור: c6_output.txt
    צפוי: 4  ציטוט: c6_output.txt: 94 שורות — פלט מכונה של צינ
N6-V0033 · L0048 · B03 · V · לביצוע · מקור: c6.json
    צפוי: 4  ציטוט: c6.json: 93 מפתחות — פלט מכונה של צינור חקירה 1
N6-V0034 · L0049 · B03 · V · לביצוע · מקור: c5_output.txt
    צפוי: 4  ציטוט: c5_output.txt: 13 שורות — פלט מכונה של צינ
N6-V0035 · L0050 · B03 · V · לביצוע · מקור: c5.json
    צפוי: 4  ציטוט: c5.json: 12 מפתחות — פלט מכונה של צינור חקירה 1
N6-V0036 · L0051 · B03 · V · לביצוע · מקור: c4_output.txt
    צפוי: 4  ציטוט: c4_output.txt: 19 שורות — פלט מכונה של צינ
N6-V0037 · L0052 · B03 · V · לביצוע · מקור: c4.json
    צפוי: 4  ציטוט: c4.json: 18 מפתחות — פלט מכונה של צינור חקירה 1
N6-V0038 · L0053 · B03 · V · לביצוע · מקור: c3_output.txt
    צפוי: 4  ציטוט: c3_output.txt: 70 שורות — פלט מכונה של צינ
N6-V0039 · L0054 · B03 · V · לביצוע · מקור: c3.json
    צפוי: 4  ציטוט: c3.json: 69 מפתחות — פלט מכונה של צינור חקירה 1
N6-V0040 · L0055 · B03 · V · לביצוע · מקור: c2_output.txt
    צפוי: 4  ציטוט: c2_output.txt: 374 שורות — פלט מכונה של צי
N6-F0041 · L0204 · B06 · F · לביצוע · מקור: A4_mod_L31_output.txt
    צפוי: A4_mod_L31_output.txt
N6-F0042 · L0205 · B06 · F · לביצוע · מקור: A5_which_mod_output.txt
    צפוי: A5_which_mod_output.txt
N6-F0043 · L0300 · B07 · F · לביצוע · מקור: —
    צפוי: for f in A0_alphabet A1_joint_state A2_where A3_one_vector_law A4_mod_L31 A5_which_mod A6_identity A6b_degree3_relations \
N6-V0044 · L0494 · B10 · V · לביצוע · מקור: PREREG_T1-T5.md
    צפוי: PREREG_T1-T5.md:49:## בדיקה 4: מכונת מצבים סופית (מכונת Mealy מינימלית)
N6-V0045 · L0495 · B10 · V · לביצוע · מקור: PREREG_P.md
    צפוי: PREREG_P.md:32:- **הדירוג:** 15 הציונים של `T3_rules.py`, אחרי תיקון המסכה, כל אחד בכיוון min ובכיוון max. הדירוג `r_t` של המצב האמיתי נקבע כך:
N6-V0046 · L0496 · B10 · V · לביצוע · מקור: PREREG_P.md
    צפוי: PREREG_P.md:48:## P3: מחוללי מונה או זרע
N6-V0047 · L0499 · B10 · V · לביצוע · מקור: —
    צפוי: === real data: (phi_t, Delta) -> C_(t+1)
N6-V0048 · L0500 · B10 · V · לביצוע · מקור: —
    צפוי: input symbols 22; train steps 1400; train data bits 3930; MDL limit: k <= 22
N6-V0049 · L0501 · B10 · V · לביצוע · מקור: —
    צפוי: k =  1: unsat    (0s)  machine bits 66
N6-V0050 · L0502 · B10 · V · לביצוע · מקור: —
    צפוי: k =  2: unsat    (1s)  machine bits 176
N6-V0051 · L0503 · B10 · V · לביצוע · מקור: —
    צפוי: k =  3: unsat    (1s)  machine bits 330
N6-V0052 · L0504 · B10 · V · לביצוע · מקור: —
    צפוי: k =  4: unsat    (2s)  machine bits 440
N6-V0053 · L0505 · B10 · V · לביצוע · מקור: —
    צפוי: k =  5: unsat    (3s)  machine bits 660
N6-V0054 · L0506 · B10 · V · לביצוע · מקור: —
    צפוי: k =  6: unsat    (5s)  machine bits 792
N6-V0055 · L0507 · B10 · V · לביצוע · מקור: —
    צפוי: k =  7: unsat    (8s)  machine bits 924
N6-V0056 · L0508 · B10 · V · לביצוע · מקור: —
    צפוי: k =  8: unsat    (14s)  machine bits 1056
N6-V0057 · L0509 · B10 · V · לביצוע · מקור: —
    צפוי: k =  9: unsat    (22s)  machine bits 1386
N6-V0058 · L0510 · B10 · V · לביצוע · מקור: —
    צפוי: k = 10: unsat    (32s)  machine bits 1540
N6-V0059 · L0511 · B10 · V · לביצוע · מקור: —
    צפוי: k = 11: unsat    (166s)  machine bits 1694
N6-V0060 · L0512 · B10 · V · לביצוע · מקור: —
    צפוי: k = 12: unsat    (323s)  machine bits 1848
N6-V0061 · L0513 · B10 · V · לביצוע · מקור: —
    צפוי: k = 13: unknown  (1218s)  machine bits 2002
N6-V0062 · L0514 · B10 · V · לביצוע · מקור: —
    צפוי: k = 13 undecided within the time limit; search stops here (minimum not established)
N6-V0063 · L0515 · B10 · V · לביצוע · מקור: —
    צפוי: exit=0
N6-V0064 · L0520 · B11 · V · לביצוע · מקור: —
    צפוי: - **הגדרה:** קלט `(φ_t, Δ)`, ‏22 סמלים. פלט `C_{t+1}`, ‏7 סמלים.
N6-V0065 · L0521 · B11 · V · לביצוע · מקור: —
    צפוי: - **מה מחפשים:** את מספר המצבים החבויים הקטן ביותר, `k`, שעבורו קיימת מכונה שעקבית עם האימון. החיפוש ב־z3 SAT, עבור `k = 1, 2, …`.
N6-V0066 · L0522 · B11 · V · לביצוע · מקור: —
    צפוי: - **כלל MDL:** אורך התיאור של המכונה, `k·22·(⌈log₂k⌉ + 3)` ביטים, חייב להיות קטן מאורך הנתונים, `1400·log₂7 ≈ 3,930` ביטים. מכונה שאינה קצרה מהנתונים היא שינון.
N6-V0067 · L0523 · B11 · V · לביצוע · מקור: —
    צפוי: - **מגבלת זמן:** 20 דקות לכל `k`. אם z3 לא מכריע בזמן הזה, מדווחים "לא הוכרע".
N6-F0068 · L0527 · B11 · F · לביצוע · מקור: —
    צפוי: - **משפט:** אם המערכת `A·w = y` מעל `F_p`, עם כל ספריית המונחים, אינה עקבית על האימון, אז גם אין פתרון דליל של 2–5 מונחים. פתרון דליל הוא מקרה פרטי של פתרון כללי.
N6-V0069 · L0528 · B11 · V · לביצוע · מקור: —
    צפוי: - **‏F₇:** מטרה `C_{t+1} − 1`. ‏20 מאפיינים מודולו 7 ופולינומים ממעלה 2 לכל היותר: ‏231 עמודות, על 1,400 שורות.
N6-V0070 · L0529 · B11 · V · לביצוע · מקור: —
    צפוי: - **‏F₃₇:** מטרות `x_{t+1,i} − 1`, עבור `i = 1..6`. מאפייני `x_t`, ‏`x_{t−1}`, ‏`C`, ‏`φ`, ‏`Δ` ושדות עבריים, מודולו 37, ממעלה 2 לכל היותר.
N6-V0071 · L0530 · B11 · V · לביצוע · מקור: —
    צפוי: - **‏F₂ (XOR):** מטרות: 24 הביטים של `z_{t+1}`.
N6-V0072 · L0531 · B11 · V · לביצוע · מקור: —
    צפוי: - דרגה 1: הביטים של `z_t`, ‏`z_{t−1}` ו־`z_{t−2}`, ועוד ביטים של הלוח.
N6-V0073 · L0532 · B11 · V · לביצוע · מקור: —
    צפוי: - דרגה 2: על הביטים של `z_t` בלבד.
N6-V0074 · L0555 · B11 · V · לביצוע · מקור: —
    צפוי: === CONTROL: planted 3-state machine
N6-V0075 · L0559 · B11 · V · לביצוע · מקור: —
    צפוי: k =  3: sat      (1s)  machine bits 330
N6-V0076 · L0560 · B11 · V · לביצוע · מקור: —
    צפוי: minimal consistent machine: k = 3; compression: True
N6-V0077 · L0561 · B11 · V · לביצוע · מקור: —
    צפוי: test: outputs forced (same in every consistent 3-state machine) 0 of 348, of them correct 0; one particular machine: correct 167 of 348
N6-V0078 · L0825 · B16 · V · לביצוע · מקור: —
    צפוי: k=1: distinct 1-blocks 3 of 3 possible {'1': np.int64(1284), '2': np.int64(346), '3': np.int64(119)}
N6-V0079 · L0826 · B16 · V · לביצוע · מקור: —
    צפוי: k=2: distinct 2-blocks 9 of 9 possible {'11': np.int64(1079), '21': np.int64(173), '12': np.int64(147), '22': np.int64(139), '32': np.int64(60), '13': np.int64(57), '23': np.int64(34), '31': np.int64(31), '33': np.int64(28)}
N6-V0080 · L0827 · B16 · V · לביצוע · מקור: —
    צפוי: k=3: distinct 3-blocks 25 of 27 possible {'111': np.int64(901), '211': np.int64(155), '122': np.int64(134), '221': np.int64(134), '112': np.int64(131), '113': np.int64(46), '321': np.int64(39), '132': np.int64(36), '311': np.int64(22), '1
N6-V0081 · L0828 · B16 · V · לביצוע · מקור: —
    צפוי: k=4: distinct 4-blocks 58 of 81 possible
N6-V0082 · L0829 · B16 · V · לביצוע · מקור: —
    צפוי: k=5: distinct 5-blocks 97 of 243 possible
N6-V0083 · L0830 · B16 · V · לביצוע · מקור: —
    צפוי: k=6: distinct 6-blocks 147 of 729 possible
N6-V0084 · L0831 · B16 · V · לביצוע · מקור: —
    צפוי: k=7: distinct 7-blocks 211 of 2187 possible
N6-F0085 · L0840 · B16 · F · לביצוע · מקור: —
    צפוי: complexity p_w(k) = #distinct k-blocks of the observed word, k=1..12: [3, 9, 25, 58, 97, 147, 211, 283, 359, 443, 521, 601]
N6-F0086 · L0917 · B18 · F · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a2_k13_proof.txt
    צפוי: v0 cls=canon K=13 reset=free AP1(h>=7): blocks=8 steps=1741 symbols=16 clauses=565228 -> UNSAT (12s)
N6-F0087 · L0919 · B18 · F · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a2_k13_proof.txt
    צפוי: v2 cls=canon K=13 reset=free AP1(h>=7): blocks=8 steps=1741 symbols=17 clauses=566541 -> UNSAT (18s)
N6-V0088 · L0921 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a2_k13_proof.txt
    צפוי: == v0
N6-V0089 · L0922 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a2_k13_proof.txt
    צפוי: lemmas checked (RUP): 330518
N6-V0090 · L0925 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a2_k13_proof.txt
    צפוי: real	0m48.594s
N6-V0091 · L0926 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a2_k13_proof.txt
    צפוי: user	0m48.306s
N6-V0092 · L0927 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a2_k13_proof.txt
    צפוי: sys	0m0.088s
N6-V0093 · L0929 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a2_k13_proof.txt
    צפוי: == v2
N6-V0094 · L0930 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a2_k13_proof.txt
    צפוי: lemmas checked (RUP): 412002
N6-V0095 · L0933 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a2_k13_proof.txt
    צפוי: real	1m15.130s
N6-V0096 · L0934 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a2_k13_proof.txt
    צפוי: user	1m14.502s
N6-V0097 · L0935 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a2_k13_proof.txt
    צפוי: sys	0m0.127s
N6-F0098 · L0938 · B18 · F · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a2_v2_canon_free.txt
    צפוי: v2 cls=canon K=14 reset=free AP1(h>=7): blocks=8 steps=1741 symbols=17 clauses=649832 -> UNSAT (39s)
N6-F0099 · L0939 · B18 · F · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a2_v2_canon_free.txt
    צפוי: v2 cls=canon K=15 reset=free AP1(h>=7): blocks=8 steps=1741 symbols=17 clauses=739051 -> UNSAT (131s)
N6-V0100 · L0940 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a2_v2_canon_free.txt
    צפוי: K=16,17: stopped by hand after a4_clique proved k >= 408 (canonical v2); no result
N6-F0101 · L0942 · B18 · F · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a4_clique_out.txt
    צפוי: v0 (phi_n,h_{n+1}): positions 1741, incompatible pairs 421488, clique lower bound on k = 411 (verified=True)
N6-F0102 · L0943 · B18 · F · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a4_clique_out.txt
    צפוי: v2 canonical cls: positions 1741, incompatible pairs 419702, clique lower bound on k = 408 (verified=True)
N6-F0103 · L0944 · B18 · F · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a4_clique_out.txt
    צפוי: v2 comp1 cls: positions 1741, incompatible pairs 420480, clique lower bound on k = 411 (verified=True)
N6-F0104 · L0945 · B18 · F · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a4_clique_out.txt
    צפוי: CONTROL planted 3-state, start=q0: positions 1741, incompatible pairs 279542, clique lower bound on k = 3 (verified=True)
N6-F0105 · L0946 · B18 · F · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a4_clique_out.txt
    צפוי: CONTROL planted 3-state, start=free: positions 1741, incompatible pairs 280288, clique lower bound on k = 3 (verified=True)
N6-V0106 · L0947 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a4_clique_out.txt
    צפוי: clique size 411 pairs 84255 failed 0 | separating depth: max 5 mean 0.16
N6-V0107 · L0948 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a4_clique_out.txt
    צפוי: out/clique_v0_411.json: first input of clique positions {('Sat', '3'): 411}; outputs {'2': 67, '1': 55, '4': 58, '7': 53, '5': 62, '3': 59, '6': 57}; machine with k=411, |Sigma|=16 needs 75,561 bits (L_max 2,000; S11 in-block data 41,706)
N6-V0108 · L0949 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a4_clique_out.txt
    צפוי: out/clique_v2_408.json: first input of clique positions {('Sat', '3'): 408}; outputs {'2': 66, '1': 55, '4': 57, '7': 52, '5': 62, '3': 59, '6': 57}; machine with k=408, |Sigma|=17 needs 79,624 bits (L_max 2,000; S11 in-block data 41,706)
N6-V0109 · L0951 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a5_open_out.txt
    צפוי: == sh-2: counters reset at AP1 block starts (canonical cls), in-block steps only
N6-V0110 · L0952 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a5_open_out.txt
    צפוי: counters                 -> C_{n+1} : contexts 209, repeated 205, contradictory 201
N6-V0111 · L0953 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a5_open_out.txt
    צפוי: counters                 -> dC      : contexts 209, repeated 205, contradictory 204
N6-V0112 · L0954 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a5_open_out.txt
    צפוי: counters                 -> j_{n+1} : contexts 209, repeated 205, contradictory 183
N6-V0113 · L0955 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a5_open_out.txt
    צפוי: counters+C_n             -> C_{n+1} : contexts 894, repeated 400, contradictory 377
N6-V0114 · L0956 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a5_open_out.txt
    צפוי: counters+C_n             -> dC      : contexts 894, repeated 400, contradictory 377
N6-V0115 · L0957 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a5_open_out.txt
    צפוי: counters+C_n             -> j_{n+1} : contexts 894, repeated 400, contradictory 265
N6-V0116 · L0958 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a5_open_out.txt
    צפוי: counters+C_n+class+cls   -> C_{n+1} : contexts 1307, repeated 245, contradictory 223
N6-V0117 · L0959 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a5_open_out.txt
    צפוי: counters+C_n+class+cls   -> dC      : contexts 1307, repeated 245, contradictory 223
N6-V0118 · L0960 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a5_open_out.txt
    צפוי: counters+C_n+class+cls   -> j_{n+1} : contexts 1307, repeated 245, contradictory 159
N6-V0119 · L0961 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a5_open_out.txt
    צפוי: == sh-3: AP1 clique with v2 (canonical cls) refined by one Hebrew parameter of date n+1
N6-F0120 · L0962 · B18 · F · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a5_open_out.txt
    צפוי: v2+B_leap: positions 1741, incompatible pairs 221079, clique lower bound on k = 258 (verified=True)
N6-F0121 · L0963 · B18 · F · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a5_open_out.txt
    צפוי: v2+B_year_kind: positions 1741, incompatible pairs 148469, clique lower bound on k = 211 (verified=True)
N6-F0122 · L0964 · B18 · F · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a5_open_out.txt
    צפוי: v2+B_rosh_hashana_weekday: positions 1741, incompatible pairs 131961, clique lower bound on k = 190 (verified=True)
N6-F0123 · L0965 · B18 · F · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a5_open_out.txt
    צפוי: v2+B_year_length: positions 1741, incompatible pairs 86717, clique lower bound on k = 145 (verified=True)
N6-F0124 · L0966 · B18 · F · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a5_open_out.txt
    צפוי: v2+B_heb_month_no(Nisan=1): positions 1741, incompatible pairs 32953, clique lower bound on k = 45 (verified=True)
N6-F0125 · L0967 · B18 · F · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a5_open_out.txt
    צפוי: v2+B_metonic_year: positions 1741, incompatible pairs 26495, clique lower bound on k = 48 (verified=True)
N6-F0126 · L0968 · B18 · F · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a5_open_out.txt
    צפוי: v2+B_heb_day: positions 1741, incompatible pairs 14221, clique lower bound on k = 31 (verified=True)
N6-V0127 · L0969 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a5_open_out.txt
    צפוי: == sh-3 / L_max: in-block alphabet and largest admissible k (k*|S|*(log2 k+log2 7) + 7 log2 k <= 2000)
N6-V0128 · L0970 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a5_open_out.txt
    צפוי: B_leap                     |Sigma|=  31  admissible k <= 10
N6-V0129 · L0971 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a5_open_out.txt
    צפוי: B_year_kind                |Sigma|=  42  admissible k <= 8
N6-V0130 · L0972 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a5_open_out.txt
    צפוי: B_rosh_hashana_weekday     |Sigma|=  54  admissible k <= 6
N6-V0131 · L0973 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a5_open_out.txt
    צפוי: B_year_length              |Sigma|=  74  admissible k <= 5
N6-V0132 · L0974 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a5_open_out.txt
    צפוי: B_heb_month_no(Nisan=1)    |Sigma|=  97  admissible k <= 4
N6-V0133 · L0975 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a5_open_out.txt
    צפוי: B_metonic_year             |Sigma|= 140  admissible k <= 3
N6-V0134 · L0976 · B18 · V · לביצוע · מקור: Kiki2/restore/Titi_efff515/robot/automata/out/a5_open_out.txt
    צפוי: B_heb_day                  |Sigma|= 192  admissible k <= 2
N6-V0135 · L0980 · B19 · V · לביצוע · מקור: —
    צפוי: == S1
N6-V0136 · L0981 · B19 · V · לביצוע · מקור: —
    צפוי: k=12: UNSAT  vars=2628 clauses=46784  time=28.1s
N6-V0137 · L0982 · B19 · V · לביצוע · מקור: —
    צפוי: k=13: UNSAT  vars=2860 clauses=54107  time=126.2s
N6-V0138 · L0983 · B19 · V · לביצוע · מקור: —
    צפוי: k=14: UNSAT  vars=3094 clauses=61973  time=698.8s
N6-V0139 · L0984 · B19 · V · לביצוע · מקור: —
    צפוי: == S2
N6-V0140 · L0985 · B19 · V · לביצוע · מקור: —
    צפוי: k=1: UNSAT  vars=5 clauses=8  time=0.0s
N6-V0141 · L0986 · B19 · V · לביצוע · מקור: —
    צפוי: k=2: SAT  vars=12 clauses=19  time=0.0s
N6-V0142 · L0987 · B19 · V · לביצוע · מקור: —
    צפוי: RESULT S2: minimal k = 2  (output steps 2)
N6-V0143 · L0988 · B19 · V · לביצוע · מקור: —
    צפוי: == S3
N6-V0144 · L0989 · B19 · V · לביצוע · מקור: —
    צפוי: k=19: UNSAT  vars=10944 clauses=302203  time=0.7s
N6-V0145 · L0990 · B19 · V · לביצוע · מקור: —
    צפוי: k=20: UNSAT  vars=11540 clauses=333941  time=0.6s
N6-V0146 · L0991 · B19 · V · לביצוע · מקור: —
    צפוי: RESULT S3: no machine with k <= 20 states (all UNSAT, solver)
N6-V0147 · L0992 · B19 · V · לביצוע · מקור: —
    צפוי: == S4
N6-V0148 · L0993 · B19 · V · לביצוע · מקור: —
    צפוי: k=19: UNSAT  vars=16663 clauses=324104  time=0.8s
N6-V0149 · L0994 · B19 · V · לביצוע · מקור: —
    צפוי: k=20: UNSAT  vars=17760 clauses=352130  time=0.6s
N6-V0150 · L0995 · B19 · V · לביצוע · מקור: —
    צפוי: RESULT S4: no machine with k <= 20 states (all UNSAT, solver)
N6-V0151 · L0996 · B19 · V · לביצוע · מקור: —
    צפוי: == S5
N6-V0152 · L0997 · B19 · V · לביצוע · מקור: —
    צפוי: k=19: UNSAT  vars=17081 clauses=341033  time=0.5s
N6-V0153 · L0998 · B19 · V · לביצוע · מקור: —
    צפוי: k=20: UNSAT  vars=18200 clauses=369950  time=0.7s
N6-V0154 · L0999 · B19 · V · לביצוע · מקור: —
    צפוי: RESULT S5: no machine with k <= 20 states (all UNSAT, solver)
N6-V0155 · L1000 · B19 · V · לביצוע · מקור: —
    צפוי: == S6
N6-V0156 · L1001 · B19 · V · לביצוע · מקור: —
    צפוי: k=19: UNSAT  vars=14345 clauses=275590  time=0.5s
N6-V0157 · L1002 · B19 · V · לביצוע · מקור: —
    צפוי: k=20: UNSAT  vars=15300 clauses=298197  time=0.6s
N6-V0158 · L1003 · B19 · V · לביצוע · מקור: —
    צפוי: RESULT S6: no machine with k <= 20 states (all UNSAT, solver)
N6-V0159 · L1004 · B19 · V · לביצוע · מקור: —
    צפוי: == S7
N6-V0160 · L1005 · B19 · V · לביצוע · מקור: —
    צפוי: k=11: UNSAT  vars=10461 clauses=201148  time=11.5s
N6-V0161 · L1006 · B19 · V · לביצוע · מקור: —
    צפוי: k=12: UNSAT  vars=11532 clauses=227004  time=39.1s
N6-V0162 · L1007 · B19 · V · לביצוע · מקור: —
    צפוי: k=13: UNSAT  vars=12623 clauses=254257  time=186.2s
N6-V0163 · L1008 · B19 · V · לביצוע · מקור: —
    צפוי: == S8
N6-V0164 · L1009 · B19 · V · לביצוע · מקור: —
    צפוי: k=9: UNSAT  vars=8298 clauses=140784  time=9.3s
N6-V0165 · L1010 · B19 · V · לביצוע · מקור: —
    צפוי: k=10: UNSAT  vars=9320 clauses=162994  time=28.4s
N6-V0166 · L1011 · B19 · V · לביצוע · מקור: —
    צפוי: k=11: UNSAT  vars=10362 clauses=186636  time=363.4s
N6-V0167 · L1012 · B19 · V · לביצוע · מקור: —
    צפוי: == S9
N6-V0168 · L1013 · B19 · V · לביצוע · מקור: —
    צפוי: k=10: UNSAT  vars=8060 clauses=96709  time=24.9s
N6-V0169 · L1014 · B19 · V · לביצוע · מקור: —
    צפוי: k=11: UNSAT  vars=9009 clauses=116731  time=6.0s
N6-V0170 · L1015 · B19 · V · לביצוע · מקור: —
    צפוי: k=12: UNSAT  vars=9984 clauses=138801  time=235.3s
N6-V0171 · L1016 · B19 · V · לביצוע · מקור: —
    צפוי: == S10
N6-V0172 · L1017 · B19 · V · לביצוע · מקור: —
    צפוי: k=11: UNSAT  vars=4092 clauses=48632  time=7.6s
N6-V0173 · L1018 · B19 · V · לביצוע · מקור: —
    צפוי: k=12: UNSAT  vars=4560 clauses=58037  time=45.2s
N6-V0174 · L1019 · B19 · V · לביצוע · מקור: —
    צפוי: k=13: UNSAT  vars=5044 clauses=68380  time=700.8s
N6-V0175 · L1020 · B19 · V · לביצוע · מקור: —
    צפוי: == S11
N6-V0176 · L1021 · B19 · V · לביצוע · מקור: —
    צפוי: k=19: UNSAT  vars=40489 clauses=1013877  time=1.7s
N6-V0177 · L1022 · B19 · V · לביצוע · מקור: —
    צפוי: k=20: UNSAT  vars=42920 clauses=1124957  time=2.2s
N6-V0178 · L1023 · B19 · V · לביצוע · מקור: —
    צפוי: RESULT S11: no machine with k <= 20 states (all UNSAT, solver)
N6-F0179 · L1025 · B19 · F · לביצוע · מקור: —
    צפוי: == input = calendar (day,h) ==
N6-V0180 · L1026 · B19 · V · לביצוע · מקור: —
    צפוי: S1: blocks 1; pairs of blocks with same input prefix but different output: 0 []
N6-V0181 · L1027 · B19 · V · לביצוע · מקור: —
    צפוי: S2: blocks 1; pairs of blocks with same input prefix but different output: 0 []
N6-V0182 · L1028 · B19 · V · לביצוע · מקור: —
    צפוי: S3: blocks 3; pairs of blocks with same input prefix but different output: 3 [(0, 1, 1), (0, 2, 1), (1, 2, 1)]
N6-V0183 · L1029 · B19 · V · לביצוע · מקור: —
    צפוי: S4: blocks 2; pairs of blocks with same input prefix but different output: 1 [(0, 1, 1)]
N6-V0184 · L1030 · B19 · V · לביצוע · מקור: —
    צפוי: S5: blocks 2; pairs of blocks with same input prefix but different output: 1 [(0, 1, 1)]
N6-V0185 · L1031 · B19 · V · לביצוע · מקור: —
    צפוי: S6: blocks 2; pairs of blocks with same input prefix but different output: 1 [(0, 1, 1)]
N6-V0186 · L1032 · B19 · V · לביצוע · מקור: —
    צפוי: S7: blocks 3; pairs of blocks with same input prefix but different output: 0 []
N6-V0187 · L1033 · B19 · V · לביצוע · מקור: —
    צפוי: S8: blocks 2; pairs of blocks with same input prefix but different output: 0 []
N6-V0188 · L1034 · B19 · V · לביצוע · מקור: —
    צפוי: S9: blocks 3; pairs of blocks with same input prefix but different output: 0 []
N6-V0189 · L1035 · B19 · V · לביצוע · מקור: —
    צפוי: S10: blocks 1; pairs of blocks with same input prefix but different output: 0 []
N6-V0190 · L1036 · B19 · V · לביצוע · מקור: —
    צפוי: S11: blocks 8; pairs of blocks with same input prefix but different output: 6 [(0, 2, 1), (0, 6, 1), (0, 7, 1), (2, 6, 1), (2, 7, 1), (6, 7, 2)]
N6-F0191 · L1038 · B19 · F · לביצוע · מקור: —
    צפוי: == input = no input (autonomous) ==
N6-V0192 · L1045 · B19 · V · לביצוע · מקור: —
    צפוי: S7: blocks 3; pairs of blocks with same input prefix but different output: 3 [(0, 1, 1), (0, 2, 1), (1, 2, 1)]
N6-V0193 · L1046 · B19 · V · לביצוע · מקור: —
    צפוי: S8: blocks 2; pairs of blocks with same input prefix but different output: 1 [(0, 1, 1)]
N6-V0194 · L1047 · B19 · V · לביצוע · מקור: —
    צפוי: S9: blocks 3; pairs of blocks with same input prefix but different output: 3 [(0, 1, 1), (0, 2, 1), (1, 2, 1)]
N6-V0195 · L1049 · B19 · V · לביצוע · מקור: —
    צפוי: S11: blocks 8; pairs of blocks with same input prefix but different output: 15 [(0, 2, 1), (0, 3, 2), (0, 4, 1), (0, 6, 1), (0, 7, 1), (2, 3, 1)]
N6-V0196 · L1051 · B19 · V · לביצוע · מקור: —
    צפוי: S1: single block, 169 outputs; exact minimal autonomous machine size = 168
N6-V0197 · L1052 · B19 · V · לביצוע · מקור: —
    צפוי: S2: single block, 2 outputs; exact minimal autonomous machine size = 2
N6-V0198 · L1053 · B19 · V · לביצוע · מקור: —
    צפוי: S10: single block, 220 outputs; exact minimal autonomous machine size = 218
N6-V0199 · L1054 · B19 · V · לביצוע · מקור: —
    צפוי: DONE exit=0
N6-F0200 · L1141 · B21 · F · לביצוע · מקור: code/unsat_chain.py
    צפוי: | `code/unsat_chain.py` → `out/unsat_chain.out`, `out/unsat_runs.tsv`, `out/unsat_frontier.tsv` | שרשרת ה-SAT/UNSAT: הסרת עותקים וחזית מונוטונית (מבחין ב') |
N6-F0201 · L1142 · B21 · F · לביצוע · מקור: code/mealy_decompose.py
    צפוי: | `code/mealy_decompose.py` → `out/mealy_decompose.out` | פירוק 164 ה-UNSAT של `05_mealy` לפי סיבה |
N6-V0202 · L1146 · B21 · V · לביצוע · מקור: archives.py
    צפוי: **הרצה:** כל סקריפט רץ מכל תיקייה עם `python3 -I <path>`. הוא קורא את `/home/user/Mor` ואת `/home/user/mor99` דרך git, וכותב רק ל-`Kiki/out/`. אף סקריפט לא קורא את הרשומות הגולמיות, ולא מריץ קוד מהמאגר. `archives.py`, ‏`dot_graphs.py` ו-`unsat_chain.py` צריכים את `out/inventory_blobs.tsv`, ולכן מריצים קודם את `inventory.py`.
N6-V0203 · L1187 · B21 · V · לביצוע · מקור: 05_mealy_S1..S11.out
    צפוי: | ‏`05_mealy_S1..S11.out` | ‏mor99 ‏`origin/copies:titi2/angel33/limit/computations/`. הוזזו מ-titi2 ב-commit ‏4470898 ("move 2187 bit-identical files to branch 'copies'"). עותק זהה ב-`Mor:branch_docs/Mor99/titi2/...` |
N6-V0204 · L1206 · B21 · V · לביצוע · מקור: 07_reset_conflict.out
    צפוי: - ‏`07_reset_conflict.out` (2cd6b28) מונה סתירות כאלה ב-S3–S6 וב-S11. הוא משתמש באותן `blocks()` ובאותו קלט.
N6-V0205 · L1207 · B21 · V · לביצוע · מקור: code/mealy_decompose.py
    צפוי: - ‏`code/mealy_decompose.py`: ‏**164 ה-UNSAT הם 100 סתירות איפוס, 23 מחסם הספירה, ו-41 חסמים אינפורמטיביים.** כל 41 האינפורמטיביים באים מריצות קטועות (S7–S10).
N6-V0206 · L1213 · B21 · V · לביצוע · מקור: —
    צפוי: - **רק 25 קוראים ל-API של SAT/PB/CAS** (12 pysat, ‏10 sympy). **ב-Q1 יש רק 14 כאלה.**
N6-V0207 · L1301 · B23 · V · לביצוע · מקור: —
    צפוי: [4.10] Theta reduction half-space (Sun->Thu,w=0 | Sat->Thu,w=0)
N6-V0208 · L1302 · B23 · V · לביצוע · מקור: —
    צפוי: class Sat->Thu,w=0  transitions 12 : candidates for m_n+1 2361222 .. 10889238 of 10898616 (actual m_n+1 always among them)
N6-V0209 · L1303 · B23 · V · לביצוע · מקור: —
    צפוי: [4.10] Theta reduction cone   class Mon->Sat,w=0  transitions  9 : candidates for m_n+1      80 .. 628272 of 10898616 (actual m_n+1 always among them)
N6-V0210 · L1325 · B23 · V · לביצוע · מקור: —
    צפוי: | "אין מה לקודד ל-SAT, רשימת המועמדים אינה מוגדרת" | **שגוי.** רשימת המועמדים היא קבוצת הפתרונות של מערכת אי-שוויונות שלמה מפורשת. קידוד PB-SAT של "בדיוק-אחד" **אפשרי**, והשאלה שהוא מכריע היא בדיוק השאלה הנכונה: האם קיימת בחירה חד-ערכית שעקבית עם כל 1,748 הצעדים. הנחיה 8.5 אינה חסומה — היא המשימה |
N6-V0211 · L1333 · B23 · V · לביצוע · מקור: kim2_code/yes_no_verify.out
    צפוי: 14:PASS Q2.21 dfa-states : 173 | אך הוא בן 173 מצבים ל-15 מספרים: הוא משנן, לא מחשב
N6-F0212 · L1344 · B23 · F · לביצוע · מקור: kim2_code/regularity_test.out
    צפוי: origin/Kim:Kiki2/tree/TREE.md:291:    - 🟢 ממצא חיובי: deg23: הפונקציה הטובה ביותר יום → יום משחזרת 1,503/1,748 (מכונה בת מצב אחד לרכיב יום השבוע); פולינום ממעלה 2: ‏1,472/1,748
N6-F0213 · L1366 · B25 · F · לביצוע · מקור: Kiki2/agent/laws_review/code/content_search.py
    צפוי: Mor	288242a6764d84f602958de98a4fd724d8c9ede9	Kiki2/agent/laws_review/code/content_search.py	6	PAT = r'Mealy|automaton|automata|אוטומט|transducer|מתמר|δ_A|λ_A|DFA|חוק [A-Z]|חוק Θ|AP1|DN1|Θ\(H_n'
N6-V0214 · L1367 · B25 · V · לביצוע · מקור: Kiki2/agent/tree/code/build_doc.py
    צפוי: Mor	793be1db69029682197f69e193c92336a6e78adf	Kiki2/agent/tree/code/build_doc.py	86	H(1, '## 0. הגדרות המכונה (Θ, ‏δ_A/λ_A, ‏AP1, הגדרה 9.1, ‏DN1)')
N6-V0215 · L1368 · B25 · V · לביצוע · מקור: Kiki2/agent/tree/code/build_doc.py
    צפוי: Mor	793be1db69029682197f69e193c92336a6e78adf	Kiki2/agent/tree/code/build_doc.py	87	L(2, 'def_theta', '[הגדרה] Θ:'); L(2, 'def_dl', '[הגדרה] δ_A, λ_A (שורה 102):'); L(2, 'def_ap1', '[הגדרה] AP1 (שורה 331):')
N6-F0216 · L1369 · B25 · F · לביצוע · מקור: Kiki2/agent/tree/code/build_tree.py
    צפוי: Mor	a6bd54adcd789592d6ea73f52ab1855e5060c02c	Kiki2/agent/tree/code/build_tree.py	234	N('def_dl', 'Mor99', '33479fe', FM, 'כלל המעבר ופונקציית הפלט של האוטומט, ‏`q_{n+1} = δ_A(q_n, σ^A_n)` ו-`s_{n+1} = λ_A(q_n, σ^A
N6-F0217 · L1370 · B25 · F · לביצוע · מקור: Kiki2/agent/tree/out/tree_nodes.json
    צפוי: Mor	849f0db91aaf2792c7165eacc2e2148ea4b6312a	Kiki2/agent/tree/out/tree_nodes.json	6549	"key": "כלל המעבר ופונקציית הפלט של האוטומט, ‏`q_{n+1} = δ_A(q_n, σ^A_n)` ו-`s_{n+1} = λ_A(q_n, σ^A_n)`. יחד הם הפיר�
N6-F0218 · L1371 · B25 · F · לביצוע · מקור: Kiki2/tree/code/build_tree.py
    צפוי: Mor	f3e15543fa24412e930b2389ffffd8bb5f1ef580	Kiki2/tree/code/build_tree.py	62	N(2, 'D', 'SYSTEM_MAP_FORMAL.md (Mor99, ענף titi2): שורה 102: ‏q_{n+1} = δ_A(q_n, σ^A_n), ‏s_{n+1} = λ_A(q_n, σ^A_n). "יחד הם הפירוק של Θ"', [S
N6-V0219 · L1373 · B25 · V · לביצוע · מקור: Kiki2/tree/code/build_tree.py
    צפוי: Mor	f3e15543fa24412e930b2389ffffd8bb5f1ef580	Kiki2/tree/code/build_tree.py	156	N(1, '', 'ח. ענף פתוח: מכונה שהקלט שלה כולל את x_n או סטטיסטיקה של H_n (Ψ_Θ, ‏A(H_n, t_{n+1}), כלל לקסיקוגרפי או
N6-V0220 · L1374 · B25 · V · לביצוע · מקור: Kiki2/tree/code/build_tree.py
    צפוי: Mor	f3e15543fa24412e930b2389ffffd8bb5f1ef580	Kiki2/tree/code/build_tree.py	157	N(2, 'U', 'חסם הקליקה לא חל כאן, כי הקלט כבר מבדיל בין המיקומים. מה שנבדק: היסטוריה של C בלבד (ענף ז: ש�
N6-F0221 · L1375 · B25 · F · לביצוע · מקור: Kiki2/tree/export/tree.json
    צפוי: Mor	c6e62f19ba656cb431151fbd9c12c4c34839130a	Kiki2/tree/export/tree.json	64	"text": "SYSTEM_MAP_FORMAL.md (Mor99, ענף titi2): שורה 102: ‏q_{n+1} = δ_A(q_n, σ^A_n), ‏s_{n+1} = λ_A(q_n, σ^A_n). \"יחד הם הפירוק של Θ\"",
N6-V0222 · L1377 · B25 · V · לביצוע · מקור: Kiki2/tree/export/tree.json
    צפוי: Mor	c6e62f19ba656cb431151fbd9c12c4c34839130a	Kiki2/tree/export/tree.json	1738	"text": "ח. ענף פתוח: מכונה שהקלט שלה כולל את x_n או סטטיסטיקה של H_n (Ψ_Θ, ‏A(H_n, t_{n+1}), כלל לקסיקוגרפי או L
N6-V0223 · L1378 · B25 · V · לביצוע · מקור: Kiki2/tree/export/tree.json
    צפוי: Mor	c6e62f19ba656cb431151fbd9c12c4c34839130a	Kiki2/tree/export/tree.json	1744	"text": "חסם הקליקה לא חל כאן, כי הקלט כבר מבדיל בין המיקומים. מה שנבדק: היסטוריה של C בלבד (ענף ז: שינ
N6-F0224 · L1389 · B26 · F · לביצוע · מקור: l33/formal_map/SYSTEM_MAP_FORMAL.md
    צפוי: l33/formal_map/SYSTEM_MAP_FORMAL.md ( 102 | | **δ_A, ‏λ_A** | כלל המעבר ופונקציית הפלט של האוטומט, ‏`q_{n+1} = δ_A(q_n, σ^A_n)` ו-`s_{n+1} = λ_A(q_n, σ^A_n)`. יחד הם הפירוק של Θ | ‏δ, ‏λ | ‏δ: הפרש (δg, ‏δs). ‏λ: משתנה הפולינום האופייני
N6-V0225 · L1673 · B34 · V · לביצוע · מקור: —
    צפוי: U05.18769	m_k	* \sum_{t=0}^{k-1} m_t - 30 m_k \le 6 לכל k = 1 \dots 6 (6 אילוצים — נסיון לכפות \sum_{t=0}^{k-1} m_t \le 6 כאשר m_k = 0, תוך ניצול החסם \sum_{t=0}^{k-1} m_t \le 36).
N6-F0226 · L1691 · B34 · F · לביצוע · מקור: branch_docs/Mor99/titi2/__dup_b59a0595/angel33/formal_map/SYSTEM_MAP_FORMAL.md
    צפוי: U05.18771	m_k	- `Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/titi2/__dup_b59a0595/angel33/formal_map/SYSTEM_MAP_FORMAL.md (+3 copies):608` — * \sum_{u=0}^{k-1} m_u - 30 m_k \le 6 לכל k = 1 \dots 6 (6 אילוצים — נסיון לכפות \sum_{u=0}^{k-1} m_u \le 6 כאשר m_k = 0, תוך ניצול החסם \sum_{u=
N6-V0227 · L2820 · B54 · V · לביצוע · מקור: —
    צפוי: - **ביקורת:** במכונה מושתלת עם מטרה אחת יצאו 0 מעגלים.
N6-F0228 · L2852 · B54 · F · לביצוע · מקור: —
    צפוי: **ראיה שלילית:** ‏`[FR]`, שורות 181–192. כלל פונקציונלי על מנות גסות של המצב (facet_set, ‏class3), עם k = 1..3, עם ובלי (φ, h), מסומן FALSIFIED. זה על המנות, לא על המצב המלא.
N6-V0229 · L2911 · B56 · V · לביצוע · מקור: —
    צפוי: **הצעד הבא:** לפתוח את כ-28 הסקריפטים המועמדים הנותרים ואת הפלטים שלהם, ולהריץ את החיפוש גם על היסטוריית Mor- ולבצע השוואה מלאה למכונה עצמה שהיא Kiki - התיקייה במאגר - היא היא המכונה.
N6-F0230 · L2941 · B58 · F · לביצוע · מקור: kim2_code/mealy_test.out
    צפוי: | ‏`kim2_code/mealy_test.out` | 4 | שורות 15–18. ראיה: ‏λ: Q × Σ → Γ חד-ערכית ב-S3, גם עבור C_{n+1} וגם עבור Δx ו-ΔC (‏PASS) |
N6-F0231 · L2953 · B58 · F · לביצוע · מקור: —
    צפוי: **מה נשאר פתוח:** הסקריפטים המועמדים שעוד לא פתחתי. ‏`04_transfer_n_to_n1`, ‏`cp1_consistency`, ‏`C5_operators`, ‏`10_functional`, ‏`T17_lattice`, ‏`cells_affine`, ‏`filters`, ‏`s2`, ‏`c3_structure`.- ולבצע השוואה מלאה למכונה עצמה שהיא Kiki - התיקייה במאגר - היא היא המכונה.
N6-V0232 · L2957 · B60 · V · לביצוע · מקור: —
    צפוי: המכונה עצמה - Kiki שיש להשלים את המידע מסעיפי 1-4 - ולבצע השוואה מול המכונה עצמה Kiki:
N6-V0233 · L2965 · B60 · V · לביצוע · מקור: 07_reset_conflict.out
    צפוי: | ‏`07_reset_conflict.out` | Mor99 ‏`43d9859` |
N6-V0234 · L2974 · B60 · V · לביצוע · מקור: —
    צפוי: **את "‏K = 16 ו-17 לא הסתיימו"** לקחתי מהערה אחת בקובץ a2. את יומני ההרצה עצמם לא פתחתי.
N6-V0235 · L2982 · B60 · V · לביצוע · מקור: —
    צפוי: | ‏K = 16 | ‏**UNSAT** (535 שניות) | log_v2_full |
N6-V0236 · L2983 · B60 · V · לביצוע · מקור: —
    צפוי: | ‏K = 17 | ‏**UNSAT** (2,185 שניות) | log_v2_split |
N6-F0237 · L2984 · B60 · F · לביצוע · מקור: —
    צפוי: | חסם קליקה | ‏**k ≥ 411** ‏(v0), ‏408 ‏(v2), ‏verified=True. ביקורת עם מכונה מושתלת בת 3 מצבים החזירה 3 | a4 |
N6-V0238 · L2986 · B60 · V · לביצוע · מקור: —
    צפוי: **תיקון:** הטענה "16–17 לא הסתיימו" שגויה. החסם התחתון הוא 411, והוא נקבע בפלט.
N6-V0239 · L2988 · B60 · V · לביצוע · מקור: —
    צפוי: **מה אותו פלט אומר על גודל מכונה כזו:** ‏"k=411 … needs 75,561 bits (L_max 2,000; S11 in-block data 41,706)".
N6-V0240 · L2996 · B60 · V · לביצוע · מקור: —
    צפוי: | התחלה חופשית | זו ההגדרה שהריצות a2 ו-a4 רצות עליה | a2, ‏a4 |
N6-V0241 · L3002 · B60 · V · לביצוע · מקור: —
    צפוי: עם z, כלומר C ≤ x₄, התנאי מתקיים ב-1,749/1,749 (06_LAWS:1043).
N6-V0242 · L3007 · B60 · V · לביצוע · מקור: —
    צפוי: - **מה היא בודקת:** האילוצים של Θ, כלומר 𝓗, ‏𝓒 ו-𝓔. היא עושה זאת מול כל 1,748 ההזזות המעגליות, עם כלל הכרעה שננעל לפני החישוב.
N6-V0243 · L3010 · B60 · V · לביצוע · מקור: —
    צפוי: - הדרות: 217, ו-204 מתוך 1,748 הזזות הגיעו לערך הזה או יותר.
N6-V0244 · L3011 · B60 · V · לביצוע · מקור: —
    צפוי: - לפי הכלל שננעל (סף ≤ 1/200), הערכים האלה "לא חורגים מקו הבסיס המבני".
N6-V0245 · L3039 · B62 · V · לביצוע · מקור: —
    צפוי: δ ו-λ	קיימת מכונה סופית, וזה מוכח: קורא עם 0 שגיאות; עם דגל A1b אין פיצולים; טבלה מפורשת לפי k* ב-GMR11. ב-GMR2, ‏GMR1 ו-GMR10 הגודל מדויק	הגודל המינימלי ב-GMR11. ידוע שהוא ≥ 14, וההרצות של 16–17 לא הסתיימו. בנוסף, ערך λ בהקשרים שלא נצפו	הרצות שלא הסתיימו
N6-V0246 · L3060 · B62 · V · לביצוע · מקור: 04_maps.out
    צפוי: | ‏04_maps.out, ‏05_mealy_S2.out, ‏07_reset_conflict.out | Mor99 ‏`43d9859` |
N6-V0247 · L3090 · B62 · V · לביצוע · מקור: 05_mealy_S2.out
    צפוי: | מכונה מינימלית מדויקת ב-GMR2 | ‏k = 2, ‏SAT | 05_mealy_S2.out |
N6-V0248 · L3091 · B62 · V · לביצוע · מקור: —
    צפוי: | מכונות אוטונומיות מדויקות | ‏GMR1 = 168, ‏GMR10 = 218 | 07:27–29 |
N6-V0249 · L3092 · B62 · V · לביצוע · מקור: —
    צפוי: | אוטומט קורא מכריע את החוקיות | 4,556 מצבי סיכום, 0 שגיאות | yes_no_verify Q1.40–41 |
N6-V0250 · L3096 · B62 · V · לביצוע · מקור: —
    צפוי: | הקידוד של מבחן ה-SAT מסוגל למצוא מכונה כשהיא קיימת | ביקורת עם מכונה מושתלת בת 3 מצבים החזירה 3 | a4 |
N6-V0251 · L3103 · B62 · V · לביצוע · מקור: —
    צפוי: | פרמטר מלוח השנה העברי מוריד את הקליקה | מ-408 ל-258 (B_leap) ועד 31 (B_heb_day). ‏k מותר תחת L_max: 10 עד 2 | a5 |
N6-V0252 · L3104 · B62 · V · לביצוע · מקור: —
    צפוי: | המקום שבו נדרש מצב ידוע במדויק | כל 411 עמדות הקליקה הן מעבר משבת לשלישי, עם φ = 6 ו-h = 3 | a4 |
N6-F0253 · L3105 · B62 · F · לביצוע · מקור: TREE.md
    צפוי: | מכונה יום→יום משחזרת חלק גדול | 1,503 מתוך 1,748 | TREE.md:291 |
N6-F0254 · L3114 · B62 · F · לביצוע · מקור: —
    צפוי: | ‏Θ מצמצם יותר מ-L1–L4 | ‏"NOT CASE A". בקונוס Mon→Sat נשארים 80 מועמדים מתוך 10,898,616 | §14.4 [OWNER_SPEC] |
```

## N7 · בחירה: Sel, סינון Θ, P5/P9/P10 — 245 משימות (0 מוחרגות)

**שיטה:** שחזור קבוצות המועמדים ו/או מבחני GARP/LP על הרשומות; כל טענה "תמיד בפנים" נבדקת על 1,748 המעברים

```text
N7-V0001 · L0174 · B05 · V · לביצוע · מקור: —
    צפוי: regime alphabet: ['r1', 'r2', 'r3'] ; weighted automaton (counts of each 2-word):
N7-F0002 · L0478 · B09 · F · לביצוע · מקור: —
    צפוי: - את כלל σ: עשר פונקציות ניקוד קבועות, הבחירה ביניהן על האימון בלבד, והדיווח על המבחן.
N7-V0003 · L1127 · B20 · V · לביצוע · מקור: —
    צפוי: **O-1 `[פתוח]` תוכן ‏Π_r.** Kim2 §14.4 נותן הגדרה אקסטנסיונלית מתוך `4_time_layer_v6`: חצאי-מרחבים ‏𝓗, קונוסים ‏𝓒, הדרות ‏𝓔 לכל מחלקת זמן. בענף הזה **לא
N7-V0004 · L1259 · B22 · V · לביצוע · מקור: —
    צפוי: --- L06 P9 / 10.6 cone / 1043
N7-F0005 · L1260 · B22 · F · לביצוע · מקור: —
    צפוי: | P9 | התנאי ‏(rank(x) mod K_r) + 1 ≤ x₄ ב-A(H_n, t_{n+1}) | **נבדק על 1,749 הרשומות של S11:** עם z, כלומר C ≤ x₄ (M4), מתקיים ב-1,749/1,749. עם rank, כפי שנכתב, מתקיים רק ב-1,747/1,749. הוא **פוסל שתי רשומות אמיתיות**: 2014-05-10 (id 2580), ‏x = (1, 2, 3, 4, 7, 25), ‏C = 2; ו-2024-03-12 (id 3671), ‏x = (1, 2, 4, 6, 7, 21), ‏C = 1. בשתיהן (rank mod 7) + 1 = 7 > x₄. מרחב מועמדים שמוציא מצבים שנצפו אינו יכול להיות נכון. ההכרעה בידיים שלך | §10.6 |
N7-F0006 · L1261 · B22 · F · לביצוע · מקור: —
    צפוי: | P10 | ‏I_{j_n} כפונקציה דטרמיניסטית | אין במאגר נוסחה סגורה. צריך פונקציונל בחירה בתוך Cell_{j_n} | §10.6 |
N7-F0007 · L1264 · B22 · F · לביצוע · מקור: 4_time_layer_v6.txt
    צפוי: 671:**"L1–L4 do not reduce the candidate set"** (`4_time_layer_v6.txt` §4.10): כל 10,898,616 הנקודות נשארות מועמדות. **הערת אוכלוסייה:** קבוצת המועמדים של §4.10 היא ImΦ = Φ(D_S11), לפני M4 ולפני M2. היא כוללת וקטורי m של מצבים שאינם ב-Ω_S11. כך גם כל מספרי המועמדים של 𝓗, ‏𝓒 ו-𝓔 (§10.6).
N7-V0008 · L1265 · B22 · V · לביצוע · מקור: —
    צפוי: --- KIM2 14.4
N7-V0009 · L1266 · B22 · V · לביצוע · מקור: —
    צפוי: 314:### 14.4 ‏Π עצמו, ובכתיב של ‏[A §3.5]
N7-V0010 · L1267 · B22 · V · לביצוע · מקור: —
    צפוי: --- out_11
N7-V0011 · L1268 · B22 · V · לביצוע · מקור: —
    צפוי: === A. how many values of x_(n+1) come from the 3-step window
N7-V0012 · L1269 · B22 · V · לביצוע · מקור: —
    צפוי: transitions examined: 1746
N7-F0013 · L1270 · B22 · F · לביצוע · מקור: —
    צפוי: |x_(n+1) ∩ (x_n ∪ x_(n-1) ∪ x_(n-2))| : {0: 56, 1: 259, 2: 574, 3: 546, 4: 247, 5: 60, 6: 4}
N7-V0014 · L1271 · B22 · V · לביצוע · מקור: —
    צפוי: mean overlap: 2.4954  of 6
N7-V0015 · L1272 · B22 · V · לביצוע · מקור: —
    צפוי: expected overlap if x_(n+1) were any 6-subset of 1..37 : 6*|U|/37 for mean |U| = 15.203  ->  2.4653
N7-V0016 · L1275 · B22 · V · לביצוע · מקור: —
    צפוי: distinct tau patterns observed: 775 of 4^6 = 4096 possible
N7-V0017 · L1276 · B22 · V · לביצוע · מקור: —
    צפוי: the 8 most frequent:
N7-V0018 · L1277 · B22 · V · לביצוע · מקור: —
    צפוי: (0, 0, 0, 0, 0, 0)  x56
N7-V0019 · L1278 · B22 · V · לביצוע · מקור: —
    צפוי: (0, 0, 0, 1, 0, 0)  x23
N7-V0020 · L1279 · B22 · V · לביצוע · מקור: —
    צפוי: (0, 0, 1, 0, 0, 0)  x18
N7-V0021 · L1280 · B22 · V · לביצוע · מקור: —
    צפוי: (0, 0, 0, 0, 0, 1)  x18
N7-V0022 · L1281 · B22 · V · לביצוע · מקור: —
    צפוי: (0, 0, 0, 0, 0, 2)  x17
N7-V0023 · L1282 · B22 · V · לביצוע · מקור: —
    צפוי: (0, 0, 0, 0, 2, 0)  x17
N7-V0024 · L1283 · B22 · V · לביצוע · מקור: —
    צפוי: (0, 1, 0, 0, 0, 0)  x16
N7-V0025 · L1284 · B22 · V · לביצוע · מקור: —
    צפוי: (1, 0, 0, 0, 0, 0)  x16
N7-V0026 · L1285 · B22 · V · לביצוע · מקור: —
    צפוי: patterns occurring once: 468
N7-V0027 · L1292 · B22 · V · לביצוע · מקור: —
    צפוי: (x_n, x_(n-1), x_(n-2), omega)            1498              0             0             0
N7-V0028 · L1298 · B23 · V · לביצוע · מקור: —
    צפוי: המקור מדווח, לכל מחלקת זמן, את **מספר המועמדים ל-m_{n+1}** ואת העובדה שהעוקב האמיתי בתוכם:
N7-V0029 · L1304 · B23 · V · לביצוע · מקור: —
    צפוי: [4.10] DECISION: NOT CASE A - Theta reduces the candidates for m_n+1 beyond L1-L4
N7-F0030 · L1311 · B23 · F · לביצוע · מקור: —
    צפוי: וזו **מפה רב-ערכית ‏Π: B × Ω ⊸ Ω** במובן המדויק של ‏[A §3.5]: השמה שמחזירה קבוצה. ארבע הקביעות שנובעות מכאן:
N7-V0031 · L1313 · B23 · V · לביצוע · מקור: —
    צפוי: 1. **‏Π שלם, לא חלקי.** הוא מוגדר לכל ‏(b, s). ב-22 מחלקות הזמן נושאות-האילוצים הקבוצה קטנה (מינימום ‏**80** מועמדים); בשאר המחלקות ‏𝓗 ו-𝓒 טריוויאליים והקבוצה היא כל ‏A(H_n, t_{n+1}) — כ-10.9 מיליון. קבוצה גדולה היא קבוצה.
N7-F0032 · L1315 · B23 · F · לביצוע · מקור: —
    צפוי: 3. **‏[A §3.5] אינו דורש חד-ערכיות.** ‏Π: X ⊸ X הוא רב-ערכי **בהגדרה**. לכן ‏Π כשלעצמו אינו פער, ואינו חוסם דבר ב-[A].
N7-F0033 · L1316 · B23 · F · לביצוע · מקור: —
    צפוי: 4. **מה שחסר הוא ‏`Ψ_Θ`** — צירוף המרחקים עם ‏w_k ו-λ, שהיה בוחר איבר אחד מ-Π(b,s). זה בדיוק ההבדל בין מפה רב-ערכית לפונקציה. ועל כך §4.5 כבר הכריע: ב-S3 יש מצב עם שני עוקבים שונים, ולכן **לא קיימת** ‏f חד-ערכית על המצב לבדו, ושום כיול של ‏Ψ_Θ לא ייצר אותה. חד-ערכיות אפשרית רק על המכפלה המוטה ‏B × Ω (§5).
N7-F0034 · L1323 · B23 · F · לביצוע · מקור: —
    צפוי: | "‏FLT.closed חסר ולכן ‏Θ אינו אלגוריתם" | **שגוי בניסוח.** חסרה **נוסחה סגורה אחידה** כפונקציה של ‏H_n ו-t_{n+1}; האובייקטים נתונים **אקסטנסיונלית** לכל מחלקה, וזה די והותר להרצה. חוסר ניסוח סגור ≠ אי-קיום |
N7-V0035 · L1332 · B23 · V · לביצוע · מקור: kim2_code/yes_no_verify.out
    צפוי: 7:PASS Q1.41 reader-errors : 0
N7-V0036 · L1337 · B23 · V · לביצוע · מקור: kim2_code/regularity_test.out
    צפוי: 10:R122 | REPORT | bound on the number of summary states for S11 | |Omega_S11| * 7 = 113,479,786 - large, and finite
N7-V0037 · L1338 · B23 · V · לביצוע · מקור: kim2_code/regularity_test.out
    צפוי: 11:R130 | REPORT | ANSWER Q1 | YES. Finitely many summary states suffice. No unbounded counter is needed. The only clause that would have required unbounded memory is the no-repeat-inside-H_n clause of the candidate formula in section 10.6, and that clause is refuted by the data (R110): it is a candidate, marked "not tested", not a law.
N7-V0038 · L1343 · B23 · V · לביצוע · מקור: kim2_code/regularity_test.out
    צפוי: === deg23 1503
N7-V0039 · L1350 · B23 · V · לביצוע · מקור: kim2_code/regularity_test.out
    צפוי: 21:  shape (d1..d5) invariant under translations, reversed under reflection: distinct shapes 4523  up to reversal 4497
N7-F0040 · L1372 · B25 · F · לביצוע · מקור: Kiki2/tree/code/build_tree.py
    צפוי: Mor	f3e15543fa24412e930b2389ffffd8bb5f1ef580	Kiki2/tree/code/build_tree.py	67	N(2, 'D', 'DEFINITIONS_KIM2.md (ענף Kim2) שורות 191, 273, 334: ‏Π קיים כמפה רב-ערכית. מה שחסר הוא פונקציונל הבחירה Ψ_Θ (
N7-F0041 · L1376 · B25 · F · לביצוע · מקור: Kiki2/tree/export/tree.json
    צפוי: Mor	c6e62f19ba656cb431151fbd9c12c4c34839130a	Kiki2/tree/export/tree.json	134	"text": "DEFINITIONS_KIM2.md (ענף Kim2) שורות 191, 273, 334: ‏Π קיים כמפה רב-ערכית. מה שחסר הוא פונקציונל הבחירה Ψ_Θ (w_k
N7-F0042 · L1379 · B25 · F · לביצוע · מקור: Kiki2/tree/out/content/007372d6b52a.txt
    צפוי: Mor	36a500a9ddf9755977d26c1e054197cc566039d0	Kiki2/tree/out/content/007372d6b52a.txt	5122	2ed5707fb2ff44c6066e94931f785c6593aeb2a5 md 58 he_def | ‏**Ψ_Θ ו-extr** | אין במאגר הגדרה סגורה. ‏Ψ = (Φ, j) היא ההעתקה הח
N7-F0043 · L1380 · B25 · F · לביצוע · מקור: Kiki2/tree/out/content/007372d6b52a.txt
    צפוי: Mor	36a500a9ddf9755977d26c1e054197cc566039d0	Kiki2/tree/out/content/007372d6b52a.txt	5547	3643e489fd798d14ccb51cd0e9b3f236dc4e2912 tsv 19 he_def Γ-18 1 Γ.7 הנוסחה המועמדת השערה מועמדת, לא נבדקה x_{n+1} = I_{j_n}(x_n)
N7-F0044 · L1387 · B26 · F · לביצוע · מקור: —
    צפוי: ies, scope, results by topic, the file list) into the Kiki folder.\n   - Kiki exists only on branch `Kim` of Mor (origin/Kim). The user's explicit request is permission to push to Kim.\n\n2. Key Technical Concepts\n\n   **System structure**\n   - D1: s_{n+1} = Γ(H_n, t_{n+1}).\n   - Γ = Ψ⁻¹∘Sel∘Θ.\n   - Θ = S ∩ 𝓗 ∩ 𝓒 ∩ 𝓔.\n   - Π(b,s) is a multivalued map B×Ω ⊸ Ω.\n   - Ψ_Θ is the selection functional with weights w_k and λ (P5). I_{j_n} is the selection inside a cell (P10).\n   - Skew product: Θ(b,x) = (θ(b), T_b(x)).\n     - Base b = (φ,h) ∈ ℤ/7×T, with T
N7-V0045 · L1400 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9] Sigma_N: outside the decision and not part of layer IV (owner's decision) ; in v2 the decision relied on Sigma_N
N7-V0046 · L1401 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9] relative-interior intersection (a non-constraint): pairs meeting on the whole series 97 ; of these, meeting in every minimal valid sub-segment: 83 ; failing in at least one: 14
N7-V0047 · L1402 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9] exclusive carrier face   items occupied by one phi-class only with >= 8 of its points: 0
N7-V0048 · L1403 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9] exclusive cell j         items occupied by one phi-class only with >= 8 of its points: 0
N7-V0049 · L1404 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9] exclusive fibre size f   items occupied by one phi-class only with >= 8 of its points: 0
N7-V0050 · L1405 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9] exclusion carrier face           (class, item) pairs with the class absent from an occupied item:    710 ; meeting the threshold per side (class >= 9 points, item >= 9 points of other classes): 25
N7-V0051 · L1406 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9] exclusion cell j                 (class, item) pairs with the class absent from an occupied item:      7 ; meeting the threshold per side (class >= 9 points, item >= 9 points of other classes): 4
N7-V0052 · L1407 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9] exclusion fibre size f           (class, item) pairs with the class absent from an occupied item:     12 ; meeting the threshold per side (class >= 9 points, item >= 9 points of other classes): 3
N7-V0053 · L1408 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9] exclusion source face m_n        (class, item) pairs with the class absent from an occupied item:   2654 ; meeting the threshold per side (class >= 9 points, item >= 9 points of other classes): 76
N7-V0054 · L1409 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9] exclusion target face m_n+1      (class, item) pairs with the class absent from an occupied item:   2653 ; meeting the threshold per side (class >= 9 points, item >= 9 points of other classes): 76
N7-V0055 · L1410 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9] exclusion source cell j_n        (class, item) pairs with the class absent from an occupied item:     41 ; meeting the threshold per side (class >= 9 points, item >= 9 points of other classes): 12
N7-V0056 · L1411 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9] exclusion target cell j_n+1      (class, item) pairs with the class absent from an occupied item:     37 ; meeting the threshold per side (class >= 9 points, item >= 9 points of other classes): 8
N7-V0057 · L1412 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9] exclusion source fibre f_n       (class, item) pairs with the class absent from an occupied item:     56 ; meeting the threshold per side (class >= 9 points, item >= 9 points of other classes): 7
N7-V0058 · L1413 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9] exclusion target fibre f_n+1     (class, item) pairs with the class absent from an occupied item:     56 ; meeting the threshold per side (class >= 9 points, item >= 9 points of other classes): 6
N7-V0059 · L1414 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9] every listed constraint is defined on a time-induced class and fails for at least one state/step outside that class ; L1-L4 hold for all 1748 transitions (4.10) ; hence none follows from L1-L4 or from a time-blind invariant
N7-V0060 · L1416 · B28 · V · לביצוע · מקור: —
    צפוי: 217
N7-V0061 · L1417 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion cell j               item 2                                  class phi=3(Wed)       (n =   21) never touches it ; other classes on it:  126
N7-V0062 · L1418 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion cell j               item 2                                  class phi=1(Mon)       (n =    9) never touches it ; other classes on it:  126
N7-V0063 · L1419 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion cell j               item 3                                  class phi=3(Wed)       (n =   21) never touches it ; other classes on it:   24
N7-V0064 · L1420 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion cell j               item 3                                  class phi=0(Sun)       (n =   37) never touches it ; other classes on it:   24
N7-V0065 · L1421 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion fibre size f         item 3                                  class phi=1(Mon)       (n =    9) never touches it ; other classes on it:  308
N7-V0066 · L1422 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion fibre size f         item 4                                  class phi=0(Sun)       (n =   37) never touches it ; other classes on it:   56
N7-V0067 · L1423 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion fibre size f         item 4                                  class phi=1(Mon)       (n =    9) never touches it ; other classes on it:   56
N7-V0068 · L1424 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion source cell j_n      item 2                                  class Sat->Wed,w=0     (n =   21) never touches it ; other classes on it:  126
N7-V0069 · L1425 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion source cell j_n      item 2                                  class Wed->Sat,w=0     (n =   21) never touches it ; other classes on it:  126
N7-V0070 · L1426 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion source cell j_n      item 2                                  class Sat->Mon,w=0     (n =    9) never touches it ; other classes on it:  126
N7-V0071 · L1427 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion source cell j_n      item 2                                  class Mon->Sat,w=0     (n =    9) never touches it ; other classes on it:  126
N7-V0072 · L1428 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion source cell j_n      item 2                                  class Sat->Thu,w=0     (n =   12) never touches it ; other classes on it:  126
N7-V0073 · L1429 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion source cell j_n      item 2                                  class Thu->Tue,w=0     (n =    9) never touches it ; other classes on it:  126
N7-V0074 · L1430 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion source cell j_n      item 3                                  class Sat->Wed,w=0     (n =   21) never touches it ; other classes on it:   24
N7-V0075 · L1431 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion source cell j_n      item 3                                  class Wed->Sat,w=0     (n =   21) never touches it ; other classes on it:   24
N7-V0076 · L1432 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion source cell j_n      item 3                                  class Sun->Tue,w=0     (n =   36) never touches it ; other classes on it:   24
N7-V0077 · L1433 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion source cell j_n      item 3                                  class Sat->Mon,w=0     (n =    9) never touches it ; other classes on it:   24
N7-V0078 · L1434 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion source cell j_n      item 3                                  class Sat->Thu,w=0     (n =   12) never touches it ; other classes on it:   24
N7-V0079 · L1435 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion source cell j_n      item 3                                  class Thu->Tue,w=0     (n =    9) never touches it ; other classes on it:   24
N7-V0080 · L1436 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion target cell j_n+1    item 2                                  class Sat->Wed,w=0     (n =   21) never touches it ; other classes on it:  126
N7-V0081 · L1437 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion target cell j_n+1    item 2                                  class Sat->Mon,w=0     (n =    9) never touches it ; other classes on it:  126
N7-V0082 · L1438 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion target cell j_n+1    item 3                                  class Sat->Wed,w=0     (n =   21) never touches it ; other classes on it:   24
N7-V0083 · L1439 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion target cell j_n+1    item 3                                  class Wed->Sat,w=0     (n =   21) never touches it ; other classes on it:   24
N7-V0084 · L1440 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion target cell j_n+1    item 3                                  class Tue->Sun,w=0     (n =   34) never touches it ; other classes on it:   24
N7-V0085 · L1441 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion target cell j_n+1    item 3                                  class Tue->Thu,w=0     (n =  151) never touches it ; other classes on it:   24
N7-V0086 · L1442 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion target cell j_n+1    item 3                                  class Mon->Sat,w=0     (n =    9) never touches it ; other classes on it:   24
N7-V0087 · L1443 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion target cell j_n+1    item 3                                  class Thu->Tue,w=0     (n =    9) never touches it ; other classes on it:   24
N7-V0088 · L1444 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion source fibre f_n     item 3                                  class Mon->Sat,w=0     (n =    9) never touches it ; other classes on it:  308
N7-V0089 · L1445 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion source fibre f_n     item 4                                  class Sat->Wed,w=0     (n =   21) never touches it ; other classes on it:   56
N7-V0090 · L1446 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion source fibre f_n     item 4                                  class Sun->Tue,w=0     (n =   36) never touches it ; other classes on it:   56
N7-V0091 · L1447 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion source fibre f_n     item 4                                  class Sat->Mon,w=0     (n =    9) never touches it ; other classes on it:   56
N7-V0092 · L1448 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion source fibre f_n     item 4                                  class Mon->Sat,w=0     (n =    9) never touches it ; other classes on it:   56
N7-V0093 · L1449 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion source fibre f_n     item 4                                  class Sat->Thu,w=0     (n =   12) never touches it ; other classes on it:   56
N7-V0094 · L1450 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion source fibre f_n     item 4                                  class Thu->Tue,w=0     (n =    9) never touches it ; other classes on it:   56
N7-V0095 · L1451 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion target fibre f_n+1   item 3                                  class Sat->Mon,w=0     (n =    9) never touches it ; other classes on it:  308
N7-V0096 · L1452 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion target fibre f_n+1   item 4                                  class Wed->Sat,w=0     (n =   21) never touches it ; other classes on it:   56
N7-V0097 · L1453 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion target fibre f_n+1   item 4                                  class Tue->Sun,w=0     (n =   34) never touches it ; other classes on it:   56
N7-V0098 · L1454 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion target fibre f_n+1   item 4                                  class Sat->Mon,w=0     (n =    9) never touches it ; other classes on it:   56
N7-V0099 · L1455 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion target fibre f_n+1   item 4                                  class Mon->Sat,w=0     (n =    9) never touches it ; other classes on it:   56
N7-V0100 · L1456 · B28 · V · לביצוע · מקור: —
    צפוי: [4.9]   exclusion target fibre f_n+1   item 4                                  class Thu->Tue,w=0     (n =    9) never touches it ; other classes on it:   56
N7-V0101 · L1461 · B29 · V · לביצוע · מקור: —
    צפוי: 156
N7-V0102 · L1462 · B29 · V · לביצוע · מקור: —
    צפוי: 0
N7-V0103 · L1464 · B29 · V · לביצוע · מקור: —
    צפוי: [4.9] cone Sun->Thu,w=0     M = 1 < 8 : below the threshold
N7-V0104 · L1465 · B29 · V · לביצוע · מקור: —
    צפוי: [4.9] cone Tue->Tue,w=3     M = 1 < 8 : below the threshold
N7-V0105 · L1466 · B29 · V · לביצוע · מקור: —
    צפוי: [4.9] cone Tue->Fri,w=0     M = 1 < 8 : below the threshold
N7-V0106 · L1467 · B29 · V · לביצוע · מקור: —
    צפוי: [4.9] cone Tue->Sat,w=1     M = 1 < 8 : below the threshold
N7-V0107 · L1468 · B29 · V · לביצוע · מקור: —
    צפוי: [4.9] cone Tue->Sat,w=5     M = 1 < 8 : below the threshold
N7-V0108 · L1469 · B29 · V · לביצוע · מקור: —
    צפוי: [4.9] cone Thu->Sun,w=0     M = 3 < 8 : below the threshold
N7-V0109 · L1470 · B29 · V · לביצוע · מקור: —
    צפוי: [4.9] cone Thu->Tue,w=4     M = 1 < 8 : below the threshold
N7-V0110 · L1471 · B29 · V · לביצוע · מקור: —
    צפוי: [4.9] cone Thu->Sat,w=1     M = 1 < 8 : below the threshold
N7-V0111 · L1472 · B29 · V · לביצוע · מקור: —
    צפוי: [4.9] cone Fri->Tue,w=0     M = 1 < 8 : below the threshold
N7-V0112 · L1473 · B29 · V · לביצוע · מקור: —
    צפוי: [4.9] cone Sat->Sat,w=1     M = 2 < 8 : below the threshold
N7-V0113 · L1474 · B29 · V · לביצוע · מקור: —
    צפוי: [4.9] common face states phi=5(Fri)                        n = 1 < k + 2 = 7 : below the threshold
N7-V0114 · L1475 · B29 · V · לביצוע · מקור: —
    צפוי: [4.9] common face sources m_n of Tue->Tue,w=3              n = 1 < k + 2 = 6 : below the threshold
N7-V0115 · L1476 · B29 · V · לביצוע · מקור: —
    צפוי: [4.9] common face targets m_n+1 of Tue->Tue,w=3            n = 1 < k + 2 = 7 : below the threshold
N7-V0116 · L1477 · B29 · V · לביצוע · מקור: —
    צפוי: [4.9] common face sources m_n of Tue->Fri,w=0              n = 1 < k + 2 = 8 : below the threshold
N7-V0117 · L1478 · B29 · V · לביצוע · מקור: —
    צפוי: [4.9] common face targets m_n+1 of Tue->Fri,w=0            n = 1 < k + 2 = 7 : below the threshold
N7-V0118 · L1479 · B29 · V · לביצוע · מקור: —
    צפוי: [4.9] common face sources m_n of Tue->Sat,w=1              n = 1 < k + 2 = 6 : below the threshold
N7-V0119 · L1480 · B29 · V · לביצוע · מקור: —
    צפוי: [4.9] common face targets m_n+1 of Tue->Sat,w=5            n = 1 < k + 2 = 8 : below the threshold
N7-V0120 · L1481 · B29 · V · לביצוע · מקור: —
    צפוי: [4.9] common face sources m_n of Thu->Tue,w=4              n = 1 < k + 2 = 8 : below the threshold
N7-V0121 · L1482 · B29 · V · לביצוע · מקור: —
    צפוי: [4.9] common face sources m_n of Thu->Sat,w=1              n = 1 < k + 2 = 8 : below the threshold
N7-V0122 · L1483 · B29 · V · לביצוע · מקור: —
    צפוי: [4.9] common face targets m_n+1 of Thu->Sat,w=1            n = 1 < k + 2 = 6 : below the threshold
N7-V0123 · L1484 · B29 · V · לביצוע · מקור: —
    צפוי: [4.9] common face sources m_n of Fri->Tue,w=0              n = 1 < k + 2 = 7 : below the threshold
N7-V0124 · L1485 · B29 · V · לביצוע · מקור: —
    צפוי: [4.9] common face targets m_n+1 of Fri->Tue,w=0            n = 1 < k + 2 = 8 : below the threshold
N7-F0125 · L1486 · B29 · F · לביצוע · מקור: —
    צפוי: [4.9] containment steps conv(1) ⊆ conv(2) ((2, 2, 3), (6, 2, 0)): a side has 1 < 8 points (threshold per side) : below the threshold
N7-F0126 · L1487 · B29 · F · לביצוע · מקור: —
    צפוי: [4.9] containment steps conv(2) ⊆ conv(1) ((2, 4, 0), (2, 5, 0)): a side has 1 < 8 points (threshold per side) : below the threshold
N7-F0127 · L1488 · B29 · F · לביצוע · מקור: —
    צפוי: [4.9] containment steps conv(2) ⊆ conv(1) ((2, 4, 0), (2, 6, 1)): a side has 1 < 8 points (threshold per side) : below the threshold
N7-F0128 · L1489 · B29 · F · לביצוע · מקור: —
    צפוי: [4.9] containment steps conv(1) ⊆ conv(2) ((2, 5, 0), (2, 6, 0)): a side has 1 < 8 points (threshold per side) : below the threshold
N7-F0129 · L1490 · B29 · F · לביצוע · מקור: —
    צפוי: [4.9] containment steps conv(1) ⊆ conv(2) ((2, 5, 0), (4, 6, 0)): a side has 1 < 8 points (threshold per side) : below the threshold
N7-F0130 · L1491 · B29 · F · לביצוע · מקור: —
    צפוי: [4.9] containment steps conv(1) ⊆ conv(2) ((2, 5, 0), (6, 2, 0)): a side has 1 < 8 points (threshold per side) : below the threshold
N7-F0131 · L1492 · B29 · F · לביצוע · מקור: —
    צפוי: [4.9] containment steps conv(2) ⊆ conv(1) ((2, 6, 0), (2, 6, 1)): a side has 1 < 8 points (threshold per side) : below the threshold
N7-F0132 · L1493 · B29 · F · לביצוע · מקור: —
    צפוי: [4.9] containment steps conv(2) ⊆ conv(1) ((2, 6, 0), (2, 6, 5)): a side has 1 < 8 points (threshold per side) : below the threshold
N7-F0133 · L1494 · B29 · F · לביצוע · מקור: —
    צפוי: [4.9] containment steps conv(2) ⊆ conv(1) ((2, 6, 0), (5, 2, 0)): a side has 1 < 8 points (threshold per side) : below the threshold
N7-F0134 · L1495 · B29 · F · לביצוע · מקור: —
    צפוי: [4.9] containment steps conv(1) ⊆ conv(2) ((2, 6, 1), (4, 6, 0)): a side has 1 < 8 points (threshold per side) : below the threshold
N7-F0135 · L1496 · B29 · F · לביצוע · מקור: —
    צפוי: [4.9] containment steps conv(1) ⊆ conv(2) ((2, 6, 1), (6, 2, 0)): a side has 1 < 8 points (threshold per side) : below the threshold
N7-F0136 · L1497 · B29 · F · לביצוע · מקור: —
    צפוי: [4.9] containment steps conv(1) ⊆ conv(2) ((5, 2, 0), (6, 2, 0)): a side has 1 < 8 points (threshold per side) : below the threshold
N7-V0137 · L1498 · B29 · V · לביצוע · מקור: —
    צפוי: 1 [4.9] common face sources m_n of Fri->Tue,w=0              n = 1 < k + 2 = 7
N7-V0138 · L1499 · B29 · V · לביצוע · מקור: —
    צפוי: 1 [4.9] common face sources m_n of Thu->Sat,w=1              n = 1 < k + 2 = 8
N7-V0139 · L1500 · B29 · V · לביצוע · מקור: —
    צפוי: 1 [4.9] common face sources m_n of Thu->Tue,w=4              n = 1 < k + 2 = 8
N7-V0140 · L1501 · B29 · V · לביצוע · מקור: —
    צפוי: 1 [4.9] common face sources m_n of Tue->Fri,w=0              n = 1 < k + 2 = 8
N7-V0141 · L1502 · B29 · V · לביצוע · מקור: —
    צפוי: 1 [4.9] common face sources m_n of Tue->Sat,w=1              n = 1 < k + 2 = 6
N7-V0142 · L1503 · B29 · V · לביצוע · מקור: —
    צפוי: 1 [4.9] common face sources m_n of Tue->Tue,w=3              n = 1 < k + 2 = 6
N7-V0143 · L1504 · B29 · V · לביצוע · מקור: —
    צפוי: 1 [4.9] common face states phi=5(Fri)                        n = 1 < k + 2 = 7
N7-V0144 · L1505 · B29 · V · לביצוע · מקור: —
    צפוי: 1 [4.9] common face targets m_n+1 of Fri->Tue,w=0            n = 1 < k + 2 = 8
N7-V0145 · L1506 · B29 · V · לביצוע · מקור: —
    צפוי: 1 [4.9] common face targets m_n+1 of Thu->Sat,w=1            n = 1 < k + 2 = 6
N7-V0146 · L1507 · B29 · V · לביצוע · מקור: —
    צפוי: 1 [4.9] common face targets m_n+1 of Tue->Fri,w=0            n = 1 < k + 2 = 7
N7-V0147 · L1508 · B29 · V · לביצוע · מקור: —
    צפוי: 1 [4.9] common face targets m_n+1 of Tue->Sat,w=5            n = 1 < k + 2 = 8
N7-V0148 · L1509 · B29 · V · לביצוע · מקור: —
    צפוי: 1 [4.9] common face targets m_n+1 of Tue->Tue,w=3            n = 1 < k + 2 = 7
N7-V0149 · L1510 · B29 · V · לביצוע · מקור: —
    צפוי: 1 [4.9] cone Fri->Tue,w=0     M = 1 < 8
N7-V0150 · L1511 · B29 · V · לביצוע · מקור: —
    צפוי: 1 [4.9] cone Sat->Sat,w=1     M = 2 < 8
N7-V0151 · L1512 · B29 · V · לביצוע · מקור: —
    צפוי: 1 [4.9] cone Sun->Thu,w=0     M = 1 < 8
N7-V0152 · L1513 · B29 · V · לביצוע · מקור: —
    צפוי: 1 [4.9] cone Thu->Sat,w=1     M = 1 < 8
N7-V0153 · L1514 · B29 · V · לביצוע · מקור: —
    צפוי: 1 [4.9] cone Thu->Sun,w=0     M = 3 < 8
N7-V0154 · L1515 · B29 · V · לביצוע · מקור: —
    צפוי: 1 [4.9] cone Thu->Tue,w=4     M = 1 < 8
N7-V0155 · L1516 · B29 · V · לביצוע · מקור: —
    צפוי: 1 [4.9] cone Tue->Fri,w=0     M = 1 < 8
N7-V0156 · L1517 · B29 · V · לביצוע · מקור: —
    צפוי: 1 [4.9] cone Tue->Sat,w=1     M = 1 < 8
N7-V0157 · L1518 · B29 · V · לביצוע · מקור: —
    צפוי: 1 [4.9] cone Tue->Sat,w=5     M = 1 < 8
N7-V0158 · L1519 · B29 · V · לביצוע · מקור: —
    צפוי: 1 [4.9] cone Tue->Tue,w=3     M = 1 < 8
N7-F0159 · L1520 · B29 · F · לביצוע · מקור: —
    צפוי: 1 [4.9] containment steps conv(1) ⊆ conv(2) ((2, 2, 3), (6, 2, 0)): a side has 1 < 8 points (threshold per side)
N7-F0160 · L1521 · B29 · F · לביצוע · מקור: —
    צפוי: 1 [4.9] containment steps conv(1) ⊆ conv(2) ((2, 5, 0), (2, 6, 0)): a side has 1 < 8 points (threshold per side)
N7-F0161 · L1522 · B29 · F · לביצוע · מקור: —
    צפוי: 1 [4.9] containment steps conv(1) ⊆ conv(2) ((2, 5, 0), (4, 6, 0)): a side has 1 < 8 points (threshold per side)
N7-F0162 · L1523 · B29 · F · לביצוע · מקור: —
    צפוי: 1 [4.9] containment steps conv(1) ⊆ conv(2) ((2, 5, 0), (6, 2, 0)): a side has 1 < 8 points (threshold per side)
N7-F0163 · L1524 · B29 · F · לביצוע · מקור: —
    צפוי: 1 [4.9] containment steps conv(1) ⊆ conv(2) ((2, 6, 1), (4, 6, 0)): a side has 1 < 8 points (threshold per side)
N7-F0164 · L1525 · B29 · F · לביצוע · מקור: —
    צפוי: 1 [4.9] containment steps conv(1) ⊆ conv(2) ((2, 6, 1), (6, 2, 0)): a side has 1 < 8 points (threshold per side)
N7-F0165 · L1526 · B29 · F · לביצוע · מקור: —
    צפוי: 1 [4.9] containment steps conv(1) ⊆ conv(2) ((5, 2, 0), (6, 2, 0)): a side has 1 < 8 points (threshold per side)
N7-F0166 · L1527 · B29 · F · לביצוע · מקור: —
    צפוי: 1 [4.9] containment steps conv(2) ⊆ conv(1) ((2, 4, 0), (2, 5, 0)): a side has 1 < 8 points (threshold per side)
N7-F0167 · L1528 · B29 · F · לביצוע · מקור: —
    צפוי: 1 [4.9] containment steps conv(2) ⊆ conv(1) ((2, 4, 0), (2, 6, 1)): a side has 1 < 8 points (threshold per side)
N7-F0168 · L1529 · B29 · F · לביצוע · מקור: —
    צפוי: 1 [4.9] containment steps conv(2) ⊆ conv(1) ((2, 6, 0), (2, 6, 1)): a side has 1 < 8 points (threshold per side)
N7-F0169 · L1530 · B29 · F · לביצוע · מקור: —
    צפוי: 1 [4.9] containment steps conv(2) ⊆ conv(1) ((2, 6, 0), (2, 6, 5)): a side has 1 < 8 points (threshold per side)
N7-F0170 · L1531 · B29 · F · לביצוע · מקור: —
    צפוי: 1 [4.9] containment steps conv(2) ⊆ conv(1) ((2, 6, 0), (5, 2, 0)): a side has 1 < 8 points (threshold per side)
N7-V0171 · L1537 · B30 · V · לביצוע · מקור: —
    צפוי: 3
N7-V0172 · L1538 · B30 · V · לביצוע · מקור: —
    צפוי: [4.9] separation {Fri} | rest                                 n = 1 + 1748 : a side has fewer than 9 points (threshold p
N7-V0173 · L1539 · B30 · V · לביצוע · מקור: —
    צפוי: [4.9] separation Sun->Thu,w=0 | rest                          n = 1 + 1747 : a side has fewer than 9 points (threshold p
N7-V0174 · L1540 · B30 · V · לביצוע · מקור: —
    צפוי: [4.9] separation Thu->Sat,w=1 | rest                          n = 1 + 1747 : a side has fewer than 9 points (threshold p
N7-V0175 · L1541 · B30 · V · לביצוע · מקור: —
    צפוי: 6
N7-F0176 · L1542 · B30 · F · לביצוע · מקור: —
    צפוי: 2:#   counting set = only the partitions induced by the time coordinates (phi_n, phi_n+1, floor(h/7)) ; exact counts of separable partitions,
N7-F0177 · L1543 · B30 · F · לביצוע · מקור: —
    צפוי: 344:def relint_meet(A_, B_):                                 # Rockafellar Thm 11.3: relint conv(A) ∩ relint conv(B) = ∅  <=>  A, B properly separable
N7-V0178 · L1544 · B30 · V · לביצוע · מקור: —
    צפוי: 355:def contained(A_, B_): return all(separate([a], B_) is None for a in A_)        # a in conv(B)  <=>  {a} and B are not strictly separable
N7-F0179 · L1545 · B30 · F · לביצוע · מקור: —
    צפוי: 360:log("[4.6] method: relative interiors meet <=> no proper separating hyperplane exists (Rockafellar, Convex Analysis, Thm 11.3), exact LP ; conv(A) ⊆ conv(B) <=> no point of A is strictly separable from B, exact LP")
N7-V0180 · L1546 · B30 · V · לביצוע · מקור: —
    צפוי: 373:def cover(M_, d_=7): return 2 * sum(math.comb(M_ - 1, k) for k in range(d_ + 1))       # Cover (1965): separable dichotomies of M points in general position, affine R^d
N7-F0181 · L1547 · B30 · F · לביצוע · מקור: —
    צפוי: 382:        log("[4.7] %-24s %-44s n = %4d + %4d (M = %4d): separable %-5s ; Cover scale C(M,8) = %s%s" % (fam, lab, len(A_), len(B_), M_, bool(r), scale_txt(cover(M_), M_), ("  a = %s, b = %d" % (r[0], r[1])) if r else ""))
N7-V0182 · L1548 · B30 · V · לביצוע · מקור: —
    צפוי: 383:    log("[4.7] %-24s exact count: %d of %d time-induced partitions are separable by an integer hyperplane" % (fam, k, len(items)))
N7-F0183 · L1549 · B30 · F · לביצוע · מקור: —
    צפוי: 436:    elif r: log("[4.9] separation %-44s n = %d + %d : a side has fewer than %d points (threshold per side) : below the threshold" % (lab, nA, nB, NS))
N7-F0184 · L1550 · B30 · F · לביצוע · מקור: —
    צפוי: 440:    elif pr and outside > 0: log("[4.9] cone %-16s M = %d < %d : below the threshold" % (tn(c), len(VC[c]), NT))
N7-F0185 · L1551 · B30 · F · לביצוע · מקור: —
    צפוי: 445:    elif cf: log("[4.9] common face %-40s n = %d < k + 2 = %d : below the threshold" % (label, n_, k + 2))
N7-V0186 · L1552 · B30 · V · לביצוע · מקור: —
    צפוי: 472:        if nmin < thr: log("[4.9] containment %s %s %s: a side has %d < %d points (threshold per side) : below the threshold" % (fam, nm_, (k1, k2), nmin, thr)); continue
N7-V0187 · L1553 · B30 · V · לביצוע · מקור: —
    צפוי: 631:log("[4.11] exact counts over the time-induced partitions: %s" % {fam: "%d of %d separable" % (sum(1 for s in SEP if s[0] == fam and s[4]), sum(1 for s in SEP if s[0] == fam)) for fam in dict.fromkeys(s[0] for s in SEP)})
N7-F0188 · L1554 · B30 · F · לביצוע · מקור: —
    צפוי: 647:    bc = "B and C are not separable on these constraints: every constraint is indexed by (phi_n, phi_n+1) with w = 0, where h is a function of (phi_n, phi_n+1) ; the classes with w >= 1 that could separate 3
N7-F0189 · L1571 · B30 · F · לביצוע · מקור: —
    צפוי: 647:    bc = "B and C are not separable on these constraints: every constraint is indexed by (phi_n, phi_n+1) with w = 0, where h is a function of (phi_n, phi_n+1) ; the classes with w >= 1 that could separate them are below the threshold" \
N7-V0190 · L1577 · B30 · V · לביצוע · מקור: —
    צפוי: S6 = CFG["section_4_v6"]
N7-F0191 · L1578 · B30 · F · לביצוע · מקור: —
    צפוי: log("\n================ 4.9 - decision rule v6 ================")
N7-V0192 · L1579 · B30 · V · לביצוע · מקור: —
    צפוי: for k_ in ("counting_set", "threshold", "consistency", "exclusion", "Sigma_N"): log("[4.9] %s: %s" % (k_, S6[k_]))
N7-F0193 · L1580 · B30 · F · לביצוע · מקור: —
    צפוי: NS, NT = S6["min_points_separation"], S6["min_vectors_cone"]
N7-F0194 · L1581 · B30 · F · לביצוע · מקור: —
    צפוי: FINAL = []
N7-F0195 · L1584 · B30 · F · לביצוע · מקור: —
    צפוי: M_ = nA + nB
N7-F0196 · L1585 · B30 · F · לביצוע · מקור: —
    צפוי: if r and min(nA, nB) >= NS: FINAL.append(("separation", fam, lab, M_, "a = %s, b = %d" % (r[0], r[1]), "lattice (m / v, integer hyperplane)"))
N7-F0197 · L1586 · B30 · F · לביצוע · מקור: —
    צפוי: elif r: log("[4.9] separation %-44s n = %d + %d : a side has fewer than %d points (threshold per side) : below the threshold" % (lab, nA, nB, NS))
N7-F0198 · L1588 · B30 · F · לביצוע · מקור: —
    צפוי: pr, ineq, eqs, outside = CONE[c]
N7-V0199 · L1589 · B30 · V · לביצוע · מקור: —
    צפוי: if pr and outside > 0 and len(VC[c]) >= NT: FINAL.append(("cone", "steps", tn(c), len(VC[c]), "%d inequalities, %d equations ; violated by %d other steps" % (len(ineq), len(eqs), outside), "lattice (v in V_0)"))
N7-F0200 · L1590 · B30 · F · לביצוע · מקור: —
    צפוי: elif pr and outside > 0: log("[4.9] cone %-16s M = %d < %d : below the threshold" % (tn(c), len(VC[c]), NT))
N7-F0201 · L1782 · B36 · F · לביצוע · מקור: —
    צפוי: | 𝒞_{n+1} | **תת-קבוצה** של S | {m′ ∈ S : m′ − m_n ∈ A₇} ∩ קונוסים ∩ זמן; גודלה בין 80 ל-10,853,940 |
N7-F0202 · L1788 · B36 · F · לביצוע · מקור: —
    צפוי: | g | **העתקה** (𝒞_{n+1}^bounded; m_n, j_n, d_n, c_n, cls_{n+1}) ↦ (m_{n+1}, j_{n+1}) ∈ 𝒞_{n+1} × {0..3} | הטיפוס מוגדר. **הנוסחה עצמה לא נתונה במקור** (GR1). |
N7-F0203 · L1798 · B36 · F · לביצוע · מקור: —
    צפוי: | Ψ_Θ | **פונקציית ציון ממשית** על ההיסטוריה הפעילה k = b(n)..n | שקלול ליניארי של שני מרחקים עם w_k ו-λ. ‏**w_k, ‏λ והמטריקה לא קבועים במקור.** |
N7-V0204 · L1875 · B37 · V · לביצוע · מקור: —
    צפוי: - **𝒞_{n+1} — קבוצת המועמדים לצעד הבא.** תת-קבוצה של S: כל הנקודות שאפשר להגיע אליהן בצעד מ-A₇, אחרי חיתוך עם הקונוסים ועם תנאי הזמן. גודלה נע בין 80 ל-10,853,940.
N7-F0205 · L1879 · B37 · F · לביצוע · מקור: —
    צפוי: - **g — כלל הבחירה.** העתקה שמקבלת את קבוצת המועמדים ואת המצב הנוכחי, ומחזירה את המצב הבא ואת j הבא. **המקור קובע את הקלט ואת הפלט שלה, אבל לא נותן את הנוסחה עצמה.**
N7-F0206 · L1891 · B37 · F · לביצוע · מקור: —
    צפוי: - **Ψ_Θ — פונקציית ציון.** ממפה את ההיסטוריה הפעילה למספר, על ידי שקלול של שני מרחקים עם משקולות w_k ו-λ. **המקור לא קובע את המשקולות ולא את המטריקה.**
N7-V0207 · L1924 · B37 · V · לביצוע · מקור: —
    צפוי: 1. **Perm_j אינה חלק מהבחירה.** כתבתי ש-Perm_j היא "ההחלטה המשותפת עצמה". זה נכון רק במובן המבני: היא קובעת איך x ו-C יחד יוצרים את m. המקור כותב במפורש שזה "תיאור של הקידוד Φ, לא של Θ". כלומר היא לא בוחרת את הצעד הבא.
N7-V0208 · L1954 · B37 · V · לביצוע · מקור: GEO/4_time_layer_v6.py
    צפוי: Θ₀ = S: אחרי L1–L4 כל 10,898,616 הנקודות נשארות מועמדות	GEO/4_time_layer_v6.py	GEO_OUT/4_time_layer_v6.txt, שורה 1655
N7-V0209 · L1985 · B37 · V · לביצוע · מקור: GEO/4_time_layer_v6.py
    צפוי: Θ₀ = S	GEO/4_time_layer_v6.py	שורה 1655: "candidates after L1-L4 … all 10898616 points of S"
N7-V0210 · L1986 · B37 · V · לביצוע · מקור: GEO/4_time_layer_v6.py
    צפוי: Θ כסינון, ו-𝒞_{n+1}	GEO/4_time_layer_v6.py	שורות 1656–1680: לכל מחלקה, "candidates for m_n+1 80 .. 628272 …"
N7-V0211 · L2785 · B54 · V · לביצוע · מקור: hits.tsv
    צפוי: | ‏`hits.tsv` ‏(30,271 שורות), ‏`mor99_hits.tsv` ‏(775 שורות) | ‏`/tmp/claude-0/s/497344984870/scratchpad/p5p10/` |
N7-V0212 · L2786 · B54 · V · לביצוע · מקור: out_T1_garp.txt
    צפוי: | ‏`out_T1_garp.txt`, ‏`out_T1b_lp.txt` | Mor, ‏`branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/step1749_rebuild/` |
N7-V0213 · L2789 · B54 · V · לביצוע · מקור: d07_weight_vector_name.txt
    צפוי: | ‏`d07_weight_vector_name.txt` | Mor, ‏`branch_docs/Mor/dazzling-edison-5c0ijv/simplx/decisions/outputs/` |
N7-V0214 · L2824 · B54 · V · לביצוע · מקור: —
    צפוי: - ב-N_J1 יצאו גם מחלקות feasible וגם infeasible. הניבוי על דוגמאות שהוחזקו בצד: 1 ניבוי, 0 נכונים.
N7-V0215 · L2825 · B54 · V · לביצוע · מקור: —
    צפוי: - הביקורת עם מטרה מושתלת נקטעה: ‏`exit=124`.
N7-F0216 · L2831 · B54 · F · לביצוע · מקור: —
    צפוי: - וקטור המשקלים a ∈ (ℤ/m)⁷ ויום השבוע (ℤ/7) הם אובייקטים שונים.
N7-F0217 · L2832 · B54 · F · לביצוע · מקור: —
    צפוי: - הצורה שנקבעה: ‏c′ = (aᵀs + αc + β) mod 7, עם Σ a_i s_i ≡ k (mod m).
N7-V0218 · L2837 · B54 · V · לביצוע · מקור: —
    צפוי: - ‏**"ρ_n ≤ 1 at all 1748 transitions: True"**. המעבר אף פעם לא מרחיב.
N7-V0219 · L2840 · B54 · V · לביצוע · מקור: —
    צפוי: **ראיה, לפי זוג תאים (j_n, j_{n+1}):**
N7-V0220 · L2845 · B54 · V · לביצוע · מקור: —
    צפוי: | (0,0) | 657/657 |
N7-V0221 · L2846 · B54 · V · לביצוע · מקור: —
    צפוי: | (1,1) | 158/158 |
N7-V0222 · L2847 · B54 · V · לביצוע · מקור: —
    צפוי: | (2,2) | 14/14 |
N7-V0223 · L2854 · B54 · V · לביצוע · מקור: —
    צפוי: **ראיה (4_time_layer_v6 §4.3):**
N7-V0224 · L2855 · B54 · V · לביצוע · מקור: —
    צפוי: - ‏"cells j … total items occurring in exactly one class: 0". אין תא j שמופיע רק במחלקת זמן אחת.
N7-F0225 · L2860 · B54 · F · לביצוע · מקור: 04_transfer_n_to_n1.py
    צפוי: **סקריפטים מועמדים:** ‏`04_transfer_n_to_n1.py`/`.out`, ‏`cp1_consistency.py`, ‏`C5_operators.py`, ‏`10_functional.py`, ‏`T17_lattice.py`, ‏`cells_affine.py`, ‏`filters.py`, ‏`s2.py`, ‏`c3_structure.py`.
N7-V0226 · L2868 · B56 · V · לביצוע · מקור: —
    צפוי: **הרצה 1 ב-Mor:**
N7-V0227 · L2871 · B56 · V · לביצוע · מקור: —
    צפוי: - **הפלט:** 29,082 שורות.
N7-V0228 · L2874 · B56 · V · לביצוע · מקור: —
    צפוי: **הרצה 2 ב-Mor99:**
N7-V0229 · L2877 · B56 · V · לביצוע · מקור: —
    צפוי: - **הפלט:** 775 שורות.
N7-F0230 · L2883 · B56 · F · לביצוע · מקור: 04_transfer_n_to_n1.py
    צפוי: - כ-28 סקריפטים מועמדים שעלו בסינון ועוד לא פתחתי. ביניהם `04_transfer_n_to_n1.py`, ‏`cp1_consistency.py`, ‏`C5_operators.py`, ‏`4_time_layer_v6.py` ו-`10_functional.py`.
N7-V0231 · L2887 · B56 · V · לביצוע · מקור: step1749_rebuild/T1_garp.py
    צפוי: **הבדיקה:** ‏`step1749_rebuild/T1_garp.py`. היא נמצאת ב-Mor בענף `fix-dynamic-system-state-1749-lbkkhg`, ב-`branch_docs`, ועותק ב-Mor99.
N7-F0232 · L2891 · B56 · F · לביצוע · מקור: —
    צפוי: - **שלב A:** מבחן GARP, כלומר העדפה נגלית. הוא בודק אם יש בכלל פונקציית מטרה כלשהי שהבחירות בנתונים ממקסמות.
N7-F0233 · L2892 · B56 · F · לביצוע · מקור: —
    צפוי: - **שלב B:** ‏LP שמחפש משקלים f = w(c)·φ. **זו בדיוק השאלה של P5.**
N7-V0234 · L2900 · B56 · V · לביצוע · מקור: —
    צפוי: | N_D | עם שנה מטונית | 93 מתוך 93 | 1,700 |
N7-V0235 · L2908 · B56 · V · לביצוע · מקור: —
    צפוי: - ב-N_J1 יצאו מחלקות feasible (אפשריות) ומחלקות infeasible (בלתי אפשריות). הניבוי על דוגמאות שהוחזקו בצד: 1 ניבוי, 0 נכונים.
N7-V0236 · L2909 · B56 · V · לביצוע · מקור: —
    צפוי: - הביקורת עם מטרה לינארית מושתלת לא הסתיימה: ‏"exit=124", כלומר נגמר הזמן.
N7-V0237 · L2942 · B58 · V · לביצוע · מקור: verify_kim2.py
    צפוי: | ‏`verify_kim2.py` | 1 | הגדרת המצב (x, Abc). לא בדיקה של בחירה |
N7-V0238 · L2944 · B58 · V · לביצוע · מקור: —
    צפוי: **בהיסטוריה של Mor לא נמצא סקריפט נוסף שבודק את w_k, ‏λ או I_j,** מעבר למה שמצאתי בקצות: ‏T1_garp, ‏T1b_lp, ‏d07, ‏time_layer_S11 ו-4_time_layer_v6.
N7-V0239 · L2963 · B60 · V · לביצוע · מקור: final_decisions/STATUS.md
    צפוי: | ‏`final_decisions/STATUS.md`, ‏`calibration/LOCKED_RULE.json`, ‏`calibration/shift_results.json` | Mor, ענף Kim, ‏`branch_docs/Mor99/Titi/` |
N7-V0240 · L2972 · B60 · V · לביצוע · מקור: -06_LAWS.md
    צפוי: **את P5, ‏P10 וההכרעה ה-1** לקחתי מטבלת ההכרעות ב-06_LAWS.md (שורות 1035–1050). זה מסמך, לא פלט.
N7-V0241 · L3009 · B60 · V · לביצוע · מקור: —
    צפוי: - קונוסים + הפרדות: 6, ו-686 מתוך 1,748 הזזות הגיעו לערך הזה או יותר.
N7-V0242 · L3040 · B62 · V · לביצוע · מקור: —
    צפוי: Sel	הצורה Ψ_Θ מוגדרת. קבוצת המועמדים מכילה את העוקב האמיתי ב-1,748/1,748. תנאי z מתקיים ב-1,749/1,749	ערכי המשקלים w_k ו-λ (P5), ובחירת נקודה בתא (P10)	הכרעות של הבעלים
N7-V0243 · L3113 · B62 · V · לביצוע · מקור: —
    צפוי: | קבוצת המועמדים Π(b, s) תמיד מכילה את העוקב האמיתי | 1,748/1,748 | §14.4 [OWNER_SPEC], מצטט את 4_time_layer_v6 §4.10 |
N7-V0244 · L3118 · B62 · V · לביצוע · מקור: —
    צפוי: - הצורה של Sel מוגדרת במפרט [OWNER_SPEC]: ‏Ψ_Θ, צירוף מרחקים עם משקלים w_k ו-λ (P5).
N7-V0245 · L3119 · B62 · V · לביצוע · מקור: —
    צפוי: - מה שעדיין פתוח הוא ערכי המשקלים, לא הצורה (§14.4(4)).
```

## N8 · איזומטריה ו-829 — 26 משימות (0 מוחרגות)

**שיטה:** חישוב ‖Δy‖₁, ‖Δx‖₁+|ΔC| ו-j על כל הזוגות/העוקבים ב-GMR11

```text
N8-V0001 · L1339 · B23 · V · לביצוע · מקור: kim2_code/regularity_test.out
    צפוי: === L3 / V112
N8-F0002 · L1340 · B23 · F · לביצוע · מקור: kim2_code/regularity_test.out
    צפוי: origin/Kim:Kiki2/agent/laws_review/src/06_LAWS.md:664:| **L3: איזומטריה** כש-j_{n+1} = j_n (משפט 5.1) | ‏C נכנס לאותו מקום, והמיון הוא תמורה קבועה | 829/829 בעוקבים; ‏721,354/721,354 בכל הזוגות עם אותו j |
N8-F0003 · L1341 · B23 · F · לביצוע · מקור: kim2_code/regularity_test.out
    צפוי: origin/Kim:Kiki2/agent/laws_review/src/SMF.md:748:* איזומטריית L_1 בתוך תא (chk-[II1]–chk-[II2]): על פני כל \binom{1749}{2} = 1,528,626 הזוגות ב-S_{11}, פעולת המיון y = \text{sort}(x \cup \{C\}) אינה מרחיבה מרחקים (0 הפרות של \Vert{}\Delta y\Vert{}_1 \le \Vert{}\Delta x\Vert{}_1 + \vert{}\Delta C\vert{} ו-0 הפרות ב-L_2). יתרה מכך, כאשר שני מצבים נמצאים באותו תא j_n = j_{n+1} (מה שקורה ב-829 מתוך 1,748 צעדים עוקבים), ההעתקה ל-y היא איזומטריית L_1 מדויקת (829/829 שוויונות). לעומת זאת, המעבר לוקטור הפערים m עלול למתוח מרחקי L_2 עד פי \sqrt{94/25} \approx 1.9391 (chk-[II3]).
N8-V0004 · L1342 · B23 · V · לביצוע · מקור: kim2_code/regularity_test.out
    צפוי: origin/Kim:Kiki2/agent/tree/TREE.md:489:      > `V112 | S11 consecutive pairs with same j: count, isometric | (829, 829) | (829, 829) | PASS`
N8-F0005 · L1385 · B26 · F · לביצוע · מקור: —
    צפוי: , j_n, d(m_n)), ‏ν = (j_{n+1}, d_{n+1}) (CB:1–4, ‏62–73). ‏**מפתחות:** ‏j→j ו-(j, TC)→j (FN:5–16). ‏**גרף j:** ‏TREE_1, Γ-23 | L06:716, ‏519; ‏CB; ‏FN |\n| **חישוב אלגברי של s_{n+1} יחיד מתוך H_n ו-t_{n+1}** | השרשור Γ = Ψ⁻¹∘Sel∘Θ | ‏τ(m): ‏y_i = 1 + Σ_{u<i} m_u (L06:231). ‏Ψ⁻¹(m, j): ‏C = y_{j+1}, ‏x = y \\ {C} (L06:552). בתוך התא: ‏m = Amat_j·(x, C) + off_j (L06:553). ‏L3: ‏‖Δy‖₁ = ‖Δx‖₁ + \\|ΔC\\| כש-j נשמר (L06:724). במקור כתוב: \"אין במאגר נוסחה ס
N8-V0006 · L1395 · B27 · V · לביצוע · מקור: —
    צפוי: consecutive {'pairs': 1748, 'j_same': 829, 'iso': 1236, 'iso_and_jsame': 829, 'expansions': 0}
N8-V0007 · L1396 · B27 · V · לביצוע · מקור: —
    צפוי: all pairs (N(N-1)/2=1528626) {'pairs': 1528626, 'j_same': 721354, 'iso': 1092929, 'iso_and_jsame': 721354, 'expansions': 0}
N8-V0008 · L1397 · B27 · V · לביצוע · מקור: —
    צפוי: 100644 blob
N8-F0009 · L1692 · B34 · F · לביצוע · מקור: robot/02_CORE_ERRORS_MINI.md
    צפוי: U05.18345	j_n	- `Mor:claude/modest-cray-17n6ig:robot/02_CORE_ERRORS_MINI.md (+2 copies):70` — **מה זה אומר לנוסחה שלך:** הענף הראשון שלה, ‏`x_{n+1} = I_{j_n}(x_n)` כאשר `j_{n+1} = j_n`, משתמש באיזומטריה ובאופרטור Amat_j / off_j של titi2. האיזומטריה נכו�
N8-V0010 · L2838 · B54 · V · לביצוע · מקור: —
    צפוי: - איזומטריות (Δ_n = 0): **1,236**. כיווצים ממש: **512**. (‏4_time_layer_v6:115; ‏time_layer:143)
N8-V0011 · L2843 · B54 · V · לביצוע · מקור: —
    צפוי: | (j_n, j_{n+1}) | איזומטריים |
N8-V0012 · L2849 · B54 · V · לביצוע · מקור: —
    צפוי: - גם במעברים בין תאים יש איזומטריות: (0,1) ‏160/327, ‏(1,0) ‏170/325, ‏(3,2) ‏3/3.
N8-V0013 · L2850 · B54 · V · לביצוע · מקור: —
    צפוי: - **מה זה אומר:** האיזומטריה לא מוגבלת למקרה ש-j נשמר. זה מתיישב עם ההערה שלך על החלוקה ל-829.
N8-V0014 · L2869 · B56 · V · לביצוע · מקור: —
    צפוי: - **הפקודה:** ‏`git grep -n -i` על **קצה כל ענף**, עם ביטוי שכולל: ‏`w_k`, ‏`weights`, ‏`lambda`, ‏`psi_theta`, ‏`argmin`/`argmax`, ‏`extr`, ‏`nearest`, ‏`I_j`, ‏`cell_j`, ‏`isometr`, ‏`dist`+`hist`, ‏`L1`+`rank`.
N8-V0015 · L3016 · B62 · V · לביצוע · מקור: —
    צפוי: ‎האם החלוקה ל-829 מתוך 1,748 היא חלוקה שהסוכן הכניס לבדיקה, ובלעדיה הכלל נסגר על 1,748 מתוך 1,748.
N8-V0016 · L3019 · B62 · V · לביצוע · מקור: robot/verify.py
    צפוי: ‏robot/verify.py, שורות 290–302	Mor, ענף Kim	הבדיקות V110–V113
N8-F0017 · L3024 · B62 · F · לביצוע · מקור: —
    צפוי: * ‏dy = ‖Δy‖₁.
N8-V0018 · L3028 · B62 · V · לביצוע · מקור: —
    צפוי: V110	כל הזוגות ב-S11, בלי חלוקה	1,528,626 זוגות, 0 הרחבות
N8-V0019 · L3029 · B62 · V · לביצוע · מקור: —
    צפוי: V111	רק זוגות עם אותו j	721,354/721,354 שוויון
N8-V0020 · L3030 · B62 · V · לביצוע · מקור: —
    צפוי: V112	רק צעדים עוקבים עם אותו j	829/829 שוויון
N8-V0021 · L3031 · B62 · V · לביצוע · מקור: —
    צפוי: V113	ספירה בלבד	828 צעדים שבהם j נשמר, 913 שבהם j משתנה
N8-V0022 · L3033 · B62 · V · לביצוע · מקור: —
    צפוי: * הכלל עצמו הוא ‖Δy‖₁ ≤ ‖Δx‖₁ + |ΔC|. ‏V110 בודק אותו על כל הזוגות, וכל 1,748 הצעדים העוקבים נכללים בזוגות האלה. הכלל מתקיים ב-1,748 מתוך 1,748.
N8-V0023 · L3034 · B62 · V · לביצוע · מקור: —
    צפוי: * ‏829 הוא תת-חלוקה שהסוכן הוסיף: מקרה השוויון, כש-j נשמר. זו לא תוצאה של "סגור" מול "לא סגור".
N8-F0024 · L3038 · B62 · F · לביצוע · מקור: —
    צפוי: T_b על x	‏829 מתוך 1,748 צעדים נסגרים בכלל מפורש (L3: ‏C נכנס לאותו מקום, תמורה קבועה). הצעדים ב-A₆. נקודת הבסיס קובעת את הצעד הבא ב-14 מתוך 22 נקודות	כלל לשאר 919 הצעדים, שבהם j משתנה	לא נמצא בפלטים
N8-F0025 · L3073 · B62 · F · לביצוע · מקור: —
    צפוי: | **כלל מפורש ב-47% מהצעדים:** כש-j_{n+1} = j_n, ‏C נכנס לאותו מקום, והמיון הוא תמורה קבועה (איזומטריית L₁) | 829/829 בצעדים עוקבים; ‏721,354/721,354 בכל הזוגות עם אותו j | 06_LAWS:664; ‏V112 |
N8-F0026 · L3074 · B62 · F · לביצוע · מקור: —
    צפוי: | המיון y = sort(x ∪ {C}) לא מרחיב מרחקים | 0 הפרות ב-1,528,626 זוגות, ב-L₁ וב-L₂ | SMF:748 |
```

## N9 · אתחול בלוק ι(ρ_beg) — 19 משימות (0 מוחרגות)

**שיטה:** כלל הבלוקים מהזמן בלבד; ספירת בלוקים ומצבי התחלה מהרשומות

```text
N9-V0001 · L1345 · B23 · V · לביצוע · מקור: kim2_code/regularity_test.out
    צפוי: === T200 67
N9-F0002 · L1346 · B23 · F · לביצוע · מקור: kim2_code/regularity_test.out
    צפוי: origin/Kim:Kiki2/agent/tree/TREE.md:481:      > `PASS T200 functional-on-time : 1 | 67 מחלקות קלט-זמן, בכל אחת פלט יחיד`
N9-F0003 · L1347 · B23 · F · לביצוע · מקור: kim2_code/regularity_test.out
    צפוי: origin/Kim:Kiki2/agent/tree/export/TREE_EXPORT.md:487:      > `PASS T200 functional-on-time : 1 | 67 מחלקות קלט-זמן, בכל אחת פלט יחיד`
N9-F0004 · L1348 · B23 · F · לביצוע · מקור: kim2_code/regularity_test.out
    צפוי: origin/Kim:Kiki2/agent/tree/export/TREE_EXPORT.md:1005:| 273 | `ev_tr200` | Mor | `50605d6` | [kim2_code/the_rule.out](https://github.com/beautiti/Mor/blob/50605d6e2506a23643a25afcfd38512a90dc0529/kim2_code/the_rule.out) | `9f94e7bcbc8a` | `55db581396f99a4b` | ORIGINAL | לא | `PASS T200 functional-on-time : 1 \| 67 מחלקות קלט-זמן, בכל אחת פלט יחיד` |
N9-F0005 · L1351 · B23 · F · לביצוע · מקור: kim2_code/regularity_test.out
    צפוי: 23:== 4. state at block starts (does a gap reset the STATE to a fixed value?) ==
N9-V0006 · L1352 · B23 · V · לביצוע · מקור: kim2_code/regularity_test.out
    צפוי: 52:  distinct C at block starts: [(np.int64(1), 1), (np.int64(2), 4), (np.int64(3), 1), (np.int64(4), 2), (np.int64(5), 1), (np.int64(6), 4), (np.int64(7), 2), (np.int64(8), 2), (np.int64(10), 2), (np.int64(12), 1), (np.int64(13), 1), (np.int64(17), 1), (np.int64(19), 1), (np.int64(20), 1), (np.int64(22), 1), (np.int64(26), 1), (np.int64(35), 1), (np.int64(46), 1)]  distinct X: 28 of 28
N9-F0007 · L1355 · B24 · F · לביצוע · מקור: —
    צפוי: 1-PASS T100 theta : [14, 14, 14, 14, 14, 14, 14, 7, 7, 7, 7] | theta(r) = 2*7/|Slot(r)|
N9-F0008 · L1356 · B24 · F · לביצוע · מקור: —
    צפוי: 2:PASS T200 functional-on-time : 1 | 67 מחלקות קלט-זמן, בכל אחת פלט יחיד
N9-V0009 · L1357 · B24 · V · לביצוע · מקור: —
    צפוי: 3-PASS T210 blocks-from-time-only : 26 | הכלל קורא רק (t_n,t_{n+1},r) ומייצר 26 בלוקים
N9-V0010 · L1358 · B24 · V · לביצוע · מקור: —
    צפוי: 4-PASS T211 S11-blocks : [1001, 1, 48, 345, 191, 1, 82, 80] | מול הקורפוס מילה במילה
N9-V0011 · L1359 · B24 · V · לביצוע · מקור: —
    צפוי: 5-PASS T220 steps : 4557 | כל המעברים
N9-F0012 · L1386 · B26 · F · לביצוע · מקור: SYSTEM_MAP_FORMAL.md
    צפוי: message: \"אבל תשובתך סותרת את הקורפוס כי כן מצאנו את עומק הזיכרון ההיסטורי האם הוא נלקח בחשבון ?\"\n\n2. Key Technical Concepts\n\n   **System core**\n   - D1: s_{n+1} = Γ(H_n, t_{n+1}) ∈ Ω_{r(t_{n+1})}.\n   - Γ = Ψ⁻¹∘Sel∘Θ.\n   - Θ = S ∩ 𝓗_c(m_n) ∩ 𝓒_c(m_n) ∩ 𝓔.\n   - Automaton decomposition (titi2 SYSTEM_MAP_FORMAL.md:102; L06:170, 655): q_{n+1} = δ_A(q_n, σ^A_n), s_{n+1} = λ_A(q_n, σ^A_n). This is \"the decomposition of Θ\".\n   - A1a memory reset; ρ_beg ∈ H_n (def 9.1).\n   - Start state ι
N9-F0013 · L2994 · B60 · F · לביצוע · מקור: —
    צפוי: | איפוס ל-q₀ אחד בכל בלוק | ‏"incompatible pairs among the 25 block starts = 21 → NO machine of ANY size … resets at every block". כלומר אף מכונה, בשום גודל, לא מתאפסת לאותו מצב בכל בלוק | 07 |
N9-F0014 · L2998 · B60 · F · לביצוע · מקור: —
    צפוי: **מה זה קובע:** מצב ההתחלה של בלוק הוא פונקציה של ρ_beg. הבדיקה כבר הכריעה את זה. נשאר רק לכתוב את זה בעיקרון 8.
N9-V0015 · L3041 · B62 · V · לביצוע · מקור: —
    צפוי: ι(ρ_beg)	הראיות תומכות: 28 מצבי התחלה שונים בתחילות בלוק; כלל הבלוקים משחזר את הקורפוס	הכנסה לעיקרון 8 (הכרעה ה-1)	הכרעה של הבעלים
N9-V0016 · L3127 · B62 · V · לביצוע · מקור: —
    צפוי: | כלל הבלוקים קורא רק את הזמן ומשחזר את הקורפוס | 67 מחלקות קלט-זמן, בכל אחת פלט יחיד. נוצרים 26 בלוקים, וגודלי הבלוקים ב-S11 זהים לקורפוס מילה במילה | the_rule T200–T211 |
N9-V0017 · L3128 · B62 · V · לביצוע · מקור: —
    צפוי: | כל בלוק מתחיל במצב אחר | 28 מצבי X שונים ב-28 תחילות בלוק | 06_regimes_clocks §4 |
N9-F0018 · L3129 · B62 · F · לביצוע · מקור: —
    צפוי: | ‏ρ_beg ∈ H_n, איפוס זיכרון A1a | | הגדרה 9.1 [OWNER_SPEC] |
N9-V0019 · L3131 · B62 · V · לביצוע · מקור: —
    צפוי: **ראיה תומכת:** בהתחלה חופשית, שהיא הצורה ι(ρ_beg), אין סתירה שאינה תלויה ב-k. המכונה נבדקת לכל K, והחסמים שמתקבלים הם על מספר המצבים בלבד (a2, ‏a4).
```

## N10 · תוכנית P: הקשר לוח — 122 משימות (66 מוחרגות)

**שיטה:** הרצה חוזרת על הנתונים האמיתיים בלבד (השתולים מוחרגים)

```text
N10-V0001 · L0570 · B12 · V · לביצוע · מקור: —
    צפוי: אין נוסחה אחידה אחת לכל 1,748 המעברים. המעבר מתואר כמערכת עם קלט הקשר `c_t`:
N10-F0002 · L0571 · B12 · F · לביצוע · מקור: —
    צפוי: - **עדכון המצב:** `S_{t+1} = δ(S_t, u_t)`
N10-F0003 · L0572 · B12 · F · לביצוע · מקור: —
    צפוי: - **בחירה:** `y_{t+1} = g(S_{t+1}, u_t, 𝓜_t) ∈ 𝓜_t`
N10-F0004 · L0575 · B12 · F · לביצוע · מקור: —
    צפוי: ההקשר של מעבר `t→t+1` נקבע לפי תאריך היעד, בגרסת הלוח העברי B (אחרי שקיעה), אלא אם צוין אחרת.
N10-V0005 · L0579 · B12 · V · לביצוע · מקור: —
    צפוי: | `all` | 1 |
N10-V0006 · L0580 · B12 · V · לביצוע · מקור: —
    צפוי: | `phi` = ‏φ_t | 7 |
N10-V0007 · L0581 · B12 · V · לביצוע · מקור: —
    צפוי: | `phi_h` = ‏(φ_t, h_{t+1}) | עד 22 |
N10-V0008 · L0582 · B12 · V · לביצוע · מקור: —
    צפוי: | `hmonthA`, ‏`hmonthB` | חודש עברי (13) |
N10-V0009 · L0584 · B12 · V · לביצוע · מקור: —
    צפוי: | `hmlen` | אורך החודש העברי (29 או 30) |
N10-V0010 · L0585 · B12 · V · לביצוע · מקור: —
    צפוי: | `ylen` | אורך השנה העברית (6) |
N10-V0011 · L0586 · B12 · V · לביצוע · מקור: —
    צפוי: | `leap` | שנה מעוברת (2) |
N10-V0012 · L0587 · B12 · V · לביצוע · מקור: —
    צפוי: | `metonic` | מקום במחזור בן 19 השנים |
N10-F0013 · L0590 · B12 · F · לביצוע · מקור: —
    צפוי: | `dmod2` … `dmod10` | ‏`t_{t+1} mod m`, מניית ימים רציפה |
N10-V0014 · L0592 · B12 · V · לביצוע · מקור: —
    צפוי: **חלון:** טווח רציף של שנים עבריות (שנת היעד בגרסה B). יש 17 שנים, ולכן 153 חלונות.
N10-V0015 · L0595 · B12 · V · לביצוע · מקור: —
    צפוי: - **‏𝓜_t** = ‏𝒟 ∖ {X_t}. נוכיח בנפרד שהאילוצים הידועים אינם מצמצמים את הקבוצה הזו באופן מהותי (ראו C1).
N10-V0016 · L0596 · B12 · V · לביצוע · מקור: T3_rules.py
    צפוי: - **הדירוג:** 15 הציונים של `T3_rules.py`, אחרי תיקון המסכה, כל אחד בכיוון min ובכיוון max. הדירוג `r_t` של המצב האמיתי נקבע כך:
N10-V0017 · L0599 · B12 · V · לביצוע · מקור: —
    צפוי: - **‏MDL:** בסיס של `log₂(|𝒟|−1)` ביטים לצעד, מול קוד אליאס־גמא של `r_t+1`. השערה היא צירוף של משפחה, ערך, חלון, ציון וכיוון. מחיר המודל הוא `log₂` של מספר הבחירות בכל רכיב.
N10-V0018 · L0603 · B12 · V · לביצוע · מקור: —
    צפוי: - **מטרות:** `C_{t+1}` ו־`j_{t+1}`.
N10-V0019 · L0604 · B12 · V · לביצוע · מקור: —
    צפוי: - **מפתחות בתוך הקשר:** `()`, ‏`(C_t)`, ‏`(C_t, C_{t−1})`, ‏`(j_t)`, ‏`(C_t, j_t)`.
N10-V0020 · L0607 · B12 · V · לביצוע · מקור: —
    צפוי: - **לכל צעד:** ביט אחד שאומר אם הטבלה צדקה. אם לא, עוד `log₂(|alphabet|−1)` ביטים.
N10-F0021 · L0609 · B12 · F · לביצוע · מקור: —
    צפוי: - **מרחב החיפוש:** משפחה × ערך × חלון × מטרה × מפתח.
N10-F0022 · L0613 · B12 · F · לביצוע · מקור: —
    צפוי: - **המשפחה:** `z_t ≡ A·τ_t + B (mod N)`, כאשר τ הוא אינדקס הרשומה, מניית הימים, או `id`.
N10-V0023 · L0615 · B12 · V · לביצוע · מקור: —
    צפוי: - **מה מדווחים:** מספר הנקודות שמתאימות לזוג אחד (A, B). שתי נקודות קובעות תמיד ישר, ולכן מדווחים **עודף תמיכה**: התמיכה פחות 2.
N10-V0024 · L0619 · B12 · V · לביצוע · מקור: —
    צפוי: - **A:** לבחירה, בתוך P1.
N10-V0025 · L0620 · B12 · V · לביצוע · מקור: —
    צפוי: - **B:** להטלה, בתוך P2.
N10-V0026 · L0621 · B12 · V · לביצוע · מקור: —
    צפוי: - **הפרמטרים של כל כלל נבחרים במחולל מספרים של מערכת ההפעלה:** משפחה, ערך, חלון באמצע הסדרה (בין השנים 5774 ל־5784), ציון או טבלה, ושיעור עקביות מתוך {1, ‏0.75, ‏0.5}.
N10-V0027 · L0622 · B12 · V · לביצוע · מקור: —
    צפוי: - **אטימות:** הפרמטרים נשמרים בקובץ חתום שאינו במאגר. רק טביעת ה־sha256 שלו נשמרת לפני הגילוי, וקוד הגילוי אינו קורא את הקובץ.
N10-V0028 · L0636 · B13 · V · מוחרג (out_P1_selection_plantA.txt) · מקור: out_P1_selection_plantA.txt
    צפוי: 371.82  hmonthB   1                5780-5784 min L1(m, m_t-2)                  38
N10-V0029 · L0637 · B13 · V · מוחרג (out_P1_selection_plantA.txt) · מקור: out_P1_selection_plantA.txt
    צפוי: 371.82  hmonthA   1                5781-5784 min L1(m, m_t-2)                  38
N10-V0030 · L0638 · B13 · V · מוחרג (out_P1_selection_plantA.txt) · מקור: out_P1_selection_plantA.txt
    צפוי: 371.82  hmonthA   1                5780-5784 min L1(m, m_t-2)                  38
N10-V0031 · L0639 · B13 · V · מוחרג (out_P1_selection_plantA.txt) · מקור: out_P1_selection_plantA.txt
    צפוי: 363.82  hmonthB   1                5778-5783 min L1(m, m_t-2)                  46
N10-V0032 · L0640 · B13 · V · מוחרג (out_P1_selection_plantA.txt) · מקור: out_P1_selection_plantA.txt
    צפוי: 363.82  hmonthA   1                5778-5783 min L1(m, m_t-2)                  46
N10-V0033 · L0641 · B13 · V · מוחרג (out_P1_selection_plantA.txt) · מקור: out_P1_selection_plantA.txt
    צפוי: 362.82  hmonthB   1                5779-5784 min L1(m, m_t-2)                  47
N10-V0034 · L0642 · B13 · V · מוחרג (out_P1_selection_plantA.txt) · מקור: out_P1_selection_plantA.txt
    צפוי: 362.82  hmonthA   1                5779-5784 min L1(m, m_t-2)                  47
N10-V0035 · L0643 · B13 · V · מוחרג (out_P1_selection_plantA.txt) · מקור: out_P1_selection_plantA.txt
    צפוי: 361.82  hmonthB   1                5781-5785 min L1(m, m_t-2)                  48
N10-F0036 · L0645 · B13 · F · לביצוע · מקור: out_P1_selection_real.txt
    צפוי: -23.50  dmod7     0                5779-5779 min L1(m, m_t-0)                   3
N10-V0037 · L0646 · B13 · V · לביצוע · מקור: out_P1_selection_real.txt
    צפוי: -23.50  phi       1                5781-5787 min L1(m, m_t-0)                   3
N10-V0038 · L0647 · B13 · V · לביצוע · מקור: out_P1_selection_real.txt
    צפוי: -23.50  phi       1                5781-5786 min L1(m, m_t-0)                   3
N10-V0039 · L0648 · B13 · V · לביצוע · מקור: out_P1_selection_real.txt
    צפוי: -23.50  phi       1                5781-5785 min L1(m, m_t-0)                   3
N10-V0040 · L0649 · B13 · V · לביצוע · מקור: out_P1_selection_real.txt
    צפוי: -23.50  phi       1                5780-5787 min L1(m, m_t-0)                   3
N10-V0041 · L0650 · B13 · V · לביצוע · מקור: out_P1_selection_real.txt
    צפוי: -23.50  phi       1                5780-5786 min L1(m, m_t-0)                   3
N10-V0042 · L0651 · B13 · V · לביצוע · מקור: out_P1_selection_real.txt
    צפוי: -23.50  phi       1                5780-5785 min L1(m, m_t-0)                   3
N10-F0043 · L0652 · B13 · F · לביצוע · מקור: out_P1_selection_real.txt
    צפוי: -23.50  dmod7     1                5781-5787 min L1(m, m_t-0)                   3
N10-F0044 · L0654 · B13 · F · מוחרג (out_P2_projection_plantB.txt) · מקור: out_P2_projection_plantB.txt
    צפוי: 9.18  dmod4     1                      5780-5782 C_t+1  (C_t)           81
N10-F0045 · L0655 · B13 · F · מוחרג (out_P2_projection_plantB.txt) · מקור: out_P2_projection_plantB.txt
    צפוי: 7.66  dmod4     1                      5777-5783 C_t+1  (C_t)          193
N10-F0046 · L0656 · B13 · F · מוחרג (out_P2_projection_plantB.txt) · מקור: out_P2_projection_plantB.txt
    צפוי: 6.51  dmod4     1                      5776-5783 C_t+1  (C_t)          220
N10-F0047 · L0657 · B13 · F · מוחרג (out_P2_projection_plantB.txt) · מקור: out_P2_projection_plantB.txt
    צפוי: 6.34  dmod4     1                      5780-5784 C_t+1  (C_t)          139
N10-F0048 · L0658 · B13 · F · מוחרג (out_P2_projection_plantB.txt) · מקור: out_P2_projection_plantB.txt
    צפוי: 4.79  dmod4     1                      5780-5783 C_t+1  (C_t,j_t)      107
N10-F0049 · L0659 · B13 · F · מוחרג (out_P2_projection_plantB.txt) · מקור: out_P2_projection_plantB.txt
    צפוי: 3.71  dmod4     1                      5775-5783 C_t+1  (C_t)          246
N10-F0050 · L0660 · B13 · F · מוחרג (out_P2_projection_plantB.txt) · מקור: out_P2_projection_plantB.txt
    צפוי: 2.41  dmod4     1                      5780-5785 C_t+1  (C_t)          165
N10-F0051 · L0661 · B13 · F · מוחרג (out_P2_projection_plantB.txt) · מקור: out_P2_projection_plantB.txt
    צפוי: 1.52  dmod4     1                      5778-5783 C_t+1  (C_t,j_t)      166
N10-V0052 · L0663 · B13 · V · לביצוע · מקור: out_P2_projection_real.txt
    צפוי: -11.84  gmonth    5                      5775-5786 C_t+1  (C_t,j_t)      117
N10-V0053 · L0664 · B13 · V · לביצוע · מקור: out_P2_projection_real.txt
    צפוי: -11.84  gmonth    5                      5774-5787 C_t+1  (C_t,j_t)      126
N10-V0054 · L0665 · B13 · V · לביצוע · מקור: out_P2_projection_real.txt
    צפוי: -11.84  gmonth    5                      5774-5786 C_t+1  (C_t,j_t)      126
N10-V0055 · L0666 · B13 · V · לביצוע · מקור: out_P2_projection_real.txt
    צפוי: -12.03  gmonth    5                      5776-5787 C_t+1  (C_t,j_t)      108
N10-V0056 · L0667 · B13 · V · לביצוע · מקור: out_P2_projection_real.txt
    צפוי: -12.03  gmonth    5                      5776-5786 C_t+1  (C_t,j_t)      108
N10-F0057 · L0668 · B13 · F · לביצוע · מקור: out_P2_projection_real.txt
    צפוי: -12.48  dmod5     0                      5773-5773 C_t+1  (j_t)           21
N10-V0058 · L0669 · B13 · V · לביצוע · מקור: out_P2_projection_real.txt
    צפוי: -12.62  gmonth    5                      5775-5787 C_t+1  (C_t)          117
N10-V0059 · L0670 · B13 · V · לביצוע · מקור: out_P2_projection_real.txt
    צפוי: -12.62  gmonth    5                      5775-5786 C_t+1  (C_t)          117
N10-V0060 · L0672 · B13 · V · לביצוע · מקור: out_P3_counter.txt
    צפוי: excess 1  family leap     value 1                records   661  partners skipped (g>1000) 3
N10-F0061 · L0673 · B13 · F · לביצוע · מקור: out_P3_counter.txt
    צפוי: === tau = id: groups tested 213 ; max excess support 1 ; groups with excess > 0: 22
N10-V0062 · L0674 · B13 · V · לביצוע · מקור: out_P3_counter.txt
    צפוי: excess 1  family ylen     value 385              records   421  partners skipped (g>1000) 0
N10-V0063 · L0675 · B13 · V · לביצוע · מקור: out_P3_counter.txt
    צפוי: excess 1  family ylen     value 353              records   317  partners skipped (g>1000) 0
N10-V0064 · L0676 · B13 · V · לביצוע · מקור: out_P3_counter.txt
    צפוי: excess 1  family phi_h    value (6, 3)           records   712  partners skipped (g>1000) 0
N10-V0065 · L0677 · B13 · V · לביצוע · מקור: out_P3_counter.txt
    צפוי: excess 1  family phi_h    value (2, 4)           records   571  partners skipped (g>1000) 0
N10-V0066 · L0678 · B13 · V · לביצוע · מקור: out_P3_counter.txt
    צפוי: excess 1  family phi      value 6                records   756  partners skipped (g>1000) 1
N10-V0067 · L0679 · B13 · V · לביצוע · מקור: out_P3_counter.txt
    צפוי: excess 1  family phi      value 2                records   760  partners skipped (g>1000) 0
N10-F0068 · L0681 · B13 · F · לביצוע · מקור: out_P3_control.txt
    צפוי: planted 40 of 300 records with A=7919: found support 40, A=7919  -> PASS=True
N10-V0069 · L0687 · B14 · V · מוחרג (out_P1_selection_plantA.txt) · מקור: out_P1_selection_plantA.txt
    צפוי: records planted_A.json; steps with ranks: 1746 (t = 2..1747)
N10-V0070 · L0688 · B14 · V · מוחרג (out_P1_selection_plantA.txt) · מקור: out_P1_selection_plantA.txt
    צפוי: hypotheses (best rule per family/value/window): 29,186 ; with positive net gain: 903
N10-V0071 · L0690 · B14 · V · לביצוע · מקור: out_P1_selection_real.txt
    צפוי: hypotheses (best rule per family/value/window): 29,186 ; with positive net gain: 0
N10-V0072 · L0692 · B14 · V · מוחרג (out_P2_projection_plantB.txt) · מקור: out_P2_projection_plantB.txt
    צפוי: records planted_B.json: 1749; transitions 1748; Hebrew years 5771..5787 (153 windows)
N10-V0073 · L0693 · B14 · V · מוחרג (out_P2_projection_plantB.txt) · מקור: out_P2_projection_plantB.txt
    צפוי: === (i) context effect: 33,660 hypotheses; positive net gain: 4
N10-V0074 · L0694 · B14 · V · מוחרג (out_P2_projection_plantB.txt) · מקור: out_P2_projection_plantB.txt
    צפוי: === (ii) key effect inside a context value: 224,272 hypotheses; positive net gain: 20
N10-V0075 · L0696 · B14 · V · לביצוע · מקור: out_P2_projection_real.txt
    צפוי: === (i) context effect: 33,660 hypotheses; positive net gain: 0
N10-V0076 · L0697 · B14 · V · לביצוע · מקור: out_P2_projection_real.txt
    צפוי: === (ii) key effect inside a context value: 224,272 hypotheses; positive net gain: 0
N10-V0077 · L0703 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: "value": "1",
N10-V0078 · L0705 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: 5780,
N10-V0079 · L0706 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: 5783
N10-V0080 · L0709 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: "L1(m, m_t-2)",
N10-V0081 · L0712 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: "fraction": 0.5,
N10-V0082 · L0713 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: "eligible": 28,
N10-V0083 · L0715 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: 1095,
N10-V0084 · L0716 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: 1096,
N10-V0085 · L0717 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: 1097,
N10-V0086 · L0718 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: 1098,
N10-V0087 · L0719 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: 1101,
N10-V0088 · L0720 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: 1219,
N10-V0089 · L0721 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: 1220,
N10-V0090 · L0722 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: 1221,
N10-V0091 · L0723 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: 1223,
N10-V0092 · L0724 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: 1224,
N10-V0093 · L0725 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: 1225,
N10-V0094 · L0726 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: 1226,
N10-V0095 · L0727 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: 1227,
N10-V0096 · L0728 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: 1228,
N10-V0097 · L0729 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: 1331,
N10-V0098 · L0730 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: 1332,
N10-V0099 · L0731 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: 1336,
N10-V0100 · L0732 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: 1338
N10-V0101 · L0739 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: 1099,
N10-V0102 · L0740 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: 1100,
N10-V0103 · L0742 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: 1102,
N10-V0104 · L0743 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: 1103,
N10-V0105 · L0744 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: 1104,
N10-V0106 · L0748 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: 1222,
N10-V0107 · L0755 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: 1229,
N10-V0108 · L0756 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: 1230,
N10-F0109 · L0759 · B15 · F · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: "family": "dmod4",
N10-V0110 · L0765 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: "target": "C_t+1",
N10-V0111 · L0768 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: "1": 5,
N10-V0112 · L0769 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: "2": 4,
N10-V0113 · L0770 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: "3": 4,
N10-V0114 · L0771 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: "4": 6,
N10-V0115 · L0772 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: "5": 1,
N10-V0116 · L0773 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: "6": 7,
N10-V0117 · L0774 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: "7": 4
N10-V0118 · L0777 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: "eligible": 107,
N10-V0119 · L0778 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: —
    צפוי: "applied": 56,
N10-V0120 · L0781 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: out_P1_selection_plantA.txt
    צפוי: out_P1_selection_plantA.txt:1:records planted_A.json; steps with ranks: 1746 (t = 2..1747)
N10-V0121 · L0782 · B15 · V · מוחרג (plant_A_revealed.json / plant_B_revealed.json) · מקור: out_P2_projection_plantB.txt
    צפוי: out_P2_projection_plantB.txt:1:records planted_B.json: 1749; transitions 1748; Hebrew years 5771..5787 (153 windows)
N10-V0122 · L2007 · B38 · V · לביצוע · מקור: A7_skew_product.py
    צפוי: : A7_skew_product.py ו-10_identity.py. הפלטים את T4 ואת P1–P3 -י T4 דורש כ-20 דקות לכל ערך של k. לשתי הקבוצות האלה נרשמה תוכנית מראש, לפני ההרצה (PREREG_T1-T5.md, PREREG_P.md), ולצד כל בדיקה הורצה בקרה עם כלל או מכונה שתולים מראש, כדי לוודא שהכלי מוצא מבנה כשהוא קיים.
```

## N11 · אלגברה מעל F_p ו-CRT — 4 משימות (0 מוחרגות)

**שיטה:** דירוג גאוס מדויק מעל F_p; פירוק CRT של z

```text
N11-V0001 · L0116 · B04 · V · לביצוע · מקור: —
    צפוי: W	0.984, p < 0.001 (השאריות מתפלגות נורמלית בקירוב עם זנבות עבים, Kurtosis = 4.12).	W = 0.984, p < 0.001 (השאריות מתפלגות נורמלית בקירוב עם זנבות עבים, Kurtosis = 4.12).	Mor:Titi:analy
N11-F0002 · L0483 · B09 · F · לביצוע · מקור: —
    צפוי: - ‏`N = |𝒟| = 16,273,488 = 2⁴·3·7²·11·17·37`, ו־`z` היא התאמה חד־חד־ערכית ועל בין `𝒟` ל־`ℤ_N`.
N11-F0003 · L0484 · B09 · F · לביצוע · מקור: —
    צפוי: - לפי משפט השאריות הסיני, ‏`ℤ_N ≅ ℤ₁₆ × ℤ₃ × ℤ₄₉ × ℤ₁₁ × ℤ₁₇ × ℤ₃₇`.
N11-F0004 · L0487 · B09 · F · לביצוע · מקור: —
    צפוי: **השיטה:** מעל `F_p` כל פונקציה היא פולינום (אינטרפולציית לגראנז׳). לכן "קיים פולינום P" שקול ל"אין סתירה", כלומר אין שני מעברים עם אותו קלט ופלט �
```

## N12 · מקדמים, מתאמים ורגרסיות — 49 משימות (0 מוחרגות)

**שיטה:** חישוב מחדש על האוכלוסייה המוצהרת (W328 / GMR11 / 4,558) בחשבון מדויק עד דיוק ההדפסה

```text
N12-F0001 · L0059 · B04 · F · לביצוע · מקור: —
    צפוי: Abc (עליונה)	[col=עמודה בהיררכיה] משוואת מעבר רגרסיבית: \text{Abc}_t+1 = 0.5027 \cdot \text{Abc}_t + 6.11	| Abc (עליונה) | \text{Abc}_{t+1} = 0.5027 \cdot \text{Abc}_t + 6.11 | 0.5027 | 25.27\% | 1.98 |	Mor:Titi:analy
N12-F0002 · L0060 · B04 · F · לביצוע · מקור: —
    צפוי: C3	Σ Cp[:-k,:-k]*Cp[k:,k:]/2 for KS = 1..10, 20, 50, 100, 200, 500.	- C3: Σ Cp[:-k,:-k]*Cp[k:,k:]/2 for KS = 1..10, 20, 50, 100, 200, 500.	Mor:claude/upbeat-archimedes-lhx59l:MOR_complete_export_all_scripts_and_outputs/complete_export/A_conversation_message_
N12-F0003 · L0061 · B04 · F · לביצוע · מקור: MOR_complete_export_all_scripts_and_outputs.zip
    צפוי: C3	Σ Cp[:-k,:-k]*Cp[k:,k:]/2 for KS = 1..10, 20, 50, 100, 200, 500.	- C3: Σ Cp[:-k,:-k]*Cp[k:,k:]/2 for KS = 1..10, 20, 50, 100, 200, 500.	Mor:Titi:MOR_complete_export_all_scripts_and_outputs.zip :: complete_export/A_conversation_message_by_message/user_mess
N12-V0004 · L0062 · B04 · V · לביצוע · מקור: —
    צפוי: C5	weak and strong records per block, plus max/min front curves at checkpoints every 25.	- C5: weak and strong records per block, plus max/min front curves at checkpoints every 25.	Mor:claude/upbeat-archimedes-lhx59l:MOR_complete_export_all_scripts_and_outputs
N12-V0005 · L0063 · B04 · V · לביצוע · מקור: MOR_complete_export_all_scripts_and_outputs.zip
    צפוי: C5	weak and strong records per block, plus max/min front curves at checkpoints every 25.	- C5: weak and strong records per block, plus max/min front curves at checkpoints every 25.	Mor:Titi:MOR_complete_export_all_scripts_and_outputs.zip :: complete_export/A_c
N12-F0006 · L0065 · B04 · F · לביצוע · מקור: —
    צפוי: Q (תחתונה)	[col=עמודה בהיררכיה] משוואת מעבר רגרסיבית: Q_t+1 = -0.0053 \cdot Q_t + 5.09	| Q (תחתונה) | Q_{t+1} = -0.0053 \cdot Q_t + 5.09 | -0.0053 | 0.00\% | 2.84 |	Mor:Titi:analysis_scripts/full_4558/pasted_gap_compl
N12-V0007 · L0066 · B04 · V · לביצוע · מקור: —
    צפוי: U1	solved.** Three intrinsic metrics plus d_eq, all verified.	- **U1 is solved.** Three intrinsic metrics plus d_eq, all verified.	Mor:claude/upbeat-archimedes-lhx59l:MOR_complete_export_all_scripts_and_outputs/complete_export/A_conversation_message_by_message
N12-V0008 · L0067 · B04 · V · לביצוע · מקור: MOR_complete_export_all_scripts_and_outputs.zip
    צפוי: U1	solved.** Three intrinsic metrics plus d_eq, all verified.	- **U1 is solved.** Three intrinsic metrics plus d_eq, all verified.	Mor:Titi:MOR_complete_export_all_scripts_and_outputs.zip :: complete_export/A_conversation_message_by_message/user_messages/0023.
N12-F0009 · L0068 · B04 · F · לביצוע · מקור: —
    צפוי: Z_Index	[col=קטגוריה] מדד דינמי במערכת: z Mean State | משמעות מתמטית / פיזיקלית במודל: מרכז המסה המרחבי שסביבו נעה המערכת	| Z_Index | z Mean State | 14,422,741.68 | מרכז המסה ה
N12-F0010 · L0069 · B04 · F · לביצוע · מקור: —
    צפוי: Z_Index	[col=קטגוריה] מדד דינמי במערכת: z Std Dev | משמעות מתמטית / פיזיקלית במודל: מידת הפריסה והפיזור המרחבי בסימפלקס	| Z_Index | z Std Dev | 16,299,843.12 | מידת הפריסה �
N12-F0011 · L0070 · B04 · F · לביצוע · מקור: —
    צפוי: Z_Index	[col=קטגוריה] מדד דינמי במערכת: z Lag-1 Autocorrelation | משמעות מתמטית / פיזיקלית במודל: רציפות אינרציאלית: זיכרון חזק וחיובי בין תצפיות עוקבות	| Z_Index | z L
N12-F0012 · L0071 · B04 · F · לביצוע · מקור: —
    צפוי: Z_Index	[col=קטגוריה] מדד דינמי במערכת: z Time Drift Correlation | משמעות מתמטית / פיזיקלית במודל: זחיחה היסטורית: מגמת ירידה מתונה לאורך ציר הזמן (1968–2026)	| Z_Index | z
N12-F0013 · L0098 · B04 · F · לביצוע · מקור: —
    צפוי: dZ_Delta	[col=קטגוריה] מדד דינמי במערכת: dz Mean Step (Velocity) | משמעות מתמטית / פיזיקלית במודל: מהירות ההתקדמות הממוצעת / Drift Rate	| dZ_Delta | dz Mean Step (Velocity) | -98.56 | מהיר�
N12-F0014 · L0100 · B04 · F · לביצוע · מקור: —
    צפוי: dZ_Delta	[col=קטגוריה] מדד דינמי במערכת: dz Mean Absolute Jump | משמעות מתמטית / פיזיקלית במודל: מרחק הדילוג הממוצע שנעשה במעבר בין מצבים	| dZ_Delta | dz Mean Absolute Jump | 9,888
N12-F0015 · L0101 · B04 · F · לביצוע · מקור: —
    צפוי: dZ_Delta	[col=קטגוריה] מדד דינמי במערכת: dz Relative Jump Distance (%) | משמעות מתמטית / פיזיקלית במודל: יחס הדילוג מתוך מרחב האפשרויות הכולל	| dZ_Delta | dz Relative Jump Distance (%
N12-F0016 · L0103 · B04 · F · לביצוע · מקור: —
    צפוי: d_L1x	Σ|x_k−y_k| = lattice covering distance, verified by BFS on all of Δ.	- d_L1x = Σ|x_k−y_k| = lattice covering distance, verified by BFS on all of Δ.	Mor:claude/upbeat-archimedes-lhx59l:MOR_complete_export_all_scripts_and_outputs/complete_export/A_
N12-F0017 · L0104 · B04 · F · לביצוע · מקור: MOR_complete_export_all_scripts_and_outputs.zip
    צפוי: d_L1x	Σ|x_k−y_k| = lattice covering distance, verified by BFS on all of Δ.	- d_L1x = Σ|x_k−y_k| = lattice covering distance, verified by BFS on all of Δ.	Mor:Titi:MOR_complete_export_all_scripts_and_outputs.zip :: complete_export/A_conversation_message
N12-F0018 · L0105 · B04 · F · לביצוע · מקור: analysis_scripts/full_4558/pasted_z_dz_dynamics_and_transition_rules.md
    צפוי: E	[col=עמודה] משוואת מעבר: E_t+1 = 0.0584 \cdot E_t + 15.36	| E | E_{t+1} = 0.0584 \cdot E_t + 15.36 | 0.0584 | 0.34% | 4.41 |	Mor:Titi:analysis_scripts/full_4558/pasted_z_dz_dynamics_and_transition_rules.md
N12-F0019 · L0106 · B04 · F · לביצוע · מקור: analysis_scripts/full_4558/pasted_gap_completion_final.md
    צפוי: E	[col=עמודה בהיררכיה] משוואת מעבר רגרסיבית: E_t+1 = 0.0584 \cdot E_t + 15.36	| E | E_{t+1} = 0.0584 \cdot E_t + 15.36 | 0.0584 | 0.34\% | 4.41 |	Mor:Titi:analysis_scripts/full_4558/pasted_gap_completion_final.md
N12-F0020 · L0107 · B04 · F · לביצוע · מקור: analysis_scripts/full_4558/pasted_z_dz_dynamics_and_transition_rules.md
    צפוי: Q	[col=עמודה] משוואת מעבר: Q_t+1 = -0.0053 \cdot Q_t + 5.09	| Q | Q_{t+1} = -0.0053 \cdot Q_t + 5.09 | -0.0053 | 0.00% | 2.84 |	Mor:Titi:analysis_scripts/full_4558/pasted_z_dz_dynamics_and_transition_rules.md
N12-F0021 · L0108 · B04 · F · לביצוע · מקור: analysis_scripts/full_4558/pasted_z_dz_dynamics_and_transition_rules.md
    צפוי: R	[col=עמודה] משוואת מעבר: R_t+1 = 0.1223 \cdot R_t + 18.91	| R | R_{t+1} = 0.1223 \cdot R_t + 18.91 | 0.1223 | 1.50% | 4.76 |	Mor:Titi:analysis_scripts/full_4558/pasted_z_dz_dynamics_and_transition_rules.md
N12-F0022 · L0109 · B04 · F · לביצוע · מקור: analysis_scripts/full_4558/pasted_gap_completion_final.md
    צפוי: R	[col=עמודה בהיררכיה] משוואת מעבר רגרסיבית: R_t+1 = 0.1223 \cdot R_t + 18.91	| R | R_{t+1} = 0.1223 \cdot R_t + 18.91 | 0.1223 | 1.50\% | 4.76 |	Mor:Titi:analysis_scripts/full_4558/pasted_gap_completion_final.md
N12-F0023 · L0110 · B04 · F · לביצוע · מקור: i3_space.py
    צפוי: R	results && (time ( (OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -I i3_space.py $R 2000 space.json > $R/space_output.txt) & python3 -I i3_selftest3.py $R 1400 3 > $R/selftest3_output.txt	`R=results && (time ( (OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 pyt
N12-F0024 · L0112 · B04 · F · לביצוע · מקור: analysis_scripts/full_4558/pasted_z_dz_dynamics_and_transition_rules.md
    צפוי: T	[col=עמודה] משוואת מעבר: T_t+1 = 0.2042 \cdot T_t + 22.84	| T | T_{t+1} = 0.2042 \cdot T_t + 22.84 | 0.2042 | 4.17% | 4.85 |	Mor:Titi:analysis_scripts/full_4558/pasted_z_dz_dynamics_and_transition_rules.md
N12-F0025 · L0113 · B04 · F · לביצוע · מקור: analysis_scripts/full_4558/pasted_gap_completion_final.md
    צפוי: T	[col=עמודה בהיררכיה] משוואת מעבר רגרסיבית: T_t+1 = 0.2042 \cdot T_t + 22.84	| T | T_{t+1} = 0.2042 \cdot T_t + 22.84 | 0.2042 | 4.17\% | 4.85 |	Mor:Titi:analysis_scripts/full_4558/pasted_gap_completion_final.md
N12-F0026 · L0114 · B04 · F · לביצוע · מקור: analysis_scripts/full_4558/pasted_z_dz_dynamics_and_transition_rules.md
    צפוי: W	[col=עמודה] משוואת מעבר: W_t+1 = 0.0276 \cdot W_t + 10.96	| W | W_{t+1} = 0.0276 \cdot W_t + 10.96 | 0.0276 | 0.08% | 3.78 |	Mor:Titi:analysis_scripts/full_4558/pasted_z_dz_dynamics_and_transition_rules.md
N12-F0027 · L0115 · B04 · F · לביצוע · מקור: analysis_scripts/full_4558/pasted_gap_completion_final.md
    צפוי: W	[col=עמודה בהיררכיה] משוואת מעבר רגרסיבית: W_t+1 = 0.0276 \cdot W_t + 10.96	| W | W_{t+1} = 0.0276 \cdot W_t + 10.96 | 0.0276 | 0.08\% | 3.78 |	Mor:Titi:analysis_scripts/full_4558/pasted_gap_completion_final.md
N12-F0028 · L0117 · B04 · F · לביצוע · מקור: MOR_complete_export_all_scripts_and_outputs/complete_export/A_conversation_message_by_message/user_messages/0023.txt
    צפוי: d_J	6−|x∩y| (Johnson).	- d_J = 6−|x∩y| (Johnson).	Mor:claude/upbeat-archimedes-lhx59l:MOR_complete_export_all_scripts_and_outputs/complete_export/A_conversation_message_by_message/user_messages/0023.txt
N12-F0029 · L0119 · B04 · F · לביצוע · מקור: MOR_complete_export_all_scripts_and_outputs.zip
    צפוי: d_J	6−|x∩y| (Johnson).	- d_J = 6−|x∩y| (Johnson).	Mor:Titi:MOR_complete_export_all_scripts_and_outputs.zip :: complete_export/A_conversation_message_by_message/user_messages/0023.txt
N12-F0030 · L0121 · B04 · F · לביצוע · מקור: analysis_scripts/full_4558/pasted_z_dz_dynamics_and_transition_rules.md
    צפוי: y	[col=עמודה] משוואת מעבר: y_t+1 = 0.3649 \cdot y_t + 21.86	| y | y_{t+1} = 0.3649 \cdot y_t + 21.86 | 0.3649 | 13.31% | 4.12 |	Mor:Titi:analysis_scripts/full_4558/pasted_z_dz_dynamics_and_transition_rules.md
N12-F0031 · L0122 · B04 · F · לביצוע · מקור: analysis_scripts/full_4558/pasted_gap_completion_final.md
    צפוי: y	[col=עמודה בהיררכיה] משוואת מעבר רגרסיבית: y_t+1 = 0.3649 \cdot y_t + 21.86	| y | y_{t+1} = 0.3649 \cdot y_t + 21.86 | 0.3649 | 13.31\% | 4.12 |	Mor:Titi:analysis_scripts/full_4558/pasted_gap_completion_final.md
N12-V0032 · L0124 · B04 · V · לביצוע · מקור: —
    צפוי: γ	קצב הדעיכה הנקבע על ידי מקדמי האינרציה של המערכת.	כאשר \gamma הוא קצב הדעיכה הנקבע על ידי מקדמי האינרציה של המערכת.	Mor:@287f7d5159:analysis_scripts/full_4558/pasted_form
N12-V0033 · L0125 · B04 · V · לביצוע · מקור: —
    צפוי: γ	קצב הדעיכה הנקבע על ידי מקדמי האינרציה של המערכת.	כאשר \gamma הוא קצב הדעיכה הנקבע על ידי מקדמי האינרציה של המערכת.	Mor:Titi:analysis_scripts/full_4558/pasted_formulas_7_
N12-V0034 · L1644 · B33 · V · לביצוע · מקור: —
    צפוי: −0.4728	מקדם המתאם corr(Δz_t, Δz_{t+1}), שנרשם גם כשיפוע עם חותך −1,180.64	W328 (ב-S11 הערך הוא −0.4842)
N12-V0035 · L1646 · B33 · V · לביצוע · מקור: —
    צפוי: −0.4960	חישוב חוזר; שיפוע OLS שווה כאן ל-r	הסדרה המאוחדת, 4,558 רשומות
N12-V0036 · L1659 · B33 · V · לביצוע · מקור: —
    צפוי: * החישוב החוזר אכן נתן שיפוע = r = −0.4960.
N12-V0037 · L1662 · B33 · V · לביצוע · מקור: —
    צפוי: ‎ל-z עצמו יש מתאם 0.5222 בפיגור 1
N12-F0038 · L1820 · B36 · F · לביצוע · מקור: —
    צפוי: | −0.4728 | r = corr(Δz_t, Δz_{t+1}) | W328 |
N12-V0039 · L1821 · B36 · V · לביצוע · מקור: —
    צפוי: | −0.484153 | אותו r | S11 |
N12-V0040 · L1822 · B36 · V · לביצוע · מקור: —
    צפוי: | −0.4960 | אותו r | הסדרה המאוחדת (4,558) |
N12-V0041 · L1823 · B36 · V · לביצוע · מקור: —
    צפוי: | −0.6978 | corr(z_t, Δz_t) | W328 |
N12-V0042 · L1910 · B37 · V · לביצוע · מקור: —
    צפוי: | −0.4842 | אותו מתאם | S11 |
N12-V0043 · L1911 · B37 · V · לביצוע · מקור: —
    צפוי: | −0.4960 | אותו מתאם | כל 4,558 הרשומות יחד |
N12-F0044 · L1937 · B37 · F · לביצוע · מקור: branch_docs/Mor/stoic-cannon-9xo0uh/mapping/tools/recompute_pooled_acf.py
    צפוי: −0.4960 (מתאם ושיפוע OLS על 4,558 רשומות); 0.5222 (מתאם של z עם z הבא)	branch_docs/Mor/stoic-cannon-9xo0uh/mapping/tools/recompute_pooled_acf.py	.../mapping/reads/jspreadsheet.xlsx.records.json	.../mapping/recompute/momentum.output.txt, זהה
N12-V0045 · L1959 · B37 · V · לביצוע · מקור: analysis_scripts/full_4558/final_overall_transition_rules.csv
    צפוי: analysis_scripts/full_4558/final_overall_transition_rules.csv, שבו −0.4728 מופיע כשיפוע עם חותך −1,180.64. לפי REGISTRY_LOG זה קובץ 32, מסוג "נתונים", שהועלה ב-2026-11-10. ב
N12-V0046 · L1990 · B37 · V · לביצוע · מקור: analysis_scripts/facts4q.py
    צפוי: −0.4728 ו-−0.6978, על W328	analysis_scripts/facts4q.py, על uploads/d20451ca-table7_sorted.csv	"corr(dz_i,dz_(i+1)) = -0.4728"
N12-F0047 · L1991 · B37 · F · לביצוע · מקור: —
    צפוי: "corr(z_i,dz_i) = -0.6978" ✓
N12-F0048 · L1992 · B37 · F · לביצוע · מקור: BA/tests/T13_transitions.py
    צפוי: −0.484153, על S11	BA/tests/T13_transitions.py	שורה 22: "Corr(dz_t, dz_t+1) = -0.484153282554" ✓
N12-F0049 · L1993 · B37 · F · לביצוע · מקור: /stoic-cannon-9xo0uh/mapping/tools/recompute_pooled_acf.py
    צפוי: −0.4960 ו-0.5222, על 4,558 הרשומות	…/stoic-cannon-9xo0uh/mapping/tools/recompute_pooled_acf.py	"Pearson r = -0.4960 ; OLS slope = -0.4960"
```

## N13 · כיסוי מאגר, Kiki, רשימות קבצים — 30 משימות (0 מוחרגות)

**שיטה:** מדד על המאגר ולא על הרשומות: נרשם, לא נגזר ממנו אימות על נתונים גולמיים

```text
N13-F0001 · L0266 · B06 · F · לביצוע · מקור: —
    צפוי: 4:====================================================================================================
N13-F0002 · L0268 · B06 · F · לביצוע · מקור: —
    צפוי: 6:====================================================================================================
N13-F0003 · L0269 · B06 · F · לביצוע · מקור: —
    צפוי: 30:====================================================================================================
N13-F0004 · L0271 · B06 · F · לביצוע · מקור: —
    צפוי: 32:====================================================================================================
N13-F0005 · L0272 · B06 · F · לביצוע · מקור: —
    צפוי: 53:====================================================================================================
N13-F0006 · L0274 · B06 · F · לביצוע · מקור: —
    צפוי: 55:====================================================================================================
N13-F0007 · L0275 · B06 · F · לביצוע · מקור: —
    צפוי: 97:====================================================================================================
N13-F0008 · L0277 · B06 · F · לביצוע · מקור: —
    צפוי: 99:====================================================================================================
N13-F0009 · L0278 · B06 · F · לביצוע · מקור: —
    צפוי: 132:====================================================================================================
N13-F0010 · L0280 · B06 · F · לביצוע · מקור: —
    צפוי: 134:====================================================================================================
N13-F0011 · L0282 · B06 · F · לביצוע · מקור: —
    צפוי: 160:====================================================================================================
N13-F0012 · L0284 · B06 · F · לביצוע · מקור: —
    צפוי: 162:====================================================================================================
N13-F0013 · L0285 · B06 · F · לביצוע · מקור: —
    צפוי: 179:====================================================================================================
N13-F0014 · L0287 · B06 · F · לביצוע · מקור: —
    צפוי: 181:====================================================================================================
N13-F0015 · L0288 · B06 · F · לביצוע · מקור: —
    צפוי: 238:====================================================================================================
N13-F0016 · L0290 · B06 · F · לביצוע · מקור: —
    צפוי: 240:====================================================================================================
N13-F0017 · L1137 · B21 · F · לביצוע · מקור: code/inventory.py
    צפוי: | `code/inventory.py` → `out/inventory.out`, `out/inventory_blobs.tsv`, `out/blobs_over_2MiB.tsv` | מלאי של כל blob בכל ההיסטוריה של שני המאגרים, לפי סיומת ולפי היקף |
N13-F0018 · L1138 · B21 · F · לביצוע · מקור: code/ast_scan.py
    צפוי: | `code/ast_scan.py` → `out/ast_summary.out`, `out/ast_scripts.tsv` | ‏AST של 1,353 ‏`.py`: נתוני קלט, API של פותר, משמעויות K |
N13-F0019 · L1139 · B21 · F · לביצוע · מקור: code/archives.py
    צפוי: | `code/archives.py` → `out/archives.out`, `out/archive_members.tsv` | פתיחת 832 ‏zip/gz בזיכרון, והשוואת כל רכיב ל-blobs במאגרים |
N13-F0020 · L1140 · B21 · F · לביצוע · מקור: code/dot_graphs.py
    צפוי: | `code/dot_graphs.py` → `out/dot_graphs.out`, `out/dot_graphs.tsv` | סיווג 32 קבצי `.dot` |
N13-F0021 · L1143 · B21 · F · לביצוע · מקור: code/currency.py
    צפוי: | `code/currency.py` → `out/currency.out`, `out/currency.tsv` | הישגיות ב-DAG לכל מקור מצוטט (מבחין א') |
N13-F0022 · L1144 · B21 · F · לביצוע · מקור: code/dag_blobs.py
    צפוי: | `code/dag_blobs.py` → `out/dag_blobs.out`, `out/dag_history_only_blobs.tsv` | של הסוכן הקודם (נשמר) |
N13-F0023 · L1215 · B21 · F · לביצוע · מקור: —
    צפוי: - ‏**regex "K=רדיוס הסיב"** נדלק על `segment`, ולכן אינו מבחין: 796 קבצים.
N13-F0024 · L1363 · B25 · F · לביצוע · מקור: —
    צפוי: 4:Classification by node ids/labels: DEF = definition/law ids (Def, M1, Z1, SH, AP1, Θ, r@, §...), FCA = concept lattice
N13-F0025 · L1686 · B34 · F · לביצוע · מקור: branch_docs/Mor/serene-meitner-ufbwlj/unified_units/01_POSITIVE_UNITS.md
    צפוי: U06.28956	[ממצה]	- `Mor:claude/modest-cray-17n6ig:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/01_POSITIVE_UNITS.md (+3 copies):265` — - **C ∈ x ⇔ ∃k: m_k = 0 ⇔ m ∈ S_dup ⇒ f = 1.** אם C ∉ x, אז f ≥ j+1. בנוסף, #{C∈x}/|D| = 6/37. [מוכח]+[ממצה] (משפט 3.8; ‏M-B0
N13-F0026 · L1687 · B34 · F · לביצוע · מקור: branch_docs/Mor/serene-meitner-ufbwlj/unified_units/04_REVIEWER_INTEGRATION_FULL.md
    צפוי: U06.31041	x_k	- `Mor:claude/modest-cray-17n6ig:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/04_REVIEWER_INTEGRATION_FULL.md (+3 copies):149` — 4. **קירות במרחב המאוחד:** m₇ ≤ 26, ‏m₀ + m₁ ≤ 23, ‏m₆ + m₇ ≤ 30. כש־C = x_k (294 רשומות), m_k = 0 ו־f = 1.
N13-F0027 · L1931 · B37 · F · לביצוע · מקור: —
    צפוי: * GEO = branch_docs/Mor99/Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/geo/geometric_study (הסקריפטים)
N13-F0028 · L1932 · B37 · F · לביצוע · מקור: —
    צפוי: * GEO_OUT = branch_docs/Mor/simplex-merge-identity-iilny6/geometric_study (הפלטים)
N13-F0029 · L1966 · B37 · F · לביצוע · מקור: —
    צפוי: * GEO = branch_docs/Mor99/Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/geo/geometric_study. כאן נמצאים הסקריפטים.
N13-F0030 · L1967 · B37 · F · לביצוע · מקור: —
    צפוי: * GEO_OUT = branch_docs/Mor/simplex-merge-identity-iilny6/geometric_study. כאן נמצאים הפלטים שלהם.
```

## N14 · הוראות ותיקוני הבעלים (אסימונים, הגדרות) — 8 משימות (0 מוחרגות)

**שיטה:** הוראה/הגדרה של הבעלים: מחייבת את ניסוח המשימות; נבדקת לעקביות מול שאר ההגדרות

```text
N14-F0001 · L0009 · B01 · F · לביצוע · מקור: —
    צפוי: סווג מהפלטים שהעתקתי והדבקתי והרכב מהם משימות לאימות על הנתונים הגולמיים , בצע החרגה לקבצים שיש להם חתימה וseed מפורש -
N14-F0002 · L0010 · B01 · F · לביצוע · מקור: —
    צפוי: צור מסמך של משימות ושל ההחרגות על בסיס הפלטים המפורשים שהעתקתי והדבקתי- ציין מפורשות מה הבנת שעלייך לבצע ורק אז תבצע
N14-V0003 · L1616 · B32 · V · לביצוע · מקור: —
    צפוי: * הקשר בין C לשרשרת (E3/M4) הוא התנאי j ≤ 3. בפועל זה מוחק שלוש משבע השכבות, D_4 עד D_6.
N14-F0004 · L1617 · B32 · F · לביצוע · מקור: —
    צפוי: * הקשר המודולרי (TOOL4) הוא z mod 7 = C − 1.
N14-V0005 · L1620 · B32 · V · לביצוע · מקור: —
    צפוי: * מסגרת החוקים L1–L4
N14-V0006 · L1640 · B33 · V · לביצוע · מקור: —
    צפוי: ‎נראה שמדובר בשכבות של אובייקט אחד: משמעות 2 היא רכיב בתוך משמעות 1, ומשמעות 3 היא סיווג של משמעות 1.
N14-V0007 · L1653 · B33 · V · לביצוע · מקור: —
    צפוי: * האופרטור "אפיני בכל תא", ויש 7 מטריצות.
N14-F0008 · L1654 · B33 · F · לביצוע · מקור: —
    צפוי: זו התמורה שנושאת את הרכיב הנוסף C אל תוך השרשרת העולה.
```

