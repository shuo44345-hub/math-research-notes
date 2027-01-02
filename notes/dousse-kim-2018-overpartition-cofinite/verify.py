"""Exact integer checks used by the bounded-width theorem.
The residue-polynomial argument in proof.md, not interpolation alone,
certifies every height. This program checks its finite Newton certificates.
The analytic asymptotic arguments are proved in the text, not by testing.
"""
from functools import lru_cache
from math import comb, lcm

EXPECTED = {
    4: (3, 3, 6, -4),
    5: (30, 30, 90, -8),
    6: (15, 30, 120, -20),
    7: (210, 420, 2100, -58),
    8: (105, 315, 1890, -182),
    9: (630, 1890, 13230, -596),
    10: (315, 1260, 10080, -2092),
    11: (6930, 27720, 249480, -7662),
    12: (3465, 17325, 173250, -29200),
}


def second_coefficients(m, ell, limit):
    """Coefficients of H_ell through q^limit, by exact series operations."""
    a = [0] * (limit + 1)
    a[0] = 1
    factors = (list(range(1, m + 1)) if ell == 0 else
               list(range(1, m - ell + 1)) + list(range(1, ell)))
    for i in factors:
        # Divide by 1-q^i, then multiply by 1+q^i.
        for k in range(i, limit + 1):
            a[k] += a[k - i]
        for k in range(limit, i - 1, -1):
            a[k] += a[k - i]
    if ell:
        for k in range(ell, limit + 1):
            a[k] += a[k - ell]
    # Multiply by (1-q)^2. Descending order preserves old entries.
    for k in range(limit, 1, -1):
        a[k] += a[k - 2] - 2 * a[k - 1]
    if limit >= 1:
        a[1] -= 2 * a[0]
    return a


def central_indices(m, n):
    return range((m * n + 1) // 2 + 2, (m * n + m) // 2 + 1)


@lru_cache(None)
def rectangle_direct(m, n):
    """Independent old Delannoy/Pascal recurrence at t=1."""
    if m > n:
        return rectangle_direct(n, m)
    if m == 0:
        return (1,)
    a = [0] * (m * n + 1)
    for shift, b in ((0, rectangle_direct(m, n - 1)),
                     (n, rectangle_direct(m - 1, n)),
                     (n, rectangle_direct(m - 1, n - 1))):
        for k, x in enumerate(b):
            a[k + shift] += x
    return tuple(a)


def certify(m):
    L = lcm(*range(1, m + 1, 2))
    T = L * (2 if m % 2 else 1)
    p = m - 3
    nmax = m + T - 1 + p * T
    series = []
    for ell in range(m // 2 + 1):
        # This safely covers all central sample indices with nonnegative
        # coefficient arguments. The slope in n is nonnegative.
        limit = max(0, (m * nmax + m) // 2 - ell * (nmax + 1) + 1)
        series.append(second_coefficients(m, ell, limit))

    def value(n, k):
        v = series[0][k]
        for ell in range(1, m // 2 + 1):
            s = k - ell * (n + 1)
            if s >= 0:
                v += (-2 if ell % 2 else 2) * series[ell][s]
        return v

    # Cross-check the rational formula against the independent recurrence.
    compared = 0
    for n in range(m, min(30, nmax) + 1):
        a = rectangle_direct(m, n)
        for k in central_indices(m, n):
            assert value(n, k) == a[k] - 2 * a[k - 1] + a[k - 2]
            compared += 1

    rows = checks = 0
    largest = None
    for n0 in range(m, m + T):
        for k0 in central_indices(m, n0):
            d = [value(n0 + j * T, k0 + j * (m * T // 2))
                 for j in range(p + 1)]
            while d:
                x = d[0]
                assert x < 0, (m, n0, k0, x)
                checks += 1
                largest = x if largest is None else max(largest, x)
                d = [b - a for a, b in zip(d, d[1:])]
            rows += 1
    assert (T, rows, checks, largest) == EXPECTED[m]
    print(f"m={m:2d} period={T:4d} rows={rows:5d} "
          f"Newton={checks:6d} max={largest:6d} direct={compared}")
    return rows, checks, compared


if __name__ == "__main__":
    totals = [0, 0, 0]
    for m in range(4, 13):
        for i, x in enumerate(certify(m)):
            totals[i] += x
    # A separate finite illustration of the density curvature constant.
    for m in range(5, 41):
        p = m - 3
        scaled = sum((-1)**j * comb(m, j) * (m - 2*j)**p
                     for j in range((m + 1) // 2))
        assert scaled < 0
    # Direct finite rectangle sanity checks, not the proof of any range.
    boxes = 0
    for m in range(1, 13):
        for n in range(m, 31):
            a = rectangle_direct(m, n)
            falling = False
            for x, y in zip(a, a[1:]):
                if y < x:
                    falling = True
                elif y > x:
                    assert not falling, (m, n)
            boxes += 1
    print(f"Totals: {totals[0]} residue/offset rows; "
          f"{totals[1]} Newton coefficients; {totals[2]} direct comparisons.")
    print(f"Sanity checks: {boxes} finite rectangles; 36 scaled curvature sums.")
    print("PASS: exact bounded-width Newton certificates; no finite-exception claim.")
