#!/usr/bin/env python3
"""Exact finite cross-checks for the weighted polytope-skeleton note."""
from fractions import Fraction as F
from itertools import product


def ascending_partitions(total, length, minimum=1):
    if length == 1:
        if total >= minimum:
            yield (total,)
        return
    for x in range(minimum, total // length + 1):
        for tail in ascending_partitions(total - x, length - 1, x):
            yield (x,) + tail


def prefix_cube(weights):
    w = sorted(weights)
    return all(w[j] <= sum(w[:j]) for j in range(1, len(w)))


def subset_sums(weights):
    s = {0}
    for w in weights:
        s |= {t + w for t in s}
    return s


def interval_cover(w, i):
    total = sum(w)
    starts = sorted(subset_sums(w[:i] + w[i+1:]))
    right = 0
    for s in starts:
        if s > right:
            return False
        right = max(right, s + w[i])
    return right == total


def cube_points(w, target, k):
    """Integer weights/target capacities scaled by a common total."""
    n = len(w)
    rows = [[F(0) for _ in target] for _ in w]
    for c, y in enumerate(target):
        i = c // k
        others = tuple(j for j in range(n) if j != i)
        hit = False
        for mask in range(1 << len(others)):
            selected = [j for z, j in enumerate(others) if mask >> z & 1]
            base = sum(w[j] for j in selected)
            if base <= y <= base + w[i]:
                for j in selected:
                    rows[j][c] = F(1)
                rows[i][c] = F(y - base, w[i])
                hit = True
                break
        assert hit
    assert all(sum(0 < x < 1 for x in row) <= k for row in rows)
    assert all(sum(w[j] * rows[j][c] for j in range(n)) == y
               for c, y in enumerate(target))


def greedy_pack(heavy, capacities):
    bins = list(capacities)
    for h in sorted(heavy, reverse=True):
        j = max(range(len(bins)), key=bins.__getitem__)
        if bins[j] < h:
            return False
        bins[j] -= h
    return True


def exhaustive_pack(heavy, capacities):
    return any(all(sum(h for h, j in zip(heavy, assignment) if j == i)
                   <= c for i, c in enumerate(capacities))
               for assignment in product(range(len(capacities)),
                                         repeat=len(heavy)))


def weak_compositions(total, length):
    if length == 1:
        yield (total,)
        return
    for x in range(total + 1):
        for tail in weak_compositions(total - x, length - 1):
            yield (x,) + tail


def floor(x):
    return x.numerator // x.denominator


def ceil(x):
    return -floor(-x)


def product_prefix(w, k):
    n = len(w)
    return all(sum(w[:t]) + k*(n-q+1)*w[t-1] <= 1
               for q in range(2, n+1) for t in range(1, n+1)
               if q*w[t-1] > 1)


def simplex_prefix(w, k):
    n = len(w)
    return all(sum(w[:t]) + F(k*(n-t), k+1)*w[t-1] <= 1
               for t in range(1, n+1))


def main():
    partitions = pivot_cases = constructed = 0
    for n in range(1, 7):
        for total in range(n, 23):
            for w in ascending_partitions(total, n):
                partitions += 1
                expected = prefix_cube(w)
                all_pivots = [interval_cover(w, i) for i in range(n)]
                pivot_cases += n
                assert all(all_pivots) == expected
                if expected:
                    assert all(all_pivots)
                    for k in (1, 2, 3):
                        target = tuple((j*j + 3*j + n + k) % (total+1)
                                       for j in range(n*k))
                        cube_points(w, target, k)
                        constructed += 1
    print("Cube: %d integer weight lists, %d pivot unions, %d exact target constructions."
          % (partitions, pivot_cases, constructed))

    # Uniform packing of indivisible masses; integer capacities suffice
    # for the tested integer instances, since failed prefix constraints
    # admit integer witnesses when using a suitably refined common scale.
    universally_admissible = 0
    capacity_trials = heavy_cases = failure_witnesses = 0
    for m in range(1, 4):
        for total in range(2, 10):
            for r in range(1, min(total, 4)+1):
                for heavy_sum in range(r, total+1):
                    for inc in ascending_partitions(heavy_sum, r):
                        heavy = inc[::-1]
                        heavy_cases += 1
                        # Scale by m+1 so epsilon=1/(m+1) resolves
                        # every strict integer prefix violation.
                        theory = all(sum(heavy[:t])+m*heavy[t-1] <= total
                                     for t in range(1, r+1))
                        if not theory:
                            t = next(t for t in range(1, r+1)
                                     if sum(heavy[:t])+m*heavy[t-1] > total)
                            h = heavy[t-1]
                            total_scaled = total*(m+1)
                            if m*h >= total:
                                bins = (total,)*(m+1)
                            else:
                                small = h*(m+1)-1
                                bins = (small,)*m+(total_scaled-m*small,)
                            assert sum(bins) == total_scaled
                            assert not exhaustive_pack(tuple(h*(m+1) for h in heavy),
                                                       bins)
                            failure_witnesses += 1
                        else:
                            universally_admissible += 1
                            for caps in weak_compositions(total, m+1):
                                capacity_trials += 1
                                assert greedy_pack(heavy, caps)
                                assert exhaustive_pack(heavy, caps)
    print("Packing: %d mass lists, %d admissible, %d failure witnesses, %d capacity trials."
          % (heavy_cases, universally_admissible, failure_witnesses, capacity_trials))

    # Exact dimensional cost of forcing a single weighted row.
    cost_checks = 0
    for den in range(1, 21):
        for num in range(1, den+1):
            w = F(num, den)
            for goal in range(1, 11):
                dp = [0] + [10**9]*goal
                for j in range(1, goal+1):
                    for m in range(1, j+1):
                        d = floor(F(m)/w)
                        assert ceil((d+1)*w)-1 >= m
                        assert ceil(d*w)-1 < m
                        dp[j] = min(dp[j], dp[j-m]+d)
                assert dp[goal] == goal*floor(1/w)
                cost_checks += 1
    grid = 0
    for n in range(1, 31):
        for k in range(1, 31):
            r = n*k//(k+1)
            cap = F(1,r+1)
            assert cap <= F(k+1,n*k+1)
            if k >= n-1:
                assert cap == F(1,n)
            assert (k+1)*r <= n*k < (k+1)*(r+1)
            grid += 1
    print("Single row: %d exact minimum-cost checks; %d dimension/cap checks."
          % (cost_checks, grid))

    # Rational members of the product-only obstruction interval.
    ex = 0
    for den in range(5, 121):
        for num in range(1, den):
            h = F(num, den)
            if F(1,5) < h <= F(1,4):
                l = (1-3*h)/2
                w = (h,h,h,l,l)
                assert sum(w)==1 and min(w)>0
                assert prefix_cube(w) and h<=F(1,4)
                assert not product_prefix(w,2)
                if h<=F(3,13):
                    assert simplex_prefix(w,2)
                ex += 1
    w = tuple(F(x,30) for x in (7,6,5,5,3,2,2))
    assert prefix_cube(w) and max(w)<=F(1,4) and sum(w)==1
    assert product_prefix(w,1)
    assert [max(30*(sum(w[:t])+(8-q)*w[t-1])
                for t in range(1,8) if q*w[t-1]>1)
            for q in (5,6,7)] == [28,25,28]
    assert sum(w[:4])+F(3,2)*w[3] == F(61,60)
    assert not simplex_prefix(w,1)
    print("Nonredundancy: %d rational product examples; simplex example 61/60." % ex)

    for m in range(2,31):
        for s in range(1,m):
            w = sorted([F(1,2*m)]*s+[F(1,4*m)]*(2*s)
                       +[F(1,3*m)]*(3*(m-s)), reverse=True)
            assert len(w)==3*m and sum(w)==1 and len(set(w))==3
            assert prefix_cube(w) and product_prefix(w,1) and simplex_prefix(w,1)
            assert max(w)<=F(1, (3*m)//2+1)
    print("Composition: 435 exact three-level weight lists.")
    print("PASS (finite arithmetic checks; general proofs are in proof.md).")


if __name__ == "__main__":
    main()
