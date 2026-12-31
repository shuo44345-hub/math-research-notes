#!/usr/bin/env python3
"""Exact, fixed-gap graph and polynomial certificate (standard library only).

The computation depends only on d in {5,6,7}, not on n, p or q.
All comparisons are integer inequalities; no optimizer or floating point.
"""
from math import comb

EXPECTED = {
    5: {
        "vertices": 62, "cliques": 105, "polynomials": 74,
        "A": (44,14,2,14,2,2),
        "B": (50,10,0,22,2,4),
        "M": (40,10,1,17,2,3),
    },
    6: {
        "vertices": 150, "cliques": 1648, "polynomials": 780,
        "A": (93,37,9,1,37,9,1,9,1,1),
        "B": (110,35,5,0,64,13,1,21,2,3),
    },
    7: {
        "vertices": 300, "cliques": 79620, "polynomials": 12446,
        "A": (186,74,18,2,74,18,2,18,2,2),
        "B": (220,70,10,0,128,26,2,42,4,6),
        "M": (180,61,12,1,98,21,2,30,3,4),
    },
}

def index_pairs(r):
    return [(i,j) for i in range(r+1) for j in range(r-i+1)]

def compatible(d, t, v):
    a,U,b=t
    aa,V,bb=v
    h=peak=0
    for i in range(d):
        h+=((U>>i)&1)+((V>>i)&1)-1
        peak=max(peak,h)
    return peak>=a+aa and peak-h>=b+bb

def graph(d):
    types=[(a,U,b)
           for a,b in index_pairs(d//2)
           for U in range(1<<d)
           if compatible(d,(a,U,b),(a,U,b))]
    adjacency=[
        sum(1<<j for j,v in enumerate(types)
            if i!=j and compatible(d,t,v))
        for i,t in enumerate(types)]
    for i,row in enumerate(adjacency):
        assert (row>>i)&1==0
        for j in range(len(types)):
            assert ((row>>j)&1)==((adjacency[j]>>i)&1)
    return types,adjacency

def bit_indices(mask):
    while mask:
        bit=mask&-mask
        mask^=bit
        yield bit.bit_length()-1

def maximal_clique_polys(types,adjacency,basis):
    n=len(types)
    full=(1<<n)-1
    coord={ab:i for i,ab in enumerate(basis)}
    group=[coord[a,b] for a,_,b in types]
    counts=[0]*len(basis)
    polynomials=set()
    leaves=0

    def visit(R,P,X):
        nonlocal leaves
        if not (P|X):
            # In addition to the recursive enumeration proof, check every
            # output clique and its maximality directly by bit intersections.
            common=full
            reconstructed=[0]*len(basis)
            for u in bit_indices(R):
                assert (R&~(1<<u))&~adjacency[u]==0
                common&=adjacency[u]
                reconstructed[group[u]]+=1
            assert common==0
            assert reconstructed==counts
            leaves+=1
            polynomials.add(tuple(counts))
            return
        if not P:
            return
        pivot=max(bit_indices(P|X),
                  key=lambda u:(P&adjacency[u]).bit_count())
        outside=P&~adjacency[pivot]
        while outside:
            bit=outside&-outside
            outside^=bit
            v=bit.bit_length()-1
            counts[group[v]]+=1
            visit(R|bit,P&adjacency[v],X&adjacency[v])
            counts[group[v]]-=1
            P^=bit
            X|=bit

    visit(0,full,0)
    return leaves,polynomials

def newton(f,basis):
    # Mixed forward differences at the origin; exact coefficients in
    # C(x,i) C(y,j) for i+j<=r.
    return tuple(
        sum((-1)**(i+j-u-v)*comb(i,u)*comb(j,v)*f(u,v)
            for u in range(i+1) for v in range(j+1))
        for i,j in basis)

def weight_basis(basis):
    return [
        newton(lambda x,y,a=a,b=b:
               comb(2+x+y,a)*comb(2+x,b), basis)
        for a,b in basis]

def transform(c,wb):
    return tuple(sum(ci*col[i] for ci,col in zip(c,wb))
                 for i in range(len(c)))

def leq(a,b):
    return all(x<=y for x,y in zip(a,b))

def pareto(vectors):
    front=[]
    for c in sorted(vectors):
        if any(leq(c,v) for v in front):
            continue
        front=[v for v in front if not leq(v,c)]
        front.append(c)
    # Independent checks of the two defining properties of the frontier.
    assert all(any(leq(c,v) for v in front) for c in vectors)
    assert all(not leq(a,b) for a in front for b in front if a!=b)
    return set(front)

def T(a,p):
    return sum(comb(p+2*a,i) for i in range(a+1))

def check(d):
    r=d//2
    eps=d%2
    basis=index_pairs(r)
    exp=EXPECTED[d]
    types,adj=graph(d)
    leaves,polys=maximal_clique_polys(types,adj,basis)
    assert len(types)==exp["vertices"]
    assert leaves==exp["cliques"]
    assert len(polys)==exp["polynomials"]
    wb=weight_basis(basis)
    N={transform(c,wb) for c in polys}
    assert len(N)==len(polys)
    frontier=pareto(N)
    assert frontier=={exp[z] for z in ("A","B","M") if z in exp}
    A=newton(lambda x,y:2**eps*T(r,2+x+y),basis)
    B=newton(lambda x,y:2**eps*T(r-1,2+x+y)*T(1,2+x),basis)
    assert A==exp["A"] and B==exp["B"]
    twice_average=tuple(a+b for a,b in zip(A,B))
    if "M" in exp:
        assert leq(tuple(2*x for x in exp["M"]),twice_average)
    # A second direct guard independent of the Pareto implementation.
    assert all(leq(c,A) or leq(c,B) or
               leq(tuple(2*x for x in c),twice_average)
               for c in N)
    # Small exact evaluations of the Newton identity for every distinct
    # polynomial, solely to catch a basis-order transcription error.
    tests=[(0,0),(1,2),(3,1),(5,4)]
    coefficient_evals=[
        tuple(comb(2+x+y,a)*comb(2+x,b) for a,b in basis)
        for x,y in tests]
    newton_evals=[
        tuple(comb(x,i)*comb(y,j) for i,j in basis)
        for x,y in tests]
    for c in polys:
        f=transform(c,wb)
        for a,b in zip(coefficient_evals,newton_evals):
            assert sum(ci*ai for ci,ai in zip(c,a))==sum(fi*bi for fi,bi in zip(f,b))
    print(f"d={d}: vertices={len(types)}, edges={sum(a.bit_count() for a in adj)//2}, "
          f"maximal_cliques={leaves}, distinct_weight_polynomials={len(polys)}, "
          f"distinct_Newton={len(N)}, Pareto={len(frontier)}, "
          f"Newton_identity_checks={len(tests)*len(polys)}")
    for key in ("A","B","M"):
        if key in exp:
            print(" ",key,exp[key])
    print("  Exact coefficient domination PASS")

if __name__=="__main__":
    for d in (5,6,7):
        check(d)
    print("All fixed-gap certificates PASS.")
