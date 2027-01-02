#!/usr/bin/env python3
"""Exact rational illustrations; the general proof is the manuscript."""
from fractions import Fraction as F
from itertools import combinations


def dot(u, v):
    return sum(x*y for x, y in zip(u, v))


def scale(c, v):
    return tuple(c*x for x in v)


def add(u, v):
    return tuple(x+y for x, y in zip(u, v))


def sub(u, v):
    return tuple(x-y for x, y in zip(u, v))


def det(u, v):
    return u[0]*v[1]-u[1]*v[0]


def proj(u):
    x, y = u
    # Upper triangle of the symmetric projector.
    return x*x, x*y, y*y


def circ(p):
    return p[0]-p[2], 2*p[1]


def blend(t, u, v):
    return add(scale(1-t, u), scale(t, v))


def witness():
    a = F(4, 5), F(3, 5)
    c = F(4, 5), -F(3, 5)
    e = F(1), F(0)
    n = F(3, 5), F(4, 5)
    f = F(0), F(1)
    for u in a, c, e, n, f:
        assert dot(u, u) == 1
    for u in a, c:
        assert 2*u[0]**2+u[1]**2 == F(41, 25)
    # The orthogonal diagonal directions (squared coords 1/2,1/2)
    # belong to K, and K is a proper subset of the disk.
    assert 2*F(1, 2)+F(1, 2) <= F(41, 25) < 2
    # All three facets have distinct unit normals; the open K gap
    # has projective angle < pi/2 because cos^2(half gap) > 1/2.
    assert all(abs(dot(u, v)) < 1 for u, v in combinations((e, n, f), 2))
    assert a[0]**2 > F(1, 2) and dot(e, f) == 0
    sx, sy = F(21, 20), F(19, 20)
    assert sx**2*F(41, 50) == F(18081, 20000) < 1
    assert sy < 1
    assert sx**2*n[0]**2+sy**2*n[1]**2 == F(9745, 10000) < 1
    for u in a, c:
        assert sx*u[0]**2+sy*u[1]**2 == F(507, 500)
    q = blend(F(7, 32), proj(a), proj(c))
    assert q == blend(F(9, 16), proj(e), proj(n))
    assert q == (F(16, 25), F(27, 100), F(9, 25))
    assert F(507, 500)**2 > 1
    print("rational body certificate: PASS")
    print("Q upper triangle:", *q)
    print("lower trace bound:", F(507, 500)**2, "> 1 (upper bound)")


def point(t):
    # Rational stereographic parametrization of the trace-one circle
    # in its affine coordinates. Rational t increases CCW from (-1,0)
    # around the circle, with that point omitted.
    return (1-t*t)/(1+t*t), 2*t/(1+t*t)


def chords():
    points = [point(F(i, 3)) for i in range(-9, 10)]
    assert len(set(points)) == len(points)
    assert all(dot(p, p) == 1 for p in points)
    checks = 0
    # In each tuple, the first chord joins a,c and the second b,d.
    # The samples from the complementary closed arcs of the two gaps
    # are their admissible finite contact sets.
    for i, j, k, l in combinations(range(len(points)), 4):
        a, b, c, d = (points[x] for x in (i, j, k, l))
        v, w = sub(c, a), sub(d, b)
        denom = det(v, w)
        assert denom != 0
        t = det(sub(b, a), w)/denom
        s = det(sub(b, a), v)/denom
        assert 0 < t < 1 and 0 < s < 1
        q = blend(t, a, c)
        assert q == blend(s, b, d)
        assert dot(q, q) < 1
        # Choose signs so both affine chord functions are positive
        # on the open gap and nonpositive on its complement.
        sign_a = 1 if det(v, sub(b, a)) > 0 else -1
        sign_b = 1 if det(w, sub(c, b)) > 0 else -1

        def la(p):
            return sign_a*det(v, sub(p, a))

        def lb(p):
            return sign_b*det(w, sub(p, b))

        A = {p for z, p in enumerate(points) if not i < z < k}
        B = {p for z, p in enumerate(points) if not j < z < l}
        assert all(la(p) <= 0 for p in A)
        assert all(lb(p) <= 0 for p in B)
        assert la(q) == lb(q) == 0
        common = A & B
        assert all(la(p)+lb(p) < 0 for p in common)
        delta = min(-(la(p)+lb(p)) for p in common)/2 if common else F(1)
        assert delta > 0
        ell = lambda p: la(p)+lb(p)+delta
        assert ell(q) > 0 and all(ell(p) < 0 for p in common)
        # Any affine function on the trace-one plane is a trace
        # against a symmetric matrix. Obtain its coefficients exactly.
        c0 = ell((F(0), F(0)))
        c1 = ell((F(1), F(0)))-c0
        c2 = ell((F(0), F(1)))-c0
        M = c0+c1, c2, c0-c1

        def trace_product(p):
            x, y = p
            P = (1+x)/2, y/2, (1-x)/2
            return M[0]*P[0]+2*M[1]*P[1]+M[2]*P[2]

        assert trace_product(q) == ell(q)
        assert all(trace_product(p) == ell(p) for p in common)
        checks += 1
    print("rational circle points:", len(points))
    print("interlacing chord pairs and exact separators:", checks, "PASS")


if __name__ == "__main__":
    witness()
    chords()
