#!/usr/bin/env python3
"""Exact finite regression checks for the cubic upper-triangular proof.

No external packages, and no assertion that finite checks prove the theorem.
"""
from itertools import permutations, product

WORDS = list(permutations(range(3)))


def proper_coeffs(lam, mu, q):
    return tuple(x % q for x in (lam, mu, -lam - mu, mu, -lam - mu, lam))


def specialize(coeff, variable, q):
    """Formal specialization at 1; remaining words have length two."""
    out = {}
    for w, c in zip(WORDS, coeff):
        rem = tuple(x for x in w if x != variable)
        out[rem] = (out.get(rem, 0) + c) % q
    return tuple(out[w] for w in sorted(out))


def rename(coeff, perm):
    out = [0] * 6
    for word, c in zip(WORDS, coeff):
        out[WORDS.index(tuple(perm[x] for x in word))] = c
    return tuple(out)


def normalize(lam, mu, q):
    coeff = proper_coeffs(lam, mu, q)
    if lam and (lam + mu) % q:
        return lam, mu, tuple(range(3))
    if lam == 0:
        perm = (0, 2, 1)
    else:
        assert (lam + mu) % q == 0
        # First swap x,y, then exchange the new y,z.
        perm = (2, 0, 1)
    renamed = rename(coeff, perm)
    a, b = renamed[:2]
    assert a and (a + b) % q and renamed == proper_coeffs(a, b, q)
    return a, b, perm


def zero(n):
    return [[0] * n for _ in range(n)]


def mul(A, B, q):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) % q
             for j in range(n)] for i in range(n)]


def sub(A, B, q):
    return [[(a-b) % q for a, b in zip(rowa, rowb)]
            for rowa, rowb in zip(A, B)]


def comm(A, B, q):
    return sub(mul(A, B, q), mul(B, A, q), q)


def scaleadd(c, A, d, B, q):
    return [[(c*a+d*b) % q for a, b in zip(rowa, rowb)]
            for rowa, rowb in zip(A, B)]


def shift_diag(n):
    S, D = zero(n), zero(n)
    for i in range(n):
        D[i][i] = i % 2
        if i + 1 < n:
            S[i][i+1] = 1
    return S, D


def evaluate(coeff, mats, q):
    result = zero(len(mats[0]))
    for w, c in zip(WORDS, coeff):
        term = mul(mul(mats[w[0]], mats[w[1]], q), mats[w[2]], q)
        result = scaleadd(1, result, c, term, q)
    return result


def construct(A, lam, mu, q):
    n = len(A)
    Z = zero(n)
    d = [i % 2 for i in range(n)]
    assert lam % q and (lam + mu) % q
    for k in range(1, n):
        Z[0][k-1] = 0
        for i in range(n-k):
            j = i + k
            h = d[j] - d[i]
            L = (lam*(d[i+1]-d[i]) + mu*h) % q
            R = (lam*(d[j]-d[j-1]) + mu*h) % q
            assert L and R
            Z[i+1][j] = pow(L, -1, q) * (A[i][j] + R*Z[i][j-1]) % q
    return Z


def coefficient_checks():
    count = proper = normalized = 0
    for q in (2, 3, 5):
        for coeff in product(range(q), repeat=6):
            if sum(coeff) % q:
                count += 1
                continue
            vanish = all(not any(specialize(coeff, v, q)) for v in range(3))
            expected = coeff == proper_coeffs(coeff[0], coeff[1], q)
            assert vanish == expected
            if vanish and any(coeff):
                proper += 1
                a, b = coeff[:2]
                lm, mu, perm = normalize(a, b, q)
                assert lm and (lm + mu) % q
                assert rename(coeff, perm) == proper_coeffs(lm, mu, q)
                normalized += 1
            count += 1
    return count, proper, normalized


def targets(n, q):
    yield zero(n)
    for i in range(n):
        for j in range(i+1, n):
            A = zero(n)
            A[i][j] = 1
            yield A
    A = zero(n)
    for i in range(n):
        for j in range(i+1, n):
            A[i][j] = ((i+1)*(j+3)+j-i) % q
    yield A


def recurrence_checks():
    checks = ordinary = 0
    for q in (2, 3, 5):
        for n in range(1, 9):
            S, D = shift_diag(n)
            for A in targets(n, q):
                C = zero(n)
                for k in range(1, n):
                    for i in range(n-k):
                        j = i+k
                        C[i+1][j] = (A[i][j] + C[i][j-1]) % q
                assert comm(S, C, q) == A
                ordinary += 1
                for lam, mu in product(range(q), repeat=2):
                    if lam == mu == 0:
                        continue
                    a, b, perm = normalize(lam, mu, q)
                    Z = construct(A, a, b, q)
                    direct = scaleadd(a, comm(comm(S, D, q), Z, q),
                                      b, comm(comm(S, Z, q), D, q), q)
                    assert direct == A
                    # Verify that the variable permutation of the original
                    # six-monomial polynomial realizes precisely this value.
                    new_args = [S, D, Z]
                    original_args = [new_args[perm[i]] for i in range(3)]
                    assert evaluate(proper_coeffs(lam, mu, q), original_args, q) == A
                    checks += 1
    return checks, ordinary


if __name__ == '__main__':
    c, p, m = coefficient_checks()
    r, s = recurrence_checks()
    print("Formal cubic coefficient vectors over F2,F3,F5:", c)
    print("Nonzero proper coefficient vectors, normalized exactly:", p, m)
    print("Mixed-bracket constructive checks (n=1..8):", r)
    print("Ordinary shift-commutator checks:", s)
    print("All finite checks passed; the symbolic proof applies to every field.")
