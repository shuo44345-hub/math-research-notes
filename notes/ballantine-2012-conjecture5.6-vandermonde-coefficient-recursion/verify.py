#!/usr/bin/env python3
"""Exact finite checks of Ballantine's local and global coefficient identities."""
from itertools import permutations
from math import comb, factorial
from functools import cache


@cache
def allocations(n, k, p):
    """All n-tuples in [0,p] summing to k, with product binomial weights."""
    if n == 0:
        return (((), 1),) if k == 0 else ()
    if k < 0 or k > n * p:
        return ()
    out = []
    for t in range(max(0, k - (n - 1) * p), min(k, p) + 1):
        for rest, c in allocations(n - 1, k - t, p):
            out.append(((t,) + rest, comb(p, t) * c))
    return tuple(out)


def coef(e, p):
    """Coefficient of x^e in prod_{i<j}(x_i-x_j)^p."""
    n = len(e)
    if sum(e) != p * n * (n - 1) // 2:
        return 0
    if e and (min(e) < 0 or max(e) > p * (n - 1)):
        return 0
    if p % 2 and len(set(e)) < n:
        return 0
    sign = 1
    if p % 2:
        sign = (-1) ** sum(e[i] < e[j] for i in range(n)
                           for j in range(i + 1, n))
    return sign * canonical(tuple(sorted(e, reverse=True)), p)


@cache
def canonical(e, p):
    """Expand prod_{i<n}(x_i-x_n)^p and recurse on n-1 variables."""
    n = len(e)
    if n <= 1:
        return 1
    ans = sum(c * coef(tuple(x - p + t for x, t in zip(e[:-1], ts)), p)
              for ts, c in allocations(n - 1, e[-1], p))
    return (-1) ** e[-1] * ans


def parts(k, n, hi):
    """All partitions of k into at most n parts, padded to n, max part hi."""
    if n == 0:
        if not k:
            yield ()
        return
    for v in range(min(k, hi), max(0, (k + n - 1) // n) - 1, -1):
        for rest in parts(k - v, n - 1, v):
            yield (v,) + rest


def expand(n, p):
    """Independent direct sparse polynomial multiplication."""
    poly = {(0,) * n: 1}
    for i in range(n):
        for j in range(i + 1, n):
            out = {}
            for e, c in poly.items():
                for t in range(p + 1):
                    z = list(e)
                    z[i] += p - t
                    z[j] += t
                    z = tuple(z)
                    out[z] = out.get(z, 0) + c * (-1)**t * comb(p, t)
            poly = {z: c for z, c in out.items() if c}
    return poly


def bounded_compositions(k, n, hi):
    if n == 0:
        if k == 0:
            yield ()
        return
    for v in range(max(0, k - (n - 1) * hi), min(k, hi) + 1):
        for rest in bounded_compositions(k - v, n - 1, hi):
            yield (v,) + rest


# Compare the recursive coefficient routine to direct polynomial expansion,
# including all zero coefficients in the bounded degree range.
direct = 0
for n in range(1, 5):
    for p in (3, 4):
        poly = expand(n, p)
        for e in bounded_compositions(p * n * (n - 1) // 2, n, p * (n - 1)):
            assert coef(e, p) == poly.get(e, 0)
            direct += 1

# Local coefficient sums, using actual distinct permutations.
local = terms = 0
for m in range(1, 8):
    for rho in parts(m, m, m):
        A = set(permutations(rho))
        B = set(permutations(rho + (0,)))
        sm = sum(coef(tuple(2 * m - 3 - i + v for i, v in enumerate(u)), 3)
                 for u in A)
        sn = sum(coef(tuple((2 * m if i == 0 else 2 * m - 1 - i) + v
                            for i, v in enumerate(u)), 3) for u in B)
        assert sn == (-1)**m * (m + 1) * sm
        local += 1
        terms += len(A) + len(B)

# Direct global coefficient comparison for every admissible partition.
globaln = nonzero = interior = 0
for n in range(2, 9):
    for m in range(1, n):
        a = 2 * n - m - 2
        for tail in parts(n * (n - 1) - m * a, n - m, a):
            lam = (a,) * m + tail
            if sum(x > 0 for x in lam) < n - 1:
                continue
            mu = (2 * n - m,) + (2 * n - m - 1,) * m + tail
            assert sum(lam) == n * (n - 1) and sum(mu) == n * (n + 1)
            assert tuple(sorted(lam, reverse=True)) == lam
            assert tuple(sorted(mu, reverse=True)) == mu
            x = coef(tuple(v + n - 1 - i for i, v in enumerate(lam)), 3)
            y = coef(tuple(v + n - i for i, v in enumerate(mu)), 3)
            assert y == (-1)**m * (m + 1) * x
            globaln += 1
            nonzero += bool(x)
            interior += 2 <= m <= n - 2

# D_N = V_N^4 / (prod_i x_i)^{2(N-1)}.  The weight's constant term
# and p_1 p_{-1} moment are obtained from quartic coefficients.
norms = 0
for n in range(1, 7):
    b = (2 * (n - 1),) * n
    D = coef(b, 4)
    assert D == factorial(2 * n) // 2**n
    if n == 1:
        moment = D
    else:
        t = list(b)
        t[0] += 1
        t[1] -= 1
        moment = n * D + n * (n - 1) * coef(tuple(t), 4)
    assert (2 * n - 1) * moment == n * D
    norms += 1

print("Direct polynomial vs recursive coefficients, n<=4, powers 3,4:", direct)
print("Local Eq. (4), m<=7: partitions, distinct coefficient terms:", local, terms)
print("Global Eq. (2), n<=8: cases, nonzero, interior:", globaln, nonzero, interior)
print("Dyson quartic constant terms and degree-one moments, n<=6:", norms)
print("All exact checks passed. Finite checks illustrate, not replace, the proof.")
