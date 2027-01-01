#!/usr/bin/env python3
"""Finite regression checks for the odd-shore packing and path statements.

Only the Python standard library is required. These checks are not a proof
for unbounded graphs; see README.md for the mathematical argument.
"""
from itertools import combinations
from random import Random


def edge(a, b):
    assert a != b
    return tuple(sorted((a, b)))


def components(vertices, edges):
    adj = {v: set() for v in vertices}
    for u, v in edges:
        assert u in adj and v in adj
        adj[u].add(v)
        adj[v].add(u)
    unseen = set(vertices)
    parts = []
    while unseen:
        root = min(unseen)
        part = {root}
        stack = [root]
        unseen.remove(root)
        while stack:
            for v in adj[stack.pop()] & unseen:
                unseen.remove(v)
                part.add(v)
                stack.append(v)
        parts.append(frozenset(part))
    return parts


def induced(edges, vertices):
    return {uv for uv in edges if uv[0] in vertices and uv[1] in vertices}


def boundary(edges, vertices):
    return {uv for uv in edges if (uv[0] in vertices) != (uv[1] in vertices)}


def betti(vertices, edges):
    return len(edges) - len(vertices) + len(components(vertices, edges))


def check_cubic_three_connected(vertices, edges):
    assert len(vertices) >= 4
    assert all(len(boundary(edges, {v})) == 3 for v in vertices)
    for k in range(3):
        for deleted in combinations(sorted(vertices), k):
            remaining = vertices - set(deleted)
            assert len(components(remaining, induced(edges, remaining))) == 1


def factor(name, offset):
    if name == "K4":
        local_edges = list(combinations(range(4), 2))
        n = 4
    elif name == "K33":
        local_edges = [(a, b) for a in range(3) for b in range(3, 6)]
        n = 6
    elif name == "cube":
        local_edges = [
            (a, a ^ (1 << i)) for a in range(8) for i in range(3)
            if a < (a ^ (1 << i))
        ]
        n = 8
    else:
        raise ValueError(name)
    return set(range(offset, offset + n)), {
        edge(a + offset, b + offset) for a, b in local_edges
    }


def cyclic_shores(vertices, edges):
    shores = set()
    for cut in combinations(sorted(edges), 3):
        parts = components(vertices, edges - set(cut))
        if len(parts) != 2:
            continue
        if all(len(induced(edges, part)) >= len(part) for part in parts):
            assert all(boundary(edges, part) == set(cut) for part in parts)
            shores.update(parts)
    return shores


def neighbors(v, edges):
    return sorted(b if a == v else a for a, b in edges if v in (a, b))


def glued_path(names, seed):
    rng = Random(seed)
    factors = [factor(name, 20 * i) for i, name in enumerate(names)]
    root_left = [None] + [min(vs) for vs, _ in factors[1:]]
    root_right = []
    for i, (vs, _) in enumerate(factors):
        if i == len(factors) - 1:
            root_right.append(None)
        else:
            root_right.append(rng.choice(sorted(vs - {root_left[i]})))
    regions = [
        frozenset(vs - {root_left[i], root_right[i]})
        for i, (vs, _) in enumerate(factors)
    ]
    vertices, edges = factors[0]
    for i in range(1, len(factors)):
        new_vertices, new_edges = factors[i]
        u, v = root_right[i - 1], root_left[i]
        left, right = neighbors(u, edges), neighbors(v, new_edges)
        assert len(left) == len(right) == 3
        rng.shuffle(right)
        old_remaining, new_remaining = vertices - {u}, new_vertices - {v}
        edges = (induced(edges, old_remaining) |
                 induced(new_edges, new_remaining) |
                 {edge(a, b) for a, b in zip(left, right)})
        vertices = old_remaining | new_remaining
    assert vertices == set().union(*regions)
    expected = set()
    prefix = set()
    for region in regions[:-1]:
        prefix.update(region)
        expected.add(frozenset(prefix))
        expected.add(frozenset(vertices - prefix))
    return vertices, edges, expected


def odd_shores(edges, shores):
    return sorted(
        (s for s in shores if betti(s, induced(edges, s)) % 2),
        key=lambda s: (len(s), tuple(sorted(s)))
    )


def disjoint_pair(shores):
    return any(not (a & b) for a, b in combinations(shores, 2))


def no_crossing(vertices, shores):
    for a, b in combinations(shores, 2):
        assert not (a & b and a - b and b - a and vertices - (a | b))


def prescribed_edge_witnesses(vertices, edges):
    """Collect every unique edge in a minimum set with tree complement."""
    assert len(vertices) % 4 == 0
    k = len(vertices) // 4 + 1
    realized = set()
    for j in combinations(sorted(vertices), k):
        inside = induced(edges, set(j))
        if len(inside) != 1:
            continue
        a = vertices - set(j)
        ea = induced(edges, a)
        if len(ea) == len(a) - 1 and len(components(a, ea)) == 1:
            realized.update(inside)
    return realized


def score(vertices, edges, deleted):
    parts = components(vertices, edges - deleted)
    odd = sum((len(induced(edges - deleted, c)) - len(c) + 1) % 2
              for c in parts)
    even = len(parts) - odd
    return even + 2 * odd - len(deleted) - 1


def check_exposed_all_subsets(vertices, edges, uv, odd):
    remaining = vertices - set(uv)
    h_edges = induced(edges, remaining)
    ordered = sorted(h_edges)
    assert betti(remaining, h_edges) % 2 == 0
    checked = restored_nontrivial = 0
    for mask in range(1 << len(ordered)):
        deleted = {uv2 for i, uv2 in enumerate(ordered) if mask >> i & 1}
        parts = components(remaining, h_edges - deleted)
        restored = {
            uv2 for uv2 in deleted
            if not any(uv2[0] in c and uv2[1] in c for c in parts)
        }
        before = score(remaining, h_edges, deleted)
        after = score(remaining, h_edges, restored)
        assert after >= before
        assert after <= 0 and before <= 0
        restored_nontrivial += (restored != deleted)
        o = sum((len(induced(h_edges, c)) - len(c) + 1) % 2 for c in parts)
        e = len(parts) - o
        b = 0
        for part in parts:
            if (len(induced(h_edges, part)) - len(part) + 1) % 2:
                if len(boundary(edges, part)) == 3:
                    assert part in odd
                    b += 1
        assert b <= 1
        t = len(restored)
        assert sum(len(boundary(edges, c)) for c in parts) == 2 * t + 4
        assert 2 * t + 4 >= 3 * e + 4 * o - b
        assert t % 2 == (e - 1) % 2
        assert t >= 2 * o + e - 1
        checked += 1
    return checked, restored_nontrivial


def main():
    algebra = 0
    for e in range(11):
        for o in range(11):
            if e + o == 0:
                continue
            for b in range(min(o, 1) + 1):
                for t in range(51):
                    if (2*t+4 >= 3*e+4*o-b and
                            t % 2 == (e-1) % 2):
                        assert t >= e + 2*o - 1
                        algebra += 1

    for name in ("K4", "K33", "cube"):
        vs, es = factor(name, 0)
        check_cubic_three_connected(vs, es)
        assert not cyclic_shores(vs, es)

    cases = [
        ("K4",),
        ("cube",),
        ("K4", "K4", "K4"),
        ("K4", "K4", "K4", "K4", "K4"),
        ("K4", "K33", "K4", "K33", "K4"),
        ("cube", "K33", "K4", "K4"),
        ("cube", "cube", "cube"),
    ]
    graphs = shores_checked = eligible_checked = x_checked = repairs = 0
    for names in cases:
        seeds = (3,) if len(names) == 1 else (3, 17, 47)
        for seed in seeds:
            vs, es, expected = glued_path(names, seed)
            check_cubic_three_connected(vs, es)
            assert len(vs) % 4 == 0
            shores = cyclic_shores(vs, es)
            assert shores == expected
            no_crossing(vs, shores | {frozenset({v}) for v in vs})
            odd = odd_shores(es, shores)
            assert len(odd) * 2 == len(shores)
            assert not any(
                not (a & b or b & c or a & c)
                for a, b, c in combinations(odd, 3)
            )
            if odd:
                minimum = odd[0]
                assert not any(s < minimum for s in odd)
                x = min(minimum)
                assert not disjoint_pair([s for s in odd if x not in s])
            else:
                x = min(vs)
            eligible = {
                uv for uv in es
                if not disjoint_pair([s for s in odd if s.isdisjoint(uv)])
            }
            assert all(uv in eligible for uv in es if x in uv)
            assert eligible <= prescribed_edge_witnesses(vs, es)
            if len(vs) <= 12:
                uv = min(uv for uv in es if x in uv)
                checked, changed = check_exposed_all_subsets(vs, es, uv, odd)
                x_checked += checked
                repairs += changed
            graphs += 1
            shores_checked += len(shores)
            eligible_checked += len(eligible)

    print("Finite regression checks (not proofs of unbounded statements)")
    print("Cut inequality/parity integer tuples:", algebra)
    print("Three base factors; cubic and 3-connected with no cyclic 3-cut: PASS")
    print("Path instances:", graphs)
    print("Exact cyclic cut shores:", shores_checked)
    print("Edges with the lemma's hypothesis, verified by independent partition enumeration:",
          eligible_checked)
    print("Exposed-graph edge deletion subsets checked exhaustively:", x_checked)
    print("Nontrivial internal-edge restorations checked:", repairs)
    print("PASS")


if __name__ == "__main__":
    main()
