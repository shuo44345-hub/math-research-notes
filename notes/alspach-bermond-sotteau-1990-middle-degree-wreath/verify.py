#!/usr/bin/env python3
"""Finite exact regression checks for the constructive proof, no third-party modules."""
from collections import Counter
from functools import reduce


def comp(p, q):
    """Right action, first p then q."""
    return tuple(q[x] for x in p)


def prod(perms, m):
    return reduce(comp, perms, tuple(range(m)))


def inv(p):
    ans = [-1] * len(p)
    for x, y in enumerate(p):
        ans[y] = x
    return tuple(ans)


def swap(m, a, b):
    p = list(range(m))
    p[a], p[b] = p[b], p[a]
    return tuple(p)


def trunc(p, a):
    assert p[a] != a
    return comp(p, swap(len(p), a, p[a]))


def cycle_lengths(p):
    assert sorted(p) == list(range(len(p)))
    todo = set(range(len(p)))
    lengths = []
    while todo:
        x = min(todo)
        y = x
        size = 0
        while y in todo:
            todo.remove(y)
            y = p[y]
            size += 1
        assert y == x
        lengths.append(size)
    return tuple(sorted(lengths))


def regular(rows, m):
    symbols = list(range(m))
    assert len(rows) == m
    assert all(sorted(row) == symbols for row in rows)
    assert all(sorted(row[x] for row in rows) == symbols for x in symbols)


def bipartite_matching(available):
    """Deterministic augmenting paths, returning one column for each row."""
    m = len(available)
    owners = [-1] * m

    def augment(i, used):
        for x in sorted(available[i]):
            if x in used:
                continue
            used.add(x)
            if owners[x] == -1 or augment(owners[x], used):
                owners[x] = i
                return True
        return False

    for i in range(m):
        assert augment(i, set())
    result = inv(owners)
    assert all(result[i] in available[i] for i in range(m))
    return result


def construct(m, c):
    assert m >= 4 and 2 <= c <= m - 2
    a, b = m - 1, 0
    # J={0,...,c-1}, I={c,...,m-1}; a belongs to I.
    theta = tuple((i + 1) % c if i < c else
                  c + (i - c + 1) % (m - c) for i in range(m))
    assert cycle_lengths(theta) == tuple(sorted((c, m - c)))
    L = [[-1] * m for _ in range(m)]
    for i in range(m):
        assert theta[i] != i
        L[i][i], L[i][theta[i]] = a, b
    available = [set(x for x in range(m) if row[x] == -1) for row in L]
    for symbol in range(1, m - 1):
        degree = m - 1 - symbol
        assert all(len(r) == degree for r in available)
        assert all(sum(x in r for r in available) == degree for x in range(m))
        match = bipartite_matching(available)
        for i, x in enumerate(match):
            assert L[i][x] == -1
            L[i][x] = symbol
            available[i].remove(x)
    assert all(not r for r in available)
    rho = tuple(map(tuple, L))
    regular(rho, m)
    C = tuple((x + 1) % (m - 1) if x != a else a for x in range(m))
    t = swap(m, a, b)
    A = tuple(comp(C, inv(r)) for r in rho)
    B = tuple(comp(r, t) if i >= c else r for i, r in enumerate(rho))
    regular(A, m)
    regular(B, m)
    assert [i for i, r in enumerate(rho) if r[a] == a] == [a]
    for i in range(m):
        p, q = A[i], B[i]
        if i < c:
            assert p[a] == i != a and q[a] != a
            assert comp(p, q) == C
            assert comp(trunc(p, a), trunc(q, a)) == C
            assert cycle_lengths(C) == (1, m - 1)
        else:
            assert comp(p, q) == comp(C, t)
            assert cycle_lengths(comp(p, q)) == (m,)
    return tuple(zip(A, B))


def extend(base, n, c):
    m = len(base)
    assert n >= 2 and n % 2 == 0
    result = []
    for i, pq in enumerate(base):
        p = tuple((x + i + 1) % m for x in range(m))
        q = inv(p)
        tup = (p, q) * ((n - 2) // 2) + pq
        if i < c:
            assert all(r[m - 1] != m - 1 for r in tup)
            assert cycle_lengths(prod([trunc(r, m - 1) for r in tup], m)) == (1, m - 1)
        else:
            assert cycle_lengths(prod(tup, m)) == (m,)
        result.append(tup)
    for layer in range(n):
        regular(tuple(tup[layer] for tup in result), m)
    return tuple(result)


def cross_arcs(tup, m):
    n = len(tup)
    return {(r * m + x, ((r + 1) % n) * m + tup[r][x])
            for r in range(n) for x in range(m)}


def cycle_arcs(vertices):
    return set(zip(vertices, vertices[1:] + vertices[:1]))


def assert_hamilton(arcs, n):
    assert len(arcs) == n
    assert Counter(x for x, y in arcs) == Counter(range(n))
    assert Counter(y for x, y in arcs) == Counter(range(n))
    successor = dict(arcs)
    assert cycle_lengths(tuple(successor[x] for x in range(n))) == (n,)


def actual_decomposition(H, n):
    m, c = len(H[0]), len(H)
    assert all(sorted(z) == list(range(m)) for z in H)
    assert all(z[0] == 0 for z in H)
    assert sum(map(len, map(cycle_arcs, H))) == len(set.union(*(cycle_arcs(z) for z in H)))
    a = m - 1
    D = extend(construct(m, c), n, c)
    embeddings = []
    for r in range(n):
        f = {0: a}
        f.update({H[j][1]: D[j][(r - 1) % n][a] for j in range(c)})
        assert len(f) == len(set(f.values())) == c + 1
        f.update(zip(sorted(set(range(m)) - set(f)),
                     sorted(set(range(m)) - set(f.values()))))
        assert sorted(f.values()) == list(range(m))
        embeddings.append(f)
    factors = []
    expected = {(r * m + x, ((r + 1) % n) * m + y)
                for r in range(n) for x in range(m) for y in range(m)}
    for i, tup in enumerate(D):
        vertical = cross_arcs(tup, m)
        if i >= c:
            factors.append(vertical)
            continue
        horizontal = set()
        first = set()
        for r, f in enumerate(embeddings):
            z = [r * m + f[x] for x in H[i]]
            arcs = cycle_arcs(z)
            horizontal.update(arcs)
            outgoing = (z[0], z[1])
            first.update(arcs - {outgoing})
            first.add((((r - 1) % n) * m + a, z[1]))
            assert (((r - 1) % n) * m + a, z[1]) in vertical
        expected.update(horizontal)
        factors.append(first)
        factors.append((vertical | horizontal) - first)
    assert len(factors) == m + c
    got = set()
    for factor in factors:
        assert_hamilton(factor, n * m)
        assert got.isdisjoint(factor)
        got.update(factor)
    assert got == expected
    assert len(got) == n * m * (m + c)
    return len(factors), len(got)


def main():
    cases = pairs = extended = tuples = 0
    new = 0
    for m in range(4, 25):
        for c in range(2, m - 1):
            base = construct(m, c)
            cases += 1
            pairs += m
            new += (m % 2 == 0 and c % 2 == 1)
            for n in (2, 4, 6, 10):
                assert len(extend(base, n, c)) == m
                extended += 1
                tuples += m
    print(f"Latin/twined cases m=4..24, all middle c: {cases}; pairs: {pairs}")
    print(f"Even inner order, odd middle c cases: {new}")
    print(f"Even n in (2,4,6,10): {extended} tuple factorizations; tuples: {tuples}")
    examples = (
        ((0, 1, 2, 3), (0, 3, 2, 1)),
        ((0, 1, 2, 3, 4, 5), (0, 2, 1, 3, 5, 4), (0, 4, 1, 5, 3, 2)),
        ((0, 1, 2, 3, 4, 5, 6, 7), (0, 2, 1, 3, 5, 4, 7, 6),
         (0, 3, 1, 4, 6, 2, 7, 5), (0, 4, 1, 5, 7, 2, 6, 3),
         (0, 5, 1, 7, 3, 6, 4, 2)),
        ((0, 1, 2, 3, 4, 5, 6, 7, 8, 9), (0, 2, 1, 3, 5, 4, 6, 9, 8, 7),
         (0, 3, 1, 4, 2, 5, 7, 9, 6, 8), (0, 4, 1, 5, 2, 8, 3, 9, 7, 6),
         (0, 5, 1, 7, 2, 9, 3, 8, 6, 4), (0, 6, 1, 8, 2, 7, 4, 9, 5, 3),
         (0, 7, 3, 2, 6, 5, 9, 4, 8, 1)),
    )
    cases = total_factors = total_arcs = 0
    for H in examples:
        for n in (2, 4, 6, 10):
            count, arcs = actual_decomposition(H, n)
            cases += 1
            total_factors += count
            total_arcs += arcs
    print(f"Explicit inner H examples (m,c)=(4,2),(6,3),(8,5),(10,7): {cases} products")
    print(f"All Hamilton cycles verified: {total_factors}; arcs partitioned: {total_arcs}")
    print("PASS: finite construction and arc-partition regressions; universal proof is mathematical.")


if __name__ == "__main__":
    main()
