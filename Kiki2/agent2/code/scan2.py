"""Object-based scan over every blob of Mor and Mor99 (all refs, full history) plus expanded archive members.
Usage: python3 -I scan2.py <allblobs_dir> <out_tsv>
Output columns: topic, repo, sha, path, line_no, line (truncated 300)."""
import os,re,sys
base=sys.argv[1]; out=open(sys.argv[2],'w',encoding='utf-8')
T={
 'SCT_controllable': r'controllab|uncontrollab|Sigma_c\b|Sigma_uc|Σ_c|Σ_uc|Σ_?\{?u?c\}?|בר[- ]שליטה|בני[- ]שליטה|בלתי[- ]נשלט|לא[- ]נשלט|uncontrolled event|controlled event',
 'SCT_supervisor': r'supervis|Ramadge|Wonham|מפקח|בקרה מפקחת|supremal|sup ?C\(|control pattern|תבנית בקרה|מסכת הרשאות',
 'SCT_plant_spec': r'\bplant\b|plant_?[AB]|specification language|\bL_m\b|L_m\(|marked language|prefix[- ]closed|סגורה לרישא|nonblocking|non-blocking|אי[- ]חוסמ|dead end|מבוי סתום|deadlock|קיפאון',
 'enable_disable': r'\benabled? (events?|set|transitions?)|\bdisabled? (events?|set|transitions?)|admissible (next|set|successor|step)|allowed (next|successor|transitions?)|permitted (transitions?|steps?|next)|מותר(ים|ות)? (מעבר|צעד)|אסור(ים|ות)? (מעבר|צעד)|\bmask\b|מסכה|M4 mask',
 'cylinder': r'cylinder|גליל|\[w\]_|cyl\(|prefix set|rows? with (the )?prefix|completions?\(prefix',
 'sliding_block': r'sliding[- ]block|block code|block map|factor map|Curtis|Hedlund|Lyndon|sliding window|קוד(י)? הזזה|קוד בלוק|1-block|higher block|recod|conjugac',
 'full_shift': r'full[- ]shift|full 7-shift|הזזה מלאה|Sigma\^N|Σ\^N|Σ\^ℕ|A\^Z|\\mathcal\{A\}\^|alphabet\^',
 'shift_map': r'shift map|left shift|העתקת ההזזה|sigma\(x\)|σ\(x\)|σ: ?X|shift operator|shift-invariant|shift invariant|σ-invariant|אינווריאנטי.{0,10}הזזה',
 'subshift_sft': r'subshift|sub-shift|תת[- ]הזזה|shift of finite type|\bSFT\b|finite type|forbidden (words?|pairs?|blocks?|2-words|3-words)|מילים אסורות|זוגות אסורים|edge[- ]shift|vertex shift|sofic',
 'golden_mean': r'golden[ -]mean|golden ratio|יחס הזהב|1\.6180|1-z-z|1 - z - z',
 'top_entropy': r'topological entropy|h_top|htop|אנטרופיה טופולוגית|entropy log2\(lambda|spectral radius|רדיוס ספקטרלי|Perron',
 'skew_product': r'skew[- ]product|skew_product|מכפלה (מעוותת|מוטה|משופעת)|cascade|fibre map|fiber map|base map',
 'two_copies': r'two copies|fib(er|re) product|X ?× ?X|X ?x ?X\b|self-joining|joining|coupled? (copies|pair)|שני עותקים|זוג מסלולים|pair of (sequences|trajectories|orbits)|diagonal|graph of the transducer|graph\(',
 'mealy_transducer': r'transducer|מתמר|Mealy|מילי',
 'event_alphabet': r'event alphabet|אלפבית (ה)?אירועים|alphabet of events|\bevents?\b.{0,30}(alphabet|Σ)|forced event|אירוע(ים)? כפוי|מאורע',
}
C={k:re.compile(v,re.I) for k,v in T.items()}
def paths(repo):
    m={}
    for l in open(os.path.join(base,repo+'.objpaths'),encoding='utf-8',errors='replace'):
        p=l.rstrip('\n').split(' ',1)
        if len(p)==2 and p[1]: m.setdefault(p[0],p[1])
    return m
skipext=('.png','.npy','.npz','.pkl','.pyc','.gz','.zip','.tar','.xlsx','.docx','.pdf','.bin','.drat','.cnf','.svg')
def scan(fp,repo,sha,path):
    try:
        if os.path.getsize(fp)>25_000_000: return
        b=open(fp,'rb').read()
    except Exception: return
    if b[:4] in (b'\x89PNG',b'PK\x03\x04') or b[:2]==b'\x1f\x8b' or b[:4]==b'\x7fELF' or b'\x00' in b[:2000]: return
    t=b.decode('utf-8','replace')
    for i,l in enumerate(t.split('\n'),1):
        if len(l)>4000: l=l[:4000]
        for k,c in C.items():
            if c.search(l): out.write('\t'.join([k,repo,sha[:12],path,str(i),l.strip().replace('\t',' ')[:300]])+'\n')
for repo in ('Mor','mor99'):
    pm=paths(repo); d=os.path.join(base,repo,'b')
    for sha in os.listdir(d):
        path=pm.get(sha,'?')
        if path.lower().endswith(skipext): continue
        scan(os.path.join(d,sha),repo,sha,path)
for f in os.listdir(os.path.join(base,'x')):
    repo,rest=f.split('_',1); sha,_,member=rest.partition('__')
    scan(os.path.join(base,'x',f),repo+'!x',sha,member)
out.close()
