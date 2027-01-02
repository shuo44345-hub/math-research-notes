#!/usr/bin/env python3
"""Exact illustrative checks for the two Jacobi parameter boundaries."""
from fractions import Fraction as F


def coeff(n, a, b):
    """Normalized successive derivatives at 1; no factorial division."""
    c = [F(1)]
    for j in range(1, n + 1):
        c.append(c[-1] * (n-j+1) * (n+a+b+j) / (2*(a+j)))
    return c


def trim(p):
    while p and not p[-1]:
        p.pop()
    return p


def diff(p):
    return [j * p[j] for j in range(1, len(p))]


def rem(p, q):
    p = p[:]
    while len(p) >= len(q):
        j = len(p) - len(q)
        s = p[-1] / q[-1]
        for i, v in enumerate(q):
            p[i+j] -= s * v
        trim(p)
    return p


def sign(x):
    return (x > 0) - (x < 0)


def chain(p, q):
    """Signed Euclidean chain, positive scalar normalization only."""
    s = [p, q]
    while s[-1]:
        r = [-v for v in rem(s[-2], s[-1])]
        if not r:
            break
        scale = abs(r[-1])
        s.append([v / scale for v in r])
    return s


def changes(s):
    s = [v for v in s if v]
    return sum(a != b for a, b in zip(s, s[1:]))


def neg_index(p, q):
    s = chain(p, q)
    assert len(s[-1]) == 1  # no common zero
    left = [sign(v[-1]) * (-1)**(len(v)-1) for v in s]
    at0 = [sign(v[0]) for v in s]
    return changes(left) - changes(at0)


def simple_negative(p):
    assert p[0] > 0 and p[-1] > 0
    assert neg_index(p, diff(p)) == len(p)-1


def direct_power_coeffs(c):
    # Coefficients of |Y(i/y)|^2 and its phase numerator,
    # from i^j (-i)^l products, without the differential recurrence.
    n = len(c)-1
    d = [F(0)]*(n+1)
    e = [F(0)]*(n+1)
    for j in range(n+1):
        for l in range(n+1):
            if (j+l) % 2 == 0:
                k = (j+l)//2
                d[k] += (-1)**(k+j)*c[j]*c[l]
            else:
                k = (j+l+1)//2
                e[k] += l*(-1)**(k+j)*c[j]*c[l]
    e = [a+b for a,b in zip(d,e)]
    return d, e


def check_energy_coeff(n, a):
    # Normalized (1+x)/2 times the normalized degree n-1 polynomial.
    c = coeff(n, a, F(-1))
    v = coeff(n-1, a, F(1)) + [F(0)]
    assert c[0] == v[0] == 1
    for j in range(1, n+1):
        assert c[j] == v[j] + F(j,2)*v[j-1]


def check_phase_coeff(n, b):
    c = coeff(n, F(0), b)
    d,e = direct_power_coeffs(c)
    assert d[0] == e[0] == 1
    for k in range(1,n+1):
        assert d[k]*(4*k*(k+b)) == (
            (2*k+b)*(2*k+b-1)*(n+b+k)*(n+1-k)*d[k-1]
        )
        assert e[k]*(2*k+b) == b*d[k]
        assert d[k] > 0 and d[k]+e[k] > 0
    Q = coeff(n, F(1), b-1)[::2]
    K = F(n+1)*(n+b)/2
    for k,t in enumerate(Q):
        assert t*(1+2*k) == c[2*k]
        o = c[2*k+1] if 2*k+1<=n else 0
        assert K*t == o+(b/2+k)*c[2*k]


def main():
    degree_range = range(4,21)
    energy = [(F(i,8),F(0)) for i in range(1,9)]
    phase = [(F(1),F(i,8)) for i in range(-7,1)]
    pairs = sorted(set(energy+phase))
    ec=pc=dc=0
    for n in degree_range:
        for a,b in energy:
            check_energy_coeff(n,a)
            ec+=1
        for a,b in phase:
            check_phase_coeff(n,b)
            pc+=1
        for a,b in pairs:
            shifted = coeff(n,a,b-1)[::2]
            f,g = coeff(n,a,b)[::2],coeff(n-1,a,b)[::2]
            for p in (shifted,f,g):
                simple_negative(p)
            # With no common root, each real root x of f contributes
            # sign(g(x)/f'(x)) to the Cauchy index of g/f.
            # The maximal index deg f forces all these signs positive,
            # and hence alternating signs of g at consecutive f zeros.
            assert neg_index(f,g) == len(f)-1
            dc+=1
    print("Degrees 4 through 20; exact rational eighth-grid samples.")
    print(f"Singular-weight factorization coefficient checks: {ec}")
    print(f"Phase convolution/recurrence and shifted identity checks: {pc}")
    print(f"Distinct boundary parameter-degree cases: {dc}")
    print(f"Simple-negative-root Sturm checks: {3*dc}")
    print(f"Strict consecutive interlacing signed-chain checks: {dc}")
    print("PASS (illustrative finite checks; all-degree proofs in proof.md)")


if __name__=="__main__":
    main()
