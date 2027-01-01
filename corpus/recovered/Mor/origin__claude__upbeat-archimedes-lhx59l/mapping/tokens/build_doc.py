"""Builds ALL_TOKENS.md from the pickle written by all_tokens.py. Nothing is selected or shortened: every base symbol,
every variant, every distinct definition line. 06 rows = lines of robot/06_LAWS_DEFINITIONS_S.md whose first table cell
(bold) contains the symbol as a separate token (matching rule: mine)."""
import pickle, re, collections, json
occ,var,nf,br,voc,defs,C06=pickle.load(open('/tmp/claude-0/s/773924516103/scratchpad/tok.pkl','rb'))
meta=json.load(open('/tmp/claude-0/s/773924516103/scratchpad/tok_meta.json'))
KN={'G':'יווני','K':'אלפבית מתמטי / גופן LaTeX','L':'אות לטינית (עם קישוט, או בודדת בהקשר מתמטי)','S':'קוד חוק בחתימה (06 §1.1)','F':'מילת אופרטור','I':'מזהה קוד (שם עם כמה קווים תחתונים)'}
ORDER='SGKLFI'
def sym(k): return k[1]
def in06(k):
    b=k[1].split(' (')[0].rstrip('#')
    out=[]
    for cell,rows in C06.items():
        toks=re.split(r'[\s,‏;/≡()]+',cell)
        if any(t==b or re.match(re.escape(b)+r'(?:[_^₀-₉ₙᵢ′{]|$)',t) for t in toks):
            out+=rows
    return sorted(set(out))
keys=sorted(occ,key=lambda k:(ORDER.index(k[0]),-occ[k]))
L=[]
P=L.append
P('# כל האסימונים המתמטיים בשני המאגרים')
P('')
P('**מה יש כאן:** כל הסימנים המתמטיים שמופיעים בקבצי הטקסט (‎.md ‎.txt ‎.tex ‎.html ‎.out ‎.log) בכל הענפים של Mor ו-mor99, כולל קבצים בתוך ZIP, וגם בקבצים של השיחה הזו (`mapping/`). כל תוכן ייחודי נספר פעם אחת, גם אם הוא מופיע בכמה ענפים.')
P('')
P(f'- **קבצים שנסרקו:** {meta["files"]:,}.')
P(f'- **סמלי בסיס:** {len(keys)}.')
P(f'- **מופעים:** {sum(occ.values()):,}.')
P(f'- **שורות הגדרה שונות:** {sum(len(d) for d in defs.values()):,}.')
P('')
P('**הכללים שלי (לא מהמקורות):**')
P('- מה נחשב אסימון, מהו "סמל בסיס" ומהי "שורת הגדרה": כתוב מילה במילה בראש `all_tokens.py`.')
P('- קבצים שנתיבם מכיל `user_messages` או `pasted_` הם בקול שלך, והם נספרים בעמודה "בעלים", לא בעמודה "Claude".')
P('- כל שאר הקבצים נכתבו בענפים שבהם עבדו סשנים של Claude. לא בדקתי מחבר לכל קובץ בנפרד.')
P('- אות לטינית בודדת נספרת רק כשהיא נוגעת באופרטור מתמטי. לכן חלק מהספירות שלהן כוללות גם רעש מקוד (למשל `w=24`).')
P('')
P('**החתימה של המערכת, ושתי מערכות הסימון ([הכרעת בעלים], `robot/06_LAWS_DEFINITIONS_S.md` שורות 38–39 ו-§1.1):**')
P('```')
P('𝓢 = ( T , r , {Ω_r} , {M1–M4} , {S1–S5} , A1 , Γ )')
P('  ≡ ( 𝒯 , r , {Ω_r} , {M1..M4} , {SH1..SH5} , AP1 , Θ )')
P('```')
P('')
P('## א. אינדקס: כל סמלי הבסיס')
P('')
P('| # | סמל | סוג | מופעים | קבצים | Claude | בעלים | צורות | שורות הגדרה | שורות ב-06 |')
P('|---|---|---|---|---|---|---|---|---|---|')
for i,k in enumerate(keys,1):
    v=voc[k]; P(f'| {i} | `{sym(k)}` | {KN[k[0]]} | {occ[k]:,} | {nf[k]} | {v.get("claude",0):,} | {v.get("owner",0):,} | {len(var[k])} | {len(defs.get(k,{})):,} | {len(in06(k))} |')
P('')
P('## ב. כל סמל: הצורות, ההגדרה ב-06 וכל שורות ההגדרה')
for i,k in enumerate(keys,1):
    P(''); P(f'### {i}. `{sym(k)}` ({KN[k[0]]})')
    P(f'- **מופעים:** {occ[k]:,}, ב-{nf[k]} קבצים.')
    P(f'- **ענפים:** {", ".join(br[k])}.')
    P('- **כל הצורות** (צורה × מספר מופעים): '+'; '.join(f'`{a}`×{b}' for a,b in sorted(var[k].items(),key=lambda t:-t[1])))
    r6=in06(k)
    if r6:
        P('- **שורות ב-06 שבהן הסמל פותח שורת טבלה:**')
        for ln,t in r6: P(f'  - 06:{ln}: {t}')
    d=defs.get(k,{})
    if d:
        P(f'- **כל שורות ההגדרה השונות ({len(d):,}):**')
        for t,(lab,ln,vv) in d.items(): P(f'  - `{lab}:{ln}`'+(' [בעלים]' if vv=='owner' else '')+f' — {t}')
open('ALL_TOKENS.md','w').write('\n'.join(L)+'\n')
print(len(L),'lines')
