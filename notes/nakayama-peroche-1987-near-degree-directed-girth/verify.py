#!/usr/bin/env python3
"""Finite regression checks for the directed-girth proofs.

The unbounded concentration argument and imported rainbow matching theorems
are not established by these tests. Only the Python standard library is used.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import ceil, factorial, floor


def parameter_checks():
    cases = 0
    for q in range(1, 21):
        for p in range(1, q + 1):
            eps = Fraction(p, q)
            m = ceil(4 / eps)
            for d in (1, 2, 3, 17, 100, 1000, 10**6, 10**9):
                length = ceil((1 + eps) * d)
                A = (1 + eps / 8) * d / m
                a = floor(A)
                B = (1 + eps / 8) * a
                mu = Fraction(length * (m - 1), m * m)
                assert 1 <= length <= 2 * d
                assert A - Fraction(d, m) == eps * d / (8 * m)
                assert mu >= (1 + eps / 2) * d / m
                assert B <= (1 + 17 * eps / 64) * d / m
                assert mu - B >= 15 * eps * d / (64 * m) > 0
                degree_exponent = 2 * (A - Fraction(d, m))**2 / d
                block_exponent = (mu - B)**2 / (2 * (length + 1))
                required = eps**2 * d / (512 * m**2)
                assert degree_exponent == eps**2 * d / (32 * m**2)
                assert block_exponent >= eps**2 * d / (384 * m**2)
                assert min(degree_exponent, block_exponent) >= required
                assert max(d + 1, length + 1) * (3 * d + 2) <= 20 * d * d
                cases += 1
    power = 0
    for q in range(1, 21):
        for p in range(1, 2 * q + 1):
            alpha = Fraction(p, q)
            kappa = min(Fraction(1, 8), alpha / (2 * (1 + alpha)))
            assert 0 < kappa < Fraction(1, 4)
            assert 1 - 4 * kappa >= Fraction(1, 2)
            assert alpha - (1 + alpha) * kappa >= alpha / 2 > 0
            power += 1
    explicit = 0
    for d in (1, 2, 10, 10**3, 10**6, 10**7, 10**9):
        length, m = 3 * d, 4
        A = Fraction(17 * d, 64)
        a = floor(A)
        B = 2 * a
        mu = Fraction(length * (m - 1), m * m)
        assert mu == Fraction(9 * d, 16)
        assert A - Fraction(d, m) == Fraction(d, 64)
        assert mu - B >= Fraction(d, 32)
        assert 2 * (A - Fraction(d, m))**2 / d == Fraction(d, 2048)
        assert (mu - B)**2 / (2 * (length + 1)) >= Fraction(d, 8192)
        assert max(d + 1, length + 1) * (3 * d + 2) <= 20 * d**2
        explicit += 1
    # The logarithmic LLL endpoint estimate requires only e^3 > 10,
    # e^4 > 20, 10^6/8192 > 100, and a positive derivative thereafter.
    assert sum((Fraction(3**j, factorial(j)) for j in range(4)),
               Fraction(0)) > 10
    assert sum((Fraction(4**j, factorial(j)) for j in range(4)),
               Fraction(0)) > 20
    assert Fraction(10**6, 8192) > 100 > 5 + 12 * 3
    assert Fraction(1, 8192) - Fraction(2, 10**6) > 0
    return cases, power, explicit


def eligible(arc, labels):
    u, v = arc
    return labels[v] == labels[u] + 1


def count_checks():
    assignments = changes = 0
    for m in range(2, 5):
        for length in range(2, 6):
            for closed in (False, True):
                n = length if closed else length + 1
                arcs = [(i, (i + 1) % n) for i in range(length)]
                total = 0
                for labels in product(range(1, m + 1), repeat=n):
                    value = sum(eligible(e, labels) for e in arcs)
                    total += value
                    assignments += 1
                    for i in range(n):
                        for new in range(1, m + 1):
                            other = labels[:i] + (new,) + labels[i + 1:]
                            assert abs(value - sum(eligible(e, other) for e in arcs)) <= 2
                            changes += 1
                assert Fraction(total, m**n) == Fraction(length * (m - 1), m**2)
    return assignments, changes


def cycle(vertices):
    return tuple(zip(vertices, vertices[1:] + vertices[:1]))


def linear_forest(arcs):
    tails, heads = Counter(u for u, _ in arcs), Counter(v for _, v in arcs)
    if max(tails.values(), default=0) > 1 or max(heads.values(), default=0) > 1:
        return False
    nxt = dict(arcs)
    for start in nxt:
        visited = set()
        u = start
        while u in nxt:
            if u in visited:
                return False
            visited.add(u)
            u = nxt[u]
    return True


def support_check(n, colors, blocks):
    all_arcs = [arc for color in colors for arc in color]
    assert len(all_arcs) == len(set(all_arcs))
    assert all(u != v for u, v in all_arcs)
    d = max(max(Counter(u for u, _ in all_arcs).values(), default=0),
            max(Counter(v for _, v in all_arcs).values(), default=0))
    assert d >= 1 and len(colors) == d
    supports = []
    for v in range(n):
        supports.append({v} | {b for a, b in all_arcs if a == v})
        supports.append({v} | {a for a, b in all_arcs if b == v})
    for block in blocks:
        supports.append({v for arc in block for v in arc})
        assert len(set(u for u, _ in block)) == len(block)
        assert len(set(v for _, v in block)) == len(block)
    for v in range(n):
        assert sum(v in s for s in supports) <= 3 * d + 2
    R = max(d + 1, max(len(b) + 1 for b in blocks)) * (3 * d + 2)
    assert all(sum(bool(a & b) for b in supports) <= R for a in supports)
    return len(supports)


def matching_checks():
    c1 = cycle((0, 1, 2, 3))
    c2 = cycle((1, 4, 5, 6))
    examples = [
        (7, (c1, c2), (c1, c2), (0, 1)),
        (4, (
            cycle((0, 1, 2, 3)),
            cycle((0, 2)) + cycle((1, 3)),
            cycle((0, 3, 2, 1)),
        ), (
            cycle((0, 1, 2, 3)),
            cycle((0, 2)), cycle((1, 3)),
            cycle((0, 3, 2, 1)),
        ), (0, 1, 1, 2)),
    ]
    cycles7 = tuple(cycle(tuple(i * k % 7 for i in range(7)))
                    for k in (1, 2, 3))
    examples.append((7, cycles7, tuple(c[:4] for c in cycles7), (0, 1, 2)))
    labels_checked = matchings = shared_vertex = supports = 0
    for n, colors, blocks, origins in examples:
        supports += support_check(n, colors, blocks)
        all_arcs = set(arc for color in colors for arc in color)
        for labels in product(range(1, 4), repeat=n):
            labels_checked += 1
            candidates = [[e for e in block if eligible(e, labels)] for block in blocks]
            for chosen in product(*candidates):
                if (len({u for u, _ in chosen}) < len(chosen) or
                        len({v for _, v in chosen}) < len(chosen)):
                    continue
                # These are exactly split-graph matchings meeting the blocks.
                assert len(set(chosen)) == len(blocks)
                assert all(eligible(e, labels) for e in chosen)
                assert linear_forest(chosen)
                remaining = [set(color) for color in colors]
                for i, e in zip(origins, chosen):
                    remaining[i].remove(e)
                assert all(linear_forest(color) for color in remaining)
                partition = [e for color in remaining for e in color] + list(chosen)
                assert len(partition) == len(set(partition)) == len(all_arcs)
                assert set(partition) == all_arcs
                if {u for u, _ in chosen} & {v for _, v in chosen}:
                    shared_vertex += 1
                matchings += 1
    assert shared_vertex > 0
    return len(examples), supports, labels_checked, matchings, shared_vertex


def main():
    params, power, explicit = parameter_checks()
    assignments, changes = count_checks()
    examples, supports, labels, matches, shared = matching_checks()
    print("Finite exact regression checks (not proofs of unbounded theorems)")
    print("Fixed-epsilon parameter instances:", params)
    print("Power-exponent rational instances:", power)
    print("Explicit-bound arithmetic instances:", explicit)
    print("Small block label assignments with exact expectation checks:", assignments)
    print("Single-coordinate changes checked:", changes)
    print("Illustrative colored digraphs / dependency supports:", examples, "/", supports)
    print("Label assignments / full split matchings:", labels, "/", matches)
    print("Full split matchings sharing an original head/tail vertex:", shared)
    print("All removal, acyclicity and exact partition checks: PASS")


if __name__ == "__main__":
    main()
