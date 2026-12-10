"""05: Sigma_N. B = 999 permutations of the state index with the time axis fixed, for the full sequence (seed 20261121) and for each of the
4 blocks (seed 20261121 + 1 + block index). Output: 05_permutations.npz (arrays full, block0..block3) + their SHA-256 inside (key 'sha')."""
import os, json, hashlib
import numpy as np
OUT = os.environ["OUT"]; cfg = json.load(open(os.path.join(os.path.dirname(__file__), "../config_v5.json")))
B, SEED = cfg["Sigma_N"]["B"], cfg["Sigma_N"]["seed"]
N = sum(1 for _ in open(os.path.join(OUT, "01_states.csv"))) - 1
blocks = np.array_split(np.arange(N), 4); arrs = {}
r = np.random.default_rng(SEED); arrs["full"] = np.stack([r.permutation(N) for _ in range(B)]).astype(np.int32)
for i, b in enumerate(blocks):
    r = np.random.default_rng(SEED + 1 + i); arrs[f"block{i}"] = np.stack([r.permutation(len(b)) for _ in range(B)]).astype(np.int32)
sha = json.dumps({k: hashlib.sha256(v.tobytes()).hexdigest() for k, v in arrs.items()})
np.savez(os.path.join(OUT, "05_permutations.npz"), sha=np.array(sha), **arrs)
print("05 done")
