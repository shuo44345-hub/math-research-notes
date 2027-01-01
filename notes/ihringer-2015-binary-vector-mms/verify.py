#!/usr/bin/env python3
"""Exact finite regression for the binary-space MMS proof; not a proof."""
from fractions import Fraction as F
from itertools import combinations, product


def gb(n, k):
    if not 0 <= k <= n:
        return 0
    ans = F(1)
    for i in range(k):
        ans *= F((1 << (n-i))-1, (1 << (k-i))-1)
    assert ans.denominator == 1
    return ans.numerator


def rank(xs):
    basis = {}
    for x in xs:
        while x:
            i = x.bit_length()-1
            if i in basis:
                x ^= basis[i]
            else:
                basis[i] = x
                break
    return len(basis)


def char(x, y):
    return -1 if (x & y).bit_count() & 1 else 1


def weights(n, seed):
    N = 1 << n
    a = [((x*x*(seed+1)+13*x+7*seed) % 19)-9 for x in range(1, N)]
    h = [0]+[(N-1)*x-sum(a) for x in a]
    assert sum(h) == 0 and any(h)
    return h


def fourier(h):
    N = len(h)
    return [sum(char(y, x)*h[x] for x in range(N)) for y in range(N)]


def rank_sums(h):
    N = len(h)
    s4 = sum(x**4 for x in h)
    R4 = sum(x*x for x in h)**2
    B = sum(h[x]**2*h[y]*h[x^y] for x in range(N) for y in range(N))
    Q = sum(h[x]*h[y]*h[z]*h[x^y^z]
            for x in range(N) for y in range(N) for z in range(N))
    ft = fourier(h)
    assert sum(t*t for t in ft) == N*sum(x*x for x in h)
    assert N*Q == sum(t**4 for t in ft)
    return (s4, -7*s4+3*R4+6*B, 14*s4-9*R4-18*B+Q,
            -8*s4+6*R4+12*B-Q)


# Directly classify ordered tuples, not the rank formulas in the proof.
tuple_count = profiles = 0
for n in (3, 4, 5):
    N = 1 << n
    hs = [weights(n, seed) for seed in (1, 4)]
    direct = [[0]*5 for _ in hs]
    for x, y, z, t in product(range(1, N), repeat=4):
        j = rank((x, y, z, t))
        for i, h in enumerate(hs):
            direct[i][j] += h[x]*h[y]*h[z]*h[t]
        tuple_count += 1
    for h, a0 in zip(hs, direct):
        assert tuple(a0[1:]) == rank_sums(h)
        profiles += 1


def subspaces(n, k):
    # Choose RREF pivots, then all entries to the right of each pivot
    # in nonpivot columns. Each RREF determines a unique subspace.
    for piv in combinations(range(n), k):
        free = [(i, j) for i, p in enumerate(piv)
                for j in range(p+1, n) if j not in piv]
        for mask in range(1 << len(free)):
            rows = [1 << p for p in piv]
            for b, (i, j) in enumerate(free):
                if mask >> b & 1:
                    rows[i] |= 1 << j
            pts = [0]
            for row in rows:
                pts += [x ^ row for x in pts]
            yield frozenset(pts[1:])


def pj(N, m, j):
    if (1 << j) > m:
        return F(0)
    ans = F(1)
    for i in range(j):
        ans *= F(m-(1 << i), N-(1 << i))
    return ans


samples = conditional_checks = raw_atom_checks = 0
for n, k in ((3, 1), (5, 2), (6, 2), (7, 3)):
    N, m = 1 << n, 1 << k
    S = list(subspaces(n, k))
    assert len(S) == len(set(S)) == gb(n, k)
    assert all(len(U) == m-1 for U in S)
    samples += len(S)
    p, r = F(m-1, N-1), F(N//m-1, N-1)
    pprime, pprimeprime = F(m//2-1, N//2-1), F(m-1, N//2-1)
    p2 = pj(N, m, 2)
    h = weights(n, 6)
    R2 = sum(x*x for x in h)
    values = [sum(h[x] for x in U) for U in S]
    ft = fourier(h)
    assert sum(values) == 0
    assert F(sum(z*z for z in values), len(S)) == (p-p2)*R2
    assert F(sum(z**4 for z in values), len(S)) == sum(
        pj(N, m, j)*a for j, a in enumerate(rank_sums(h), 1))
    # Conditional expectations and variances, including every point
    # and hyperplane. Test raw atom sums, avoiding irrational norms.
    for x in range(1, N):
        Ip = [x in U for U in S]
        Ih = [all(char(x, z) == 1 for z in U) for U in S]
        assert F(sum(Ip), len(S)) == p
        assert F(sum(Ih), len(S)) == r
        for U, yes_p, yes_h in zip(S, Ip, Ih):
            rawp = sum((z == x)*(N-1)-1 for z in U)
            rawh = sum(char(x, z)*(N-1)+1 for z in U)
            assert F(rawp, N-1) == yes_p-p
            assert F(rawh, N-1) == m*(yes_h-r)
            raw_atom_checks += 2
        for inds, target, vmax in (
            (Ip, (1-pprime)*h[x], 2*p*R2),
            (Ih, pprimeprime*F(ft[x], 2), 3*p*R2),
        ):
            z = [v for v, flag in zip(values, inds) if flag]
            E = F(sum(z), len(z))
            var = F(sum(v*v for v in z), len(z))-E*E
            assert E == target and 0 <= var <= vmax
            conditional_checks += 1
    # Representative joint events of each type on the actual spaces.
    I1 = [1 in U for U in S]
    I2 = [2 in U for U in S]
    H1 = [all(char(1, z) == 1 for z in U) for U in S]
    H2 = [all(char(2, z) == 1 for z in U) for U in S]
    joint = lambda A, B: F(sum(a and b for a, b in zip(A, B)), len(S))
    assert joint(I1, I2) == p2
    assert joint(H1, H2) == pj(N, N//m, 2)
    assert joint(I1, H1) == 0
    assert joint(I1, H2) == r*pprimeprime
    # Attaining star example, not a check of the large-k theorem.
    star = [sum((N-2 if x == 1 else -1) for x in U) for U in S]
    assert sum(z >= 0 for z in star) == gb(n-1, k-1)
    assert all((z >= 0) == (1 in U) for z, U in zip(star, S))


def mul(a, b, s, polynomial):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a >> s:
            a ^= polynomial
    return r


# Verify graph partitions using explicit small binary fields
# x^3+x+1 and x^4+x+1. For every nonzero multiplier multiplication
# permutes the field (also checking the required inverse property).
partition_points = 0
for s, k, poly in ((3, 2, 0b1011), (4, 3, 0b10011)):
    for w in range(1, 1 << s):
        assert {mul(t, w, s, poly) for t in range(1 << s)} == set(range(1 << s))
    covered = set()
    for t in range(1 << s):
        graph = {(mul(t, w, s, poly), w) for w in range(1, 1 << k)}
        assert len(graph) == (1 << k)-1 and not covered & graph
        covered |= graph
    assert covered == set(product(range(1 << s), range(1, 1 << k)))
    partition_points += len(covered)

# Bounds used analytically throughout the large-k interval.
# Their monotonic extension is in the proof; these are exact
# rational checks of the base and comparison inequalities.
k = 256
delta, eta = F(1, 100), F(1, 1000)
C, mu = 2**15, 2**9
T = 10**4*(2*k+20)
P = F(1, 2**(k+1))
B = F(1, 2**165)
assert T < 2**23 and T**4*P < B
assert F(2*k+22, 2*k+20)**4 < 2
assert P <= delta**2/90
assert mu**2*B < (delta*eta)**2
assert (3*2**18/delta**2+C**2)*B < F(1, 4)
assert C*B == F(1, 2**150)
assert (3*C**2+4*C**2*mu**2/eta**2)*B < 1
assert F(1, 2**20) < eta**2 and F(5, 4)**4 > 2
assert F(1, 2**15) < delta**2/2
assert F(1, 8)/delta-1 > 1
assert F(1, 2)*F(3, 4)*F(3, 4) == F(9, 32)
assert F(3, 4)+F(9, 32) == F(33, 32)

print(f"rank identities: {tuple_count} ordered nonzero tuples, {profiles} weight profiles")
print(f"Grassmann sampling: {samples} distinct RREF subspaces")
print(f"conditional mean/variance: {conditional_checks} exact cases")
print(f"point/hyperplane raw atom sums: {raw_atom_checks} exact checks")
print(f"partial-spread graph partitions: {partition_points} covered points")
print("explicit cutoff comparisons: PASS (exact rational, analytic monotonic extension)")
print("finite regression only: no enumeration of arbitrary real weights or proof by tests")
