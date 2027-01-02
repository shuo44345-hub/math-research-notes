#!/usr/bin/env python3
"""Exact certificate and illustrative checks for the pairing bounds."""
from collections import defaultdict
from fractions import Fraction as F
from math import comb

# Homogeneous polynomial arithmetic: exponent tuples of length five.
units = [tuple(int(i == j) for i in range(5)) for j in range(5)]


def linear(values):
    scaled = [600 * v for v in values]
    assert all(v.denominator == 1 for v in scaled)
    return {u: int(v) for u, v in zip(units, scaled) if v}


def add(*polys):
    result = defaultdict(int)
    for poly in polys:
        for e, c in poly.items():
            result[e] += c
    return dict(result)


def neg(poly):
    return {e: -c for e, c in poly.items()}


def mul(p, q):
    result = defaultdict(int)
    for a, b in p.items():
        for c, d in q.items():
            result[tuple(i+j for i, j in zip(a, c))] += b*d
    return dict(result)


M = F(73, 50)
z = [M-F(1, j) for j in range(1, 6)]
Z = linear(z)
A = linear([z[0]+F(13, 20), z[1]+F(11, 40), *z[2:]])
B = linear([z[0]+F(3, 20), z[1]+F(9, 40), *z[2:]])
C = linear([F(1), F(13, 20), F(11, 20), F(0), F(0)])
D = linear([F(0), F(1, 2), F(3, 20), F(27, 40), F(0)])
H = linear([F(0), F(0), F(1, 3), F(1, 4), F(1, 5)])
P = add(mul(mul(Z, A), B), neg(mul(mul(C, B), Z)),
        neg(mul(mul(D, A), Z)), neg(mul(mul(H, A), B)))
assert len(P) == comb(7, 4) and all(sum(e) == 3 for e in P)
print("Cubic terms:", len(P), "minimum coefficient:", min(P.values()))
S = {u: 1 for u in units}
for _ in range(11):
    P = mul(P, S)
assert len(P) == comb(18, 4) == 3060
assert all(sum(e) == 14 and c > 0 for e, c in P.items())
assert min(P.values()) == 6667056
assert max(P.values()) == 2399837379693600
print("Degree-14 certificate:", len(P), "positive coefficients;",
      "min =", min(P.values()), "max =", max(P.values()))


# Check actual point loads, aggregating all multiplicity partitions.
# These finite checks illustrate the proof, not replace it.
def partitions(n, upper=None):
    if not n:
        yield ()
        return
    if upper is None:
        upper = n
    for k in range(min(n, upper), 1-1, -1):
        for tail in partitions(n-k, k):
            yield (k,)+tail


def weight(d, a):
    if d == 1:
        return (F(1), F(13, 20), F(11, 20))[a] if a < 3 else F(0)
    if d == 2:
        return (F(1), F(3, 20), F(9, 20))[a] if a < 3 else F(0)
    return F(int(a == 0))


def actual_load(parts, m):
    load = F(0)
    n = sum(parts)
    k = len(parts)
    for d in range(1, n+1):
        denom = m-k+sum(weight(d, a) for a in parts)
        for a in parts:
            if a >= d:
                w = weight(d, a-d)
                if w:
                    assert w >= weight(d, a)
                    load += comb(a, d)*w/(denom+w-weight(d, a))
    return load


def relaxed_load(parts, m):
    n = sum(parts)
    x = [F(j*parts.count(j), n) for j in range(1, 5)]
    x.append(F(sum(a for a in parts if a >= 5), n))
    assert sum(x) == 1
    z = sum((F(m, n)-F(1, j))*x[j-1] for j in range(1, 6))
    a = z+F(13, 20)*x[0]+F(11, 40)*x[1]
    b = z+F(3, 20)*x[0]+F(9, 40)*x[1]
    c = x[0]+F(13, 20)*x[1]+F(11, 20)*x[2]
    d = x[1]/2+F(3, 20)*x[2]+F(27, 40)*x[3]
    h = x[2]/3+x[3]/4+x[4]/5
    return c/a+d/b+h/z


tested = 0
for n in range(1, 16):
    m = (73*n+49)//50
    for parts in partitions(n):
        assert actual_load(parts, m) <= relaxed_load(parts, m) < 1
        tested += 1
print("Illustrative exact occupancy checks:", tested, "partitions, n=1..15")

# The reciprocal-binomial estimate reduces to four small cases;
# if a+b >= 5 its right-hand side is nonpositive.
for a, b in [(1, 1), (1, 2), (2, 2), (1, 3)]:
    assert F(1, comb(a+b, a)) >= F(5-a-b, 6)
for a in range(1, 40):
    assert sum(F(comb(a, d), comb(a, d)) for d in range(1, a)) == a-1

# Exact sample of the analytic argument, M=182/125 > 16/11.
# B(x) is increasing on (0,1], and G has positive margin as proved.
M = F(182, 125)
delta = F(1, 4000)
x0 = M/2
lo = x0-delta


def bracket(x):
    return (5*x-2)/3-2*(M-x)*(1-x)/x


assert bracket(x0) == (11*M-16)/6 > 0
assert bracket(lo) == F(16021, 11644000) > 0
assert M-F(7, 5) > 0
gamma = min(delta, F(3, 10)*bracket(lo),
            F(3, 5)*x0*bracket(x0), M-F(7, 5))
lipschitz = F(3, 5)/delta
assert gamma == delta and lipschitz == 2400
assert lipschitz/F(9600001) < gamma
print("Illustrative analytic M=182/125: margin >=", gamma,
      "; Lipschitz =", lipschitz)
print("All exact arithmetic checks passed.")
