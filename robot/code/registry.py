import json,re,collections
S=json.load(open('scan.json')); L=json.load(open('links.json'))
topic={};url={}
for o in L:
    k=(o['repo'],o['used'],o['path']); topic.setdefault(k,o['topic'][:90]); url.setdefault(k,o['url'])
# manual verdicts (verified by reading code/outputs) : path regex -> (codes, note)
V=[
 (r'system_report/code/04_data\.py|system_report/out/04_data\.json',"T1,T6","גרפי j/מחלקה/פאות ו-G_ρ על 1,748 מעברים רצופים, בלי חיתוך ב-7 גבולות הבלוק של AP1; ‏j ∈ {0..3} נובע מ-M4"),
 (r'5_dynamics_checks',"T1,T6","'מסלול פשוט' ו'אין גרף פונקציונלי' על 1,748 מעברים; נובע מייחודיות המצבים, לא ממבחן של Θ"),
 (r'master_synthesis/code/01_verify_S11|master_synthesis/out/01_verify',"T1","מעברים רצופים על כל S11 בלי חיתוך בלוקים"),
 (r'recompute_S11',"T1,T6,T7","phi = t mod 7 (שלישי = 2); אי-התרחבות L1 נבדקה על כל הזוגות, כלומר זהות של הקידוד"),
 (r'joint_check|joint_geometry',"T1,T3,T6,T7","β₀ = 1 לגרף המסלול (לפי AP1: 8 רכיבים); שבוע מעוגן לשלישי; שלישי = 0"),
 (r'A1_joint_state',"T1,T6,T7","P_1749 כשביל אחד; הקובץ עצמו מציין 'by construction'"),
 (r'X1_unified',"T3,T7","שעון שבועי v_k מעוגן לשלישי, לא לשבת (הגדרה 2.5)"),
 (r'system_identity/(identity|package)',"T1,T6,T7","trajectory graph b0 = 1; משטרי בסיס r1–r3 לפי שלישי = 0"),
 (r'A7_skew_product',"T3,T7,T4","שבועות מעוגנים לשלישי (assert anchor Tuesday); מחלקות r1–r3 לא לפי הגדרות 2.2/2.6"),
 (r'W2_weighted',"T3,T1","נקודה שבועית b_k מעוגנת לשלישי; מטריצות מעבר על כל הרצף"),
 (r'G2_h_structure',"T7","שלישי = 0, הפאזות {0,4} במקום {1,5}; עקבי פנימית, אבל לא ניתן להשוואה ישירה ל-titi2"),
 (r'A8[abc]_cloud',"T4","ענן 4,558 נקודות בסימפלקס משותף N ≥ 49, 'no regimes, no split': ערבוב Ω_r של משטרים שונים"),
 (r'limit/maps[34]/code/q_maps\.py|maps3/out/items/(Q5|Q9|B13)',"T1,T5","בתוך titi2: מטריצות מעבר לכל משטר בלי חיתוך בלוקים, ולכל רכיב בנפרד"),
 (r'angel33/claude/code/transition_matrices|angel33/claude/out/transition_matrices',"T1","מטריצות מעבר לכל משטר בלי חיתוך בלוקים"),
 (r'geometric_study/4_time_layer\.py',"T1","4 הבלוקים (437/437/437/438) הם בלוקי אימות לפי החלטת הבעלים (config.json, non_hereditary) ולא בלוקי זיכרון: תקין. המעברים עצמם כוללים את 7 מעברי האיפוס"),
 (r'4_time_layer_v[2-6]|time_layer_v[2-5]',"T1","§4.10: ‏L1–L4 (משפטים 7, 5.1, 3.8) וצמצומי Θ (חצי-מרחב, קונוס, הדרה). הקובץ עצמו קובע נכון ש-L1–L4 לא מצמצמים מועמדים. מחלקות המעבר כוללות את 7 מעברי האיפוס"),
 (r'investigation6/t_stage45|FULL_stage3',"T5,T4,T9","גרפי Rauzy חושבו (k=1,2) על הטלות x1..x6, בחלונות שחוצים בלוקים ומשטרים; הקישור ב-titi2 §19.8 מפנה ל-FULL_stage3.json, והתוצאה נמצאת ב-FULL_stage45.json"),
 (r'Tomi1/computations/c8_',"T2","מצבי איפוס: per_segment_reset או S11_reset (h ≥ 7); הגרסה per_segment לא כוללת את הפסקות AP1"),
 (r'Tomi2/computations/t2_c1',"OK","איפוס בכל h ≥ 7 ב-S11 (C003 = AP1, 8 בלוקים); תואם ל-titi2"),
 (r'limit/computations/05_mealy|07_reset_conflict|limit/computations/04_maps',"T2","בתוך titi2 (ריצה 1): הגדרת בלוק לפי 'משבצת ריקה', ולא h ≥ 7/14; ‏S5: 2 בלוקים ו-S7: 3, לעומת 1 ו-2 לפי AP1"),
 (r'run2/computations/06_hidden_state',"OK","בלוקים לפי AP1 (משטר + הפסקה); תואם"),
 (r'structural_checks',"T5","בדיקות לכל קואורדינטה x_k בנפרד; גרף ג'ונסון עצמו תקין"),
 (r'c6_main',"OK","מבחני שלילה לכל משטר ובתוך בלוקים (cuts); תואם למשפט הצמצום"),
 (r'T4_rerun/t4_|step1749_rebuild/T4_mealy',"T1","Mealy על כל עקבת S11 בלי איפוס בבלוקים (הגרסאות עם איפוס הן Tomi2)"),
 (r'11_transducer',"T1","מתמר בחלון נגרר על כל S11 בלי חיתוך בלוקים"),
 (r'1_hull_certificate|2_verify_certificate|hull_convS|verify_certificate|independent_check|aut_p128|02_polytope|cones\.py|04_cones|circular_shift|7_policy|6_layer_checks|c01_poly|s02_space|c03_promotion|i5_structures|c3_structure|recompute_and_correct',"STAT","גאומטריה או אלגברה סטטית של המרחב (לא דינמיקה): לא תלוי ב-AP1. תקין מבחינת המסגרת"),
]
rows=[];cnt=collections.Counter()
for r in S:
    k=(r['repo'],r['ref'],r['path']); codes,note='—','לא נבדק לעומק (סריקה מהירה בלבד)'
    for pat,c,n in V:
        if re.search(pat,r['path']): codes,note=c,n;break
    for c in codes.split(','): cnt[c]+=1
    br=r['ref'].replace('origin/','') if r['ref'].startswith('origin/') else r['ref'][:10]
    rows.append(dict(sec=','.join(r['secs']),topic=topic.get(k,'גרף ב-Mor99/Titi (מהמיפוי הקודם)'),repo=r['repo'],ref=br,path=r['path'],kind=r['kind'],lines=r['lines'],codes=codes,note=note,
        url=url.get(k,f"https://github.com/beautiti/{r['repo']}/blob/{r['ref'].replace('origin/','')}/{r['path']}")))
rows.sort(key=lambda x:(x['sec'],x['repo'],x['path']))
with open('../registry.tsv','w') as f:
    f.write('\t'.join(['section','topic','repo','ref','path','kind','lines','error_codes','note','url'])+'\n')
    for x in rows: f.write('\t'.join(str(x[c]) for c in ['sec','topic','repo','ref','path','kind','lines','codes','note','url'])+'\n')
json.dump(rows,open('registry.json','w'),ensure_ascii=False)
print(len(rows),cnt)
