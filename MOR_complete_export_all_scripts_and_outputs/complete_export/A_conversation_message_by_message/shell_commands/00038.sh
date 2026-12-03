# 
# timestamp: 2026-11-13T18:29:45.110Z
sed -i 's/    summary\[nm\] = dict(rejected_after_holm=res\["O2_rejected_after_holm"\], permutations=int(B))/    summary[nm] = dict(rejected_after_holm=res["O2_rejected_after_holm"], permutations=int(B), min_p_below_first_holm_threshold=res["O2_min_p_below_first_holm_threshold"])/' i3_selftest.py && grep -n "summary\[nm\]" i3_selftest.py && python3 - <<'EOF'
p="i3_render.py"; s=open(p).read()
s=s.replace('w("| סדר מבחן | מה נבנה | מבחנים שנדחו אחרי Holm | ערבובים |")\nw("|---|---|---|---|")','w("| סדר מבחן | מה נבנה | מבחנים שנדחו אחרי Holm | ערבובים | אפשר לדחות מבחן במספר הערבובים הזה |")\nw("|---|---|---|---|---|")')
s=s.replace("| {T(k + '.permutations')} |\")","| {T(k + '.permutations')} | {T(k + '.min_p_below_first_holm_threshold')} |\")")
open(p,"w").write(s)
EOF
python3 -I i3_order.py results 20 >/dev/null && timeout 600 python3 -I i3_selftest.py results 20 >/dev/null && python3 -I i3_render.py results results/report_marked.md --mark && python3 -I i3_check.py results results/report_marked.md
