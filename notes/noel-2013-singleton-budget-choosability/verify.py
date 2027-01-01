#!/usr/bin/env python3
"""Exact arithmetic regression checks for the singleton-budget note.

The unbounded theorem is proved analytically in proof.md.
No list-coloring enumeration, random search, or floating-point arithmetic.
"""
from itertools import combinations_with_replacement, permutations


def ell(k):
    return 3 * k // 2


def budget(k, t):
    return ell(k) - ell(k - t) - t


def f(k, h, q):
    M = 4 * k - 1
    return q * (M - ell(k)) // (M - h)


def u(q):
    return 3 * q // 4


def v(q):
    return 5 * q // 8


def steps(s, step):
    j = 0
    while s > 4:
        nxt = step(s)
        assert 0 <= nxt < s
        s = nxt
        j += 1
    return j


def gh(k, h, s):
    return steps(s, lambda q: f(k, h, q))


def dynamic(k, t, sizes):
    b = budget(k, t)
    H = 0
    for s in sizes:
        H += gh(k, H, s)
        if H > b:
            return None
    return H


def check_arithmetic():
    pairs = states = grid = 0
    for k in range(2, 81):
        M = 4 * k - 1
        l = ell(k)
        assert 2 * l == 3 * k - (k % 2)
        for t in range(1, k):
            b = budget(k, t)
            assert b == t // 2 + (k % 2 == 0 and t % 2 == 1)
            assert 0 <= b < l <= M
            assert l - b == t + ell(k - t) >= k
            pairs += 1
            for h in range(b + 1):
                previous_q = -1
                correction = -3 + 4 * (k % 2) + 5 * h
                assert 8 * (M - l) - 5 * (M - h) == correction
                for q in range(0, 3 * k + 2):
                    fq = f(k, h, q)
                    assert 0 <= fq <= u(q)
                    assert fq >= previous_q
                    assert q == 0 or fq < q
                    assert q - (q * (l - h) + M - h - 1) // (M - h) == fq
                    if h:
                        assert f(k, h - 1, q) <= fq
                    if q * (1 + 5 * h) < M - h:
                        assert fq <= v(q)
                        grid += 1
                    previous_q = fq
                    states += 1
            assert all(f(k, 0, q) <= v(q) for q in range(3 * k + 2))
            if k % 2 == 0:
                assert f(k, 0, 8) <= 4
    print("budget/parity instances:", pairs)
    print("floor, shrinkage, monotonicity and uniform 3/4 states:", states)
    print("strict eighth-grid comparisons:", grid)


def check_profiles():
    profiles = ordered = static_pass = dynamic_pass = fixed_pass = simple_pass = 0
    # All unordered tuples of at most three oversized sizes in [5,16],
    # for k<=12 and positive t, whenever filling other parts with size 2
    # makes the total order <=4k. Every distinct order is tested.
    for k in range(2, 13):
        for t in range(1, k):
            b = budget(k, t)
            M = 4 * k - 1
            for a in range(1, min(3, k - t) + 1):
                for sizes in combinations_with_replacement(range(5, 17), a):
                    if sum(sizes) + t + 2 * (k - t - a) > 4 * k:
                        continue
                    profiles += 1
                    static = any(sum(gh(k, B, s) for s in sizes) <= B
                                 for B in range(b + 1))
                    B = sum(steps(s, v) for s in sizes)
                    fixed = B <= b and max(sizes) * (1 + 5 * B) < M - B
                    simple = sum(steps(s, u) for s in sizes) <= b
                    if fixed or simple:
                        assert static
                    static_pass += static
                    fixed_pass += fixed
                    simple_pass += simple
                    for permutation in sorted(set(permutations(sizes))):
                        ordered += 1
                        H = dynamic(k, t, permutation)
                        if static:
                            assert H is not None
                        dynamic_pass += H is not None
    print("feasible small unordered profiles / ordered tests:", profiles, ordered)
    print("static / fixed-grid / uniform-3/4 successes:",
          static_pass, fixed_pass, simple_pass)
    print("dynamic ordered successes:", dynamic_pass)
    # Illustrates use of previous-part budget rather than final budget.
    assert dynamic(12, 9, (5, 30)) == 5
    assert all(sum(gh(12, B, s) for s in (5, 30)) > B
               for B in range(budget(12, 9) + 1))
    print("ordered example k=12,t=9,sizes=(5,30): dynamic 5, static fails")


def check_one_part():
    # Exact base and induction inequalities in Corollary 4.
    for t in (8, 9):
        j = t // 2
        assert (3 * t + 4) * 5**j < 5 * 8**j
    for t in range(8, 1001):
        assert 5 * (3 * t + 10) < 8 * (3 * t + 4)
        assert steps(3 * t + 4, v) <= t // 2
    examples = 0
    for k in range(2, 201):
        for t in range(1, k):
            if t >= 8 or (k % 2 == 0 and t in (1, 3, 5, 6, 7)):
                s = 3 * t + 4
                assert s + t + 4 * (k - t - 1) == 4 * k
                assert dynamic(k, t, (s,)) is not None
                examples += 1
    print("one-large full-order examples (k<=200):", examples)


def check_two_parts():
    for t in (20, 22):
        s = 3 * t // 2 + 4
        j = t // 4
        assert s * 5**j < 5 * 8**j
    cases = 0
    for t in range(20, 1001, 2):
        s = 3 * t // 2 + 4
        assert 5 * (s + 6) < 8 * s
        B = 2 * steps(s, v)
        assert B <= 2 * (t // 4) <= t // 2
        # Integer ceiling and the exact strict threshold.
        k0 = max(t + 2, (s * (1 + 5 * B) + B + 2 + 3) // 4)
        for k in (k0, k0 + 1, k0 + 100):
            assert t + 2 * s + 4 * (k - t - 2) == 4 * k
            assert s * (1 + 5 * B) < 4 * k - 1 - B
            assert B <= budget(k, t)
            assert sum(gh(k, B, z) for z in (s, s)) <= B
            assert dynamic(k, t, (s, s)) is not None
            cases += 1
    s = 34
    B = 2 * steps(s, v)
    k0 = max(22, (s * (1 + 5 * B) + B + 5) // 4)
    assert B == 10 and k0 == 437
    print("two-large exact-threshold examples:", cases)
    print("t=20: sizes=(34,34), B=10, threshold k=437")


if __name__ == "__main__":
    check_arithmetic()
    check_profiles()
    check_one_part()
    check_two_parts()
    print("PASS: integer regression checks; unbounded proof is analytic.")
