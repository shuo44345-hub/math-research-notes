#!/usr/bin/env python3
"""Finite regression checks accompanying the terminal-mass proof.

No exhaustive group enumeration or inference of the theorems from samples.
"""
from itertools import product
from math import prod


def compositions(total, max_part):
    """All positive integer compositions, each part at most max_part."""
    if total == 0:
        yield ()
        return
    for x in range(1, min(max_part, total) + 1):
        for tail in compositions(total - x, max_part):
            yield (x,) + tail


def check_terminal_profiles():
    profiles = 0
    first_cases = 0
    empty_prefixes = 0
    second_cases = 0
    # The indices are relative to an arbitrary j >= 2 in the proof.
    # These are synthetic integer profiles, not actual group data.
    for n in range(1, 8):
        for s in range(1, n + 1):
            for total in range(2 * n - s + 1, 2 * n + 1):
                for ns in compositions(total, n):
                    profiles += 1
                    a = max(i for i in range(len(ns)) if sum(ns[i:]) >= s)
                    S = sum(ns[a + 1:])
                    t = s - S
                    assert 0 <= S < s and 1 <= t <= ns[a]
                    A = sum(ns[i] for i in range(len(ns)) if (i - a) % 2 == 0)
                    B = total - A
                    pre_a = tuple(i for i in range(a) if (i - a) % 2 == 0)
                    sel_a = sum(ns[i] for i in pre_a) + sum(ns[a:])
                    assert sel_a == A + sum(
                        ns[i] for i in range(a + 1, len(ns)) if (i - a) % 2
                    )
                    if pre_a:
                        assert pre_a[-1] == a - 2
                        assert all(y - x == 2 for x, y in zip(pre_a, pre_a[1:]))
                    else:
                        empty_prefixes += 1
                    assert prod(x + 1 for x in ns[a + 1:]) <= 2 ** S
                    if a == 0:
                        first_cases += 1
                        assert sel_a == total and total > n
                        continue
                    second_cases += 1
                    pre_b = tuple(i for i in range(a - 1) if (i - a) % 2)
                    sel_b = sum(ns[i] for i in pre_b) + ns[a - 1] + t + S
                    if pre_b:
                        assert pre_b[-1] == a - 3
                        assert all(y - x == 2 for x, y in zip(pre_b, pre_b[1:]))
                    else:
                        empty_prefixes += 1
                    assert sel_b == B + t + sum(
                        ns[i] for i in range(a + 1, len(ns)) if (i - a) % 2 == 0
                    )
                    assert (t + 1) * prod(x + 1 for x in ns[a + 1:]) <= 2 ** s
                    assert sel_a + sel_b == total + s > 2 * n
    assert first_cases + second_cases == profiles
    print("Terminal profiles:", profiles, "first-only:", first_cases,
          "two selections:", second_cases, "empty prefixes:", empty_prefixes)


def prime_counts(limit):
    flags = [True] * (limit + 1)
    flags[0:2] = [False, False]
    for d in range(2, limit + 1):
        if d * d > limit:
            break
        if flags[d]:
            for q in range(d * d, limit + 1, d):
                flags[q] = False
    counts = [0] * (limit + 1)
    for q in range(1, limit + 1):
        counts[q] = counts[q - 1] + int(flags[q])
    return counts


def check_hall_arithmetic():
    maximum = 1000
    prime_pi = prime_counts(2 * maximum)
    tests = 0
    corollary_tests = 0
    previous_bounds = {1: 2, 2: 5, 3: 8, 4: 12, 5: 18, 6: 24, 7: 29}
    for n in range(2, maximum + 1):
        s = n.bit_length() - 1
        N = 2 * n - s
        assert 1 <= s <= n
        assert N >= n >= 2 ** s
        for m in range(1, n + 1):
            sp = min(s, m)
            assert 1 <= sp <= m
            assert 2 * m - sp <= N
            assert 2 ** sp <= N
            assert 4 * m - sp <= 4 * n - s
            tests += 1
        if n >= 8:
            assert prime_pi[2 * n] - n // 2 <= 3
            assert 4 * n - s + prime_pi[N] <= (9 * n) // 2
            corollary_tests += 1
    assert all(bound <= 9 * n // 2 for n, bound in previous_bounds.items())
    print("Hall parameter tests:", tests, "numerical n>=8 checks:",
          corollary_tests, "old small values:", len(previous_bounds))


def check_four_prime_example():
    lam, zeta = 7, 4
    assert pow(lam, 7, 29) == 1 and all(pow(lam, j, 29) != 1 for j in range(1, 7))
    assert pow(zeta, 29, 59) == 1 and all(pow(zeta, j, 59) != 1 for j in range(1, 29))
    diag = tuple(pow(lam, 2 ** i, 29) for i in range(3))
    assert len(set(diag)) == 3 and 1 not in diag

    def Du(u):
        return tuple(d * x % 29 for d, x in zip(diag, u))

    def Cu(u):
        return (u[1], u[2], u[0])

    def Cinv(u):
        return (u[2], u[0], u[1])

    # The dual weight vectors of U on V; j is taken modulo 7.
    weights = tuple(tuple(pow(lam, (-j * 2 ** i) % 7, 29) for i in range(3))
                    for j in range(7))
    assert len(set(weights)) == 7
    assert all(any(x for x in w) for w in weights)

    def phi(j, u):
        return sum(x * y for x, y in zip(weights[j % 7], u)) % 29

    u_tests = 0
    weight_tests = 0
    fixed_nonzero = 0
    # Check all 29^3 vectors of U; no enumeration of G or V.
    for u in product(range(29), repeat=3):
        assert Cu(Du(Cinv(u))) == Du(Du(u))  # C D C^{-1} = D^2
        assert Cu(Cu(Cu(u))) == u
        for j in range(7):
            assert phi(j, Du(u)) == phi(j - 1, u)
            assert phi(j, Cu(u)) == phi(4 * j, u)
            assert pow(zeta, phi(j, Du(u)), 59) == pow(zeta, phi(j - 1, u), 59)
            assert pow(zeta, phi(j, Cu(u)), 59) == pow(zeta, phi(4 * j, u), 59)
            weight_tests += 1
        assert (Cu(u) == u) == (u[0] == u[1] == u[2])
        if Cu(u) == u and any(u):
            assert all(phi(j, u) != 0 for j in range(7))
            fixed_nonzero += 1
        u_tests += 1
    # Check permutation covariance on the seven V coordinates.
    for j in range(7):
        assert (2 * ((4 * j + 1) % 7)) % 7 == (j + 2) % 7
        assert (2 ** 3 * j) % 7 == j
    for exponent in range(1, 7):
        for d in diag:
            assert sum(pow(d, exponent * h, 29) for h in range(7)) % 29 == 0
    for exponent in range(1, 29):
        assert sum(pow(zeta, exponent * h, 59) for h in range(29)) % 59 == 0
    assert (1 + 2 + 4) % 7 == 0
    periods = tuple(phi(j, (1, 1, 1)) for j in range(7))
    assert periods == (3, 7, 7, 21, 7, 21, 21)
    assert fixed_nonzero == 28
    print("Finite-field U vectors:", u_tests, "weight covariance tests:",
          weight_tests, "fixed nonzero U vectors:", fixed_nonzero)
    print("Gaussian periods mod 29:", periods)
    print("All finite regression checks passed; the proofs are not finite searches.")


if __name__ == "__main__":
    check_terminal_profiles()
    check_hall_arithmetic()
    check_four_prime_example()
