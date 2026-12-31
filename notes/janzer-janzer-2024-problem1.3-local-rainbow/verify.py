#!/usr/bin/env python3
"""Auxiliary finite regressions for the square-root bound; not the proof."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
import random

# ---- Geometry: GF(3) and GF(27) ----

class Field:
    def __init__(self, m):
        assert m in (1, 3)
        self.q = 3**m
        self.m = m
        q = self.q

        def digits(x):
            return [(x // 3**i) % 3 for i in range(m)]

        def number(a):
            return sum((x % 3) * 3**i for i, x in enumerate(a[:m]))

        coeffs = [digits(x) for x in range(q)]
        self.add = [[number([a+b for a,b in zip(x,y)]) for y in coeffs]
                    for x in coeffs]
        self.sub = [[number([a-b for a,b in zip(x,y)]) for y in coeffs]
                    for x in coeffs]
        self.mul = []
        for x in coeffs:
            row = []
            for y in coeffs:
                z = [0]*(2*m-1)
                for i,a in enumerate(x):
                    for j,b in enumerate(y):
                        z[i+j] += a*b
                if m == 3:
                    # t^3-t+1 is irreducible over GF(3); t^3=t-1.
                    for j in range(2*m-2,m-1,-1):
                        z[j-2] += z[j]
                        z[j-3] -= z[j]
                        z[j] = 0
                row.append(number(z))
            self.mul.append(row)
        self.points = list(product(range(q), repeat=2))

    def norm(self, x):
        a,b = x
        return self.add[self.mul[a][a]][self.mul[b][b]]

    def dist(self, x, y):
        return self.norm((self.sub[x[0]][y[0]], self.sub[x[1]][y[1]]))

    def dot(self, x, y):
        return self.add[self.mul[x[0]][y[0]]][self.mul[x[1]][y[1]]]


def geometry():
    inv, directions, row_classes, bisectors, linear_checks, lines, intersections = [0]*7
    for m in (1,3):
        F = Field(m)
        q = F.q
        for a in range(1,q):
            assert sum(F.mul[a][b] == 1 for b in range(1,q)) == 1
            inv += 1
        assert all(F.mul[a][a] != 2 for a in range(q))
        for h in F.points:
            assert (F.norm(h)==0) == (h==(0,0))
            directions += int(h!=(0,0))
        # Translation reduces all circles to those about the origin.
        counts = Counter(map(F.norm, F.points))
        for t in range(q):
            assert counts[t] <= 2*q
            row_classes += 1
        # Translation reduces each bisector to the origin and nonzero h.
        for h in F.points[1:]:
            count = 0
            for x in F.points:
                equal = F.norm(x) == F.dist(x,h)
                # 2*x dot h = N(h).
                assert equal == (F.mul[2][F.dot(x,h)] == F.norm(h))
                linear_checks += 1
                count += equal
            assert count == q
            bisectors += 1
        # All affine lines, vertical or y=mx+b. Translation also reduces
        # every circle-line intersection to this collection.
        affine = [[(b,y) for y in range(q)] for b in range(q)]
        affine += [[(x,F.add[F.mul[slope][x]][b]) for x in range(q)]
                   for slope in range(q) for b in range(q)]
        assert len({frozenset(L) for L in affine}) == q*q+q
        for L in affine:
            assert len(set(L)) == q
            lines += 1
            counts = Counter(map(F.norm,L))
            for t in range(q):
                assert counts[t] <= 2
                intersections += 1
    return inv,directions,row_classes,bisectors,linear_checks,lines,intersections


# ---- Symbolic structural checks ----
# Vertices a,b,c,d,e,f are 0,1,2,3,4,5.
A,B,C,D,E,F = range(6)
PATH = {A,B,C,D}
EDGES = [frozenset(x) for x in ((A,B),(B,C),(C,D),(E,F))]
FLIP = {A:D,B:C,C:B,D:A,E:E,F:F}


def eq(z,x,y):
    assert z != x != y != z
    return z,min(x,y),max(x,y)


IB, IC = eq(B,A,C), eq(C,B,D)


def incident(v, pair):
    return all(v in EDGES[i] for i in pair)


def possible_pairs(v):
    return [p for p in combinations(range(4),2)
            if (v in EDGES[p[0]]) == (v in EDGES[p[1]])]


def true_closure(initial, links):
    """Positive equality transitivity in each row and matched profile bits."""
    found = set(initial)
    while True:
        size = len(found)
        for left,right in links:
            if left in found:
                found.add(right)
            if right in found:
                found.add(left)
        for z in range(6):
            leaves = [v for v in range(6) if v != z]
            for x,y,w in permutations(leaves,3):
                if eq(z,x,y) in found and eq(z,y,w) in found:
                    found.add(eq(z,x,w))
        if len(found)==size:
            return found


def bit_links(v, edge, other, reverse):
    """Both possible ordered endpoint matchings (possibly overcounting)."""
    x,y = sorted(edge)
    p,r = sorted(other,reverse=reverse)
    return [(eq(x,v,y),eq(p,v,r)),(eq(y,v,x),eq(r,v,p))]


def bound_one(x, fixed, facts):
    """Existence of a one-variable restriction of type (A), (B), or (C)."""
    row = False
    bisector = False
    for z,u,w in facts:
        if {z,u,w}-{x} <= fixed:
            if x == z:
                bisector = True
            elif x in (u,w):
                row = True
    return row, bisector


def mirror_edge(edge):
    return frozenset(FLIP[x] for x in edge)


def symbolic():
    types = Counter()
    rich_links = 0
    patterns = 0
    support_checks = 0
    for pat in product(*(possible_pairs(v) for v in range(6))):
        patterns += 1
        s = sum(incident(v,p) for v,p in enumerate(pat))
        assert s in (0,1,2)
        assert all(v in (B,C) for v,p in enumerate(pat) if incident(v,p))
        facts = {eq(v,*sorted((EDGES[p[0]]|EDGES[p[1]])-{v}))
                 for v,p in enumerate(pat) if incident(v,p)}
        assert facts <= {IB,IC} and len(facts)==s
        for v,p in enumerate(pat):
            if incident(v,p):
                continue
            for i,j in (p,p[::-1]):
                edge,other = EDGES[i],EDGES[j]
                assert v not in edge and v not in other
                fixed = set(edge)|{v}
                assert len(fixed)==3
                support_checks += 1
                if s==0:
                    types['s0'] += 1
                    continue
                # Canonicalize mirror cases in the proof.
                flip = (s==1 and IC in facts) or (s==2 and fixed=={B,C,D})
                if flip:
                    root = FLIP[v]
                    ed = mirror_edge(edge)
                    oth = mirror_edge(other)
                    S = {FLIP[x] for x in fixed}
                else:
                    root,ed,oth,S = v,edge,other,fixed
                G = {IB} if s==1 else {IB,IC}
                free = set(range(6))-S
                if s==1 and not {A,B,C} <= S:
                    types['s1 ordinary'] += 1
                    for x in {A,B,C}-S:
                        assert any(bound_one(x,set(range(6))-{x},G))
                    continue
                if S=={A,B,C}:
                    # A fully fixed incident triple. The mirror was normalized.
                    assert root in ({A,C} if s==1 else {A})
                    assert ed == (EDGES[1] if root==A else EDGES[0])
                    assert oth in ({EDGES[2],EDGES[3]} if root==A else {EDGES[3]})
                    for reverse in (False,True):
                        closed = true_closure(G,bit_links(root,ed,oth,reverse))
                        rich_links += 1
                        if oth==EDGES[3]:
                            # At least one true bit on ef means that one free
                            # endpoint has a row-class constraint when the
                            # other is fixed.
                            targets = [t for t in (E,F)
                                       if bound_one(t,set(range(6))-{t},closed)[0]]
                            assert targets
                            if s==2:
                                # Cannot use the same free variable twice: d
                                # is separately restricted in the now fixed row c.
                                assert D in free and bound_one(D,{A,B,C},G)[0]
                            types[f's{s} rich ef'] += 1
                        else:
                            assert root==A and oth==EDGES[2]
                            row,moving = bound_one(D,{A,B,C},closed)
                            if s==1:
                                assert row or moving
                            else:
                                assert eq(C,D,B) in closed and eq(D,A,C) in closed
                                assert row and moving
                            types[f's{s} rich cd'] += 1
                    continue
                assert s==2
                assert {A,B,C} != S and {B,C,D} != S
                free_path = PATH-S
                if len(free_path)==1:
                    x = next(iter(free_path))
                    assert x in (B,C)
                    assert bound_one(x,PATH-{x},G)==(True,True)
                    types['s2 one path free'] += 1
                    continue
                # Every allowed choice of two free path vertices works;
                # the third free vertex of the copy is fixed first.
                for x,y in combinations(sorted(free_path),2):
                    if {x,y}=={B,C}:
                        assert bound_one(C,{A,B,D},G)==(True,True)
                    else:
                        order = {
                            (A,B):(B,A), (A,C):(C,A), (A,D):(A,D),
                            (B,D):(B,D), (C,D):(C,D),
                        }[(x,y)]
                        u,w = order
                        fixed_path = PATH-{u,w}
                        assert any(bound_one(u,fixed_path,G))
                        assert any(bound_one(w,fixed_path|{u},G))
                    types['s2 two path free'] += 1
    assert patterns==324
    assert set(types)=={'s0','s1 ordinary','s1 rich cd','s1 rich ef',
                        's2 rich cd','s2 rich ef','s2 one path free',
                        's2 two path free'}
    return patterns,support_checks,rich_links,types


# ---- Realized colorings and exact local-lemma arithmetic ----

def actual():
    rng = random.Random(31415926)
    field = Field(1)
    copies = 0
    bad_small_palette = 0
    actual_good = 0
    for n in (6,7,8,9):
        for k in (1,2,128):
            points = field.points[:n]
            palette = {}
            marker = {}
            I = {(v,x):field.dist(points[v],points[x])
                 for v in range(n) for x in range(n) if v!=x}
            for v in range(n):
                for x,y in combinations(range(n),2):
                    if v in (x,y):
                        other = y if v==x else x
                        palette[v,x,y]=(0,I[v,other])
                    else:
                        marker[v,x,y]=(I[x,v]==I[x,y],I[y,v]==I[y,x])
                        palette[v,x,y]=(1,marker[v,x,y],rng.randrange(k))
            for a,b,c,d,e,f in permutations(range(n),6):
                if a>d or e>f:
                    continue # path reversal and isolated edge reversal
                V = (a,b,c,d,e,f)
                H = [tuple(sorted(x)) for x in ((a,b),(b,c),(c,d),(e,f))]
                copies += 1
                coll = []
                for v in V:
                    colors = [palette[v,*edge] for edge in H]
                    pairs = [(i,j) for i,j in combinations(range(4),2)
                             if colors[i]==colors[j]]
                    coll.append(pairs)
                if all(coll):
                    assert k<128
                    bad_small_palette += 1
                    # Reconstruct a retained event in these realized cases.
                    for v,pairs in zip(V,coll):
                        i,j = pairs[0]
                        x,y = H[i]
                        u,w = H[j]
                        assert (v in (x,y))==(v in (u,w))
                        if v not in (x,y):
                            assert marker[v,x,y]==marker[v,u,w]
                elif k==128:
                    actual_good += 1
    return copies,bad_small_palette,actual_good


def arithmetic():
    C0 = 240*6**6  # Include both endpoint correspondences in rich supports.
    c = 1000
    lhs = 24*C0*(Fraction(1,c**6)+Fraction(18,c**5)+Fraction(326,c**4))
    assert lhs < Fraction(1,2)
    return lhs


if __name__=='__main__':
    inv,directions,classes,bisectors,linear,lines,cross = geometry()
    pats,supp,links,typ = symbolic()
    copies,bad,good = actual()
    bound = arithmetic()
    print('GF(3), GF(27): inverses',inv,'; anisotropic nonzero vectors',directions)
    print('Circle classes',classes,'; bisectors',bisectors,'; linear equalities',linear)
    print('All affine lines',lines,'; circle-line intersections',cross)
    print('Collision patterns',pats,'; specified variable supports',supp,'; rich endpoint matchings',links)
    print('Symbolic case counts:',', '.join(f'{k}={typ[k]}' for k in sorted(typ)))
    print('Realized sample copies',copies,'; bad small-palette copies',bad,'; good 128-R-palette sample copies',good)
    print('Local-lemma weight-sum bound:',str(bound),'< 1/2')
    print('PASS (finite regressions; mathematical proof is all-input and independent of computation)')
