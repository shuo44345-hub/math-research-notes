#!/usr/bin/env python3
"""Exact rational illustrations of the analytic construction."""
from fractions import Fraction as Q
from itertools import product
from math import ceil, floor


def cubic(t, z):
    return z**3 - (1 + t) * z + 2 * t


def discriminant_equation(t):
    return (1 + t)**3 - 27 * t**2


def block_probs(t, z):
    assert Q(1, 4) <= t < Q(1, 2) and 0 < z < 1
    if z < Q(1, 2):
        return tuple(1 - p for p in reversed(block_probs(t, 1 - z)))
    w = 1 - z
    p2 = min(Q(1), t / z**2)
    p = ((t - z**2 * p2) / w**2, Q(0), p2,
         (1 - t - 2 * z * w * p2) / z**2)
    assert all(0 <= x <= 1 for x in p)
    assert z**2 * p[3] + 2 * z * w * p[2] + w**2 * p[1] == 1 - t
    assert z**2 * p[2] + 2 * z * w * p[1] + w**2 * p[0] == t
    return p


def degrees(n, values):
    d = [[Q(0)] * n for _ in range(3)]
    for e, x in values.items():
        for k, v in enumerate(e):
            d[k][v] += x
    return d


def fractional_edges(n, M, t):
    z = (Q(M, n**3) - t) / (1 - 2 * t)
    p = block_probs(t, z)
    f = [min(Q(1), max(Q(0), n * z - i)) for i in range(n)]
    x = {}
    for e in product(range(n), repeat=3):
        v = Q(0)
        for bits in product((0, 1), repeat=3):
            w = Q(1)
            for j, a in enumerate(e):
                w *= f[a] if bits[j] else 1 - f[a]
            v += w * p[sum(bits)]
        assert 0 <= v <= 1
        x[e] = v
    assert sum(x.values()) == M
    d = degrees(n, x)
    assert d == [[n*n*(t+(1-2*t)*s) for s in f] for _ in range(3)]
    return x


def null_direction(A, F):
    # Exact RREF; produce one null vector or certify full column rank.
    A = [[Q(v) for v in row] for row in A]
    pivots = []
    k = 0
    for j in range(F):
        r = next((i for i in range(k, len(A)) if A[i][j]), None)
        if r is None:
            continue
        A[k], A[r] = A[r], A[k]
        q = A[k][j]
        A[k] = [v / q for v in A[k]]
        for i in range(len(A)):
            if i != k and A[i][j]:
                q = A[i][j]
                A[i] = [v - q*w for v, w in zip(A[i], A[k])]
        pivots.append(j)
        k += 1
        if k == len(A):
            break
    if len(pivots) == F:
        return None
    j = next(i for i in range(F) if i not in pivots)
    v = [Q(0)] * F
    v[j] = 1
    for i, p in enumerate(pivots):
        v[p] = -A[i][j]
    return v


def round_tensor(n, values):
    # Exact floating-variable implementation of the rounding lemma.
    x = dict(values)
    target = degrees(n, x)
    total = sum(x.values())
    assert total.denominator == 1
    active = [(k, v) for k in range(3) for v in range(n)]
    moves = drops = 0
    while True:
        F = [e for e in x if 0 < x[e] < 1]
        if not F:
            break
        assert len(F) >= 2
        A = [[1]*len(F)] + [[int(e[k] == v) for e in F]
                            for k, v in active]
        d = null_direction(A, len(F))
        if d is None:
            i = next(i for i, row in enumerate(A[1:]) if sum(row) <= 3)
            active.pop(i)
            drops += 1
            continue
        assert all(sum(v*w for v, w in zip(row, d)) == 0 for row in A)
        a = min((1-x[e])/v if v>0 else -x[e]/v
                for e, v in zip(F, d) if v)
        assert a > 0
        for e, v in zip(F, d):
            x[e] += a * v
            assert 0 <= x[e] <= 1
        assert any(x[e] in (0, 1) for e in F)
        moves += 1
    assert all(v in (0, 1) for v in x.values()) and sum(x.values()) == total
    rounded = degrees(n, x)
    error = max(abs(rounded[k][v]-target[k][v])
                for k in range(3) for v in range(n))
    assert error < 3
    return {e for e, v in x.items() if v == 1}, error, moves, drops


def make_target(n, M, lo, hi, kind):
    if kind == 0:
        # Least balanced permitted list.
        q, r = divmod(M - n*lo, hi-lo)
        a = [hi]*q + ([lo+r] if r else [])
        a += [lo]*(n-len(a))
    elif kind == 1:
        q, r = divmod(M, n)
        a = [q+1]*r + [q]*(n-r)
    else:
        # A different intermediate target by balancing the extreme.
        a = make_target(n, M, lo, hi, 0)
        if a[0] - a[-1] >= 2:
            a[0] -= 1
            a[-1] += 1
    assert len(a) == n and sum(a) == M and all(lo <= d <= hi for d in a)
    return sorted(a, reverse=True)


def hinge_to_targets(n, edges, targets):
    E = set(edges)
    flips = 0
    for k in range(3):
        a = [sum(e[k] == i for e in E) for i in range(n)]
        order = sorted(range(n), key=lambda i: (-a[i], i))
        a = [a[i] for i in order]
        b = targets[k]
        assert sum(a) == sum(b)
        assert all(sum(a[:i]) >= sum(b[:i]) for i in range(n+1))
        while a != b:
            i = next(i for i in range(n) if a[i] != b[i])
            assert a[i] > b[i]
            j = next(j for j in range(i+1, n) if a[j] < b[j])
            assert a[i] - a[j] >= 2
            for e in sorted(E):
                if e[k] != order[i]:
                    continue
                f = list(e)
                f[k] = order[j]
                f = tuple(f)
                if f not in E:
                    E.remove(e)
                    E.add(f)
                    break
            else:
                raise AssertionError("missing balancing hinge")
            a[i] -= 1
            a[j] += 1
            flips += 1
            assert all(sum(a[:r]) >= sum(b[:r]) for r in range(n+1))
    for k in range(3):
        assert sorted((sum(e[k] == i for e in E) for i in range(n)),
                      reverse=True) == targets[k]
    assert len(E) == len(edges)
    return flips


def main():
    lo, hi = Q(278065, 10**6), Q(278067, 10**6)
    assert discriminant_equation(lo) > 0 > discriminant_equation(hi)
    assert Q(1, 4) < lo < hi < Q(2, 7)
    print("Root isolated between", lo, "and", hi)
    t = Q(7, 25)  # Exact rational above c.
    assert t > hi
    count = 0
    for j in range(1, 1000):
        z = Q(j, 1000)
        assert cubic(t, z) > 0
        p = block_probs(t, z)
        w = 1 - z
        assert z*z*p[3]+2*z*w*p[2]+w*w*p[1] == 1-t
        assert z*z*p[2]+2*z*w*p[1]+w*w*p[0] == t
        count += 1
    print("Exact fractional block checks:", count)
    for n, M in [(3, 11), (3, 16), (4, 21), (4, 42),
                 (5, 54), (5, 61), (5, 69), (6, 89), (6, 119)]:
        x = fractional_edges(n, M, t)
        E, err, moves, drops = round_tensor(n, x)
        assert len(E) == M
        L, H = ceil(t*n*n+3), floor((1-t)*n*n-3)
        if L < H and n*L <= M <= n*H:
            targets = [make_target(n, M, L, H, i) for i in range(3)]
            flips = hinge_to_targets(n, E, targets)
            print(f"n={n} M={M}: rounding error={err}, "
                  f"moves={moves}, drops={drops}, hinges={flips}")
        else:
            print(f"n={n} M={M}: rounding error={err}, "
                  f"moves={moves}, drops={drops}")
    t = Q(277, 1000)
    z = Q(653, 1000)
    assert t < lo and cubic(t, z) < 0
    for n in [1000, 10000, 100000]:
        x = floor(z*n)
        L = ceil(t*n*n)
        H = n*n-L
        assert x*H-x**3-2*(n-x)*L > 0
        print(f"Non-graphic example n={n}: high count={x}, "
              f"capacity deficit={x*H-x**3-2*(n-x)*L}")
    print("All finite illustrative checks passed (exact arithmetic).")


if __name__ == "__main__":
    main()
