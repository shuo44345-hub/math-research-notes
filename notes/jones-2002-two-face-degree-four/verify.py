#!/usr/bin/env python3
"""Finite regression checks for the two-face-cover note (not a proof)."""
from collections import Counter
from itertools import combinations, product


def edge(a, b):
    assert a != b
    return tuple(sorted((a, b)))


def subsets(xs):
    xs = tuple(sorted(xs))
    for s in range(len(xs) + 1):
        for chosen in combinations(xs, s):
            yield frozenset(chosen)


def adj(vertices, edges):
    g = {v: set() for v in vertices}
    for a, b in edges:
        g[a].add(b)
        g[b].add(a)
    return g


def components(vertices, edges):
    g = adj(vertices, edges)
    unseen = set(vertices)
    result = []
    while unseen:
        start = min(unseen)
        stack = [start]
        c = {start}
        unseen.remove(start)
        while stack:
            v = stack.pop()
            for w in g[v] & unseen:
                unseen.remove(w)
                c.add(w)
                stack.append(w)
        result.append(c)
    return result


def induced(edges, vertices):
    return {e for e in edges if set(e) <= vertices}


def forest(vertices, edges):
    return len(edges) == len(vertices) - len(components(vertices, edges))


def cutsize(edges, shore):
    return sum((a in shore) != (b in shore) for a, b in edges)


def essential(vertices, edges):
    # One representative of each complementary cut.
    anchor = min(vertices)
    for shore0 in subsets(vertices - {anchor}):
        shore = shore0 | {anchor}
        if shore == vertices:
            continue
        c = cutsize(edges, shore)
        if c < 3 or (c < 4 and 2 <= len(shore) <= len(vertices)-2):
            return False
    return True


def prism(m, r=0, layers=0):
    u = lambda i: i % m
    v = lambda i: m+i % m
    V = set(range(2*m))
    E = {edge(w(i), w(i+1)) for w in (u, v) for i in range(m)}
    E |= {edge(u(i), v(i)) for i in range(m)}
    F = [[u(i), u(i+1), v(i+1), v(i)] for i in range(m)]
    for side, w in enumerate((u, v)):
        if side < layers:
            assert m >= 5*r+3
            for j in range(r):
                a = 5*j
                E.add(edge(w(a), w(a+3)))
                ear = [w(a+h) for h in range(4)]
                F.append(ear if side else ear[::-1])
            omit = {5*j+h for j in range(r) for h in (1,2)}
            residual = [w(i) for i in range(m) if i not in omit]
        else:
            residual = [w(i) for i in range(m)]
        # side quadrilaterals run forward across each top edge, backward
        # across each bottom edge, so orient the remaining faces oppositely.
        F.append(residual if side else residual[::-1])
    return V, E, F


def verify_prism_examples():
    count = high_total = 0
    for r in range(2,9):
        for m in (5*r+3, 5*r+4, 6*r+4):
            for layers in (1,2):
                V,E,F = prism(m,r,layers)
                g = adj(V,E)
                high = {x for x in V if len(g[x]) == 4}
                assert len(high) == 2*r*layers
                assert all(3 <= len(g[x]) <= 4 for x in V)
                assert all(not (g[a] & g[b]) for a,b in E)
                assert any(len(g[x]) == 3 for x in V)
                # With no triangles, every cubic vertex centers a claw.
                for d in range(3):
                    for removed in combinations(sorted(V),d):
                        keep = V-set(removed)
                        assert len(components(keep,induced(E,keep))) == 1
                assert len(F) == m+2+r*layers
                assert len(V)-len(E)+len(F) == 2
                arcs = Counter()
                for face in F:
                    assert len(face) == len(set(face)) >= 4
                    for a,b in zip(face,face[1:]+face[:1]):
                        assert edge(a,b) in E
                        arcs[a,b] += 1
                assert arcs == Counter({(a,b):1 for a,b in E}
                                       | {(b,a):1 for a,b in E})
                # The last top face is the top residual, immediately before
                # the bottom ears and bottom residual (or just bottom cap).
                top_residual = F[m+r]
                bottom_residual = F[-1]
                cover = [top_residual] + ([bottom_residual] if layers == 2 else [])
                assert high <= set().union(*map(set,cover))
                assert any(high <= set(f) for f in F) == (layers == 1)
                assert max(map(len,F)) <= m < len(F)-1
                count += 1
                high_total += len(high)
    print(f"prism embeddings: {count}; verified 3-connectivity, triangles absent,")
    print(f"  oriented faces, covering faces, nonbased counts; high vertices total {high_total}")


def check_label_logic():
    P = {0,1,2}
    cases = 0
    for S1,S2 in product(subsets(P),repeat=2):
        if not S1 or not S2 or S1 & S2:
            continue
        for T1,T2 in product(subsets(S1),subsets(S2)):
            cases += 1
            both_rules = all(any(q != p for q in Tj)
                             for Ti,Tj in ((T1,T2),(T2,T1))
                             for p in P-Ti)
            assert not both_rules
    print(f"three-cut label logic: {cases} configurations")


def check_cut_algebra():
    cases = 0
    for c0,c1,c2 in product(range(3),repeat=3):
        H = 1+c0+c1+c2
        A = c0+2-c1+c2
        B = c0+2+c1-c2
        if H <= 3 and A >= 3 and B >= 3:
            assert c1 == c2 == 0 and c0 >= 1
            if A >= 4 and B >= 4:
                assert (c0,c1,c2) == (2,0,0)
            cases += 1
    # Four quadrant edges: two crossing two-edge cuts; each quadrant
    # must have cut >= 2 in the graph without the split vertex.
    pairs = list(combinations(range(4),2))
    configs = 0
    for counts in product(range(3),repeat=6):
        if sum(c for (a,b),c in zip(pairs,counts)
               if a//2 != b//2) != 2:
            continue
        if sum(c for (a,b),c in zip(pairs,counts)
               if a%2 != b%2) != 2:
            continue
        ds = [sum(c for ab,c in zip(pairs,counts) if i in ab)
              for i in range(4)]
        if min(ds) < 2:
            continue
        assert ds == [2]*4 and sum(counts) == 4
        assert all(c == 0 for (a,b),c in zip(pairs,counts)
                   if a//2 != b//2 and a%2 != b%2)
        configs += 1
    print(f"split cut algebra: {cases} triples, {configs} crossed-cut configurations")


def contracted(V,E,pair,new):
    a,b = pair
    assert new not in V and edge(a,b) in E
    V2 = V-{a,b}|{new}
    E2 = set()
    for x,y in E:
        xx = new if x in pair else x
        yy = new if y in pair else y
        if xx == yy:
            continue
        e2 = edge(xx,yy)
        assert e2 not in E2, "simple contraction required here"
        E2.add(e2)
    return V2,E2


def split(V,E,z,order):
    assert len(order) == 4 and set(order) == adj(V,E)[z]
    a,b = max(V)+1,max(V)+2
    V2 = V-{z}|{a,b}
    E2 = {e for e in E if z not in e}|{edge(a,b)}
    for x in order[:2]:
        E2.add(edge(x,a))
    for x in order[2:]:
        E2.add(edge(x,b))
    return V2,E2


def check_small_splits():
    cases = 0
    for m in (4,5,6):
        V,E,F = prism(m)
        assert essential(V,E)
        for j in range(m):
            z = 2*m
            V0,E0 = contracted(V,E,{j,j+m},z)
            assert essential(V0,E0)
            order = [(j-1)%m,(j+1)%m,m+(j+1)%m,m+(j-1)%m]
            assert any(essential(*split(V0,E0,z,order[k:]+order[:k]))
                       for k in (0,1))
            cases += 1
    V = set(range(5))
    E = {edge(i,(i+1)%4) for i in range(4)}|{edge(i,4) for i in range(4)}
    assert essential(V,E)
    assert all(not essential(*split(V,E,4,order))
               for order in ([0,1,2,3],[1,2,3,0]))
    print(f"splitting regression: {cases} contracted prisms and exceptional W4")


def check_rooted_and_rounding():
    count = 0
    for N in range(4,1002,2):
        cubic = (N+4)//4
        pack = (N+7)//8
        assert (2*pack < cubic) == (N%8 == 0)
        if N%8 == 0:
            assert 2*pack == cubic-1 == N//4
        count += 1
    for e,o in product(range(41),repeat=2):
        for x in range(123):
            if 3*e+4*o <= 2*x+4 and (x-e+1)%2 == 0:
                assert x >= e+2*o-1
    tested = witnesses = deletion_sets = 0
    for m in (4,6):
        V,E,F = prism(m)
        assert essential(V,E)
        N = len(V)
        for xy in sorted(E):
            tested += 1
            # A rooted set of the claimed size, including both endpoints.
            amount = N//4-1
            L = V-set(xy)
            LE = induced(E,L)
            assert len(components(L,LE)) == 1
            found = False
            for rest in combinations(sorted(L),amount):
                keep = L-set(rest)
                if forest(keep,induced(LE,keep)):
                    found = True
                    witnesses += 1
                    break
            assert found
            if m == 4:
                for X in subsets(LE):
                    remaining = LE-set(X)
                    C = components(L,remaining)
                    b = [len(induced(remaining,c))-len(c)+1 for c in C]
                    o = sum(s%2 for s in b)
                    e = len(C)-o
                    assert (len(X)-e+1)%2 == 0
                    assert sum(cutsize(E,c) for c in C) <= 2*len(X)+4
                    assert 3*e+4*o <= 2*len(X)+4
                    assert len(X) >= e+2*o-1
                    deletion_sets += 1
    print(f"rounding: {count} even orders; parity grid passed")
    print(f"rooted FVS: {witnesses}/{tested} prescribed prism edges; {deletion_sets} cube cut checks")


if __name__ == "__main__":
    check_label_logic()
    check_cut_algebra()
    check_small_splits()
    check_rooted_and_rounding()
    verify_prism_examples()
    print("All finite regression checks passed (not a proof of the unbounded claims).")
