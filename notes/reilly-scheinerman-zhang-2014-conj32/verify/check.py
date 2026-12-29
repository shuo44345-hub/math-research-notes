#!/usr/bin/env python3
"""Exact small-order regression; not a premise of the asymptotic proof."""
from itertools import permutations, combinations
from collections import Counter, defaultdict
from math import comb, factorial, log
from fractions import Fraction

def distances(X,Z):
    n=len(X)
    result=[]
    for i in range(n):
        d=[n+1]*n
        d[i]=0
        queue=[i]
        for u in queue:
            for v in range(n):
                if u!=v and X[u]>Z[v] and d[v]==n+1:
                    d[v]=d[u]+1
                    queue.append(v)
        result.append(d)
    return result

total=0
for n in range(2,5):
    E=0
    good=Counter()
    no3=Counter()
    diam=Counter()
    for order in permutations(range(2*n)):
        # symbols 0..n-1=X labels; n..2n-1=Z labels
        pos=[0]*(2*n)
        for p,symbol in enumerate(order): pos[symbol]=p
        X,Z=pos[:n],pos[n:]
        a=min(range(n),key=X.__getitem__)
        b=max(range(n),key=Z.__getitem__)
        d=distances(X,Z)
        D=max(max(row) for row in d)
        strong=D<=n-1
        if a!=b and d[a][b]<=n-1:
            assert strong and D==d[a][b]
        extremal=order[0]>=n and order[-1]<n
        assert not strong or extremal
        if strong: diam[D]+=1
        if not extremal: continue
        E+=1
        A={i for i in range(n) if Z[i]<X[a]}
        B={i for i in range(n) if X[i]>Z[b]}
        C=not ((A|{b}) & (B|{a}))
        if C:
            r,l=len(A),len(B)
            assert len({a,b})==2 and a not in A|B and b not in A|B
            assert d[a][b]>=3
            good[r,l]+=1
            event=max(X[s] for s in A)<min(Z[t] for t in B)
            assert event==(d[a][b]>3)
            if event: no3[r,l]+=1
    assert Fraction(E,factorial(2*n))==Fraction(n,4*n-2)
    for (r,l),count in good.items():
        assert count==no3[r,l]*comb(r+l,r)
    total+=factorial(2*n)
    print(f"n={n}: endpoint orders={factorial(2*n)} E={E} strongly connected diameters={dict(sorted(diam.items()))} good-run buckets={dict(sorted(good.items()))} no-3={dict(sorted(no3.items()))}")
print("Exact labelled-order regressions:",total)

wordtotal=0
for n in range(2,10):
    counts=Counter()
    # E: first type Z and last type X. Choose interior Z positions.
    for zpos in combinations(range(2*n-2),n-1):
        zset=set(zpos)
        w=[1]+[int(i in zset) for i in range(2*n-2)]+[0]
        r=w.index(0)
        l=list(reversed(w)).index(1)
        counts[r,l]+=1
    denominator=comb(2*n-2,n-1)
    assert sum(counts.values())==denominator
    for (r,l),count in counts.items():
        if r==n or l==n: assert (r,l,count)==(n,n,1)
        else: assert count==comb(2*n-r-l-2,n-r-1)
    for u in range(n+1):
        assert Fraction(sum(v for (r,l),v in counts.items() if r>u),denominator)<=Fraction(1,2**u)
        assert Fraction(sum(v for (r,l),v in counts.items() if l>u),denominator)<=Fraction(1,2**u)
    wordtotal+=denominator
print("Exact conditioned endpoint-type words:",wordtotal)
def layer(m):
    return sum((Fraction(1,2**m*comb(m,r)) for r in range(1,m)),Fraction())
assert sum((layer(m) for m in range(2,5)),Fraction())==Fraction(1,4)
partial=sum((layer(m) for m in range(2,61)),Fraction())
# Tail bounded by sum_{m>60} (m-1)/2^m =61/2^60.
tail=Fraction(61,2**60)
q=(8*log(2)-3)/9
assert abs(float(partial)-q)<1e-15
print("Positive series first three layers:",sum((layer(m) for m in range(2,5)),Fraction()))
print("Rational-series check through run total 60:",f"{float(partial):.12f}", "tail upper",float(tail))
print("Correct probability diameter 4:",f"{q:.12f}")
print("Correct probability diameter 3:",f"{1-q:.12f}")
print("PASS")
