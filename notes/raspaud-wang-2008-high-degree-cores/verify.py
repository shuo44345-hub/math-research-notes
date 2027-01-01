#!/usr/bin/env python3
"""Exact finite regressions for the high-degree-core and low-run proofs.

No graph database, randomized search, floating point, or planarity solver.
Planarity and Jordan separation are established analytically in proof.md.
"""
from itertools import product


def graph(n, edges):
    g = [set() for _ in range(n)]
    for x, y in edges:
        assert 0 <= x < n and 0 <= y < n and x != y
        assert y not in g[x]
        g[x].add(y)
        g[y].add(x)
    return g


def edges(g):
    return [(x, y) for x in range(len(g)) for y in sorted(g[x]) if x < y]


def size(g):
    return sum(map(len, g)) // 2


def high(g):
    return {v for v in range(len(g)) if len(g[v]) >= 4}


def parts(g, subset):
    rem = set(subset)
    out = []
    while rem:
        start = min(rem)
        rem.remove(start)
        component = {start}
        todo = [start]
        while todo:
            v = todo.pop()
            new = g[v] & rem
            rem.difference_update(new)
            component.update(new)
            todo.extend(sorted(new))
        out.append(component)
    return out


def forest(g, subset):
    return all(sum(len(g[v] & c) for v in c) == 2 * (len(c) - 1)
               for c in parts(g, subset))


def independent(g, subset):
    return all(not (g[v] & subset) for v in subset)


def triangle_free(g):
    return all(not (g[x] & g[y]) for x, y in edges(g))


def is_cycle(g, vs):
    return (len(vs) >= 3 and len(vs) == len(set(vs))
            and all(vs[(i+1) % len(vs)] in g[v] for i, v in enumerate(vs)))


def seed_partition(g, R):
    H = high(g)
    assert R <= H
    F = H - R
    assert forest(g, F)
    assert all(len(g[r] - F) <= 1 for r in R)
    # If adding a vertex already creates a cycle, enlarging F later
    # cannot remove that cycle, so a single traversal yields maximality.
    for v in sorted(set(range(len(g))) - H):
        if forest(g, F | {v}):
            F.add(v)
    M = set(range(len(g))) - F
    assert R <= M and forest(g, F)
    assert all(len(g[v] & M) <= 1 for v in M)
    for v in M - R:
        assert len(g[v] & F) >= 2
        assert not forest(g, F | {v})
    return M, F


def cylinder(L, r):
    es = []
    for j in range(r):
        es.extend((j*L+i, j*L+(i+1) % L) for i in range(L))
    es.extend((j*L+i, (j+1)*L+i) for j in range(r-1) for i in range(L))
    return graph(r*L, es)


def double_hub(m):
    L = 2*m+1
    es = edges(cylinder(L, 2))
    top = set(range(0, 2*m, 2))
    bottom = {L+i for i in range(1, 2*m, 2)}
    es.extend((i, 2*L) for i in sorted(top))
    es.extend((i, 2*L+1) for i in sorted(bottom))
    g = graph(2*L+2, es)
    H = top | bottom | {2*L, 2*L+1}
    assert high(g) == H
    assert len(parts(g, H)) == 2 and forest(g, H)
    assert g[2*L] == top and g[2*L+1] == bottom
    assert all(len(g[v] & H) == 1 for v in top | bottom)
    assert len(g) == 4*m+4 and size(g) == 8*m+3
    assert min(map(len, g)) == 3 and max(map(len, g)) == m
    assert triangle_free(g)
    assert is_cycle(g, list(range(L)))
    assert is_cycle(g, [0, 1, L+1, L])
    n, e = len(g), size(g)
    assert 8*n-5*e == 17-8*m < -4
    assert 3*n-2*e == 6-4*m < -1
    assert 4*e-7*n == 4*(m-4)
    if m >= 5:
        assert 4*e > 7*n+1
    seed_partition(g, set())
    return g


def cylinder_seed(L):
    g = cylinder(L, 4)
    H = set(range(L, 3*L))
    assert high(g) == H and len(parts(g, H)) == 1
    assert all(len(g[v] & H) == 3 and len(g[v] - H) == 1 for v in H)
    assert min(map(len, g)) == 3 and triangle_free(g)
    assert len(g) == 4*L and size(g) == 7*L
    # An explicit independent feedback set in the central odd prism:
    # choose alternating rows, leaving the last column unselected.
    R = {L+i for i in range(0, L-1, 2)}
    R.update(2*L+i for i in range(1, L-1, 2))
    assert independent(g, R) and forest(g, H-R)
    assert is_cycle(g, list(range(L, 2*L)))
    assert is_cycle(g, [L, L+1, 2*L+1, 2*L])
    seed_partition(g, R)
    return g, R


def join_witness(L, m):
    t, R = cylinder_seed(L)
    u = double_hub(m)
    n0, n1 = len(t), len(u)
    es = set(edges(t)) | {(x+n0,y+n0) for x,y in edges(u)}
    a, b = 0, 1
    c, d = n0+2*m-1, n0+2*m
    assert max(len(t[a]),len(t[b]),len(u[c-n0]),len(u[d-n0])) == 3
    es.remove((a,b))
    es.remove((c,d))
    p,q = n0+n1,n0+n1+1
    es.update((min(x,y),max(x,y)) for x,y in
              ((a,p),(p,b),(c,q),(q,d),(p,q)))
    g = graph(n0+n1+2, sorted(es))
    assert triangle_free(g) and len(parts(g, set(range(len(g))))) == 1
    assert min(map(len,g)) == 3
    assert high(g) == high(t) | {n0+v for v in high(u)}
    assert len(g) == 4*L+4*m+6 and size(g) == 7*L+8*m+6
    assert 4*size(g)-7*len(g) == 4*m-18 > 1
    sub = set(range(n0,n0+n1)) | {q}
    esub = sum(len(g[v] & sub) for v in sub)//2
    assert len(sub) == 4*m+5 and esub == 8*m+4
    assert 8*len(sub)-5*esub == 20-8*m < -4
    assert 3*len(sub)-2*esub == 7-4*m < -1
    assert is_cycle(g, list(range(L,2*L)))
    L0 = 2*m+1
    assert is_cycle(g, [n0+L0+i for i in range(L0)])
    assert is_cycle(g, [L,L+1,2*L+1,2*L])
    seed_partition(g,R)


def example_cores():
    # K4 with each edge subdivided once; attach private leaves
    # so that precisely this subdivided K4 is the high-degree graph.
    es = []
    for i, (a,b) in enumerate((a,b) for a in range(4) for b in range(a+1,4)):
        es.extend(((a,4+i),(b,4+i)))
    n = 10
    for v in range(10):
        for _ in range(1 if v < 4 else 2):
            es.append((v,n))
            n += 1
    g = graph(n,es)
    assert high(g) == set(range(10)) and triangle_free(g)
    assert 1 not in g[0]
    seed_partition(g,{0,1})
    # A sole cyclic 2-core with one vertex touching a high-degree leaf
    # of H. Vertex zero has only one neighbor outside H.
    es = [(i,(i+1)%5) for i in range(5)] + [(0,5)]
    n = 6
    for v,a in enumerate([1,2,2,2,2,3]):
        for _ in range(a):
            es.append((v,n))
            n += 1
    g = graph(n,es)
    assert high(g) == set(range(6)) and triangle_free(g)
    seed_partition(g,{0})
    print("additional seed illustrations: subdivided K4 and pure cyclic 2-core PASS")


def run_red(labels, cyclic):
    # B = eligible (one blue hub); R = one red hub;
    # N = no hub. Return indices of red low vertices.
    n = len(labels)
    if cyclic and all(c != "B" for c in labels):
        assert "N" in labels
        return {labels.index("N")}
    if cyclic:
        assert any(c != "B" for c in labels)
        start = next(i for i,c in enumerate(labels) if c != "B")
        order = [(start+i)%n for i in range(n)]
    else:
        order = list(range(n))
    result = set()
    next_red = True
    for i in order:
        if labels[i] == "B":
            if next_red:
                result.add(i)
            next_red = not next_red
        else:
            next_red = True
    return result


def check_run(labels, cyclic):
    n = len(labels)
    g = graph(n, [(i,i+1) for i in range(n-1)] +
              ([(0,n-1)] if cyclic else []))
    I = run_red(labels,cyclic)
    assert independent(g,I)
    assert all(labels[v] != "R" for v in I)
    F = set(range(n))-I
    assert forest(g,F)
    assert all(sum(labels[v] == "B" for v in c) <= 1 for c in parts(g,F))
    return I


def test_runs():
    path_tests = cycle_tests = 0
    for n in range(1,10):
        for labels in product("BRN",repeat=n):
            check_run(labels,False)
            path_tests += 1
            if n >= 4:
                # All-saturated cycles need mixed hub colors.
                if "N" not in labels and ("B" not in labels or "R" not in labels):
                    continue
                check_run(labels,True)
                cycle_tests += 1
    print("local path/cycle label strings:",path_tests,cycle_tests)


def odd_three_hub(L, split):
    m = (L-1)//2
    assert L == 2*m+1 and L >= 31
    evens = list(range(0,L,2))
    a,b = evens[:split],evens[split:]
    c = list(range(1,L,2))
    assert min(len(a),len(b),len(c)) >= 4
    es = [(i,(i+1)%L) for i in range(L)]
    for h,seq in enumerate((a,b,c),start=L):
        es.extend((v,h) for v in seq)
    g = graph(L+3,es)
    H = {L,L+1,L+2}
    assert high(g) == H and independent(g,H)
    assert len(g) == L+3 and size(g) == 2*L
    assert triangle_free(g) and min(map(len,g)) == 3
    assert is_cycle(g,list(range(L))) and is_cycle(g,[L+2,1,2,3])
    assert all(len(g[v] & H) == 1 and len(g[v] - H) == 2 for v in range(L))
    assert 8*len(g)-5*size(g) == 24-2*L < -4
    assert 3*len(g)-2*size(g) == 9-L < -1
    assert 5*size(g)-9*len(g) == L-27 > 2
    # Outside hub red, inside hubs blue.
    labels = tuple("R" if i%2 else "B" for i in range(L))
    I = check_run(labels,True) | {L+2}
    assert independent(g,I) and forest(g,set(range(len(g)))-I)


def two_label_chain(k):
    # k disjoint C4s, each alternating two consecutive designated hubs.
    # The bridge constraints form a path, which can be bichromatically
    # oriented. Interior hub degree is four, endpoint degree is two.
    H = set(range(k+1))
    es = []
    low_red = set()
    for i in range(k):
        start = k+1+4*i
        vs = [start+j for j in range(4)]
        es.extend((vs[j],vs[(j+1)%4]) for j in range(4))
        hubs = [i,i+1,i,i+1]
        es.extend(zip(vs,hubs))
        labels = tuple("R" if h%2 else "B" for h in hubs)
        low_red.update(vs[j] for j in check_run(labels,True))
    g = graph(k+1+4*k,es)
    assert triangle_free(g) and independent(g,H)
    assert all(len(g[v]&H)==1 and len(g[v]-H)==2 for v in set(range(len(g)))-H)
    I = {h for h in H if h%2} | low_red
    assert independent(g,I) and forest(g,set(range(len(g)))-I)


def main():
    for m in range(4,41):
        double_hub(m)
    print("double-hub high-degree forests (m=4..40):",37)
    for L in range(5,32,2):
        cylinder_seed(L)
    print("cyclic high-core cylinders (odd L=5..31):",14)
    joined = 0
    for L in range(5,20,2):
        for m in range(5,16):
            join_witness(L,m)
            joined += 1
    print("connected mixed-core witnesses:",joined)
    example_cores()
    test_runs()
    dense = 0
    for L in range(31,82,2):
        for split in range(4,(L+1)//2-3):
            odd_three_hub(L,split)
            dense += 1
    print("dense odd-cycle three-hub partitions:",dense)
    for k in range(1,21):
        two_label_chain(k)
    print("two-label chain illustrations:",20)
    print("PASS: exact finite regressions; general proofs and planarity analytic.")


if __name__ == "__main__":
    main()
