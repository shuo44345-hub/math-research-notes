#!/usr/bin/env python3
"""Exact finite checks for the quantitative skew-EW determinant gap."""
from fractions import Fraction
from itertools import combinations, product
from math import isqrt
from random import Random


def det(M):
    """Bareiss determinant with exact integer division and row pivoting."""
    A = [list(r) for r in M]
    n = len(A)
    if n == 0:
        return 1
    sign, prev = 1, 1
    for k in range(n - 1):
        if not A[k][k]:
            i = next((i for i in range(k + 1, n) if A[i][k]), None)
            if i is None:
                return 0
            A[k], A[i] = A[i], A[k]
            sign = -sign
        p = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                x = p * A[i][j] - A[i][k] * A[k][j]
                q, r = divmod(x, prev)
                assert r == 0
                A[i][j] = q
            A[i][k] = 0
        prev = p
    return sign * A[-1][-1]


def gram(A):
    return [[sum(x*y for x, y in zip(r, s)) for s in A] for r in A]


def block(A, ids):
    return [[A[i][j] for j in ids] for i in ids]


def profile(n):
    d, a, b = n - 1, n - 3, 2*n - 3
    u4 = a**(n - 2) * b*b
    delta = min(Fraction(4, b*b), Fraction(32, a*a*b),
                Fraction(16, d*d))
    return d, a, b, u4, delta


def is_coherent(B, a):
    if not B:
        return True
    u = [1] + [B[0][i]//2 for i in range(1, len(B))]
    return (all(abs(x) == 1 for x in u) and
            all(B[i][j] == (a if i == j else 0) + 2*u[i]*u[j]
                for i in range(len(B)) for j in range(len(B))))


def check(S):
    n = len(S)
    d, a, b, u4, delta = profile(n)
    assert all(S[i][i] == 0 for i in range(n))
    assert all(S[i][j] == -S[j][i] and abs(S[i][j]) == 1
               for i in range(n) for j in range(i+1, n))
    eta = [(-1)**sum(x == -1 for x in r) for r in S]  # H diagonal +1
    P = [i for i in range(n) if eta[i] == 1]
    Q = [i for i in range(n) if eta[i] == -1]
    assert len(P) % 2 == len(Q) % 2 == 1
    G = gram(S)
    assert all(G[i][i] == d for i in range(n))
    assert all(G[i][j] % 4 == (2 if eta[i] == eta[j] else 0)
               for i in range(n) for j in range(i+1, n))
    coherent = (len(P) == n//2 and is_coherent(block(G, P), a)
                and is_coherent(block(G, Q), a)
                and all(G[i][j] == 0 for i in P for j in Q))
    ds = det(S)
    pf = isqrt(ds)
    assert ds == pf*pf and pf % 2 == 1
    assert det(G) == pf**4 <= u4
    if coherent:
        assert pf**4 == u4
    else:
        assert pf**4 <= u4*(1-delta)
    return pf, coherent


def construct(v, A, B):
    assert 0 not in A
    assert A & {(-x) % v for x in A} == set()
    assert A | {(-x) % v for x in A} == set(range(1, v))
    R = [[-1 if (j-i) % v in A else 1 for j in range(v)]
         for i in range(v)]
    T = [[-1 if (j-i) % v in B else 1 for j in range(v)]
         for i in range(v)]
    H = [R[i]+T[i] for i in range(v)] + [
        [-T[j][i] for j in range(v)]+[R[j][i] for j in range(v)]
        for i in range(v)]
    return [[x-(i == j) for j,x in enumerate(row)]
            for i,row in enumerate(H)]


witnesses = [
    (7, {3,5,6}, {0}),
    (13, {4,7,8,10,11,12}, {0,2,8}),
    (21, {2,3,9,11,13,14,15,16,17,20}, {0,1,7,9,12,17}),
    (31, {4,6,7,12,16,17,18,20,21,22,23,26,28,29,30},
         {0,1,4,5,8,11,16,18,20,29}),
]
flips = 0
for v, A, B in witnesses:
    n = 2*v
    S = construct(v, A, B)
    d, a, b, u4, delta = profile(n)
    pf, coherent = check(S)
    assert coherent and pf == isqrt(b)*a**((n-2)//4)
    assert (pf-2)**4 > u4*(1-delta)
    print(f"n={n}: old EW witness Pf={pf}, excluded odd={pf-2}")
    for i,j in [(0,1),(0,v),(v-1,2*v-1)]:
        T = [r[:] for r in S]
        T[i][j] *= -1
        T[j][i] *= -1
        _, eq = check(T)
        assert not eq
        flips += 1
print(f"single-edge modifications checked: {flips}")

rnd = Random(20270102)
count = 0
for n in (6,10,14,18,22,26):
    for _ in range(5):
        S = [[0]*n for _ in range(n)]
        for i,j in combinations(range(n),2):
            S[i][j] = rnd.choice((-1,1))
            S[j][i] = -S[i][j]
        check(S)
        count += 1
print(f"additional deterministic sampled Seidel matrices: {count}")

count = 0
for d in (13,17):
    a = d-2
    F = lambda s: (a+2*s)*a**(s-1)
    for s in (2,3,4):
        edges = list(combinations(range(s),2))
        for signs in product((-2,2), repeat=len(edges)):
            for bad in (None, *range(len(edges))):
                B = [[(d if i==j else 0) for j in range(s)] for i in range(s)]
                for k, ((i,j),x) in enumerate(zip(edges, signs)):
                    B[i][j] = B[j][i] = 3*x if k==bad else x
                assert all(det(block(B,range(k))) > 0 for k in range(1,s+1))
                db = det(B)
                assert db <= F(s)
                for i in range(s):
                    R = [j for j in range(s) if i!=j]
                    assert db <= a*det(block(B,R))+2*a**(s-1)
                if not is_coherent(B,a):
                    assert db <= F(s)*(1-Fraction(32,a*a*(a+2*s)))
                count += 1
print(f"exact finite block/deficit checks: {count}")

assert 5*Fraction(11,14)**3 > 2
for n in range(14,1001,4):
    d,a,b,u4,delta = profile(n)
    assert delta >= Fraction(4,n**3)
    assert u4*delta**4 > 8**4
print("rational separation constants: 247 orders, n=14..998")
print("All exact checks passed.")
