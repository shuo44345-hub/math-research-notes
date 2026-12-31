#!/usr/bin/env python3
"""Finite regression checks; the proof does not depend on computation."""
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from itertools import combinations, product
from math import ceil, comb, e as EULER, log
from random import Random

def powerset(items):
    items = tuple(items)
    for mask in range(1 << len(items)):
        yield frozenset(items[i] for i in range(len(items)) if mask >> i & 1)

def graph(n, edges):
    N = [set() for _ in range(n)]
    for u,v in edges:
        assert u != v and 0 <= u < n and 0 <= v < n
        N[u].add(v)
        N[v].add(u)
    return N

def conflict(N,f,g):
    A,B = set(f),set(g)
    if A == B:
        return False
    if A & B:
        return any(v in N[u] for u in A-B for v in B-A)
    return any(v in N[u] for u in A for v in B)

def cut_data(N,Y):
    X = frozenset(range(len(N))) - Y
    assert all(not (N[y] & Y) for y in Y)
    F = tuple((x,y) for x in sorted(X) for y in sorted(N[x]&Y))
    W = {f: frozenset((N[f[0]]|N[f[1]])&X) for f in F}
    return X,F,W

def opposed(f,g,W):
    return f[0] in W[g]-{g[0]} or g[0] in W[f]-{f[0]}

def check_cut(N,Y,stats,exhaustive=False):
    X,F,W = cut_data(N,Y)
    stats["cuts"] += 1
    if not F:
        stats["empty_cuts"] += 1
        return X,F,W,0,0,0
    delta = max(map(len,N))
    r = max(map(len,W.values()))
    B = max(sum(z in W[f] for f in F) for z in X)
    gamma = max(sum(f[0] == z for f in F) for z in X)
    assert 1 <= r <= 2*delta-1
    assert 1 <= B <= delta**2
    assert 1 <= gamma <= delta
    for f in F:
        assert f[0] in W[f]
        std = sum(bool(W[f]&W[g]) for g in F) # includes f
        lop = sum(opposed(f,g,W) for g in F) # excludes f
        assert std <= r*B
        assert lop+1 <= B+(r-1)*gamma
        stats["dependency_rows"] += 1
    if all(not (N[x]&X) for x in X):
        a = max(map(lambda x:len(N[x]),X))
        b = max(map(lambda y:len(N[y]),Y))
        assert r <= b and B <= a*b and gamma <= a
        assert B+(r-1)*gamma <= a*(2*b-1)
    if exhaustive:
        for S in powerset(sorted(X)):
            eligible = [f for f in F if W[f]&S == {f[0]}]
            stats["sample_subsets"] += 1
            for f,g in combinations(eligible,2):
                assert not conflict(N,f,g)
                stats["admitted_pairs"] += 1
            # Check induced-star forest, not merely absence of conflicts.
            used_X={x for x,_ in eligible}
            used_Y={y for _,y in eligible}
            assert all(not N[x]&used_X for x in used_X)
            assert all(sum(y==v for _,v in eligible)==1 for y in used_Y)
            assert all(N[y]&used_X == {x} for x,y in eligible)
    return X,F,W,r,B,gamma

def exact_lopside(N,Y,stats):
    X,F,W = cut_data(N,Y)
    if not F:
        return
    r = max(map(len,W.values()))
    if r < 2:
        return
    # Heterogeneous one- and two-color lists on a small cut.
    lists={f:((0,), (1,), (0,1))[i%3] for i,f in enumerate(F)}
    keys=sorted({(z,c) for f in F for z in W[f] for c in lists[f]})
    weights=[]
    bads=[]
    for bits in product((0,1),repeat=len(keys)):
        samples=dict(zip(keys,bits))
        w=(r-1)**(len(bits)-sum(bits)) # common denominator r**len(keys)
        def bad(f,sm):
            return not any(sm[f[0],c] and all(not sm[z,c] for z in W[f]-{f[0]})
                           for c in lists[f])
        mask=0
        for i,f in enumerate(F):
            v=bad(f,samples)
            mask|=int(v)<<i
            for z,c in ((z,c) for z in W[f] for c in lists[f]):
                if samples[z,c]==0:
                    up=dict(samples)
                    up[z,c]=1
                    if z==f[0]:
                        assert int(bad(f,up))<=int(v)
                    else:
                        assert int(bad(f,up))>=int(v)
                    stats["monotonicity_checks"]+=1
        weights.append(w)
        bads.append(mask)
    total=sum(weights)
    assert total==r**len(keys)
    for i,f in enumerate(F):
        nonneighbors=[j for j,g in enumerate(F) if j!=i and not opposed(f,g,W)]
        p=sum(w for w,mask in zip(weights,bads) if mask>>i&1)
        for subset in powerset(nonneighbors):
            maskJ=sum(1<<j for j in subset)
            pC=sum(w for w,mask in zip(weights,bads) if not mask&maskJ)
            pBC=sum(w for w,mask in zip(weights,bads) if mask>>i&1 and not mask&maskJ)
            assert pBC*total<=p*pC
            stats["conditional_checks"]+=1

def sample_coloring(N,Y,rng,stats,pattern):
    X,F,W,r,B,gamma=check_cut(N,Y,stats)
    if not F:
        return
    k=1 if r==1 else ceil(EULER*r*(1+log(B+(r-1)*gamma)))
    # Several deliberately different overlap patterns.
    if pattern==0:
        lists={f:tuple(range(k)) for f in F}
    elif pattern==1:
        lists={f:tuple(sorted(rng.sample(range(2*k),k))) for f in F}
    elif pattern==2:
        lists={f:tuple(range(i*k,(i+1)*k)) for i,f in enumerate(F)}
    else:
        lists={f:tuple(sorted(rng.sample(range((f[0]%4)*k//4,
                                                  (f[0]%4)*k//4+2*k),k)))
               for f in F}
    support={f:tuple(sorted((z,c) for z in W[f] for c in lists[f])) for f in F}
    allkeys=sorted(set().union(*(set(v) for v in support.values())))
    sampled={key:rng.randrange(r)==0 for key in allkeys}
    def pick(f):
        return next((c for c in lists[f] if sampled[f[0],c] and
                     all(not sampled[z,c] for z in W[f]-{f[0]})),None)
    # Actual finite resampling experiment, no asserted runtime guarantee.
    rounds=0
    while True:
        colors={f:pick(f) for f in F}
        bad=next((f for f,c in colors.items() if c is None),None)
        if bad is None:
            break
        rounds+=1
        assert rounds<10000
        for key in support[bad]:
            sampled[key]=rng.randrange(r)==0
    for f,c in colors.items():
        assert c in lists[f]
    for f,g in combinations(F,2):
        if colors[f]==colors[g]:
            assert not conflict(N,f,g)
    stats["list_instances"]+=1
    stats["assigned_edges"]+=len(F)
    stats["resamplings"]+=rounds

def arithmetic(stats):
    # Check the two exact finite inequalities using high precision.
    with localcontext() as ctx:
        ctx.prec=70
        one=Decimal(1)
        e=one.exp()
        for r in range(2,65):
            q=Decimal(1)/r
            beta=q*(1-q)**(r-1)
            assert beta>one/(e*r)
            for B in (1,r,r*r,3*r*r):
                k=int((e*r*(one+Decimal(r*B).ln())).to_integral_value(rounding="ROUND_CEILING"))
                assert e*r*B*(one-beta)**k<1
                stats["lll_inequalities"]+=1
        for M in range(6,61,3):
            for k in range(1,M):
                for s in range(1,M-k+1,3):
                    ratio=Fraction(comb(M-s,k),comb(M,k))
                    value=Fraction(1)
                    for h in range(k):
                        value*=Fraction(M-h-s,M-h)
                    assert value==ratio
                    lower=(-Decimal(k*s)/(M-k+1-s)).exp()
                    assert Decimal(ratio.numerator)/ratio.denominator>=lower
                    stats["miss_inequalities"]+=1
    # The structural claim about complete bipartite color classes.
    for d in range(1,4):
        cells=list(product(range(d),repeat=2))
        for S in powerset(cells):
            admissible=all(i==p or j==q for (i,j),(p,q) in combinations(S,2))
            assert admissible==(len({i for i,j in S})<=1 or len({j for i,j in S})<=1)
            stats["grid_color_classes"]+=1
        for assignment in product(range(2*d),repeat=3):
            rows=[assignment.count(i) for i in range(d)]
            cols=[assignment.count(d+j) for j in range(d)]
            assert sum(u+v for u in rows for v in cols)==3*d
            stats["grid_assignments"]+=1

def main():
    full=Counter()
    for n in range(0,6):
        possible=tuple(combinations(range(n),2))
        for E in powerset(possible):
            N=graph(n,E)
            full["graphs"]+=1
            for Y in powerset(range(n)):
                if any(N[y]&Y for y in Y):
                    continue
                check_cut(N,Y,full,exhaustive=True)
                if n<=4:
                    exact_lopside(N,Y,full)

    rng=Random(20270349)
    seeded=Counter()
    for i in range(160):
        a=3+i%9
        b=2+(i//9)%9
        n=a+b
        Y=frozenset(range(a,n))
        E=[(x,y) for x in range(a) for y in range(a,n)
           if rng.random()<(.24+.03*(i%6))]
        # Every other instance has a genuinely non-bipartite ambient cut
        # when its random edges form such a graph.
        if i%2:
            E.extend((x,z) for x,z in combinations(range(a),2)
                     if rng.random()<.3)
        N=graph(n,E)
        for pattern in range(4):
            sample_coloring(N,Y,rng,seeded,pattern)
    arithmetic(full)
    print("Exhaustive labelled graphs on 0..5 vertices:",full["graphs"])
    print("Independent-set cuts:",full["cuts"],"; empty:",full["empty_cuts"])
    print("Center samples:",full["sample_subsets"],"; admitted pairs:",full["admitted_pairs"])
    print("Local dependency rows:",full["dependency_rows"]+seeded["dependency_rows"])
    print("Exact variable monotonicity checks:",full["monotonicity_checks"],
          "; joint lopsided conditional checks:",full["conditional_checks"])
    print("Seeded actual list-color instances:",seeded["list_instances"],
          "; assigned edges:",seeded["assigned_edges"],"; resamplings:",seeded["resamplings"])
    print("LLL probability inequalities:",full["lll_inequalities"],
          "; list-miss inequalities:",full["miss_inequalities"])
    print("Array color-class checks:",full["grid_color_classes"],
          "; row/column palette assignments:",full["grid_assignments"])
    print("PASS (finite regression; mathematical proofs independent of computation)")

if __name__=="__main__":
    main()
