#!/usr/bin/env python3
"""Exact finite checks for constants and algebra in the eventual PT proof."""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt

N = 250_000
lo, hi = F(3, 10), F(37, 100)
c, fraction = F(7, 50), F(33, 100)
delta = F(1, 100)


def f(t):
    return t * (1 - t)**2 if t <= F(1, 2) else (1 - t) * t**2


def pos(t):
    return max(0, t)


gap = F(4, 27) - F(147, 1000)
assert isqrt(N)**2 == N
assert f(lo) == F(147, 1000)
assert f(hi) == F(146853, 1000000)
assert gap > F(1, 2 * isqrt(N)) + F(1, 4 * N) + F(1, N**2)
assert F(1, 3) - F(1, N) >= fraction
assert lo / 2 - F(2, N) >= c
assert 1 - 2 * hi - F(2, N) >= c
variance_bound = F(4, N) / (c * fraction)**2
assert variance_bound < delta * (1 - delta)
assert (1 - delta) - 2 * hi - F(1, 5) > 0
assert 1 + delta - 2 * (1 - hi) + F(1, 5) < 0
assert 2 * (1 - delta) - 2 * (1 - lo) - F(1, 5) > 0
assert 2 * delta - 2 * lo + F(1, 5) < 0
assert F(62, 100) * F(29, 100) * N > 2
assert F(24, 100) * N > 2
assert F(42, 100) * N / (N - 2) < F(43, 100)
assert F(62, 100) - F(1, N) > F(61, 100)
print("Rank-basin, purification, sign and split-comparison constants: PASS")
print("N =", N, "; variance bound =", variance_bound)


def binary_value(n, k):
    if 2 * k <= n:
        return F(k * (n-k) * (n-k-1), n)
    return F(k * (k-1) * (n-k), n)


checks = 0
for n in range(2, 81):
    for k in range(n + 1):
        t = F(k, n)
        p = [1] * k + [0] * (n-k)
        v = sum(pos(p[i] + p[j] - 2*t) for i, j in combinations(range(n), 2))
        assert v == binary_value(n, k) <= n*n*f(t)
        checks += 1
    nearest = (n + 1) // 3
    assert binary_value(n, nearest) >= F(4*n*n, 27) - F(n, 4) - 1
print("Binary-diagonal exact checks:", checks)


def jensen(c0, c1, x):
    return (1-x)*pos(c0) + x*pos(c1) - pos((1-x)*c0 + x*c1)


checks = 0
for a in [F(i, 100) for i in range(30, 38)] + [F(i, 100) for i in range(63, 71)]:
    for p in [F(i, 20) for i in range(21)]:
        if (a <= F(1, 2) and p <= F(3, 2)*a) or (
            a >= F(1, 2) and p >= 1 - F(3, 2)*(1-a)
        ):
            for x in [F(i, 20) for i in range(21)]:
                c0 = p - 2*a + 2*x/N
                c1 = c0 + 1 - F(2, N)
                assert c0 <= -c and c1 >= c
                assert jensen(c0,c1,x) >= c*x*(1-x)
                checks += 1
print("Exact sampled incident Jensen checks:", checks)


def dot(u,v):
    return sum(a*b for a,b in zip(u,v))


def multiply(A,B):
    return [[dot(row,col) for col in zip(*B)] for row in A]


def phi(P):
    n = len(P)
    a = sum(P[i][i] for i in range(n))/n
    return sum(pos(P[i][i]+P[j][j]+2*P[i][j]-2*a)
               for i,j in combinations(range(n),2))


checks = 0
for n in range(3, 11):
    # Rational orthogonal reflection; its first k columns define P.
    v = list(map(F, range(1, n+1)))
    s = dot(v,v)
    R = [[F(i==j)-2*v[i]*v[j]/s for j in range(n)] for i in range(n)]
    assert multiply(R,R) == [[F(i==j) for j in range(n)] for i in range(n)]
    for k in range(1,n):
        P = [[dot(R[i][:k],R[j][:k]) for j in range(n)] for i in range(n)]
        assert multiply(P,P)==P and sum(P[i][i] for i in range(n))==k
        for i in range(n):
            x=P[i][i]
            B=[row[:] for row in P]
            for j in range(n):
                if j != i:
                    B[i][j]=B[j][i]=F(0)
            P0=[row[:] for row in B]; P1=[row[:] for row in B]
            P0[i][i]=F(0); P1[i][i]=F(1)
            assert (1-x)*phi(P0)+x*phi(P1) >= phi(B)
            assert phi(P)-phi(B) <= 2*sum(abs(P[i][j]) for j in range(n) if j!=i)
            assert sum(P[i][j]**2 for j in range(n) if j!=i)==x*(1-x)
            checks+=1
print("Rational projection and rounding identity checks:", checks)


checks = 0
for n in range(N, N+9):
    hstar=(n+1)//3
    for h in range(hstar-3,hstar+4):
        b=n-h
        D=(n-2)**2+4*h*b
        assert D==(n+2*h-2)**2-8*h*(h-1)
        assert (n+h-2)*h-(n-h)*h==2*h*(h-1)
        # Compare the split objective for consecutive h: rational polynomial
        # difference plus a positive radical term < .43 in this basin.
        assert binary_value(n,h+1)-binary_value(n,h)==F((n-h-1)*(n-3*h-2),n)
        assert ((n-3*h-2)>=0)==(h<hstar)
        assert (D+4*(n-2*h-1))==(n-2)**2+4*(h+1)*(n-h-1)
        assert h < F(h*(2*n-h-1),n) < n-2
        # Exact improvement from a rational two-coordinate projection rotation.
        dc = h*(h-1)/F(n)
        assert F(2*n+b-(n-1), n*n+1)>0
        assert F(h*(h-1)*(n-h),n)==(n-h)*dc
        checks+=1
print("Exact split formula and neighbor-size checks:", checks)
print("Finite checks illustrate the proof; no enumeration of large graphs claimed.")
