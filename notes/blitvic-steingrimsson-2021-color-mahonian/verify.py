#!/usr/bin/env python3
"""Exact finite illustrations of the two color-encoded polynomial identities."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product
from math import factorial


def inv(w):
    return sum(a > b for i, a in enumerate(w) for b in w[i + 1:])


def maj(w):
    return sum(i for i, (a, b) in enumerate(zip(w, w[1:]), 1) if a > b)


def mul(a, b):
    c = Counter()
    for i, x in a.items():
        for j, y in b.items():
            c[i+j] += x*y
    return c


def shift(a, r):
    return Counter({i+r: x for i, x in a.items()})


@lru_cache(None)
def gaussian(n, r):
    if r == 0 or r == n:
        return Counter({0: 1})
    return gaussian(n-1, r-1) + shift(gaussian(n-1, r), r)


@lru_cache(None)
def ders(m):
    return tuple(p for p in permutations(range(1, m+1))
                 if all(x != i for i, x in enumerate(p, 1)))


@lru_cache(None)
def dp(m, stat):
    return Counter(stat(p) for p in ders(m))


@lru_cache(None)
def h(r, k):
    a, b = Counter(), Counter()
    for c in product(range(1, k+1), repeat=r):
        a[inv(c)] += 1
        b[maj(c)] += 1
    assert a == b
    return a


def predict(n, k, r, stat):
    return shift(mul(mul(gaussian(n, r), dp(n-r, stat)), h(r, k)), r)


def direct(n, k):
    a = [Counter() for _ in range(n+1)]
    b = [Counter() for _ in range(n+1)]
    for p in permutations(range(1, n+1)):
        fix = [i for i, x in enumerate(p, 1) if i == x]
        r = len(fix)
        for colors in product(range(1, k+1), repeat=r):
            c = dict(zip(fix, colors))
            w = tuple((c.get(i, 0), p[i-1]) for i in range(1, n+1))
            w += ((0, n+1),)
            a[r][inv(w)] += 1
            b[r][maj(w)] += 1
    return a, b


def fixed_pair_checks():
    pairs = shuffles = 0
    for n in range(7):
        for r in range(n+1):
            m = n-r
            for d in ders(m):
                for c in product((1, 2), repeat=r):
                    # Distinct high labels, ties in c broken by occurrence order.
                    high = [0]*r
                    for rank, j in enumerate(sorted(range(r), key=lambda j: (c[j], j)), m+2):
                        high[j] = rank
                    assert inv(c) == inv(high) and maj(c) == maj(high)
                    a, b = Counter(), Counter()
                    for slots in combinations(range(n), r):
                        it = iter(high)
                        il = iter(d)
                        subset = set(slots)
                        w = tuple(next(it) if i in subset else next(il) for i in range(n))
                        w += (m+1,)
                        a[inv(w)] += 1
                        b[maj(w)] += 1
                        shuffles += 1
                    assert a == shift(gaussian(n, r), inv(d)+inv(c)+r)
                    assert b == shift(gaussian(n, r), maj(d)+maj(c)+r)
                    pairs += 1
    return pairs, shuffles


def main():
    # Check every r-sector of both polynomials, then all-r coefficient claims.
    classes = strata = objects = 0
    for n in range(8):
        for k in range(5):
            a, b = direct(n, k)
            for r in range(n+1):
                assert a[r] == predict(n, k, r, inv)
                assert b[r] == predict(n, k, r, maj)
                strata += 1
            I, M = sum(a, Counter()), sum(b, Counter())
            assert sum(I.values()) == sum(M.values())
            assert sum(I.values()) == sum(
                factorial(n)//(factorial(r)*factorial(n-r))*k**r*len(ders(n-r))
                for r in range(n+1))
            objects += sum(I.values())
            if n <= 2:
                assert I == M
            else:
                assert I[1] == 0 and M[1] == 1
            if n == 3:
                assert I[2] == M[2]+1 and M[1] == I[1]+1
                assert all(I[j] == M[j] for j in (I.keys() | M.keys())-{1,2})
            if n == 3 and k == 1:
                print("n=3,k=1: inv coefficients", sorted(I.items()))
                print("n=3,k=1: maj coefficients", sorted(M.items()))
            classes += 1
    p, s = fixed_pair_checks()
    print("Complete colored enumerations for n=0..7, k=0..4:", classes)
    print("Fixed-point-number strata checked for both statistics:", strata)
    print("Colored arrangements enumerated:", objects)
    print("Conditional (derangement,color word) pairs checked:", p)
    print("Conditional terminal shuffles enumerated:", s)
    print("All polynomial, coefficient and cardinality checks passed.")


if __name__ == "__main__":
    main()
