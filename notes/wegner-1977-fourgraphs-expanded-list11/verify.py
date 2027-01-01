#!/usr/bin/env python3
"""Auxiliary checks for the mathematical proof; no finite test is used as a proof."""
from collections import defaultdict
from itertools import combinations, product
from random import Random


def adjacency(n, edges):
    a = [set() for _ in range(n)]
    for x, y in edges:
        assert x != y
        a[x].add(y)
        a[y].add(x)
    return a


def square(g):
    return [(set(g[v]) | set().union(*(g[w] for w in g[v]))) - {v}
            for v in range(len(g))]


def check_occurrences():
    # The four positions are cyclic.  Every non-direct position has degree
    # at most one in the duplicate-link graph.  The direct one, if any,
    # can have degree at most two, or at most one when there is one triangle.
    cycle = [(i, (i + 1) % 4) for i in range(4)]
    count = equal = 0
    for mask in range(1, 16):
        present = {i for i in range(4) if (mask >> i) & 1}
        for edge_mask in range(16):
            e = [uv for j, uv in enumerate(cycle) if (edge_mask >> j) & 1]
            if any(not set(uv) <= present for uv in e):
                continue
            deg = {i: sum(i in uv for uv in e) for i in present}
            for direct in [-1] + sorted(present):
                if any(deg[i] > (2 if i == direct else 1) for i in present):
                    continue
                count += 1
                assert len(e) <= len(present) - 1
                # With one triangle every position has at most one link.
                if max(deg.values()) <= 1 and len(e) == len(present) - 1:
                    equal += 1
                    assert len(present) in (1, 2)
    return count, equal


def check_low_degree_patterns():
    """Check the numerical absorption in (1a) for all feasible patterns."""
    count = cycles = 0
    for d in (3, 4):
        for neighbor_degrees in product(range(2, 5), repeat=d):
            deficit = sum(4 - z for z in neighbor_degrees)
            for t in range(d + 1):
                for c in (0, 1):
                    if c and neighbor_degrees.count(2) < d - 1:
                        continue
                    count += 1
                    cycles += c
                    bound = 3 * d - t - deficit + c
                    assert bound <= 12
                    if d <= 3:
                        assert bound <= 9
                    elif min(neighbor_degrees) <= 3:
                        assert bound <= 11
    return count, cycles


def check_mixed_graph(g):
    """Only use on known plane 3/4-face examples (not a planarity test)."""
    h = square(g)
    for v, a in enumerate(g):
        assert len(a) <= 4 and len(h[v]) <= 12
        if len(a) <= 3:
            assert len(h[v]) <= 9
        elif any(len(g[u]) <= 3 for u in a):
            assert len(h[v]) <= 11
    return len(g)


def small_cycle_examples():
    # K_(2,r) with its parallel paths all length two is a planar
    # quadrangulation.  Adding the pole edge divides one 4-face into two
    # triangles, provided that the degree cap is retained.
    count = vertices = 0
    for pole_edge in (False, True):
        for r in (2, 3, 4):
            if r + int(pole_edge) > 4:
                continue
            edges = [(p, j) for p in (0, 1) for j in range(2, r + 2)]
            if pole_edge:
                edges.append((0, 1))
            g = adjacency(r + 2, edges)
            h = square(g)
            assert all(len(a) == r + 1 for a in h)
            for v in (0, 1):
                if len(g[v]) >= 3:
                    d = len(g[v])
                    t = 2 * int(pole_edge)
                    c = 1  # full cycle of the occurrences of the other pole
                    deficit = sum(4 - len(g[u]) for u in g[v])
                    assert len(h[v]) <= 3 * d - t - deficit + c
            vertices += check_mixed_graph(g)
            count += 1
    return count, vertices


def list_extension(g, lists):
    """Lemma 5 and Section 5 extension, for the join of K3 with g."""
    n = 6
    assert len(g) == n and all(len(lists[u]) >= len(g[u]) + 2 for u in range(n))
    assert all(len(lists[t]) >= 8 for t in range(n, n + 3))
    use = {}
    if max(len(lists[t]) for t in range(n, n + 3)) < 9:
        target = lists[n]
        pair = next(((u, v) for u, v in combinations(range(n), 2)
                     if v not in g[u] and len(g[u]) + len(g[v]) >= 5), None)
        if pair is None:
            assert all(len(g[u]) == 2 for u in range(n))
            p = (0, 2, 4)
            assert all(v not in g[u] for u, v in combinations(p, 2))
        else:
            p = pair
        for u in p:
            spare = lists[u] - target
            if spare:
                use[u] = min(spare)
                break
        if not use:
            for u, v in combinations(p, 2):
                common = lists[u] & lists[v]
                if common:
                    use[u] = use[v] = min(common)
                    break
        assert use
    for u in range(n):
        if u not in use:
            free = lists[u] - {use[v] for v in g[u] if v in use}
            assert free
            use[u] = min(free)
    left = [lists[t] - {use[u] for u in range(n)} for t in range(n, n + 3)]
    assert min(map(len, left)) >= 2 and max(map(len, left)) >= 3
    triple = next(((x, y, z) for x in sorted(left[0]) for y in sorted(left[1])
                   for z in sorted(left[2]) if len({x, y, z}) == 3), None)
    assert triple is not None
    for t, c in enumerate(triple, n):
        use[t] = c
    assert all(use[v] in lists[v] for v in range(n + 3))
    assert all(use[u] != use[v] for u in range(n) for v in g[u])
    assert len(set(triple)) == 3
    assert all(use[u] != use[t] for u in range(n) for t in range(n, n + 3))


def check_six_graphs():
    cyc = {tuple(sorted((i, (i + 1) % 6))) for i in range(6)}
    extra = sorted(set(combinations(range(6), 2)) - cyc)
    assert len(extra) == 9
    rng = Random(20270101)
    cycles = pairs = complete = tests = 0
    for mask in range(1 << len(extra)):
        edges = cyc | {e for i, e in enumerate(extra) if (mask >> i) & 1}
        g = adjacency(6, edges)
        if len(edges) == 15:
            complete += 1
            continue
        good = any(v not in g[u] and len(g[u]) + len(g[v]) >= 5
                   for u, v in combinations(range(6), 2))
        if len(edges) == 6:
            cycles += 1
            assert not good
        else:
            assert good
            pairs += 1
        for q in range(12):
            # Both highly overlapping and dispersed lists, with some cases
            # in which a triangle vertex begins with a ninth color.
            pot = (8, 10, 15, 25)[q % 4]
            lists = [set(rng.sample(range(pot), len(g[u]) + 2)) for u in range(6)]
            lists += [set(rng.sample(range(pot), 8)) for _ in range(3)]
            if q % 3 == 0 and pot >= 9:
                lists[6] = set(rng.sample(range(pot), 9))
            list_extension(g, lists)
            tests += 1
    assert (cycles, pairs, complete) == (1, 510, 1)
    return cycles, pairs, complete, tests


def alternating(e, f):
    # For four distinct endpoints on a disk boundary in order 0..5, an
    # endpoint pair separates the other pair iff exactly one lies between.
    a, b = sorted(e)
    x, y = f
    return len({a, b, x, y}) == 4 and ((a < x < b) != (a < y < b))


def check_chords():
    edge = (0, 3)
    forcing = {f for f in combinations(range(6), 2) if alternating(edge, f)}
    assert forcing == {(1, 4), (1, 5), (2, 4), (2, 5)}
    return len(forcing)


def cube_dual(m):
    """The dual of an m-by-m grid on each of a cube's six faces."""
    cells = []
    for axis in range(3):
        r, s = [a for a in range(3) if a != axis]
        for side in (0, m):
            for i in range(m):
                for j in range(m):
                    cell = []
                    for di, dj in ((0, 0), (1, 0), (1, 1), (0, 1)):
                        vertex = [0, 0, 0]
                        vertex[axis] = side
                        vertex[r] = i + di
                        vertex[s] = j + dj
                        cell.append(tuple(vertex))
                    cells.append(cell)
    edge_cells = defaultdict(list)
    vertex_cells = defaultdict(set)
    for i, cell in enumerate(cells):
        for j, a in enumerate(cell):
            b = cell[(j + 1) % 4]
            edge_cells[tuple(sorted((a, b)))].append(i)
            vertex_cells[a].add(i)
    assert all(len(pair) == 2 for pair in edge_cells.values())
    edges = [tuple(sorted(pair)) for pair in edge_cells.values()]
    assert len(set(edges)) == len(edges)
    g = adjacency(len(cells), edges)
    assert len(g) == 6 * m * m and all(len(a) == 4 for a in g)
    reached = {0}
    stack = [0]
    while stack:
        v = stack.pop()
        for w in g[v] - reached:
            reached.add(w)
            stack.append(w)
    assert len(reached) == len(g)
    assert all(len(c) in (3, 4) for c in vertex_cells.values())
    triangles = [set(c) for c in vertex_cells.values() if len(c) == 3]
    assert len(triangles) == 8
    h = square(g)
    t = [sum(v in c for c in triangles) for v in range(len(g))]
    for v in range(len(g)):
        assert len(h[v]) <= 12 - t[v]
    eq = 0
    for triangle in triangles:
        assert all(len(g[v] & triangle) == 2 for v in triangle)
        if all(t[v] == 1 and len(h[v]) == 11 for v in triangle):
            us = set().union(*(g[v] - triangle for v in triangle))
            assert len(us) == 6
            assert all(len(g[u] & us) == 1 for u in us)
            assert all(us <= h[v] for v in triangle)
            assert any((us - {u}) - h[u] for u in us)
            eq += 1
    mesh_id = {v: i for i, v in enumerate(sorted(vertex_cells))}
    mesh_edges = [(mesh_id[a], mesh_id[b]) for a, b in edge_cells]
    mesh = adjacency(len(mesh_id), mesh_edges)
    assert sum(len(a) == 3 for a in mesh) == 8 and all(len(a) in (3, 4) for a in mesh)
    return len(g), eq, check_mixed_graph(mesh)


def main():
    a, b = check_occurrences()
    print("occurrence-position cases:", a, "matching-equality cases:", b)
    lp, cyc = check_low_degree_patterns()
    print("low-degree and cycle-correction patterns:", lp, "cycle cases:", cyc)
    sm, sv = small_cycle_examples()
    print("small degree-two-intermediary examples:", sm, "vertices:", sv)
    c, p, k, tests = check_six_graphs()
    print("six-cycle supergraphs: cycle", c, "degree-sum pair", p, "complete", k)
    print("explicit list-extension regression cases:", tests)
    print("forced alternating chords for an opposite pair:", check_chords())
    samples = [cube_dual(m) for m in range(1, 13)]
    print("cube-grid duals:", len(samples), "vertices tested:", sum(n for n, e, p in samples))
    print("triangle equality configurations checked:", sum(e for n, e, p in samples))
    print("cube-grid primal meshes:", len(samples), "vertices tested:", sum(p for n, e, p in samples))
    print("All auxiliary assertions passed.")


if __name__ == "__main__":
    main()
