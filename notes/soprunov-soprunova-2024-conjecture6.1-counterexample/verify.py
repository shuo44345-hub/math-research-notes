#!/usr/bin/env python3
"""Finite exact regressions for the counterexample; no external dependencies."""

from itertools import combinations, permutations, product


def det3(m):
    ans = 0
    for p in permutations(range(3)):
        inversions = sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3))
        term = m[0][p[0]] * m[1][p[1]] * m[2][p[2]]
        ans += (-1 if inversions % 2 else 1) * term
    return ans


def matrix(r, s):
    return ((1, r, s), (r, 1, r * s + 1), (s, r * s + 1, 1))


def principal_minors(m):
    return tuple(m[i][i] * m[j][j] - m[i][j] ** 2
                 for i, j in combinations(range(3), 2))


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def hull(points):
    pts = sorted(set(points))
    if len(pts) <= 1:
        return tuple(pts)

    def half(seq):
        result = []
        for p in seq:
            while len(result) >= 2 and cross(result[-2], result[-1], p) <= 0:
                result.pop()
            result.append(p)
        return result

    return tuple(half(pts)[:-1] + half(reversed(pts))[:-1])


def vol2(poly):
    if len(poly) < 3:
        return 0
    return abs(sum(a[0] * b[1] - a[1] * b[0]
                   for a, b in zip(poly, poly[1:] + poly[:1])))


def mixed(p, q):
    pq = hull((a[0] + b[0], a[1] + b[1]) for a, b in product(p, q))
    numerator = vol2(pq) - vol2(p) - vol2(q)
    assert numerator >= 0 and numerator % 2 == 0
    return numerator // 2


def main():
    m = matrix(2, 2)
    assert det3(m) == 8
    assert principal_minors(m) == (-3, -3, -24)
    count = 0
    for r, s in product(range(2, 51), repeat=2):
        m = matrix(r, s)
        assert all(x > 0 for row in m for x in row)
        assert all(x < 0 for x in principal_minors(m))
        assert det3(m) == r*r*s*s - r*r - s*s > 0
        assert m[1][2] > m[0][1] * m[0][2]
        count += 1
    print("M(2,2): determinant 8; principal minors -3,-3,-24.")
    print(f"Matrix arithmetic: {count} exact parameter pairs passed.")

    delta = hull(((0, 0), (1, 0), (0, 1)))
    pts = tuple((i, j) for i in range(3) for j in range(3 - i))
    polys = set()
    for size in range(1, len(pts) + 1):
        for subset in combinations(pts, size):
            p = hull(subset)
            if vol2(p) != 1:
                continue
            if min(a[0] for a in p) or min(a[1] for a in p):
                continue
            if mixed(delta, p) == 2:
                assert max(a[0] + a[1] for a in p) == 2
                polys.add(p)
    assert polys
    mixed_values = [mixed(p, q) for p, q in product(sorted(polys), repeat=2)]
    assert max(mixed_values) <= 4
    assert 5 not in mixed_values
    print(f"Unit-area candidates in 2*Delta with V(Delta,P)=2: {len(polys)}.")
    print(f"Ordered candidate pairs: {len(mixed_values)}; max V(P,Q)={max(mixed_values)}; 5 absent.")
    print("PASS (finite regressions only).")


if __name__ == "__main__":
    main()
