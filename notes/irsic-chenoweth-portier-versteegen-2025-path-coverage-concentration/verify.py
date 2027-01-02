#!/usr/bin/env python3
"""Exact small-instance checks; not a substitute for the asymptotic proof."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb, factorial, prod


def prufer_tree(n, code):
    deg = [1] * n
    for v in code:
        deg[v] += 1
    edges = []
    for v in code:
        u = next(i for i in range(n) if deg[i] == 1)
        edges.append(tuple(sorted((u, v))))
        deg[u] -= 1
        deg[v] -= 1
    edges.append(tuple(i for i in range(n) if deg[i] == 1))
    return tuple(sorted(edges))


def adjacency(n, edges):
    adj = [[] for _ in range(n)]
    for i, (u, v) in enumerate(edges):
        adj[u].append((v, i))
        adj[v].append((u, i))
    return adj


def all_paths(n, edges):
    adj = adjacency(n, edges)
    out = []
    for a in range(n):
        todo = [(a, -1, 1 << a, 0)]
        while todo:
            v, parent, vs, es = todo.pop()
            if a < v:
                out.append((vs, es))
            for w, i in adj[v]:
                if w != parent:
                    todo.append((w, v, vs | (1 << w), es | (1 << i)))
    assert len(out) == comb(n, 2)
    return out


def best(n, paths, ell, cut):
    candidates = [(vs, es) for vs, es in paths
                  if es.bit_count() >= ell and not es & cut]
    groups = [[(vs, es) for vs, es in candidates if vs >> i & 1]
              for i in range(n)]

    @lru_cache(None)
    def rec(left):
        if not left:
            return (0, 0)
        b = left & -left
        i = b.bit_length() - 1
        ans = rec(left ^ b)
        for vs, es in groups[i]:
            if left & vs == vs:
                val, used = rec(left ^ vs)
                alt = (val + vs.bit_count(), used | es)
                ans = max(ans, alt)
        return ans

    return rec((1 << n) - 1)


def heights(n, edges, root):
    adj = adjacency(n, edges)
    result = [0] * n

    def go(v, parent):
        result[v] = max((1 + go(w, v) for w, _ in adj[v]
                         if w != parent), default=0)
        return result[v]

    go(root, -1)
    return result


def sizes(n, edges):
    adj = adjacency(n, edges)
    unseen = set(range(n))
    parts = []
    while unseen:
        todo = [min(unseen)]
        unseen.remove(todo[0])
        k = 0
        while todo:
            v = todo.pop()
            k += 1
            for w, _ in adj[v]:
                if w in unseen:
                    unseen.remove(w)
                    todo.append(w)
        parts.append(k)
    return tuple(sorted(parts))


def weight(s):
    return Fraction(s ** (s - 1), factorial(s))


def power(n, r):
    # coefficient of z^n in (sum_{s>=1} weight(s) z^s)^r
    if not r:
        return Fraction(int(n == 0))
    if n < r:
        return Fraction(0)
    return Fraction(r * n ** max(n-r-1, 0),
                    factorial(n-r) * (n if n == r else 1))


def check_series(N=20):
    prev = [Fraction(1)] + [Fraction(0)] * N
    checks = 0
    for r in range(1, N + 1):
        cur = [sum((prev[n-s] * weight(s) for s in range(1, n+1)),
                   Fraction(0)) for n in range(N + 1)]
        for n in range(N + 1):
            assert cur[n] == power(n, r)
            checks += 1
        prev = cur
    print("Borel-Tanner coefficient identities:", checks)


def check_trees(max_n=6):
    trees = cut_pairs = packing_checks = tall_checks = forest_checks = 0
    for n in range(2, max_n + 1):
        forests = Counter()
        for code in product(range(n), repeat=n-2):
            edges = prufer_tree(n, code)
            paths = all_paths(n, edges)
            trees += 1
            opt = [None] + [best(n, paths, ell, 0) for ell in range(1, n+1)]
            for root in range(n):
                hs = heights(n, edges, root)
                for ell in range(1, n+1):
                    assert opt[ell][0] <= 2 * sum(h >= ell//4 for h in hs)
                    tall_checks += 1
            for cut in range(1 << (n-1)):
                remaining = tuple(e for i,e in enumerate(edges) if not cut >> i & 1)
                forests[remaining] += 1
                cut_pairs += 1
                for ell in range(1, n+1):
                    val, used = opt[ell]
                    z, _ = best(n, paths, ell, cut)
                    assert 0 <= val-z <= 2*ell*(used & cut).bit_count()
                    packing_checks += 1
        hist = Counter()
        for es, multiplicity in forests.items():
            ss = sizes(n, es)
            r = len(ss)
            expected = 1 if r == 1 else n**(r-2)*prod(ss)
            assert multiplicity == expected
            hist[ss] += multiplicity
            forest_checks += 1
        for ss, count in hist.items():
            r = len(ss)
            orders = factorial(r)//prod(factorial(v) for v in Counter(ss).values())
            prob = Fraction(count, n**(n-2)*comb(n-1, r-1))
            assert prob == orders*prod(weight(s) for s in ss)/power(n, r)
        print("n =", n, "distinct forests =", len(forests),
              "size multisets =", len(hist))
    print("Pruefer trees:", trees, "tree/cut pairs:", cut_pairs)
    print("Optimal-packing cut checks:", packing_checks)
    print("Rooted tall-fringe checks:", tall_checks)
    print("Forest completion checks:", forest_checks)


def check_long_paths():
    checks = 0
    for L in range(1, 101):
        for ell in range(1, L+1):
            h = ell//4
            for a in range(L+1):
                b = L-a
                tall = 1 + max(0,a-h) + max(0,b-h)
                assert 2*tall >= L+1
                checks += 1
    print("Long-path arm arithmetic checks:", checks)


if __name__ == "__main__":
    check_series()
    check_trees()
    check_long_paths()
    print("All exact finite checks passed.")
