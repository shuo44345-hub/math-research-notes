#!/usr/bin/env python3
"""Finite exact regressions, not a proof of Haiman's conjecture."""
from itertools import permutations, combinations
from functools import lru_cache
from math import factorial

@lru_cache(None)
def length(w):
    return sum(x > y for i, x in enumerate(w) for y in w[i+1:])

def inverse(w):
    return tuple(w.index(j)+1 for j in range(1,len(w)+1))

def rank(w,a,b):
    return sum(x <= a for x in w[:b])

def maximal(n,a,b,r):
    return (tuple(range(n,n-b+r,-1)) + tuple(range(a,a-r,-1))
            + tuple(range(n-b+r,a,-1)) + tuple(range(a-r,0,-1)))

def below(x,w):
    for b in range(1,len(w)+1):
        if any(u>v for u,v in zip(sorted(x[:b]),sorted(w[:b]))):
            return False
    return True

def pats(w,pat):
    for z in combinations(w,len(pat)):
        d={v:i+1 for i,v in enumerate(sorted(z))}
        if tuple(d[v] for v in z)==pat:
            return True
    return False

def swap(w,i):
    return w[:i]+(w[i+1],w[i])+w[i+2:]

def rep_checks():
    cases=comp=edges=0
    for n in range(2,8):
        ps=list(permutations(range(1,n+1)))
        for a in range(1,n):
            for b in range(a,n-a+1):
                for r in range(a+1):
                    w=maximal(n,a,b,r); L=n*(n-1)//2-r*(n-a-b+r)
                    assert len(w)==n and len(set(w))==n
                    assert rank(w,a,b)==r and length(w)==L
                    assert all(w[i]>w[i+1] for i in range(n-1) if i!=b-1)
                    v=inverse(w)
                    assert all(v[i]>v[i+1] for i in range(n-1) if i!=a-1)
                    cases+=1
                    if r<a:
                        assert below(maximal(n,a,b,r+1),w) and length(maximal(n,a,b,r+1))<L
                        edges+=1
                    for x in ps:
                        s=rank(x,a,b); comp+=1
                        assert below(x,w)==(s>=r)
                        if s==r: assert length(x)<=L and (length(x)<L or x==w)
                        if below(x,w) and x!=w:
                            assert 2*r*(s-r)<L-length(x)
    print(f"Maximal representatives: {cases}; exact Bruhat comparisons: {comp}; chain steps: {edges}")

# Exact polynomial tuples (ascending degree, trailing zeros removed).
def trim(a):
    a=list(a)
    while len(a)>1 and a[-1]==0: a.pop()
    return tuple(a)
def add(a,b,sign=1):
    c=[0]*max(len(a),len(b))
    for i,x in enumerate(a): c[i]+=x
    for i,x in enumerate(b): c[i]+=sign*x
    return trim(c)
def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                c[i+j]+=x*y
    return trim(c)
def shift(a,s):
    return (0,)*s+a if a!=(0,) else a
@lru_cache(None)
def gauss(n,k):
    if not 0<=k<=n: return (0,)
    if k==0 or k==n: return (1,)
    return add(gauss(n-1,k),shift(gauss(n-1,k-1),n-k))
@lru_cache(None)
def qfact(n):
    if not n: return (1,)
    return mul(qfact(n-1),(1,)*n)
def evaluation(a,q):
    x=0
    for c in reversed(a): x=x*q+c
    return x

def e_poly(n,b,r,i):
    if i>r: return (0,)
    t=b-r
    return shift(mul(gauss(b-i,t),gauss(n-r-i,t)),i*t)

def f_poly(n,a,b,r):
    return mul(mul(mul(qfact(a),qfact(b-a)),qfact(n-b)),gauss(b-r,a-r))

def su(a,L):
    assert len(a)<=L+1
    a=a+(0,)*(L+1-len(a))
    assert min(a)>=0 and a==a[::-1]
    assert all(a[i]<=a[i+1] for i in range(L//2))

def polynomial_checks():
    cases=diffs=full=0
    for n in range(2,17):
        for a in range(1,n):
            for b in range(a,n-a+1):
                for r in range(a+1):
                    L=n*(n-1)//2-r*(n-a-b+r)
                    t=b-r
                    f=f_poly(n,a,b,r)
                    assert len(f)-1+t*(n-t)==L
                    su(f,len(f)-1)
                    cases+=1
                    for i in range(n//2+1):
                        e=e_poly(n,b,r,i); ep=e_poly(n,b,r,i+1)
                        su(e,t*(n-t))
                        d=add(e,ep,-1)
                        su(d,t*(n-t)); diffs+=1
                        su(mul(f,d),L); full+=1
    print(f"Normalized cut triples through n=16: {cases}; Gaussian differences: {diffs}; full traces: {full}")

# Independent numeric Hecke action on induced trivial-parabolic modules.
# Minimal right coset representatives x with x([i])=S are indexed by S.
# Sorting a permutation to the identity by adjacent position swaps gives
# the generators in the order in which they act on column vectors.
def sorting_generators(w):
    w=list(w); out=[]
    for j in range(len(w)-1):
        for i in range(len(w)-1-j):
            if w[i]>w[i+1]:
                w[i],w[i+1]=w[i+1],w[i]; out.append(i)
    assert w==list(range(1,len(w)+1))
    return tuple(out)

def induced_traces(n,i,q,words):
    subsets=[frozenset(x) for x in combinations(range(n),i)]
    keys={x:k for k,x in enumerate(subsets)}
    m=len(subsets)
    rules=[]
    for j in range(n-1):
        rule=[]
        for S in subsets:
            if (j in S)==(j+1 in S):
                rule.append((keys[S],q,0))
            elif j in S:
                rule.append((keys[S^{j,j+1}],1,0))
            else:
                rule.append((keys[S^{j,j+1}],q,q-1))
        rules.append(rule)
    traces={}
    for w,word in words.items():
        # Dense rows of the matrix, transformed by each sparse generator.
        mat=[[int(j==k) for k in range(m)] for j in range(m)]
        for j in word:
            nextmat=[[0]*m for _ in range(m)]
            for v,(z,c,h) in enumerate(rules[j]):
                rv=mat[v]; rz=nextmat[z]
                for k in range(m): rz[k]+=c*rv[k]
                if h:
                    rz=nextmat[v]
                    for k in range(m): rz[k]+=h*rv[k]
            mat=nextmat
        traces[w]=sum(mat[k][k] for k in range(m))
    return traces

def trace_checks():
    checked=modules=0
    for n in range(2,7):
        words={w:sorting_generators(w) for w in permutations(range(1,n+1))}
        assert all(len(seq)==length(w) for w,seq in words.items())
        for q in (1,2,3):
            for i in range(n//2+1):
                tr=induced_traces(n,i,q,words); modules+=1
                for a in range(1,n):
                    for b in range(a,n-a+1):
                        # Collect actual Hecke traces by intersection size.
                        totals=[0]*(a+1)
                        for w,h in tr.items():
                            totals[rank(w,a,b)]+=h
                        for r in range(a+1):
                            got=sum(totals[s]*evaluation(gauss(s,r),q) for s in range(r,a+1))
                            # Induced trace equals sum of irreducibles j<=i.
                            expected=evaluation(f_poly(n,a,b,r),q)*sum(
                                evaluation(e_poly(n,b,r,j),q) for j in range(i+1))
                            assert got==expected,(n,q,a,b,r,i,got,expected)
                            checked+=1
    print(f"Direct Hecke induced modules through n=6, q=1,2,3: {modules}; exact trace comparisons: {checked}")

def examples():
    checked=descent=0
    for n in range(11,41):
        a,b,r=4,5,3
        w=maximal(n,a,b,r); v=inverse(w)
        assert pats(w,(4,2,3,1))
        for z,cut in ((w,b),(v,a)):
            assert cut>=3 and n-cut>=3
            for i in range(n-1):
                if z[i]>z[i+1]:
                    u=swap(z,i)
                    assert length(u)==length(z)-1
                    possible=[j for j in (i-1,i+1) if 0<=j<n-1 and j!=cut-1]
                    assert any(length(swap(u,j))==length(u)-1 and
                               swap(u,j)[i]>swap(u,j)[i+1] for j in possible)
                    descent+=1
        e2=e_poly(n,b,r,2); e3=e_poly(n,b,r,3)
        assert e2[:5]==(0,0,0,0,1) and e3[:7]==(0,0,0,0,0,0,1)
        su(mul(f_poly(n,a,b,r),add(e2,e3,-1)),length(w))
        checked+=1
    print(f"Unequal-cut singular examples n=11..40: {checked}; neighbor-cover witnesses: {descent}")

if __name__=="__main__":
    rep_checks()
    polynomial_checks()
    trace_checks()
    examples()
    print("PASS (finite exact regressions; the general theorem is proved in the note).")
