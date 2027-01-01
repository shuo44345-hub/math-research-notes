#!/usr/bin/env python3
"""Exact finite regression checks for the Schnell codimension-one note.

Only the discrete lattice identities and signed-count illustration are tested.
This is not a proof of the Cheeger theorem or the convex-body inequality.
"""
from fractions import Fraction as Q
from itertools import product
from math import prod
from random import Random


def tr(A):
    return list(map(list, zip(*A)))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def mul(A, B):
    return [[dot(row, col) for col in tr(B)] for row in A]


def mv(A, x):
    return [dot(row, x) for row in A]


def eye(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def det(A):
    A = [list(map(Q, row)) for row in A]
    v = Q(1)
    for i in range(len(A)):
        j = next((j for j in range(i, len(A)) if A[j][i]), None)
        if j is None:
            return Q(0)
        if j != i:
            A[i], A[j] = A[j], A[i]
            v = -v
        p = A[i][i]
        v *= p
        A[i] = [x/p for x in A[i]]
        for j in range(i+1, len(A)):
            t = A[j][i]
            A[j] = [y-t*x for x, y in zip(A[i], A[j])]
    return v


def inv(A):
    n = len(A)
    M = [list(map(Q, row))+erow for row, erow in zip(A, eye(n))]
    for i in range(n):
        j = next(j for j in range(i, n) if M[j][i])
        M[i], M[j] = M[j], M[i]
        p = M[i][i]
        M[i] = [v/p for v in M[i]]
        for j in range(n):
            if j == i:
                continue
            t = M[j][i]
            M[j] = [y-t*x for x, y in zip(M[i], M[j])]
    return [row[n:] for row in M]


def check_basis(B):
    """Test a double cover for every coordinate in a rational lattice basis."""
    n = len(B)
    D = abs(det(B))
    assert D > 0
    U = tr(inv(B))
    assert mul(tr(B), U) == eye(n)
    assert mul(tr(U), B) == eye(n)
    count = 0
    for k in range(n):
        q = tr(U)[k]
        assert mv(tr(B), q) == eye(n)[k]
        rows = [[row[j] for j in range(n) if j != k] for row in B]
        # Squared form of det(Lambda_H) = det(Lambda) * ||q||.
        assert det(mul(tr(rows), rows)) == D*D*dot(q, q)
        G = [[v*(2 if j == k else 1) for j, v in enumerate(row)] for row in B]
        W = tr(inv(G))
        assert abs(det(G)) == 2*D
        assert W == [[v/(2 if j == k else 1) for j, v in enumerate(row)] for row in U]
        assert all(2*w == (1 if j == k else 2)*u
                   for row_w, row_u in zip(W, U)
                   for j, (w, u) in enumerate(zip(row_w, row_u)))
        # Integral coordinate checks within a bounded sample.
        for z in product(range(-1, 2), repeat=n):
            v = mv(B, z)
            assert dot(q, v) == z[k]
            a = mv(inv(G), v)
            assert all(t.denominator == 1 for t in a) == (z[k] % 2 == 0)
            y = mv(W, z)
            dual_coordinates = mv(tr(B), [2*x for x in y])
            assert all(t.denominator == 1 for t in dual_coordinates)
            assert dual_coordinates == [z[j]*(1 if j == k else 2)
                                        for j in range(n)]
            count += 1
    return count


def inside_translates(y, lengths):
    """In basis coordinates, actual open-box translations meeting y.

    The sample points are away from faces. Use finite ranges guaranteed to
    include every relevant integer translation, not an arbitrary cutoff.
    """
    lists = []
    for t, l in zip(y, lengths):
        hi = t.numerator // t.denominator
        lo = hi-l-1
        lists.append([z for z in range(lo, hi+1) if 0 < t-z < l])
    return list(product(*lists))


def counts(y, lengths):
    shifts = inside_translates(y, lengths)
    p = sum(z[-1] % 2 == 0 for z in shifts)
    m = sum(z[-1] % 2 == 1 for z in shifts)
    return p, m


def signed_illustration():
    checks = 0
    for n in (2, 3, 4):
        for ell in product((1, 2, 3), repeat=n-1):
            lengths = ell+(1,)
            M = prod(ell)
            # Test the complete sample grid in the chosen fundamental
            # coordinate region, with rational interior points in each cell.
            for y in product((Q(1, 4), Q(3, 4)), repeat=n-1):
                for t in (Q(1, 4), Q(3, 4), Q(5, 4), Q(7, 4)):
                    x = y+(t,)
                    p, m = counts(x, lengths)
                    assert (p, m) == ((M, 0) if t < 1 else (0, M))
                    assert abs(p-m) == p+m == M
                    p2, m2 = counts(y+(t+1,), lengths)
                    assert (p2, m2) == (m, p)
                    assert counts(y+(t+2,), lengths) == (p, m)
                    checks += 1
    return checks


def main():
    rng = Random(20270102)
    basis_count, coordinate_count = 0, 0
    for n in (2, 3, 4):
        for _ in range(20):
            while True:
                B = [[Q(rng.randint(-3, 3), rng.randint(1, 3))
                      for _ in range(n)] for _ in range(n)]
                if det(B) != 0:
                    break
            basis_count += 1
            coordinate_count += check_basis(B)
    print(f"rational bases={basis_count}; parity/dual coordinate tests={coordinate_count}")
    print(f"signed parallelotope sample tests={signed_illustration()}")
    # An explicit skew example.  Squared face normal lengths are rational;
    # the strict comparison is termwise, only one of n terms is used in
    # the slab variation, and the other n-1 area terms are positive.
    B = [[Q(2), Q(1), Q(0)], [Q(0), Q(2), Q(0)], [Q(0), Q(0), Q(3)]]
    U = tr(inv(B))
    norm2 = [dot(q, q) for q in tr(U)]
    D = abs(det(B))
    lengths = (2, 3, 1)
    assert D == 12 and norm2 == [Q(5, 16), Q(1, 4), Q(1, 9)]
    assert prod(lengths)*D == 72 and all(v > 0 for v in norm2)
    print(f"skew example volume={prod(lengths)*D}; dual normal squared lengths={norm2}")
    print("PASS: exact finite lattice/parity and illustration checks only")


if __name__ == "__main__":
    main()
