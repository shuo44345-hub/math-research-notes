#!/usr/bin/env python3
"""Finite exact regression checks for the two group-theoretic proofs.

No numerical limit or unbounded assertion is inferred from these checks.
Requires Python 3.10+ and only the standard library.
"""
from collections import Counter, deque
from fractions import Fraction as F
from itertools import product
from math import comb


def check_compositions():
    checked = 0
    for types in range(1, 6):
        for n in range(0, 8):
            count = sum(sum(v) <= n for v in product(range(n + 1), repeat=types))
            assert count == comb(n + types, types)
            checked += 1
    return checked


def check_paths():
    small = large = subsegments = 0
    for M in (1, 2):
        for length in range(0, 7):
            for steps in product(range(-M, M + 1), repeat=length):
                h = [0]
                for step in steps:
                    h.append(h[-1] + step)
                for f in (1, 2, 3):
                    if max(h) - min(h) <= M * f:
                        assert all(abs(z) <= M * f for z in h)
                        small += 1
                        continue
                    r, v = h.index(min(h)), h.index(max(h))
                    sign = 1
                    if r > v:
                        r, v, sign = v, r, -1
                    j = next(j for j in range(r, v + 1)
                             if sign * (h[j] - h[r]) >= M * f)
                    segment = h[r:j + 1]
                    assert all(0 <= sign * (z - h[r]) <= M * (f + 1)
                               for z in segment)
                    assert len(set(segment)) >= f + 1
                    for i in range(r, j):
                        for k in range(i + 1, j + 1):
                            assert all(abs(h[l] - h[i]) <= M * (f + 1)
                                       for l in range(i, k + 1))
                            subsegments += 1
                    large += 1
    return small, large, subsegments


class Affine:
    """(x,v), with v in Z^d and action by products of given primes."""

    def __init__(self, bases):
        self.bases = tuple(bases)
        self.zeros = (0,) * len(bases)
        self.one = (F(0), self.zeros)

    def multiplier(self, v):
        ans = F(1)
        for p, e in zip(self.bases, v):
            ans *= F(p) ** e
        return ans

    def mul(self, g, h):
        x, v = g
        y, w = h
        return (x + self.multiplier(v) * y,
                tuple(a + b for a, b in zip(v, w)))

    def inv(self, g):
        x, v = g
        w = tuple(-z for z in v)
        return (-self.multiplier(w) * x, w)

    def word(self, letters, S):
        out = self.one
        for s in letters:
            out = self.mul(out, S[s])
        return out

    def generators(self):
        # Include genuine mixed letters and, in rank one, height two.
        pos = [(F(1), self.zeros)]
        for j in range(len(self.zeros)):
            height = tuple(int(i == j) for i in range(len(self.zeros)))
            pos.append((F(0), height))
        mix = (2,) if len(self.zeros) == 1 else (-1, 1)
        pos.append((F(1), mix))
        # Inverse of letter i has index i^1.
        return tuple(s for g in pos for s in (g, self.inv(g)))


def graph_code(A, word, S, rotations, g):
    # Vertex labels 0,1,... assigned by first visit of rotation values.
    labels = {}
    walk = []
    for r in rotations:
        if r not in labels:
            labels[r] = len(labels)
        walk.append(labels[r])
    assert walk[0] == walk[-1] == 0
    edges, counts = {}, Counter()
    for v, s, u in zip(walk, word, walk[1:]):
        if (v, s) in edges:
            assert edges[v, s] == u
        if (u, s ^ 1) in edges:
            assert edges[u, s ^ 1] == v
        edges[v, s] = u
        edges[u, s ^ 1] = v
        counts[v, s] += 1

    # Canonical spanning tree words depend only on the transition table.
    tree = {0: ()}
    todo = deque([0])
    while todo:
        v = todo.popleft()
        for s in range(len(S)):
            u = edges.get((v, s))
            if u is not None and u not in tree:
                tree[u] = tree[v] + (s,)
                todo.append(u)
    assert len(tree) == len(labels)
    tree_values = {v: A.word(w, S) for v, w in tree.items()}

    loops = {}
    for (v, s), u in edges.items():
        z = A.mul(A.mul(tree_values[v], S[s]), A.inv(tree_values[u]))
        assert A.mul(g, z) == A.mul(z, g)
        loops[v, s] = z
    # All loop elements lie in the nonidentity element's centralizer.
    for z in loops.values():
        for u in loops.values():
            assert A.mul(z, u) == A.mul(u, z)
    reconstructed = A.one
    for e in sorted(loops):
        for _ in range(counts[e]):
            reconstructed = A.mul(reconstructed, loops[e])
    assert reconstructed == g
    return tuple((v, s, edges[v, s], counts[v, s]) for v, s in sorted(edges))


def check_model(bases, max_length):
    A = Affine(bases)
    S = A.generators()
    codes = {}
    solutions = {}
    words_checked = rotations_checked = commuting_checked = graph_checked = 0
    for n in range(max_length + 1):
        for w in product(range(len(S)), repeat=n):
            prefix = [A.one]
            coeff = Counter()
            for s in w:
                coeff[s, prefix[-1][1]] += 1
                prefix.append(A.mul(prefix[-1], S[s]))
            g = prefix[-1]
            assert sum(coeff.values()) == n
            recovered = sum((c * A.multiplier(v) * S[s][0]
                             for (s, v), c in coeff.items()), F(0))
            assert recovered == g[0]
            rotations = []
            for i, p in enumerate(prefix):
                r = A.mul(A.mul(A.inv(p), g), p)
                assert r == A.word(w[i:] + w[:i], S)
                rotations.append(r)
                rotations_checked += 1
            for i in range(n):
                for j in range(i + 1, n + 1):
                    if rotations[i] != rotations[j]:
                        continue
                    u = A.word(w[i:j], S)
                    assert u == A.mul(A.inv(prefix[i]), prefix[j])
                    r = rotations[i]
                    assert A.mul(u, r) == A.mul(r, u)
                    b, h = u
                    x, m = r
                    assert (1 - A.multiplier(h)) * x == (1 - A.multiplier(m)) * b
                    if h != A.zeros:
                        # For these multiplicatively independent bases,
                        # the commutation equation has at most one x.
                        key = (u, m)
                        if key in solutions:
                            assert solutions[key] == r
                        solutions[key] = r
                    commuting_checked += 1
            if g != A.one:
                code = graph_code(A, w, S, rotations, g)
                if code in codes:
                    assert codes[code] == g
                else:
                    codes[code] = g
                graph_checked += 1
            words_checked += 1
    assert commuting_checked > 0 and graph_checked > 0 and len(solutions) > 0
    return words_checked, rotations_checked, commuting_checked, graph_checked, len(codes)


def main():
    print("Exact finite regression checks (not proofs of asymptotic statements).")
    print("Stars-and-bars parameter pairs:", check_compositions())
    small, large, segments = check_paths()
    print("Integer paths: small-range", small, "large-range", large,
          "bounded subsegments", segments)
    for bases, length in (((2,), 4), ((3,), 4), ((2, 3), 3)):
        a, b, c, d, e = check_model(bases, length)
        print("Bases", bases, "length <=", length, "words", a, "rotations", b,
              "equal-rotation pairs", c, "graph reconstructions", d,
              "distinct graph/count codes", e)
    print("PASS")


if __name__ == "__main__":
    main()
