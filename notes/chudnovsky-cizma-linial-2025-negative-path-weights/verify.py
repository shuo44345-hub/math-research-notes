#!/usr/bin/env python3
"""Exact independent permutation verifier for the seven-vertex example."""
from itertools import combinations, permutations
from collections import Counter

V = "ABCabcd"
WEIGHTS = {
    "BC": -3, "Ba": 5, "Bb": 7, "Cc": 8, "Cd": 9,
    "Aa": 4, "Ab": 6, "Ac": 7, "Ad": 8,
}
def edge(x,y):
    return "".join(sorted((x,y)))
def edges(p):
    return tuple(edge(x,y) for x,y in zip(p,p[1:]))
def cost(p):
    return sum(WEIGHTS[e] for e in edges(p))

TABLE = {
    "AB": ("AaB", (9,12,13,14)),
    "AC": ("AaBC", (6,10,15,17)),
    "Aa": ("Aa", (4,17,18,19)),
    "Ab": ("Ab", (6,16,19,21)),
    "Ac": ("Ac", (7,14,18,25)),
    "Ad": ("Ad", (8,15,19,24)),
    "BC": ("BC", (-3,24,26,28,30)),
    "Ba": ("Ba", (5,16,17,18)),
    "Bb": ("Bb", (7,15,18,20)),
    "Bc": ("BCc", (5,16,20,21,34,38)),
    "Bd": ("BCd", (6,17,20,21,33,37)),
    "Ca": ("CBa", (2,14,19,21,33,35)),
    "Cb": ("CBb", (4,12,21,23,31,33)),
    "Cc": ("Cc", (8,13,17,24)),
    "Cd": ("Cd", (9,14,18,23)),
    "ab": ("aAb", (10,12,23,23,25,25)),
    "ac": ("aBCc", (10,11,22,25,26,29,43)),
    "ad": ("aBCd", (11,12,23,25,26,28,42)),
    "bc": ("bBCc", (12,13,20,23,28,31,41)),
    "bd": ("bBCd", (13,14,21,24,27,30,40)),
    "cd": ("cAd", (15,17,22,22,26,26)),
}

def all_paths(s,t):
    # Any simple path has some ordered tuple of distinct intermediate
    # vertices from V\{s,t}. There are finitely many such tuples, and
    # testing each gives an exact enumeration without a pruning heuristic.
    internal = [v for v in V if v not in (s,t)]
    for k in range(len(internal)+1):
        for seq in permutations(internal,k):
            p = s+"".join(seq)+t
            if all(e in WEIGHTS for e in edges(p)):
                yield (cost(p),p)

def main():
    assert len(V)==7 and len(WEIGHTS)==9
    assert sum(w<0 for w in WEIGHTS.values())==1
    pairs = tuple(combinations(V,2))
    assert set(TABLE)=={s+t for s,t in pairs}
    P={(x,x):x for x in V}
    count=0; min_gap=None
    print("pair selected cost second gap paths")
    for s,t in pairs:
        selected,expected=TABLE[s+t]
        choices=sorted(all_paths(s,t))
        assert len(choices)==len({p for _,p in choices})
        assert tuple(w for w,_ in choices)==expected
        assert len(choices)>=2 and choices[0]==(cost(selected),selected)
        gap=choices[1][0]-choices[0][0]
        assert gap>0
        min_gap=gap if min_gap is None else min(gap,min_gap)
        count+=len(choices)
        P[s,t]=selected;P[t,s]=selected[::-1]
        print(s+t,selected,choices[0][0],choices[1][0],gap,len(choices))
    assert count==109 and min_gap==1
    for e in WEIGHTS:
        assert P[e[0],e[1]]==e
    assert all(P[x,y]==P[y,x][::-1] for x in V for y in V)
    subpaths=0
    for p in P.values():
        for i in range(len(p)):
            for j in range(i,len(p)):
                assert P[p[i],p[j]]==p[i:j+1]
                subpaths+=1
    # Independently check intersections on the unoriented system,
    # including the trivial paths: compare both vertex and edge sets.
    unoriented=[P[s,t] for s,t in pairs]+list(V)
    intersections=0
    for p,q in combinations(unoriented,2):
        common=set(p)&set(q)
        if common:
            ix=[i for i,x in enumerate(p) if x in common]
            shared=p[ix[0]:ix[-1]+1]
            assert set(shared)==common
            qx=[i for i,x in enumerate(q) if x in common]
            other=q[qx[0]:qx[-1]+1]
            assert shared in (other,other[::-1])
            assert set(edges(shared))==set(edges(p))&set(edges(q))
            assert P[shared[0],shared[-1]]==shared
            intersections+=1
    # BC belongs to every rooted path tree: one path to its endpoints
    # is the other path followed by this edge.
    for x in V:
        assert P[x,"C"]==P[x,"B"]+"C" or P[x,"B"]==P[x,"C"]+"B"
    comparisons=(("aAb","aBb"),("cAd","cCd"),
                 ("aBCc","aAc"),("bBCd","bAd"))
    algebra=Counter()
    for chosen,alt in comparisons:
        assert P[chosen[0],chosen[-1]]==chosen
        assert len(set(alt))==len(alt) and alt[0]==chosen[0] and alt[-1]==chosen[-1]
        assert cost(chosen)<cost(alt)
        algebra.update(edges(chosen));algebra.subtract(edges(alt))
    assert {e:x for e,x in algebra.items() if x}=={"BC":2}
    print("pairs",len(pairs),"simple paths",count,"minimum gap",min_gap)
    print("oriented subpaths",subpaths,"nonempty unoriented intersections",intersections)
    print("BC persistent for all 7 roots; comparison sum: 2*u_BC < 0")
    print("PASS")

if __name__=="__main__":
    main()
