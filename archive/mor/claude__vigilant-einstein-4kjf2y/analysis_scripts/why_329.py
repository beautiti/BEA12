import csv,sys
from math import comb
R=[tuple(int(r[c]) for c in ['Q','W','E','R','T','Y','ABC']) for r in csv.DictReader(open(sys.argv[1]))]
n=len(R); N=16273488
z=[7*sum(comb(r[k]-1,k+1) for k in range(6))+r[6]-1 for r in R]
f={z[i]:z[i+1] for i in range(n-1)}; dz=[z[i+1]-z[i] for i in range(n-1)]
print('1 f: z_328 =',z[-1],'in domain of f:',z[-1] in f,'| domain size',len(f))
# invariants hold on every point of D -> count points of D passing all invariants
print('2 invariants: points of D passing all of them =',N,'(they hold for every 6-set: sum gaps 36, slack 31, 703, 228, z mod 7)')
land=sorted({z[-1]+d for d in dz if 0<=z[-1]+d<N})
print('3 dz: applying each of the 327 observed dz to z_328 -> distinct valid targets:',len(land))
# forward test: each rule built from rows 1..i only, predict row i+1
hits_f=sum(1 for i in range(1,n-1) if z[i] in {z[j] for j in range(i)})   # f known at z_i only if z_i seen before
hits_rep=sum(1 for i in range(1,n-1) if z[i]+dz[i-1]==z[i+1])
hits_mean=sum(1 for i in range(2,n-1) if z[i]+round(sum(dz[:i])/i)==z[i+1])
def fit(i):
    xs,ys=z[:i],dz[:i]; mx=sum(xs)/i; my=sum(ys)/i
    b=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/sum((x-mx)**2 for x in xs); return my-b*mx,b
hits_reg=0; err=[]
for i in range(3,n-1):
    a,b=fit(i); p=round(z[i]+a+b*z[i]); hits_reg+=p==z[i+1]; err.append(abs(p-z[i+1]))
print('4 forward test (rule from rows 1..i, predict row i+1):')
print('   f lookup available at z_i (z_i seen before):',hits_f,'of',n-2)
print('   repeat previous dz:',hits_rep,'of',n-2)
print('   mean dz so far:',hits_mean,'of',n-3)
print('   linear dz = a + b*z_i (uses r=-0.698):',hits_reg,'of',len(err),'| median |error| =',sorted(err)[len(err)//2])
print('5 order: next row index = 329 (known); row index carries no coordinate values')
