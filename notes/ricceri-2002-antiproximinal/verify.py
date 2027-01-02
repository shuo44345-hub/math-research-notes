"""Finite exact illustrations only; not a proof of the infinite statements."""
from fractions import Fraction as F
from itertools import product


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


def scale(t, x):
    return tuple(t * a for a in x)


def l1(x):
    return sum(map(abs, x))


def lin(f, x):
    return sum(a * b for a, b in zip(f, x))


def support_norm():
    # A is the halfspace f(b)<=0, a=0.  Formula (6).
    f = (2, -1, 3)
    w = (F(1, 2), 0, 0)
    assert lin(f, w) == 1
    def norm(x):
        return abs(lin(f, x)) + l1(sub(x, scale(lin(f, x), w)))
    assert norm(w) == 1
    checked = 0
    for b in product(range(-5, 6), repeat=3):
        if lin(f, b) <= 0:
            assert norm(sub(w, b)) >= norm(w)
            checked += 1
    return checked


def convex_vertices():
    # K the unit l1 ball of R^3, V=span(e1,e2).
    # a_i=e_i, b_i=-e_i, c0=0 in (8).
    # Here delta=1 in the l1 norm on V can be used.
    theta = F(1, 5)
    radius = F(4)
    assert theta * radius / (1 - theta) == 1
    vertices = [(0, 0, 0)]
    for axis in range(3):
        for sign in (-1, 1):
            vertices.append(tuple(sign if j == axis else 0 for j in range(3)))
    vs = [(F(i, 4), F(j, 4), F(0))
          for i, j in product(range(-16, 17), repeat=2)
          if abs(i) + abs(j) <= 16]
    checked = 0
    for k, v in product(vertices, vs):
        assert l1(v) <= radius
        inner = scale(theta / (1 - theta), v)
        assert l1(inner) <= 1
        x = add(k, v)
        mixed = add(scale(theta, k), scale(1 - theta, inner))
        assert mixed == scale(theta, x)
        assert l1(mixed) <= 1
        checked += 1
    return checked


def quotient_core():
    # Finite-coordinate version of the positive sum in (17).
    # Positive p_j,q_j with p_j-q_j=e_j in R^5.
    n = 5
    p, q = [], []
    for j in range(n):
        qj = tuple(F(i+j+1, (i+1)*(j+1)) for i in range(n))
        q.append(qj)
        p.append(add(qj, tuple(int(i == j) for i in range(n))))
    eps = [F(1, 2**(j+1)) / (1+l1(p[j])+l1(q[j])) for j in range(n)]
    v = (F(0),) * n
    for j in range(n):
        v = add(v, scale(eps[j], add(p[j], q[j])))
    for j in range(n):
        for sign in (-1, 1):
            assert min(add(v, scale(sign*eps[j], sub(p[j], q[j])))) >= 0
    checked = 0
    for d in product((-2, -1, 0, 1, 2), repeat=n):
        bound = sum(abs(a)/b for a,b in zip(d, eps))
        t = F(1) / (1+bound)
        for sign in (-1, 1):
            assert t * bound < 1
            assert min(add(v, scale(sign*t, d))) >= 0
            checked += 1
    return checked


def positive_extension():
    # E diagonal in R^2, P positive orthant, f(t,t)=t.
    # The infimum (15) equals max(x1,x2); use g(x)=(x1+x2)/2.
    grid = tuple(F(i, 3) for i in range(-12, 13))
    points = list(product(grid, repeat=2))
    p = lambda x: max(x)
    g = lambda x: (x[0]+x[1])/2
    for x in points:
        majorant = (p(x), p(x))
        assert min(sub(majorant, x)) >= 0
        for t in grid:
            if min(sub((t,t), x)) >= 0:
                assert t >= p(x)
        assert g(x) <= p(x)
        if x[0] == x[1]:
            assert g(x) == p(x) == x[0]
        if min(x) >= 0:
            assert g(x) >= 0 and p(scale(-1,x)) <= 0
    for x,y in product(points, repeat=2):
        assert p(add(x,y)) <= p(x)+p(y)
    return len(points), len(points)**2


if __name__ == "__main__":
    print("Support norm (6), exact rational sample inequalities:", support_norm())
    print("Convex homothety (9), exact rational sample identities:", convex_vertices())
    print("Quotient-core construction (17), signed finite-direction checks:", quotient_core())
    a,b = positive_extension()
    print("Positive extension (15), exact grid points:", a)
    print("Subadditivity of finite illustration of p, exact pairs:", b)
    print("PASS (finite illustrations only; infinite conclusions require the proofs)")
