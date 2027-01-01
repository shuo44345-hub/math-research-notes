#!/usr/bin/env python3
"""Exact finite regression tests for the sum-capture proofs."""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import reduce
from itertools import combinations, product
from math import comb, factorial
from operator import xor
from random import Random


def xsum(items):
    return reduce(xor, items, 0)


def families(z, j):
    result = defaultdict(list)
    for edge in combinations(sorted(z), j):
        result[xsum(edge)].append(frozenset(edge))
    return result


def subsets(n):
    for mask in range(1 << n):
        yield frozenset(i for i in range(n) if (mask >> i) & 1)


def rmax(z, j):
    return max(map(len, families(z, j).values()), default=0)


def matching_count(edges, m):
    return sum(len(set().union(*group)) == m * len(group[0])
               for group in combinations(edges, m))


def representation_checks():
    n = 8                         # |F_2^3|
    all_z = list(subsets(n))
    ambient = {j: families(range(n), j) for j in range(1, 5)}
    inventory_checks = 0
    for j in range(1, 5):
        for w in range(n):
            es = ambient[j].get(w, [])
            assert factorial(j) * len(es) <= n ** (j - 1)
            inventory_checks += 1

    cover_checks = 0
    for z in all_z:
        for j in range(2, 5):
            lower = rmax(z, j - 1)
            rep = families(z, j)
            for w in range(n):
                edges = rep.get(w, [])
                deg = Counter(v for edge in edges for v in edge)
                assert max(deg.values(), default=0) <= lower
                for e in edges:
                    for v in e:
                        assert e - {v} in families(z, j - 1)[w ^ v]
                # A greedy maximal matching, not an assumption of independence.
                covered = set()
                k = 0
                for edge in edges:
                    if edge.isdisjoint(covered):
                        covered.update(edge)
                        k += 1
                assert all(not edge.isdisjoint(covered) for edge in edges)
                assert len(covered) == j * k
                assert len(edges) <= j * k * lower
                cover_checks += 1

    probability_checks = 0
    for q in range(n + 1):
        qs = [z for z in all_z if len(z) == q]
        assert len(qs) == comb(n, q)
        for h in range(n + 1):
            target = set(range(h))
            prob = Fraction(sum(target <= z for z in qs), len(qs))
            expected = (Fraction(comb(n-h, q-h), comb(n, q))
                        if h <= q else Fraction(0))
            assert prob == expected <= Fraction(q, n) ** h
            probability_checks += 1

    matching_checks = 0
    for j in range(2, 5):
        for m in range(1, 4):
            ambient_matching_count = sum(
                matching_count(ambient[j].get(w, []), m)
                for w in range(n))
            assert ambient_matching_count <= (
                n * Fraction(n ** (j - 1), factorial(j)) ** m
                / factorial(m))
            for q in range(n + 1):
                qs = [z for z in all_z if len(z) == q]
                h = j * m
                incl = (Fraction(comb(n-h, q-h), comb(n, q))
                        if h <= q else Fraction(0))
                actual_sum = sum(
                    matching_count(families(z, j).get(w, []), m)
                    for z in qs for w in range(n))
                expectation = Fraction(actual_sum, len(qs))
                assert expectation == ambient_matching_count * incl
                fail = sum(any(
                    matching_count(families(z, j).get(w, []), m) > 0
                    for w in range(n)) for z in qs)
                assert Fraction(fail, len(qs)) <= expectation
                assert expectation <= (
                    n * Fraction(q ** j, factorial(j)*n) ** m
                    / factorial(m))
                matching_checks += 1

    print(f"representation inventories {inventory_checks}; "
          f"degree/maximal-cover checks {cover_checks}")
    print(f"containment probabilities {probability_checks}; "
          f"disjoint-matching union bounds {matching_checks}")


def walk_checks(z, x, y, max_t=4):
    q = len(z)
    assert q == len(x) == len(y) and q > 0
    adj = {(side, a): {} for side, shore in enumerate((x, y))
           for a in shore}
    for a, b in product(x, y):
        lab = a ^ b
        if lab in z:
            u, v = (0, a), (1, b)
            assert lab not in adj[u] and lab not in adj[v]
            adj[u][lab] = v
            adj[v][lab] = u

    edges = sum(map(len, adj.values())) // 2
    assert edges == sum((a ^ b) in z for a, b in product(x, y))
    if not edges:
        return 0, 0, 0

    # Recompute the fixed-threshold minimum-degree deletion.
    live = set(adj)
    while True:
        bad = next((v for v in sorted(live)
                    if 2*q*sum(w in live for w in adj[v].values()) < edges),
                   None)
        if bad is None:
            break
        live.remove(bad)
    assert live
    a = {v: {lab: w for lab, w in adj[v].items() if w in live}
         for v in live}
    delta = min(map(len, a.values()))
    assert 2*q*delta >= edges

    checks = 0
    positive = 0
    revisits = 0
    for start in sorted(live):
        walks = [(start, (), (start,))]
        for t in range(1, max_t+1):
            walks = [(w, labels+(lab,), vertices+(w,))
                     for v, labels, vertices in walks
                     for lab, w in sorted(a[v].items())
                     if lab not in labels]
            # A label sequence and start determine the entire walk.
            assert len({labels for _, labels, _ in walks}) == len(walks)
            endpoints = Counter()
            for end, labels, vertices in walks:
                assert end[0] == (start[0] + t) % 2
                assert xsum(labels) == start[1] ^ end[1]
                assert len(set(labels)) == t
                endpoints[end] += 1
                revisits += len(set(vertices)) != len(vertices)
            assert len(endpoints) <= q
            r = rmax(z, t)
            assert max(endpoints.values(), default=0) <= factorial(t) * r
            assert len(walks) >= max(delta-t+1, 0)**t
            assert len(walks) <= q*factorial(t)*r
            # (10) without evaluating a nonintegral power.
            remainder = max(edges - 2*q*(t-1), 0)
            assert remainder**t <= (2*q)**t*q*factorial(t)*r
            checks += 1
            positive += delta >= t
    return checks, positive, revisits


def graph_checks():
    sets = list(subsets(4))        # |F_2^2|
    graph_cases = graph_steps = positive = revisits = 0
    for q in range(1, 5):
        qs = [s for s in sets if len(s) == q]
        for z, x, y in product(qs, repeat=3):
            c, p, v = walk_checks(z, x, y)
            graph_cases += 1
            graph_steps += c
            positive += p
            revisits += v
    rng = Random(20270101)
    for _ in range(400):
        q = rng.randrange(3, 9)
        z, x, y = (frozenset(rng.sample(range(16), q)) for _ in range(3))
        c, p, v = walk_checks(z, x, y)
        graph_cases += 1
        graph_steps += c
        positive += p
        revisits += v
    print(f"capture graphs {graph_cases}; rooted walk-length checks {graph_steps}; "
          f"positive minimum-degree lengths {positive}; repeated-vertex "
          f"rainbow walks {revisits}")


def exponent_checks():
    checks = 0
    for t in range(3, 81):
        lo = Fraction(1, t)
        hi = Fraction(t-1, t*(t-1)-1)
        next_lo = Fraction(1, t-1)
        assert lo < hi < next_lo
        benchmark = 1 + Fraction(1, t-1)
        assert benchmark <= Fraction(3, 2)
        for a in (lo, (lo+hi)/2, hi, (hi+next_lo)/2):
            power = 2 + Fraction(1, t) - 1/(t*a)
            assert (power < benchmark) == (a < hi)
            assert (t-1)*a < 1 <= t*a
            checks += 1
        assert 2 + Fraction(1,t) - 1/(t*lo) == 1 + Fraction(1,t)
    assert 2 + Fraction(1,3) - 1/(3*Fraction(3,8)) == Fraction(13,9)
    print(f"exact exponent and threshold comparisons {checks}")


if __name__ == "__main__":
    representation_checks()
    graph_checks()
    exponent_checks()
    print("PASS: exact finite regressions; the asymptotic theorem is proved in README.md.")
