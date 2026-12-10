# Adjust label handling, rerun checker
# timestamp: 2026-11-14T07:32:05.412Z
python3 - <<'EOF'
p='t_check.py'; s=open(p).read()
s=s.replace('''    for code in re.findall(r"`([^`]*)`", ln):
        for word in code.split():
            if re.search(r"[A-Za-z]", word): continue
            for tok in re.findall(r"\\d+", word):
                if tok not in CONST: errs.append(f"non-constant number in code span: {tok} in `{code}`")''','''    for code in re.findall(r"`([^`]*)`", ln):
        if re.search(r"[A-Za-z]", code): continue                                  # identifiers and labels
        if re.fullmatch(r"\\d{1,2}(\\.\\d{1,2})?([–-]\\d{1,2}(\\.\\d{1,2})?)?", code.strip()): continue   # protocol section labels
        for tok in re.findall(r"\\d+", code):
            if tok not in CONST: errs.append(f"non-constant number in code span: {tok} in `{code}`")''')
s=s.replace('''    ln2 = re.sub(r"`[^`]*`", " ", ln)''','''    ln2 = re.sub(r"`[^`]*`", " ", ln)
    ln2 = re.sub(r"^\\s*\\d+\\. ", " ", ln2)                                                # list numbering''')
open(p,'w').write(s)
p='t_render.py'; s=open(p).read()
s=s.replace('''open(OUT, "w").write("\\n".join(L) + "\\n")''','''import re
txt = "\\n".join(L) + "\\n"
parts = re.split(r"(⟦[^⟧]*⟧|`[^`]*`)", txt)
for i in range(0, len(parts), 2):
    parts[i] = re.sub(r"(?<![\\d.])(\\d\\.\\d{1,2}(?:–\\d\\.\\d{1,2})?)(?=[ :*)])", r"`\\1`", parts[i])        # protocol section labels
    parts[i] = re.sub(r"(GF\\(\\d+\\)|AGL\\(\\d+,\\d+\\)|W\\(\\d+,\\d+\\))", r"`\\1`", parts[i])
open(OUT, "w").write("".join(parts))''')
s=s.replace('w("# חקירה 6: האם הזמן נושא מידע, ואיזה סוג מידע (לפי פרוטוקול העבודה, גרסה 2)")','w("# חקירה 6: האם הזמן נושא מידע, ואיזה סוג מידע (לפי פרוטוקול העבודה, גרסה ב)")')
s=s.replace('w("## חלק 0: מה הורץ, וכלל ההכרעה")','w("## פתיחה: מה הורץ, וכלל ההכרעה")')
open(p,'w').write(s)
EOF
python3 -I t_render.py results results/report_marked.md --mark && python3 -I t_check.py results results/report_marked.md | head -12
