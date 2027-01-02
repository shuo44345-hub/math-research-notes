#!/usr/bin/env python3
"""Finite exact checks of the two sufficient sectors; no dependencies."""
from itertools import combinations_with_replacement


def rank(columns, p):
    pivots = {}
    for col in columns:
        col = {idx: val % p for idx, val in col.items() if val % p}
        while col:
            i = min(col)
            if i not in pivots:
                inv = pow(col[i], -1, p)
                pivots[i] = {j: v * inv % p for j, v in col.items()}
                break
            v = col[i]
            for j, a in pivots[i].items():
                b = (col.get(j, 0) - v * a) % p
                if b:
                    col[j] = b
                else:
                    col.pop(j, None)
    return len(pivots)


def multiply_columns(gens, i, j):
    # A form is (bidegree_x, bidegree_y, {(x1 exponent,y1 exponent): coeff}).
    for d, e, f in gens:
        for a in range(i - d + 1):
            for b in range(j - e + 1):
                yield {(a + u) * (j + 1) + b + v: c
                       for (u, v), c in f.items()}


def quotient(gens, i, j, p):
    return (i + 1) * (j + 1) - rank(multiply_columns(gens, i, j), p)


def raw_and_truncated(degrees, I, J):
    raw = [[(i + 1) * (j + 1) for j in range(J + 1)]
           for i in range(I + 1)]
    for d, e in degrees:
        # Descending coordinates retain the previous factor's coefficients.
        for i in range(I, d - 1, -1):
            for j in range(J, e - 1, -1):
                raw[i][j] -= raw[i - d][j - e]
    good = [[False] * (J + 1) for _ in range(I + 1)]
    for i in range(I + 1):
        for j in range(J + 1):
            good[i][j] = (raw[i][j] > 0
                          and (i == 0 or good[i - 1][j])
                          and (j == 0 or good[i][j - 1]))
    return [[raw[i][j] if good[i][j] else 0 for j in range(J + 1)]
            for i in range(I + 1)]


def diag_formula(degrees, i, j):
    n = i + j
    return max(0, n + 1 - sum(n - d - e + 1 for d, e in degrees
                              if d <= i and e <= j))


def diag_witness(degrees, i, j):
    n = i + j
    gens = [(1, 1, {(0, 1): 1, (1, 0): -1})]
    covered = 0
    for d, e in degrees:
        if d <= i and e <= j:
            length = n - d - e + 1
            start = min(covered, n + 1 - length)
            covered = min(n + 1, covered + length)
            a = min(d, start)
            b = start - a
            assert 0 <= b <= e
        else:
            a = b = 0
        gens.append((d, e, {(a, b): 1}))
    return gens


def pencil(e, r):
    q = e + 1
    if r <= q:
        return [(1, e, {(0, a): 1}) for a in range(r)]
    d = r - q
    n, rem = divmod(q, d)
    gens, row = [], 0
    for t in range(d):
        size = n + (t < rem)
        for c in range(size + 1):
            f = {}
            if c < size:
                f[0, row + c] = 1
            if c:
                f[1, row + c - 1] = 1
            gens.append((1, e, f))
        row += size
    assert row == q and len(gens) == r
    return gens


def basis_forms(e):
    if e % 2 == 0:
        return [(1, e, {(v, a): 1}) for v in (0, 1)
                for a in range(0, e + 1, 2)]
    return ([(1, e, {(0, a): 1}) for a in range(0, e, 2)]
            + [(1, e, {(1, a): 1}) for a in range(1, e + 1, 2)]
            + [(1, e, {(0, e): 1, (1, 0): 1})])


def zero_witness(e, r, s, p):
    base = basis_forms(e)
    assert len(base) == e + 2
    gens = base[:r] + [(1, e, {})] * max(0, r - len(base))
    cols = list(multiply_columns(gens, 1, e + 1))
    old_rank = rank(cols, p)
    assert old_rank == 2 * min(r, e + 2)
    used = 0
    for a in range(2):
        for b in range(e + 2):
            col = {a * (e + 2) + b: 1}
            if rank(cols + [col], p) > old_rank:
                cols.append(col)
                old_rank += 1
                gens.append((1, e + 1, {(a, b): 1}))
                used += 1
    assert used <= s and old_rank == 2 * (e + 2)
    gens += [(1, e + 1, {})] * (s - used)
    return gens


def threshold_formula(e, r, i, j):
    if i == 0 or j < e:
        return (i + 1) * (j + 1)
    if j == e:
        return max(0, (i + 1) * (e + 1) - r * i)
    return 0


def main():
    primes = (2, 101)
    # Include repeated and nonsymmetric degrees, and multiple bilinear forms.
    pool = ((1, 1), (1, 2), (2, 1), (2, 2), (1, 3), (3, 1), (2, 3))
    tuples = [t for size in range(3)
              for t in combinations_with_replacement(pool, size)]
    tuples += [((1, 1), (2, 3), (3, 2)),
               ((2, 1), (2, 2), (1, 4), (4, 1)),
               ((3, 3), (2, 4), (4, 2), (1, 2), (2, 1))]
    diag_cells = diag_ranks = 0
    for degrees in tuples:
        pred = raw_and_truncated(((1, 1),) + degrees, 6, 6)
        for i in range(7):
            for j in range(7):
                want = diag_formula(degrees, i, j)
                assert pred[i][j] == want
                diag_cells += 1
                gens = diag_witness(degrees, i, j)
                for p in primes:
                    assert quotient(gens, i, j, p) == want
                    diag_ranks += 1

    strip_checks = basis_checks = zero_checks = threshold_cells = cases = 0
    for e in range(1, 13):
        base = basis_forms(e)
        for p in primes:
            assert quotient(base, 1, e + 1, p) == 0
            basis_checks += 1
        for r in range(1, 2 * e + 6):
            gen = pencil(e, r)
            for i in range(1, 13):
                want = max(0, (i + 1) * (e + 1) - r * i)
                for p in primes:
                    assert quotient(gen, i, e, p) == want
                    strip_checks += 1
            # Minimal threshold, and one additional degree-(1,e+1) generator.
            minimum = max(0, 2 * (e + 2) - 2 * r)
            for s in (minimum, minimum + 1):
                degrees = ((1, e),) * r + ((1, e + 1),) * s
                # Extra allowed degrees, including more generators with x-degree >1.
                degrees += ((2, e + 1), (1, e + 2), (3, e + 3))
                pred = raw_and_truncated(degrees, 12, e + 4)
                for i in range(13):
                    for j in range(e + 5):
                        assert pred[i][j] == threshold_formula(e, r, i, j)
                        threshold_cells += 1
                cases += 1
                for p in primes:
                    gens = zero_witness(e, r, s, p)
                    assert quotient(gens, 1, e + 1, p) == 0
                    zero_checks += 1

    print("fields: F_2 and F_101 (exact ranks; finite illustrations)")
    print(f"bilinear degree lists: {len(tuples)}; rectangular cells: {diag_cells}")
    print(f"bilinear multiplication-matrix ranks: {diag_ranks}")
    print(f"strip pencil ranks: {strip_checks}; doubled-basis checks: {basis_checks}")
    print(f"threshold lists: {cases}; rectangular cells: {threshold_cells}")
    print(f"zero-component full-rank witnesses: {zero_checks}")
    print("all exact finite checks passed")


if __name__ == "__main__":
    main()
