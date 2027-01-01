#!/usr/bin/env python3
"""Exact regression checks for the analytic four-ray construction."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

V = ((-1,-1,-1), (1,0,0), (0,1,0), (0,0,1))
W = ((0,0,0), V[3], V[1], V[2])
CYCLE = ((1,2,3), (2,3,1), (3,1,2))


def point(label, eps):
    i, t = label
    return tuple(t*x + eps*y for x,y in zip(V[i],W[i]))


def row_reduce(matrix, nvars):
    """RREF; return nonzero coefficient rows, pivot columns, consistency."""
    a = [[F(x) for x in row] for row in matrix]
    pivots = []
    row = 0
    for c in range(nvars):
        k = next((k for k in range(row,len(a)) if a[k][c]), None)
        if k is None:
            continue
        a[row],a[k] = a[k],a[row]
        v = a[row][c]
        a[row] = [x/v for x in a[row]]
        for k in range(len(a)):
            if k != row and a[k][c]:
                v = a[k][c]
                a[k] = [x-v*y for x,y in zip(a[k],a[row])]
        pivots.append(c)
        row += 1
        if row == len(a):
            break
    consistent = all(not row[-1] for row in a[len(pivots):])
    return a[:len(pivots)], pivots, consistent


def intersects(A, B, eps):
    """Feasible nonnegative convex coefficients via basis enumeration."""
    a,b = [point(u,eps) for u in A],[point(v,eps) for v in B]
    n,m = len(a),len(b)
    # Sum of a coefficients=1, sum of b coefficients=1, images coincide.
    M = [[1]*n+[0]*m+[1], [0]*n+[1]*m+[1]]
    for j in range(3):
        M.append([u[j] for u in a]+[-v[j] for v in b]+[0])
    e,piv,ok = row_reduce(M,n+m)
    if not ok:
        return False
    rank = len(piv)
    # If the bounded feasible polytope is nonempty, it has a basic
    # feasible solution. Enumerate bases of the independent equations.
    for I in combinations(range(n+m), rank):
        R,P,ok = row_reduce([[row[i] for i in I]+[row[-1]] for row in e],
                            rank)
        if ok and len(P)==rank and all(row[-1]>=0 for row in R):
            return True
    return False


def support(c):
    return {i for i,x in enumerate(c) if x}


def compatible(c,d):
    """Necessary condition for disjoint-label proper supports to intersect."""
    I,J=support(c),support(d)
    if len(I)==4 or len(J)==4:
        return True
    common=I&J
    if not common:
        return False
    if len(common)==1:
        k=next(iter(common))
        if c[k]==d[k]==1:
            return False
    return True


def counts(A):
    return tuple(sum(1 for j,t in A if j==i) for i in range(4))


def pure_type(c):
    return next((i for i,x in enumerate(c) if not x),None) if len(support(c))==3 else None


def test_types():
    types=[c for c in product(range(4),repeat=4)
           if sum(c)==3 and len(support(c)) in (2,3)]
    assert len(types)==16
    graphs=0
    # Each family has only distinct support multiplicity types.
    # Duplicating a type would not change the union or intersection.
    for mask in range(1,1<<len(types)):
        family=[v for i,v in enumerate(types) if (mask>>i)&1]
        if not all(compatible(a,b) for a,b in combinations(family,2)):
            continue
        p={pure_type(v) for v in family}
        if {1,2,3} <= p:
            continue
        supports=[support(v) for v in family]
        assert set.intersection(*supports) or len(set.union(*supports))<=3
        graphs+=1
    profiles=0
    # The low-cardinality counting uses only whether multiplicities are
    # zero, one or at least two, so capped profiles suffice here.
    for a in product(range(3),repeat=4):
        if not 1<=sum(a)<=2:
            continue
        I=support(a)
        for b in product(range(3),repeat=4):
            if not sum(b) or not compatible(a,b):
                continue
            need=1 if len(I)==1 else 2
            assert sum(b[i] for i in I)>=need
            profiles+=1
    return graphs,profiles


def test_pure_pairs():
    eps=F(1,1000000)
    checks=old_crossing=0
    for s in (2,3,4):
        for a,b,k in CYCLE:
            for i,j,u in product(range(1,s+1),repeat=3):
                A=((0,i),(k,j),(b,u))
                for ip,jp,up in product(range(1,s+1),repeat=3):
                    if ip>=i or jp==j:
                        continue
                    B=((0,ip),(k,jp),(a,up))
                    assert set(A).isdisjoint(B)
                    # For alpha_A>alpha_B the original two shared
                    # segments cross iff the other radius order opposes.
                    original = intersects(A,B,F(0))
                    assert original == (j<jp)
                    old_crossing+=int(original)
                    assert not intersects(A,B,eps)
                    checks+=1
    return checks,old_crossing


def test_preserved_sample():
    rng=Random(20270101)
    eps=F(1,1000000)
    checks=0
    for s in (2,3,4):
        labels=[(i,t) for i in range(4) for t in range(1,s+1)]
        assert len(set(point(a,eps) for a in labels))==4*s
        for _ in range(120):
            order=rng.sample(labels,len(labels))
            n,m=rng.randrange(1,4),rng.randrange(1,6)
            A,B=tuple(order[:n]),tuple(order[n:n+m])
            assert len(A)==n and len(B)==m and set(A).isdisjoint(B)
            c,d=counts(A),counts(B)
            if not compatible(c,d):
                assert not intersects(A,B,F(0))
                assert not intersects(A,B,eps)
                checks+=1
    return checks


def main():
    # Kernel relation and all triples independent.
    assert tuple(sum(v[j] for v in V) for j in range(3))==(0,0,0)
    for triple in combinations(V,3):
        _,p,ok=row_reduce([list(row)+[0] for row in zip(*triple)],3)
        assert ok and len(p)==3

    t,p=test_types()
    n,c=test_pure_pairs()
    d=test_preserved_sample()
    for r in range(2,10001):
        s=(4*r-1)//5
        assert 1<=s<r and 5*s<4*r
        if r>=16:
            assert 4*s+1>3*r
    print("PASS: positive-basis rank and kernel")
    print("PASS: compatible triangle-type families checked =",t)
    print("PASS: low-cardinality capped support profiles checked =",p)
    print("PASS: ordered pure-pair disjointness at rational perturbation =",n)
    print("PASS: of these, originally crossing pairs =",c)
    print("PASS: seeded old-disjoint examples preserved =",d)
    print("PASS: rounding and old-bound comparison checks = 9999")


if __name__=="__main__":
    main()

