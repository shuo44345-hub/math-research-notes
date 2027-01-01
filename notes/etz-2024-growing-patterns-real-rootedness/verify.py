#!/usr/bin/env python3
"""Exact finite bridge for the ETZ end-transposition theorem.

All polynomial coefficients, ordering tests, and sign evaluations are exact.
Floating point is used ONLY to propose dyadic sample points. The asserted
degree bounds are proved in proof.md. No numerical root finding is used.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from math import comb, exp, frexp, pi, sqrt, tan

N = 127


def choose(a, b):
    return comb(a, b) if a >= b >= 0 else 0


def inverse(p):
    q = [0] * len(p)
    for i, x in enumerate(p):
        q[x] = i
    return q


def stats(tau):
    des = [tau[i] > tau[i + 1] for i in range(len(tau) - 1)]
    pk = sum(not des[i - 1] and des[i] for i in range(1, len(des)))
    return sum(des), pk, pk + int(bool(des) and des[0])


def order_count(length, mode, stat, j):
    if mode == "D":
        return choose(j + length - 1 - stat, length)
    if mode == "P":
        scale, shift, power = 2 ** (2 * stat + 1), stat + 1, length - 1 - 2 * stat
    else:
        scale, shift, power = 4 ** stat, stat, length - 2 * stat
    return scale * sum(
        comb(power, h) * choose(j + length - shift - h, length)
        for h in range(power + 1)
    )


def rank_word(word, mode):
    if mode == "D":
        indices = sorted(range(len(word)), key=lambda i: (word[i], i))
    else:
        indices = sorted(
            range(len(word)),
            key=lambda i: (abs(word[i]), word[i] > 0, -i if word[i] < 0 else i),
        )
    return tuple(inverse(indices))


def check_small_orders():
    total = 0
    for length in range(1, 6):
        for j in range(3):
            for mode, alphabet, pos in (
                ("D", list(range(1, j + 1)), 0),
                ("P", [x for k in range(1, j + 1) for x in (-k, k)], 1),
                ("L", [0] + [x for k in range(1, j + 1) for x in (-k, k)], 2),
            ):
                actual = Counter(rank_word(word, mode) for word in product(alphabet, repeat=length))
                assert sum(actual.values()) == len(alphabet) ** length
                for p in permutations(range(length)):
                    expected = order_count(length, mode, stats(inverse(p))[pos], j)
                    assert actual[p] == expected
                    total += 1
    return total


def sample(n, s):
    """Propose a dyadic by floating point, then certify all uses exactly."""
    if 2 * s == n + 1:
        return Q(1)
    u = n / s if s <= sqrt(n) / 2 else pi / tan(s * pi / (n + 1))
    mantissa, power = frexp(exp(-u))
    return Q(round(mantissa * (1 << 16)), 1 << (16 - power))


def check_order(xs):
    assert xs and all(0 < x <= 1 for x in xs)
    assert all(a < b for a, b in zip(xs, xs[1:]))
    for x in xs:
        assert x.denominator == 1 << (x.denominator.bit_length() - 1)


def transform(f, n, signs):
    # Coefficients of (1-t)^(n+1) sum_j f[j] t^j, up to degree n.
    assert len(f) == n + 1
    return [sum(signs[r] * f[i - r] for r in range(i + 1)) for i in range(n + 1)]


def signed_horner(coeffs, y):
    p = y.numerator
    q = y.denominator.bit_length() - 1
    assert y.denominator == 1 << q
    z = coeffs[-1]
    for h, a in enumerate(coeffs[-2::-1], 1):
        z = -p * z + (a << (q * h))
    return z


def check_signs(coeffs, xs, start):
    for j, y in enumerate(xs, start):
        assert (-1) ** j * signed_horner(coeffs, y) > 0
    return len(xs)


def exact_constants():
    q = Q(3, 8)
    # e lower and upper bounds from the exponential series.
    assert 1 + 1 + Q(1, 2) + Q(1, 6) == Q(8, 3)
    assert sum(Q(1, x) for x in (1, 1, 2, 6, 24)) + Q(1, 120) / (1 - Q(1, 6)) < Q(11, 4)
    assert q + q**4 / (1 - q**5) < Q(2, 5)
    assert q**2 + q**8 / (1 - q**10) < Q(3, 20)
    assert q**2 / (1 - q**2) < Q(9, 40)
    assert Q(2, 5) + Q(3, 20) + Q(9, 40) < Q(4, 5)
    assert Q(6, 80) + Q(42, 1024) < Q(1, 8)
    assert Q(4 * (128 + 1)**2, 128) + 10 < 5 * 128
    assert Q(2) + Q(5 * 128, 18) < 128
    assert Q(113, 10)**2 < 128
    assert Q(11, 256) + Q(1089, 128) / Q(113, 10) < Q(4, 5)
    assert 128**2 * Q(4, 5)**64 < 1
    assert Q(129, 128)**2 * Q(9, 10) < 1 and Q(4, 5) < Q(9, 10)**2
    assert Q(128 * 129, 2**65) < Q(1, 5)
    assert Q(130, 128) * Q(3, 4) < 1
    assert Q(1, 2) < Q(3, 4)**2
    assert Q(2, (2**20)**2) < Q(1, 5)
    u = Q(1, 2**120)  # (2^20)^(-6)
    assert u / (1 - u) < Q(1, 2**20)


def finite_certificate():
    # Precompute single-occurrence enriched counts (two interior, one left).
    b = {}
    for m in range(3, N + 1):
        for tag, mode, p in ((0, "P", 0), (1, "P", 1), (2, "L", 1)):
            b[m, tag] = [order_count(m, mode, p, j) for j in range(N + 1)]

    counts = [0] * 5
    pairs = 0
    for n in range(3, N + 1):
        xp = [sample(n, s) for s in range(1, (n + 1)//2 + 1)]
        xl = [sample(n, j + 0.5) for j in range(n//2 + 1)]
        check_order(xp)
        check_order(xl)
        signs = [(-1)**r * comb(n + 1, r) for r in range(n + 1)]
        bp = transform([(2*j)**n for j in range(n + 1)], n, signs)
        bl = transform([(2*j + 1)**n for j in range(n + 1)], n, signs)
        for m in range((n + 3)//2, n + 1):
            assert m <= n <= 2*m - 2
            c = n - m + 1
            f = [0] + [j**n - c*j**(n-m)*choose(j+m-2, m)
                       for j in range(1, n + 1)]
            a = transform(f, n, signs)
            assert a[0] == 0 and a[1] == a[-1] == 1
            a = a[1:]
            counts[0] += check_signs(a, xp, 0)
            counts[1] += check_signs(a[::-1], xp, 0)

            for tag in (0, 1, 2):
                correction = [c*(2*j + int(tag == 2))**(n-m)*b[m, tag][j]
                              for j in range(n + 1)]
                base = bl if tag == 2 else bp
                h = [u - v for u, v in zip(base, transform(correction, n, signs))]
                if tag < 2:
                    # H has nominal palindromic degree n+1 and both
                    # endpoint coefficients zero.
                    assert h[0] == 0 and h[1:] == h[1:][::-1]
                    counts[2 + tag] += check_signs(h, xp, 1)
                else:
                    assert h == h[::-1]
                    counts[4] += check_signs(h, xl, 0)
            pairs += 1
    assert pairs == 4031
    assert counts == [172703, 172703, 172703, 172703, 174718]
    return pairs, counts


def main():
    exact_constants()
    print("Exact rational proof-constant checks: PASS")
    print("Small alphabet/permutation order-polynomial checks:", check_small_orders())
    pairs, counts = finite_certificate()
    print("Exact finite near-diagonal parameter pairs:", pairs)
    for name, count in zip(
        ("inverse descent", "reciprocal inverse descent", "first inverse peak",
         "second inverse peak", "inverse left peak"),
        counts
    ):
        print(f"{name} exact integer signs: {count}")
    print("Total exact finite strict signs:", sum(counts))
    print("All checks passed; the unbounded regions are proved analytically.")


if __name__ == "__main__":
    main()

