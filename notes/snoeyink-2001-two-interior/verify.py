#!/usr/bin/env python3
"""Exact small checks for the signed noncrossing-graph identity and two-point theorem.

No package dependencies. The proof in proof.md is not computational.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb


def orient(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def hull(P):
    ids = sorted(range(len(P)), key=P.__getitem__)

    def chain(order):
        out = []
        for i in order:
            while len(out) >= 2 and orient(P[out[-2]], P[out[-1]], P[i]) <= 0:
                out.pop()
            out.append(i)
        return out

    return chain(ids)[:-1] + chain(ids[::-1])[:-1]


def catalan(k):
    return comb(2 * k, k) // (k + 1)


def count(P, top_only=False):
    """Enumeration by compatible edge subsets; exact sidedness tests.

    For top_only, hull edges are compulsory by the completion theorem.
    Otherwise all noncrossing graphs (including empty) are enumerated.
    Return all-signed coefficient vector and top counts keyed by the
    bitmask of the NONpointed vertices.
    """
    n = len(P)
    assert len(set(P)) == n
    assert all(orient(P[i], P[j], P[k]) for i, j, k in combinations(range(n), 3))
    E = list(combinations(range(n), 2))
    idx = dict(zip(E, range(len(E))))
    H = hull(P)
    h_edges = [idx[tuple(sorted((a, b)))] for a, b in zip(H, H[1:] + H[:1])]
    # An incident ray is a witness for pointedness iff all other rays
    # lie strictly to its left (the ray itself is allowed on the boundary).
    # This is equivalent to containment in an open halfplane since no
    # two incident rays are collinear.
    local = []
    for v in range(n):
        nbr = [j for j in range(n) if j != v]
        sides = {j: (1 << j) | sum(1 << k for k in nbr if k != j
                                 and orient(P[v], P[j], P[k]) > 0)
                 for j in nbr}
        table = [False] * (1 << n)
        for mask in range(1 << n):
            if mask & (1 << v):
                continue
            table[mask] = bool(mask) and not any(
                (mask & (1 << j)) and not (mask & ~sides[j]) for j in nbr)
        local.append(table)

    # For compatibility, only proper intersections of disjoint
    # endpoint segments matter (general position).
    cross = [0] * len(E)
    for e, (a, b) in enumerate(E):
        for f in range(e + 1, len(E)):
            c, d = E[f]
            if len({a, b, c, d}) == 4 and (
                orient(P[a], P[b], P[c]) * orient(P[a], P[b], P[d]) < 0
                and orient(P[c], P[d], P[a]) * orient(P[c], P[d], P[b]) < 0
            ):
                cross[e] |= 1 << f
                cross[f] |= 1 << e
    avail = (1 << len(E)) - 1
    adj = [0] * n
    comp = [0] * (2 * n - 2)
    top = Counter()

    def on(e):
        a, b = E[e]
        adj[a] |= 1 << b
        adj[b] |= 1 << a

    def off(e):
        a, b = E[e]
        adj[a] ^= 1 << b
        adj[b] ^= 1 << a

    def rec(remaining, k):
        mask = sum(1 << v for v in range(n) if local[v][adj[v]])
        u = mask.bit_count()
        d = k - u
        assert 0 <= d <= 2 * n - 3
        if not top_only:
            comp[d] += (-1) ** u
        if d == 2 * n - 3:
            top[mask] += 1
        while remaining:
            bit = remaining & -remaining
            remaining ^= bit
            e = bit.bit_length() - 1
            on(e)
            rec(remaining & ~cross[e], k + 1)
            off(e)

    if top_only:
        for e in h_edges:
            on(e)
            avail &= ~(1 << e)
            avail &= ~cross[e]
    rec(avail, len(h_edges) if top_only else 0)
    return tuple(comp), top


def promote(P, p, q):
    """Promote p past the hull on the ray from q through p, exactly."""
    H = hull(P)
    assert p not in H and q not in H
    a = P[q]
    d = tuple(P[p][i] - a[i] for i in range(2))

    def at(lam):
        return tuple(a[i] + lam * d[i] for i in range(2))

    crossings = {}
    for i, j in combinations((v for v in range(len(P)) if v != p), 2):
        f0 = orient(P[i], P[j], a)
        df = orient(P[i], P[j], at(1)) - f0
        if df:
            lam = Fraction(-f0, df)
            if lam > 1:
                crossings[i, j] = lam
    boundary = [crossings[tuple(sorted((i, j)))] for i, j in zip(H, H[1:] + H[:1])
                if tuple(sorted((i, j))) in crossings]
    stop = min(boundary)
    later = [x for x in crossings.values() if x > stop]
    eps = min([Fraction(1, 100)] + [(x - stop) / 2 for x in later])
    PP = list(P)
    PP[p] = at(stop + eps)
    assert set(hull(PP)) == set(H) | {p}
    return PP


def local_cancel():
    # Formal Laurent monomial exponents for the one-sided nontrivial
    # group. i,j are endpoint nonpointed increments. Common factor of
    # other vertex weights is suppressed; middle nonpointed weight=-1.
    for i, j in product(range(2), repeat=2):
        delta = Counter()
        for e, c in [(1, -1), (2, -1), (1, 1), (2, 2), (2, -1)]:
            delta[e - i - j] += c
        assert not any(delta.values())
    print("local Laurent cancellation: all four endpoint increments")


def tests():
    local_cancel()
    examples = [
        [(0, 0), (9, 0), (0, 9), (2, 3)],
        [(0, 0), (9, 0), (0, 9), (2, 3), (4, 1)],
        [(0, 0), (30, 0), (50, 20), (40, 50), (0, 40), (4, 7)],
        [(0, 0), (30, 0), (50, 20), (40, 50), (0, 40), (4, 7), (9, 17)],
        [(0, 0), (25, 0), (0, 25), (2, 3), (9, 2), (5, 13), (7, 7)],
    ]
    refs = {}
    for P in examples:
        n = len(P)
        if n not in refs:
            refs[n], _ = count([(i, i * i) for i in range(n)])
        f, top = count(P)
        assert f == refs[n]
        assert f[-1] == catalan(n - 2) == sum(
            (-1) ** mask.bit_count() * c for mask, c in top.items())
        print("signed n=%d interior=%d:" % (n, n - len(hull(P))), *f)

    H = [(0, 0), (30, 0), (50, 20), (40, 50), (0, 40), (-10, 20)]
    pairs = [
        ((8, 7), (34, 37)),
        ((15, 17), (21, 23)),
        ((2, 10), (7, 13)),
        ((20, 22), (31, 18)),
        ((10, 29), (20, 24)),
        ((14, 12), (18, 31)),
        ((10, 16), (10, 27)),
    ]
    p, q = 6, 7
    x, y = 1 << p, 1 << q
    for Pp, Pq in pairs:
        P = H + [Pp, Pq]
        assert set(hull(P)) == set(range(6))
        _, a = count(P, top_only=True)
        assert set(a) == {0, x, y, x | y}
        T, Np, Nq, Npq = a[x | y], a[y], a[x], a[0]
        _, ap = count(promote(P, p, q), top_only=True)
        _, aq = count(promote(P, q, p), top_only=True)
        assert set(ap) == {0, y} and set(aq) == {0, x}
        assert 0 < ap[y] == Np - T and 0 < aq[x] == Nq - T
        assert ap[0] == Npq - Nq and aq[0] == Npq - Np
        assert Npq - Np - Nq + T == catalan(6)
        print("two-interior n=8", Pp, Pq, ": T,Np,Nq,Npq =", T, Np, Nq, Npq,
              "; promoted T =", ap[y], aq[x])
    print("All exact illustrative checks passed.")


if __name__ == "__main__":
    tests()
