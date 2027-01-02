#!/usr/bin/env python3
"""Exact illustrative checks; the proofs in the note cover the stated infinite classes."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb


def subsets(xs):
    xs = tuple(xs)
    for k in range(len(xs)+1):
        yield from combinations(xs, k)


def estranged(facets, n):
    fac = set(facets)
    universe = frozenset(range(n))
    return sum((universe-f) in fac for f in fac)//2


def missing(facets, face):
    return not any(set(face) <= f for f in facets)


def displaced(d):
    m = d-1
    eps = Q(1, 2*m)
    w = [Q(1+eps, m)]*m
    points = []
    for sign in (1, -1):
        for i in range(m):
            points.append(tuple(sign*(i == j) for j in range(m))+(0,))
    points += [tuple(w)+(1,), tuple(w)+(-1,)]
    facets = []
    def face(normal):
        vals = [sum(a*b for a,b in zip(normal,p)) for p in points]
        assert max(vals) == 1
        f = frozenset(i for i,v in enumerate(vals) if v == 1)
        assert len(f) == d
        facets.append(f)
    for sig in product((1,-1), repeat=m):
        if sig == (1,)*m:
            continue
        a = 1-sum(x*y for x,y in zip(sig,w))
        assert a > 0
        for sign in (1,-1):
            face(sig+(sign*a,))
    for i in range(m):
        normal = [Q(1)]*m
        normal[i] = 1-m*eps/(1+eps)
        face(tuple(normal)+(0,))
    assert len(facets) == len(set(facets)) == 2*(2**m-1)+m
    assert estranged(facets, 2*d) == 2**m-2
    nonfaces = [{i,i+m} for i in range(m)]
    nonfaces += [set(range(m))]
    nonfaces += [{2*m, 2*m+1, i+m} for i in range(m)]
    for f in nonfaces:
        assert missing(facets, f)
        assert all(not missing(facets, f-{i}) for i in f)
    return len(facets)


def householder(d):
    m=d-1
    L=100*m
    v=list(range(L+1,L+m+1))
    S=sum(v)
    v.append(-S)
    s=sum(a*a for a in v)
    R=set(range(d))
    # Exact genericity certificates for these particular rational choices.
    checks=0
    for i in R:
        for J in subsets(R-{i}):
            assert s-2*sum(v[j]**2 for j in J)+2*v[i]*sum(v[j] for j in J) != 0
            checks+=1
    M=[[Q(i==j)-Q(2*v[i]*v[j],s) for j in R] for i in R]
    assert all(sum(row)==1 for row in M)
    assert all(sum(M[k][i]*M[k][j] for k in R)==(i==j) for i in R for j in R)
    weight=[Q(v[i])*(1+Q(v[i],S)) for i in range(m)]
    half=Q(s,2*S)
    assert sum(weight)==2*half and max(weight)<half
    for J in subsets(range(m)):
        assert (sum(weight[i] for i in J)<half)==(len(J)<m/2)
    pairs=0
    for I in subsets(range(m)):
        if 2*len(I)>=m:
            continue
        c=Q(2*sum(v[i] for i in I),s-2*sum(v[i]**2 for i in I))
        cap=[1+c*a for a in v]
        assert all(a>0 for a in cap)
        x=[cap[i] if i in I else Q(0) for i in R]
        y=[Q(0) if i in I else cap[i] for i in R]
        assert sum(v[i]*x[i] for i in R)==sum(v[i]*y[i] for i in R)==c*s/2
        a=[sum(M[i][j]*x[j] for j in R) for i in R]
        b=[sum(M[i][j]*y[j] for j in R) for i in R]
        assert all(max(a[i],b[i])==1 and min(a[i],b[i])<1 for i in R)
        pairs+=1
    assert pairs==2**(d-2)
    return checks,pairs


def solve(B,D):
    k=len(B)
    A=[[Q(x) for x in row]+[Q(D)] for row in B]
    for c in range(k):
        r=next((r for r in range(c,k) if A[r][c]), None)
        assert r is not None
        A[c],A[r]=A[r],A[c]
        z=A[c][c]
        A[c]=[x/z for x in A[c]]
        for r in range(k):
            if r!=c:
                z=A[r][c]
                A[r]=[a-z*b for a,b in zip(A[r],A[c])]
    return [r[-1] for r in A]


def orthogonal_six():
    D=18040
    A=[
        [3577,-2602,-1461,12344,-5041,11223],
        [-5475,2510,8495,-5640,5875,12275],
        [7816,9684,10412,-148,-7588,-2136],
        [8809,-8574,7863,3188,9683,-2929],
        [9978,8192,-8854,-2804,7506,4022],
        [-6665,8830,1585,11100,7605,-4415],
    ]
    R=set(range(6))
    assert all(sum(row)==D for row in A)
    assert all(sum(row[i]*row[j] for row in A)==D*D*(i==j)
               for i in R for j in R)
    F=set()
    checks=0
    for I in subsets(range(6)):
        for T in combinations(range(6),len(I)):
            p=solve([[A[j][i] for i in I] for j in T],D)
            checks+=1
            v=[sum(A[j][i]*x for i,x in zip(I,p)) for j in range(6)]
            if any(x<0 for x in p) or any(z>D for z in v):
                continue
            assert all(x>0 for x in p)
            assert all(v[j]<D for j in R-set(T))
            F.add(frozenset((R-set(I)) | {6+j for j in T}))
    assert checks==comb(12,6)==924
    assert len(F)==95
    # Every pair of the twelve simple-polytope facets intersects at a vertex.
    assert all(any({i,j}<=f for f in F) for i,j in combinations(range(12),2))
    assert estranged(F,12)==22
    return checks,len(F),comb(12,2),estranged(F,12)


if __name__=="__main__":
    for d in range(4,11):
        print(f"displaced d={d}: facets={displaced(d)}, estranged={2**(d-1)-2}")
    for d in (4,6,8,10):
        g,p=householder(d)
        print(f"Householder d={d}: genericity={g}, certified pairs={p}")
    a,b,c,e=orthogonal_six()
    print(f"orthogonal d=6: active sets={a}, vertices={b}, intersecting facet pairs={c}, estranged={e}")
    print("All exact illustrative checks passed.")
