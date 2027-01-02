#!/usr/bin/env python3
"""Exact algebra and rational geometry checks for the half-symmetric note.
No third-party runtime dependencies. The finite tests support, but do not
replace, the analytic proof of the unbounded polygon family.
"""
from fractions import Fraction as F


class Poly:
    """Sparse rational polynomials in three formal variables."""
    def __init__(self, data=0):
        if isinstance(data, Poly):
            self.d = data.d.copy()
        elif isinstance(data, dict):
            self.d = {e: F(c) for e, c in data.items() if c}
        else:
            self.d = {} if not data else {(0, 0, 0): F(data)}

    def __add__(self, other):
        out = self.d.copy()
        for e, c in Poly(other).d.items():
            out[e] = out.get(e, F(0)) + c
        return Poly(out)

    __radd__ = __add__

    def __neg__(self):
        return Poly({e: -c for e, c in self.d.items()})

    def __sub__(self, other):
        return self + (-Poly(other))

    def __rsub__(self, other):
        return Poly(other) - self

    def __mul__(self, other):
        out = {}
        for e, c in self.d.items():
            for f, d in Poly(other).d.items():
                g = tuple(i + j for i, j in zip(e, f))
                out[g] = out.get(g, F(0)) + c * d
        return Poly(out)

    __rmul__ = __mul__

    def __pow__(self, power):
        assert isinstance(power, int) and power >= 0
        result = Poly(1)
        for _ in range(power):
            result *= self
        return result

    def __eq__(self, other):
        return self.d == Poly(other).d


def algebra():
    x, y, z = (Poly({tuple(int(i == j) for i in range(3)): 1})
               for j in range(3))
    q = 1 - x - y - z
    A, B, C = 1 - x, 1 - y, 1 - z
    v1, v2, v3 = (A, C - A), (C - B, B), (-A, B)
    a, b, c = B * (q + 2*y), A * (q + 2*x), C * (q + 2*z)
    assert all(a*v1[i] - b*v2[i] + c*v3[i] == 0 for i in range(2))
    assert b*C + c*A == 2*A*B*C
    assert 4*A*B*C - (a+b+c) == q*q - 4*x*y*z
    # Compact analytic positivity identity, with x the largest coordinate.
    u, v = y, z  # Rename the second and third formal variables.
    q = 1 - x - u
    area_factor = 1 - x*x - u*u + 2*v
    ABC = (1-x) * (1-u+v)
    lhs = area_factor*((2+q)*(q+2*x)+q*q-4*x*v) - 4*ABC*(q+2*x)
    rhs = (2*u*q*((1-u)**2+x*x)
           + 4*v*((1-u)**2+x**3+x*x-x+x*u*u-2*x*v))
    assert lhs == rhs

    def f(u):
        return (1-u)**2+x**3+x*x-x+F(1, 2)*x*u*u
    assert f(2*x) == (3*x-1)*(x*x+2*x-1)
    assert f(1-x) == F(1, 2)*x*(3*x-1)*(x+1)
    print("Exact polynomial identities: relation, support excess, F and endpoints PASS")


def add(p, q):
    return tuple(a+b for a, b in zip(p, q))


def sub(p, q):
    return tuple(a-b for a, b in zip(p, q))


def scale(a, p):
    return tuple(a*x for x in p)


def dot(p, q):
    return sum(a*b for a, b in zip(p, q))


def det(p, q):
    return p[0]*q[1]-p[1]*q[0]


def cw(p):
    return (p[1], -p[0])


def cyc(P):
    return zip(P, P[1:]+P[:1])


def hull(points):
    points = sorted(set(tuple(F(x) for x in p) for p in points))
    def chain(points):
        out = []
        for p in points:
            while len(out) >= 2 and det(sub(out[-1], out[-2]), sub(p, out[-1])) <= 0:
                out.pop()
            out.append(p)
        return out
    return chain(points)[:-1]+chain(points[::-1])[:-1]


def area(P):
    return sum(det(a, b) for a, b in cyc(P))/2


def support(P, n):
    return max(dot(p, n) for p in P)


def forced_polar(Q):
    """P=(Q-Q)^circ/2; intersect adjacent difference-body inequalities."""
    D = hull(sub(a, b) for a in Q for b in Q)
    P = []
    for a, b in cyc(D):
        d = det(a, b)
        assert d > 0
        P.append(((b[1]-a[1])/(2*d), (a[0]-b[0])/(2*d)))
    assert all(dot(p, d) <= F(1, 2) for p in P for d in D)
    return hull(P)


def in_polygon(p, Q):
    return all(det(sub(b, a), sub(p, a)) >= 0 for a, b in cyc(Q))


def strip_lower(x, y, z):
    q = 1-x-y-z
    A, B, C = 1-x, 1-y, 1-z
    L = q+2*max(x, y, z)
    assert min(A, B, C, L) > 0
    return ((2+q)+(q*q-4*x*y*z)/L)/(4*A*B*C)


def strip_regressions():
    tested = 0
    for denominator in range(2, 21):
        for i in range(denominator):
            for j in range(denominator-i+1):
                for k in range(denominator-i-j+1):
                    if max(i, j, k) == denominator:
                        continue
                    x, y, z = (F(t, denominator) for t in (i, j, k))
                    Qarea = (1-x*x-y*y-z*z)/2
                    assert Qarea*strip_lower(x, y, z) >= F(1, 2)
                    tested += 1
    print("Exact strip parameter regressions:", tested)


def example_hexagon():
    Q = hull([(F(9, 10), 0), (1, 0), (1, F(9, 10)),
              (F(9, 10), 1), (0, 1), (0, F(9, 10))])
    P = forced_polar(Q)
    assert area(Q) == F(59, 100)
    assert area(P) == F(3, 4)
    assert area(Q)*area(P) == F(177, 400)
    assert strip_lower(F(1, 11), F(1, 11), F(1, 11)) == F(11, 10)
    bound = strip_lower(F(1, 11), F(1, 11), F(1, 11))*F(100, 121)
    assert bound == F(10, 11) and area(Q)*bound == F(59, 110)
    print("Sixgon area Q, forced P, segment product, mixed product:",
          area(Q), area(P), area(Q)*area(P), area(Q)*bound)
    return Q


def example_pentagon():
    Q = hull([(0, 0), (2, 0), (3, 1), (2, 3), (1, 3)])
    P = forced_polar(Q)
    expected = {(-F(1, 7), -F(1, 14)), (0, -F(1, 6)), (F(1, 8), -F(1, 8)),
                (F(3, 16), -F(1, 16)), (F(1, 7), F(1, 14)), (0, F(1, 6)),
                (-F(1, 8), F(1, 8)), (-F(3, 16), F(1, 16))}
    assert set(P) == expected and area(P) == F(37, 448)
    assert area(Q) == 6
    T = [(0, 0), (0, -F(5, 21)), (F(2, 7), -F(2, 21))]
    q_edges = [sub(b, a) for a, b in cyc(T)]
    Qnormals = [cw(sub(b, a)) for a, b in cyc(Q)]
    for e in q_edges:
        assert any(det(e, n) == 0 and dot(e, n) > 0 for n in Qnormals)
    lengths = [support(Q, e) for e in q_edges]
    assert lengths == [0, 1, 0]
    normals = [(-F(2, 21), -F(1, 7)), (F(15, 112), F(5, 112)),
               (-F(1, 24), F(1, 8))]
    weights = [F(1), F(24, 25), F(4, 5)]
    Pnormals = {cw(sub(b, a)) for a, b in cyc(P)}
    assert all(n in Pnormals for n in normals)
    assert len({min(n, scale(-1, n)) for n in normals}) == len(normals)
    assert all(0 <= w <= 1 for w in weights)
    assert all(sum(w*n[i] for w, n in zip(weights, normals)) == 0 for i in range(2))
    extras = [support(T, n)-support(P, n) for n in normals]
    increment = sum(w*e for w, e in zip(weights, extras))
    assert increment == F(1, 210)
    assert area(Q)*area(P) == F(111, 224)
    assert 2*area(Q)*(area(P)+increment) == F(587, 560)
    print("Pentagon area Q, forced P, segment product, mixed excess, doubled mixed product:",
          area(Q), area(P), area(Q)*area(P), increment, 2*area(Q)*(area(P)+increment))


def corner_family(Q0):
    eps = F(1, 1000)
    ratio = F(249, 250)
    center = (F(3, 4), F(3, 4))
    six = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1)]
    uniform_upper = F(177, 400)/ratio**2
    assert uniform_upper < F(1, 2)
    print("Corner-family uniform exact segment-product upper bound:", uniform_upper)
    for N in [1, 2, 5, 10, 32]:
        chain = []
        for j in range(N+1):
            t = F(j, N)
            chain.append((1-eps*t, eps*(1-t)**2))
        Q = hull([p for p in Q0 if p != (1, 0)]+chain)
        assert len(Q) == 6+N
        assert all(support(Q, n) == support(Q0, n) for n in six)
        assert F(59, 100)-eps**2 <= area(Q) <= F(59, 100)
        assert area(Q) > F(11, 20)
        assert all(in_polygon(add(scale(ratio, p), scale(1-ratio, center)), Q) for p in Q0)
        P = forced_polar(Q)
        assert area(Q)*area(P) <= uniform_upper
        print("  N =", N, "sides =", len(Q), "area Q =", area(Q),
              "segment product below uniform bound: PASS")


def main():
    algebra()
    strip_regressions()
    Q0 = example_hexagon()
    example_pentagon()
    corner_family(Q0)
    print("PASS all exact symbolic and rational checks.")


if __name__ == "__main__":
    main()
