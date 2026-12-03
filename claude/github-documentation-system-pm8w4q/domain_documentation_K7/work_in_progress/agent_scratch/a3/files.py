import csv,json
SP="/tmp/claude-0/-home-user-Mor/a085b5df-6779-5380-b5f9-1c9f6570746c/scratchpad"
man=list(csv.DictReader(open(SP+"/inv/manifest_A3.tsv"),delimiter="\t"))
cnt=json.load(open(SP+"/a3/cnt.json"))
R="נקרא-עומק ותרם טענות"; N="נקרא-עומק ללא טענה במסננים"; O="אובייקט אחר"
st={}
def s(ns,v):
    for n in ns: st[n]=v
s([1,3,5,7,8,10,17,28,38,39,51,53,57,58,65,98,99,100,103,104,106,107,108],R)
s([2,59],N+" (סיווג פסיקות, לא מתמטיקה)")
s([4,6,29,36,37,52,81,82,90,92,95,109],N+" (קוד; הטענה צוטטה מקובץ הפלט שלו)")
s([9],N+" (עותק זהה של 8 בתוך zip, בלי שורת הביטול)")
s([63],N+" (עותק זהה של 57 בתוך zip)")
s([18],N+" (עותק זהה של 17)")
s([60,62],N+" (אותו תוכן כמו 58)")
s([61],N+" (אותן 2,287 שורות כמו 3, עמודת פסיקה אחרת)")
s([41,83,88,78,79],N+" (תשתית/מלאי)")
s([75,76,77],N+" (תיעוד נגזר; חוזר על פלטים 99–106 שמהם צוטט)")
s([11,14,15,16,19,20,21,22,23,24,25,26,27,30,31,32,33,34,35,43,54,74,80,85,86,94,96,102],O+": K=31 (s∈31·Δ_6), abc נפרד")
s([12,13,42,44,84,89,101],O+": משטרים S1–S10 (N≠37)")
s([45,47,49,87],O+": abc בנפרד")
s([40,46,48,50,91,105],O+": רכיב h/לוח שנה בלבד")
s([55,56],O+": abc בנפרד ו-h בנפרד")
s([64,67,68,69,70,71,72],O+": קידוד אינדקס z / אוכלוסייה 4,558 מאוחדת")
s([66],O+": חלון W328")
s([73],O+": סכומי מרווחים K=31/K=36 בנפרד, z")
s([93,97],O+": mod L31 (K=31); AGL(1,37) על x בלבד")
with open(SP+"/out/A3_files.tsv","w") as f:
    w=csv.writer(f,delimiter="\t",lineterminator="\n"); w.writerow(["sha256","path","status","n_claims"])
    for i,r in enumerate(man,1):
        v=st.get(i,"MISSING"); c=cnt.get(str(i),0)
        if c and not v.startswith(R): v=R+"; וגם "+v
        if v.startswith(R) and i in (5,7,8,17,38,51,53,99,100,104,106): v+=" (חלק מהקובץ: אובייקט אחר)"
        w.writerow([r["sha256"],r["path"],v,c])
from collections import Counter
print(len(man), sum(1 for i in range(1,110) if i not in st), Counter(st[i].split(" (")[0].split(":")[0] for i in st))
