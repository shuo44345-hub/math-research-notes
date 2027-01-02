#!/usr/bin/env python3
"""Exact finite checks accompanying the analytic proof."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import gcd, lcm


def cells(S):
    # All ternary boundaries occur at j/(3*s). Integer common grid.
    D = 3 * lcm(*S)
    cuts = sorted({j * (D // (3 * s)) for s in S
                   for j in range(3 * s + 1)})
    out = defaultdict(int)
    for x, y in zip(cuts, cuts[1:]):
        digits = tuple(3 * ((s * (x + y)) % (2 * D)) // (2 * D)
                       for s in S)
        # Reflect digit for residue -1, so +1/3 cycles all unit digits.
        digits = tuple(2 - t if s % 3 == 2 else t
                       for s, t in zip(S, digits))
        out[digits] += y - x
    assert sum(out.values()) == D
    return D, out


def distribution(S):
    D, C = cells(S)
    ans = [0] * (len(S) + 1)
    for digits, weight in C.items():
        ans[digits.count(1)] += weight
    return tuple(Q(x, D) for x in ans)


def chi(t):
    return (0, 1, -1)[t % 3]


def pair_probability(x, y):
    d = gcd(x, y)
    u, v = x // d, y // d
    return Q(1, 9) + Q(2 * chi(u * v), 9 * u * v)


def orbit_counts(digits, S):
    return tuple(sum((t + j) % 3 == 1 if s % 3 else t == 1
                     for s, t in zip(S, digits))
                 for j in range(3))


def check_sets(a, b):
    cases = defaultdict(int)
    exceptional = 0
    for k in range(1, 13):
        for T in combinations(range(1, 13), k):
            S = T
            while all(s % 3 == 0 for s in S):
                S = tuple(s // 3 for s in S)
            D, C = cells(S)
            p = [0] * (k + 1)
            for digits, weight in C.items():
                p[digits.count(1)] += weight
            assert sum(i * p[i] for i in range(k + 1)) * 3 == k * D
            assert all(2 * mass <= p[0] for mass in C.values())
            assert all(sum(C.get(tuple((d + j) % 3 if s % 3 else d
                                       for s, d in zip(S, digits)), 0)
                           for j in range(3)) == 3 * mass
                       for digits, mass in C.items())
            raw = a * p[0] - b * p[1]
            assert (-1)**k * raw >= -D
            if k >= 3:
                assert p[0] <= Q(4, 9) * D
            u = sum(s % 3 != 0 for s in S)
            if k % 2 == 0 and u != 3:
                assert all(orbit_counts(digits, S).count(1) <= 2
                           for digits in C)
            if k == 4 and u == 3:
                exceptional += 1
                d = 0
                for digits, mass in C.items():
                    low = [t for s, t in zip(S, digits) if s % 3]
                    high = [t for s, t in zip(S, digits) if s % 3 == 0]
                    assert len(high) == 1
                    if high[0] != 1 and len(set(low)) == 3:
                        d += mass
                assert d <= 6 * p[0]
            cases[k] += 1
    print("Exact subset checks:", sum(cases.values()), "on [12]")
    print("Four-element exceptional cases:", exceptional)
    print("All cell, phase and eigenvalue checks passed.")


def main():
    a, b = Q(9, 4), Q(3, 2)
    assert (2 * a - b) / 3 == 1
    assert 1 / (1 + a) == Q(4, 13) < Q(8, 25)
    pairs = 0
    for x, y in combinations(range(1, 41), 2):
        assert distribution((x, y))[2] == pair_probability(x, y)
        pairs += 1
    print("Exact pair formula checks:", pairs)
    p = distribution((1, 4, 16))
    assert p == (Q(3, 8), Q(1, 3), Q(5, 24), Q(1, 12))
    print("Exceptional triple distribution:", ", ".join(map(str, p)))
    assert a * Q(4, 9) == 1
    laws = 0
    for y in range(31):
        for z in range(31):
            # Nonnegative probability laws of mean one on {0,1,2,3}
            # with denominator 30; check the exact identity.
            p2, p3 = Q(y, 30), Q(z, 30)
            p0 = p2 + 2 * p3
            p1 = 1 - p0 - p2 - p3
            if p1 >= 0:
                assert p0 + Q(2, 3) * p1 == Q(2, 3) - p2 / 3
                laws += 1
    print("High-triple probability laws:", laws)
    orbit_cases = 0
    for u in range(1, 25):
        for n0 in range(u + 1):
            for n1 in range(u - n0 + 1):
                n2 = u - n0 - n1
                for h in range(4):
                    x = (h + n0, h + n1, h + n2)
                    g = (b * x.count(1) - a * x.count(0)) / 3
                    if u != 3:
                        assert g <= 2 * b / 3
                    else:
                        assert g <= (b if h == 0 else
                                     2 * b / 3 if h == 1 else 0)
                    orbit_cases += 1
    print("Orbit composition checks:", orbit_cases)
    check_sets(a, b)
    print("All illustrative checks passed (exact arithmetic).")
    print("Universal density bound: 4/13 < 8/25.")


if __name__ == "__main__":
    main()
