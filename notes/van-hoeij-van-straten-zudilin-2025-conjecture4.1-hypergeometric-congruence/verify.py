"""Exact finite checks of the original prime-index reciprocal series.

No nonstandard packages. All arithmetic is rational or in a prime field.
"""
from fractions import Fraction
from math import comb, isqrt


def primes(limit):
    return [p for p in range(5, limit + 1, 2)
            if all(p % d for d in range(2, isqrt(p) + 1))]


def rising_mod(num, den, n, p):
    """Coefficients (num/den)_k/k!, retaining p-adic valuation separately."""
    assert den % p != 0
    value = 1
    valuation = 0
    result = [1]
    for k in range(1, n + 1):
        numerator = num + den * (k - 1)
        denominator = den * k
        while numerator % p == 0:
            numerator //= p
            valuation += 1
        while denominator % p == 0:
            denominator //= p
            valuation -= 1
        assert valuation >= 0
        value = value * numerator * pow(denominator, -1, p) % p
        result.append(value if valuation == 0 else 0)
    return result


def square_mod(a, n, p):
    return [sum(a[j] * a[k-j]
                for j in range(max(0, k-len(a)+1), min(k, len(a)-1)+1))
            % p for k in range(n+1)]


def div_mod(a, b, n, p):
    """Formal series division through degree n, with unit denominator."""
    c = []
    inverse = pow(b[0], -1, p)
    for k in range(n + 1):
        rhs = a[k] if k < len(a) else 0
        rhs -= sum(b[j] * c[k-j] for j in range(1, min(k, len(b)-1)+1))
        c.append(rhs * inverse % p)
    return c


def original_mod(p):
    a = rising_mod(1, 4, p, p)
    b = rising_mod(5, 8, p, p)
    numerator = rising_mod(7, 8, p, p)
    f = [u*v % p for u, v in zip(a, b)]
    return [16 * pow(9, -1, p) * c % p
            for c in div_mod(numerator, square_mod(f, p, p), p, p)]


def rising_fraction(a, n):
    result = [Fraction(1)]
    for k in range(1, n+1):
        result.append(result[-1] * (a+k-1)/k)
    return result


def original_fraction(n):
    a = rising_fraction(Fraction(1, 4), n)
    b = rising_fraction(Fraction(5, 8), n)
    numerator = rising_fraction(Fraction(7, 8), n)
    f = [u*v for u, v in zip(a, b)]
    f2 = [sum(f[j]*f[k-j] for j in range(k+1)) for k in range(n+1)]
    # From F^2 H=(1-x)^(-7/8), solve successively for H.
    h = []
    for k in range(n+1):
        h.append(numerator[k]-sum(f2[j]*h[k-j] for j in range(1,k+1)))
    return [Fraction(16, 9)*v for v in h]


def reduce_fraction(x, p):
    assert x.denominator % p != 0
    return x.numerator * pow(x.denominator, -1, p) % p


def check():
    counts = {r: 0 for r in (1, 3, 5, 7)}
    fraction_primes = fraction_coefficients = 0
    first = {}
    for p in primes(1200):
        series = original_mod(p)
        expected = 1 if p % 8 in (1, 7) else 5*pow(9, -1, p) % p
        assert series[p] == expected, (p, series[p], expected)
        counts[p % 8] += 1
        if p <= 13:
            first[p] = series[p]
        if p <= 43:
            exact = original_fraction(p)
            assert len(exact) == p+1
            for x, y in zip(exact, series):
                assert reduce_fraction(x, p) == y
                fraction_coefficients += 1
            fraction_primes += 1
    print("original modular coefficients: primes <=1200 =", sum(counts.values()))
    print("residue classes (1,3,5,7) =", tuple(counts.values()))
    print("original rational series: primes <=43 =", fraction_primes,
          "; coefficients =", fraction_coefficients)
    print("first residues (p, c_p mod p) =", tuple(first.items()))

    rational_checks = 0
    for p in primes(31):
        for A in range(p):
            for B in range(p):
                P = [comb(A,k)*comb(B,k) % p for k in range(min(A,B)+1)]
                numerator = [(-1)**k*comb(A+B,k) % p
                             for k in range(min(p,A+B)+1)]
                assert div_mod(numerator, square_mod(P,p,p),p,p)[p] == 0
                rational_checks += 1
    print("partial-fraction lemma: all A,B, primes 5..31 =", rational_checks)
    print("PASS: all exact checks; finite tests do not replace the proof.")


if __name__ == "__main__":
    check()
