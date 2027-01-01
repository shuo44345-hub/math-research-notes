"""Exact finite checks of auxiliary identities, not a decomposition search."""
from itertools import combinations, product
from math import comb, isqrt, prod


def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p) + 1))


def lucas(n, k, p):
    out = 1
    while n or k:
        x, y = n % p, k % p
        if y > x:
            return 0
        out = out * comb(x, y) % p
        n, k = n // p, k // p
    return out


def size_arithmetic():
    digit_cases = moment_cases = divisor_cases = 0
    for p in filter(prime, range(11, 300)):
        h = (p - 1) // 2
        D = (p * p - 1) // 2
        assert D == 2*h*(h+1) == h*p+h
        assert D > (h+2)**2
        for k in range(2, p+2):
            z = lucas(D+k-1, D, p)
            assert z == comb(D+k-1, D) % p
            assert (z == 0) == (h+2 <= k <= p)
            if h+2 <= k <= p:
                r = k-h-2
                assert D+k-1 == (h+1)*p+r
                assert r+h+1 == k-1
            digit_cases += 1
        assert lucas(D+p, D, p) == h+1
        for a in range(2, h+1):
            for t in range(2, a+1):
                left = prod(h-j for j in range(1, t)) % p
                right = prod(a+j for j in range(1, t)) % p
                if a == h:
                    assert left != right
                if t == 2:
                    assert (left == right) == (a == h-2)
                if t == 3:
                    assert (left == right) == (a == h-3)
                moment_cases += 1
            if D % a == 0 and a < h:
                j = h-a
                assert 2*j*(j+1) % a == 0
                assert 2*j*j+3*j >= h
                b = D//a
                assert b >= p+1
                if a == h-2:
                    assert 12 % a == 0
                if a == h-3:
                    assert 24 % a == 0
                if p >= 59:
                    assert a not in (h-2, h-3)
                divisor_cases += 1
    return digit_cases, moment_cases, divisor_cases


class Field:
    """Pairs a+bs, where s^2 is the first nonsquare in F_p."""
    def __init__(self, p):
        self.p = p
        self.nu = next(i for i in range(2, p)
                       if pow(i, (p-1)//2, p) == p-1)
        self.zero = (0, 0)
        self.one = (1, 0)

    def add(self, z, w):
        return ((z[0]+w[0]) % self.p, (z[1]+w[1]) % self.p)

    def sub(self, z, w):
        return ((z[0]-w[0]) % self.p, (z[1]-w[1]) % self.p)

    def mul(self, z, w):
        a, b = z
        c, d = w
        return ((a*c+self.nu*b*d) % self.p, (a*d+b*c) % self.p)

    def power(self, z, k):
        result = self.one
        while k:
            if k & 1:
                result = self.mul(result, z)
            z = self.mul(z, z)
            k //= 2
        return result

    def total(self, terms):
        result = self.zero
        for z in terms:
            result = self.add(result, z)
        return result

    def multiply(self, terms):
        result = self.one
        for z in terms:
            result = self.mul(result, z)
        return result

    def weight(self, C, x):
        d = self.multiply(self.sub(x, y) for y in C if y != x)
        assert d != self.zero
        return self.power(d, self.p*self.p-2)

    def points_on_line(self, v, w, y):
        return [self.add(self.mul((x, 0), v), self.mul((y, 0), w))
                for x in range(self.p)]


def geometry():
    fibres = scaling = cyclotomic = 0
    for p in (3, 5, 7, 11, 13, 17, 19, 23, 29):
        F = Field(p)
        h = (p-1)//2
        all_points = list(product(range(p), repeat=2))
        H = {F.mul(z, z) for z in all_points if z != F.zero}
        assert len(H) == 2*h*(h+1)
        dirs = [(1, j) for j in range(p)] + [(0, 1)]
        assert sum(v in H for v in dirs) == h+1
        for v in dirs:
            w = (0, 1) if v[0] == 1 else (1, 0)
            rows = []
            for y in range(p):
                rows.append({x for x, z in
                             enumerate(F.points_on_line(v, w, y)) if z in H})
                expect = ((p-1 if v in H else 0) if y == 0
                          else (h if v in H else h+1))
                assert len(rows[-1]) == expect
                fibres += 1
            for y in range(1, p):
                assert rows[y] == {y*x % p for x in rows[1]}
                scaling += 1
            # Each projected counting polynomial modulo Phi_p(X)
            # has this constant at every nonzero character.
            residues = [len(R)-len(rows[-1]) for R in rows[:-1]]
            assert residues == [h if v in H else -(h+1)] + [0]*(p-2)
            cyclotomic += 1
    # Parseval's necessary numerical inequality is incompatible with the
    # slice size for any nontrivial collinear summand.
    for p in filter(prime, range(5, 300)):
        for a in range(2, p+1):
            assert a*p > (a+1)*((p+1)//2)
    return fibres, scaling, cyclotomic


def interpolation():
    rectangular = splits = homogeneous = 0
    for p in (5, 7, 11, 13, 17):
        F = Field(p)
        h = (p-1)//2
        # Collinear sets on directions v with v^(p-1)=1. They meet the
        # rectangular identity, independent of any putative decomposition.
        for k in range(h+3, p+1):
            C = [(i, 0) for i in range(k)]
            W = {x: F.weight(C, x) for x in C}
            r = k-h-2
            for i in range(r+1):
                for j in range(h+2):
                    val = F.total(F.mul(W[x], F.power(x, i+p*j))
                                  for x in C)
                    assert val == (F.one if (i, j) == (r, h+1)
                                   else F.zero)
                    rectangular += 1
            # All splits for a fixed root x0, and also the polynomial
            # evaluation on every root of the line example.
            x0 = C[0]
            for Jt in combinations(C[1:], h+1):
                J = set(Jt)
                val = F.zero
                for x in C:
                    factors = [F.sub(x, y) if y not in J else
                               F.power(F.sub(x, y), p)
                               for y in C if y != x0]
                    val = F.add(val, F.mul(W[x], F.multiply(factors)))
                assert val == F.one
                splits += 1
        # Noncollinear set: check the barycentric/complete homogeneous
        # identity, which does not assume the rectangle vanishes.
        C = [(0, 0), (1, 0), (0, 1), (2, 1)]
        W = {x: F.weight(C, x) for x in C}
        for j in range(len(C)-1):
            assert F.total(F.mul(W[x], F.power(x, j)) for x in C) == F.zero
        hh = [F.one] + [F.zero]*9
        for x in C:
            for j in range(1, len(hh)):
                hh[j] = F.add(hh[j], F.mul(x, hh[j-1]))
        for j, target in enumerate(hh):
            assert F.total(F.mul(W[x], F.power(x, len(C)-1+j))
                           for x in C) == target
            homogeneous += 1
    return rectangular, splits, homogeneous


if __name__ == "__main__":
    digits, moments, divisors = size_arithmetic()
    print(f"binomial digit checks: {digits}")
    print(f"size and moment congruence checks: {moments}")
    print(f"divisor and sharp gap checks: {divisors}")
    fibres, scaling, cyclotomic = geometry()
    print(f"line fibres: {fibres}; nonzero scaling checks: {scaling}")
    print(f"projected cyclotomic polynomial checks: {cyclotomic}")
    rectangular, splits, homogeneous = interpolation()
    print(f"rectangular moments: {rectangular}; split evaluations: {splits}")
    print(f"complete homogeneous interpolation checks: {homogeneous}")
    print("PASS (exact finite identity checks; no decomposition classification)")
