#!/usr/bin/env python3
"""Finite illustrations of the local-cut and two-auxiliary-graph proof.
Only Python's standard library is used. These tests are not the proof.
"""
from itertools import combinations


def edge(x, y):
    assert x != y
    return tuple(sorted((x, y)))


def neighbors(n, edges):
    adj = [set() for _ in range(n)]
    for x, y in edges:
        assert 0 <= x < y < n
        adj[x].add(y)
        adj[y].add(x)
    return adj


def local_cut(adj, reverse=False):
    n = len(adj)
    side = [0] * n
    order = list(range(n))
    if reverse:
        order.reverse()
    flips = 0
    while True:
        for v in order:
            cross = sum(side[w] != side[v] for w in adj[v])
            if 2 * cross < len(adj[v]):
                side[v] ^= 1
                flips += 1
                break
        else:
            break
    # The cut starts empty; each flip increases its size by >= 1.
    m = sum(map(len, adj)) // 2
    assert flips <= m
    assert all(2 * sum(side[w] != side[v] for w in adj[v])
               >= len(adj[v]) for v in range(n))
    return side


def four_color(vertices, edges):
    adj = {v: set() for v in vertices}
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    order = sorted(vertices, key=lambda v: (-len(adj[v]), v))
    col = {}

    def rec(i):
        if i == len(order):
            return True
        v = order[i]
        forbidden = {col[w] for w in adj[v] if w in col}
        for c in range(4):
            if c not in forbidden:
                col[v] = c
                if rec(i + 1):
                    return True
                del col[v]
        return False

    assert rec(0)
    assert all(col[u] != col[v] for u, v in edges)
    return col


def run(n, edges, reverse=False, choose_reverse=False):
    adj = neighbors(n, edges)
    side = local_cut(adj, reverse)
    selected = [sorted((w for w in adj[v] if side[w] != side[v]),
                       reverse=choose_reverse)[:3] for v in range(n)]
    col = {}
    duplicate_edges = 0
    cases = set()
    for s in (0, 1):
        vertices = [v for v in range(n) if side[v] == s]
        aux = {(u, v) for u, v in edges if side[u] == side[v] == s}
        for v in range(n):
            if side[v] != s:
                # Suppress parallel copies in the auxiliary graph.
                for x, y in combinations(selected[v], 2):
                    e = edge(x, y)
                    duplicate_edges += e in aux
                    aux.add(e)
        own = four_color(vertices, aux)
        col.update({v: 4 * s + c for v, c in own.items()})
    assert len(col) == n and all(0 <= c < 8 for c in col.values())
    assert all(col[u] != col[v] for u, v in edges)
    for v in range(n):
        d = len(adj[v])
        b = sum(side[w] != side[v] for w in adj[v])
        assert len(selected[v]) == min(3, b)
        assert len({col[w] for w in selected[v]}) == min(3, b)
        assert len({col[w] for w in adj[v]}) >= min(3, d)
        cases.add((d, b))
    return duplicate_edges, cases


def subgraphs(host):
    host = sorted(host)
    for mask in range(1 << len(host)):
        yield {e for i, e in enumerate(host) if mask >> i & 1}


def cycle(m):
    return {edge(i, (i + 1) % m) for i in range(m)}


def bipyramid(m):
    # An m-cycle with one apex on either side in a sphere embedding.
    return cycle(m) | {edge(i, a) for i in range(m) for a in (m, m+1)}


def grid(r, c):
    return {edge(i*c+j, i*c+j+1) for i in range(r) for j in range(c-1)} | {
        edge(i*c+j, (i+1)*c+j) for i in range(r-1) for j in range(c)}


def main():
    arithmetic = 0
    for d in range(65):
        for b in range((d + 1)//2, d + 1):
            assert min(3, b) + int(b < d) >= min(3, d)
            arithmetic += 1
    print("integer degree/cross-count cases through degree 64:", arithmetic)

    # All subgraphs are planar by the displayed planar host construction;
    # no planarity-test library or external data is needed.
    tests = [
        ("triangle-bipyramid subgraphs", 5, subgraphs(bipyramid(3))),
        ("octahedron subgraphs", 6, subgraphs(bipyramid(4))),
    ]
    extra = [(0, set()), (1, set())]
    for m in range(3, 13):
        extra.append((m, cycle(m)))
        extra.append((m+1, cycle(m) | {edge(i, m) for i in range(m)}))
        extra.append((m+2, bipyramid(m)))
        extra.append((m+1, {edge(i, m) for i in range(m)}))
    for r, c in ((2, 3), (3, 3), (3, 4), (4, 4)):
        extra.append((r*c, grid(r, c)))
    # Two disjoint cycles and an isolated vertex.
    extra.append((9, cycle(3) | {edge(u+3, v+3) for u, v in cycle(5)}))

    total = configs = duplicates = 0
    all_cases = set()
    for name, n, graphs in tests:
        count = 0
        for edges in graphs:
            count += 1
            for rev in (False, True):
                for rev_pick in (False, True):
                    dup, cases = run(n, edges, rev, rev_pick)
                    configs += 1
                    duplicates += dup
                    all_cases.update(cases)
        total += count
        print(name + ":", count)
    for n, edges in extra:
        for rev in (False, True):
            for rev_pick in (False, True):
                dup, cases = run(n, edges, rev, rev_pick)
                configs += 1
                duplicates += dup
                all_cases.update(cases)
    total += len(extra)
    print("additional explicitly planar examples:", len(extra))
    print("graph instances / cut-and-selection configurations:", total, configs)
    print("duplicate auxiliary edge insertion attempts:", duplicates)
    print("distinct realized (degree, cross-count) cases:", len(all_cases))
    assert {(0, 0), (1, 1), (2, 1), (2, 2), (3, 2), (3, 3),
            (4, 2), (5, 3)} <= all_cases
    print("all proper and all neighborhood-color inequalities verified")


if __name__ == "__main__":
    main()
