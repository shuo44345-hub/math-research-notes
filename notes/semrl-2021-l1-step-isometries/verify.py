"""Finite exact illustrations accompanying the analytic L1 proof."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt


def floor(t):
    return t.numerator // t.denominator


def tau(t):
    n = floor(t)
    return n + (t - n) ** 2


def linf(v):
    return max(map(abs, v))


def l1(v):
    return sum(map(abs, v))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def mul(c, a):
    return tuple(c * x for x in a)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def l1_to_linf(v):
    a, b = v
    return (a + b, a - b)


def linf_to_l1(v):
    a, b = v
    return ((a + b) / 2, (a - b) / 2)


def transported(v):
    t, u = l1_to_linf(v)
    return linf_to_l1((tau(t), u))


grid = [Q(i, 12) for i in range(-36, 37)]
count = 0
for a, b in product(grid, repeat=2):
    assert floor(abs(tau(a) - tau(b))) == floor(abs(a - b))
    assert tau(a + 2) == tau(a) + 2
    count += 1
assert tau(Q(1, 2)) == Q(1, 4)
print("Scalar nonlinear map: exact floor pairs", count)

grid2 = [Q(i, 4) for i in range(-4, 5)]
points = list(product(grid2, repeat=2))
count = 0
for x, y in product(points, repeat=2):
    assert l1(sub(x, y)) == linf(l1_to_linf(sub(x, y)))
    assert floor(l1(sub(x, y))) == floor(l1(sub(transported(x),
                                                  transported(y))))
    count += 1
print("Two-dimensional L1 transport: exact floor pairs", count)


def det3(a):
    return (a[0][0] * (a[1][1]*a[2][2] - a[1][2]*a[2][1])
            - a[0][1] * (a[1][0]*a[2][2] - a[1][2]*a[2][0])
            + a[0][2] * (a[1][0]*a[2][1] - a[1][1]*a[2][0]))


count = 0
for s in product((-1, 1), repeat=3):
    a = [tuple((-1 if i == j else 1)*s[j] for j in range(3))
         for i in range(3)]
    assert abs(det3(a)) == 4
    assert tuple(sum(row[j] for row in a) for j in range(3)) == s
    count += 1
print("Three-piece sign matrices: exact cases", count)

directions = [(Q(1), Q(0)), (Q(0), Q(1)),
              (Q(3, 5), Q(4, 5)), (Q(-5, 13), Q(12, 13))]
count = 0
for s in directions:
    w = (-s[1], s[0])
    assert dot(s, w) == 0 and dot(s, s) == dot(w, w) == 1
    p = add(mul(Q(3, 5), s), mul(Q(4, 5), w))
    m = sub(mul(Q(3, 5), s), mul(Q(4, 5), w))
    assert dot(p, p) == dot(m, m) == 1
    assert add(p, m) == mul(Q(6, 5), s)
    assert p[0]*m[1] - p[1]*m[0] == Q(-24, 25)
    count += 1
print("Hilbert unit rotations: exact cases", count)


def sqrt_bounds(t, d=10**9):
    """Enclose sqrt(t) with exact rationals, for t >= 0."""
    assert t >= 0
    k = isqrt((t.numerator * d*d) // t.denominator)
    lower, upper = Q(k, d), Q(k+1, d)
    assert lower*lower <= t < upper*upper
    return lower, upper


def norm_bounds(v):
    return sqrt_bounds(dot(v, v))


# Selected finite pointwise data; no limiting argument is inferred
# from these checks. v/k is close to h*s (h is positive), while
# a,b and the additive perturbation are fixed.
small = [(Q(0), Q(0)), (Q(1), Q(-2)), (Q(-3), Q(1)),
         (Q(2, 3), Q(4, 5)), (Q(-5, 2), Q(-7, 3))]
noise = [(Q(0), Q(0)), (Q(2), Q(-1)), (Q(-1, 2), Q(3, 2))]
count = 0
width = Q(1, 100)
k = 2**16
for s, h, e, a, b in product(directions, (Q(1, 2), Q(1), Q(2)),
                              noise, small, small):
    v = add(mul(k*h, s), e)
    va, vb = sub(v, a), sub(v, b)
    al, au = norm_bounds(va)
    bl, bu = norm_bounds(vb)
    target = dot(s, sub(b, a))
    lo, hi = al - bu, au - bl
    assert target-width < lo <= hi < target+width
    num = 2*dot(v, sub(b, a)) + dot(a, a) - dot(b, b)
    assert num == dot(va, va) - dot(vb, vb)
    count += 1
print("Local Hilbert differences: exact rational enclosures", count)
print("All finite illustrative checks passed; not a proof by sampling.")
