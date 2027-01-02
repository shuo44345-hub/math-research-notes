#!/usr/bin/env python3
"""Exact finite tests for the Destainville reset occupancy theorem."""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from math import comb, factorial


def secular(n,t):
    return t*sum((Fraction(comb(n,j),1)/(2*j-t)
                  for j in range(2,n+1,2)),Fraction(0))-1


@lru_cache(None)
def bracket(n):
    lo,hi = Fraction(0),Fraction(2)
    assert secular(n,lo)<0 and secular(n,hi)>=0
    if secular(n,hi)==0:
        return hi,hi
    for _ in range(100):
        x = (lo+hi)/2
        v = secular(n,x)
        if v<0:
            lo=x
        elif v>0:
            hi=x
        else:
            return x,x
    assert secular(n,lo)<0<secular(n,hi)
    return lo,hi


def leading_determinants(n,t):
    # For n(I-T_n)-tI. Positive off-diagonal products are
    # (n-j)(j+1) between weights j and j+1.
    old,d = Fraction(1),Fraction(n)-t
    out=[d]
    for j in range(1,n-1):
        old,d=d,(n-t)*d-(n-j)*(j+1)*old
        out.append(d)
    return out


def check_binary():
    prior=None
    exact=0
    for n in range(2,65):
        lo,hi=bracket(n)
        assert 0<lo<=hi<=2
        if lo==hi:
            assert secular(n,lo)==0
            ds=leading_determinants(n,lo)
            assert all(x>0 for x in ds[:-1]) and ds[-1]==0
            exact+=1
        else:
            assert all(x>0 for x in leading_determinants(n,lo))
            assert not all(x>0 for x in leading_determinants(n,hi))
        if prior is not None:
            assert hi<prior
        prior=lo
    assert bracket(2)==(Fraction(2),)*2
    assert bracket(3)==(Fraction(1),)*2
    print("Binary exact secular brackets and determinant tests: 63")
    print("Exact rational roots encountered:",exact)
    print("Strict binary monotonicity interval comparisons: 62")


def compositions(n,k,minimum):
    if k==1:
        if n>=minimum:
            yield (n,)
        return
    for a in range(minimum,n-minimum*(k-1)+1):
        for tail in compositions(n-a,k-1,minimum):
            yield (a,)+tail


def weight(x):
    den=1
    for a in x:
        den*=factorial(a)
    f=factorial(sum(x))
    assert f%den==0
    return f//den


def bareiss_positive_definite(B):
    # Symmetric integer matrix. Fraction-free elimination with leading
    # pivots: for a positive definite matrix all leading determinants
    # are positive. Stop at the first nonpositive one.
    size=len(B)
    old=1
    for k in range(size-1):
        pivot=B[k][k]
        if pivot<=0:
            return False
        for i in range(k+1,size):
            for j in range(i,size):
                v=B[i][j]*pivot-B[i][k]*B[k][j]
                q,r=divmod(v,old)
                assert r==0
                B[i][j]=B[j][i]=q
        old=pivot
    return B[-1][-1]>0


def support_checks():
    cases=[(n,k) for n in range(3,9) for k in range(3,n+1)]
    cases.append((9,6))
    dims=0
    for n,k in cases:
        t=comb(k,2)*bracket(n)[1]
        # An integer scalar multiple of W(D_{k,n}-tI), where W is
        # diagonal with multinomial weights. The rate-scaled occupancy
        # Dirichlet diagonal retains all n(k-1) possible moves.
        states=list(compositions(n,k,1))
        index={x:i for i,x in enumerate(states)}
        size=len(states)
        assert size==comb(n-1,k-1)
        M=[[0]*size for _ in range(size)]
        for i,x in enumerate(states):
            w=weight(x)
            M[i][i]=w*(n*(k-1)*t.denominator-t.numerator)
            for a in range(k):
                if x[a]==1:
                    continue
                for b in range(k):
                    if a==b:
                        continue
                    y=list(x)
                    y[a]-=1
                    y[b]+=1
                    M[i][index[tuple(y)]]=-w*x[a]*t.denominator
        assert all(M[i][j]==M[j][i] for i in range(size)
                   for j in range(size))
        assert bareiss_positive_definite(M),(n,k)
        dims+=size
    assert len(cases)==22 and dims==275
    print("Higher-support exact positive-definiteness blocks:",len(cases))
    print("Total tested higher-support block dimensions:",dims)


def support(x):
    return frozenset(i for i,a in enumerate(x) if a)


def transition_checks():
    # Construct whole-model sparse rows with common denominator
    # n*m*(m-1), then independently check their support blocks.
    pairs=[(m,n) for m in range(2,7) for n in range(2,8)]
    pairs.extend([(7,8),(8,7)])
    rows_checked=edges_checked=0
    for m,n in pairs:
        D=n*m*(m-1)
        condensed=[tuple(n if i==j else 0 for i in range(m))
                   for j in range(m)]
        for x in compositions(n,m,0):
            S=support(x)
            row=defaultdict(int)
            if len(S)==1:
                for y in condensed:
                    row[y]+=D//m
                assert dict(row)=={y:D//m for y in condensed}
            else:
                for a in S:
                    for b in range(m):
                        if a==b:
                            continue
                        if b not in S:
                            y=x
                        else:
                            ylist=list(x)
                            ylist[a]-=1
                            ylist[b]+=1
                            y=tuple(ylist)
                        row[y]+=m*x[a]
                assert all(support(y)<=S for y in row)
                inside={x:m*n*(m-len(S))} if m>len(S) else {}
                for a in S:
                    if x[a]==1:
                        continue
                    for b in S-{a}:
                        y=list(x)
                        y[a]-=1
                        y[b]+=1
                        inside[tuple(y)]=m*x[a]
                assert {y:v for y,v in row.items() if support(y)==S}==inside
            assert sum(row.values())==D
            assert all(v>0 and sum(y)==n for y,v in row.items())
            rows_checked+=1
            edges_checked+=len(row)
    print("Reset occupancy parameter pairs:",len(pairs))
    print("Complete sparse transition rows:",rows_checked)
    print("Nonzero transition entries:",edges_checked)


if __name__=="__main__":
    check_binary()
    support_checks()
    transition_checks()
    print("ALL EXACT CHECKS PASSED")
