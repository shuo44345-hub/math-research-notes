#!/usr/bin/env python3
"""Exact finite regressions for the separated-four-cycle domination note.

This is not a general graph census or a proof of the published weighted theorem.
No floating point, randomness, optional dependencies, or external data are used.
"""
from fractions import Fraction
from itertools import combinations, product
from collections import deque


def graph(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        assert u != v and v not in adj[u]
        adj[u].add(v)
        adj[v].add(u)
    return adj


def edge_list(adj):
    return [(u, v) for u, nbr in enumerate(adj) for v in sorted(nbr) if u < v]


def squares(adj):
    """All induced squares, represented by their four-vertex sets."""
    opposite = {}
    for w, nbr in enumerate(adj):
        for u, v in combinations(sorted(nbr), 2):
            if v not in adj[u]:
                opposite.setdefault((u, v), []).append(w)
    out = set()
    for (u, v), common in opposite.items():
        for x, y in combinations(common, 2):
            if y not in adj[x]:
                out.add(frozenset((u, v, x, y)))
    return out


def triangle_free(adj):
    return all(not (adj[u] & adj[v]) for u, v in edge_list(adj))


def closed(adj, D):
    return set(D).union(*(adj[d] for d in D))


def induced(adj, V):
    V = sorted(V)
    p = {v: i for i, v in enumerate(V)}
    return graph(len(V), ((p[u], p[v]) for u in V for v in adj[u]
                          if v in p and u < v))


def distances(adj, start):
    dis = {v: 0 for v in start}
    Q = deque(sorted(dis))
    while Q:
        v = Q.popleft()
        for u in sorted(adj[v]):
            if u not in dis:
                dis[u] = dis[v] + 1
                Q.append(u)
    return dis


def sep_at_least(adj, blocks, d):
    blocks = list(blocks)
    return all(all(distances(adj, A).get(x, len(adj) + d) >= d for x in B)
               for A, B in combinations(blocks, 2))


def weights(adj):
    deg = list(map(len, adj))
    w = []
    for v, j in enumerate(deg):
        if j == 0:
            val = 18
        elif j == 1:
            k = deg[next(iter(adj[v]))]
            val = 9 if k == 1 else 8 + k
        else:
            assert 2 <= j <= 4
            val = 10 - j
        w.append(val)
    exc = [a - (10 - j) for a, j in zip(w, deg)]
    assert all(0 <= u <= (8 if j == 0 else 3 if j == 1 else 0)
               for u, j in zip(exc, deg))
    return sum(w), sum(exc)


def gamma_small(adj):
    n = len(adj)
    for k in range(n + 1):
        for D in combinations(range(n), k):
            if len(closed(adj, D)) == n:
                return k
    raise AssertionError


def weight_regressions():
    count = 0
    for n in range(6):
        es = list(combinations(range(n), 2))
        for mask in range(1 << len(es)):
            g = graph(n, (e for i, e in enumerate(es) if mask >> i & 1))
            if squares(g):
                continue
            w, exc = weights(g)
            assert w == 6*n + sum(4 - len(a) for a in g) + exc
            assert 18*gamma_small(g) <= w
            count += 1
    # Unrestricted wording would fail on an unmarked C4.
    sq = graph(4, [(0, 1), (1, 2), (2, 3), (0, 3)])
    assert weights(sq)[0] == 32 and gamma_small(sq) == 2
    print("small induced-square-free weighted checks:", count)


def hub_regressions():
    # 0=d, 1=a, 2=o, 3=c, 4=p, 5=q; optional further test vertex 6.
    C = frozenset(range(4))
    fixed = {(0, 1), (1, 2), (2, 3), (0, 3), (0, 4), (0, 5)}
    counts = [0, 0, 0]
    for n in (6, 7):
        opt = [e for e in combinations(range(1, n), 2)
               if e not in fixed and e != (1, 3)]
        for mask in range(1 << len(opt)):
            g = graph(n, list(fixed) + [e for i, e in enumerate(opt)
                                        if mask >> i & 1])
            if max(map(len, g)) > 4:
                continue
            if any(Q != C and Q & C for Q in squares(g)):
                continue
            counts[0] += 1
            outside = set(range(n)) - closed(g, [0])
            bad = [x for x in outside if len(g[x] & g[0]) >= 3]
            hubs = [b for b in range(4, n) if g[b] == set(C)]
            if bad:
                counts[1] += 1
                assert hubs
            for b in hubs:
                counts[2] += 1
                assert all(len(g[x] & g[b]) <= 2
                           for x in set(range(n)) - closed(g, [b]))
    assert counts[1] > 0 and counts[2] > 0
    print("local square/hub checks (admissible,bad,hub):", *counts)


def probability_regressions():
    # Extreme independent selector models; distinct-choice joint losses
    # bound the actual geometry, which may instead have impossible events.
    bounds = []
    for direct in (False, True):
        triples = quartets = 0
        for a in product(range(4), repeat=4):
            if direct:
                # choice 0 removes the outside vertex; 1,2 remove its
                # square neighbor while it survives; 3 retains both.
                if a[0] == 0:
                    continue
                losses = int(a[0] in (1, 2)) + sum(x == 0 for x in a[1:])
            else:
                losses = sum(x == 0 for x in a)
            triples += losses >= 3
            quartets += losses == 4
        ub3 = Fraction(7, 64) if direct else Fraction(1, 16)
        ub4 = Fraction(1, 128) if direct else Fraction(1, 256)
        assert Fraction(triples, 256) <= ub3
        assert Fraction(quartets, 256) <= ub4
        bounds.append(3*ub3 + 5*ub4)
        print("selector model", "direct" if direct else "no-direct",
              "actual triple/quartet counts out of 256:", triples, quartets)
    assert bounds == [Fraction(53, 256), Fraction(47, 128)]
    expected = bounds[0] + (8*bounds[1] - 12*bounds[0])/12
    assert expected == Fraction(47, 192)
    result = Fraction(1, 3) + expected/18
    assert result == Fraction(1199, 3456) < Fraction(71, 200)
    print("excess bound and quantitative constant:", expected, result)


def poly_mul(A, B, p, L):
    C = {}
    for u, a in A.items():
        for v, b in B.items():
            if len(u) + len(v) <= L:
                w = u + v
                C[w] = (C.get(w, 0) + a*b) % p
    return {u: a for u, a in C.items() if a}


def run_regressions():
    # Truncated noncommutative formal expansion; not enumeration of Gamma.
    L, p = 6, 7
    factors = []
    for letter in ("X", "Y"):
        factors.append({"": 1, letter: 1})
        factors.append({letter*i: (-1)**i % p for i in range(L + 1)})
    count = 0

    def visit(word, series):
        nonlocal count
        if word:
            runs = []
            for d in word:
                letter = "XY"[d//2]
                exponent = 1 if d % 2 == 0 else -1
                if runs and runs[-1][0] == letter:
                    runs[-1][1] += exponent
                else:
                    runs.append([letter, exponent])
            monomial = "".join(letter for letter, e in runs)
            coef = 1
            for letter, e in runs:
                coef = coef*e % p
            assert coef and series.get(monomial) == coef
            count += 1
        if len(word) == L:
            return
        for d in range(4):
            if not word or d != (word[-1] ^ 1):
                visit(word + (d,), poly_mul(series, factors[d], p, L))

    visit((), {"": 1})
    assert count == sum(4*3**j for j in range(L))
    print("truncated-algebra reduced words:", count)


def heisenberg(p):
    # A separate, directly checked odd-order base for finite illustration
    # (not the large-girth existence construction in the text).
    def idx(a, b, c):
        return ((a % p)*p + b % p)*p + c % p
    edges = []
    for a, b, c in product(range(p), repeat=3):
        u = idx(a, b, c)
        edges.append((u, idx(a+1, b, c)))
        edges.append((u, idx(a, b+1, c+a)))
    g = graph(p**3, edges)
    assert all(len(a) == 4 for a in g)
    assert len(distances(g, [0])) == len(g)
    assert triangle_free(g) and not squares(g)
    return g


def far_edges(g, k, d):
    # Finite illustration with distance 5, rather than the proof's 10.
    excluded = set()
    selected = []
    for a, b in edge_list(g):
        if a in excluded or b in excluded:
            continue
        selected.append((a, b))
        excluded.update(x for x, ell in distances(g, [a, b]).items() if ell < d)
        if len(selected) == k:
            break
    assert len(selected) == k and sep_at_least(g, selected, d)
    return selected


def check_reduction(g, D):
    assert len(D) == len(set(D))
    assert sep_at_least(g, [(d,) for d in D], 3)
    S = closed(g, D)
    assert len(S) == 5*len(D)
    H = induced(g, set(range(len(g))) - S)
    assert not squares(H)
    assert not H or min(map(len, H)) >= 2
    w, exc = weights(H)
    assert exc == 0
    cut = sum(len(g[v] - S) for v in S)
    assert w == 6*len(H) + cut
    assert w + 18*len(D) <= 6*len(g)


def example_regressions():
    g = heisenberg(11)
    chosen = far_edges(g, 8, 5)
    n = len(g)
    remaining = set(edge_list(g)) - set(chosen)

    edges = list(sorted(remaining))
    blocks = []
    for j, (a, b) in enumerate(chosen):
        s = n+j
        edges.extend([(a, s), (b, s)])
    for j in range(0, len(chosen), 4):
        Q = [n+j+i for i in range(4)]
        blocks.append(Q)
        edges.extend((Q[i], Q[(i+1) % 4]) for i in range(4))
    a = graph(n+len(chosen), edges)
    assert len(a) % 2 == 1 and all(len(x) == 4 for x in a)
    assert len(distances(a, [0])) == len(a)
    assert triangle_free(a)
    assert squares(a) == set(map(frozenset, blocks))
    assert sep_at_least(a, blocks, 5)
    for D in product(*blocks):
        check_reduction(a, D)

    edges = list(sorted(remaining))
    T = []
    Qs = set()
    for j in range(0, len(chosen), 4):
        s = n+5*(j//4)
        t = s+1
        T.append(s)
        u, v = chosen[j]
        edges.extend([(u, s), (v, t)])
        Z = list(range(s+2, s+5))
        for z, (u, v) in zip(Z, chosen[j+1:j+4]):
            edges.extend([(u, z), (v, z), (s, z), (t, z)])
        Qs.update(frozenset((s, t, z, zz)) for z, zz in combinations(Z, 2))
    b = graph(n+5*(len(chosen)//4), edges)
    assert len(b) % 2 == 1 and all(len(x) == 4 for x in b)
    assert len(distances(b, [0])) == len(b)
    assert triangle_free(b) and squares(b) == Qs
    assert all(Q & set(T) for Q in Qs)
    assert sep_at_least(b, [(s,) for s in T], 7)
    for D in product(*(sorted(b[t]) for t in T)):
        check_reduction(b, D)
    print("finite examples (order,squares):", (len(a), len(blocks)), (len(b), len(Qs)))
    print("all 16 center assignments for each finite example checked")


if __name__ == "__main__":
    weight_regressions()
    hub_regressions()
    probability_regressions()
    run_regressions()
    example_regressions()
    print("PASS: exact finite illustrations; general claims are deductive.")
