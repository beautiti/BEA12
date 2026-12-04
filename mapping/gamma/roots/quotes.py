import json,sys
R="/tmp/claude-0/s/773924516103/scratchpad/wt3/"
L="robot/06_LAWS_DEFINITIONS_S.md"; S="branch_docs/Mor99/titi2/__dup_b59a0595/angel33/formal_map/SYSTEM_MAP_FORMAL.md"
Q=[ # id, file, line, quote
("C003","branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/system_model/coverage_ledger.tsv",46,"זיכרון/מצב מתאפס בתחילת כל בלוק רציף"),
("C003b","branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/system_model/MY_SYSTEM_FOUNDATION_PRINCIPLES_MECHANISMS.md",98,"זיכרון ומצב מתאפסים בכל פער"),
("A1a",L,618,"A1a: איפוס זיכרון"),
("noq0",L,625,"האיפוס לא מחזיר את המצב לנקודת מוצא קבועה"),
("rev1","branch_docs/Mor99/titi2/user_reviewer_reports/03_RESET_REVIEW.md",10,"הזמן אינו מאפס את המצב (x, C)"),
("rev2","branch_docs/Mor99/titi2/user_reviewer_reports/03_RESET_REVIEW.md",137,"הזמן אינו מאפס את המצב לנקודת מוצא קבועה q_0"),
("revnone","branch_docs/Mor99/titi2/user_reviewer_reports/03_RESET_REVIEW.md",104,"נשללה תלות סטטיסטית שיורית"),
("revG","branch_docs/Mor99/titi2/user_reviewer_reports/03_RESET_REVIEW.md",13,"אין מחיקת זיכרון ב-Y וב-G"),
("N17","branch_docs/Mor99/Titi/angel/Tomi2/TOMI2_REPORT2_POSITIVE_ADDITIONS.md",42,"C_{n+1} = 3, 1, 6, 6"),
("A1full",L,899,"או שהאיפוס מתעלם מ-ρ_beg ∈ H_n"),
("s12",S,414,"אותן 15 הפסקות שהופיעו בפלט"),
("s12b",S,391,"ל-16 בלוקים"),
("s121",S,424,"הנתון \"16 בלוקים ב-S11\" לא מופיע בקבצים האלה"),
("E6",L,1005,"| E6 |"),
("sys15","branch_docs/Mor99/titi2/angel33/claude_parallel/CLAUDE_PARALLEL_REPORT.md",48,"בתוך המקטעים נמצאו 15 הפסקות"),
("G31","branch_docs/Mor99/Titi/angel/Tomi1/TOMI1_GAPS_DECISIONS_CONTRADICTIONS.md",43,"\"5\" הוא מספר המעברים עם h > 7"),
("blk",L,630,"בכל המערכת | **16** | 15 הפסקות"),
("f106",L,712,"(rank(x) mod K_r) + 1 <= x_4"),
("f106b",L,700,"נוסח הבעלים"),
("f106c",L,711,"A(H_n, t_{n+1}) = { x in D_{r(t_{n+1})}"),
("M4tab",L,430,"| S9 |"),
("M4tab1",L,420,"| M4 |"),
("P9",L,1043,"ההכרעה בידיים שלך"),
("V120","robot/verify_out.txt",112,"PASS"),
("K7","branch_docs/Mor/github-documentation-system-pm8w4q/domain_documentation_K7/interim_report/04_other_objects.md",1074,"Δrank mod 7 = ΔAbc mod 7 – שקרי"),
("cat4",L,926,"4. ניתוק C מ-x"),
("cat1",L,923,"1. עיוורון לציר הזמן"),
("cat3",L,925,"3. מרקוביות / רציפות ללא איפוס"),
("drat06",L,765,"k ≤ 13 הופרך עם תעודות DRAT"),
("dratT2","branch_docs/Mor99/Titi/angel/Tomi2/TOMI2_RUN_RECORD.md",29,"לא הופקו תעודות DRAT"),
("jan",L,621,"[פתוח] 1 בינואר:"),
("revert","robot/06_LOG.md",35,"בוצע בלי אימות ובלי אישורך"),
("E14",L,1013,"| E14 |"),
("V052","robot/verify.py",190,"inside regime"),
("V053","robot/verify.py",191,"time blocks by breaks only (whole system) = breaks+1"),
("D1dec","robot/04_DECISIONS.md",11,"1 בינואר מאפס רק את ord של id"),
("corr05","robot/05_CORRECTIONS.md",31,"1 בינואר"),
("own151",L,1056,"P1 (שיוך איפוס 1 בינואר"),
("ap1inf","robot/00_INFRASTRUCTURE.md",41,"AP1: מעבר משטר (10), 1 בינואר (31), שבוע"),
("par48","branch_docs/Mor99/titi2/angel33/claude_parallel/CLAUDE_PARALLEL_REPORT.md",48,"בתוך המקטעים"),
]
bad=0; out={}
for i,f,ln,q in Q:
    lines=open(R+f,encoding="utf-8").read().split("\n")
    hits=[k+1 for k,l in enumerate(lines) if q in l]
    ok = (ln in hits) if ln else bool(hits)
    if not ok: bad+=1; print("MISS",i,ln,hits[:5])
    out[i]=dict(file=f,line=ln or (hits[0] if hits else None),quote=q)
json.dump(out,open("quotes.json","w"),ensure_ascii=False,indent=1); print("quotes",len(Q),"fail",bad)
