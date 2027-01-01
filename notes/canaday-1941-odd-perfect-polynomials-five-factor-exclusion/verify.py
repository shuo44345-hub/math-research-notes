#!/usr/bin/env python3
"""Exact finite incidence certificate for the five-factor Canaday case.

This enumerates bounded multiplicity matrices, not polynomials or absolute
degrees. All arithmetic is integer. The accompanying proof reduces every
hypothetical five-factor counterexample to one of these matrices and gives
the algebraic contradictions for the fourteen surviving labeled matrices.
Run: python3 verify_canaday_five_factors.py
"""
from collections import Counter
from itertools import combinations, product
from math import gcd

N = 5


def det3(a, b, c):
    return (
        a[0] * (b[1] * c[2] - b[2] * c[1])
        - a[1] * (b[0] * c[2] - b[2] * c[0])
        + a[2] * (b[0] * c[1] - b[1] * c[0])
    )


def equations(rows, h):
    # Normalize degrees to (1, 1, x, y, z).
    # Each row: LHS coefficients (x,y,z), then RHS.
    return tuple(
        tuple(row[j] - (h[i] if i == j else 0)
              for j in range(2, N))
        + ((h[i] if i < 2 else 0) - row[0] - row[1],)
        for i, row in enumerate(rows)
    )


def solve_three(eq, indices):
    r = tuple(eq[i] for i in indices)
    lhs = tuple(a[:3] for a in r)
    den = det3(*lhs)
    if den == 0:
        return None
    nums = tuple(
        det3(*(tuple(r[i][3] if j == k else r[i][j]
                     for j in range(3)) for i in range(3)))
        for k in range(3)
    )
    d = (den, den) + nums
    if den < 0:
        d = tuple(-v for v in d)
    common = gcd(*d)
    return tuple(v // common for v in d)


def admissible_ratios(d):
    a, b, x, y, z = d
    return (a == b and a > 0 and a < x < 2*a
            and x <= y <= z and y < 2*a + x
            and z < 2*a + x + y)


def degree_balanced(mat, h, d):
    return all(sum(mat[i][j] * d[j] for j in range(N))
               == h[i] * d[i] for i in range(N))


def small_rows(i):
    return tuple(r for r in product((0, 1), repeat=N)
                 if r[i] == 0 and r[3] + r[4] > 0)


def connected(mat):
    # Directed reachability in both orientations.
    for rev in (False, True):
        seen = {0}
        todo = [0]
        while todo:
            i = todo.pop()
            for j in range(N):
                if j not in seen and (mat[j][i] if rev else mat[i][j]):
                    seen.add(j)
                    todo.append(j)
        if len(seen) != N:
            return False
    return True


def necessary_filters(mat, h, d):
    # Return the index of the first failed filter, or 5 if all pass.
    # Old GR Lemma 2.2: a repeated factor requires a strict degree ratio.
    if any(mat[i][j] > 1 and d[i] <= 2*d[j]
           for i in range(N) for j in range(N)):
        return 0
    # Formal derivative inequality, not an estimate involving absolute d.
    if any(sum((mat[i][j] % 2)*d[j] for j in range(N))
           <= (h[i]-1)*d[i] for i in range(N)):
        return 1
    # Old GR Lemma 2.4, applied ONLY when the row sum is exactly one.
    if any(sum(mat[i]) == 1 and mat[i][j] and mat[j][i]
           for i in range(N) for j in range(N)):
        return 2
    # Old GR Lemma 2.5: distinct odd irreducibles cannot have equal sigma.
    if any(mat[i] == mat[j] for i, j in combinations(range(N), 2)):
        return 3
    # Old GR Lemma 2.7: no mutual sigma(square) incidence at equal degree.
    if any(h[i] == h[j] == 2 and d[i] == d[j]
           and mat[i][j] and mat[j][i]
           for i, j in combinations(range(N), 2)):
        return 4
    return 5


def enumerate_certificates():
    # Coordinates: P,Q,R,S,T with degrees d,d,e,f,g.
    # h_1,h_2 <= 14 use a loose row-degree bound; h_3 <= 12.
    # This enumeration deliberately does NOT assume the two min exponents
    # exceed 2, or that the largest degree exceeds twice the smallest.
    stages = [0] * 9
    result = set()
    lows = [small_rows(i) for i in range(3)]
    for p, q, r in product(*lows):
        if p[2:] == q[2:]:
            continue
        low = (p, q, r)
        incoming = tuple(sum(row[j] for row in low) for j in range(N))
        for hsmall in product(range(2, 15, 2), range(2, 15, 2),
                              range(2, 13, 2)):
            stages[0] += 1
            eq0 = equations(low, hsmall)
            d0 = solve_three(eq0, (0, 1, 2))
            if d0 is not None and not admissible_ratios(d0):
                continue
            remaining = tuple(hsmall[j] - incoming[j] for j in range(3))
            # Both large cross-entries are fixed by their column sums.
            for h5 in (2, 4):
                st = h5 - incoming[4]
                if not 0 <= st <= 1:
                    continue
                for h4 in (2, 4, 6):
                    ts = h4 - incoming[3]
                    if not 0 <= ts <= 3:
                        continue
                    h = hsmall + (h4, h5)
                    for s0 in product(range(4), repeat=3):
                        t0 = tuple(remaining[j] - s0[j] for j in range(3))
                        if not all(0 <= a <= 7 for a in t0):
                            continue
                        mat = low + (s0 + (0, st), t0 + (ts, 0))
                        stages[1] += 1
                        if d0 is None:
                            eq = equations(mat, h)
                            d = solve_three(eq, (0, 1, 3))
                            if d is None:
                                d = solve_three(eq, (0, 1, 4))
                        else:
                            d = d0
                        if d is None or not admissible_ratios(d):
                            continue
                        stages[2] += 1
                        if not degree_balanced(mat, h, d):
                            continue
                        stages[3] += 1
                        passed = necessary_filters(mat, h, d)
                        for j in range(passed):
                            stages[4+j] += 1
                        if passed != 5:
                            continue
                        assert connected(mat)
                        assert tuple(sum(row[j] for row in mat)
                                     for j in range(N)) == h
                        entry = (d, h, mat)
                        assert entry not in result
                        result.add(entry)
    return tuple(stages), result


def permute(d, h, mat, perm):
    return (tuple(d[i] for i in perm), tuple(h[i] for i in perm),
            tuple(tuple(mat[i][j] for j in perm) for i in perm))


def expected_certificates():
    # The exact printed families, independently expanded under the indicated
    # relabelings. Even equal-degree primes remain individually distinct.
    h = (4, 4, 4, 2, 2)
    identity = (0, 1, 2, 3, 4)
    swap_pq = (1, 0, 2, 3, 4)
    swap_st = (0, 1, 2, 4, 3)
    expected = set()
    for a in (1, 3):
        mat = ((0,0,1,0,1), (0,0,1,1,0), (0,0,0,1,1),
               (a,4-a,1,0,0), (4-a,a,1,0,0))
        for perm in (identity, swap_st):
            expected.add(permute((3,3,4,8,8), h, mat, perm))
    mat = ((0,1,1,1,0), (0,0,1,0,1), (0,1,0,1,1),
           (1,1,1,0,0), (3,1,1,0,0))
    for perm in (identity, swap_pq):
        expected.add(permute((3,3,4,5,8), h, mat, perm))
    for a in range(4):
        mat = ((0,0,1,0,1), (0,0,1,1,0), (1,1,0,1,1),
               (a,3-a,1,0,0), (3-a,a,1,0,0))
        for perm in (identity, swap_st):
            expected.add(permute((3,3,5,7,7), h, mat, perm))
    return expected


def main():
    stages, actual = enumerate_certificates()
    expected = expected_certificates()
    assert len(expected) == 14
    assert actual == expected
    assert stages == (423360, 562252, 181228, 3494, 1120, 18, 18, 14, 14)
    labels = ("small row/exponent triples",
              "completions with prescribed column sums",
              "completions with an admissible ratio solution",
              "all five degree equations satisfied",
              "strict repeated-factor test",
              "derivative parity test",
              "singleton no-return test",
              "unequal divisor-sum rows test",
              "equal-degree square reciprocal test")
    for label, value in zip(labels, stages):
        print(f"{label}: {value}")
    print("Exact survivor families (primitive degree ratio, count):")
    for d, count in sorted(Counter(d for d, _, _ in actual).items()):
        print(f"  {d}: {count}")
    print("All survivor exponent tuples equal (4, 4, 4, 2, 2).")
    print("Full labeled matrices (degree ratio; exponents; rows):")
    for d, h, mat in sorted(actual):
        print(f"  {d}; {h}; " + "/".join("".join(map(str,row)) for row in mat))
    print("Exact set equality with the fourteen printed matrices: PASS")
    print("No absolute polynomial-degree cutoff or floating-point arithmetic.")


if __name__ == "__main__":
    main()
