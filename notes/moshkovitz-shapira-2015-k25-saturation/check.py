#!/usr/bin/env python3
"""Finite regression checks for the K_{2,5} saturation note, not a proof."""
from collections import Counter
from itertools import combinations, product
from math import comb


def core_profiles():
    counts = Counter()
    for bits in product((0, 1), repeat=9):
        mat = [[1] * 4] + [[1] + list(bits[3*i:3*i+3]) for i in range(3)]
        row_deg = list(map(sum, mat))
        col_deg = list(map(sum, zip(*mat)))
        e = sum(row_deg)
        full_rows, full_cols = row_deg.count(4), col_deg.count(4)
        if full_rows < 2 or e > 13:
            continue
        assert e >= 10 and full_cols in (1, 2)
        counts[e, full_cols, tuple(sorted(row_deg))] += 1
        if full_cols == 1:
            if min(row_deg) == 1:
                if e == 10:
                    assert sorted(row_deg) == [1, 1, 4, 4]
            else:
                assert full_rows == 2 and e in (12, 13)
                deficient = [set(j for j in range(1, 4) if mat[i][j])
                             for i in range(4) if row_deg[i] < 4]
                assert len(deficient) == 2 and not (deficient[0] & deficient[1])
                assert sorted(map(len, deficient)) == ([1, 1] if e == 12 else [1, 2])
        else:
            assert full_rows == 2 and e in (12, 13)
            ir = [i for i, d in enumerate(row_deg) if d < 4]
            jc = [j for j, d in enumerate(col_deg) if d < 4]
            assert sum(mat[i][j] for i in ir for j in jc) == e - 12
    assert sum(counts.values()) == 123
    print("Core profiles: 512 masks; 123 pass necessary conditions.")
    for (e, c, ds), k in sorted(counts.items()):
        print(f"  e0={e}, c={c}, row degrees={ds}: {k}")


def low_degree_budgets():
    count = 0
    for delta in (1, 2, 3):
        for h, p, q, r in product(range(7), repeat=4):
            if h < delta - 1 or h + (delta - 1)*p + q + r > 4*delta - 7:
                continue
            count += 1
            assert delta != 1
            if delta == 2:
                assert (h, p, q, r) == (1, 0, 0, 0)
                continue
            assert p <= 1 and h - 2 <= 3
            assert q + 3*p + r <= 4
            assert 5*(q + 3*p + r) <= 20
            assert 20 + 4*4*comb(3, 2) + 5 == 73
            if h >= 4:
                assert p == 0
                if h == 5:
                    assert q == r == 0
                else:
                    assert q + r <= 1
    assert 7*(253-73) > 5*253-7
    assert 7*(252-73) <= 5*252-7
    for n in range(253, 1001):
        assert 7*(n-73) > 5*n-7
        assert 3*(n-3) < 3*(n-2)
        assert 3*(n-4)+4 < 3*(n-2)
    print(f"Low-degree slack: {count} budget tuples; threshold and capacity arithmetic pass.")


def transpose(rows, n):
    return tuple(sum(((row >> j) & 1) << i for i, row in enumerate(rows))
                 for j in range(n))


def forbidden(rows, n):
    cols = transpose(rows, n)
    return any((a & b).bit_count() >= 5
               for side in (rows, cols) for a, b in combinations(side, 2))


def witness(rows, cols, i, j):
    assert not (rows[i] >> j) & 1
    return (any(k != i and (row >> j) & 1 and
                (rows[i] & row).bit_count() == 4
                for k, row in enumerate(rows))
            or any(l != j and (col >> i) & 1 and
                   (cols[j] & col).bit_count() == 4
                   for l, col in enumerate(cols)))


def exhaustive_witness_test():
    # Both orientations are tested: 3 rows x 5 columns and its transpose.
    m, n = 3, 5
    free = tested = hit = 0
    for mask in range(1 << (m*n)):
        rows = tuple((mask >> (i*n)) & ((1 << n)-1) for i in range(m))
        if forbidden(rows, n):
            continue
        free += 1
        cols = transpose(rows, n)
        for i, j in product(range(m), range(n)):
            if (rows[i] >> j) & 1:
                continue
            updated = list(rows)
            updated[i] |= 1 << j
            expected = forbidden(updated, n)
            assert witness(rows, cols, i, j) == expected
            assert witness(cols, rows, j, i) == expected
            tested += 2
            hit += 2*expected
    print(f"Witness equivalence: {free} free 3x5 matrices; "
          f"{tested} missing-edge tests including transposes; {hit} create a biclique.")


def upper_construction():
    total_missing = 0
    for n in range(5, 65):
        n_ext = n-2
        rows = ((1 << n)-1, 3) + tuple(
            1 | sum(1 << (2 + (i+j) % n_ext) for j in range(3))
            for i in range(n_ext))
        cols = transpose(rows, n)
        assert sum(row.bit_count() for row in rows) == 5*n-6
        assert not forbidden(rows, n)
        for i, j in product(range(n), repeat=2):
            if (rows[i] >> j) & 1:
                continue
            assert witness(rows, cols, i, j)
            total_missing += 1
    print(f"Known upper construction: n=5..64, 60 graphs; {total_missing} missing edges checked.")


def overlap():
    fours = list(map(set, combinations(range(5), 4)))
    assert min(len(a & b) for a, b in product(fours, repeat=2)) == 3
    print("Four-subsets of a five-set: all 25 ordered intersections >=3.")


if __name__ == "__main__":
    core_profiles()
    low_degree_budgets()
    exhaustive_witness_test()
    upper_construction()
    overlap()
    print("PASS: all finite regressions. The asymptotic lower bound is proved symbolically.")
