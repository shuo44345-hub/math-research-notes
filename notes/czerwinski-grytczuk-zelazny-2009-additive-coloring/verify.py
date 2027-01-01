#!/usr/bin/env python3
"""Finite exact regression checks for the two bipartite constructions.

This is not an exhaustive test of the conjecture or a proof by a
bounded search. The infinite-class proofs are in README.md.
"""

from collections import Counter


def need(condition, message):
    if not condition:
        raise AssertionError(message)


def graph(n, edges):
    adj = [set() for _ in range(n)]
    for a, b in edges:
        need(0 <= a < n and 0 <= b < n and a != b, "bad edge")
        need(b not in adj[a], "repeated edge")
        adj[a].add(b)
        adj[b].add(a)
    return adj


def bipartite(adj, side):
    need(len(side) == len(adj) and set(side) <= {0, 1}, "bad side list")
    need(all(side[a] != side[b] for a, ns in enumerate(adj) for b in ns),
         "graph or supplied bipartition not bipartite")


def all_sums(adj, f):
    need(len(f) == len(adj) and set(f) <= {1, 2}, "non-binary labeling")
    return [sum(f[w] for w in ns) for ns in adj]


def check_coloring(adj, f):
    sums = all_sums(adj, f)
    need(all(sums[a] != sums[b] for a, ns in enumerate(adj) for b in ns),
         "adjacent equal sums")


def one_side_hypothesis(adj, side):
    return all(len(ns) <= 3 for v, ns in enumerate(adj) if side[v] == 1)


def one_side_labels(adj, side):
    """Theorem 2; side 1 has maximum degree at most three."""
    need(one_side_hypothesis(adj, side), "one-side hypothesis")
    f = []
    for v, ns in enumerate(adj):
        leaf_exception = (len(ns) == 1 and len(adj[next(iter(ns))]) == 2)
        f.append(2 if side[v] == 1 or leaf_exception else 1)
    check_coloring(adj, f)
    return f


def high_hypothesis(adj, side):
    """Theorem 1 for part A=0, B=1, high set H."""
    d = [len(ns) for ns in adj]
    h = [sum(d[w] >= 3 for w in ns) for ns in adj]
    for b, ns in enumerate(adj):
        if side[b] != 1 or d[b] < 3:
            continue
        sb = 2 * d[b] - h[b]
        if h[b] < d[b] and sb <= 4:
            return False
        for a in ns:
            if d[a] >= 3 and 2 * d[a] == sb:
                return False
    return True


def hh_labels(length, left, right):
    """High-to-high path, already oriented A to B if length odd."""
    need(length >= 2 and left in (1, 2) and right in (1, 2), "HH input")
    f = [left] + [2 if i % 2 else 1 for i in range(1, length)] + [right]
    if length % 2:
        need((left, right) == (1, 2), "odd HH orientation")
        f[-2] = 2
    else:
        need(left == right, "even HH endpoints")
    need(f[1] == f[-2] == 2, "HH attachment labels")
    return f


def hl_labels(length, high):
    """High-to-leaf path, oriented from high vertex."""
    need(length >= 1 and high in (1, 2), "HL input")
    f = [high] + [2 if i % 2 else 1 for i in range(1, length)] + [2]
    need(f[1] == 2, "HL attachment label")
    return f


def check_path_templates():
    total_hh = total_hl = 0
    for length in range(2, 81):
        endpoints = [(1, 2)] if length % 2 else [(1, 1), (2, 2)]
        for a, b in endpoints:
            f = hh_labels(length, a, b)
            interior = [f[i - 1] + f[i + 1] for i in range(1, length)]
            need(all(s <= 4 for s in interior), "HH sum range")
            need(all(a != b for a, b in zip(interior, interior[1:])),
                 "HH interior edge")
            total_hh += 1
    for length in range(1, 81):
        for a in (1, 2):
            f = hl_labels(length, a)
            low = [f[i - 1] + f[i + 1] for i in range(1, length)]
            low.append(f[-2])
            need(all(s <= 4 for s in low), "HL sum range")
            need(all(a != b for a, b in zip(low, low[1:])), "HL low edge")
            total_hl += 1
    return total_hh, total_hl


def high_labels(adj, side):
    """Actual graph traversal implementing Theorem 1."""
    bipartite(adj, side)
    need(high_hypothesis(adj, side), "high hypothesis")
    d = [len(ns) for ns in adj]
    h = [sum(d[w] >= 3 for w in ns) for ns in adj]
    f = [(1 if side[v] == 0 else 2) if d[v] >= 3 else 0
         for v in range(len(adj))]
    chains = Counter()

    # For each high-to-low edge not traversed before, walk along the
    # low chain until another high vertex (possibly the same high
    # vertex) or a leaf. Different chains share no low vertices.
    for start in range(len(adj)):
        if d[start] < 3:
            continue
        for first in sorted(adj[start]):
            if d[first] >= 3 or f[first] != 0:
                continue
            vertices = [start, first]
            prev, cur = start, first
            while d[cur] == 2:
                nxts = adj[cur] - {prev}
                need(len(nxts) == 1, "chain continuation")
                nxt = next(iter(nxts))
                vertices.append(nxt)
                prev, cur = cur, nxt
                if d[cur] >= 3:
                    break
                need(len(vertices) <= len(adj) + 1, "chain repeated low vertex")
            length = len(vertices) - 1
            if d[cur] >= 3:
                if length % 2 and side[start] == 1:
                    vertices.reverse()
                labels = hh_labels(length, f[vertices[0]], f[vertices[-1]])
                chains["HH_return" if start == cur else
                       ("HH_odd" if length % 2 else "HH_even")] += 1
            else:
                need(d[cur] == 1, "chain must terminate at a leaf")
                labels = hl_labels(length, f[start])
                chains["HL_odd" if length % 2 else "HL_even"] += 1
            for v, label in zip(vertices, labels):
                if d[v] >= 3:
                    need(f[v] == label, "high endpoint mismatch")
                else:
                    need(f[v] == 0, "low vertex assigned twice")
                    f[v] = label

    # Unassigned low vertices are entire components disjoint from H;
    # use the one-side construction there (both sides have degree <=2).
    remaining = {v for v, label in enumerate(f) if label == 0}
    need(all(d[v] <= 2 and adj[v] <= remaining for v in remaining),
         "unassigned component meets assigned vertex")
    for v in remaining:
        leaf_exception = (d[v] == 1 and d[next(iter(adj[v]))] == 2)
        f[v] = 2 if side[v] == 1 or leaf_exception else 1

    # Verify the local high formulas as well as all actual edge sums.
    sums = all_sums(adj, f)
    for v, ns in enumerate(adj):
        if d[v] >= 3:
            need(all(f[w] == 2 for w in ns if d[w] <= 2), "low attachment")
            expected = 2 * d[v] - (h[v] if side[v] == 1 else 0)
            need(sums[v] == expected, "high sum formula")
    check_coloring(adj, f)
    return f, chains


def exhaustive_four_by_four():
    n = 8
    side = [0] * 4 + [1] * 4
    pairs = [(a, b) for a in range(4) for b in range(4, 8)]
    counts = Counter()
    for mask in range(1 << len(pairs)):
        adj = graph(n, (e for i, e in enumerate(pairs) if mask & (1 << i)))
        counts["graphs"] += 1
        for s in (side, [1 - x for x in side]):
            if one_side_hypothesis(adj, s):
                one_side_labels(adj, s)
                counts["one_side_oriented"] += 1
            if high_hypothesis(adj, s):
                high_labels(adj, s)
                counts["high_oriented"] += 1
    return counts


def subdivision(n, edges, side, lengths):
    """Replace edges of a core by disjoint paths of stipulated length."""
    s = list(side)
    out = []
    for (a, b), length in zip(edges, lengths):
        need(length >= 2 and ((side[a] != side[b]) == (length % 2 == 1)),
             "subdivision parity")
        prev = a
        for j in range(1, length):
            v = len(s)
            s.append(side[a] ^ (j % 2))
            out.append((prev, v))
            prev = v
        out.append((prev, b))
    adj = graph(len(s), out)
    bipartite(adj, s)
    return adj, s


class ExactBits:
    """Small deterministic unsigned-integer LCG for regression inputs."""
    def __init__(self):
        self.state = 20270101

    def take(self, bound):
        need(bound > 0, "bad generator bound")
        self.state = (1664525 * self.state + 1013904223) & 0xffffffff
        return (self.state >> 8) % bound


def subdivision_tests():
    rng = ExactBits()
    counts = Counter()
    for i in range(180):
        n = 5 + (i % 17)
        side = [rng.take(2) for _ in range(n)]
        # An arbitrary simple core, not necessarily bipartite.
        edges = [(a, b) for a in range(n) for b in range(a + 1, n)
                 if rng.take(10) < (2 + i % 6)]
        lengths = [2 + 2 * rng.take(4) + (side[a] != side[b]) for a, b in edges]
        adj, s = subdivision(n, edges, side, lengths)
        high = {v for v, ns in enumerate(adj) if len(ns) >= 3}
        need(all(not (adj[v] & high) for v in high), "high not independent")
        for t in (s, [1 - x for x in s]):
            _, chains = high_labels(adj, t)
            counts.update(chains)
            counts["orientations"] += 1
        counts["graphs"] += 1
        counts["max_degree"] = max(counts["max_degree"], max(map(len, adj)))
    # The concrete example: K4,4, paths of length 3 or 5.
    n = 8
    sides = [0] * 4 + [1] * 4
    es = [(a, b) for a in range(4) for b in range(4, 8)]
    adj, s = subdivision(n, es, sides, [5] + [3] * (len(es) - 1))
    for t in (s, [1 - x for x in s]):
        baseline = [1 if a == 0 else 2 for a in t]
        sums = all_sums(adj, baseline)
        need(any(sums[a] == sums[b] for a, ns in enumerate(adj) for b in ns),
             "expected failure of constant-side baseline")
        high_labels(adj, t)
    print("K4,4 mixed odd-length subdivision: both baseline orientations fail; "
          "new construction PASS")
    return counts


def random_bipartite_tests():
    rng = ExactBits()
    counts = Counter()
    chain_counts = Counter()
    for i in range(400):
        a = 3 + i % 17
        b = 3 + (i * 7) % 19
        s = [0] * a + [1] * b
        es = [(v, w) for v in range(a) for w in range(a, a+b)
              if rng.take(20) < 1 + (i % 15)]
        adj = graph(a + b, es)
        for t in (s, [1 - x for x in s]):
            if high_hypothesis(adj, t):
                _, chains = high_labels(adj, t)
                chain_counts.update(chains)
                counts["high_oriented"] += 1
            if one_side_hypothesis(adj, t):
                one_side_labels(adj, t)
                counts["one_side_oriented"] += 1
        counts["graphs"] += 1
    return counts, chain_counts


def return_chain_test():
    # A 4-cycle returning to vertex 0, with a leaf attached to 0 so
    # that it has degree three. Include a separate no-high path.
    adj = graph(8, [(0,1),(1,2),(2,3),(3,0),(0,4),(5,6),(6,7)])
    s = [0,1,0,1,1,0,1,0]
    for t in (s, [1-x for x in s]):
        _, chains = high_labels(adj, t)
        need(chains["HH_return"] == 1 and chains["HL_odd"] == 1,
             "return chain not recognized")


def main():
    hh, hl = check_path_templates()
    print(f"local templates: HH={hh}, HL={hl}; all low edges PASS")
    return_chain_test()
    print("returning chain, attached leaf and separate low path: PASS")
    ex = exhaustive_four_by_four()
    need(ex["graphs"] == 65536, "exhaustive graph count")
    print("all 4x4 bipartite adjacency matrices:", dict(sorted(ex.items())))
    sub = subdivision_tests()
    print("deterministic subdivision graphs:", dict(sorted(sub.items())))
    random_counts, chain_counts = random_bipartite_tests()
    print("deterministic general bipartite graphs:", dict(sorted(random_counts.items())))
    print("their qualifying high-chain types:", dict(sorted(chain_counts.items())))
    print("PASS: only graphs satisfying the stated sufficient conditions were "
          "required to color; all tested ones passed")


if __name__ == "__main__":
    main()
