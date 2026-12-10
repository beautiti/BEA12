def bm(s,p):
    C=[1];B=[1];L=0;m=1;b=1
    for n in range(len(s)):
        d=s[n]
        for i in range(1,L+1): d=(d+C[i]*s[n-i])%p
        if d==0: m+=1; continue
        T=C[:]; coef=d*pow(b,p-2,p)%p
        C=C+[0]*(len(B)+m-len(C))
        for i in range(len(B)): C[i+m]=(C[i+m]-coef*B[i])%p
        if 2*L<=n: L=n+1-L; B=T; b=d; m=1
        else: m+=1
    return L
