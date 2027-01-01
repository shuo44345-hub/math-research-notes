"""Exact arithmetic regression for the two four-dimensional tilings.

The mathematical proof is independent of this finite check.  Integers are
reduced only to check the period-six example and the comparison quotient.
"""
from collections import Counter
from itertools import combinations, product


def vectors(m):
    return tuple(product(range(m), repeat=4))


def mod3(v):
    return tuple(x % 3 for x in v)


def plus(v, w):
    return tuple(x + y for x, y in zip(v, w))


def minus(v, w):
    return tuple(x - y for x, y in zip(v, w))


def shift(v, i, k):
    w = list(v)
    w[i] += k
    return tuple(w)


C = {
    (u, v, (u + v) % 3, (u - v) % 3)
    for u, v in product(range(3), repeat=2)
}
assert len(C) == 9
for i in range(4):
    assert Counter(c[i] for c in C) == {0: 3, 1: 3, 2: 3}
for i, j in combinations(range(4), 2):
    assert {(c[i], c[j]) for c in C} == set(product(range(3), repeat=2))


def distance(v, w):
    return sum(x != y for x, y in zip(v, w))


assert all(distance(c, d) == 3 for c, d in combinations(C, 2))
for z in vectors(3):
    assert sum(distance(z, c) <= 1 for c in C) == 1
    all_different = [c for c in C if all(x != y for x, y in zip(z, c))]
    assert len(all_different) == (0 if z in C else 2)
print("Code: 9 words, 6 pair-coordinate bijections, 36 distances, 81 radius-one/all-different checks")


ONES = (1, 1, 1, 1)
ZERO = (0, 0, 0, 0)
ODD = (3, 0, 0, 0)
ELT = vectors(2)


def small(v):
    return mod3(v) in C


def large_candidate(v):
    return small(minus(v, ONES))


def large(v):
    return large_candidate(v) and sum(v) % 2 == 0


def period(v):
    return small(v) and sum(v) % 2 == 0


def image(v, r):
    return (v[1], v[0], v[2], 4-v[3]-r)


V = vectors(6)
classes = Counter()
coverage = Counter()
for x in V:
    if small(x):
        classes["unit"] += 1
    if large(x):
        classes["double"] += 1
    candidates = [minus(x, e) for e in ELT
                  if large_candidate(minus(x, e))]
    selected = [a for a in candidates if large(a)]
    if small(x):
        assert not candidates
        assert not selected
        coverage["small"] += 1
    else:
        assert len(candidates) == 2
        assert sum(a != b for a, b in zip(*candidates)) == 3
        assert {sum(a) % 2 for a in candidates} == {0, 1}
        assert len(selected) == 1
        coverage["large"] += 1
    assert int(small(x)) + len(selected) == 1
assert classes == {"unit": 144, "double": 72}
assert coverage == {"small": 144, "large": 1152}
assert classes["unit"] + 16*classes["double"] == len(V)
print("Period 6: 1296 cells, 144 unit cubes, 72 double cubes, exact coverage")
print("Candidate counts: 144 cells with zero, 1152 cells with two (one selected)")


twin_checks = 0
for x in V:
    for i, sign in product(range(4), (-1, 1)):
        if small(x):
            assert not small(shift(x, i, sign))
            twin_checks += 1
        if large(x):
            assert not large(shift(x, i, 2*sign))
            twin_checks += 1
assert twin_checks == 1728
print("Full same-size facet exclusions:", twin_checks)


for x in V:
    assert small(image(x, 1)) == small(x)
    assert large(image(x, 2)) == large(x)
    if small(x):
        assert (sum(x) - sum(image(x, 1))) % 2 == 1
    if large(x):
        assert (sum(x) - sum(image(x, 2))) % 2 == 0
print("Involution: 2592 membership checks, swaps unit parities, preserves doubles")


# On the period-six quotient, a translation is a period exactly when
# it belongs to L.  Check this via the two explicit membership predicates.
# This exhaustive test is not used to assert full-group completeness;
# the analytic argument in the note proves that.
T = [t for t in V if period(t)]
assert len(T) == 72
for t in V:
    if period(t):
        assert all(small(plus(x, t)) == small(x)
                   and large(plus(x, t)) == large(x) for x in V)
    elif not small(t):
        assert small(ZERO) and not small(plus(ZERO, t))
    else:
        assert large(ONES) and not large(plus(ONES, t))


def orbit(x):
    return {tuple(z % 6 for z in plus(x, t)) for t in T}


small_even = {x for x in V if small(x) and sum(x) % 2 == 0}
small_odd = {x for x in V if small(x) and sum(x) % 2 == 1}
large_anchors = {x for x in V if large(x)}
assert orbit(ZERO) == small_even
assert orbit(ODD) == small_odd
assert orbit(ONES) == large_anchors
assert {tuple(z % 6 for z in image(x, 1)) for x in small_even} == small_odd
print("Translation quotient: 72 periods; tile orbits 72, 72, 72")


def phi(v):
    return sum(x*w for x, w in zip(v, (1, 2, 4, 8))) % 17


assert Counter(phi(e) for e in ELT) == {i: 1 for i in range(16)}
for z in range(17):
    count = sum((z - phi(e)) % 17 == 0 for e in ELT)
    assert count + (z == 16) == 1
for i, sign in product(range(4), (-1, 1)):
    assert phi(shift(ZERO, i, sign)) != 0
    assert phi(shift(ZERO, i, 2*sign)) != 0
assert all(phi(v) != 0 for v in product((-1, 0, 1), repeat=4)
           if v != ZERO)
print("Comparison: 17 residue checks, 16 full-facet exclusions, 80 nonzero small-contact differences")


def intersection_side_lengths(a, b, r):
    return tuple(min(x+r, y+r) - max(x, y) for x, y in zip(a, b))


s = (1, 0, 1, 1)
v = (1, 0, 1, -2)
assert small(ZERO) and small(s)
assert intersection_side_lengths(ZERO, s, 1) == (0, 1, 0, 0)
assert period(v) and large(ONES) and large(plus(ONES, v))
assert intersection_side_lengths(ONES, plus(ONES, v), 2) == (1, 2, 1, 0)
print("Both new size classes contain intersecting distinct tiles")
print("All exact regression checks passed.")
