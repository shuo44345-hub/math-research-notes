#!/usr/bin/env python3
"""Exact finite regressions; the unbounded proofs are in README.md."""
from itertools import combinations_with_replacement, product
from math import gcd

def arcs(m):
    return ({*range(m // 2)}, {*range(m // 2, m)})

def signed(x, m):
    x %= m
    return x if 2*x <= m else x-m

def internal(adj, side):
    side = set(side)
    assert side and side != set(adj)
    p = (len(next(iter(adj.values())))+1)//2
    assert all(sum((w in side) == (v in side) for w in adj[v]) >= p
               for v in adj)
    return len(side), len(adj)-len(side)

def check_graph(adj, r):
    assert all(len(N) == r and v not in N for v,N in adj.items())
    assert all(v in adj[w] for v,N in adj.items() for w in N)

def core(adj, subset, p):
    C = set(subset)
    while True:
        bad = {v for v in C if len(adj[v] & C) < p}
        if not bad:
            return C
        C -= bad

def extend(adj,C,D,p):
    C,D = set(C),set(D)
    assert C and D and not C & D
    assert all(len(adj[v]&C)>=p for v in C)
    assert all(len(adj[v]&D)>=p for v in D)
    while True:
        add = next((v for v in adj if v not in C|D
                    and len(adj[v]&C)>=p),None)
        if add is None:
            break
        C.add(add)
    return internal(adj,C)

def cayley(vertices, S, mul):
    assert len(S) == len(set(S))
    adj = {g:{mul(g,s) for s in S} for g in vertices}
    check_graph(adj,len(S))
    return adj

def step_tests():
    pairs = flips = 0
    for m in range(2,41):
        I,J = arcs(m)
        assert 3*len(I)>=m and len(J)>=len(I)
        for D in (I,J):
            for a in range(len(D)+1):
                for b in range(len(D)-a+1):
                    for z in D:
                        assert (z-a)%m in D or (z+b)%m in D
                        pairs+=1
        for d in range(m):
            count=sum((z in I)!=((z+d)%m in I) for z in range(m))
            assert count<=2*min(d,m-d)
            flips+=1
    return pairs,flips

def median_tests():
    records = points = 0
    for m in range(2,19):
        I,J=arcs(m)
        # Integer representatives in the open fourth-circle arc.
        vals=[x for x in range(-m,m+1) if 4*abs(x)<m]
        for t in range(1,6):
            for z in combinations_with_replacement(vals,t):
                c=z[t//2]
                shifts=[x-c for x in z]
                for j in range(t//2):
                    a,b=-shifts[j],shifts[t-1-j]
                    assert a>=0 and b>=0 and a+b<=m//2
                if t%2:
                    assert shifts[t//2]==0
                for sign in (-1,1):
                    for D in (I,J):
                        for x in D:
                            assert sum((x+sign*s)%m in D for s in shifts)>=(t+1)//2
                            points+=1
                records+=1
    return records,points

# A small nonabelian group Dih(C3) x C37, with an explicitly enumerated dual.
def h_mul(x,y):
    a,e,z=x
    b,f,w=y
    return ((a+(-1)**e*b)%3,(e+f)%2,(z+w)%37)
H=list(product(range(3),range(2),range(37)))

def cayley_character_test():
    S=[(1,0,0),(2,0,0),(0,1,0),(0,0,1),(0,0,36)]
    adj=cayley(H,S,h_mul)
    # Characters through C2 x C37, denominator 74.
    def num(g,character):
        a,e,z=g
        f,j=character
        return (37*f*e+2*j*z)%74
    seen={}
    chosen=None
    for ch in product(range(2),range(37)):
        key=(4*num(S[0],ch)//74,4*num(S[3],ch)//74,num(S[2],ch))
        if key in seen:
            old=seen[key]
            chosen=((ch[0]-old[0])%2,(ch[1]-old[1])%37)
            break
        seen[key]=ch
    assert chosen is not None and chosen!=(0,0)
    assert 74>2**len(S)
    values={g:num(g,chosen) for g in H}
    step=gcd(74, gcd(*[37*chosen[0],2*chosen[1]]))
    m=74//step
    I,J=arcs(m)
    assert all(v%step==0 for v in values.values())
    assert {v//step for v in values.values()}==set(range(m))
    assert 4*abs(signed(values[S[0]]//step,m))<m
    assert 4*abs(signed(values[S[3]]//step,m))<m
    assert values[S[2]]==0
    cut={g for g in H if values[g]//step in I}
    return len(H),m,internal(adj,cut)

def dihedral_character_test():
    m=1031
    rotation=4
    reflections=[0,1,2,7,11]
    S=[(rotation,0),(-rotation%m,0)]+[(d,1) for d in reflections]
    A=list(product(range(m),range(2)))
    def mul(x,y):
        a,e=x
        b,f=y
        return ((a+(-1)**e*b)%m,(e+f)%2)
    adj=cayley(A,S,mul)
    assert m>4**(1+len(reflections)-1)
    seen={}
    jdiff=None
    for j in range(m):
        key=tuple(4*((j*d)%m)//m for d in [rotation]+reflections[1:])
        if key in seen:
            jdiff=(j-seen[key])%m
            break
        seen[key]=j
    assert jdiff not in (None,0)
    step=gcd(m,jdiff)
    im=m//step
    phase=lambda a: ((jdiff*a)%m)//step
    z=sorted(signed(phase(x),im) for x in reflections)
    assert all(4*abs(x)<im for x in z)
    assert 4*abs(signed(phase(rotation),im))<im
    c=z[len(z)//2]
    I,J=arcs(im)
    cut={(a,e) for a,e in A if (phase(a)-e*c)%im in I}
    return len(A),im,internal(adj,cut)

def voltage_test():
    # Two free H-orbits. One within-orbit nonreversing shift in each
    # orbit, one cross-orbit shift, and a reversing involution in each.
    V=[(g,i) for g in H for i in (0,1)]
    orbits=[(0,0,(0,0,1)),(1,1,(0,0,1)),(0,1,(1,1,1)),
            (0,0,(0,1,0)),(1,1,(0,1,0))]
    adj={v:set() for v in V}
    phase=lambda v:v[0][2]
    I,J=arcs(37)
    side={v for v in V if phase(v) in I}
    predicted=0
    for i,j,h in orbits:
        edges={frozenset(((g,i),(h_mul(g,h),j))) for g in H}
        half=(i==j and h_mul(h,h)==(0,0,0))
        assert len(edges)==(len(H)//2 if half else len(H))
        count=0
        d=abs(signed(h[2],37))
        assert 4*4*d<37
        if half:
            assert d==0
        for edge in edges:
            u,v=edge
            assert v not in adj[u]
            adj[u].add(v)
            adj[v].add(u)
            count+=(u in side)!=(v in side)
        assert count<=2*d*(len(H)//37)
        predicted+=count
    check_graph(adj,4)
    actual=sum(w not in side for v in side for w in adj[v])
    assert actual==predicted and 4*actual<len(V)
    assert 3*min(len(side),len(V)-len(side))>=len(V)
    C=core(adj,side,2)
    D=core(adj,set(V)-side,2)
    return len(V),actual,extend(adj,C,D,2)

# Abelian examples: tuples reduced coordinatewise.
def abel_graph(mods,S):
    A=list(product(*(range(m) for m in mods)))
    def mul(x,y):
        return tuple((a+b)%m for a,b,m in zip(x,y,mods))
    return A,cayley(A,S,mul)

def quotient_rectangle(m,q,w):
    C={0,q%m,w%m,(q+w)%m}
    assert len(C)==4
    diff={(x-y)%m for x in C for y in C}
    assert len(diff)<=9
    z=next(x for x in range(m) if x not in diff)
    D={(z+x)%m for x in C}
    assert not C&D
    return C,D

def quotient_graph_tests():
    out=[]
    # Seven involutions, dimension five; choose kernel of last coordinate.
    units=[tuple(int(i==j) for i in range(5)) for j in range(5)]
    S=units+[(1,1,0,0,0),(0,0,1,1,0)]
    A,adj=abel_graph((2,)*5,S)
    out.append(("t=7",len(A),internal(adj,[a for a in A if a[4]==0])))
    # Five involutions, plus an inverse pair.
    t5=[(1,0,0,0),(0,1,0,0),(0,0,1,0),(1,1,0,0),(0,1,1,0),
        (0,0,0,1),(0,0,0,4)]
    A,adj=abel_graph((2,2,2,5),t5)
    out.append(("t=5",len(A),internal(adj,[a for a in A if a[3]==0])))
    # Three involutions; two quotient-adjacent pairs.
    t3=[(1,0,0,0),(0,1,0,0),(0,0,1,0)]+[(0,0,0,i) for i in range(1,5)]
    A,adj=abel_graph((2,2,2,5),t3)
    C=[a for a in A if a[3] in (0,1)]
    D=[a for a in A if a[3] in (2,3)]
    out.append(("t=3",len(A),extend(adj,C,D,4)))
    # Check the general cycle/matching quotient pair selection for
    # all nonzero cyclic translations in a finite range.
    cycle_cases=0
    for m in range(4,41):
        for q in range(1,m):
            order=m//gcd(m,q)
            C={0,q}
            if order>=4:
                D={2*q%m,3*q%m}
            else:
                subgroup={i*q%m for i in range(order)}
                z=next(x for x in range(m) if x not in subgroup)
                D={z,(z+q)%m}
            assert len(C)==len(D)==2 and not C&D
            cycle_cases+=1
    # One involution, six distinct quotient steps. Here use an explicit
    # internal partition of the example's quotient C14, not a finite
    # test of Ban--Linial's general degree-six result.
    n=28
    S=[(x%n,) for x in (14,1,-1,2,-2,3,-3)]
    A,adj=abel_graph((n,),S)
    assert len(set(x[0]%14 for x in S if x!=(14,)))==6
    out.append(("t=1 distinct",len(A),internal(adj,[x for x in A if x[0]%14<7])))
    # A collision at a non-selfinverse image and one at a selfinverse image.
    for n,steps,q,w in ((30,(15,1,-1,14,-14,2,-2),1,2),
                        (32,(16,8,-8,1,-1,2,-2),8,1)):
        S=[(x%n,) for x in steps]
        A,adj=abel_graph((n,),S)
        m=n//2
        images=[x[0]%m for x in S if x!=(m,)]
        assert images.count(q)==2 and images.count(w)>=1
        assert w not in (q,(-q)%m)
        C,D=quotient_rectangle(m,q,w)
        out.append(("t=1 collision",len(A),extend(
            adj,[a for a in A if a[0]%m in C],[a for a in A if a[0]%m in D],4)))
    return out,cycle_cases

def main():
    p,f=step_tests()
    print("arc tests: opposite-step point checks",p,"; shift-bound checks",f)
    a,b=median_tests()
    print("median tests: lists",a,"; signed point checks",b)
    print("nonabelian Cayley character:",cayley_character_test())
    print("generalized dihedral character:",dihedral_character_test())
    print("two-orbit nonabelian voltage:",voltage_test())
    rows,cycles=quotient_graph_tests()
    print("quotient cyclic edge-pair selections:",cycles)
    for row in rows:
        print("abelian degree seven:",row)
    print("PASS: finite regressions only; see the complete proofs for unbounded scope.")
if __name__=="__main__":
    main()
