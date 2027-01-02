#!/usr/bin/env python3
"""Illustrative finite checks for the uncolored chamber-graph proof."""
from collections import defaultdict, deque
from itertools import combinations, permutations, product


def component_sets(vertices, adj, skip=None):
    unseen = set(vertices)
    ans = []
    while unseen:
        start = min(unseen)
        stack = [start]
        unseen.remove(start)
        found = {start}
        while stack:
            v = stack.pop()
            for color, w in adj[v].items():
                if color != skip and w in unseen:
                    unseen.remove(w)
                    found.add(w)
                    stack.append(w)
        ans.append(frozenset(found))
    return set(ans)


def sd_facets(facets):
    return sorted({tuple(tuple(sorted(p[:i]))
                         for i in range(1, len(p)+1))
                   for f in facets for p in permutations(f)})


def chamber_graph(chambers):
    # Chambers are tuples whose slots give the vertex colors.
    k = len(chambers[0])
    panels = defaultdict(list)
    for u, flag in enumerate(chambers):
        assert len(flag) == k
        for i in range(k):
            panels[(i, flag[:i]+flag[i+1:])].append(u)
    adj = [dict() for _ in chambers]
    for (i, _), ends in panels.items():
        assert len(ends) == 2
        u, v = ends
        assert u != v and i not in adj[u] and i not in adj[v]
        adj[u][i] = v
        adj[v][i] = u
    assert all(len(a) == k and len(set(a.values())) == k for a in adj)
    assert len(component_sets(range(len(adj)), adj)) == 1
    return adj


def check_star_components(chambers, adj):
    for i in range(len(chambers[0])):
        stars = defaultdict(set)
        for u, flag in enumerate(chambers):
            stars[flag[i]].add(u)
        assert component_sets(range(len(adj)), adj, i) == {
            frozenset(x) for x in stars.values()}


def square_at(adj, u, i, j):
    vi, vj = adj[u][i], adj[u][j]
    return (set(adj[vi].values()) & set(adj[vj].values())) - {u}


def check_sd(facets):
    chambers = sd_facets(facets)
    adj = chamber_graph(chambers)
    k = len(chambers[0])
    squares = hexagons = 0
    for u in range(len(chambers)):
        for i, j in combinations(range(k), 2):
            square = square_at(adj, u, i, j)
            assert bool(square) == (j-i > 1)
            if square:
                assert square == {adj[adj[u][i]][j]}
                assert square == {adj[adj[u][j]][i]}
                squares += 1
        for i in range(1, k-1):
            cur = u
            walk = [u]
            for rank in (i, i-1)*3:
                cur = adj[cur][rank]
                walk.append(cur)
            assert cur == u and len(set(walk[:-1])) == 6
            hexagons += 1
    check_star_components(chambers, adj)
    return chambers, adj, squares, hexagons


def boundary(d):
    return list(combinations(range(d+2), d+1))


for d in range(1, 5):
    ch, adj, nsq, nhex = check_sd(boundary(d))
    print("Boundary simplex dimension", d, ": chambers", len(ch),
          "square incidences", nsq, "braid incidences", nhex)


# A closed triangulated torus, not a sphere: the mixed theorem's
# balanced normal-pseudomanifold setting also covers this example.
def torus_grid(m):
    def v(i, j):
        return (i % m)*m+(j % m)
    fs = []
    for i, j in product(range(m), repeat=2):
        a, b, c, d = v(i,j), v(i+1,j), v(i+1,j+1), v(i,j+1)
        fs.extend([tuple(sorted((a,b,c))), tuple(sorted((a,c,d)))])
    assert len(set(fs)) == 2*m*m
    return fs


ch, adj, nsq, nhex = check_sd(torus_grid(4))
print("Torus subdivision: chambers", len(ch),
      "square incidences", nsq, "braid incidences", nhex)


# Check the hexagon obstruction for all eight choices of swaps.
# Color 0 belongs to edges of the preceding rank; color 1 is a
# separate alternative for that rank; color 2 labels the other
# three edges. A closed walk must not use a color exactly once.
accepted = []
for switches in product(range(2), repeat=3):
    state = 0
    colors = []
    for s in switches:
        colors.append(state)
        colors.append(2)
        state ^= s
    closed_labels = state == 0
    no_singletons = all(colors.count(c) != 1 for c in set(colors))
    if closed_labels and no_singletons:
        accepted.append(switches)
assert accepted == [(0, 0, 0)]
print("Braid swap patterns: 8 tested, only zero switches admissible")


# A suspension: the chamber graph is the Cartesian product with K2.
ch, adj, _, _ = check_sd(boundary(3))
join = [flag+(("apex", side),) for flag in ch for side in range(2)]
jadj = chamber_graph(join)
k = len(ch[0])
for u in range(len(join)):
    for i in range(k):
        sq = square_at(jadj, u, i, k)
        assert sq == {jadj[jadj[u][i]][k]}
        assert sq == {jadj[jadj[u][k]][i]}
        # Every incident square has two distinct alternating labels.
        for j in range(i+1, k):
            assert bool(square_at(jadj, u, i, j)) == (j-i > 1)
check_star_components(join, jadj)
print("Suspension: chambers", len(join),
      "all cross squares and star components exact")
print("All illustrative exact checks passed.")
