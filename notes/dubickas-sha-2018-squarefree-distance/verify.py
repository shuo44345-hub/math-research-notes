#!/usr/bin/env python3
"""Exact two-cover certificate for the binary square-free obstruction.

This verifies a finite combinatorial certificate, not a search through
polynomials or through all possible coefficient perturbations. The
algebraic connection to the infinite counterexample family is proved
in README.md. Only Python's standard library is required.
"""

from collections import Counter
from functools import lru_cache
from hashlib import sha256
from math import gcd, isqrt


# Filaseta--Mossinghoff (2012), Table 6, author manuscript p. 12:
# https://people.math.sc.edu/filaseta/papers/turan40rev.pdf
# Pairs are (residue, modulus); the source's order is preserved.
FIRST = (
    (1, 3), (1, 5), (1, 7), (2, 7), (3, 9),
    (2, 15), (8, 15), (11, 21), (17, 21),
    (19, 35), (34, 35), (33, 45), (42, 45),
    (0, 63), (18, 63), (27, 63), (42, 63), (45, 63), (54, 63),
    (5, 105), (14, 105), (20, 105), (35, 105),
    (24, 315), (60, 315), (150, 315), (195, 315),
    (249, 315), (285, 315),
)
M1 = 315
M2 = (1 << 20) - 1
EXTRA_ORDER = 17
EXPECTED_DIGEST = (
    "c4b98b15788ada9b41a3f11ea2af0b3b6b642d0e7b0ccf2e126aae4d277faa6b"
)


def need(condition, message):
    if not condition:
        raise AssertionError(message)


@lru_cache(maxsize=None)
def phi(m):
    """Euler totient, directly counted."""
    need(m >= 1, "totient argument")
    return sum(gcd(j, m) == 1 for j in range(1, m + 1))


@lru_cache(maxsize=None)
def order2(m):
    """Least positive d with 2**d == 1 (mod m)."""
    need(m > 1 and m % 2 == 1, "order argument")
    residue = 2 % m
    d = 1
    while residue != 1:
        residue = (2 * residue) % m
        d += 1
        need(d <= m, "order loop must return")
    need(phi(m) % d == 0, "order divides totient")
    return d


def capacity(m):
    return phi(m) // order2(m)


def divisors(n):
    """Sorted positive divisors by exact trial division."""
    result = set()
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            result.add(d)
            result.add(n // d)
    return sorted(result)


def covered_residues(cover, period):
    """Independent final coverage test by marking a fresh full period."""
    marks = bytearray(period)
    need(len(cover) == len(set(cover)), "duplicate pair in one cover")
    for r, m in cover:
        need(m > 1 and m % 2 == 1, "odd modulus greater than one")
        need(period % m == 0 and 0 <= r < m, "bad period or residue")
        size = 1 + (period - 1 - r) // m
        marks[r::m] = b"\x01" * size
    return sum(marks)


def greedy_second(first, period):
    """The exact deterministic construction in manuscript Section 3.2."""
    used = Counter(m for _, m in first)
    uncovered = list(range(period))
    second = []
    stages = []
    for m in divisors(period)[1:]:  # exclude 1
        available = capacity(m) - used[m]
        need(available >= 0, "first list exceeds available factors")
        if available == 0:
            continue
        counts = [0] * m
        for x in uncovered:
            counts[x % m] += 1
        ordered = sorted(range(m), key=lambda r: (-counts[r], r))
        chosen = [r for r in ordered[:available] if counts[r] > 0]
        second.extend((r, m) for r in chosen)
        chosen_set = set(chosen)
        before = len(uncovered)
        uncovered = [x for x in uncovered if x % m not in chosen_set]
        after = len(uncovered)
        need(before - after == sum(counts[r] for r in chosen),
             "stage residue counts disagree")
        stages.append((m, order2(m), available, len(chosen), before, after))
        if not uncovered:
            break
    need(not uncovered, "second covering failed")
    return second, stages


def total_factor_degree(cover):
    return sum(order2(m) for _, m in cover)


def main():
    # Primary covering list and its capacities.
    need(len(FIRST) == 29, "first list size")
    need(covered_residues(FIRST, M1) == M1, "first list coverage")
    first_use = Counter(m for _, m in FIRST)
    for m, count in first_use.items():
        need(count <= capacity(m), "first list capacity")
    old_degree = total_factor_degree(FIRST)
    need(old_degree == 242, "first list degree")
    print(f"first: period={M1}, classes={len(FIRST)}, "
          f"covered={M1}, factor_degree={old_degree}")
    print("first capacities (modulus, used, available_total, factor_degree)")
    for m in sorted(first_use):
        print(m, first_use[m], capacity(m), order2(m))

    # Generate the second list and independently check coverage.
    need(M2 == 1048575, "second period")
    second, stages = greedy_second(FIRST, M2)
    need(len(stages) == 37, "stage count")
    need(stages[-1] == (31775, 20, 1200, 191, 256, 0), "last stage")
    need(len(second) == 3873, "second list size")
    second_coverage = covered_residues(second, M2)
    need(second_coverage == M2, "second list coverage")
    new_degree = total_factor_degree(second)
    need(new_degree == 76380, "second list degree")

    serial = "".join(f"{r}:{m}\n" for r, m in second).encode("ascii")
    digest = sha256(serial).hexdigest()
    need(digest == EXPECTED_DIGEST, "second list digest")
    print("second stages (modulus, factor_degree, available, chosen, before, after)")
    for row in stages:
        print(*row)
    print(f"second: period={M2}, classes={len(second)}, "
          f"covered={second_coverage}, factor_degree={new_degree}")
    print(f"second ordered list sha256: {digest}")

    # Final combined count, including two reserved factors of order 17.
    all_use = Counter(m for _, m in (*FIRST, *second))
    need(all_use[EXTRA_ORDER] == 0, "reserved order already used")
    need(M1 % EXTRA_ORDER != 0 and M2 % EXTRA_ORDER != 0,
         "reserved order divides a covering period")
    need(pow(2, 4, EXTRA_ORDER) == EXTRA_ORDER - 1, "2**4 mod 17")
    need(phi(EXTRA_ORDER) == 16 and order2(EXTRA_ORDER) == 8,
         "reserved order computations")
    need(capacity(EXTRA_ORDER) == 2, "reserved factor capacity")
    all_use[EXTRA_ORDER] += 2
    for m, count in all_use.items():
        need(count <= capacity(m), f"combined factor capacity at {m}")
    print(f"combined capacity: PASS ({len(all_use)} distinct orders "
          f"including {EXTRA_ORDER})")

    # The two extra degree-one factors x and x+1 are not counted above.
    degree_w = old_degree + new_degree + 2 * order2(EXTRA_ORDER) + 2
    need(sum(multiplicity * order2(m) for m, multiplicity in all_use.items()) + 2
         == degree_w, "total factor degree cross-check")
    need(degree_w == 76640, "degree of CRT modulus")
    need(2 * degree_w == 153280, "density threshold")
    print(f"reserved order={EXTRA_ORDER}, factors=2, degree_each=8")
    print(f"CRT modulus degree={degree_w}, threshold={2 * degree_w}")
    print("PASS: exact coverage, capacities, digest and CRT degree")


if __name__ == "__main__":
    main()
