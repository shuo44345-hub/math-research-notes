#!/usr/bin/env python3
"""Exact certificate of the finite code and its recurrence."""
from collections import Counter
from fractions import Fraction
from itertools import combinations

# Zero-based inverse positions of labels 1,2,... in seven local slots.
LOCAL = [
    (5, 0, 2, 6, 4),
    (1, 4, 6, 3),
    (1, 5, 2, 6),
    (1, 3, 4, 2),
    (4, 0, 6, 3, 2),
    (2, 0, 3, 5, 6),
    (1, 2, 3, 5),
    (3, 0, 4, 2, 5),
    (1, 6, 5, 4),
    (6, 0, 5, 4, 3),
]


def witness(a, b):
    # One-based first coordinate of a revealed collision, or zero.
    return next((i for i, (x, y) in enumerate(zip(a, b), 1)
                 if x and y and abs(x-y) == 1), 0)


def rotate(r, s):
    # Right shift only the first five positions.
    return r if s == 0 else r[5-s:5] + r[:5-s] + r[5:]


local_rows = []
for t in LOCAL:
    assert len(set(t)) == len(t) and all(0 <= j <= 6 for j in t)
    assert t[0] == 1 or t[1] == 0
    a = [0]*7
    for v, pos in enumerate(t, 1):
        a[pos] = v
    local_rows.append(tuple(a))
assert Counter(map(len, LOCAL)) == {4: 5, 5: 5}
print("Local costs:", sorted(Counter(map(len, LOCAL)).items()))
for i, a in enumerate(local_rows, 1):
    w = [witness(a, b) for b in local_rows[i:]]
    assert all(w)
    print("Local witnesses row", i, w)
assert sum(len(local_rows)-i for i in range(1, 11)) == 45

# The previously used KNN skeletons.
A = (1, 2, 4, 3, 0) + (0,)*6
B = (1, 2, 5, 0, 3, 4) + (0,)*5
C = (1, 2, 0, 4, 3) + (0,)*6
skeletons = [A[:5], B[:5], C[:5]]
for s in range(1, 5):
    w = [[witness(a, rotate(b, s)) for b in skeletons]
         for a in skeletons]
    assert all(all(z) for z in w)
    print("Cross rotation", s, w)

# Slots 0..6 correspond to global positions 3,6,7,8,9,10,11.
slots = [2, 5, 6, 7, 8, 9, 10]
base = [A, B]
for t in LOCAL:
    a = list(C)
    for v, pos in enumerate(t, 5):
        a[slots[pos]] = v
    assert witness(a, A) and witness(a, B)
    base.append(tuple(a))

rows = [rotate(a, s) for s in range(5) for a in base]
assert len(rows) == len(set(rows)) == 60
cost = []
for a in rows:
    revealed = sorted(x for x in a if x)
    k = len(revealed)
    assert len(a) == 11 and revealed == list(range(1, k+1))
    cost.append(k)
coeff = Counter(cost)
assert coeff == {4: 5, 5: 5, 8: 25, 9: 25}
hist = Counter(witness(a, b) for a, b in combinations(rows, 2))
assert 0 not in hist and sum(hist.values()) == 1770
assert [hist[i] for i in range(1, 12)] == [
    436, 436, 304, 172, 172, 25, 45, 45, 45, 45, 45]
print("Global costs:", sorted(coeff.items()))
print("Global first witnesses:", sorted(hist.items()))
print("All 1770 distinct pairs collide on revealed entries.")

def old_polynomial(x):
    return x**4-x**3-5


def new_polynomial(x):
    return x**9-5*x**5-5*x**4-25*x-25


def surplus(x):
    return sum(Fraction(a)/x**k for k, a in coeff.items())-1


x = Fraction(18289, 10000)
assert old_polynomial(x) > 0 and surplus(x) > 0
assert new_polynomial(x) == -surplus(x)*x**9 < 0
print("x =", x)
print("old polynomial =", old_polynomial(x))
print("new polynomial =", new_polynomial(x))
print("new weighted sum minus one =", surplus(x))
lo, hi = Fraction(18289574, 10**7), Fraction(18289575, 10**7)
assert new_polynomial(lo) < 0 < new_polynomial(hi)
assert surplus(lo) > 0 > surplus(hi)
print("new root in (1.8289574, 1.8289575), exact rational signs")

# Illustrative complete permutations generated from the proved recurrence.
# Only the identity permutation is used at sizes 1 through 10.
families = {n: [tuple(range(1, n+1))] for n in range(1, 11)}
for n in range(11, 17):
    out = []
    for a, k in zip(rows, cost):
        for p in families[n-k]:
            fill = iter(v+k for v in p)
            out.append(tuple(v if v else next(fill)
                             for v in a+(0,)*(n-11)))
    assert len(out) == len(set(out))
    assert len(out) == sum(a*len(families[n-k])
                           for k, a in coeff.items())
    assert all(sorted(p) == list(range(1, n+1)) for p in out)
    assert all(witness(a, b) for a, b in combinations(out, 2))
    families[n] = out
    print("n =", n, "complete code size =", len(out))
print("PASS")
