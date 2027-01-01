r"""ALL mathematical tokens in every prose file (.md .txt .tex .html .htm .out .log .rst) of every branch of Mor and mor99
(index.tsv of sources_inventory; each unique blob read once), plus this session's mapping/*.md|txt.
Owner-voice files (path contains 'user_messages' or 'pasted_') are reported separately, not as Claude-written.
What counts as a mathematical token (MY rules, visible here, nothing else):
  G  Greek letter (Unicode or LaTeX macro), with any sub/superscript decoration
  K  math alphabet letter: 𝐀..𝟿 block, ℤℕℝℚℂℙ, Ω/℧, and LaTeX \mathcal \mathbb \mathfrak \mathscr \mathrm{X}
  L  single Latin letter WITH a sub/superscript (x_n, H_n, m₀, s_{n+1}, z^*)
  B  bare single Latin letter, only when touching a math operator/bracket within 2 chars (= ∈ ≤ ≥ ≡ ↦ → ( ) [ ] { } , | + − ·)
     and not the English words a/A/I
  S  the law/notation codes of the system signature as listed in 06 §1.1 (Z1–Z4 ZT1–ZT4 M1–M4 S1–S5 SH1–SH5 Y1–Y2 YC1–YC2 A1 AP1 D1 DN1)
  I  multi-underscore names starting with one letter (C_in_x, B_year_kind): kept, but listed as code identifiers
  F  math operator word directly followed by '(' : rank dim conv Aut aff relint int det span ker im deg ord gcd lcm sgn supp
Base symbol = the letter without decoration (\Gamma, Γ -> Γ; \mathcal{S}, 𝓢 -> 𝒮(cal S)). Variants keep the decoration.
Definition lines (MY rule): a line where the token is the first cell of a table row ('| tok' or '| **tok'),
or is followed within 3 chars by := ≔ ≡ ':' '=' ' הוא' ' היא' ' is ' ' denotes' ' מסמן'. All such lines kept, deduped by text."""
import csv, os, re, sys, collections, unicodedata, json
SC='/tmp/claude-0/s/773924516103/scratchpad/'
IDX='/home/user/Mor/mapping/sources_inventory/index.tsv'
EXT=('.md','.txt','.tex','.html','.htm','.out','.log','.rst')
GREEK={'alpha':'α','beta':'β','gamma':'γ','delta':'δ','epsilon':'ε','varepsilon':'ε','zeta':'ζ','eta':'η','theta':'θ','vartheta':'θ','iota':'ι','kappa':'κ','lambda':'λ','mu':'μ','nu':'ν','xi':'ξ','pi':'π','varpi':'π','rho':'ρ','varrho':'ρ','sigma':'σ','varsigma':'σ','tau':'τ','upsilon':'υ','phi':'φ','varphi':'φ','chi':'χ','psi':'ψ','omega':'ω',
 'Gamma':'Γ','Delta':'Δ','Theta':'Θ','Lambda':'Λ','Xi':'Ξ','Pi':'Π','Sigma':'Σ','Upsilon':'Υ','Phi':'Φ','Psi':'Ψ','Omega':'Ω'}
SUBMAP=str.maketrans('₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎ₐₑₒₓₔₕₖₗₘₙₚₛₜᵢᵣᵤᵥⱼ⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁿⁱ','0123456789+-=()aeoxəhklmnpstiruvj0123456789+-=()ni')
SUBS='₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎ₐₑₒₓₔₕₖₗₘₙₚₛₜᵢᵣᵤᵥⱼ'; SUPS='⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁿⁱ'
DEC=r'(?:_\{[^{}\n]{1,24}\}|_[A-Za-z0-9]{1,4}|\^\{[^{}\n]{1,24}\}|\^[A-Za-z0-9*+\-]{1,3}|['+SUBS+SUPS+r'′″*⁺]+)*'
GR_U=r'[\u0391-\u03A9\u03B1-\u03C9\u03D5\u03D1\u03F5]'
MATHAL=r'[\U0001D400-\U0001D7FF\u2124\u2115\u211D\u211A\u2102\u2119\u2126\u2127\u210B\u2112\u2133\u212C\u2130\u2131\u211B]'
LTX_G=r'\\('+'|'.join(sorted(GREEK,key=len,reverse=True))+r')(?![A-Za-z])'
LTX_K=r'\\(?:mathcal|mathbb|mathfrak|mathscr|mathrm|operatorname)\{([A-Za-z]{1,6})\}'
NB=r'(?<![A-Za-z0-9_\\])'; NA=r'(?![A-Za-z0-9])'
SIGN=['Z1','Z2','Z3','Z4','ZT1','ZT2','ZT3','ZT4','M1','M2','M3','M4','S1','S2','S3','S4','S5','SH1','SH2','SH3','SH4','SH5','Y1','Y2','YC1','YC2','A1','AP1','D1','DN1']
FW='rank|dim|conv|Aut|aff|relint|int|det|span|ker|im|deg|ord|gcd|lcm|sgn|supp'
PAT=re.compile('|'.join([
 r'(?P<G>(?:'+GR_U+'|'+LTX_G+r')'+DEC+')',
 r'(?P<K>(?:'+MATHAL+'|'+LTX_K+r')'+DEC+')',
 r'(?P<S>'+NB+'(?:'+'|'.join(sorted(SIGN,key=len,reverse=True))+')'+NA+')',
 r'(?P<F>'+NB+'(?:'+FW+r')(?=\())',
 r'(?P<L>'+NB+r'[A-Za-z](?:_\{[^{}\n]{1,24}\}|_[A-Za-z0-9]{1,4}|\^\{[^{}\n]{1,24}\}|\^[A-Za-z0-9*+\-]{1,3}|['+SUBS+SUPS+r'′*⁺]+)'+DEC+NA+')',
 r'(?P<B>'+NB+r'[A-Za-z](?![A-Za-z0-9_\'’]))',
]))
OPS=set('=∈≤≥≡↦→()[]{},|+−·<>∉⊂⊆∪∩×/^')
DEFRE=re.compile(r'^\s*(?::=|≔|≡|:|=| הוא| היא| is | denotes| מסמן)')
def base(kind,tok):
    if kind=='G':
        m=re.match(LTX_G,tok); return GREEK[m.group(1)] if m else tok[0]
    if kind=='K':
        m=re.match(LTX_K,tok)
        if m:
            k=re.match(r'\\(\w+)',tok).group(1); return f'{m.group(1)} ({k})'
        c=tok[0]; n=unicodedata.name(c,'')
        mm=re.search(r'(SCRIPT|DOUBLE-STRUCK|FRAKTUR|BOLD|ITALIC|SANS-SERIF|MONOSPACE|BLACK-LETTER)?.*(CAPITAL|SMALL) ([A-Z])$',n)
        fam='cal' if 'SCRIPT' in n else ('bb' if 'DOUBLE-STRUCK' in n else ('frak' if 'FRAKTUR' in n or 'BLACK-LETTER' in n else 'math'))
        if mm: L=mm.group(3) if mm.group(2)=='CAPITAL' else mm.group(3).lower(); return f'{L} ({fam})'
        return c
    if kind in 'LB': return tok[0]
    if kind=='S': return re.sub(r'\d','',tok)+'#'
    return tok
def norm_variant(tok):
    t=tok.rstrip('*') or tok
    for k,v in GREEK.items(): t=re.sub(r'\\'+k+r'(?![A-Za-z])',v,t)
    t=t.translate(SUBMAP) if any(c in SUBS+SUPS for c in t) and False else t
    return t
def voice(path): return 'owner' if ('user_messages' in path or 'pasted_' in path) else 'claude'
# files
idx=collections.defaultdict(list)
for r in csv.DictReader(open(IDX),delimiter='\t'):
    p=r['zip_member'] or r['path']
    if os.path.splitext(p.lower())[1] in EXT: idx[r['blob']].append((r['repo'],r['branch'],r['path']+(('!'+r['zip_member']) if r['zip_member'] else '')))
files=[]
for b,locs in idx.items():
    ext=os.path.splitext((locs[0][2].split('!')[-1]).lower())[1]
    fp=next((SC+d+'/'+b+ext for d in ('corpus2','corpus') if os.path.exists(SC+d+'/'+b+ext)),None)
    if fp: files.append((fp,locs))
for root,_,fs in os.walk('/home/user/Mor/mapping'):
    for f in fs:
        if f.endswith(('.md','.txt')): files.append((os.path.join(root,f),[('Mor','claude/upbeat-archimedes-lhx59l (this session, working tree)',os.path.relpath(os.path.join(root,f),'/home/user/Mor'))]))
occ=collections.Counter(); var=collections.defaultdict(collections.Counter); kinds={}
filesby=collections.defaultdict(set); brs=collections.defaultdict(set); voc=collections.defaultdict(collections.Counter)
defs=collections.defaultdict(dict)
for fp,locs in files:
    txt=open(fp,encoding='utf-8',errors='replace').read()
    v=voice(locs[0][2]); label=f'{locs[0][0]}:{locs[0][1]}:{locs[0][2]}'+(f' (+{len(locs)-1} copies)' if len(locs)>1 else '')
    for ln,line in enumerate(txt.split('\n'),1):
        if len(line)>4000: line=line[:4000]
        for m in PAT.finditer(line):
            kind=m.lastgroup; tok=m.group(kind)
            if kind=='B':
                if tok in ('a','A','I'): continue
                s,e=m.start(),m.end(); ctx=line[max(0,s-2):s]+line[e:e+2]
                if not any(c in OPS for c in ctx): continue
            if kind=='L' and len(re.findall(r'_(?!\{)',tok))>=2: kind='I'
            bs=base(kind,tok) if kind!='I' else tok.rstrip('*'); key=(kind,bs) if kind=='I' else (kind if kind in 'SF' else ('G' if kind=='G' else 'K' if kind=='K' else 'L'),bs)
            occ[key]+=1; var[key][norm_variant(tok)]+=1; filesby[key].add(fp); voc[key][v]+=1
            for l in locs: brs[key].add(l[0]+':'+l[1])
            rest=line[m.end():m.end()+12]; st=line[:m.start()].rstrip()
            isdef=bool(DEFRE.match(rest)) or bool(re.fullmatch(r'\|\s*(\*\*)?',st))
            if isdef:
                t=re.sub(r'\s+',' ',line.strip())[:600]
                if t not in defs[key]: defs[key][t]=(label,ln,v)
json.dump({'files':len(files)},open('/tmp/claude-0/s/773924516103/scratchpad/tok_meta.json','w'))
# canonical meaning from 06 §1.2 token table, first cell -> row
C06={}
L06=open('/home/user/Mor/robot/06_LAWS_DEFINITIONS_S.md',encoding='utf-8').read().split('\n')
for i,l in enumerate(L06,1):
    if l.startswith('| **'):
        cell=l.split('|')[1].strip().strip('*').strip()
        C06.setdefault(cell,[]).append((i,re.sub(r'\s+',' ',l)[:400]))
KN={'I':'code identifier (letter_word_word: multi-underscore name)','G':'Greek','K':'math alphabet / LaTeX font','L':'Latin letter with sub/superscript (and bare in math context)','S':'signature law code (06 §1.1)','F':'operator word'}
keys=sorted(occ,key=lambda k:(-occ[k]))
with open('ALL_TOKENS_occurrences.tsv','w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n'); w.writerow(['base_symbol','kind','occurrences','files','branches','claude_occ','owner_occ','distinct_variants','variants_by_count','definition_lines'])
    for k in keys: w.writerow([k[1],KN[k[0]],occ[k],len(filesby[k]),len(brs[k]),voc[k]['claude'],voc[k]['owner'],len(var[k]),'; '.join(f'{a}×{b}' for a,b in var[k].most_common()),len(defs[k])])
with open('ALL_TOKENS_definitions.tsv','w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n',quoting=csv.QUOTE_NONE,escapechar='\\'); w.writerow(['base_symbol','kind','voice','file','line','line_text'])
    for k in keys:
        for t,(lab,ln,v) in defs[k].items(): w.writerow([k[1],KN[k[0]],v,lab,ln,t.replace('\t',' ')])
print('files',len(files),'base symbols',len(keys),'occurrences',sum(occ.values()),'definition lines',sum(len(d) for d in defs.values()))
import pickle; pickle.dump((dict(occ),{k:dict(v) for k,v in var.items()},{k:len(v) for k,v in filesby.items()},{k:sorted(v) for k,v in brs.items()},{k:dict(v) for k,v in voc.items()},{k:v for k,v in defs.items()},C06),open('/tmp/claude-0/s/773924516103/scratchpad/tok.pkl','wb'))
