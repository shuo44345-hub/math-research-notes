#!/usr/bin/env python3
"""Exact illustrative checks for separated-cluster polygonalization.

All geometry is integer or Fraction arithmetic. The geometric proofs in
proof.md, not these finite checks, give the general bounds.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import cmp_to_key
from itertools import combinations
from random import Random


def orient(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])


O = (0, 0)


def gp(P, pivot=False):
    assert len(set(P)) == len(P)
    assert all(orient(a, b, c) for a, b, c in combinations(P, 3))
    if pivot:
        assert O not in P and all(orient(O, a, b) for a, b in combinations(P, 2))


def hull(P):
    P = sorted(P)
    if len(P) <= 2:
        return P

    def chain(L):
        A = []
        for a in L:
            while len(A) >= 2 and orient(A[-2], A[-1], a) <= 0:
                A.pop()
            A.append(a)
        return A

    return chain(P)[:-1] + chain(P[::-1])[:-1]


def arcs(C, a, b):
    H = hull(C)
    assert len(H) == len(C)
    if len(H) <= 2:
        P = [a] if a == b else [a, b]
        return P, P.copy()
    i, j = H.index(a), H.index(b)

    def path(s):
        R = [a]
        h = i
        while h != j:
            h = (h+s) % len(H)
            R.append(H[h])
        return R

    return path(1), path(-1)


def cycle_check(P, S, bound):
    assert len(P) == len(S) and set(P) == set(S)
    E = list(zip(P, P[1:]+P[:1]))
    for (a, b), (c, d) in combinations(E, 2):
        if len({a, b, c, d}) == 4:
            assert not (orient(a,b,c)*orient(a,b,d) < 0 and
                        orient(c,d,a)*orient(c,d,b) < 0)
    assert sum(orient(O, a, b) for a, b in E) > 0
    r = sum(orient(P[i-1], P[i], P[(i+1)%len(P)]) < 0 for i in range(len(P)))
    assert r <= bound, (r, bound, P)
    return r


def delete_duplicates(F, N, cyclic=False):
    """F is lower/far (CCW along cluster), N is upper/near."""
    assert len(set(F)) == len(F) and len(set(N)) == len(N)
    D = set(F) & set(N)
    if not cyclic:
        assert F[0] == N[0] and F[-1] == N[-1]
        D -= {F[0], F[-1]}
    df, dn = set(), set()
    fi, ni = {p:i for i,p in enumerate(F)}, {p:i for i,p in enumerate(N)}
    for p in D:
        i, j = fi[p], ni[p]
        if orient(F[i-1],p,F[(i+1)%len(F)]) < 0:
            df.add(p)
        else:
            assert orient(N[j-1],p,N[(j+1)%len(N)]) > 0
            dn.add(p)
    return [p for p in F if p not in df], [p for p in N if p not in dn]


def x_polygon(groups, return_polygon=False):
    S = sum(groups, [])
    gp(S)
    assert len({p[0] for p in S}) == len(S)
    groups = sorted(groups, key=lambda C:min(C))
    assert all(max(C)[0] < min(D)[0] for C,D in zip(groups,groups[1:]))
    F, N = [], []
    for C in groups:
        f,n = arcs(C,min(C),max(C))
        F += f
        N += n
    f,n = delete_duplicates(F,N)
    P = f + n[-2:0:-1]
    r=cycle_check(P,S,4*(len(groups)-1))
    return (r,P) if return_polygon else r


def half(p):
    return 0 if p[1] > 0 or (p[1] == 0 and p[0] > 0) else 1


def angle_cmp(a,b):
    ha,hb = half(a),half(b)
    if ha != hb:
        return -1 if ha < hb else 1
    t = orient(O,a,b)
    return -1 if t > 0 else (1 if t < 0 else 0)


def polar_groups(groups):
    ids = {p:i for i,C in enumerate(groups) for p in C}
    S = sorted(ids,key=cmp_to_key(angle_cmp))
    # Rotate so that the listing starts at a cluster boundary.
    u = next(i for i in range(len(S)) if ids[S[i-1]] != ids[S[i]])
    S = S[u:]+S[:u]
    B = [[S[0]]]
    for p in S[1:]:
        if ids[p] != ids[B[-1][-1]]:
            B.append([])
        B[-1].append(p)
    assert len(B) == len(groups)
    assert all(len(C)==1 or orient(O,C[0],C[-1])>0 for C in B)
    return B


def polar_chains(B):
    F,N = [],[]
    for C in B:
        f,n = arcs(C,C[0],C[-1])
        F += f
        N += n
    return F,N


def spans(P):
    return all(orient(O,a,b)>0 for a,b in zip(P,P[1:]))


def polar_polygon(groups):
    S = sum(groups,[])
    gp(S,pivot=True)
    assert len(groups)>=2
    B = polar_groups(groups)
    k = len(B)

    def open_candidate(B,i):
        F,N = polar_chains(B[i:]+B[:i])
        f,n = delete_duplicates(F,N)
        return f+n[-2:0:-1] if spans(f) and spans(n) else None

    # A gap of angle > pi can be removed at once.
    big = [i for i in range(k) if orient(O,B[i-1][-1],B[i][0])<0]
    if big:
        assert len(big)==1
        P = open_candidate(B,big[0])
        assert P
        return "large-gap",cycle_check(P,S,4*(k-1))

    F,N = polar_chains(B)
    f,n = delete_duplicates(F,N,cyclic=True)
    if not n:
        return "near-zero",cycle_check(f,S,2*k)
    long = len(n)==1 or any(orient(O,a,b)<0 for a,b in zip(n,n[1:]+n[:1]))
    # Search for the seam certified by the proof, rather than compute
    # its angular interval numerically. Finite exact candidate tests.
    for i in range(k):
        P = open_candidate(B,i)
        if P:
            kind = "near-one" if len(n)==1 else ("long-gap" if long else "ordinary")
            return kind,cycle_check(P,S,4*(k-1))
    # If no existing gap works, the proof permits a single split.
    assert long
    for i,C in enumerate(B):
        for j in range(1,len(C)):
            BB = B[:i]+[C[:j],C[j:]]+B[i+1:]
            P = open_candidate(BB,i+1)
            if P:
                return "split",cycle_check(P,S,4*k)
    raise AssertionError("No certified seam")


def ellipse(c,a,b,t):
    """Rational point on an ellipse with axes a,b, including t=None."""
    if t is None:
        return tuple(c[i]-a[i] for i in range(2))
    t=Q(t)
    u,v=(1-t*t)/(1+t*t),2*t/(1+t*t)
    return tuple(c[i]+u*a[i]+v*b[i] for i in range(2))


def admissible(p, P, pivot=False, distinct_x=False):
    return (p not in P and
            (not distinct_x or all(p[0]!=q[0] for q in P)) and
            all(orient(a,b,p) for a,b in combinations(P,2)) and
            (not pivot or (p!=O and all(orient(O,a,p) for a in P))))


def sample_ellipse(c,a,b,m,P,pivot=False,distinct_x=False):
    C=[]
    j=0
    while len(C)<m:
        j+=1
        t=Q(j,7)
        p=ellipse(c,a,b,t)
        if admissible(p,P+C,pivot,distinct_x):
            C.append(p)
    return C


def tests():
    # Exact x-separated clusters of mixed sizes (including singleton
    # and segment), followed by arbitrary-size convex ellipse fixtures.
    rg=Random(71995)
    xcount=0
    for z in range(50):
        groups=[]
        for i in range(2+z%6):
            c=(100*i+Q(1,11),Q(rg.randrange(-30,31),7))
            A=sample_ellipse(c,(Q(1,7),Q(1,9)),(Q(1,13),Q(5)),1+rg.randrange(6),sum(groups,[]),distinct_x=True)
            groups.append(A)
        if len(sum(groups,[]))>=3:
            x_polygon(groups)
            xcount+=1
    print("x-separated ellipse cases:",xcount)

    # Strict projective four-ray example, exact rational endpoints and
    # sample ellipse points. In the image, x-coordinates must be distinct;
    # endpoints of a ray share x' so add a small shear after the transform.
    M=[Q(-3,4),Q(-1,4),Q(1,4),Q(3,4)]
    al=[Q(91,100),Q(106,100),Q(109,100),Q(94,100)]
    be=[Q(207,10),Q(192,10),Q(193,10),Q(209,10)]
    groups=[]
    P=[]
    for m,a,b in zip(M,al,be):
        v=(Q(1),m)
        A=[tuple(a*z for z in v),tuple(b*z for z in v)]
        assert all(admissible(p,P+A[:i]) for i,p in enumerate(A))
        C=tuple((x+y)/2 for x,y in zip(*A))
        axis=tuple((y-x)/2 for x,y in zip(*A))
        q=sample_ellipse(C,axis,(-m/1000,Q(1,1000)),5,P+A)
        groups.append(A+q)
        P+=A+q
    gp(P)
    def T(p):
        x,y=p
        return y/x+Q(1,100000)*1/x,1/x
    projected=[[T(p) for p in C] for C in groups]
    r,poly=x_polygon(projected,return_polygon=True)
    inverse={T(p):p for p in P}
    assert cycle_check([inverse[p] for p in poly],P,12)==r
    print("projective four-ray case: reflex",r)
    H=hull(groups[0]+groups[3])
    assert all(orient(a,b,p)>0 for a,b in zip(H,H[1:]+H[:1]) for p in groups[1]+groups[2])
    print("middle-ray points strictly interior:",len(groups[1])+len(groups[2]))

    zero=[[(65,0)],[(16,63)],[(-39,52)],[(-56,-33)],[(33,-56)]]
    one=[[(6,0)]]+zero[1:]
    for kind_expected,G in [("near-zero",zero),("near-one",one)]:
        kind,r=polar_polygon(G)
        assert kind==kind_expected
        print("designed",kind,"reflex",r)

    # A positive set of exact polar examples, with disjoint angular
    # clusters over all four quadrants and mixed sizes.
    P0=[(100,0),(98,17),(766,643),(174,985),(-500,866),(-940,342),
        (-985,174),(-1000,1),(-982,-175),(-940,-342),(-500,-866),(174,-985),(866,-500)]
    B=[[p] for p in P0[:6]]+[P0[6:10]]+[[p] for p in P0[10:]]
    kind,r=polar_polygon(B)
    assert kind=="split"
    print("designed long-near-block requiring a split:",kind,"reflex",r)

    rays=[(1,0),(1,1),(0,1),(-1,1),(-1,0),(-1,-1),(0,-1),(1,-1)]
    counts=Counter()
    for z in range(60):
        groups=[]
        for i,(x,y) in enumerate(rays):
            if rg.randrange(5)==0:
                continue
            r=rg.randrange(10,70)
            c=(r*x-Q(y,19),r*y+Q(x,19))
            a=(Q(x,2),Q(y,2))
            b=(-Q(y,20),Q(x,20))
            C=sample_ellipse(c,a,b,1+rg.randrange(7),sum(groups,[]),pivot=True)
            groups.append(C)
        if len(groups)>=2 and len(sum(groups,[]))>=3:
            kind,_=polar_polygon(groups)
            counts[kind]+=1
    print("exact polar ellipse cases:",sum(counts.values()),dict(sorted(counts.items())))
    print("All exact checks passed.")


if __name__=="__main__":
    tests()
