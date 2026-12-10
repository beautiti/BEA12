import csv
SP="/tmp/claude-0/-home-user-Mor/a085b5df-6779-5380-b5f9-1c9f6570746c/scratchpad"
man=list(csv.DictReader(open(SP+"/inv/manifest_A3.tsv"),delimiter="\t"))
dates={l.split("\t")[0]:l.rstrip("\n").split("\t")[2] for l in open(SP+"/a3/dates.tsv")}
dates["64"]="2026-11-18"
def br(n):
    b=man[n-1]["all_branches"].split(";")
    mine=[x.replace("Mor:claude/","").replace("Mor:","") for x in b if any(k in x for k in ("branch2-scientific","upbeat-davinci","dazzling-edison")) or x=="Mor:simplx"]
    s=";".join(mine)
    if len(b)>len(mine): s+=f" (+{len(b)-len(mine)} ענפים נוספים)"
    return s
S="S11 K=7 abc∈QWERTY (𝒟)"
C=[]  # (n, line, dom, cat, filt, obj, val, tag, status, scope)
def a(*t): C.append(t)
# ---------------- DS ----------------
a(1,"49","DS","מדד","f(A) ⊆ A","f, A=𝒟","«f צריכה לקיים f(D) ⊆ D. זה אילוץ נוסף שאינו בהגדרה»","גרסה 3 (בתוקף); 'מה לא הרצתי: אף בדיקת זיהוי' (ש' 24)","קיים חלקית",S)
a(1,"184","DS","בדיקה","x_n∈A ⟹ f(x_n)∈A","f, 𝒟","I8: «(1) f(D) ⊆ D. (2) הגרף המלא על 16,273,488 מצבים: דרגות יציאה וכניסה ... (5) כל 1,749 התצפיות על מסלול אחד, בסדר ובמרחקים הנכונים»; כלל הכרעה: f מתקבלת רק אם כל חמשת הסעיפים מתקיימים","מתוכנן, לא הורץ","קיים חלקית",S)
a(106,"47","DS","בדיקה","x_n∈A ⟹ f(x_n)∈A","𝒟=Δ×[7]","«Delta x [7]: images inside 1748/1748 (true by construction: N, K are the maxima of the same rows)»","R2 invariance; מסומן טאוטולוגי במקור","קיים ומאומת",S)
a(103,"5","DS","בדיקה","x_n∈A ⟹ f(x_n)∈A","𝒟=Δ×[7]","«R2 images inside Delta x [7]: 1748/1748. K = max C is computed from the same rows, so this holds by construction.»","R2 (טאוטולוגי)","קיים ומאומת",S)
a(99,"13","DS","מדד","f^p(x)=x","{f^n(x_0)}, p=(x,C)","«pairs (t, L), 1 <= L <= 1748, with p_(t+L) = p_t: 0»; מסקנה (ש' 18): «מחזורים באורך קבוע: מופרך לכל אורך L ≤ 1748»",">> מופרך","קיים ומאומת",S)
a(104,"89","DS","חישוב","{f^n(x_0)}_{n≥0}","מסלול ב־𝒟","«S11, state (x,c): distinct states 1749 of 1749, states seen >1 time 0, states with >1 distinct successor 0»","פלט מחושב","קיים ומאומת",S)
a(100,"6","DS","בדיקה","x_{n+1}=f(x_n)","f על Δ×[7]","«E3 determinism of f on Delta x [7]: distinct inputs 1748 of 1748; repeated inputs 0 -> no test case»; ש' 7: «maps Delta x [7] -> Delta x [7] consistent with the data = |D|^(|D| - 1748); log2 = 3.898061e+08 bits»","E3: unfalsifiable on these data (ש' 26)","קיים ומאומת",S)
a(108,"8","DS","חישוב","{f^n(x_0)}_{n≥0}","מצבים (x,C), (x,C,w)","«[N8] distinct states (x,C,w): 1749; distinct x: 1749; distinct (x,C): 1749»","[N8] מחושב","קיים ומאומת","S11 𝒟 (ובתוספת w)")
a(39,"5","DS","מדד","f^p(x)=x","f: P→P, P=(36·Δ_7×[7] תמונת 𝒟)×(ℤ/7×[1,39])","«any deterministic f: P -> P has every orbit eventually periodic with transient + period <= |P| = 4442662224 ; the observed segment forces transient + period >= 1748»","פלט מחושב","קיים ומאומת","S11 𝒟×h (Q=36·Δ_7 עם סימון C)")
a(38,"1","DS","חישוב","{f^n(x_0)}_{n≥0}","גרף המעברים x_t→x_{t+1}","«P1. vertices (distinct joint states): 1748 of 1748 ; edges (distinct transitions): 1747»; ש' 4: «a path. Its homology is H0 = Z, H1 = 0 (b0 = 1, b1 = 0 )»; ש' 5: «the path is a consequence of \"no state repeats\"»","פלט מחושב","קיים ומאומת","S11 𝒟×h (שוויון מצבים אינו תלוי קידוד)")
a(5,"7","DS","מדד","f^p(x)=x","f ∈ AGL(1,37) על איברי x × (S7|AGL(1,7)) על c","«[E] element orders ... AGL(1,37) [1, 2, 3, 4, 6, 9, 12, 18, 36, 37]»; «largest orbit ... of (AGL(1,37) on elements) x (same on c): 444 states»; ש' 8: «distinct states observed in S11: 1749»","פלט מחושב","קיים ומאומת",S)
a(17,"159","DS","מדד","f^p(x)=x","AGL(1,37) על x, ואותו על c","«\"AGL(1,37) on the elements of x, same on c\": 444»; «distinct_states_S11»: 1749 (ש' 162)","Q5 (מקור: facts_symmetry_operators_output.txt)","קיים ומאומת",S)
a(1,"77","DS","מדד","π∘f = g∘π","π היטל, g פקטור","«היטל של מערכת דטרמיניסטית אינו בהכרח דטרמיניסטי. לכן כישלון על היטל לא מפריך את f, והצלחה מראה רק שקיים פקטור»","ק־7 (קריטריון)","קיים חלקית",S)
a(7,"53","DS","בדיקה","סגירת דיאגרמת צמידות/גורם","μ_x∘μ_K'' מול μ_K''∘μ_x","ש' 52: μ_K'(a)=a mod 7+1 «still commutes with mu_x on all of D: True»; ש' 53: «coupled mutant muK''(x,a)=a if Q even else 8-a: points of D where the two compositions differ = 6930288 of 16273488»","פלט מחושב [7]","קיים ומאומת",S)
a(8,"146","DS","בדיקה","סגירת דיאגרמת צמידות/גורם","μ_K'' מצמד","«מוטנט שמצמד את הרכיבים: μ_K''(x,a) = a אם Q זוגי, ו־8−a אחרת. הוא נכשל ב־6,930,288 מתוך 16,273,488 הנקודות של D [7]»","superseded ('בטל (2026-11-18)', ש' 1)","קיים ומאומת",S)
a(1,"182","DS","מדד","f^p(x)=x","f_h, f^h","I6: «בדיקת f_a∘f_b = f_(a+b) על התצפיות. f עצמה (h = 1) נגזרת רק מכאן»; «f נקבעת רק אם ההרכבה עקבית»","מתוכנן, לא הורץ","קיים חלקית",S)
a(1,"59","DS","חישוב","x_{n+1}=f(x_n)","זוגות (d,d+h) כתצפיות f^h","«זוגות תצפיות (d, d+h): 1,528,626, עם 5,706 ערכים שונים של h | בצעד יומי, כל זוג הוא תצפית של f^h»; ש' 60: «זוגות בפער של יום אחד: 0 | f עצמה אף פעם לא נצפית ישירות»","עובדה מחושבת (facts_identifiability)","קיים ומאומת",S)
a(1,"178","DS","בדיקה","x_{n+1}=f(x_n)","k* מימד השהיה","I2: «לכל היטל π ולכל k: האם וקטור ההשהיה קובע את π(next) באופן חד־ערכי ... k* הוא ה־k הקטן ביותר בלי סתירות»; «חוק: אפס סתירות»","מתוכנן, לא הורץ","קיים חלקית",S)
for filt,obj in [("Lip(f)=sup d(f(x),f(y))/d(x,y)","Lip"),("Lip(f) ≤ 1 (אי־התרחבות)","Lip"),("Lyapunov V(x_n)","V"),("x_{n+1} ∈ F(x_n)","F רב־ערכית"),("f(x*)=x*","x*"),("f^{-1}(A) ⊆ A","A")]:
    a(None,"-","DS","מדד" if "Lip(f)=" in filt or "x*" in filt or "f^{-1}" in filt else ("חישוב" if "V(" in filt or "F(" in filt else "בדיקה"),filt,obj,"לא נמצא בקבצי A3 על 𝒟 (נקודת שבת/ליאפונוב/ליפשיץ מופיעים רק באובייקטים אחרים: W328, 4,558 מאוחד)","-","חסר אחרי חיפוש",S)
# ---------------- PG ----------------
a(53,"14","PG","מדד","|tP∩ℤ^d|","Q=36·Δ_7","«every image gap vector g satisfies g >= 0 and sum g = 36 (a lattice point of 36*Delta_7): True»; ש' 15: «|36*Delta_7| = 32224114 ; the image has 16273488 points (position m included); 36*Delta_7 x [7] has 225568798»","P5 פלט מחושב","קיים ומאומת",S)
a(53,"13","PG","חישוב","מניית נקודות ℤ^d","𝒟 → 36·Δ_7×[7]","«P5. (x, C) -> (7-subset z of [43], position m): images 16273488 ; distinct images 16273488 ; injective on Delta x [7]: True»","P5","קיים ומאומת",S)
a(38,"13","PG","בדיקה","שלמות P∩ℤ^d","𝒟 → 36·Δ_7 בלי סימון","«P4. (x, C) -> 7-subset of [43] WITHOUT the mark: pairs 16273488 ; distinct images 10898616 ; images hit by more than one pair: 4103247»; ש' 14: «(s, C) is one point of 36*Delta_7 together with a mark, i.e. a point of 36*Delta_7 x [7]»","P4","קיים ומאומת",S)
a(51,"33","PG","מדד","|tP∩ℤ^d|","Q=36·Δ_7","«נקודת שריג של 36·Δ₇ (סימפלקס בממד 7), יחד עם המיקום של C. זו הכתיבה sort(x ⊎ {C}) כמולטי־קבוצה. | ההעתקה חד־חד־ערכית על כל 16,273,488 הנקודות של Δ × [7] (P5)»","מסמך מבוסס פלט (c_structure.txt)","קיים ומאומת",S)
a(39,"1","PG","מדד","|tP∩ℤ^d|","36·Δ_7×[7], P","«(s, C)-part: points of 36*Delta_7 x [7] that are images of Delta x [7]: 16273488»; ש' 2–3: «h-part: Z/7 x [1, 39 ] : 273 points»; «|P| = 16273488 x 273 = 4442662224»","פלט מחושב","קיים ומאומת","S11 𝒟×h")
a(7,"21","PG","מדד","|tP∩ℤ^d|","|𝒟|","«|D|=16273488» (מתוך שורה [2]; רכיב |Delta| הוא של Δ (x בלבד) והועבר ל־other_objects)","פלט מחושב (מנייה מלאה)","קיים ומאומת",S)
a(7,"25","PG","חישוב","מניית נקודות ℤ^d","{(x,C)∈𝒟 : ¬E_i}","N_viol(D): «E2: 16506 | 0.10143%», «E3: 10202», «E4: 21021», «E5: 1470», «E6: 7168», «E7: 31164 | 0.19150%» (ש' 25–40); מספר הפרות ב־S11: 2,0,1,0,1,3","פלט מחושב [3]","קיים ומאומת",S)
a(3,"31","PG","בדיקה","שלמות P∩ℤ^d","מיקום C ב־sort(x⊎{C})","«D7: pos(c) <= c for all 16,273,488 points of D (enumerated)»; ש' 32: «D6: c equals at most one element of A for all 16,273,488 points of D»","ledger: V-SPACE, פסיקה INFRA/I0","קיים ומאומת",S)
a(65,"120","PG","חישוב","מניית נקודות ℤ^d","{(x,c)∈𝒟 : c > x_6}","«logical break of c<=Y: the implication fails at exactly one point of D: ((1,2,3,4,5,6),7)» (מ־math_axioms.txt ש' 85)","PASS (הועתק בלי בדיקה, ש' 3)","קיים חלקית",S)
a(58,"225","PG","מדד","|tP∩ℤ^d|","|𝒟|","L1.1: «/D/ = 7 C(37,6) = 16,273,488», theorem, READY (רכיב /Delta/ הוא של Δ (x בלבד) והועבר ל־other_objects)","superseded (SPEC_v2 'בטל')","קיים חלקית",S)
for filt in ["f(P)=(f_0,…,f_{d-1}) ; χ=Σ(-1)^k f_k","אי־יתירות ב־H-representation","L_P(t) ; h*-vector","טריאנגולציה / normal cone / recession cone","התאמת ספירת סריג לפולינום ארהרט"]:
    a(None,"-","PG","מדד" if ("f(P)" in filt or "H-rep" in filt or "L_P" in filt) else ("חישוב" if "טריאנג" in filt else "בדיקה"),filt,"Q=36·Δ_7","לא נמצא עבור 36·Δ_7 (קיים רק C(43,7) = 32,224,114 כספירה בודדת; ארהרט/H־rep מופיעים רק לאובייקט 31·Δ_6)","-","חסר אחרי חיפוש",S)
# ---------------- CO ----------------
a(107,"103","CO","בדיקה","חסמים קומבינטוריים ושובך היונים","חלונות דרגה מלאה","«חריגה במעבר u נמצאת לכל היותר ב־S חלונות ... לכן, אם e·S < W, ‏W מספר החלונות, יש לפחות חלון אחד נקי, והוא משחזר את החוק במדויק»; טבלה: אפיני W=1,740 S=10 → 173 חריגות; מעלה 2 W=1,704 S=63 → 27; מעלה 3 W=1,584 S=211 → 7","טיוטה לאישורך (גרסה 3)","קיים ומאומת","S11 𝒟×ℤ/7 (8 קואורדינטות חופשיות)")
a(108,"35","CO","בדיקה","חסמים קומבינטוריים ושובך היונים","m, W, S","«[N17] affine (H2/H4): parameters m=9; windows W=1740; longest span S=10; guaranteed recovery of a law with at most 173 exceptions»; ש' 36–37: m=45 → 27, m=165 → 7","[N17] מחושב","קיים ומאומת","S11 𝒟×ℤ/7")
a(108,"10","CO","בדיקה","חסמים קומבינטוריים ושובך היונים","C(8+d,d) מול 1,748","«d=5: 1287 unknowns -> more equations than unknowns (falsifiable)»; «d=6: 3003 unknowns -> unknowns >= equations (any data fit; not falsifiable)»; «d=7: 6435»","[N10]","קיים ומאומת","S11 𝒟×ℤ/7")
a(10,"43","CO","בדיקה","חסמים קומבינטוריים ושובך היונים","מקדמים מול מעברים","«בכל 7 משתני המצב יחד, מעלה 7 דורשת 3,432 מקדמים לכל קואורדינטה, יותר מ־1,748 המעברים, ולכן כל סדרה מתאימה (ש2). במשתנה אחד, מעלה 7 דורשת 8 מקדמים בלבד. בשני משתנים היא דורשת 36, ובשלושה 120»","תוכנית (לא הורץ)","קיים חלקית","S11 משתני 𝒟: Q..y, C")
a(28,"4","CO","חישוב","דטרמיננטות תת־מטריצות של מערכת האי־שוויונות","מטריצת מונומים [M|y] בקלטים x1..x6,C,w","d=2: «m=45; rank mod P1=45, P2=45; augmented ranks (x1..x6,C,w) = [46, ...]; exact law: ['NO', ...]» לכל 7 ההזזות; d=3 (ש' 11–17): «m=165 ... augmented ranks = [166, ...]; exact law: NO»","פלט מחושב (Lemma 1–2)","קיים ומאומת","S11 𝒟 (קואורדינטות x,C ישירות) + w")
a(98,"6","CO","בדיקה","חסמים קומבינטוריים ושובך היונים","α, τ לשימור סדר של f","ש' 1–2: «comparable ordered pairs of sources: 118074»; «width(P) = largest antichain ... (exact, Dilworth/Hopcroft-Karp): 517»; ש' 6: «isotone: violating pairs 109617 of 118074; largest set on which f is isotone: alpha in [517, 584] (tau = n - alpha in [1164, 1231])»; ש' 13: antitone «108894 ... alpha in [517, 589]»","DECISION: REFUTED","קיים ומאומת","S11 𝒟 (סדר Gale×שרשרת C) בסיבי w")
a(104,"94","CO","חישוב","s_t→s_{t+1} בקבוצה חוקית","מרחב הפולינומים על 𝒟","«S11: every map F_37^7 -> F_37 is a polynomial of degree <37 per variable; dimension 37^7 = 94,931,877,133. restricted to D: dimension |D| = 16,273,488. data equations per output coordinate: 1748. free parameters left: 16,271,740»","פלט מחושב","קיים ומאומת",S)
a(1,"183","CO","מדד","ערך מטרה / פוטנציאל / monovariant","φ תבנית ליניארית","I7: «מרחב האפס של φ(s(d)) − φ(s(d′)) = c·(d − d′), עבור תבניות ליניאריות בכל שיכון»; «שמורה = פתרון לא טריוויאלי אחרי ההחרגה»","מתוכנן, לא הורץ","קיים חלקית",S)
a(17,"114","CO","מדד","ערך מטרה / פוטנציאל / monovariant","φ: 𝒟→ℤ_m, φ0+κ·day","«candidates»: 1002; «exact_conservation_laws_found»: []; קרוב ביותר: «c mod 2», 749 חריגות (ש' 118–120)","Q4 פלט","קיים ומאומת","S11 𝒟 (חלק מהמועמדים בקואורדינטות s)")
a(8,"330","CO","בדיקה","חסמים קומבינטוריים ושובך היונים","קוד חסר־רישות L","«#{s ∈ Dⁿ : L(s) ≤ L₀ − k} ≤ |D|ⁿ · 2⁻ᵏ»; «כש־R קודים נבחנים, החסם הוא R·2⁻ᵏ»","superseded ('בטל', ש' 1)","קיים חלקית",S)
a(57,"102","CO","בדיקה","חסמים קומבינטוריים ושובך היונים","קוד חסר־רישות L","«‏#{s ∈ Dⁿ : L(s) ≤ L₀ − k} ≤ |D|ⁿ · 2⁻ᵏ»; «זו עובדה של ספירה»","superseded ('בטל', ש' 1)","קיים חלקית",S)
for cat,filt in [("מדד","integrality gap (LP relaxation מול IP)"),("מדד","TUM ; TDI"),("מדד","slack/tightness a_i^⊤x=b_i"),("בדיקה","אינדוקציית אינווריאנט לולאה (בסיס, צעד t→t+1, סיום)"),("בדיקה","שלמות קודקודים / פתרונות שלמים")]:
    a(None,"-","CO",cat,filt,"-","לא נמצא בקבצי A3 על 𝒟/Q (ספירות הדוקות קיימות רק לחלון W328 ולפוליטופ x בלבד)","-","חסר אחרי חיפוש",S)
with open(SP+"/out/A3_claims.tsv","w") as f:
    w=csv.writer(f,delimiter="\t",lineterminator="\n")
    w.writerow(["id","domain","category","filter","object","value_or_formula","source_tag","file_path","line","branches","repo","commit_date","status","scope"])
    cnt={}
    for i,(n,line,d,cat,filt,obj,val,tag,st,sc) in enumerate(C,1):
        cnt[n]=cnt.get(n,0)+1
        if n: fp=man[n-1]["path"]; b=br(n); dt=dates[str(n)]
        else: fp=b=dt="-"
        w.writerow([f"A3-{i:03d}",d,cat,filt,obj,val,tag,fp,line,b,"Mor",dt,st,sc])
import json; json.dump({str(k):v for k,v in cnt.items() if k},open(SP+"/a3/cnt.json","w"))
from collections import Counter
print(len(C), Counter((x[2],x[8]) for x in C))
