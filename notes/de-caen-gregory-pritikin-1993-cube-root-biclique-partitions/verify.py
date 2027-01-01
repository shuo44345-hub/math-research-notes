#!/usr/bin/env python3
"""Exact regression checks for the constructions; prime fields suffice."""
from itertools import combinations, product
from math import comb, isqrt


def prime(q):
    return q >= 2 and all(q % d for d in range(2, isqrt(q) + 1))


def values(f, k, q):
    a, b, c = f
    return tuple((a*t*t + b*t + c) % q for t in range(k))


def covers(fs, k, q, reserved):
    n = len(fs)
    P = [values(f, k, q) for f in fs]
    assert len(set(fs)) == n
    assert 0 <= reserved <= n
    bicliques = []
    for i in range(k):
        for a in range(q-1):
            A = frozenset(u for u in range(n) if P[u][i] == a)
            B = frozenset(u for u in range(n) if P[u][i] > a)
            if A and B:
                bicliques.append((A, B))
    initial = len(bicliques)
    assert initial <= k*(q-1)
    rem = [set() for _ in range(n)]
    counts = {pair: 0 for pair in combinations(range(n), 2)}
    for A, B in bicliques:
        assert A and B and not A & B
        for u in A:
            for v in B:
                counts[min(u,v), max(u,v)] += 1

    for u, v in counts:
        r = sum(x == y for x, y in zip(P[u], P[v]))
        assert 0 <= r <= min(2, k)
        assert counts[u,v] == k-r
        if v < reserved:
            assert r == 0
        if u < reserved <= v:
            assert r <= 1
        if r == 2:
            assert u >= reserved
            rem[u].add(v)
            rem[v].add(u)
        elif r == 1:
            w, other = (u, v) if u >= reserved else (v, u)
            assert w >= reserved
            rem[w].add(other)

    for u, leaves in enumerate(rem):
        if leaves:
            assert u >= reserved and u not in leaves
            bicliques.append((frozenset([u]), frozenset(leaves)))

    assert len(bicliques) <= initial + n-reserved
    assert len(bicliques) <= n-reserved+k*(q-1)
    for A, B in bicliques[initial:]:
        assert A and B and not A & B
        for u in A:
            for v in B:
                counts[min(u,v), max(u,v)] += 1
    assert all(x == k for x in counts.values())
    return len(counts), len(bicliques)


def main():
    base_instances = base_pairs = base_bicliques = 0
    special_instances = special_pairs = special_bicliques = 0
    eligibility_cases = 0
    for q in (2, 3, 5, 7, 11):
        assert prime(q)
        fs = list(product(range(q), repeat=3))
        constants = [(0, 0, c) for c in range(q)]
        for k in range(1, q+1):
            sizes = {2, q, 2*q, q*q, min(q**3, 100)}
            if q <= 5:
                sizes.add(q**3)
            for n in sorted(sizes):
                cp, cb = covers(fs[:n], k, q, 0)
                base_instances += 1
                base_pairs += cp
                base_bicliques += cb

            if k == 1:
                continue
            for i, j in combinations(range(k), 2):
                solutions = sum(values(f, k, q)[i] == values(f, k, q)[j]
                                for f in fs)
                assert solutions == q*q
                eligibility_cases += 1
            good = [f for f in fs if len(set(values(f, k, q))) == k]
            assert all(f not in constants for f in good)
            assert len(good) >= q**3-comb(k,2)*q*q
            sizes = {q, min(q+1, q+len(good)),
                     min(2*q, q+len(good)), min(q+len(good), 100)}
            if q <= 5:
                sizes.add(q+len(good))
            for n in sorted(sizes):
                chosen = constants + good[:n-q]
                cp, cb = covers(chosen, k, q, q)
                special_instances += 1
                special_pairs += cp
                special_bicliques += cb

    sizing_cases = 0
    for n in range(2, 1002):
        s = 1
        while s**3 < n:
            s += 1
        for k in range(2, 31):
            C = comb(k, 2)
            q = max(k, s+C+1)
            assert q**3-C*q*q+q >= n
            M = max(2, k, s)
            Q = 1 << (M-1).bit_length()
            assert M <= Q < 2*M and Q**3 >= n and Q >= k
            assert n+k*(Q-1) < n+2*k*M
            sizing_cases += 1

    print("Quadratic evaluations and star padding:")
    print(f"  {base_instances} constructions; {base_pairs} pairs;"
          f" {base_bicliques} total bicliques checked")
    print("Reserved constant family:")
    print(f"  {special_instances} constructions; {special_pairs} pairs;"
          f" {special_bicliques} total bicliques checked")
    print(f"  {eligibility_cases} equality-plane counts checked")
    print(f"Field sizing: {sizing_cases} cases checked")
    print("PASS (finite regression checks; analytic proofs in README.md)")


if __name__ == "__main__":
    main()
