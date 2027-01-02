#!/usr/bin/env python3
"""Exact finite checks for the periodic construction and two-translate bound."""

from itertools import combinations

Q = 23
A0 = {7, 8, 9, 10, 11, 13, 15, 16, 17, 18, 19}
S0 = {0, 1, 2, 3, 4, 5, 6, 13, 15, 22}


def base_table():
    rows = []
    for r in sorted(A0):
        no = sum((a+r) % Q in S0 for a in A0)
        wr = sum((a+r-1) % Q in S0 for a in A0)
        x = sum(a <= Q-r and (a+r) % Q in S0 for a in A0)
        y = sum(a >= Q+1-r and (a+r-1) % Q in S0 for a in A0)
        assert (no, wr) == (6, 6)
        assert x+y == 6+int(r in {11, 13, 15})
        rows.append((r, no, wr, x, y))
    print("r  no wrap  wrap  partial no  partial wrap")
    for row in rows:
        print(*row)


def scaled_sets(t):
    return {t*a % Q for a in A0}, {t*s % Q for s in S0}


def lifted(L, t):
    p = Q*L+t
    A, S = scaled_sets(t)
    return p, [a for a in range(p) if a % Q in A], {
        s for s in range(p) if s % Q in S}


def row_counts(p, A, S):
    return [sum((a+b) % p in S for a in A) for b in A]


def check_periodic():
    scaled = rows = family = 0
    for t in range(1, Q):
        A, S = scaled_sets(t)
        for r in A:
            assert sum((a+r) % Q in S for a in A) == 6
            assert sum((a+r-t) % Q in S for a in A) == 6
            scaled += 2
        for L in (2, 12, 44, 45, 80):
            p, A, S = lifted(L, t)
            n = len(A)
            m = 6*L-6
            d = n-m
            counts = row_counts(p, A, S)
            assert 11*L <= n <= 11*L+11
            assert 10*L <= len(S) <= 10*L+10
            assert min(counts) >= m
            assert max(counts) <= 6*L+44
            if L >= 44:
                assert 92*n < 45*p
                assert len(S) < 2*n-1-2*d
            if t == 1:
                assert n == 11*L and len(S) == 10*L+1
                assert min(counts) == 6*L and max(counts) == 6*L+1
                assert len(S) < 2*n-1-2*(5*L)
            rows += len(counts)
            family += 1
    print("Scaled residue identities:", scaled)
    print("Lifted finite instances (including composite moduli):", family)
    print("Lifted row-count checks:", rows)
    p, A, S = lifted(44, 1)
    for L, t in [(2, 1), (44, 1)]:
        p, A, S = lifted(L, t)
        d = len(A)-min(row_counts(p, A, S))
        actual = {(a+b) % p for a in A for b in A if (a+b) % p in S}
        assert actual <= S
        print("Example modulus", p, "n", len(A), "d", d,
              "restricted sum size", len(actual), "target", 2*len(A)-1-2*d)


def check_extremes():
    checks = 0
    for n in range(1, 7):
        for A in combinations(range(7), n):
            X = {a+A[0] for a in A}
            Y = {a+A[-1] for a in A}
            assert len(X & Y) == 1
            for d in range(n):
                m = n-d
                for U in combinations(X, m):
                    for V in combinations(Y, m):
                        assert len(set(U) | set(V)) >= 2*m-1
                        checks += 1
    print("Integer extreme-column subset checks:", checks)


if __name__ == "__main__":
    base_table()
    check_periodic()
    check_extremes()
    print("All exact finite checks passed.")
