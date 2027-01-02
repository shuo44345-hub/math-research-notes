#!/usr/bin/env python3
"""Exact signed-tree group-inverse checks; standard library only."""
from fractions import Fraction as F
from functools import cache
from heapq import heapify, heappop, heappush
from itertools import product
from random import Random


def matmul(A, B):
    return [[sum(a * b for a, b in zip(row, col))
             for col in zip(*B)] for row in A]


def identity(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def rref(A):
    M = [list(map(F, row)) for row in A]
    n, m = len(M), len(M[0])
    piv = []
    for j in range(m):
        k = len(piv)
        i = next((i for i in range(k, n) if M[i][j]), None)
        if i is None:
            continue
        M[k], M[i] = M[i], M[k]
        d = M[k][j]
        M[k] = [x / d for x in M[k]]
        for i in range(n):
            if i != k and M[i][j]:
                d = M[i][j]
                M[i] = [x - d * y for x, y in zip(M[i], M[k])]
        piv.append(j)
        if len(piv) == n:
            break
    return M, piv


def inverse(A):
    n = len(A)
    M, piv = rref([a + b for a, b in zip(A, identity(n))])
    if piv[:n] != list(range(n)):
        return None
    return [row[n:] for row in M]


def det(A):
    M = [list(map(F, row)) for row in A]
    z = F(1)
    for j in range(len(M)):
        i = next((i for i in range(j, len(M)) if M[i][j]), None)
        if i is None:
            return F(0)
        if i != j:
            M[i], M[j] = M[j], M[i]
            z = -z
        d = M[j][j]
        z *= d
        for i in range(j + 1, len(M)):
            if M[i][j]:
                t = M[i][j] / d
                M[i] = [x - t * y for x, y in zip(M[i], M[j])]
    return z


def pruefer(n, word):
    if n == 1:
        return []
    deg = [1] * n
    for v in word:
        deg[v] += 1
    leaves = [i for i in range(n) if deg[i] == 1]
    heapify(leaves)
    edges = []
    for v in word:
        u = heappop(leaves)
        edges.append((u, v))
        deg[v] -= 1
        if deg[v] == 1:
            heappush(leaves, v)
    edges.append(tuple(leaves))
    return edges


def check(n, edges):
    A = [[F(0) for _ in range(n)] for _ in range(n)]
    adj = [[] for _ in range(n)]
    for u, v, a, b in edges:
        A[u][v], A[v][u] = F(a), F(b)
        adj[u].append(v)
        adj[v].append(u)
    full = (1 << n) - 1

    @cache
    def matching(mask):
        """All matching coefficient sums, with last index structural nu."""
        if not mask:
            return (1,)
        bit = mask & -mask
        u = bit.bit_length() - 1
        base = mask ^ bit
        out = list(matching(base))
        for v in adj[u]:
            if (base >> v) & 1:
                c = matching(base ^ (1 << v))
                out += [0] * max(0, len(c) + 1 - len(out))
                for k, w in enumerate(c):
                    out[k + 1] += A[u][v] * A[v][u] * w
        # Never trim a zero coefficient: signed cancellation is allowed.
        return tuple(out)

    def char(mask, t):
        return sum((-1)**k * c * t**(mask.bit_count() - 2*k)
                   for k, c in enumerate(matching(mask)))

    def paths(u):
        stack = [(u, -1, 1 << u, 0, F(1))]
        while stack:
            v, prev, mask, ell, p = stack.pop()
            yield v, full ^ mask, ell, p
            stack.extend((w, v, mask | (1 << w), ell + 1, p * A[v][w])
                         for w in adj[v] if w != prev)

    all_paths = [list(paths(i)) for i in range(n)]
    c = matching(full)
    m, delta = len(c) - 1, c[-1]
    R, piv = rref(A)
    r = len(piv)
    assert r == 2*m
    assert (len(rref(matmul(A, A))[1]) == r) == bool(delta)
    # Independent exact ordinary resolvent at two nonzero shifts.
    det_checks = res_checks = 0
    for t in (F(2), F(-3)):
        W = [[t*(i == j) - A[i][j] for j in range(n)] for i in range(n)]
        den = char(full, t)
        assert det(W) == den
        det_checks += 1
        if den:
            inv = inverse(W)
            assert inv is not None
            for i, row in enumerate(all_paths):
                for j, f, ell, p in row:
                    assert inv[i][j] == p * char(f, t) / den
                    res_checks += 1
    cancellations = eligible = 0
    if not delta:
        return (0, 1, 0, 0, 0, det_checks, res_checks)
    C = [[F(0) for _ in range(n)] for _ in range(n)]
    for i, row in enumerate(all_paths):
        for j, f, ell, p in row:
            if ell % 2:
                s = ell // 2
                cf = matching(f)
                assert len(cf) - 1 <= m - s - 1
                if len(cf) - 1 == m - s - 1:
                    eligible += 1
                    cancellations += (cf[-1] == 0)
                    C[i][j] = (-1)**s * p * cf[-1] / delta
    # Independent exact group inverse by full rank factorization A=UV.
    if r:
        U = [[row[j] for j in piv] for row in A]
        V = R[:r]
        assert matmul(U, V) == A
        G = inverse(matmul(V, U))
        assert G is not None
        D = matmul(matmul(matmul(U, G), G), V)
    else:
        D = [[F(0) for _ in range(n)] for _ in range(n)]
    assert D == C
    assert matmul(A, C) == matmul(C, A)
    assert matmul(matmul(A, C), A) == A
    assert matmul(matmul(C, A), C) == C
    return (1, 0, n*n, eligible, cancellations, det_checks, res_checks)


rng = Random(532008)
counts = [0]*7
trees = 0
for n in range(1, 13):
    words = product(range(n), repeat=max(0, n-2)) if n <= 5 else (
        tuple(rng.randrange(n) for _ in range(n-2)) for _ in range(24))
    for word in words:
        tree = pruefer(n, word)
        trees += 1
        # Positive asymmetric, mixed signs, and real symmetric weights.
        cases = [
            [(u, v, rng.randint(1, 3), rng.randint(1, 3)) for u, v in tree],
            [(u, v, rng.choice((-2, -1, 1, 2)), rng.choice((-2, -1, 1, 2)))
             for u, v in tree],
            [(u, v, a, a) for (u, v), a in
             zip(tree, (rng.choice((-2, -1, 1, 2)) for _ in tree))]
        ]
        for edges in cases:
            counts = [x+y for x, y in zip(counts, check(n, edges))]

# Nonzero full denominator, canceled eligible residual matching sum:
# remove vertices 0,1; remaining maximum edge products +1,-1 cancel.
witness = [(0, 1, 2, 1), (0, 2, 3, 1), (2, 3, 1, 1),
           (2, 4, 1, -1), (1, 5, 2, 1)]
w = check(6, witness)
assert w[0] == 1 and w[4] >= 2
# A star with opposite edge products has Delta=0 and no group inverse.
bad = check(3, [(0, 1, 1, 1), (0, 2, 1, -1)])
assert bad[1] == 1
counts = [x+y+z for x, y, z in zip(counts, w, bad)]
print("Tree instances:", trees, "with three assignments each, plus 2 witnesses")
print("Matrices with nonzero/zero maximum matching sum:", *counts[:2])
print("Exact group-inverse entry comparisons:", counts[2])
print("Eligible odd-path entries and canceled residual sums:", *counts[3:5])
print("Ordinary determinant and resolvent entry checks:", *counts[5:])
print("Explicit residual cancellation witness and Delta=0 witness passed.")
print("All exact checks passed. Finite checks illustrate, not replace, the proof.")
