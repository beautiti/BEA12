"""Exhaustive count of covering pairs of the componentwise lattice (Delta,<=) of 6-subsets of [37] (D__0023 claim 11,686,752)."""
import itertools as it, math
cov=sum(1 for x in it.combinations(range(1,38),6) for k in range(6) if x[k]+1<(x[k+1] if k<5 else 38))
print('C(37,6) =',math.comb(37,6),'| covering pairs =',cov,'| rank range 0..',6*31)
