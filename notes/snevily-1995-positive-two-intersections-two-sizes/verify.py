#!/usr/bin/env python3
"""Finite exact regression tests for the two-size proof.

No external packages, solver or numerical tolerance. These tests are
not a proof of the conjecture and are not a search for all families.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import comb, isqrt


def poly_q(z, a, b):
    return (z-a)*(z-b)


def mixed_family(n, h):
    """Actual L={1,2}, K={3,3+h} families with a shared point 0."""
    petal = h+2
    assert n >= 2*petal+1
    petals = [frozenset(range(1, 1+petal)),
              frozenset(range(1+petal, 1+2*petal))]
    large = [t | {0} for t in petals]
    small = [
        frozenset((0, i, j))
        for i, j in combinations(range(1, n), 2)
        if not any({i, j} <= t for t in petals)
    ]
    return small + large


def check_projection():
    family_count = evaluations = pair_checks = indicator_checks = 0
    for h in range(1, 5):
        k, l = 3, 3+h
        for n in range(2*(h+2)+1, 2*(h+2)+7):
            fam = mixed_family(n, h)
            assert len(fam) == comb(n-1, 2)-2*comb(h+2, 2)+2
            assert {len(x) for x in fam} == {k, l}
            for F, G in combinations(fam, 2):
                assert len(F & G) in (1, 2)
                assert not F <= G and not G <= F
                pair_checks += 1
            for v in range(n):
                ordered = sorted(fam, key=lambda F: v not in F)
                projected = [F-{v} for F in ordered]
                assert len(set(projected)) == len(fam)
                for i, F in enumerate(ordered):
                    for j, P in enumerate(projected):
                        val = poly_q(len(F & (P | {v})), 1, 2)
                        if i == j:
                            assert val == poly_q(len(F), 1, 2)
                        elif v not in F or v in ordered[j]:
                            assert val == 0
                        else:
                            assert i < j
                        evaluations += 1
                for G, P in zip(ordered, projected):
                    t = len(P)
                    z = (t-k+1)*(t-l+1)
                    if h == 1:
                        assert Q(z, 2) == int(len(G) == l and v not in G)
                    elif v in G:
                        assert z == 0
                    else:
                        assert z == (1-h if len(G) == k else 1+h)
                    indicator_checks += 1
            family_count += 1
    return family_count, pair_checks, evaluations, indicator_checks


def check_coefficients():
    # Subtotals of squarefree monomials when t coordinates are one.
    tests = 0
    for k in range(3, 10):
        for a, b in combinations(range(1, k), 2):
            c = a+b-1
            for l in range(k+1, k+6):
                for t in range(l+2):
                    assert poly_q(t, a, b) == a*b-c*t+2*comb(t, 2)
                    assert (t-k+1)*(t-l+1) == (
                        (k-1)*(l-1)+(3-k-l)*t+2*comb(t, 2))
                    if l == k+1:
                        assert Q((t-k+1)*(t-k), 2) == (
                            comb(k, 2)-(k-1)*t+comb(t, 2))
                    tests += 2+int(l == k+1)
    return tests


def check_adjacent_parameters(limit=500):
    tests, integral_cases, obstruction_cases = 0, 0, 0
    examples = []
    for n in range(6, limit+1):
        for k in range(3, n-2):
            tests += 1
            B = Q(n*(n-k), 2)
            A = Q(n*(k-1), 2)+1
            assert A+B == comb(n, 2)+1
            b_missing = comb(n-k, 2)
            assert B*(n-k-1) == n*b_missing
            lam1 = B*(k+1)/n
            lam2 = B*k*(k+1)/(n*(n-1))
            D = Q(k*(k+1)*(n-k)*(n-k-1), (n-1)*(n-2))
            assert (n-k-1)*lam2 == (n-2)*D/2
            c = Q(2*k*(k-1), n-2)
            ab = Q(k*k*(k*k-1), (n-1)*(n-2))
            assert c*(lam1-lam2) == D*(k-1)
            assert ab*b_missing == D*comb(k, 2)
            gap2 = (c+1)**2-4*ab
            rhs = Q(4*k*(k-1)*(n-k-1)*(n-k-2), (n-2)**2*(n-1))
            assert gap2-1 == rhs > 0
            # Retain parameters whose c, ab and roots are integers and
            # meet the exact allowed-intersection constraints.
            if any(x.denominator != 1 for x in (c, ab, gap2)):
                continue
            gap = isqrt(gap2.numerator)
            if gap*gap != gap2 or (int(c)+1-gap) % 2:
                continue
            a = (int(c)+1-gap)//2
            b = a+gap
            if not 0 < a < b < k:
                continue
            integral_cases += 1
            assert a+b-1 == c and a*b == ab
            assert (k+1-a)*(k+1-b) == D
            assert b-a >= 2 and k >= 4
            if (n, k, a, b) == (22, 6, 1, 3):
                assert (A, B, D, c, lam2) == (56, 176, 24, 3, 16)
            assert A > n+1 and B > n+1
            # Lemma 2 would force divisibility of both consecutive
            # integers by the same gap, which is at least two.
            assert (k-a) % gap or (k+1-a) % gap
            obstruction_cases += 1
            examples.append((n, k, a, b))
    assert (22, 6, 1, 3) in examples
    assert integral_cases == obstruction_cases
    return tests, integral_cases, obstruction_cases, examples


def check_nonadjacent_parameters(limit=75):
    pairs = inequalities = 0
    for n in range(6, limit+1):
        m = comb(n, 2)+1
        for k in range(3, n-2):
            for l in range(k+2, n):
                h, x, y = l-k, n-k, n-l
                T = x+y-1
                M = Q(y*((h+1)*m-n*x), h*T)
                N = Q(x*(n*y+(h-1)*m), h*T)
                assert M > 0 and N > 0
                assert M+N == m
                assert (1-h)*x*M+(1+h)*y*N == n*x*y
                P = (h+1)*m-n*x+T
                R = (h-1)*m+n*y-T
                assert P-(h-1)*m == n*(k-1)+x+y+1 > 0
                assert R-(h-1)*m == (n-2)*y-h+1 >= k > 0
                assert y+h*M == Q(y*P, T)
                assert h*N-x == Q(x*R, T)

                # For arbitrary test c, impose cross moment Z(k,l)=0.
                # These identities are algebraic, not assumed existence
                # of an equality family.
                c = Q(2*k*(k-1), n-2)
                U = Q(k*l, n)
                V = Q((k-1)*(l-1), n-1)
                ab = U*(c-V)
                def z(i, j):
                    return Q(i*(i-1)*j*(j-1), n*(n-1))-c*Q(i*j, n)+ab
                dk, dl = k*(k-1)-c*k+ab, l*(l-1)-c*l+ab
                assert z(k, l) == 0
                assert z(k, k) == Q(h*k, n)*(c-Q((k-1)*(k+l-1), n-1))
                assert z(l, l) == Q(h*l, n)*(Q((l-1)*(k+l-1), n-1)-c)
                assert dk == Q(k*y, n)*(Q((k-1)*(n+l-1), n-1)-c)
                assert dl == Q(l*x, n)*(Q((l-1)*(n+k-1), n-1)-c)
                assert 1+V-U == Q(x*y, n*(n-1))
                assert (c+1)**2-4*ab == (c+1-2*U)**2+4*U*Q(x*y, n*(n-1))
                c_from_k = Q(k-1, n-1)*(k+l-1+Q(x*y, y+h*M))
                c_from_l = Q(l-1, n-1)*(k+l-1-Q(x*y, h*N-x))
                ab_k = U*(c_from_k-V)
                ab_l = U*(c_from_l-V)
                assert k*(k-1)-c_from_k*k+ab_k == M*Q(h*k, n)*(
                    c_from_k-Q((k-1)*(k+l-1), n-1))
                assert l*(l-1)-c_from_l*l+ab_l == N*Q(h*l, n)*(
                    Q((l-1)*(k+l-1), n-1)-c_from_l)
                rhs = T*(Q(x*(k-1), P)+Q(y*(l-1), R))
                assert (c_from_k-c_from_l)*(n-1) == rhs-h*(k+l-1)
                if h >= 3:
                    assert rhs < Q(4*(k+l-2), h-1) < h*(k+l-1)
                    inequalities += 1
                pairs += 1
    return pairs, inequalities


class Poly:
    """Sparse exact Z[k,y] polynomials for the three expansion checks."""
    def __init__(self, terms):
        if isinstance(terms, int):
            terms = {(0, 0): terms}
        self.terms = {e: v for e, v in terms.items() if v}

    @staticmethod
    def cast(other):
        return other if isinstance(other, Poly) else Poly(other)

    def __add__(self, other):
        other = self.cast(other)
        terms = self.terms.copy()
        for e, v in other.terms.items():
            terms[e] = terms.get(e, 0)+v
        return Poly(terms)

    __radd__ = __add__

    def __neg__(self):
        return Poly({e: -v for e, v in self.terms.items()})

    def __sub__(self, other):
        return self + (-self.cast(other))

    def __rsub__(self, other):
        return self.cast(other) + (-self)

    def __mul__(self, other):
        other = self.cast(other)
        terms = {}
        for (i, j), a in self.terms.items():
            for (r, s), b in other.terms.items():
                e = (i+r, j+s)
                terms[e] = terms.get(e, 0)+a*b
        return Poly(terms)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        assert isinstance(exponent, int) and exponent >= 0
        ans = Poly(1)
        for _ in range(exponent):
            ans *= self
        return ans

    def __eq__(self, other):
        return self.terms == self.cast(other).terms


def q_cubic(k, y):
    return ((7-2*k)*y**3+(18*k*k+15*k+21)*y*y+
            (26*k**3+49*k*k+54*k+22)*y+
            6*k**4+25*k**3+41*k*k+38*k+16)


def check_h2_certificate():
    k, y = Poly({(1, 0): 1}), Poly({(0, 1): 1})
    P2 = 3*k*k+4*k*y+5*k+y*y+5*y+6
    R2 = k*k+4*k*y+3*k+3*y*y+3*y+2
    # Twice P and R: clear all fractions before multiplication.
    assert ((2*k+1)*P2*R2-(2*y+1)*((y+2)*(k-1)*R2+y*(k+1)*P2)
            == (k+y+1)*q_cubic(k, y))
    assert q_cubic(k, 9*k) == 240*k**4+6784*k**3+2228*k*k+236*k+16
    u = k
    assert q_cubic(u+20, 13*(u+20)) == (
        -1008*u**4-62064*u**3-1300348*u*u-9792796*u-10948704)

    certificate = [
        (4, 376, 24264, -120450),
        (5, 190, 47436, -66384),
        (6, 161, 66416, -71936),
        (7, 154, 169878, -8208),
        (8, 155, 209580, -24264),
        (9, 160, 72630, -235936),
        (10, 166, 159216, -234150),
        (11, 173, 332040, -161106),
        (12, 181, 400242, -213304),
        (13, 190, 90660, -670464),
        (14, 198, 847032, -61266),
        (15, 208, 3360, -1105192),
        (16, 217, 349194, -960840),
        (17, 226, 1046652, -484464),
        (18, 236, 399296, -1402136),
        (19, 245, 1771560, -295746),
    ]
    assert [row[0] for row in certificate] == list(range(4,20))
    for k, t, a, b in certificate:
        assert q_cubic(k, t) == a > 0
        assert q_cubic(k, t+1) == b < 0
    return len(certificate)


def main():
    f, pairs, ev, ind = check_projection()
    coeff = check_coefficients()
    test, integ, obs, examples = check_adjacent_parameters()
    nonadj, inequalities = check_nonadjacent_parameters()
    brackets = check_h2_certificate()
    print(f"Actual mixed-size families: {f}; distinct-member intersections: {pairs}; projected evaluations: {ev}; projected-size indicators: {ind}")
    print(f"Exact reduced-polynomial subtotals: {coeff}")
    print(f"Adjacent numerical (n,k) pairs (6 <= n <= 500, 3 <= k <= n-3): {test}")
    print(f"Integral positive-intersection candidates: {integ}; eigenvalue divisibility obstructions: {obs}")
    print("First integral candidate (n,k,a,b):", examples[0])
    print(f"Nonadjacent numerical (n,k,l) triples (n <= 75): {nonadj}; h >= 3 strict inequalities: {inequalities}")
    print(f"Difference-two certificate: 3 polynomial identities; {brackets} exact integer root brackets")
    print("All tests passed. Finite regression checks and explicit arithmetic certificate only.")


if __name__ == "__main__":
    main()
