#!/usr/bin/env python3
"""Exact finite regressions for the concyclic distinct-triangle note."""

from collections import Counter
from itertools import combinations, permutations
from math import comb


def rounded_count(n):
    return (n*n + 6)//12


def regular_gap_types(n):
    return {(a, b, n-a-b)
            for a in range(1, n//3+1)
            for b in range(a, (n-a)//2+1)}


def chord_indices(t, q):
    return tuple(sorted(min((a-b) % q, (b-a) % q)
                        for a, b in combinations(t, 2)))


def gaps(t, q):
    a, b, c = sorted(t)
    return tuple(sorted((b-a, c-b, q+a-c)))


def check(A, q):
    n = len(A)
    D = {(a-b) % q for a in A for b in A}
    m = len(D)
    pair_type = {}
    chord_to_gap = {}
    gap_to_chord = {}
    for t in combinations(sorted(A), 3):
        ct, gt = chord_indices(t, q), gaps(t, q)
        assert chord_to_gap.setdefault(ct, gt) == gt
        assert gap_to_chord.setdefault(gt, ct) == ct
        # Exactly the same ordered relative pairs as all ordered triples.
        for a, b, c in permutations(t):
            key = ((b-a) % q, (c-a) % q)
            assert pair_type.setdefault(key, ct) == ct

    counts = Counter(pair_type.values())
    T = len(chord_to_gap)
    assert len(counts) == T == len(gap_to_chord)
    assert all(1 <= v <= 12 for v in counts.values())
    assert (m-1)*(n-2) <= len(pair_type) <= 12*T
    for d in D-{0}:
        assert sum(x == d for x, y in pair_type) >= n-2
    assert m >= n

    small = 2*m < 3*n
    if small:
        assert 0 in D and {(-x) % q for x in D} == D
        assert all((x+y) % q in D for x in D for y in D)
        assert all(2*len(A.intersection({(a+d) % q for a in A})) > n
                   for d in D)
        base = min(A)
        shifted = {(a-base) % q for a in A}
        assert shifted <= D
        assert q % m == 0 and D == set(range(0, q, q//m))
        assert 3*(m-n) < m
        # All unordered gap partitions survive in the dense subset.
        recovered = {tuple(x//(q//m) for x in gt) for gt in gap_to_chord}
        assert recovered == regular_gap_types(m)
        assert T == rounded_count(m)
    if not small and n >= 9:
        assert 12*T > n*n+6
    assert T >= rounded_count(n)
    regular = m == n
    if regular:
        assert T == rounded_count(n)
    if n >= 9:
        assert (T == rounded_count(n)) == regular
    return small, n >= 9, regular


def main():
    formulas = 0
    for q in range(3, 101):
        numerator = comb(q-1, 2) + 3*((q-1)//2) + 2*(q % 3 == 0)
        assert numerator % 6 == 0
        assert numerator//6 == len(regular_gap_types(q)) == rounded_count(q)
        formulas += 1
    print("regular-count formula and gap partitions, q=3..100:", formulas)

    total = small_total = large_total = uniqueness_cases = regular_total = 0
    for q in range(3, 14):
        cases = small_cases = 0
        for n in range(3, q+1):
            for points in combinations(range(q), n):
                small, unique_scope, regular = check(set(points), q)
                cases += 1
                small_cases += small
                uniqueness_cases += unique_scope
                regular_total += regular
        assert cases == 2**q - 1 - q - comb(q, 2)
        total += cases
        small_total += small_cases
        large_total += cases-small_cases
        print("cyclic order %2d: %4d subsets, small differences %4d" %
              (q, cases, small_cases))

    print("total subsets:", total)
    print("small/large difference-set regimes:", small_total, large_total)
    print("subsets checked for equality characterization (n>=9):", uniqueness_cases)
    print("regular subsets among the test cases:", regular_total)
    for n in range(9, 2001):
        m0 = (3*n+1)//2
        assert (m0-1)*(n-2) > n*n+6 >= 12*rounded_count(n)
        assert rounded_count(n+1) > rounded_count(n)
        assert n*n % 12 in {0, 1, 4, 9}
    print("large-case arithmetic and strict monotonicity, n=9..2000: 1992")
    print("PASS (finite exact regression only; theorem proved in the note)")


if __name__ == "__main__":
    main()
