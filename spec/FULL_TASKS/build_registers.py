import re, sys, os, hashlib, collections, json
SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
raw = open(SRC, encoding='utf-8', newline='').read()
L = raw.split('\n')
sha = hashlib.sha256(raw.encode()).hexdigest()

sep = re.compile(r'^\s*([—\-_]{2,}[—\-_ ]*|—+-?|-—+)\s*$')
SECMARK = {'סעיף. 2':'S2','סעיף 3':'S3','סעיף 4':'S4','סעיף 5':'S5','סעיף 6':'S6'}
starts=[0]
for i,l in enumerate(L):
    if (sep.match(l) and not re.match(r'^-{3}\s*$',l)) or l.strip() in SECMARK or l.strip()=='document:':
        starts.append(i)
starts=sorted(set(starts))+[len(L)]
block_of=[0]*len(L); blocks=[]
for b,(a,z) in enumerate(zip(starts,starts[1:])):
    blocks.append((a,z))
    for i in range(a,z): block_of[i]=b

TOPIC = {
 'N0':'המכונה: הגדרה וביטוי קצר','N1':'מצב וקידוד (𝒟, Φ, Ψ, Perm_j, rank, z)','N2':'זמן, בסיס ומכפלה משופעת',
 'N3':'צעדים: אלגברה וגאומטריה','N4':'שכבה קומבינטורית (SFT, מילים אסורות, הומולוגיה)','N5':'מרחב נגזר 𝒞₁₇₄₉ ו-P₁₂₈',
 'N6':'מכונת Mealy, SAT, MDL','N7':'בחירה: Sel, סינון Θ, P5/P9/P10','N8':'איזומטריה ו-829','N9':'אתחול בלוק ι(ρ_beg)',
 'N10':'תוכנית P: הקשר לוח','N11':'אלגברה מעל F_p ו-CRT','N12':'מקדמים, מתאמים ורגרסיות','N13':'כיסוי מאגר, Kiki, רשימות קבצים',
 'N14':'הוראות ותיקוני הבעלים (אסימונים, הגדרות)','NOISE':'רעש (לא פלט)','META':'מעטפת/מטא'}
BLOCK_TOPIC = {0:'META',1:'N14',2:'N14',3:'N0',4:'N12',5:'N2',6:'N13',7:'N2',8:'N2',9:'N5',10:'N6',11:'N6',12:'N10',13:'N10',
 14:'N10',15:'N10',16:'N2',17:'N2',18:'N6',19:'N6',20:'N2',21:'N13',22:'N7',23:'N7',24:'N9',25:'N13',26:'N0',27:'N8',28:'N7',
 29:'N7',30:'N7',31:'N13',32:'N14',33:'N14',34:'N1',35:'N1',36:'N1',37:'N1',38:'N6',39:'N2',40:'META',41:'N2',42:'N13',43:'META',
 44:'N5',45:'N6',46:'N10',47:'N10',48:'N10',49:'N10',50:'N2',51:'N2',52:'N0',53:'META',54:'N7',55:'META',56:'N7',57:'META',
 58:'N13',59:'META',60:'N6',61:'META',62:'N0'}
SECTION = lambda b: ('S1' if b==52 else 'S2' if b==54 else 'S3' if b==56 else 'S4' if b==58 else 'S5' if b==60 else 'S6' if b==62
                     else 'DOC-instr' if b in (1,2) else 'DOC-tokens' if 32<=b<=37 else 'PRE')
SECNAME={'S1':'סעיף 1 — המכונה (ביטוי קצר)','S2':'סעיף 2','S3':'סעיף 3','S4':'סעיף 4','S5':'סעיף 5 — השוואה למכונה Kiki','S6':'סעיף 6 — 829 ורכיבי המכונה',
 'DOC-instr':'הוראות (document)','DOC-tokens':'מסמך האסימונים והאובייקטים (document)','PRE':'פלטים שלפני הסעיפים'}
RULES = [
 ('NOISE', r'\[command hook\]|UserWarning|^\s*warn\(|Shell cwd was reset|^rc 1$'),
 ('N9',  r'block start|תחילות? בלוק|ρ_beg|ι\(|\bT2[01]\d\b|blocks-from-time|functional-on-time|S11-blocks'),
 ('N8',  r'isometr|איזומטר|j_same|\bV11[0-3]\b|expansions|‖Δy‖|\b829\b|721,354|1528626|1,528,626'),
 ('N10', r'hmonth|plant|selection_real|projection_real|out_P[123]|net gain|hypotheses|השערות|PREREG_P|dmod|excess|תוכנית P'),
 ('N6',  r'(?i)unsat|\bsat\b|clique|קליק|drat|\bRUP\b|mealy|machine bits|\bMDL\b|L_max|autonomous|reset|איפוס|incompatible|\bk ?= ?\d|\bK ?= ?\d|מכונ|אוטומט|δ_A|λ_A|\bDFA\b|transducer|מתמר|T4|05_mealy|a[245]_'),
 ('N7',  r'GARP|T1b|T1_garp|\bLP\b|w_k|Ψ_Θ|psi_theta|\bSel\b|candidates|מועמד|\bcone\b|קונוס|separation|containment|exclusion|\[4\.\d+\]|\bP5\b|\bP10\b|\bP9\b|calibration|כיול|ρ_n|d07|weight|משקל|בחירה|\bg\b'),
 ('N4',  r'SFT|forbidden|entropy|zeta|GLMY|homology|-blocks|complexity p_w|spectral|subshift|macro-word|אסור'),
 ('N3',  r'delta s|δs|Δσ|step polytope|layers|lattice index|S7|A6|A₆|L1 norm|Δm|δm|move distance|polytope|פוליטופ|צעד'),
 ('N11', r'F_p|F₇|F₃₇|F₂|\bCRT\b|שאריות|ℤ_N|Lagrange|לגראנז|\bT5\b|ffield|XOR'),
 ('N5',  r'𝒞₁₇₄₉|C1_|C2_|16,244,296|P₁₂₈|P_128|P128|Λ|10,886,487|32,224,114'),
 ('N12', r'corr|Pearson|OLS|slope|שיפוע|מתאם|regress|רגרס|Autocorr|Std Dev|Mean|Kurtosis|\blag\b|W328|\\cdot|Z_Index|dZ_Delta|−0\.4|-0\.4'),
 ('N2',  r'\bphi|φ|\bbase\b|Base|regime|משטר|weekday|week|שבוע|\bTue\b|\bSat\b|h_t|h_\{|calendar|לוח|Hebrew|עבר|skew|משופע|fibre|θ\('),
 ('N1',  r'Φ|Ψ|Perm_j|Amat|\bDif\b|\boff\b|rank|\bz ?=|𝒟|ImΦ|S_bounded|f\(m\)|j = #|36Δ|31Δ|\(x, ?C\)|N_viable|sort\(x|16,273,488|16273488|10,898,616'),
 ('N13', r'Kiki|blob|inventory|\bast\b|archive|\.dot\b|\bgit\b|branch|ענף|MANIFEST|files=|^[\w./\-]+\.(md|py|txt|json|jsonl|csv|tsv|sha256)$'),
]
RX=[(t,re.compile(p)) for t,p in RULES]
def topic(i,l):
    b=block_of[i]; bt=BLOCK_TOPIC[b]
    if bt=='META' or re.match(r'^\s*</?pasted_content',l): return 'META'
    if b==52: return 'N0'
    for t,r in RX:
        if r.search(l):
            if t=='NOISE': return t
            # inside tightly-scoped blocks keep the block topic unless the line is noise
            if b in (10,11,12,13,14,15,18,19,24,27,28,29,30,35,44,45,46,47,48,49): return bt
            return t
    return bt

FILE_RX = re.compile(r'[A-Za-z0-9_@\-./]*[A-Za-z0-9_]\.(?:py|txt|md|json|jsonl|out|csv|tsv|sha256|xlsx|sh|pkl|cnf|drat|zip|log|gz)\b')
TIME_RX = re.compile(r'(?i)\bphi|φ|\bt_|t_\{|toordinal|week|שבוע|\b(sun|mon|tue|wed|thu|fri|sat)\b|שבת|שלישי|חמישי|ראשון|תאריך|\bdate|\bh_|h_t|h ?[≥>=<]|\bΔ\b|delta\b|hebrew|hmonth|עברי|לוח|calendar|metonic|leap|slot|משבצת|\bcls\b|block|בלוק|AP1|ρ_beg|r\(t\)|regime|משטר|window|חלון|dmod|gmonth|gday|hday|ylen|season|holiday|\bחג|\d{4}-\d{2}-\d{2}|\b57[78]\d\b|\btime\b|זמן|clock|שעון|\bd_t|week\(t\)|Hset|occupied base|base point|נקודת הבסיס')
FDEF_RX = re.compile(r'≡|↦|∈|⊂|⊆|∘|Σ|∩|∪|→|⊸|×|mod|:=|\b[A-Za-zΑ-ωΦΨΘΓλδσφρι𝒟𝒞𝓗𝓒𝓔][\w_{}\[\]′\']*\s*\([^)]*\)\s*=|[A-Za-zΑ-ω_{}]+\s*=\s*[^0-9\s−\-]')
VAL_RX = re.compile(r'\d')
FUNC_RX = re.compile(r'(?i)פונקצי|function|העתק|\bmap\b|mapping|מפה|תמורה|permutation|bijection|חח"ע|\b[A-Za-zΑ-ωΦΨΘΓλδ_]+\s*:\s*[^\s]+\s*(→|⊸)')

def norm(s): return re.sub(r'\s+',' ',s.strip())
rows=[]; first_by_norm={}
for i,l in enumerate(L):
    b=block_of[i]; s=l.strip()
    if not s: rows.append(dict(i=i,b=b,kind='empty')); continue
    if sep.match(l) or re.match(r'^={3,}\s*$',s) or re.match(r'^-{3}\s*$',s): rows.append(dict(i=i,b=b,kind='sep')); continue
    t=topic(i,l)
    tags=[]
    if TIME_RX.search(l): tags.append('TIME')
    if FDEF_RX.search(l): tags.append('FORMULA')
    if FUNC_RX.search(l): tags.append('FUNCTION')
    if VAL_RX.search(l): tags.append('VALUE')
    fs=FILE_RX.findall(l)
    if fs: tags.append('FILE')
    n=norm(l)
    dup=first_by_norm.get(n)
    if dup is None: first_by_norm[n]=i
    rows.append(dict(i=i,b=b,kind='line',t=t,tags=tags,files=fs,dup=dup,text=l))

# files inventory
files=collections.OrderedDict()
for r in rows:
    if r['kind']!='line': continue
    for f in r['files']:
        files.setdefault(f,[]).append(r['i'])
EXCL_RX=re.compile(r'(?i)plant_?[AB]|planted_?[AB]|plantA|plantB|sealed|revealed')
SIG_RX=re.compile(r'(\.sha256$|\.drat$)')
SUPER_RX=re.compile(r'SUPERSEDED')
def excl(f):
    if EXCL_RX.search(f): return 'EXCLUDED'
    if SUPER_RX.search(f): return 'FLAG-SUPERSEDED'
    if SIG_RX.search(f.split('/')[-1]): return 'SIGNATURE-ONLY (input to V0)'
    return ''
# current file context per block: header lines "## file", "=== file", or a line that is just a filename / mentions out file
ctx_file={}
for a,z in blocks:
    cur=None
    for i in range(a,z):
        l=L[i].strip()
        m=re.match(r'^(?:##|===)\s+([\w./@\-]+\.\w+)',l)
        if m: cur=m.group(1)
        ctx_file[i]=cur
def excluded_line(r):
    f=ctx_file.get(r['i'])
    if f and EXCL_RX.search(f): return f
    if r['b'] in (15,49): return 'plant_A_revealed.json / plant_B_revealed.json'
    if re.search(r'(?i)planted_?[AB]\.json|plantA|plantB',r['text']) and r['t']=='N10': return 'plant'
    return None

METHOD={
 'N0':'לבנות את רכיב המכונה מהגדרת הבעלים (נספח 02) ולהריץ אותו על 1,749 רשומות GMR11 ועל 4,558: שחזור מילה במילה של רצף המצבים, או סימון הצעד הראשון שבו נכשל',
 'N1':'על 𝒟 בספירה ב-combinadics (rank/unrank colex, O(k)) ו-DP; על הרשומות: קידוד z = 7·rank(x)+C−1 ופענוח חוזר; בלי טבלת צירופים',
 'N2':'מהתאריכים הגולמיים: t = toordinal, φ (מוסכמה מפורשת), h, Hset, נקודות בסיס (φ,h); ספירה מדויקת',
 'N3':'וקטורי צעד מדויקים בשלמים על GMR11; hull/פאות בחשבון מדויק; ספירות לפי משטר',
 'N4':'מילת המשטרים מהרשומות; ספירת בלוקים; מטריצת שכנות; פולינום אופייני fraction-free; ρ_spec מספרי ומסומן',
 'N5':'מסלול B דרך unrank על 𝒟 (זרם, בלי טבלה) ומסלול A על Λ; השוואת קבוצות z',
 'N6':'קידוד PB-SAT בדיוק-אחד; SAT מאומת בהרצה חוזרת ובבדיקת פלטים כפויים; UNSAT מאומת ב-DRAT או בחסם קליקה בלתי-תלוי',
 'N7':'שחזור קבוצות המועמדים ו/או מבחני GARP/LP על הרשומות; כל טענה "תמיד בפנים" נבדקת על 1,748 המעברים',
 'N8':'חישוב ‖Δy‖₁, ‖Δx‖₁+|ΔC| ו-j על כל הזוגות/העוקבים ב-GMR11',
 'N9':'כלל הבלוקים מהזמן בלבד; ספירת בלוקים ומצבי התחלה מהרשומות',
 'N10':'הרצה חוזרת על הנתונים האמיתיים בלבד (השתולים מוחרגים)',
 'N11':'דירוג גאוס מדויק מעל F_p; פירוק CRT של z',
 'N12':'חישוב מחדש על האוכלוסייה המוצהרת (W328 / GMR11 / 4,558) בחשבון מדויק עד דיוק ההדפסה',
 'N13':'מדד על המאגר ולא על הרשומות: נרשם, לא נגזר ממנו אימות על נתונים גולמיים',
 'N14':'הוראה/הגדרה של הבעלים: מחייבת את ניסוח המשימות; נבדקת לעקביות מול שאר ההגדרות',
}

# tasks
tasks=[]; task_of={}
cnt=collections.Counter()
for r in rows:
    if r['kind']!='line' or r['t'] in ('NOISE','META'): continue
    if r['dup'] is not None:
        continue
    tg=r['tags']
    st=r['text'].strip()
    if re.match(r'^(#{1,4}\s|סעיף\.? ?\d|\|\s*-+\s*\|)',st) or st.startswith('| קובץ') or st.startswith('| מקור'): continue
    if r['b']!=52:
        rest=FILE_RX.sub('',st); rest=re.sub(r'\b[0-9a-f]{7,40}\b','',rest); rest=re.sub(r':\d+(?:[–-]\d+)?','',rest); rest=re.sub(r'§[\d.]+','',rest)
        if 'FORMULA' not in tg and 'FUNCTION' not in tg and not re.search(r'\d',rest): continue
    if r['b']==52: tg=tg+['FORMULA'] if 'FORMULA' not in tg else tg
    if not ('VALUE' in tg or 'FORMULA' in tg or 'FUNCTION' in tg): continue
    if r['t']=='N13' and 'FORMULA' not in tg: continue
    kind='F' if ('FORMULA' in tg or 'FUNCTION' in tg) else 'V'
    cnt[r['t']]+=1
    tid=f"{r['t']}-{kind}{cnt[r['t']]:04d}"
    ex=excluded_line(r)
    tasks.append(dict(id=tid,i=r['i'],b=r['b'],t=r['t'],kind=kind,ex=ex,src=ctx_file.get(r['i']) or (r['files'][0] if r['files'] else ''),text=r['text'],tags=tg))
    task_of[r['i']]=tid

def LID(i): return f"L{i+1:04d}"
def fence(lines):
    body='\n'.join(lines)
    n=3
    while '`'*n in body: n+=1
    return '`'*n+'text\n'+body+'\n'+'`'*n

# 01 lines
with open(f'{OUT}/01_LINES.md','w',encoding='utf-8') as o:
    o.write('# 01 · כל שורות הטקסט, לפי בלוק, עם סעיף ונושא\n\n')
    o.write(f'מקור: `spec/pasted/PASTED_2026-12-12.txt` · sha256 `{sha}` · {len(raw):,} תווים · {len(L):,} שורות.\n')
    o.write('כל שורה מופיעה כאן מילה במילה, עם מזהה `L####` (מספר השורה בקובץ המקור), נושא ותגיות. שורות ריקות ומפרידים מסומנים בקובץ הכיסוי בלבד.\n\n')
    for b,(a,z) in enumerate(blocks):
        out=[]
        for i in range(a,z):
            r=rows[i]
            if r['kind']!='line': continue
            d=f" =L{r['dup']+1:04d}" if r['dup'] is not None else ''
            tk=f" →{task_of[i]}" if i in task_of else ''
            out.append(f"{LID(i)} [{r['t']}|{','.join(r['tags']) or '-'}{d}{tk}] {r['text']}")
        if not out: continue
        o.write(f"## B{b:02d} · שורות {a+1}–{z} · {SECNAME[SECTION(b)]} · נושא הבלוק: {BLOCK_TOPIC[b]} {TOPIC[BLOCK_TOPIC[b]]}\n\n")
        o.write(fence(out)+'\n\n')

# 03 formulas & functions, 04 time
def register(path,title,pred,intro):
    by=collections.defaultdict(list)
    for r in rows:
        if r['kind']=='line' and r['t'] not in ('NOISE','META') and r['dup'] is None and pred(r): by[r['t']].append(r)
    with open(path,'w',encoding='utf-8') as o:
        o.write(f'# {title}\n\n{intro}\n\n')
        tot=sum(len(v) for v in by.values()); o.write(f'סה"כ {tot:,} שורות ייחודיות.\n\n')
        for t in TOPIC:
            if t not in by: continue
            o.write(f'## {t} · {TOPIC[t]} ({len(by[t])})\n\n')
            o.write(fence([f"{LID(r['i'])} →{task_of.get(r['i'],'—')} {r['text']}" for r in by[t]])+'\n\n')
    return sum(len(v) for v in by.values())
nF=register(f'{OUT}/03_FORMULAS_FUNCTIONS.md','03 · מרשם כל הנוסחאות והפונקציות',lambda r:'FORMULA' in r['tags'] or 'FUNCTION' in r['tags'],
 'כל שורה ייחודית בטקסט שיש בה נוסחה (=, ≡, ↦, ∈, ⊂, ∘, Σ, ∩, mod, →, ⊸ …) או הגדרת פונקציה/העתקה/תמורה. לכל שורה מזהה המשימה שמאמתת אותה.')
nT=register(f'{OUT}/04_TIME.md','04 · מרשם הזמן',lambda r:'TIME' in r['tags'],
 'כל שורה ייחודית שעוסקת בזמן: t, φ (שתי המוסכמות), h/Δ, Hset, נקודות בסיס, שבוע, משבצות, משטרים, בלוקים ו-AP1, ρ_beg, לוח עברי וחלונות, תאריכים.')

# 05 files
with open(f'{OUT}/05_FILES.md','w',encoding='utf-8') as o:
    o.write(f'# 05 · כל {len(files)} הקבצים, הסקריפטים והפלטים שבטקסט\n\n')
    o.write('נושא = הנושא השכיח בשורות שבהן הקובץ מוזכר. החרגה לפי הקריטריון: חתימה **וגם** seed מפורש.\n\n')
    o.write('| # | קובץ | נושא | סטטוס החרגה | שורות |\n|---|---|---|---|---|\n')
    for k,(f,ls) in enumerate(files.items(),1):
        tc=collections.Counter(rows[i]['t'] for i in ls).most_common(1)[0][0]
        refs=', '.join(LID(i) for i in sorted(set(ls))[:8])+(' …' if len(set(ls))>8 else '')
        o.write(f'| {k} | `{f}` | {tc} | {excl(f) or "—"} | {refs} |\n')

# 06 tasks
with open(f'{OUT}/06_TASKS.md','w',encoding='utf-8') as o:
    o.write('# 06 · משימות אימות על הנתונים הגולמיים\n\n')
    o.write('משימה לכל שורה ייחודית שנושאת ערך, נוסחה או פונקציה. **F** = נוסחה/פונקציה לאמת; **V** = ערך לחשב מחדש. ')
    o.write('הערך הצפוי הוא השורה עצמה, מילה במילה. קריטריון: שוויון מדויק. מקור = הקובץ שבכותרת המקטע שבו השורה מופיעה.\n\n')
    o.write('נתון גולמי: 4,558 הרשומות (`jspreadsheet.xlsx`), ומתוכן 1,749 של GMR11. שורות כפולות בטקסט מפנות למשימה של המופע הראשון (ראו 01_LINES, סימן `=L####`).\n\n')
    for t in TOPIC:
        ts=[x for x in tasks if x['t']==t]
        if not ts: continue
        ne=sum(1 for x in ts if x['ex'])
        o.write(f'## {t} · {TOPIC[t]} — {len(ts)} משימות ({ne} מוחרגות)\n\n**שיטה:** {METHOD.get(t,"")}\n\n')
        lines=[]
        for x in ts:
            st=f"מוחרג ({x['ex']})" if x['ex'] else 'לביצוע'
            lines.append(f"{x['id']} · {LID(x['i'])} · B{x['b']:02d} · {x['kind']} · {st} · מקור: {x['src'] or '—'}")
            lines.append(f"    צפוי: {x['text'].strip()}")
        o.write(fence(lines)+'\n\n')

# 07 coverage
reasons=collections.Counter()
with open(f'{OUT}/07_COVERAGE.tsv','w',encoding='utf-8') as o:
    o.write('line\tblock\tsection\ttopic\ttags\tstatus\n')
    for r in rows:
        i=r['i']
        if r['kind']=='empty': st='empty'
        elif r['kind']=='sep': st='separator'
        elif r['t']=='NOISE': st='noise (not an output)'
        elif r['t']=='META': st='meta (wrapper/commit/repo listing)'
        elif i in task_of: st='task '+task_of[i]
        elif r['dup'] is not None: st=f"duplicate of L{r['dup']+1:04d}"+(f" → {task_of[r['dup']]}" if r['dup'] in task_of else '')
        elif 'FILE' in r['tags']: st='file reference → 05_FILES'
        elif r['t']=='N13': st='repository metric → N13 (no raw-data task)'
        else: st='context/prose for tasks of block B%02d' % r['b']
        reasons[st.split(' ')[0]]+=1
        o.write(f"{LID(i)}\tB{r['b']:02d}\t{SECTION(r['b'])}\t{r.get('t','')}\t{','.join(r.get('tags',[]))}\t{st}\n")

stats=dict(sha=sha,chars=len(raw),bytes=len(raw.encode()),lines=len(L),nonempty=sum(1 for r in rows if r['kind']=='line'),
 distinct=len(first_by_norm),blocks=len(blocks),files=len(files),tasks=len(tasks),tasks_ex=sum(1 for x in tasks if x['ex']),
 by_topic={t:sum(1 for x in tasks if x['t']==t) for t in TOPIC},formulas=nF,time=nT,coverage=dict(reasons),
 files_excluded=[f for f in files if excl(f)=='EXCLUDED'],files_sig=[f for f in files if excl(f).startswith('SIGNATURE')],
 files_super=[f for f in files if excl(f).startswith('FLAG')])
json.dump(stats,open(f'{OUT}/stats.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(json.dumps({k:v for k,v in stats.items() if not k.startswith('files_')},ensure_ascii=False,indent=1))
print('excluded files',stats['files_excluded']); print('sig',stats['files_sig']); print('super',stats['files_super'])
