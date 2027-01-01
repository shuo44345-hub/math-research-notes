#!/usr/bin/env python3
"""Exact finite illustrations for the two all-dimensional proofs."""
from fractions import Fraction
from itertools import combinations, product


def require(flag, why):
    if not flag:
        raise AssertionError(why)


def unit(d, i):
    return tuple(int(j == i) for j in range(d))


def neg(v):
    return tuple(-a for a in v)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def det_and_solution(rows):
    """Determinant, and (if invertible) solution of rows*m = all ones."""
    n = len(rows)
    mat = [[Fraction(x) for x in row] + [Fraction(1)] for row in rows]
    det = Fraction(1)
    for j in range(n):
        k = next((k for k in range(j, n) if mat[k][j]), None)
        if k is None:
            return 0, None
        if k != j:
            mat[j], mat[k] = mat[k], mat[j]
            det = -det
        p = mat[j][j]
        det *= p
        mat[j] = [v / p for v in mat[j]]
        for k in range(n):
            if k != j:
                q = mat[k][j]
                mat[k] = [a - q * b for a, b in zip(mat[k], mat[j])]
    return det, tuple(row[-1] for row in mat)


def facets_and_bad_minors(vertices, positive_weights):
    """Enumerate every maximal minor and every supporting facet at height 1.

    A strictly positive dependence and a full-rank minor certify 0 interior.
    Then every facet is found because its affine hyperplane misses 0 and
    therefore it contains n linearly independent points.
    """
    n = len(vertices[0])
    require(len(set(vertices)) == len(vertices), "distinct vertices")
    require(len(positive_weights) == len(vertices), "weight count")
    require(all(w > 0 for w in positive_weights), "positive dependence")
    require(all(sum(w * v[i] for w, v in zip(positive_weights, vertices)) == 0
                for i in range(n)), "dependence has sum zero")
    facets, bad = set(), set()
    full_rank = False
    count = 0
    for inds in combinations(range(len(vertices)), n):
        d, m = det_and_solution([vertices[i] for i in inds])
        count += 1
        if not d:
            continue
        full_rank = True
        if abs(d) > 1:
            bad.add(inds)
        heights = [dot(m, v) for v in vertices]
        if max(heights) <= 1:
            support = tuple(i for i, h in enumerate(heights) if h == 1)
            require(support == inds, "facet simplex")
            require(abs(d) == 1, "facet determinant")
            facets.add(support)
    require(full_rank, "full rank")
    require(set(i for face in facets for i in face) == set(range(len(vertices))),
            "every generating point is a vertex")
    return facets, bad, count


def adjacent(facets, i, j):
    return any(i in face and j in face for face in facets)


def ewald_points(vertices):
    # Every instance used here contains the standard positive basis, so
    # every point of the Ewald set has all coordinates in {-1,0,1}.
    n = len(vertices[0])
    require(all(unit(n, i) in vertices for i in range(n)), "bounding axes")
    return {m for m in product((-1, 0, 1), repeat=n)
            if all(abs(dot(v, m)) <= 1 for v in vertices)}


def check_example():
    n = 6
    vertices = ([unit(n, i) for i in range(n)]
                + [neg(unit(n, 5)), (-1, 0, -1, 0, 1, 1),
                   (0, -1, 0, -1, 1, 1), (0, 0, 0, 0, -1, 1),
                   (0, 0, 0, 0, 1, -1)])
    facets, bad, count = facets_and_bad_minors(
        vertices, [1] * 6 + [6, 1, 1, 4, 1])
    require(len(facets) == 45, "number of example facets")
    expect = {tuple(sorted(T + (i,)))
              for T in combinations((0, 1, 2, 3, 7, 8), 5)
              for i in (9, 10)}
    require(bad == expect and len(bad) == 12, "all exceptional minors")
    for inds in bad:
        d, _ = det_and_solution([vertices[i] for i in inds])
        require(abs(d) == 2, "exceptional magnitude")
    require(not adjacent(facets, 9, 10), "independent pair")
    require(not adjacent(facets, 9, 4), "nonneighbor of x")
    require(not adjacent(facets, 10, 5), "nonneighbor of -x")
    basis = [unit(n, i) for i in range(4)] + [(1, 1, 0, 0, 1, 1)]
    e = ewald_points(vertices)
    require(all(v in e and dot(v, vertices[9]) == 0 for v in basis),
            "kernel witnesses")
    # Project the kernel to its free coordinates (m1,...,m4,m5); m6=m5.
    kd, _ = det_and_solution([v[:5] for v in basis])
    require(abs(kd) == 1, "kernel lattice basis")
    basis.append(neg(unit(n, 4)))
    ambient, _ = det_and_solution(basis)
    require(abs(ambient) == 1 and all(v in e for v in basis), "ambient basis")
    print(f"Tu Example 7.2: {count} maximal minors, {len(facets)} facets, "
          f"{len(bad)} bad minors; two nonneighbors and both bases PASS.")


def check_suspensions():
    cases = 0
    total_minors = 0
    total_points = 0
    # The family of Tu Example 7.1 with a=2, in base dimensions 3--6.
    for d in range(3, 7):
        R = ([unit(d, i) for i in range(d - 1)]
             + [tuple([-1] * (d - 1) + [2]), unit(d, d - 1),
                neg(unit(d, d - 1))])
        weights = [1] * (len(R) - 1) + [3]
        base_facets, bad_R, count = facets_and_bad_minors(R, weights)
        require(bool(bad_R), "base is nonunimodular")
        total_minors += count
        E = ewald_points(R)
        for a in (tuple(0 for _ in range(d)), unit(d, 0)):
            n = d + 1
            S = [r + (0,) for r in R]
            x, u = unit(n, d), a + (-1,)
            V = S + [x, u]
            w = [2 * h for h in weights]
            if any(a):
                w[0] -= 1
            fs, bad, count = facets_and_bad_minors(V, w + [1, 1])
            total_minors += count
            i, j = len(S), len(S) + 1
            expect_facets = {tuple(sorted(F + (k,))) for F in base_facets
                             for k in (i, j)}
            require(fs == expect_facets, "facet suspension description")
            expected_bad = {tuple(sorted(F + (k,))) for F in bad_R
                            for k in (i, j)}
            # Minors containing both apices need not vanish in the twisted
            # case. Replacing one apex by their sum (a,0) reduces such a
            # determinant to the corresponding base determinant.
            both_bad = set()
            for F in combinations(range(len(S)), d - 1):
                value, _ = det_and_solution([R[h] for h in F] + [a])
                if abs(value) > 1:
                    both_bad.add(tuple(sorted(F + (i, j))))
            require(bad == expected_bad | both_bad, "all suspension bad minors")
            require(expected_bad and all(any(k in F for F in expected_bad)
                                         for k in (i, j)),
                    "minimal transversal description")
            require(not adjacent(fs, i, j), "removed pair independent")
            require(all(adjacent(fs, h, k) for h in range(len(S)) for k in (i, j)),
                    "apex universal to good vertices")
            # Every bounded good functional has first d coordinates in the
            # cube, by the bounding axes of R. Each kernel fixes its last
            # coordinate to 0 or to the exact pairing with a, respectively.
            for k in (i, j):
                actual = set()
                for m in product((-1, 0, 1), repeat=d):
                    for t in range(-1, 2):
                        # In these samples a is 0 or a standard unit vector,
                        # so a kernel vector necessarily has t in this range.
                        p = m + (t,)
                        if dot(p, V[k]) == 0 and all(abs(dot(p, s)) <= 1 for s in S):
                            actual.add(p)
                predicted = {m + ((0 if k == i else dot(a, m)),) for m in E}
                require(actual == predicted, "prescribed kernel identification")
                total_points += len(actual)
            cases += 1
    print(f"Suspensions: {cases} examples, {total_minors} base/lift maximal minors, "
          f"{total_points} matched kernel points; both types PASS.")


if __name__ == "__main__":
    check_example()
    check_suspensions()
    print("Exact finite illustrations PASS (not a substitute for the proofs).")
