#!/usr/bin/env python3
"""Exact polynomial and illustrative finite-field checks; Python stdlib only."""
from itertools import permutations, product

ZERO = (0, 0, 0, 0)


class Poly:
    """Sparse polynomial in four variables over F_p."""
    def __init__(self, p, terms=None):
        self.p = p
        self.a = {m: c % p for m, c in (terms or {}).items() if c % p}

    def coerce(self, other):
        if isinstance(other, Poly):
            assert self.p == other.p
            return other
        return Poly(self.p, {ZERO: other})

    def __add__(self, other):
        other = self.coerce(other)
        out = self.a.copy()
        for m, c in other.a.items():
            out[m] = out.get(m, 0) + c
        return Poly(self.p, out)

    __radd__ = __add__

    def __neg__(self):
        return Poly(self.p, {m: -c for m, c in self.a.items()})

    def __sub__(self, other):
        return self + (-self.coerce(other))

    def __rsub__(self, other):
        return self.coerce(other) + (-self)

    def __mul__(self, other):
        other = self.coerce(other)
        out = {}
        for m, c in self.a.items():
            for n, d in other.a.items():
                e = tuple(i+j for i, j in zip(m, n))
                out[e] = out.get(e, 0) + c*d
        return Poly(self.p, out)

    __rmul__ = __mul__

    def __pow__(self, n):
        assert n >= 0
        out = self.coerce(1)
        for _ in range(n):
            out *= self
        return out

    def __eq__(self, other):
        return self.a == self.coerce(other).a

    def diff(self, i):
        out = {}
        for m, c in self.a.items():
            if m[i]:
                e = list(m)
                e[i] -= 1
                out[tuple(e)] = m[i]*c
        return Poly(self.p, out)

    def sub(self, args):
        args = tuple(self.coerce(a) for a in args)
        out = self.coerce(0)
        for m, c in self.a.items():
            term = self.coerce(c)
            for a, k in zip(args, m):
                term *= a**k
            out += term
        return out

    def val(self, args):
        out = 0
        for m, c in self.a.items():
            for a, k in zip(args, m):
                c = c*pow(a, k, self.p) % self.p
            out += c
        return out % self.p


def var(p, i):
    m = [0]*4
    m[i] = 1
    return Poly(p, {tuple(m): 1})


def determinant(rows):
    size = len(rows)
    ans = rows[0][0].coerce(0)
    for perm in permutations(range(size)):
        sign = (-1)**sum(perm[i] > perm[j]
                         for i in range(size) for j in range(i+1, size))
        term = ans.coerce(sign)
        for i, j in enumerate(perm):
            term *= rows[i][j]
        ans += term
    return ans


def field_checks(p):
    x, y, z, w = tuple(var(p, i) for i in range(4))
    coords = (x, y, z, w)
    t = x
    c = (1, t, t**2, t**3)
    one = x.coerce(1)
    zero = x.coerce(0)
    q1, q2, q3 = x*z-y*y, x*w-y*z, y*w-z*z

    def grad(f):
        return tuple(f.diff(i) for i in range(4))

    def D(f):
        return sum(a**p*b for a, b in zip(coords, grad(f)))

    assert all(q.sub(c) == 0 for q in (q1, q2, q3))
    T = t**p
    d = T-t
    for q, want in zip((q1, q2, q3), (d*d, d*d*(T+t), d*d*t*T)):
        assert D(q).sub(c) == want
    mat = ((one,T,T*T,T**3), (one,t,t*t,t**3),
           (zero,one,2*t,3*t*t), (zero,zero,one,3*t))
    det = determinant(mat)
    assert det == -d**3 and det != 0

    if p == 5:
        f = x*x*q2-(z*w+x*y)*q1
        A = x**3-x*z*z+y*y*z
        B = x*y*(y*y-2*x*z)
        assert f == A*w+B
        assert grad(A) == (3*x*x-z*z, 2*y*z, -2*x*z+y*y, zero)
        assert f.diff(3) == A
        witness = (1,t,0,-t**3)
        h_expected = -t**15-2*t**7-2*t**3
        grad_c = (-t**7,2*t**6+t*t,-t**5-2*t,one)
    else:
        assert p == 7
        f = x*y*q1+(w*w-x*x)*q2-z*w*q3
        assert f == -x**3*w+2*x*x*y*z-x*y**3+x*w**3-2*y*z*w*w+z**3*w
        assert grad(f) == (-3*x*x*w+4*x*y*z-y**3+w**3,
                           2*z*(x*x-w*w)-3*x*y*y,
                           2*y*(x*x-w*w)+3*z*z*w,
                           -x**3+3*x*w*w-4*y*z*w+z**3)
        witness = (1,t,4*t*t,0)
        h_expected = t**15-2*t**9+t**3
        assert h_expected == t**3*(t**6-1)**2
        grad_c = (t**9,-2*t**8-t*t,t**7+2*t,-one)
        k = 3*(1-t)
        P = t*t-3*t-4*k*k+k**3
        R = -t+3*t*t+4*t*k*k+k**3
        assert P == t**3-3*t*t+2*t-2
        assert R == 2*t**3-2*t*t+3*t-1
        assert (-2*t*t+3*t+3)*P+t*t*R == 1

    h = D(f)
    assert all(sum(m) == 4 for m in f.a)
    assert f.sub(c) == 0 and h.sub(c) == 0
    assert f.sub(witness) == 0 and h.sub(witness) == h_expected != 0
    actual = tuple(g.sub(c) for g in grad(f))
    assert actual == grad_c
    ratio = actual[2] * (1 if p == 5 else -1)
    assert ratio == -t**p-2*t and ratio.diff(0) == -2

    # Illustrative enumeration over the prime field only.
    # This does not establish geometric smoothness or normality.
    pts = surf = sing = twisted = 0
    gs = grad(f)
    for i in range(4):
        for tail in product(range(p), repeat=3-i):
            point = (0,)*i+(1,)+tail
            pts += 1
            if all(q.val(point) == 0 for q in (q1,q2,q3)):
                twisted += 1
                assert f.val(point) == h.val(point) == 0
            if f.val(point) == 0:
                surf += 1
                assert h.val(point) == 0
                sing += all(g.val(point) == 0 for g in gs)
    assert pts == 1+p+p*p+p**3
    assert twisted == p+1
    if p == 7:
        assert sing == 0
    return pts, surf, sing, twisted


if __name__ == "__main__":
    for p in (5, 7):
        pts, surf, sing, twisted = field_checks(p)
        print(f"F{p}: exact polynomial identities, determinant, and Gauss ratio PASS")
        print(f"F{p}: projective points {pts}; surface points {surf}; singular {sing}; twisted cubic {twisted}")
    print("F7: gradient expansion, eliminated polynomials, and Bezout identity PASS")
    print("Finite enumerations are illustrative; geometry over the algebraic closure is proved in the text.")
