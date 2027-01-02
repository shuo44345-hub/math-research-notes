#!/usr/bin/env python3
"""Finite exact checks of the common-gate determinant (not the proof)."""
from itertools import permutations, product
from functools import lru_cache
from collections import Counter


def scale(row, k):
    return tuple(k * a for a in row)


def compositions(total, caps):
    if total < 0 or any(c < 0 for c in caps) or total > sum(caps):
        return
    if not caps:
        if total == 0:
            yield ()
        return
    for x in range(max(0, total - sum(caps[1:])), min(total, caps[0]) + 1):
        for rest in compositions(total - x, caps[1:]):
            yield (x,) + rest


@lru_cache(None)
def patterns(mu, lam, content):
    if not content:
        return ((mu,),) if mu == lam else ()
    if sum(lam) - sum(mu) != sum(content):
        return ()
    caps = tuple(min(lam[i], mu[i - 1]) - mu[i] if i else
                 lam[0] - mu[0] for i in range(len(mu)))
    ans = []
    for inc in compositions(content[0], caps):
        new = tuple(x + y for x, y in zip(mu, inc))
        for tail in patterns(new, lam, content[1:]):
            ans.append((mu,) + tail)
    return tuple(ans)


def intervals(alpha, beta, lam, j):
    s = tuple(a - i - 1 for i, a in enumerate(alpha))
    t = tuple(a - i - 1 for i, a in enumerate(lam))
    gates = []
    for i in range(len(s)):
        lo, hi = s[i], s[i - 1] - 1 if i else t[0]
        b = beta[i] - i - 1
        if i < j:
            lo, hi = max(lo, b), min(hi, b)
        elif i == j:
            hi = min(hi, b - 1)
        if lo <= hi:
            gates.append((lo, hi))
    return s, t, tuple(gates)


def sign(perm):
    return (-1) ** sum(perm[i] > perm[j]
                       for i in range(len(perm)) for j in range(i + 1, len(perm)))


@lru_cache(None)
def gate_coefficient(alpha, beta, lam, content, j):
    """Signed determinant coefficient, no interlacing tests in the summands."""
    s, t, gates = intervals(alpha, beta, lam, j)
    total = 0
    for perm in permutations(range(len(s))):
        @lru_cache(None)
        def count(i, rem):
            if i == len(s):
                return int(not any(rem))
            length = t[perm[i]] - s[i]
            return sum(count(i + 1, tuple(a - b for a, b in zip(rem, v)))
                       for v in compositions(length, rem)
                       if any(a <= s[i] + v[0] <= b for a, b in gates))
        total += sign(perm) * count(0, content)
    return total


@lru_cache(None)
def ordinary_tables(rows, cols):
    if min(rows + cols, default=0) < 0 or sum(rows) != sum(cols):
        return 0
    if not rows:
        return int(not any(cols))
    return sum(ordinary_tables(rows[1:], tuple(a - b for a, b in zip(cols, v)))
               for v in compositions(rows[0], cols))


def bounded_ordinary(rows, cols, lower, upper):
    if any(a > b for a, b in zip(lower, upper)):
        return 0
    total = 0
    for mask in product((0, 1), repeat=len(rows)):
        shift = tuple(upper[i] + 1 if e else lower[i] for i, e in enumerate(mask))
        total += (-1) ** sum(mask) * ordinary_tables(
            tuple(a - b for a, b in zip(rows, shift)),
            (cols[0] - sum(shift),) + cols[1:])
    return total


def bounded_direct(rows, cols, lower, upper):
    if not rows:
        return int(not any(cols))
    return sum(bounded_direct(rows[1:], tuple(a - b for a, b in zip(cols, v)),
                              lower[1:], upper[1:])
               for v in compositions(rows[0], cols)
               if lower[0] <= v[0] <= upper[0])


def differences(seq):
    return [b - a for a, b in zip(seq, seq[1:])]


def main():
    cases = [
        ((0,), (4,), (1, 0, 3)),
        ((2, 1), (5, 3), (1, 2, 2)),
        ((2, 1, 0), (5, 3, 1), (2, 2, 2)),
        ((2, 1, 1), (4, 4, 2), (0, 2, 2, 2)),
        ((2, 1, 0, 0), (4, 3, 2, 1), (2, 1, 2, 2)),
        ((0, 0, 0), (4, 2, 1), (2, 2, 3)),
        ((1, 1), (1, 1), (0, 0)),
        ((1, 0), (2, 1), (2,)),
        ((1, 0), (1, 0), ()),
    ]
    cuts = pieces = interior = 0
    for mu, lam, nu in cases:
        base = sorted(patterns(mu, lam, nu))
        assert base
        interior += max(0, len(base) - 2)
        for k in range(1, 5):
            actual = patterns(scale(mu, k), scale(lam, k), scale(nu, k))
            for g in base:
                target = tuple(scale(row, k) for row in g)
                hist = Counter()
                for a in actual:
                    if a < target:
                        p = next((i, j) for i, row in enumerate(a)
                                 for j, x in enumerate(row) if x != target[i][j])
                        hist[p] += 1
                rhs = 1
                for i in range(1, len(g) - 1):
                    for j in range(len(mu)):
                        n = gate_coefficient(target[i - 1], target[i], scale(lam, k),
                                             scale(nu[i - 1:], k), j)
                        assert n == hist[i, j], (g, k, i, j, n, hist)
                        rhs += n
                        pieces += 1
                assert rhs == sum(a <= target for a in actual)
                cuts += 1
    print("Shapes/contents:", len(cases))
    print("Strictly interior base cuts:", interior)
    print("Stretched cuts checked:", cuts)
    print("First-difference determinant coefficients checked:", pieces)
    # Check shift/inclusion-exclusion independently.
    checks = 0
    for rows in product(range(4), repeat=2):
        for cols in compositions(sum(rows), (6, 6, 6)):
            for lo in product(range(2), repeat=2):
                for hi in product(range(3), repeat=2):
                    assert bounded_ordinary(rows, cols, lo, hi) == bounded_direct(rows, cols, lo, hi)
                    checks += 1
    print("Bounded-table inclusion-exclusion checks:", checks)
    # A genuinely interior cut, not an endpoint; check a finite stretch sequence.
    mu, lam, nu = cases[1]
    base = sorted(patterns(mu, lam, nu))
    print("Two-row illustrative base patterns:", len(base))
    g = base[len(base) // 2]
    assert base[0] < g < base[-1]
    vals = [sum(a <= tuple(scale(row, k) for row in g)
                for a in patterns(scale(mu, k), scale(lam, k), scale(nu, k)))
            for k in range(9)]
    print("Interior cut:", g)
    print("Stretch k=0..8:", vals)
    d = (len(nu) - 1) * (len(mu) - 1)
    rem = vals
    for _ in range(d + 1):
        rem = differences(rem)
    assert not any(rem)
    print("Finite difference check, order", d + 1, ":", rem)
    print("PASS (finite checks only)")


if __name__ == "__main__":
    main()
