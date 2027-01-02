#!/usr/bin/env python3
"""Exact coefficient and arithmetic checks. Not a search for large codes."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb, prod
from random import Random


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def goal(n):
    return 1 + choose(n, 2) + choose(n, 4)


def conv(n, h, g):
    """Walsh coefficient at each possible cardinality of a symmetric difference."""
    def at(a, j):
        return a[j] if 0 <= j < len(a) else 0
    return [sum(choose(k, j) * choose(n-k, l) *
                at(h, j+l) * at(g, k-j+l)
                for j in range(k+1) for l in range(n-k+1))
            for k in range(len(h)+len(g)-1)]


def annihilator(n, roots):
    h = [1]
    for b in roots:
        h = conv(n, h, [-b, 1])
    return h


def params(N, beta):
    assert len(set(beta)) == 4 and sum(beta) == 0
    assert all((N-b) % 4 == 0 and 0 < (N-b)//2 < N for b in beta)
    S = sum(b*b for b in beta)
    E = sum(prod(t) for t in combinations(beta, 3))
    A = 3*N*N-2*N-N*S//2+prod(beta)
    C = 12*N-16-S
    assert S % 2 == 0 and C % 8 == 0
    return A, C, E


def reflected(N, A, C, E):
    return [A*A+choose(N, 2)*C*C+576*choose(N, 4)-N*E*E, 0,
            2*A*C+2*(N-2)*C*C+24*(N-2)*(N-3)*C
            +192*(N-2)*(N-3)*(N-4)-2*E*E, 0,
            48*A+6*C*C+192*(N-4)*C+1728*(N-4)*(N-5), 0,
            720*(C+16*(N-6)), 0, 40320]


def symmetric_product(N, A, C):
    return [576*choose(N, 4)-C*N*choose(N, 2), 0,
            -N*A-2*N*(N-2)*C+12*(N-2)*(N-3)*(C-N)
            +192*(N-2)*(N-3)*(N-4), 0,
            24*A-6*N*C+96*(N-4)*(C-N)+1728*(N-4)*(N-5), 0,
            360*(C-N+32*(N-6)), 0, 40320]


def quadratic(N, A, C, mu):
    return [N*(N-1)*C+mu*A, 0,
            2*A+(4*N-8+mu)*C+24*(N-2)*(N-3), 0,
            12*C+24*(8*N-32+mu), 0, 720]


rng = Random(20270102)
count = 0
for _ in range(350):
    N = rng.randrange(24, 110)
    a = [rng.randrange(-3, 4)*4 + (N % 4) for _ in range(3)]
    beta = a + [-sum(a)]
    if len(set(beta)) < 4 or any(not 0 < (N-b)//2 < N for b in beta):
        continue
    A, C, E = params(N, beta)
    hn = [A-E, C-E, C, 24, 24]
    hN = [A, -E, C, 0, 24]
    assert annihilator(N-1, [b-1 for b in beta]) == hn
    assert annihilator(N, beta) == hN
    assert conv(N, hN, [A, E, C, 0, 24]) == reflected(N, A, C, E)
    assert conv(N, [A, 0, C, 0, 24], [0, 0, -N, 0, 24]) == symmetric_product(N, A, C)
    mu = rng.randrange(-N, N+1)
    assert conv(N, [A, 0, C, 0, 24], [mu, 0, 2]) == quadratic(N, A, C, mu)
    n = N-1
    padded = hn+[0, 0]
    twist = [(n-k)*padded[k+1]+k*padded[k-1] for k in (1, 3, 5)]
    assert [n*hn[1]-twist[0], n*hn[3]-twist[1], twist[2]] == [
        n*hn[1]-hn[0]-(n-1)*hn[2], 3*(24-hn[2]), 120]
    count += 1
print("Walsh expansions, convolution and twist bookkeeping:", count)

# Check the reduced bilinear identity used in the compatible-map argument.
# The reduction uses a vector in the evaluation kernel; the arrays here only
# verify the ensuing algebraic symmetry, not that arbitrary arrays are such vectors.
n = 8
sets = {k: list(combinations(range(n), k)) for k in (0, 1, 2, 3, 4, 5)}
checks = 0
for _ in range(16):
    A, B, C = rng.randrange(-30, 30), rng.randrange(-30, 30), rng.randrange(32, 100)
    if A == B:
        continue
    D = 24
    delta, kap, h = B-A, B-C, Q(B-D, D-C)
    w0 = 1/Q(delta)+h*kap/Q(delta**2)
    coeff = [A, B, C, D, D, 0]
    a = {s: rng.randrange(-4, 5) for k in (1, 3, 5) for s in sets[k]}
    b = {s: rng.randrange(-4, 5) for k in (1, 3, 5) for s in sets[k]}

    def Ti(i, x):
        out = {}
        for k in (0, 2, 4):
            for s in sets[k]:
                t = tuple(sorted(set(s) ^ {i}))
                out[s] = (coeff[len(t)]-coeff[k])*x[t]
        return out

    def reduced(i, x, z):
        return ((w0*delta-1)*z[()]*x[(i,)]
                +h*sum(z[s]*x[tuple(j for j in s if j != i)]
                       for s in sets[2] if i in s)
                -sum(z[s]*x[tuple(j for j in s if j != i)]
                     for s in sets[4] if i in s))

    for i, j in combinations(range(n), 2):
        assert reduced(i, a, Ti(j, b)) == reduced(j, a, Ti(i, b))
        checks += 1
print("Reduced compatible-map identities:", checks)

# Witness parameter families in the note, and the corresponding LP inequalities.
for k in range(12):
    a = 12600*(k+1)
    N = a*(39*a//10-5)
    b = [-5, -1, 2, 4]
    beta = [a*x for x in b]
    A, C, E = params(N, beta)
    assert (A, C, E) == (-Q(407, 100)*a**4-2*a**3+Q(336, 5)*a*a+10*a,
                         Q(4, 5)*a*a-60*a-16, -18*a**3)
    assert C > 24 and N-1 >= 48 and A-E < 0
    # Classical necessary LRS integrality and magnitude tests.
    m = N//a
    den = [prod(x-y for y in b if y != x) for x in b]
    assert den == [-252, 60, -42, 90] and (m+5) % 1260 == 0
    L = [Q(prod(m-y for y in b if y != x), d) for x, d in zip(b, den)]
    R0 = sum(choose(N-1, j) for j in range(4))
    assert goal(N-1) > 2*R0
    assert 12*Q(39, 10)**3 < min(map(abs, den))**2
    assert all(z.denominator == 1 and
               (abs(z)**2-abs(z))*(2*R0-2) <= R0**2 for z in L)

    a = 100+20*k
    N = 7*a*a//5
    beta = [-3*a+4, -a-4, a, 3*a]
    A, C, E = params(N, beta)
    assert -4*N <= C <= -2*N and E == 32*a*a-64*a
    assert 20*E*E <= N**3
    assert A*A+choose(N, 2)*C*C-N*E*E >= N**4
    g = reflected(N, A, C, E)
    assert min(g) >= 0 and g[0] > 0
    assert prod(N*N-b*b for b in beta) < goal(N-1)*g[0]

    a = 4*(3*k+1)
    N = (10*a*a+8)//6
    beta = [-3*a, -a, a, 3*a]
    A, C, E = params(N, beta)
    assert C == E == 0
    assert 25*A == 6*N*N-66*N+144
    assert A*A < N**4
print("Three explicit distance-parameter families: 12 samples each")

# Arithmetic elimination, including arbitrary (not necessarily integral) t.
count = 0
for u in range(4, 44, 4):
    for v in range(u+4, 48, 4):
        for B0 in range(-492, 21, 4):
            S = u*u+v*v
            if (S+B0) % 6:
                continue
            N = (S+B0)//6
            if N <= v or N % 4:
                continue
            beta = [-v, -u, u, v]
            A, C, E = params(N, beta)
            delta = v*v-u*u
            K = 2*N*N-S
            assert delta**2-12*K == -4*C*N+B0*(B0-12)-4*A
            t = Q(delta**2-12*K, delta)
            assert u**4-10*u*u*v*v+v**4+(36-4*B0+3*t)*u*u+(36-4*B0-3*t)*v*v-2*B0**2 == 0
            L = {b: prod(Q(N-c, b-c) for c in beta if c != b) for b in beta}
            assert L[u]+L[-u] == Q(N*N-v*v, u*u-v*v)
            count += 1
print("Symmetric LRS and plane quartic identities:", count)

for n in range(48, 500):
    assert 4*n+3*choose(n, 3) < choose(n, 4)
for N in (1000, 1001, 1500, 10000, 10**6):
    assert Q(N**4, 1+24*(1-Q(6,N))) < goal(N-1)
    assert Q(N**4, 24+Q(355,N)) < choose(N-1, 4)
print("Exact numerical-inequality illustrations: PASS")
print("All checks passed; the unbounded assertions are proved in the note.")
