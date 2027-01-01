#!/usr/bin/env python3
"""Exact ancillary certificate for the eight-asymmetry theorem.

The two independent enumerators use only Python's standard library.
The proof of the unbounded divisor obstruction is mathematical; this
program verifies the two finite residual cases and small AP regressions.
"""
from math import gcd, isqrt


def is_prime(n):
    return n >= 2 and all(n % q for q in range(2, isqrt(n) + 1))


def residual_cases(limit):
    return [(a, g, m)
            for a in range(2, limit + 1, 2)
            for g in range(4, a + 1, 2)
            for m in range(45, a * a, 2)
            if m % 7 and (g - 1) * a + g - 2 <= m < g * a
            and (not is_prime(m) or g in (4, 6))]


def normalize(n, A):
    return min(tuple(sorted(x * pow(a, -1, n) % n for x in A))
               for a in A)


def bitmask_enumeration(n, d=8, g=6):
    """Enumerate all unit supports containing 1 with no short zero sum."""
    last = g - 1
    units = [a for a in range(2, n) if gcd(a, n) == 1]
    universe = (1 << n) - 1
    counts = [0] * d
    leaves = []

    def rotate(mask, a):
        a %= n
        return ((mask << a) | (mask >> (n - a))) & universe

    def extend(old, a):
        # A zero sum newly introduced by a uses j copies of a.
        if any((old[last - j] >> ((-j * a) % n)) & 1
               for j in range(1, last + 1)):
            return None
        new = [1]
        for t in range(1, last + 1):
            new.append(old[t] | rotate(new[t - 1], a))
        return new

    def visit(A, state, first):
        counts[len(A) - 1] += 1
        if len(A) == d:
            leaves.append(A)
            return
        for j in range(first, len(units) - (d - len(A)) + 1):
            a = units[j]
            new = extend(state, a)
            if new is not None:
                visit(A + (a,), new, j + 1)

    initial = extend([1] * (last + 1), 1)
    assert initial is not None
    visit((1,), initial, 0)
    return counts, leaves


def set_enumeration(n, d=8, g=6):
    """Independent enumeration using nonempty sumsets from scratch."""
    units = [a for a in range(2, n) if gcd(a, n) == 1]
    counts = [0] * d
    leaves = []

    def valid(A):
        sums = {0}
        for _ in range(1, g):
            sums = {(x + a) % n for x in sums for a in A}
            if 0 in sums:
                return False
        return True

    def visit(A, first):
        counts[len(A) - 1] += 1
        if len(A) == d:
            leaves.append(A)
            return
        for j in range(first, len(units) - (d - len(A)) + 1):
            new = A + (units[j],)
            if valid(new):
                visit(new, j + 1)

    assert valid((1,))
    visit((1,), 0)
    return counts, leaves


CERTIFICATES = {
    (1, 2, 3, 4, 5, 6, 7, 8): (0, 1, 9, 10, 18, 19, 27, 31, 39),
    (1, 2, 3, 4, 5, 6, 7, 9): (0, 1, 8, 11, 16, 19, 24, 27, 32, 35, 40),
    (1, 2, 3, 4, 5, 6, 8, 9): (0, 1, 7, 11, 14, 18, 21, 25, 28, 32, 38),
    (1, 2, 3, 4, 5, 6, 8, 10): (0, 1, 7, 12, 14, 19, 21, 26, 28, 33, 37),
    (1, 2, 3, 4, 5, 7, 8, 9): (0, 1, 6, 11, 12, 17, 22, 23, 28, 33, 38),
    (1, 2, 3, 4, 6, 7, 8, 9): (0, 1, 5, 11, 15, 16, 25, 29, 38),
    (1, 2, 3, 4, 24, 26, 27, 28): (0, 1, 5, 6, 10, 11, 15, 42, 23),
    (1, 2, 3, 4, 25, 26, 27, 28): (0, 1, 5, 6, 10, 38, 19),
    (1, 2, 3, 5, 6, 7, 8, 9): (0, 1, 4, 11, 14, 15, 24, 25, 28, 35, 38),
    (1, 2, 3, 16, 17, 18, 33, 34): (0, 1, 4, 5, 8, 9, 12, 28, 44),
}


def assert_odd_induced_cycle(n, A, C):
    A = set(A)
    assert len(C) % 2 == 1 and len(C) >= 3
    assert len(set(C)) == len(C)
    assert all(0 <= v < n for v in C)
    actual = {(u, v) for u in C for v in C if (v - u) % n in A}
    perimeter = set(zip(C, C[1:] + C[:1]))
    assert actual == perimeter


def ap_cycle(m, d, g):
    """Alternating gaps proof, for the even-girth AP case."""
    ell = g + 1
    gaps = [d // 2 + (i % 2 == 0) for i in range(ell)]
    assert sum(gaps) <= m <= ell * d
    slack = m - sum(gaps)
    for i in range(ell):
        delta = min(slack, d - gaps[i])
        gaps[i] += delta
        slack -= delta
    assert slack == 0 and sum(gaps) == m
    assert all(gaps[i] + gaps[(i + 1) % ell] > d for i in range(ell))
    C = [0]
    for gap in gaps[:-1]:
        C.append(C[-1] + gap)
    return tuple(C)


def main():
    cases = residual_cases(8)
    assert cases == [(8, 6, 45), (8, 6, 47)]
    print("Residual (a,g,m) with a <= 8:", cases)

    expected = {45: [1, 15, 74, 95, 20, 3, 0, 0],
                47: [1, 34, 350, 1024, 1040, 690, 301, 80]}
    for n in (45, 47):
        counts, leaves = bitmask_enumeration(n)
        counts2, leaves2 = set_enumeration(n)
        assert counts == counts2 == expected[n]
        assert leaves == leaves2
        reps = sorted({normalize(n, A) for A in leaves})
        print("n =", n, "| depth counts:", counts,
              "| leaves:", len(leaves), "| scale classes:", len(reps))
        if n == 45:
            assert not reps
        else:
            assert set(reps) == set(CERTIFICATES)
            for A in reps:
                C = CERTIFICATES[A]
                assert_odd_induced_cycle(n, A, C)
                print("  support", A, "cycle", C)
    ap_checks = 0
    # Illustrations of the analytic AP construction, not a proof by testing.
    for m in range(3, 402, 2):
        if m % 7 == 0:
            continue
        for d in range(2, (m - 1) // 2 + 1, 2):
            g = (m + d - 1) // d
            if g % 2 == 0:
                assert_odd_induced_cycle(m, range(1, d + 1), ap_cycle(m, d, g))
                ap_checks += 1
    print("Alternating AP gap construction regressions:", ap_checks)
    print("PASS: both enumerations agree, every finite residual eliminated.")


if __name__ == "__main__":
    main()
