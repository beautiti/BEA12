# 
# timestamp: 2026-11-13T18:59:07.649Z
python3 - <<'EOF'
p="i3_order2.py"; s=open(p).read()
old=s[s.index("rng = np.random.default_rng(SEED); PERM"):s.index("# (2) omnibus per family + Holm")]
new='''# two passes over the SAME permutations (same seed): pass 1 -> permutation mean and sd of every statistic;
# pass 2 -> per permutation: max |z| over all statistics (maxT) and the omnibus sum of z^2 of every family
t0 = time.time(); S1 = np.zeros(NS); S2 = np.zeros(NS); rng = np.random.default_rng(SEED)
for b in range(B):
    v = np.concatenate(stats(rng.permutation(n))); S1 += v; S2 += v * v
    if (b + 1) % 2000 == 0: print(f"  pass 1: {b + 1} ({time.time() - t0:.0f}s)", flush=True)
mu = S1 / B; sd = np.sqrt(np.maximum(S2 - B * mu * mu, 0) / (B - 1))
ok = sd > 1e-9 * np.maximum(1, np.abs(mu)); put("V1_statistics_with_zero_permutation_variance_excluded", int((~ok).sum()))
zobs = np.zeros(NS); zobs[ok] = (obs[ok] - mu[ok]) / sd[ok]
maxperm = np.empty(B); QP = np.empty((B, len(fam_names))); rng = np.random.default_rng(SEED)
for b in range(B):
    v = np.concatenate(stats(rng.permutation(n))); z = np.zeros(NS); z[ok] = (v[ok] - mu[ok]) / sd[ok]
    maxperm[b] = np.abs(z).max(); z2 = z * z
    QP[b] = [z2[bounds[i]:bounds[i + 1]].sum() for i in range(len(fam_names))]
    if (b + 1) % 2000 == 0: print(f"  pass 2: {b + 1} ({time.time() - t0:.0f}s)", flush=True)
# (1) Westfall-Young maxT
adj = np.array([(1 + int((maxperm >= abs(z) - 1e-9).sum())) / (B + 1) for z in zobs])
'''
s=s.replace(old,new)
s=s.replace('''    q_obs = float((zobs[a:b_][okf] ** 2).sum()); q_perm = (Z[:, a:b_][:, okf].astype(np.float64) ** 2).sum(1)''','''    q_obs = float((zobs[a:b_] ** 2).sum()); q_perm = QP[:, i]''')
open(p,"w").write(s)
EOF
time python3 -I i3_order2.py results 200 order2_test.json 2>&1 | tail -5; rm -f results/order2_test.json
