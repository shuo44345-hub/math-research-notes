#!/usr/bin/env python3
"""Finite exact regression checks for the three ACK structural lemmas.

This is not a proof by enumeration. In particular the small graphs are already
in the previously verified range. We test the identities on actual matrices
and synthetic subset orbits, without assuming that a counterexample exists.
"""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
from math import gcd, lcm, comb
from random import Random


def rref(matrix, width):
    a = [list(map(Fraction, row)) for row in matrix]
    pivots = []
    at = 0
    for j in range(width):
        p = next((i for i in range(at, len(a)) if a[i][j]), None)
        if p is None:
            continue
        a[at], a[p] = a[p], a[at]
        q = a[at][j]
        a[at] = [x / q for x in a[at]]
        for i in range(len(a)):
            if i == at or not a[i][j]:
                continue
            q = a[i][j]
            a[i] = [x - q * y for x, y in zip(a[i], a[at])]
        pivots.append(j)
        at += 1
        if at == len(a):
            break
    return a, pivots


def rank(matrix, width):
    return len(rref(matrix, width)[1])


def integer_kernel(a):
    n = len(a)
    rr, piv = rref(a, n)
    result = []
    for j in range(n):
        if j in piv:
            continue
        x = [Fraction(0)] * n
        x[j] = Fraction(1)
        for i, p in enumerate(piv):
            x[p] = -rr[i][j]
        den = lcm(*(t.denominator for t in x))
        v = [int(t * den) for t in x]
        g = gcd(*v)
        result.append(tuple(t // g for t in v))
    assert rank(result, n) == len(result)
    return result


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def indicator(s, n):
    return tuple(int(i in s) for i in range(n))


def multiply(a, b):
    return [[dot(row, col) for col in zip(*b)] for row in a]


def transpose(a):
    return list(map(list, zip(*a)))


def matrix(n, edges):
    a = [[0] * n for _ in range(n)]
    for i, j in edges:
        a[i][j] = a[j][i] = 1
    return a


def distances(ns):
    n = len(ns)
    d = [[n + 1] * n for _ in range(n)]
    for i in range(n):
        d[i][i] = 0
        active = [i]
        while active:
            z = active.pop(0)
            for w in ns[z]:
                if d[i][w] == n + 1:
                    d[i][w] = d[i][z] + 1
                    active.append(w)
    return d


def subzero(s, profiles):
    k = len(profiles[0])
    return all(sum(profiles[i][j] for i in s) == 0 for j in range(k))


def split_minimal_zero(s, profiles):
    s = frozenset(s)
    parts = []
    while s:
        part = next(
            frozenset(t)
            for h in range(1, len(s) + 1)
            for t in combinations(sorted(s), h)
            if subzero(t, profiles)
        )
        parts.append(part)
        s -= part
    return parts


def all_graphs():
    for n in range(2, 6):
        pairs = list(combinations(range(n), 2))
        for mask in range(1 << len(pairs)):
            yield matrix(n, [e for j, e in enumerate(pairs) if mask >> j & 1])
    # Deterministic extra graph samples, not an exhaustive larger-order scan.
    rng = Random(20270101)
    for n in range(6, 10):
        pairs = list(combinations(range(n), 2))
        for p in (0.30, 0.50, 0.70):
            for _ in range(30):
                yield matrix(n, [e for e in pairs if rng.random() < p])


def check_graphs():
    total = tested = singular = subsets = realized_pairs = bases = 0
    factorized = nonsingular_h = hmatch = partitions = 0
    for a in all_graphs():
        total += 1
        n = len(a)
        ns = [frozenset(i for i, bit in enumerate(row) if bit) for row in a]
        if len(set(ns)) != n:
            continue
        d = distances(ns)
        if any(x > n for x in d[0]):
            continue
        tested += 1
        ker = integer_kernel(a)
        k = len(ker)
        singular += bool(k)
        rr, piv = rref(a, n)
        assert len(piv) + k == n
        assert all(dot(row, x) == 0 for row in a for x in ker)
        def in_rowspace(b):
            # RREF pivot coordinates give the unique coefficients in its
            # nonzero row basis; check the reconstructed full vector.
            return all(
                sum(b[p] * rr[i][j] for i, p in enumerate(piv)) == b[j]
                for j in range(n)
            )
        profiles = [tuple(x[i] for x in ker) for i in range(n)]
        # Every row is zero-sum. Independently test row-rank membership of
        # every binary subset against the kernel-profile criterion.
        for mask in range(1 << n):
            s = frozenset(i for i in range(n) if mask >> i & 1)
            b = indicator(s, n)
            assert subzero(s, profiles) == in_rowspace(b)
            subsets += 1
        for s in ns:
            parts = split_minimal_zero(s, profiles)
            assert frozenset().union(*parts) == s
            assert sum(map(len, parts)) == len(s)
            for p in parts:
                assert subzero(p, profiles)
                assert not any(
                    subzero(t, profiles)
                    for h in range(1, len(p))
                    for t in combinations(sorted(p), h)
                )
                if k:
                    M = max(abs(x) for v in profiles for x in v)
                    assert len(p) <= (2 * k * M + 1) ** k
                else:
                    assert len(p) == 1
                partitions += 1

        # Test the basis-exchange argument on all REALIZED disjoint unions
        # from distance-three pairs, irrespective of whether ACK fails.
        rels, endpoints = [], []
        for u, v in combinations(range(n), 2):
            if d[u][v] != 3:
                continue
            assert ns[u].isdisjoint(ns[v])
            union = ns[u] | ns[v]
            assert subzero(union, profiles)
            if union not in ns:
                continue
            w = ns.index(union)
            assert w not in (u, v)
            z = tuple((i == u) + (i == v) - (i == w) for i in range(n))
            assert all(dot(row, z) == 0 for row in a)
            assert len(ns[w]) == len(ns[u]) + len(ns[v])
            rels.append(z)
            endpoints.append((u, v))
            realized_pairs += 1
        r = rank(rels, n)
        # This small candidate family permits an exact lex-maximal basis
        # search, purely as a regression check of the proved exchange.
        if rels:
            priority = sorted(range(n), key=lambda i: (-len(ns[i]), i))
            def covered(ix):
                return {v for j in ix for v in endpoints[j]}
            independent = (
                ix for ix in combinations(range(len(rels)), r)
                if rank([rels[j] for j in ix], n) == r
            )
            best = max(independent, key=lambda ix: tuple(v in covered(ix) for v in priority))
            P = set().union(*map(set, endpoints))
            assert covered(best) == P and len(P) <= 2 * r <= 2 * k
            if n > 3 * k and all(any(v) for v in profiles):
                assert r <= k - 1
            bases += 1

        # Test the minimal-neighborhood factorization whenever such a
        # decomposition exists in an actual graph (it need not always).
        B = [i for i in range(n) if not any(t < ns[i] for t in ns)]
        def split_neighborhood(s):
            if not s:
                return ()
            for b in B:
                if ns[b] <= s:
                    rest = split_neighborhood(s - ns[b])
                    if rest is not None:
                        return (b,) + rest
            return None
        S = [split_neighborhood(s) for s in ns]
        if any(s is None for s in S):
            continue
        factorized += 1
        X = [[int(b in s) for b in B] for s in S]
        H = [[a[i][j] for j in B] for i in B]
        m = len(B)
        assert [X[i] for i in B] == [[int(i == j) for j in range(m)] for i in range(m)]
        assert multiply(multiply(X, H), transpose(X)) == a
        assert all(any(row) for row in H)
        assert rank(H, m) == n - k
        assert all(not a[u][v] for s in S for u, v in combinations(s, 2))
        if rank(H, m) == m:
            nonsingular_h += 1
            # X e_a is binary; if every such vector is a row then the
            # proof forces H to be a perfect matching.
            cols = list(map(tuple, zip(*X)))
            assert all(subzero([i for i, v in enumerate(c) if v], profiles) for c in cols)
            if all(c in map(tuple, a) for c in cols):
                hmatch += 1
                assert all(sum(row) == 1 for row in H)
                i, j = next((i, j) for i in range(m) for j in range(i+1, m) if H[i][j])
                y = tuple(x + z for x, z in zip(cols[i], cols[j]))
                assert all(v <= 1 for v in y) and y not in map(tuple, a)
                assert subzero([t for t, bit in enumerate(y) if bit], profiles)
        else:
            assert n - m <= k - 1
    print("Graph regressions: generated", total, "; connected reduced", tested,
          "; singular", singular)
    print("Binary subset/profile rank-equivalence checks:", subsets,
          "; minimal zero-sum pieces:", partitions)
    print("Realized distance-three union relations:", realized_pairs,
          "; exact lex-max basis checks:", bases)
    print("Minimal-neighborhood decompositions:", factorized,
          "; nonsingular bases:", nonsingular_h,
          "; matching-branch witnesses:", hmatch)


def check_orbits():
    orbit_count = two_count = 0
    for h in range(2, 9):
        for s in range(1, h):
            rr = [indicator(t, h) + (1, 0) for t in combinations(range(h), s)]
            assert len(rr) == comb(h, s)
            assert rank(rr, h+2) == h
            diffs = [tuple(a-b for a,b in zip(row, rr[0])) for row in rr[1:]]
            assert rank(diffs, h+2) == h-1
            orbit_count += 1
        # Two varying orbits, disjoint row indices. Test the h-1 independent
        # coefficient dependencies that cancel the same coordinate differences.
        for s, t in ((1, 1), (1, h-1), (h-1, 1), (h-1, h-1)):
            def rows(s, outer):
                return [
                    tuple(int((j == i) if s == 1 else (j != i)) for j in range(h)) + outer
                    for i in range(h)
                ]
            rr = rows(s, (1, 0)) + rows(t, (0, 1))
            es, et = (1 if s == 1 else -1), (1 if t == 1 else -1)
            coeffs = []
            for i in range(1, h):
                x = [0] * (2*h)
                x[i], x[0], x[h+i], x[h] = es, -es, -et, et
                assert all(dot(x, col) == 0 for col in zip(*rr))
                coeffs.append(x)
            assert rank(coeffs, 2*h) == h-1
            two_count += 1
    print("Abstract subset orbit dimensions:", orbit_count,
          "; two-orbit cancellation checks:", two_count)


def check_short_zero_sums():
    # Small multisets in [-1,1]^2; bounded-length check only.
    values = [(a,b) for a in (-1,0,1) for b in (-1,0,1) if (a,b) != (0,0)]
    cases = minimal = 0
    for length in range(1, 7):
        for ids in combinations_with_replacement(range(len(values)), length):
            p = [values[i] for i in ids]
            if not subzero(range(length), p):
                continue
            cases += 1
            parts = split_minimal_zero(range(length), p)
            assert sum(map(len, parts)) == length
            assert len(frozenset().union(*parts)) == length
            assert all(len(s) <= (2*2+1)**2 for s in parts)
            # Verify every claimed minimal piece really has no proper
            # nonempty zero-sum subpiece, rather than just testing its sum.
            for s in parts:
                assert not any(subzero(t,p) for j in range(1,len(s)) for t in combinations(sorted(s),j))
                minimal += 1
    print("Short zero-sum multiset cases:", cases,
          "; verified minimal pieces:", minimal)


if __name__ == "__main__":
    check_graphs()
    check_orbits()
    check_short_zero_sums()
    print("PASS: finite exact regression checks only; the general proofs are in README.md.")
