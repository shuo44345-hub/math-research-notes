"""Exact coefficient consistency checks only; not an asymptotic proof."""
from math import gcd

def product(a,m,N):
    f=[1]+[0]*N
    for p in range(a,N+1,m):
        for n in range(p,N+1):
            f[n]+=f[n-p]  # (1-q^p)^(-1)
    for p in range(m-a,N+1,m):
        for n in range(p,N+1):
            f[n]-=f[n-p]  # (1+q^p)^(-1)
    return f

def logarithmic_recurrence(a,m,N):
    B=[0]*(N+1)
    for d in range(1,N+1):
        if d%m==a:
            for k in range(d,N+1,d):
                B[k]+=d
        elif d%m==m-a:
            for k in range(d,N+1,d):
                B[k]+=d*(-1 if k//d%2 else 1)
    f=[1]
    for n in range(1,N+1):
        v=sum(B[k]*f[n-k] for k in range(1,n+1))
        q,r=divmod(v,n)
        assert r==0
        f.append(q)
    return f

def negative_argument(a,m,N):
    # Expand G(-q) directly via parity of each original factor.
    f=[1]+[0]*N
    for p in range(a,N+1,m):
        s=-1 if p%2 else 1
        for n in range(p,N+1):
            f[n]+=s*f[n-p]
    for p in range(m-a,N+1,m):
        s=1 if p%2 else -1
        for n in range(p,N+1):
            f[n]+=s*f[n-p]
    return f

N=500
pairs=checks=0
for m in range(5,18):
    for a in range(1,(m+1)//2):
        if gcd(a,m)!=1:
            continue
        f=product(a,m,N)
        assert f==logarithmic_recurrence(a,m,N)
        assert [(-1 if n%2 else 1)*v for n,v in enumerate(f)]==negative_argument(a,m,N)
        pairs+=1
        checks+=2*(N+1)
        # Describe the tested tail only; do not claim it applies to all n.
        sign_tail=[((-1 if n%2 else 1) if a%2==0 else 1)*f[n]
                   for n in range(450,N+1)]
        print(f"m={m:2d} a={a:2d}: tested tail correct-sign positive "
              f"{sum(v>0 for v in sign_tail)}/{len(sign_tail)}; g({N})={f[N]}")
print(f"PASS: {pairs} parameter pairs; {checks} exact coefficient equalities.")
print("Finite checks corroborate algebra; no computation is used in the theorem.")
