import csv,json,re
SP="/tmp/claude-0/-home-user-Mor/a085b5df-6779-5380-b5f9-1c9f6570746c/scratchpad"
rows=list(csv.DictReader(open(SP+"/inv/manifest_A6.tsv"),delimiter="\t"))
ncl={int(k):v for k,v in json.load(open(SP+"/a6/ncl.json")).items()}
R="נקרא-עומק ותרם טענות"; N="נקרא-עומק ללא טענה במסננים"; X="התאמה רעשית שנבדקה ונדחתה"; O="אובייקט אחר"
ov={
 15:(N,"מתעד פסילת time_layer_S11 (כלים מחוץ למפרט, הכרעה על Σ_N)"),
 16:(N,"קוד בדיקות לכלי שנפסל (rejected)"),
 17:(N,"קוד גרסה שנפסלה (rejected)"),
 18:(N,"פלט גרסה שנפסלה (rejected); ρ≤1 בשורה 143 זהה לגרסאות v2–v5"),
 19:(N,"טבלת מצבים של גרסה שנפסלה"),
 20:(N,"תצורת גרסה שנפסלה"),
 6:(N,"דוח מסכם של הענף: מעמד superseded/rejected של הקבצים; ללא ערך במסננים"),
 5:(X,"דוח שחזור סביבה, ללא תוכן מתמטי"),
 4:(X,"הוראות שחזור, ללא תוכן מתמטי"),
 8:(N,"פלט בדיקת טענות (MATCH) של גרסאות קודמות; כפילות לטענות שנרשמו"),
 7:(N,"קוד בדיקת טענות"),
 9:(X,"קוד השוואת שחזור"),
 12:(N,"קוד; הערכים נרשמו מהפלט independent_check_output"),
 13:(N,"פלט: 79 קודקודים/128 פאות/930 קרניים/465 צלעות — כפילות של [A3][C1][C5] שנרשמו מ-2_verify_certificate"),
 21:(X,"לוג מכולה"),22:(N,"דוח time_layer_v2 מכולה, זהה בתוכן ל-time_layer_v2/report.txt"),
 23:(X,"README סקריפטים"),24:(N,"קלט cdd (V-rep) — נתונים"),25:(N,"פלט cdd — נתונים; כפילות ל-128 פאות"),
 26:(N,"עותק דוח v2"),27:(X,"פלט קצר של אימות זהות"),28:(X,"סקריפט הרצה"),29:(X,"סקריפט הרצה"),30:(X,"סקריפט הרצה"),
 31:(N,"בדיקות אנלוגים מוקטנים"),32:(N,"תצורת v2"),34:(N,"טבלת מצבים v2"),35:(N,"קוד v2"),36:(N,"תצורת v3"),
 37:(N,"דוח v3 (superseded): DECISION 'case B/C indicated' (שורה 336) — נרשם בשרשרת ההכרעות"),
 38:(N,"קוד v3"),39:(N,"תצורת v4"),40:(N,"טבלת מעברי פאות v4"),41:(N,"דוח v4 (superseded): DECISION 'CASE B/C' (שורה 540) — נרשם בשרשרת ההכרעות"),
 42:(N,"טבלת מצבים v4"),43:(N,"קוד v4"),46:(N,"קוד v5"),47:(N,"קוד; הערכים נרשמו מהפלט verify_36D7_output"),
 49:(N,"קוד מאמת; הערכים נרשמו מהפלט"),50:(N,"פלט מאמת התעודה 6138ff19… — זהה בתוכן ל-2_verify_certificate (נרשם שם)"),
 51:(X,"ארכיון zip — מכולה; תוכנו נבדק דרך MANIFEST.md"),52:(N,"מצאי חבילת שחזור"),53:(X,"תצורת CI"),
 137:(N,"גרסה קודמת של MASTER_SYNTHESIS.md (ללא §4.4) — נרשם בגרסאות שהוחלפו"),136:(N,"גרסה קודמת (20KB) של master_synthesis/LOG.md"),236:(N,"פלט מאמת אצל בעלת המחקר, זהה בתוכן ל-2_verify_certificate (תעודה 6138ff19…; T10)"),
 1:(X,"Dockerfile — סביבה"),3:(X,"Makefile — סביבה"),10:(N,"קוד; הערכים נרשמו מהפלט hull_convS_output"),14:(X,"קוד אריזה"),
 55:(N,"עותק ייצוא HTML של batch9 REPORT.md"),56:(N,"עותק ייצוא PDF של batch9 REPORT.md"),
 58:(N,"יומן השוואה v6; הממצאים כפולים ל-COMPARISON.md"),59:(N,"קוד המחקר האחר v6 (גרסה קודמת b6452225)"),
 61:(N,"תצורת section_4_v6 (sha c844ff99…), גרסה קודמת"),
 60:(N,"פלט המחקר האחר v6, גרסה קודמת: NOT CASE A על 117 אילוצים (שורות 1549, 1671) — superseded ע\"י a6d17199; נרשם בסתירות"),
 62:(O,"טבלת 328 שורות (table7, QWERTYABC) — אוכלוסייה ≠ S11"),
 63:(O,"מערכת 𝒟 על 328 נקודות (QWERTYABC) ומקטעי S1–S11 עם K משתנה"),
 70:(X,"מניפסט G5 — תיעוד נגזר"),72:(X,"מניפסט G6 — תיעוד נגזר"),
 74:(X,"סקריפט תיעוד נגזר"),75:(X,"סקריפט תיעוד נגזר"),76:(X,"סקריפט תיעוד נגזר"),77:(X,"סקריפט תיעוד נגזר"),
 78:(X,"כיסוי שלב 0 — תיעוד נגזר"),79:(X,"טבלת כפילויות — תיעוד נגזר"),80:(X,"מצאי קבצים — תיעוד נגזר"),
 81:(N,"ספר הרצות (RUNS_LEDGER) — עקיבות בלבד"),144:(X,"ארכיון zip — מכולה; חבריו נבדקו כשורות נפרדות"),
 145:(X,"קוד בניית ספר הרצות"),180:(N,"עותק ייצוא focused — כפילות"),181:(X,"ספר הרצות focused"),182:(X,"קוד בניית ייצוא"),
 187:(N,"תצורה superseded (counting bounds) של v6"),189:(N,"קוד כיול; תוצאת shift_results.json חסרה ב-manifest"),
 190:(N,"עותק פלט 2_verify (ללא N1/N2) — כפילות"),191:(N,"עותק 3_space_identity — כפילות"),192:(N,"קוד v6 patched"),
 193:(N,"עותק 6_layer_checks — כפילות"),194:(N,"תצורת geometric_study"),
 213:(X,"מצאי ארכיון (json) — כלי מיפוי"),214:(X,"מצאי ארכיון (json) — כלי מיפוי"),215:(X,"מצאי קבצים — כלי מיפוי"),
 216:(X,"מצב מיפוי (state.json) — מרשם משני, כפילות ל-FINDINGS/CHECKLIST"),
 211:(N,"יומן מיפוי — מרשם משני"),212:(X,"אוצר מילים של מרשם המיפוי"),
 234:(N,"קטע פלט hull_convS — כפילות"),235:(N,"קטע קוד"),237:(N,"עותק ייצוא HTML של system_report/REPORT.md"),238:(N,"עותק ייצוא PDF של system_report/REPORT.md"),
 232:(N,"עותק ייצוא HTML של MASTER_SYNTHESIS.md"),233:(N,"עותק ייצוא PDF של MASTER_SYNTHESIS.md"),
 230:(N,"יומן master_synthesis (גרסה מורחבת 38KB מול 20KB בתוך ה-zip); החלטות ותיקונים — ללא ערך חדש במסננים"),
 239:(N,"קוד time layer v5 (archive)"),240:(N,"פלט time layer v5 (archive, superseded)"),241:(N,"תעודה convS (6138ff19…) — נתונים; תוכנה זהה לתעודה 955447d6… (T10)"),
 242:(N,"צ'ק-ליסט batch9; פריטים מצביעים על הדוחות שנרשמו"),243:(N,"תעודת P₁₂₈ (955447d6…) — נתונים; נבדקה דרך 2_verify"),
 244:(N,"קוד תעודה"),245:(N,"קוד מאמת"),247:(N,"קוד 3_space_identity"),249:(N,"קוד v6 (חדש)"),251:(N,"קוד בדיקות דינמיקה"),
 253:(N,"קוד בדיקות שכבות"),255:(N,"קוד בדיקות מדיניות (פלטו 7_policy_checks.txt מחוץ ל-manifest; מצוטט ב-batch9 REPORT)"),256:(N,"תצורת section_4_v6 החדשה (ab04b649…)"),
}
def rule(i,r):
    p=r["path"]
    if i in ncl: return R,""
    if i in ov: return ov[i]
    if p.startswith("domain_filter_documentation/"): return N,"תיעוד נגזר שנדחה (מערבב ערכי K); מקורותיו מחוץ ל-manifest"
    if "exports/pdf/" in p or "exports/focused/" in p:
        base=p.split("/")[-1].rsplit(".",1)[0].replace("__","/")
        return N,f"עותק ייצוא של {base}.md; הטענות נרשמו על המקור"
    if "RUNS_CODE_AND_OUTPUTS.zip!" in p:
        if p.endswith(".py"): return N,"קוד; הערכים נרשמו מהפלטים/הדוחות"
        return N,"פלט נתונים (json/csv) — נבדק בחיפוש ממוקד; ערכיו מצוטטים ב-system_report / MASTER_SYNTHESIS"
    if p.startswith("exports/ALL_REPORTS_AND_LOGS.zip!"):
        return N,"מסמך בתוך ארכיון הדוחות — נקרא; ללא ערך חדש במסננים מעבר לדוחות שנרשמו"
    if p.startswith("investigation8_v4/") or p.startswith("investigation8_v5_audit/") or p.startswith("investigation8_v6/"):
        if p.endswith(".py"): return N,"קוד"
        return N,"פלט נתונים — נבדק בחיפוש ממוקד"
    if p.startswith("mapping/"): return X,"כלי/אוצר מילים של מרשם המיפוי — ללא תוכן מתמטי ראשוני"
    if p.startswith("master_synthesis/export"): return N,"עותק ייצוא"
    return N,""
out=open(SP+"/out/A6_files.tsv","w"); out.write("sha256\tpath\tstatus\tn_claims\n")
from collections import Counter; st=Counter()
for i,r in enumerate(rows,1):
    s,why=rule(i,r); st[s]+=1
    out.write(f"{r['sha256']}\t{r['path']}\t{s}{(' — '+why) if why else ''}\t{ncl.get(i,0)}\n")
out.close(); print(st)
