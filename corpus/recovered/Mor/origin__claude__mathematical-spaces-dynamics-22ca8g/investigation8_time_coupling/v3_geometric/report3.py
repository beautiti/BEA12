"""REPORT_v3.md — pure geometric / algebraic / combinatorial report. Exact values (Fractions) recomputed from the data;
Sigma_N range status from outputs/FULL/results.json.  No probabilistic quantity appears."""
import sys, json, pathlib, os
from fractions import Fraction as Fr
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
import numpy as np
from scipy.spatial import ConvexHull
import lib, geo

os.chdir(HERE.parent)
cfg = lib.load_cfg("config.json"); D = lib.load_data(cfg); P = lib.load_P(cfg); GV = lib.graph_apsp(79, P["E"])
CERT = json.load(open("p128/certificate.json"))
R = json.load(open(HERE / "outputs/FULL/results.json"))
O = geo.build(D["X"], D["C"], D["t"], P, GV, cfg)
N = O["n"]; m, j, f, T, nF, d = O["m"], O["j"], O["f"], O["T"], O["nF"], O["d"]
phi, h = O["phi"], O["h"]; v = np.diff(m, axis=0)
L1 = np.abs(v).sum(1); L2sq = (v * v).sum(1); Li = np.abs(v).max(1)
du = np.diff(O["u"], axis=0); rho = np.sqrt(L2sq) / np.sqrt((du * du).sum(1))
dP = O["Dp"][np.arange(N - 1), np.arange(1, N)]; dT = O["Dt"][np.arange(N - 1), np.arange(1, N)]
L = []; w = L.append
fr = lambda a, b: str(Fr(int(a), int(b)))
def dist(a): u, c = np.unique(a, return_counts=True); return "{" + ", ".join(f"{x}:{y}" for x, y in zip(u.tolist(), c.tolist())) + "}"
ST = {"inside": "בתוך", "above": "מעל", "below": "מתחת", "degenerate": "מנוון"}

w("# חקירה 8, גרסה 3: מחקר גיאומטרי, אלגברי וקומבינטורי טהור\n")
w(f"S11: ‏N = {N}, מ־{D['dates'][0]} עד {D['dates'][-1]}. כל הערכים מדויקים: שלמים או שברים. מספרים ממשיים מופיעים רק בגדלים עם שורש, כלומר ב־‖·‖₂, בקוסינוס וב־ρ. "
  f"אין בדוח שום גודל הסתברותי. SHA-256 של המפרט: `{R['meta']['spec_sha256'][:16]}…`.\n")

w("## הכרעה\n")
w(f"**{R['verdict']}**\n")
w("‏Σ_N הוא B = 999 תמורות של אינדקס המצבים, כשציר הזמנים קבוע. ‏seed = 20261121, ו־seed + 1 בחצאים. "
  "כל גודל נבדק מול התחום [min, max] של 999 ערכי Σ_N שלו. "
  "**סטייה עקבית** פירושה שהגודל יוצא מהתחום בכל הנתונים, וגם בכל אחד משני החצאים, באותו כיוון. "
  "(זו ההגדרה האופרציונלית שלי ל\"התאמה עקבית\" מסעיף 4.)\n")
w("| רכיב | יש סטייה עקבית? | הגדלים |"); w("|---|---|---|")
for c, lst in R["consistent_deviations"].items():
    w(f"| {c} | {'כן' if lst else 'לא'} | {', '.join(f'`{x}`' for x in lst) if lst else '—'} |")
w("\n**ספירת מצבי הגדלים:**\n")
w("| קבוצת נתונים | בתוך | מעל | מתחת | מנוון | נקודות עקומה: בתוך / מעל / מתחת |"); w("|---|---|---|---|---|---|")
for k, c in R["counts"].items():
    w(f"| {k} | {c['inside']} | {c['above']} | {c['below']} | {c['degenerate']} | {c['curve_points_inside']} / {c['curve_points_above']} / {c['curve_points_below']} |")
w("\nגדלים מנוונים, כלומר כאלה ש־Σ_N לא משנה, אינם נכנסים להכרעה. הרשימה המלאה של כל הגדלים ומצבם נמצאת ב־`outputs/FULL/results.json`.\n")
off = [(k, x) for k, x in R["results"]["full"]["quantities"].items() if x["status"] in ("above", "below")]
if off:
    w("**גדלים שיוצאים מהתחום בכל הנתונים, עם מצבם בכל אחד מהחצאים:**\n")
    w("| גודל | נצפה | [min, max] של Σ_N | חצי ראשון | חצי שני |"); w("|---|---|---|---|---|")
    for k, x in off:
        s1 = R["results"]["half1"]["quantities"].get(k, {}).get("status", "—"); s2 = R["results"]["half2"]["quantities"].get(k, {}).get("status", "—")
        w(f"| `{k}` | {x['observed']:g} | [{x['min']:g}, {x['max']:g}] | {ST.get(s1, s1)} | {ST.get(s2, s2)} |")
    w("")

w("## 1. האובייקטים\n")
w("- ‏**Φ(x, C):** ‏y הוא הסידור הממוין של x ∪ {C}. אז m₀ = y₀ − 1, ‏m_i = y_i − y_{i−1} עבור i = 1..6, ו־m₇ = 37 − y₆.")
w(f"- ‏**Ψ = (Φ, j)**, כאשר j = #{{k : x_k < C}}. ההעתקה חד־חד־ערכית על D, שגודלו |D| = {CERT['N_D']:,}. ‏**π(m, j) = m**, ולכן π∘Ψ = Φ, ו־f(m) = |π⁻¹(m)|.")
w(f"- ‏**P₁₂₈ = conv(Φ(D))**, עם תעודה מדויקת:")
w(f"  - {CERT['n_facets']} פאות, {CERT['n_candidates']} קודקודים ו־{CERT['n_edges']} צלעות. וקטור f: {CERT['f_vector']}, ומאפיין אוילר {CERT['euler_characteristic']}.")
w(f"  - טריאנגולציית משיכה (pulling) בסדר לקסיקוגרפי נותנת {CERT['n_simplices_pulling_lex']:,} סימפלקסים. הנפח המדויק 7!·Vol = {CERT['sum_normalized_volume_7!Vol']:,}.")
w(f"  - ‏**S = P₁₂₈ ∩ Λ**: בפוליטופ יש בדיוק {CERT['lattice_points_P_cap_Lambda']:,} נקודות סריג, וכולן מצבים.")
w("- **תאי ה־PL:** על התא j, ההעתקה Φ אפינית: ‏m = A_j·u + c, כאשר u = (x₁..x₆, C).")
w("- **מיפוי לשלד:**")
w("  - ‏d_P: מרחק בגרף 465 הצלעות בין הפאות המינימליות של P₁₂₈. זה לא תלוי בטריאנגולציה.")
w("  - ‏d_T: מרחק בין הפאות הנושאות בטריאנגולציה עם 2,915 הסימפלקסים.")
w("- **‏ρ_n:** ‏‖Δm‖₂ / ‖Δu‖₂.\n")

w("## 2. ציר הזמן: הלוח φ_n × h_{n+1}\n")
hv = R["descriptive"]["h_values"]
w("| φ \\ h | " + " | ".join(map(str, hv)) + " |"); w("|" + "---|" * (len(hv) + 1))
for a, row in enumerate(R["descriptive"]["phi_x_h"]): w(f"| {a} | " + " | ".join(map(str, row)) + " |")
w("\nבלוח רואים ש־φ ו־h כמעט קובעים זה את זה. לכן ההפרדה נעשית בשתי שכבות בלבד:")
w("- השכבה h = 2, שבה φ ∈ {0, 3, 5}. מכאן הרכיב PHI_IN_H2.")
w("- השכבה φ = 5, שבה h ∈ {2, 4}. מכאן הרכיב H_IN_PHI5.\n")

w("## 3.א פאות, ממדים, ‏conv(E_φ), בריצנטר ואינרציה\n")
w(f"- התפלגות |T(m_n)| בכל הנתונים: {dist(nF)}. התפלגות ממד הפאה המינימלית d(m_n): {dist(d)}.")
w(f"- פנים: {(nF == 0).sum()}. שפה: {(nF >= 1).sum()}. שפה פנימית (C ∈ x): {O['inner'].sum()}. כל נקודות השפה הפנימית נמצאות על שפת P₁₂₈: {bool(np.all(nF[O['inner'] == 1] >= 1))}.\n")
w("| φ | n | ממוצע \\|T\\| | התפלגות d | פאות שנוגעים בהן | קודקודי conv(E_φ) | vol(conv E_φ)/vol(P) | קודקודי P ב־E_φ | האוסדורף L1(V_P, E_φ) | עקבת האינרציה |")
w("|---|---|---|---|---|---|---|---|---|---|")
for g in range(7):
    wg = phi == g; ng = int(wg.sum())
    if not ng: continue
    Mg = m[wg]; q = R["results"]["full"]["quantities"]
    vol = q.get(f"PHI_HULL: phi={g} 7!vol conv(E_phi)", {}).get("observed", 0)
    tr = Fr(int(ng * (Mg * Mg).sum() - (Mg.sum(0) ** 2).sum()), ng * ng)
    w(f"| {g} | {ng} | {fr(nF[wg].sum(), ng)} | {dist(d[wg])} | {int(T[wg].any(0).sum())} | {q.get(f'PHI_HULL: phi={g} #vertices conv(E_phi)', {}).get('observed', '—')} | "
      f"{Fr(int(vol), CERT['sum_normalized_volume_7!Vol'])} ≈ {vol / CERT['sum_normalized_volume_7!Vol']:.4f} | {q[f'PHI_HULL: phi={g} #P-vertices in E_phi']['observed']} | "
      f"{q[f'PHI_HULL: phi={g} Hausdorff_L1(V_P, E_phi)']['observed']} | {tr} ≈ {float(tr):.3f} |")
w("\n**בריצנטרים מדויקים m̄_φ** (הקואורדינטות m₀..m₇):\n")
for g in range(7):
    wg = phi == g
    if wg.sum(): w(f"- φ = {g}: (" + ", ".join(str(Fr(int(x), int(wg.sum()))) for x in m[wg].sum(0)) + ")")
w(f"- כל הנתונים: (" + ", ".join(str(Fr(int(x), N)) for x in m.sum(0)) + ")\n")
w("**מעברי שפה ופנים לאורך n** (0 = פנים, 1 = שפה):\n")
for nm, s_ in [("שפה", O["bnd"]), ("שפה פנימית", O["inner"])]:
    r, mx = geo.runs(s_)
    w(f"- {nm}: 00 = {int(((s_[:-1] == 0) & (s_[1:] == 0)).sum())}, 01 = {int(((s_[:-1] == 0) & (s_[1:] == 1)).sum())}, 10 = {int(((s_[:-1] == 1) & (s_[1:] == 0)).sum())}, "
      f"11 = {int(((s_[:-1] == 1) & (s_[1:] == 1)).sum())}. מספר הרצפים: {r}, והרצף הארוך ביותר: {mx}.")
w("")

w("## 3.ב נורמות צעד ב־V₀, כיוונים, ‏D₁ ושלד\n")
w("| h | n | ‖v‖₁: התפלגות מדויקת | ממוצע ‖v‖₁ | ממוצע ‖v‖₂² | ממוצע ‖v‖∞ | ‖v‖∞: התפלגות | ‏d_P | ‏d_T | ממוצע ρ |"); w("|---|---|---|---|---|---|---|---|---|---|")
groups = [(str(x), h == x) for x in sorted(set(h.tolist())) if x < 7] + [("≥7", h >= 7)]
for lab, wg in groups:
    n_ = int(wg.sum())
    w(f"| {lab} | {n_} | {dist(L1[wg])} | {fr(L1[wg].sum(), n_)} | {fr(L2sq[wg].sum(), n_)} | {fr(Li[wg].sum(), n_)} | {dist(Li[wg])} | {dist(dP[wg])} | {dist(dT[wg])} | {rho[wg].mean():.4f} |")
a3, a4, a7 = h == 3, h == 4, h >= 7; a34 = a3 | a4
w("\n**השוואה ישירה (שברים מדויקים):**\n")
for nm, arr in [("‖v‖₁", L1), ("‖v‖₂²", L2sq), ("‖v‖∞", Li)]:
    w(f"- {nm}: ממוצע(h = 4) − ממוצע(h = 3) = {Fr(int(arr[a4].sum()), int(a4.sum())) - Fr(int(arr[a3].sum()), int(a3.sum()))}. "
      f"ממוצע(h ≥ 7) − ממוצע(h ∈ {{3, 4}}) = {Fr(int(arr[a7].sum()), int(a7.sum())) - Fr(int(arr[a34].sum()), int(a34.sum()))}.")
w(f"- בצעדים עם h ≥ 7: ‏‖v‖₁ = {L1[a7].tolist()}, ‏‖v‖₂² = {L2sq[a7].tolist()}, ו־‖v‖∞ = {Li[a7].tolist()}.\n")
cur = R["results"]["full"]["curves"]
def curve_line(name, axis, denom_fn, label):
    c = cur[name]; vals = c["observed"]
    outs = [(int(axis[i]), ST[s]) for i, s in enumerate(c["status"]) if s in ("above", "below")]
    w(f"- **{label}:** הערכים בעשר הנקודות הראשונות: {[round(vals[i] / denom_fn(i), 3) for i in range(min(10, len(vals)))]}. "
      f"נקודות מחוץ לתחום Σ_N (מתוך {len(vals)}): {outs if outs else 'אין'}.")
npairs_dt = np.bincount(O["bi"], minlength=O["ndt"]); npairs_dtv = np.bincount(O["biv"], minlength=O["ndtv"])
curve_line("H: D1(dt)*npairs", O["dtkeep"], lambda i: npairs_dt[i], "D₁(Δt), עבור Δt = " + str(O["dtkeep"][:10].tolist()))
curve_line("H: sum cos(dt)", O["dtkeepv"], lambda i: npairs_dtv[i], "ממוצע cos(v_n, v_n′) לפי Δt")
curve_line("TRANS: D1(k)*npairs", np.arange(1, 31), lambda i: N - (i + 1), "D₁(Δn = k), עבור k = 1..10")
curve_line("TRANS: sum cos(k)", np.arange(1, 31), lambda i: N - 1 - (i + 1), "ממוצע cos(v_n, v_{n+k}), עבור k = 1..10")
w(f"- התפלגות d_P לאורך כל המסלול: {dist(dP)}. התפלגות d_T: {dist(dT)}.\n")

w("## 3.ג תאי ההכנסה j, יחס הכיווץ ρ, וסיבים f\n")
w(f"- התפלגות j: {dist(j)}. מתקיים j ≤ 3, כי C ≤ 7.")
w("- **התפלגות j לפי φ:** " + "; ".join(f"φ = {g}: {dist(j[phi == g])}" for g in range(7) if (phi == g).any()))
w("- **מטריצות המעבר j_n → j_{n+1} לכל h** (שורה j_n, עמודה j_{n+1}, ערכים 0..3):")
for lab, wg in groups:
    M_ = [[int(((j[:-1] == a) & (j[1:] == c) & wg).sum()) for c in range(4)] for a in range(4)]
    w(f"  - h = {lab}: {M_}")
sv = {c: np.linalg.svd(lib.cell_matrix(c).astype(float), compute_uv=False) for c in range(4)}
w("- **‏ρ לפי המעבר (j_n, j_{n+1}):** " + "; ".join(f"{a}→{c}: n = {int(((j[:-1] == a) & (j[1:] == c)).sum())}, ממוצע {rho[(j[:-1] == a) & (j[1:] == c)].mean():.4f}"
                                                      for a in range(4) for c in range(4) if ((j[:-1] == a) & (j[1:] == c)).any()))
w("- **ערכים סינגולריים של A_j:** " + "; ".join(f"j = {c}: [{sv[c].min():.4f}, {sv[c].max():.4f}]" for c in range(4))
  + ". במעבר בתוך אותו תא, ρ חסום בין הערך הסינגולרי הקטן לגדול. זה משפט.")
w(f"- **סיבים:** התפלגות f: {dist(f)}.")
w(f"  - אם C ∈ x אז f = 1. זה משפט, ובנתונים זה מתקיים ב־{R['descriptive']['f1_C_in_x'][0]} מתוך {R['descriptive']['f1_C_in_x'][1]} המצבים. ההשוואה בצד הזה מנוונת.")
w(f"  - אם C ∉ x: ‏f = 1 ב־{int(((f == 1) & (O['inner'] == 0)).sum())} מתוך {int((O['inner'] == 0).sum())} המצבים.")
w("- **‏f_{n+1} בהינתן f_n ו־φ_n** (שורה f_n, עמודה f_{n+1}, ערכים 1..5):")
for g in range(7):
    wg = phi[:-1] == g
    if wg.any(): w(f"  - φ = {g}: {[[int(((f[:-1] == a) & (f[1:] == c) & wg).sum()) for c in range(1, 6)] for a in range(1, 6)]}")
w("")
w("## 4. רשימת התמיכה של Θ\n")
q = R["results"]["full"]["quantities"]
for k in q:
    if "Sup" in k or "contexts" in k: w(f"- `{k}`: {q[k]['observed']}. בתחום Σ_N [{q[k]['min']:g}, {q[k]['max']:g}], ולכן {ST[q[k]['status']]}.")
w("")
w("## 5. סתירה במפרט, מסומנת ולא מוכרעת\n")
w("במרחב של מקרה ג', M = ℤ₇ × P₁₂₈ × {0..6}, אין רכיב h. לעומת זאת, סעיף 4 מייחס לתלות ב־h קטגוריה משלה. "
  "אם יימצא צימוד, אי־אפשר יהיה להבחין מתוך הנתונים בין ניסוח ב' לניסוח ג'. ההחלטה איך לטפל בזה שלך.\n")
w("## 6. שחזור\n```\ncd investigation8_time_coupling && python3 -I p128.py && python3 -I tests.py\ncd v3_geometric && python3 -I run3.py --subset 150 && python3 -I run3.py && python3 -I report3.py\n```")
open(HERE / "REPORT_v3.md", "w").write("\n".join(L) + "\n")
print("REPORT_v3.md written")
