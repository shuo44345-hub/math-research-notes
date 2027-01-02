#!/usr/bin/env python3
"""Exact illustrative checks for the structural theorems; not the proofs."""

from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, floor


def members(mask, n):
    return [i for i in range(n) if mask >> i & 1]


def matching_masks(edges):
    def visit(i, used, mask):
        if i == len(edges):
            yield mask
            return
        yield from visit(i + 1, used, mask)
        u, v = edges[i]
        if u not in used and v not in used:
            yield from visit(i + 1, used | {u, v}, mask | (1 << i))
    return list(visit(0, set(), 0))


def connected_edges(edges, mask):
    remaining = set(members(mask, len(edges)))
    if not remaining:
        return False
    i = remaining.pop()
    seen = set(edges[i])
    while remaining:
        hits = {j for j in remaining if seen.intersection(edges[j])}
        if not hits:
            return False
        for j in hits:
            seen.update(edges[j])
        remaining -= hits
    return True


def depth_two_tree(b):
    return [(0, i) for i in range(1, b + 1)] + [
        (i, b + 1 + (i - 1) * (b - 1) + j)
        for i in range(1, b + 1) for j in range(b - 1)
    ]


def weighted_objective_checks(edges, masks, b):
    # Uniform fractional point 1/b lies in the matching polytope.
    # Check exact strict losses and objective comparisons by enumeration.
    n = len(edges)
    x = [F(1, b)] * n
    objective_cases = 0
    minimum_good = len(masks)
    chosen = [members(v, n) for v in masks]
    for t in range(10):
        rows = [[F((7 * j + 5 * t + i * (j + 3)) % 3, 2)
                 for j in range(n)] for i in range(2)]
        delta = max(sum(row[j] for row in rows) for j in range(n))
        assert delta > 0
        targets = [sum(row[j] * x[j] for j in range(n)) for row in rows]
        good = [S for S in chosen if all(
            sum(rows[i][j] for j in S) > targets[i] - 2 * delta
            for i in range(len(rows))
        )]
        assert good
        minimum_good = min(minimum_good, len(good))
        for h in range(15):
            c = [((17 * j + 11 * h + 3 * j * h + t) % 13) - 6
                 for j in range(n)]
            assert max(sum(c[j] for j in S) for S in good) >= sum(
                c[j] * x[j] for j in range(n))
            objective_cases += 1
    return objective_cases, minimum_good


def tree_checks():
    for b in (3, 4):
        edges = depth_two_tree(b)
        masks = matching_masks(edges)
        assert len(edges) == b * b
        assert len(masks) == 2 * b ** b
        assert max(v.bit_count() for v in masks) == b
        connected_pairs = 0
        for u, v in combinations(masks, 2):
            if connected_edges(edges, u ^ v):
                assert (u & ~v).bit_count() <= 2
                assert (v & ~u).bit_count() <= 2
                connected_pairs += 1
        cases, good = weighted_objective_checks(edges, masks, b)
        print(f"T_{b}: matchings={len(masks)}, "
              f"connected-difference pairs={connected_pairs}, "
              f"weighted objective cases={cases}, min good={good}")


def graphic_edges(s):
    # a,b,c,d are 0,1,2,3. The common edge labels exclude ab and cd.
    H = [e for e in combinations(range(s), 2)
         if e not in ((0, 1), (2, 3))]
    P = [(0 if u == 1 else u, 0 if v == 1 else v) for u, v in H]
    Q = [(2 if u == 3 else u, 2 if v == 3 else v) for u, v in H]
    return H, P, Q


def graphic_rank(edges, mask, n):
    parent = list(range(n))
    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    r = 0
    for i in members(mask, len(edges)):
        u, v = edges[i]
        u, v = find(u), find(v)
        if u != v:
            parent[u] = v
            r += 1
    return r


def vertex_density(edges):
    V = sorted({u for e in edges for u in e})
    best = F(0)
    for size in range(2, len(V) + 1):
        for W in combinations(V, size):
            W = set(W)
            count = sum(u in W and v in W for u, v in edges)
            best = max(best, F(count, size - 1))
    return best


def graphic_checks():
    for s in (4, 5, 6):
        H, P, Q = graphic_edges(s)
        gap = max(abs(graphic_rank(P, mask, s) -
                      graphic_rank(Q, mask, s))
                  for mask in range(1 << len(H)))
        assert gap == 1
        print(f"graphic s={s}: all {1 << len(H)} subsets, rank gap={gap}")
    for s in (9, 10, 11, 12):
        H, P, Q = graphic_edges(s)
        n = len(H)
        assert n == s * (s - 1) // 2 - 2
        zeta = F(s + 1, 2) - F(1, s - 2)
        assert zeta == F(n, s - 2)
        assert zeta.denominator > 1
        assert vertex_density(P) == vertex_density(Q) == zeta
        assert n >= 3 * ceil(2 * zeta)
        e, f, g = (H.index(pair) for pair in ((0, 2), (1, 2), (0, 3)))
        assert graphic_rank(P, (1 << e) | (1 << f), s) == 1
        assert graphic_rank(Q, (1 << e) | (1 << g), s) == 1
        assert graphic_rank(P, (1 << f) | (1 << g), s) == 2
        assert graphic_rank(Q, (1 << f) | (1 << g), s) == 2
        print(f"graphic s={s}: n={n}, zeta={zeta}, "
              f"three active classes possible, exchange fails")


def complete_bipartite(r):
    return [(u, r + v) for u in range(r) for v in range(r)]


def local_options(A, n, denom):
    t1, t2 = F(A.bit_count(), denom), F(n - A.bit_count(), denom)
    return [(q, q2) for q in sorted({floor(t1), ceil(t1)})
            for q2 in sorted({floor(t2), ceil(t2)})
            if floor(t1 + t2) <= q + q2 <= ceil(t1 + t2)]


def local_checks():
    edges = complete_bipartite(3)
    masks = matching_masks(edges)
    full = (1 << len(edges)) - 1
    for denom in (3, 4):
        checks = 0
        for A in range(full + 1):
            for q, q2 in local_options(A, len(edges), denom):
                h = q + q2
                for tail_first in (True, False):
                    need1 = q - (not tail_first)
                    need2 = q2 - tail_first
                    assert any(max(0, h - 1) <= S.bit_count() <= h and
                               (S & A).bit_count() >= need1 and
                               (S & (full ^ A)).bit_count() >= need2
                               for S in masks)
                    checks += 1
        print(f"K_3,3 alpha=1/{denom}: exhaustive local checks={checks}")


def fractional_cycle_checks():
    # K_3,3 blocks; denominator 4 is realized by an additional
    # one-color K_4,4 block, not part of the cycle.
    edges = complete_bipartite(3)
    masks = matching_masks(edges)
    full = (1 << len(edges)) - 1
    for denom in (3, 4):
        for m in (4, 5, 7, 8):
            As = []
            for e in range(m):
                size = 4 + e % 2
                As.append(sum(1 << j for j in range(9)
                              if (j + 2 * e) % 9 < size))
            ts = [F(A.bit_count(), denom) for A in As]
            total_block = F(9, denom)
            totals = [ts[i] + total_block - ts[(i - 1) % m]
                      for i in range(m)]
            options = [local_options(A, 9, denom) for A in As]
            qs = next(q for q in product(*options) if all(
                floor(totals[i]) <= q[i][0] + q[(i - 1) % m][1]
                <= ceil(totals[i]) for i in range(m)))
            left, right = [], []
            for i, A in enumerate(As):
                h = sum(qs[i])
                S = next(S for S in masks
                         if max(0, h - 1) <= S.bit_count() <= h
                         and (S & A).bit_count() >= qs[i][0]
                         and (S & (full ^ A)).bit_count() >= qs[i][1] - 1)
                left.append((S & A).bit_count())
                right.append((S & (full ^ A)).bit_count())
            counts = [left[i] + right[(i - 1) % m] for i in range(m)]
            assert all(counts[i] >= floor(totals[i]) - 1 for i in range(m))
            print(f"cycle alpha=1/{denom}, m={m}: "
                  f"rounded={qs}, final={counts}")


def checkerboard_checks():
    for r in (6, 8, 10):
        edges = complete_bipartite(r)
        # Alternating 2r-cycle: two adjacent full matching vertices.
        a = sum(1 << (i * r + i) for i in range(r))
        b = sum(1 << (i * r + (i + 1) % r) for i in range(r))
        assert connected_edges(edges, a ^ b)
        assert (a & ~b).bit_count() == (b & ~a).bit_count() == r
        # Checkerboard color class in a single row or column is half a star.
        assert sum(v % 2 == 0 for v in range(r)) == r // 2
        assert r // 2 - 1 >= 2
        # Explicit locally fair or one-hole matching, tail color even.
        q = r // 2
        pi = list(range(r))
        for j in range(q // 2):
            pi[2 * j], pi[2 * j + 1] = pi[2 * j + 1], pi[2 * j]
        S = [(i, pi[i]) for i in range(r)]
        if q % 2:
            i = next(i for i, (u, v) in enumerate(S) if (u + v) % 2 == 0)
            S.pop(i)
        assert len({u for u, v in S}) == len({v for u, v in S}) == len(S)
        even = sum((u + v) % 2 == 0 for u, v in S)
        odd = len(S) - even
        assert even == q and odd >= q - 1
        assert even + odd >= r - 1
        print(f"checkerboard r={r}: local=({even},{odd}), "
              f"global per color={even + odd}, long edge deletion={r}")


if __name__ == "__main__":
    tree_checks()
    graphic_checks()
    local_checks()
    fractional_cycle_checks()
    checkerboard_checks()
    print("All finite illustrative checks passed (exact arithmetic).")
