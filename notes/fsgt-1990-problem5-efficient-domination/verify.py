#!/usr/bin/env python3
"""Exact finite regression for the two efficient-domination constructions."""
from itertools import combinations


def edge(u, v):
    assert u != v
    return (min(u, v), max(u, v))


def make_graph(lengths, stride):
    """Cycle vertices first, then one independent hub per parity triple."""
    cycles = []
    part = {}
    F = set()
    n = 0
    for length in lengths:
        cycle = list(range(n, n + length))
        cycles.append(cycle)
        for i, u in enumerate(cycle):
            part[u] = i % 2
            F.add(edge(u, cycle[(i + 1) % length]))
        n += length
    W = set(range(n))
    S = set()
    hub = {}
    for p in range(2):
        parity_order = [u for cycle in cycles for u in cycle if part[u] == p]
        assert len(parity_order) == 3 * stride
        for r in range(stride):
            members = [parity_order[r + j * stride] for j in range(3)]
            for u in members:
                assert u not in hub
                hub[u] = n
                S.add(edge(u, n))
            part[n] = 1 - p
            n += 1
    D = set(range(len(W), n))
    E = F | S
    assert not F & S and set(hub) == W
    return cycles, W, D, E, F, S, hub, part


def adjacency(vertices, edges):
    adj = {v: set() for v in vertices}
    for a, b in edges:
        assert a != b and a in adj and b in adj
        assert b not in adj[a]
        adj[a].add(b)
        adj[b].add(a)
    return adj


def conflict(e, f, adj):
    """Independent test in the WHOLE original graph."""
    return bool(set(e) & set(f)) or any(v in adj[u] for u in e for v in f)


def conflict_graph(edges, adj):
    ed = sorted(edges)
    pairs = {(e, f) for e, f in combinations(ed, 2) if conflict(e, f, adj)}
    g = {e: set() for e in ed}
    for e, f in pairs:
        g[e].add(f)
        g[f].add(e)
    return g, pairs


def colour_graph(adj, k):
    """Exact deterministic DSATUR search; used only on the finite examples."""
    c = {}
    keys = sorted(adj)

    def search():
        if len(c) == len(keys):
            return True
        v = max(
            (u for u in keys if u not in c),
            key=lambda u: (len({c[w] for w in adj[u] if w in c}), len(adj[u])),
        )
        forbidden = {c[w] for w in adj[v] if w in c}
        used = set(c.values())
        first_unused = min(set(range(k)) - used, default=None)
        for a in range(k):
            if a in forbidden or (a not in used and a != first_unused):
                continue
            c[v] = a
            if search():
                return True
            del c[v]
        return False

    assert search(), "failed to find the claimed colouring of a test graph"
    assert all(c[v] != c[w] for v in adj for w in adj[v])
    return c


def verify(lengths, stride, kf):
    cycles, W, D, E, F, S, hub, part = make_graph(lengths, stride)
    V = W | D
    adj = adjacency(V, E)
    assert all(len(adj[v]) == 3 for v in V)
    assert all(part[u] != part[v] for u, v in E)
    assert all(not (adj[d] & D) for d in D)
    assert all(adj[w] & D == {hub[w]} for w in W)
    seen, stack = set(), [min(V)]
    while stack:
        v = stack.pop()
        if v not in seen:
            seen.add(v)
            stack.extend(sorted(adj[v] - seen))
    assert seen == V
    # In a simple graph a 4-cycle exists iff two distinct vertices share
    # at least two distinct neighbours.
    assert all(len(adj[u] & adj[v]) <= 1 for u, v in combinations(sorted(V), 2))
    assert len(E) * 2 == 3 * len(V)

    JF, pf = conflict_graph(F, adj)
    JS, ps = conflict_graph(S, adj)

    # Formula (1), directly from the cyclic order of edge positions.
    ef = set()
    for cycle in cycles:
        l = len(cycle)
        ed = [edge(u, cycle[(i + 1) % l]) for i, u in enumerate(cycle)]
        for i, j in combinations(range(l), 2):
            if min(j - i, l - (j - i)) <= 2:
                ef.add(tuple(sorted((ed[i], ed[j]))))
    assert pf == ef
    assert max(map(len, JF.values())) <= 4

    # Formula (3), independently from cycle adjacencies and hub triples.
    es = set()
    for u, v in F:
        es.add(tuple(sorted((edge(u, hub[u]), edge(v, hub[v])))))
    for d in sorted(D):
        for u, v in combinations(sorted(adj[d]), 2):
            es.add(tuple(sorted((edge(u, d), edge(v, d)))))
    assert ps == es
    assert all(len(neigh) == 4 for neigh in JS.values())

    colours_f = colour_graph(JF, kf)
    colours_s = colour_graph(JS, 4)
    colours = colours_f | {e: kf + c for e, c in colours_s.items()}
    assert set(colours) == E and max(colours.values()) < kf + 4
    assert all(
        colours[e] != colours[f]
        for e, f in combinations(sorted(E), 2)
        if conflict(e, f, adj)
    )
    return len(V), len(E), len(pf), len(ps)


def main():
    totals = [0, 0, 0, 0]
    for m in range(2, 13):
        r = verify([6 * m], m, 3)
        assert r[0] == 8 * m
        totals = [a + b for a, b in zip(totals, r)]
    print("Family 1: 11 cubic bipartite C4-free graphs, 7-colour witnesses.")
    for m in range(2, 13):
        r = verify([6 * m + 2, 6 * m + 4], 2 * m + 1, 4)
        assert r[0] == 16 * m + 8
        totals = [a + b for a, b in zip(totals, r)]
    print("Family 2: 11 cubic bipartite C4-free graphs, 8-colour witnesses.")
    print("Totals: %d vertices, %d edges, %d F-conflicts, %d S-conflicts." % tuple(totals))
    print("Whole-graph conflict identities, efficient domination and all colours: PASS.")
    print("Finite regression only; no claim of exact chromatic indices.")


if __name__ == "__main__":
    main()
