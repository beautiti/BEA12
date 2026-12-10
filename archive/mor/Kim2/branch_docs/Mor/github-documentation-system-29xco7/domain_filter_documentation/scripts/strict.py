import csv,os,re,collections,json
SP=os.path.dirname(os.path.abspath(__file__))
S={
'DDS':r'invariant set|forward[- ]invarian|backward[- ]invarian|f\(A\) *⊆ *A|f\^\{?-1\}?\(A\)|קבוצה אינווריאנטית|אינווריאנטי(ת|ות) (של )?קבוצ|periodic orbit|period(icity)?\b|מחזוריות|f\^p|fixed point|נקודת שבת|נקודות שבת|f\(x\^?\*\)|conjugac|topologically conjugate|factor map|\bfactor\b.{0,20}(map|system)|צמידות|π *∘ *f|∘ *π\b|Lipschitz|ליפשיץ|Lip\(|contraction|כיווץ|non-?expansive|אי-?התרחבות|x_\{?n\+1\}?|f\^n|orbit|מסלול(ים)?|admissible|תחום מותר|Lyapunov|ליאפונוב|set-valued|multi-?valued|רב-ערכי|d\(f\(x\)',
'POLY':r'f-vector|face vector|וקטור (ה)?פאות|f_0|Euler|אוילר|χ *=|facet|פאה עליונה|פאות|irredundan|non-?redundan|אי-?יתירות|redundant inequal|tight inequalit|אי-?שוויון(ים)? הדוק|Ehrhart|ארהרט|L_P|h\^\*|h\*-?vector|h-star|h_star|lattice[- ]point|נקודות? סריג|tP *∩|ℤ\^d|Z\^d|ext\(P\)|V-representation|H-representation|V-rep|H-rep|half-?space|חצי-?מרחב|Ax *≤ *b|face lattice|סריג הפאות|normal cone|recession cone|direction cone|חרוט נורמלי|triangulat|טריאנגולצ|unimodular simplex|interior-?disjoint|normalized volume|נפח מנורמל|36 *·? *Δ_?7|36Δ|Δ_7|\\Delta_7|vertices of|קודקודי',
'COMB':r'integrality gap|פער שלמות|LP relaxation|הרפיה רציפה|relaxation|potential function|פונקציית פוטנציאל|monovariant|מונווריאנט|slack|a_i\^?⊤|a_i\^T|totally unimodular|unimodular|יונימודולר|\bTUM\b|\bTDI\b|total dual integral|שלמות כפולה|s_t *→|s_\{t\+1\}|submatrix|תת-?מטריצ|determinant|דטרמיננט|loop invariant|אינווריאנט (ה)?לולאה|termination|תנאי סיום|pigeonhole|שובך (ה)?יונים|infeasib|אי-?היתכנות|integer (solution|vertex|point)|integral vertex|קודקוד שלם|פתרון שלם|integer program|\bILP\b|\bIP\b',
}
OBJ_IN=re.compile(r'S11|N_A *= *37|N *= *37|K *= *7\b|16,?273,?488|Δ_?7|36 *·? *Δ|ΣG *= *36|QWERTY|\bAbc\b|\babc\b',re.I)
OBJ_OUT=re.compile(r'K *= *31\b|K *= *36\b|N_A *= *49|K *= *N_A *= *49|K=49')
r=list(csv.DictReader(open(os.path.join(SP,'s0/inventory.csv'))))
loc=collections.defaultdict(list)
for x in r: loc[x['sha256']].append(x)
comp={k:re.compile(v,re.I) for k,v in S.items()}
res={}
for h in loc:
    t=open(os.path.join(SP,'text',h+'.txt'),'rb').read().decode('utf-8','ignore')
    d={k:len(c.findall(t)) for k,c in comp.items()}
    res[h]={'hits':d,'obj_in':len(OBJ_IN.findall(t)),'obj_out':len(OBJ_OUT.findall(t)),
            'branches':sorted({l['repo']+':'+l['branch'] for l in locs}) if (locs:=loc[h]) else [],
            'paths':sorted({l['path'] for l in loc[h]})[:5],'ext':loc[h][0]['ext'],'size':int(loc[h][0]['size'])}
json.dump(res,open(os.path.join(SP,'s0/strict.json'),'w'))
for dom in S:
    m=[h for h in res if res[h]['hits'][dom]>0]
    print(dom,'strict-match unique',len(m),'with S11-object',sum(1 for h in m if res[h]['obj_in']),'mention K31/K36/49',sum(1 for h in m if res[h]['obj_out']))
anym=[h for h in res if any(res[h]['hits'].values())]
print('any',len(anym),'bytes',sum(res[h]['size'] for h in anym))
