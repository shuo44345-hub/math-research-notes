#!/usr/bin/env python3
"""Exact finite illustrations of generic sections of pointed polyhedral cones."""
from fractions import Fraction as Q
from itertools import combinations, product

POLYGONS = (
    ((0, 0), (2, 0), (0, 3)),
    ((0, 0), (1, 0), (1, 1), (0, 1)),
    ((0, 0), (3, 0), (4, 2), (2, 4), (0, 2)),
    ((0, 0), (2, 0), (4, 1), (4, 3), (2, 4), (0, 3)),
)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross2(a, b, c):
    return ((b[0] - a[0]) * (c[1] - a[1])
            - (b[1] - a[1]) * (c[0] - a[0]))


def rays(poly):
    # Strictly left of each oriented polygon edge: all vertices exposed,
    # noncollinear, with no collinear edge insertions. These lifted points
    # are precisely the extreme rays of the cone they generate.
    m = len(poly)
    for i, a in enumerate(poly):
        j = (i + 1) % m
        for h, c in enumerate(poly):
            if h not in (i, j):
                assert cross2(a, poly[j], c) > 0
    return tuple((*p, 1) for p in poly)


def section(r, n):
    denominators = tuple(dot(n, v) for v in r)
    if min(denominators) <= 0:
        return None
    vertices = tuple(tuple(Q(x, d) for x in v)
                     for v, d in zip(r, denominators))
    assert all(dot(n, v) == 1 for v in vertices)
    return vertices


def distances(vertices):
    return tuple(sorted(sum((x - y)**2 for x, y in zip(p, q))
                        for p, q in combinations(vertices, 2)))


def main():
    for poly in POLYGONS:
        r = rays(poly)
        for n in product(range(-3, 4), range(-3, 4), range(1, 9)):
            v = section(r, n)
            if v is None:
                continue
            d = distances(v)
            if len(d) == len(set(d)):
                break
        else:
            raise AssertionError("no generic normal found in finite box")
        assert len(d) == len(r) * (len(r) - 1) // 2
        assert min(d) > 0
        t = Q(1, 8)
        w = tuple(tuple(t * x for x in p) for p in v)
        # Exact computation for K = C intersect closed unit ball:
        # every section vertex at height t is in the ball. Convexity
        # then puts the full cone section in K.
        assert all(dot(p, p) <= 1 and dot(n, p) == t for p in w)
        assert distances(w) == tuple(t * t * a for a in d)
        print(f"{len(r)} rays, normal {n}, {len(d)} distinct squares: "
              + ", ".join(map(str, d)))
    special = section(rays(POLYGONS[1]), (0, 0, 1))
    assert distances(special) == (1, 1, 1, 1, 2, 2)
    assert set(special) == {(y, x, z) for x, y, z in special}
    print("Special vertical square slice: reflection and repeated distances verified.")
    print("PASS: exact finite examples only; not a proof of genericity or convergence.")


if __name__ == "__main__":
    main()
