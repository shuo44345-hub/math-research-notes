#!/usr/bin/env python3
"""Finite exact regression; the all-n theorem is proved in the note."""

from fractions import Fraction
from itertools import combinations
from math import comb, prod


def C(n, k):
    return comb(n, k) if n >= k >= 0 else 0


def weak(m, total):
    if m == 1:
        if total >= 0:
            yield (total,)
        return
    for x in range(total+1):
        for rest in weak(m-1, total-x):
            yield (x,) + rest


def bounded(m, total, cap):
    """Number of length-m weak compositions of total with coordinates <= cap."""
    if total < 0 or cap < 0:
        return 0
    return sum((-1)**i*C(m, i)*C(total-i*(cap+1)+m-1, m-1)
               for i in range(min(m, total//(cap+1))+1))


def uniform(n, q):
    return bounded(n, 3*q, q)


def removed(n, a, q):
    """Integer points with outside total < q in q times the panhandle cap."""
    b = n-a
    return sum(C(m+b-1, b-1)*bounded(a, 3*q-m, q)
               for m in range(q))


def interior_count(n, a, q):
    """Independent count in relint(qQ_a) union relint(qH_a).
    Inside coordinates strictly 0<x<q, outside positive with sum <=q;
    the b=1 boundary has x_out=q, permitted in relint(qH_a).
    """
    b = n-a
    return sum(C(m-1, b-1)*bounded(a, 3*q-m-a, q-2)
               for m in range(b, q+1))


def numerator(n, values):
    """Multiply the series by (1-z)^n, using n terms (dimension n-1)."""
    return [sum((-1)**p*C(n, p)*values[j-p] for p in range(j+1))
            for j in range(n)]


def check_caps():
    cases = reciprocity_cases = 0
    for n in range(4, 9):
        for q in range(4):
            points = [xs for xs in weak(n, 3*q) if max(xs) <= q]
            assert uniform(n, q) == len(points)
            for a in range(3, n):
                assert removed(n, a, q) == sum(sum(xs[a:]) < q for xs in points)
                cases += 1
        for a in range(3, n):
            d = numerator(n, [removed(n, a, q) for q in range(n)])
            assert not any(d[a+1:])
            for q in range(1, n+2):
                actual = removed(n, a, q)
                rec = sum(d[j]*C(q+n-1-j, n-1) for j in range(n))
                mirror = sum(d[j]*C(q+j-1, n-1) for j in range(n))
                assert actual == rec
                assert mirror == interior_count(n, a, q)
                if q < n-a:
                    assert mirror == 0
                reciprocity_cases += 1
    print(f"cap enumeration: {cases} cases; support and reciprocity: "
          f"{reciprocity_cases} cases")


def check_moments():
    cases = 0
    for n in range(2, 9):
        for R in range(9):
            F = C(n+R-1, R)
            for a in range(1, n):
                for r in range(R+1):
                    total = sum(C(s, r)*C(s+a-1, a-1)
                                *C(R-s+n-a-1, n-a-1)
                                for s in range(R+1))
                    right = Fraction(C(R, r)*prod(range(a, a+r)),
                                     prod(range(n, n+r)))
                    assert Fraction(total, F) == right
                    cases += 1
    print(f"factorial moments: {cases} exact rational identities")


def small_matroids():
    choices = [
        (6, [[0, 1, 2, 3], [0, 4, 5]]),
        (7, [[0, 1, 2, 3], [0, 4, 5, 6]]),
        (8, [[0, 1, 2, 3], [0, 4, 5, 6], [1, 4, 7]]),
        (8, [[0, 1, 2, 3], [4, 5, 6, 7]]),
    ]
    tested = 0
    for n, Ls in choices:
        lines = [frozenset(L) for L in Ls]
        assert max(map(len, lines)) < n-1
        assert all(len(a & b) <= 1 for a, b in combinations(lines, 2))
        # Specify the bases explicitly, then check the exchange axiom.
        bases = {frozenset(B) for B in combinations(range(n), 3)
                 if not any(set(B) <= L for L in lines)}
        assert bases
        for B in bases:
            for G in bases:
                for x in B-G:
                    assert any((B-{x}) | {y} in bases for y in G-B)
        assert all(any(set(pair) <= B for B in bases)
                   for pair in combinations(range(n), 2))
        # The specified >=3 element lines really are all such flats.
        actual_lines = set()
        for pair in combinations(range(n), 2):
            p = set(pair)
            closure = frozenset(p | {v for v in range(n) if v not in p
                                      and frozenset(p | {v}) not in bases})
            if len(closure) >= 3:
                actual_lines.add(closure)
        assert actual_lines == set(lines)
        for q in range(4):
            direct = sum(max(xs) <= q
                         and all(sum(xs[i] for i in L) <= 2*q for L in lines)
                         for xs in weak(n, 3*q))
            assert direct == uniform(n, q)-sum(removed(n, len(L), q) for L in lines)
            tested += 1
    print(f"small rank-three matroids: {len(choices)} basis-exchange checks, "
          f"{tested} direct dilation counts")


def uniform_h(n):
    # Adiprasito--Zhang (2.2), k=3, by the trinomial multisection.
    coeff = [1]
    for _ in range(n):
        next_coeff = [0]*(len(coeff)+2)
        for i, c in enumerate(coeff):
            next_coeff[i] += c
            next_coeff[i+1] += c
            next_coeff[i+2] += c
        coeff = next_coeff
    return [(coeff[3*j] if 3*j < len(coeff) else 0)
            - n*C(n, 2*j-1) + (C(n, 2) if j == 2 else 0)
            for j in range(n)]


def large_examples():
    # Disjoint specified A-element lines define a rank-three paving
    # matroid by the usual pair-intersection criterion. Fill the remaining
    # pairs with two-element lines. The cap formula uses only A-element lines.
    total_band = 0
    for n in range(4, 16):
        assert uniform_h(n) == numerator(n, [uniform(n, q) for q in range(n)])
    for n, A in [(512, 9), (729, 12), (1000, 15)]:
        assert n >= 512 and 216*(A+1)**3 <= n*n
        assert A >= 4 and A < n-1
        count = n//A
        assert count*A*(A-1) <= n*(n-1)
        hu = uniform_h(n)
        # Check the only possibly nonzero cap numerator coefficients,
        # and confirm additional coefficients vanish in finite regressions.
        cap = [sum((-1)**p*C(n, p)*removed(n, A, j-p)
                   for p in range(j+1)) for j in range(A+4)]
        assert not any(cap[A+1:])
        h = [hu[j]-(count*cap[j] if j <= A else 0) for j in range(n)]
        assert all(c >= 0 for c in h)
        mode = h.index(max(h))
        assert all(h[j-1] <= h[j] for j in range(1, mode+1))
        assert all(h[j-1] >= h[j] for j in range(mode+1, len(h)))
        for j in range(1, A+2):
            F = C(n+3*j-1, 3*j)
            Fprev = C(n+3*j-4, 3*j-3)
            R = 3*j
            r = 2*j+1
            # Direct numerical checks of the proof's uniform bounds.
            coordinate = Fraction(n*C(n+2*j-2, 2*j-1), F)
            lines = Fraction(count*C(R, r)*prod(range(A, A+r)),
                             prod(range(n, n+r)))
            assert coordinate <= Fraction(3, 16)
            assert lines <= Fraction(1, 8)
            L = uniform(n, j)-count*removed(n, A, j)
            assert Fraction(L, F) >= Fraction(11, 16)
            earlier = sum(C(n, p)*C(n+3*(j-p)-1, 3*(j-p))
                          for p in range(1, j+1))
            assert Fraction(earlier, F) <= Fraction(1, 7)
            exact_h = sum((-1)**p*C(n, p)
                          *(uniform(n, j-p)-count*removed(n, A, j-p))
                          for p in range(j+1))
            assert h[j] == exact_h
            assert Fraction(h[j], F) >= Fraction(61, 112)
            assert h[j-1] <= Fprev <= F//16**3
            assert h[j-1] < h[j]
            total_band += 1
        print(f"disjoint large lines: n={n}, A={A}, lines={count}, "
              f"strict prefix={A+1}, mode={mode}, "
              f"degree={max(j for j,c in enumerate(h) if c)}")
    print(f"uniform numerator cross-checks: 12; growing-region coefficient "
          f"checks: {total_band}")


def main():
    check_caps()
    check_moments()
    small_matroids()
    large_examples()
    print("PASS: exact finite regressions (not a proof of the all-n theorem)")


if __name__ == "__main__":
    main()
