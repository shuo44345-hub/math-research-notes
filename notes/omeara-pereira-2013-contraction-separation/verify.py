#!/usr/bin/env python3
"""Exact arithmetic checks supporting the OP contraction proof."""

from fractions import Fraction as F
from itertools import combinations
from math import comb


def even_alpha(n):
    return F(n - 2, 2 * (n - 1))


def odd_alpha(n):
    return F(2 * (n - 1), 5 * n)


def loop_cross(A, S):
    n = len(A)
    S = set(S)
    return sum(A[i][i] for i in S) + sum(
        A[i][j] for i in S for j in range(n) if j not in S)


def stochastic(A):
    return (all(v >= 0 for row in A for v in row)
            and all(sum(row) == 1 for row in A)
            and all(A[i][j] == A[j][i]
                    for i in range(len(A)) for j in range(len(A))))


def diagonal(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def uniform(n):
    return [[F(1, n)] * n for _ in range(n)]


def linear(*terms):
    n = len(terms[0][1])
    return [[sum(c * A[i][j] for c, A in terms)
             for j in range(n)] for i in range(n)]


def katz(parts):
    """One representative of each specified Katz block type."""
    n = sum(parts)
    M = [[F(0) for _ in range(n)] for _ in range(n)]
    base = 0
    for m in parts:
        if m == 1:
            M[base][base] = F(1)
        elif m == 2:
            M[base][base + 1] = M[base + 1][base] = F(1)
        else:
            assert m >= 3 and m % 2
            for i in range(m):
                j = (i + 1) % m
                M[base + i][base + j] = F(1, 2)
                M[base + j][base + i] = F(1, 2)
        base += m
    assert stochastic(M)
    return M


def partitions(n, low=1):
    if n == 0:
        yield ()
    else:
        for m in range(low, n + 1):
            if m <= 2 or m % 2:
                for tail in partitions(n - m, m):
                    yield (m,) + tail


def check_all_sizes():
    ne = no = tests = 0
    for n in range(3, 129):
        if n % 2 == 0:
            ne += 1
            a = even_alpha(n)
            for s in range(3, n, 2):
                assert F(s * (n - s + 1), n) >= F(2 * (n - 1), n)
                assert (1 - a) * F(s * (n - s + 1), n) >= 1
                tests += 1
            assert (1 - a) * F(2 * (n - 1), n) == 1
        else:
            no += 1
            a = odd_alpha(n)
            # Exact coefficients of the M,W,I decomposition.
            assert F(3, 5) * F(2 * (n - 1), 3 * n) == a
            assert F(2, 5) * (1 + F(1, n)) + F(1, 5) == 1 - a
            assert -F(2, 5 * n) + F(3, 5) * F(2, 3 * n) == 0
            # A sign list of odd length with trace one exists.
            plus, minus = (n + 1) // 2, (n - 1) // 2
            assert plus + minus == n and plus - minus == 1
            # Diagonal and off-diagonal of the conjugation average Q.
            d, o = F(1, n * n), F(n + 1, n * n)
            assert d + (n - 1) * o == 1
            assert d == (1 + F(1, n)) / n - F(1, n)
            assert o == (1 + F(1, n)) / n
            for s in range(3, n + 1, 2):
                assert F(s * (n - s + 3), 3 * n) >= 1
                assert s * (n - s + 3) - 3 * n == (s - 3) * (n - s)
                tests += 1
    print(f"size inequalities n=3..128: even {ne}, odd {no}, tests {tests}")


def check_katz():
    count = checks = 0
    for n in range(3, 11):
        W, I = uniform(n), diagonal(n)
        types = list(partitions(n))
        for parts in types:
            M = katz(parts)
            if n % 2 == 0:
                a = even_alpha(n)
                A = linear((a, M), (1 - a, W))
                R = A
            else:
                a = odd_alpha(n)
                A = linear((a, M), (1 - a, W))
                Q = linear((1 + F(1, n), W), (-F(1, n), I))
                assert stochastic(Q)
                R = linear((F(2 * (n - 1), 3 * n), M),
                           (F(1, 3), W), (F(2, 3 * n), I))
                assert A == linear((F(2, 5), Q), (F(3, 5), R))
            assert stochastic(R)
            for s in range(1, n + 1, 2):
                for S in combinations(range(n), s):
                    assert loop_cross(R, S) >= 1
                    checks += 1
            count += 1
        print(f"Katz types n={n}: {len(types)}, "
              f"odd subsets per type={2 ** (n - 1)}")
        if n % 2 == 0:
            M = katz((n - 1, 1))
            S = tuple(range(n - 1))
            assert loop_cross(M, S) == 0
            assert loop_cross(W, S) == F(2 * (n - 1), n)
            a = even_alpha(n)
            assert loop_cross(linear((a, M), (1 - a, W)), S) == 1
            b = (1 + a) / 2
            assert loop_cross(linear((b, M), (1 - b, W)), S) < 1
    print(f"Katz representatives={count}, actual odd-set checks={checks}")
    print("even smaller-hull upper witnesses verified at n=4,6,8,10")


def cutoff_arithmetic():
    N = 100 * 3 ** 32
    Hmax = 3 ** 16
    k = 100 * Hmax
    assert Hmax * k == N
    assert F(7, 3 * k) * Hmax == F(7, 300)
    assert F(10, 3) < F(11, 6) ** 2
    assert F(7, 300) < F(1, 6) ** 2
    assert even_alpha(4) > F(3, 10)
    assert odd_alpha(5) > F(3, 10)
    assert even_alpha(N) > F(3, 10)
    assert odd_alpha(N + 1) > F(3, 10)
    print(f"explicit cutoff N={N}, net cap={Hmax}, replicas={k}")
    print("strict squared inequalities: 10/3<121/36 and 7/300<1/36")


def main():
    check_all_sizes()
    check_katz()
    cutoff_arithmetic()
    print("PASS: exact rational checks for both parities and cutoff constants")


if __name__ == "__main__":
    main()
