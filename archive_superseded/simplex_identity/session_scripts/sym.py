import itertools, random
def in_S_m(m):
    if m[0] > 6: return False
    z=[t for t in range(1,7) if m[t]==0]
    if len(z)>1: return False
    return not z or sum(m[:z[0]])<=6
random.seed(0); S=[]
for y in itertools.combinations_with_replacement(range(1,38),7):
    m=(y[0]-1,)+tuple(y[t+1]-y[t] for t in range(6))+(37-y[6],)
    if in_S_m(m): S.append(m)
smp=random.sample(S,3000)
surv=[p for p in itertools.permutations(range(8)) if all(in_S_m(tuple(m[p[t]] for t in range(8))) for m in smp)]
print("survivors:",surv)
for p in surv:
    bad=sum(1 for m in S if not in_S_m(tuple(m[p[t]] for t in range(8))))
    print(p,"maps S into S on all",len(S),"points:",bad==0,"(violations %d)"%bad)
