#!/usr/bin/env python3
"""Finite exact regression of the simple-face count; not a general proof."""

from fractions import Fraction
from itertools import combinations, product
from math import comb
from dataclasses import dataclass


def C(n, k):
    return comb(n, k) if 0 <= k <= n else 0


@dataclass
class Poly:
    vertices: tuple
    faces: tuple  # faces[j]: distinct nonempty j-faces as sets of indices

    @property
    def d(self):
        return len(self.faces) - 1


def make(vertices, records):
    vertices = tuple(vertices)
    d = len(vertices[0])
    faces = [set() for _ in range(d + 1)]
    for j, F in records:
        faces[j].add(frozenset(F))
    assert faces[0] == {frozenset([v]) for v in range(len(vertices))}
    assert faces[d] == {frozenset(range(len(vertices)))}
    return Poly(vertices, tuple(frozenset(row) for row in faces))


def simplex(d):
    pts = [(0,) * d] + [tuple(int(i == j) for i in range(d))
                        for j in range(d)]
    return make(pts, ((k - 1, F) for k in range(1, d + 2)
                      for F in combinations(range(d + 1), k)))


def cube(d):
    pts = list(product((0, 1), repeat=d))
    return make(pts, ((state.count(-1),
                       [i for i, x in enumerate(pts)
                        if all(a == -1 or a == b for a, b in zip(state, x))])
                      for state in product((-1, 0, 1), repeat=d)))


def cross(d):
    pts = [tuple(sign * (i == j) for i in range(d))
           for j in range(d) for sign in (-1, 1)]
    records = []
    for state in product((-1, 0, 1), repeat=d):
        F = [2*j + int(sign == 1) for j, sign in enumerate(state) if sign]
        if F:
            records.append((len(F) - 1, F))
    records.append((d, range(2*d)))
    return make(pts, records)


def pentagon():
    pts = [(0, 0), (2, 0), (3, 1), (1, 3), (-1, 1)]
    return make(pts, [(0, [i]) for i in range(5)]
                + [(1, [i, (i+1) % 5]) for i in range(5)]
                + [(2, range(5))])


def pyramid(P):
    n = len(P.vertices)
    pts = [x + (0,) for x in P.vertices] + [(0,) * P.d + (1,)]
    records = [(0, [n])]
    for j, row in enumerate(P.faces):
        for F in row:
            records.append((j, F))
            records.append((j+1, set(F) | {n}))
    return make(pts, records)


def prod(P, Q):
    n = len(Q.vertices)
    pts = [x+y for x in P.vertices for y in Q.vertices]
    return make(pts, ((i+j, [u*n+v for u in F for v in G])
                      for i, row in enumerate(P.faces) for F in row
                      for j, col in enumerate(Q.faces) for G in col))


def rank(vectors):
    a = [list(map(Fraction, row)) for row in vectors]
    if not a:
        return 0
    r = 0
    for j in range(len(a[0])):
        p = next((i for i in range(r, len(a)) if a[i][j]), None)
        if p is None:
            continue
        a[r], a[p] = a[p], a[r]
        pivot = a[r][j]
        a[r] = [x/pivot for x in a[r]]
        for i in range(r+1, len(a)):
            c = a[i][j]
            if c:
                a[i] = [x-c*y for x, y in zip(a[i], a[r])]
        r += 1
        if r == len(a):
            break
    return r


def B(s, K):
    return C(s//2, K) + C((s+1)//2, K)


def D(s, d, K):
    return C(s, K) - C(d, K)


def check(name, P):
    d, n = P.d, len(P.vertices)
    nbr = [set() for _ in range(n)]
    for F in P.faces[1]:
        u, v = sorted(F)
        nbr[u].add(v)
        nbr[v].add(u)
    deg = list(map(len, nbr))
    assert min(deg) >= d
    # Coordinate differences have magnitude < 10; base 100 separates
    # these finite integer vertices and yields an actual linear objective.
    value = [sum(x * 100**i for i, x in enumerate(v)) for v in P.vertices]
    assert len(set(value)) == n
    out = [{u for u in nbr[v] if value[u] > value[v]} for v in range(n)]
    rays = [{u: tuple(a-b for a, b in zip(P.vertices[u], P.vertices[v]))
             for u in nbr[v]} for v in range(n)]
    counts = []
    for K in range(1, d+1):
        faces = P.faces[K]
        simple = sum(all(len(nbr[v] & F) == K for v in F) for F in faces)
        f = len(faces)
        sum_A = sum_e = sum_h = sum_bal = sum_D = 0
        count_monotone_simple_at_v = 0
        for v in range(n):
            local = [F for F in faces if v in F]
            a = len(local)
            h = sum(len(nbr[v] & F) != K for F in local)
            e = C(deg[v], K) - a
            delta = D(deg[v], d, K)
            assert 0 <= h <= e <= delta
            # A basis in the sliced vertex figure corresponds to K
            # linearly independent edge rays in the original tangent cone.
            used = set()
            simplex_tuples = set()
            for F in local:
                J = nbr[v] & F
                assert len(J) >= K
                bases = {I for I in combinations(sorted(J), K)
                         if rank([rays[v][u] for u in I]) == K}
                assert bases and not (bases & used)
                used.update(bases)
                if len(J) == K:
                    assert len(bases) == 1
                    simplex_tuples.update(bases)
                    if J <= out[v]:
                        assert value[v] == min(value[u] for u in F)
                        count_monotone_simple_at_v += 1
                    if not (J & out[v]):
                        assert value[v] == max(value[u] for u in F)
                        count_monotone_simple_at_v += 1
                else:
                    assert len(bases) >= 2
            assert len(simplex_tuples) == a-h
            assert C(deg[v], K) - len(simplex_tuples) == e+h
            A = C(len(out[v]), K) + C(deg[v]-len(out[v]), K)
            assert A >= B(deg[v], K)
            good = sum(set(I) <= out[v] or not (set(I) & out[v])
                       for I in simplex_tuples)
            assert good >= A-e-h
            sum_A += A
            sum_e += e
            sum_h += h
            sum_bal += B(deg[v], K)
            sum_D += delta
        assert 2*f >= count_monotone_simple_at_v >= sum_A-sum_e-sum_h
        assert f-simple <= sum_h
        assert 2*simple >= sum_A-sum_e-3*sum_h
        assert 2*simple >= sum_bal-4*sum_D
        if B(d, K) > 4*D(max(deg), d, K):
            assert simple > 0
        counts.append((f, simple))
    print(f"{name}: d={d}, vertices={n}, degree={min(deg)}..{max(deg)}, "
          f"(all,simple) K=1..d: {counts}")
    return d


def arithmetic():
    n = 0
    for s in range(1, 51):
        for K in range(1, s+1):
            assert min(C(m, K)+C(s-m, K) for m in range(s+1)) == B(s, K)
            n += 1
    # Merely check finite instances where the sufficient test is positive.
    good = sum(B(d, K) > 4*D(d+b, d, K)
               for d in range(2, 51)
               for K in range(1, min(d, 8)+1)
               for b in range(0, 6))
    print(f"finite arithmetic: {n} balancing cases; {good} positive max-excess tests")


def main():
    examples = [
        ("simplex-4", simplex(4)),
        ("cube-5", cube(5)),
        ("cross-4", cross(4)),
        ("pentagon", pentagon()),
        ("square-pyramid", pyramid(cube(2))),
        ("octahedron x cube-3", prod(cross(3), cube(3))),
        ("square-pyramid x pentagon", prod(pyramid(cube(2)), pentagon())),
    ]
    total = sum(check(name, P) for name, P in examples)
    arithmetic()
    print(f"PASS: {len(examples)} explicit face lattices, {total} face dimensions")


if __name__ == "__main__":
    main()
