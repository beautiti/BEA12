# Add remaining unit tests and run
# timestamp: 2026-11-14T09:25:38.262Z
python3 - <<'EOF'
p='tests.py'; s=open(p).read()
s=s.replace('print(f"ALL {len(R)} UNIT TESTS PASSED")','''# ---------------- items checked on a small planted dataset (real dates of the first 120 S11 records)
base = load("S11"); m = 120
def mk(X, A): return dict(dataset="T", dates=base["dates"][:m], d=base["d"][:m], X=np.sort(np.array(X), axis=1), Abc=np.array(A), ids=list(range(m)), n=m, N=37, Amax=7, rows_reordered=0)
X0 = base["X"][:m].tolist(); A0 = base["Abc"][:m].tolist(); Cm = clocks(mk(X0, A0))
A1 = [((dt.month * 5) % 7) + 1 for dt in base["dates"][:m]]
g_month = rule_gain(np.array(A1) - 1, Cm["month"], 7)
check("2.9 Abc = f(month): the month context gains", g_month > 0)
X1 = [list(X0[0])]
for t in range(1, m): X1.append(sorted(((5 * (u - 1) + 11) % 37) + 1 for u in X1[-1]))
r5, _ = s37.i5_1(mk(X1, A0)); check("5.1 planted g = (5, 11) on every step: found with exact images", r5["all_steps"]["a"] == 5 and r5["all_steps"]["b"] == 11 and r5["all_steps"]["exact_images"] == m - 1)
B = membership(np.array(X1), 37).astype(np.float32); Bg = np.zeros_like(B); Bg[:, s37.agl_perm(5, 11)] = B
loop = sum(1 for t in range(m - 1) if len(set(((5 * (u - 1) + 11) % 37) + 1 for u in X1[t]) & set(X1[t + 1])) == 6)
check("3.3b/5.1 group action by permuted membership = per-pair loop", loop == int((np.rint(Bg[:-1] * B[1:]).sum(1) == 6).sum()))
X2 = [list(X0[0])]
for t in range(1, m): X2.append(sorted(((u % 37) + 1) for u in X2[-1]))
r52, _ = s37.i5_2(mk(X2, A0)); check("5.2 planted shift rule: the radius-1 automaton gains", r52["r1"]["raw_gain"] > 0)
f = {(a_, s_): rng.randrange(1, 8) for a_ in range(1, 8) for s_ in range(7)}; A3 = [A0[0]]
for t in range(1, m): A3.append(f[(A3[-1], int(Cm["C3_slot"][t]))])
r35, _ = s37.i3_5(mk(X0, A3)); check("3.5 planted Abc(next) = F(Abc(prev), slot): skew context beats prev-only", r35["by_projection"]["Abc"]["best_context"] == "slot" and float(r35["by_projection"]["Abc"]["best_over_prev_only_3dp"]) > 0)
f2 = {(a_, b_): rng.randrange(1, 8) for a_ in range(1, 8) for b_ in range(1, 8)}; A4 = A0[:2]
for t in range(2, m): A4.append(f2[(A4[-1], A4[-2])])
r36, _ = s37.i3_6(mk(X0, A4)); check("3.6 planted memory-2 rule: C2 with k = 2 gains more than k = 1", float(r36["by_projection"]["Abc"]["all_3dp"]["C2_k2"]) > float(r36["by_projection"]["Abc"]["all_3dp"]["C2_k1"]))
r71, _ = s37.i7_1(mk(X0, A0)); w = Cm["C3_week"]; same = sum(1 for i in range(m) for j in range(i + 1, m) if w[i] == w[j])
check("7.1 number of same-week pairs = loop", r71["same_week:all"]["pairs"] == same)
r72, _ = s37.i7_2(mk(X0, A0)); wk = collections.defaultdict(list)
for i in range(m): wk[int(w[i])].append(i)
dj = sum(1 for g_ in wk.values() if len(g_) >= 2 and all(not set(X0[a_]) & set(X0[b_]) for a_, b_ in itertools.combinations(g_, 2)))
check("7.2 weeks with pairwise disjoint records = loop", r72["weeks_pairwise_disjoint"] == dj)
print(f"ALL {len(R)} UNIT TESTS PASSED")''')
s=s.replace("import numpy as np\nfrom math import comb, factorial","import numpy as np, collections\nfrom math import comb, factorial")
open(p,'w').write(s)
EOF
timeout 1500 python3 -I tests.py 2>&1 | tail -12
