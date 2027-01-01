#!/usr/bin/env python3
"""Finite exact regression tests, not proofs, for the reconstruction identities."""

from collections import Counter
from itertools import combinations, permutations, product
from math import factorial


def make_graph(n, edges):
    g = [set() for _ in range(n)]
    for u, v in edges:
        g[u].add(v)
        g[v].add(u)
    return g


def edges_of(g):
    return [(i, j) for i, adj in enumerate(g) for j in sorted(adj) if i < j]


def colored_code(g, lower=None):
    def rooted(v, parent):
        color = "" if lower is None else ("L" if v in lower else "U")
        return color + "(" + "".join(sorted(rooted(w, v) for w in g[v] if w != parent)) + ")"
    return min(rooted(v, -1) for v in range(len(g)))


def trees_through(nmax):
    trees = [[set()]]
    for n in range(2, nmax + 1):
        reps = {}
        for g in trees:
            for v in range(n - 1):
                h = make_graph(n, edges_of(g) + [(v, n - 1)])
                reps.setdefault(colored_code(h), h)
        trees = list(reps.values())
        yield n, trees


def bipartition(g):
    side = {0}
    seen = {0}
    todo = [0]
    while todo:
        u = todo.pop()
        for v in g[u]:
            if v not in seen:
                if u not in side:
                    side.add(v)
                seen.add(v)
                todo.append(v)
    assert len(seen) == len(g)
    return side, set(range(len(g))) - side


def hypergraph(g, L, U):
    L = sorted(L)
    index = {u: i for i, u in enumerate(L)}
    t = tuple(sum(len(g[v]) == 1 for v in g[u]) for u in L)
    E = {frozenset(index[u] for u in g[v]) for v in U if len(g[v]) >= 2}
    assert len(E) == sum(len(g[v]) >= 2 for v in U)
    assert sum(len(e) - 1 for e in E) == len(L) - 1
    return t, E


def prefix(t, E, k):
    out = Counter()
    for order in permutations(range(len(t)), k):
        seen = set()
        a = []
        for i in order:
            seen.add(i)
            a.append(t[i] + sum(i in e and e <= seen for e in E))
        out[tuple(a)] += 1
    return out


def brute_pointed(g, L, U):
    m = len(L)
    out = Counter()
    for f in product(range(m), repeat=len(g)):
        if len(set(f)) != m:
            continue
        if any(f[u] > f[v] for u in L for v in g[u]):
            continue
        minima_counts = [0] * m
        for u in L:
            minima_counts[f[u]] += 1
        for v in U:
            if all(f[u] != f[v] for u in g[v]):
                minima_counts[f[v]] += 1
        if minima_counts != [1] * m:
            continue
        sizes = tuple(f.count(i) - 1 for i in range(m))
        out[sizes] += 1
    return out


def identity_prefix(t, E):
    """Check (9) for all prefix sizes; it does not require t_i distinct."""
    m = len(t)
    for k in range(2, m + 1):
        base = prefix(t, {e for e in E if len(e) < k}, k)
        act = prefix(t, E, k)
        desired = Counter()
        for e in E:
            if len(e) == k:
                for order in permutations(sorted(e)):
                    a = tuple(t[i] for i in order)
                    shifted = a[:-1] + (a[-1] + 1,)
                    desired[shifted] += 1
                    desired[a] -= 1
        act.subtract(base)
        act = {k: v for k, v in act.items() if v}
        desired = {k: v for k, v in desired.items() if v}
        assert act == desired


def degree_hist(g, part, keep):
    return Counter(len(g[v] & keep) for v in part & keep if g[v] & keep)


def submultiset(a, b):
    c = a.copy()
    c.subtract(b)
    assert all(v >= 0 for v in c.values())
    return +c


def reconstruct_ideal(g, L, U, double):
    """Graph reconstruction from residual degree-histogram data."""
    core = {u for u in U if len(g[u]) >= 2}
    keep0 = set(range(len(g)))
    if not core:
        assert len(L) == 1
        return
    label = {len(g[u]): u for u in core}
    assert len(label) == len(core)
    H = {d: set() for d in label}
    T = {}
    resid = {}
    initial_L = degree_hist(g, L, keep0)
    initial_U = degree_hist(g, U, keep0)
    for d, u in label.items():
        keep = keep0 - {u} - g[u]
        resid[d] = keep
        T[d] = submultiset(initial_L, degree_hist(g, L, keep))
        h = submultiset(initial_U, Counter({d: 1}))
        hp = degree_hist(g, U, keep)
        next_c = 0
        for k in range(max(initial_U), 0, -1):
            c = h[k] + next_c - hp[k]
            assert 0 <= c <= h[k]
            if k in label and c:
                H[d].add(k)
            next_c = c
        assert next_c == sum(len(g[v] & keep) == 0 for v in U & keep)
        assert H[d] == {e for e, v in label.items() if v != u and g[u] & g[v]}
    assert all(d in H[e] for d in H for e in H[d])

    cliques = []
    for k in range(2, len(label) + 1):
        for cc in combinations(sorted(label), k):
            C = set(cc)
            if (all(e in H[d] for d, e in combinations(cc, 2))
                    and not any(C <= H[e] for e in H if e not in C)):
                cliques.append(C)
    core_degrees = sorted(label)
    new_id = {d: i for i, d in enumerate(core_degrees)}
    new_L = set()
    new_edges = []
    next_vertex = len(core)
    remaining = {d: T[d].copy() for d in core_degrees}
    for C in cliques:
        u, v = sorted(C)[:2]
        if double:
            keep = resid[u]
            vv = label[v]
            dv = len(g[vv] & keep)
            assert dv == v - 1 and dv >= 2
            assert sum(len(g[w] & keep) == dv for w in U & keep) == 1
            keep2 = keep - {vv} - g[vv]
            second = submultiset(degree_hist(g, L, keep), degree_hist(g, L, keep2))
            common = submultiset(T[v], second)
            assert sum(common.values()) == 1
            e = next(iter(common))
        else:
            e = len(C)
        z = next_vertex
        next_vertex += 1
        new_L.add(z)
        for d in C:
            new_edges.append((new_id[d], z))
            remaining[d] = submultiset(remaining[d], Counter({e: 1}))
        for _ in range(e - len(C)):
            new_edges.append((z, next_vertex))
            next_vertex += 1
    for d, hist in remaining.items():
        for e, count in hist.items():
            for _ in range(count):
                z = next_vertex
                next_vertex += 1
                new_L.add(z)
                new_edges.append((new_id[d], z))
                for _ in range(e - 1):
                    new_edges.append((z, next_vertex))
                    next_vertex += 1
    new_g = make_graph(next_vertex, new_edges)
    assert len(new_g) == len(g)
    assert colored_code(new_g, new_L) == colored_code(g, L)


def large_examples():
    # Distinct pendant counts; lower-side size five, matching five.
    m = 5
    es = []
    last = m
    for i in range(m - 1):
        es.extend(((i, last), (i + 1, last)))
        last += 1
    for i in range(m):
        for _ in range(i + 1):
            es.append((i, last))
            last += 1
    yield make_graph(last, es), set(range(m)), "pendant"

    # Nonleaf upper degrees distinct; then separated, with upper leaves.
    for double in (False, True):
        m = 5
        es = []
        last = m
        L = set()
        for i in range(m - 1):
            z = last
            last += 1
            L.add(z)
            es.extend(((i, z), (i + 1, z)))
            if double:
                for _ in range(i + 1):
                    es.append((z, last))
                    last += 1
        for i in range(m):
            have = int(i > 0) + int(i < m - 1)
            target = (3 + 2*i) if double else (2 + i)
            for j in range(target - have):
                z = last
                last += 1
                L.add(z)
                es.append((i, z))
                if double:
                    for _ in range(j % 3):
                        es.append((z, last))
                        last += 1
        yield make_graph(last, es), L, "double" if double else "single"


def main():
    known = [1, 1, 2, 3, 6, 11, 23, 47, 106]
    counters = Counter()
    seen4 = {}
    for n, trees in trees_through(10):
        assert len(trees) == known[n - 2]
        counters["trees"] += len(trees)
        for g in trees:
            L0, U0 = bipartition(g)
            for L, U in ((L0, U0), (U0, L0)):
                t, E = hypergraph(g, L, U)
                m = len(L)
                counters["orientations"] += 1
                if n <= 7 and m <= 4:
                    assert brute_pointed(g, L, U) == prefix(t, E, m)
                    counters["brute"] += 1
                if m == 4:
                    F = prefix(t, E, m)
                    sig = (n, tuple(sorted(F.items())))
                    code = colored_code(g, L)
                    assert sig not in seen4 or seen4[sig] == code
                    seen4[sig] = code
                    identity_prefix(t, E)
                    counters["four"] += 1
                if len(set(t)) == m:
                    identity_prefix(t, E)
                    counters["distinct_pendant"] += 1
                deg = [len(g[u]) for u in U]
                core = sorted(d for d in deg if d >= 2)
                if len(core) == len(U) and len(set(core)) == len(core):
                    reconstruct_ideal(g, L, U, False)
                    counters["single"] += 1
                if all(d >= 3 for d in core) and all(b-a >= 2 for a, b in zip(core, core[1:])):
                    reconstruct_ideal(g, L, U, True)
                    counters["double"] += 1

    for g, L, reg in large_examples():
        U = set(range(len(g))) - L
        t, E = hypergraph(g, L, U)
        if reg == "pendant":
            assert len(set(t)) == len(t)
            identity_prefix(t, E)
        else:
            reconstruct_ideal(g, L, U, reg == "double")
        print(f"Larger {reg} example: {len(g)} vertices; exact checks passed.")

    print(f"Unlabelled trees of orders 2..10: {counters['trees']}; both orientations {counters['orientations']}.")
    print(f"Independent brute pointed maps: {counters['brute']}; four-minima tests {counters['four']}, distinct codes {len(seen4)}.")
    print(f"Distinct-pendant identities: {counters['distinct_pendant']}; single-delete {counters['single']}; double-delete {counters['double']}.")
    print("PASS (finite exact regression checks only).")


if __name__ == "__main__":
    main()
