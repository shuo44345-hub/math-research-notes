#!/usr/bin/env python3
"""Exact checks using independent Lascoux-polynomial and Schur Q formulas."""
from fractions import Fraction as F
from functools import cache
from math import comb, factorial, prod


def fall(n, r):
    return prod(n - j for j in range(r))


def binom(n, r):
    return F(fall(n, r), factorial(r)) if r >= 0 else 0


@cache
def sets(d, lo=1):
    """Strict positive partitions of weight d, in increasing order."""
    if d == 0:
        return ((),)
    return tuple((i,) + u for i in range(lo, d + 1)
                 for u in sets(d - i, i + 1))


def pf(I, entry):
    if not I:
        return 1
    assert len(I) % 2 == 0
    return sum((-1)**(j + 1) * entry(I[0], I[j]) *
               pf(I[1:j] + I[j + 1:], entry)
               for j in range(1, len(I)))


# Lascoux coefficients: JEMS Lemma 2.7.
@cache
def psi_pair(i, j):
    if i == -1:
        return 2**j
    return sum(comb(i + j, k) for k in range(i + 1, j + 1))


@cache
def psi(I):
    return pf(((-1,) + I) if len(I) % 2 else I, psi_pair)


# Lascoux polynomial: JEMS Example 4.4 and Lemma 5.7.
@cache
def lp_pair(n, i, j):
    if i == -1:
        return binom(n, j + 1)
    num = (j - i) * fall(n + 1, j + 2)
    den = factorial(i + 1) * factorial(j + 1) * factorial(i + j + 2)
    return F(num, den) * sum((-1)**k * fall(i, k) * fall(i + 1, k) *
                             factorial(i + j + 1 - k) * fall(n, i - k)
                             for k in range(i + 1))


@cache
def lp(n, I):
    return pf(((-1,) + I) if len(I) % 2 else I,
              lambda i, j: lp_pair(n, i, j))


@cache
def phi(n, d):
    # Gałązka Eq. (2), with J=I+1 and w(I)=sum(J)=d.
    return F(sum(len(J) * psi(tuple(j - 1 for j in J)) *
                 lp(n, tuple(j - 1 for j in J))
                 for J in sets(d)), n)


# Direct coefficient of ((1+t/2)/(1-t/2))^n, including n negative.
@cache
def q(n, r):
    return F(sum(binom(n, k) * binom(-n, r - k) * (-1)**(r - k)
                 for k in range(r + 1)), 2**r)


# Schur Q standard two-row and Pfaffian formulas, in decreasing order.
@cache
def Q_pair(n, a, b):
    if b == 0:
        return q(n, a)
    return q(n, a) * q(n, b) + 2 * sum(
        (-1)**j * q(n, a + j) * q(n, b - j) for j in range(1, b + 1))


@cache
def Q(n, J):
    I = J[::-1]
    if len(I) % 2:
        I = I + (0,)
    return pf(I, lambda a, b: Q_pair(n, a, b))


@cache
def A(n, d):
    return F(sum(len(J) * psi(tuple(j - 1 for j in J)) * Q(n, J)
                 for J in sets(d)), n)


# Independent Lascoux computations of phi(n,d) and phi(-n,d),
# and independent Schur Q computations of the auxiliary sums.
direct = parity = formulas = transforms = endpoints = above = 0
for n in range(1, 7):
    N = n * (n + 1) // 2
    for d in range(1, 31):
        for J in sets(d):
            I = tuple(j - 1 for j in J)
            assert Q(-n, J) == (-1)**d * Q(n, J)
            assert Q(0, J) == 0
            parity += 1
            # Positive-index Lascoux polynomial definition, JEMS Th.4.3.
            value = psi(tuple(i for i in range(n) if i not in I)) \
                if I[-1] < n else 0
            assert lp(n, I) == value
            direct += 1
        p = phi(n, d)
        neg = phi(-n, d)
        assert p.denominator == neg.denominator == 1
        rhs = (-1)**(d-1) * sum(2**(d-i) * comb(d-1, i-1) * phi(n, i)
                                for i in range(1, min(N, d) + 1))
        assert neg == rhs
        formulas += 1
        for z in (n, -n):
            signed = sum((-1)**(d-j) * comb(d-1, j-1) * A(z, j)
                         for j in range(1, d + 1))
            assert signed == phi(z, d)
            inverse = sum(comb(d-1, j-1) * phi(z, j)
                          for j in range(1, d + 1))
            assert inverse == A(z, d)
            transforms += 1
        if d == N:
            assert p == 1
            endpoints += 1
        if d > N:
            assert p == 0
            above += 1

print("Lascoux complement and polynomial comparisons:", direct)
print("Schur Q parity and zero-specialization checks:", parity)
print("Reciprocity comparisons n=1..6,d=1..30:", formulas)
print("Signed and inverse binomial transform pairs (both signs):", transforms)
print("Positive endpoint and beyond-support checks:", endpoints, above)
print("Rows n=2,3,4:", [tuple(int(phi(n, d)) for d in
                               range(1, n*(n+1)//2+1)) for n in (2, 3, 4)])
print("All exact checks passed. Finite checks illustrate, not replace, the proof.")
