#!/usr/bin/env python3
"""Exact offline certificate for C8 in degree-three-critical graphs.

Two independent finite enumerators: one adds one edge at a time, the other
introduces a whole chain of designated longest-path parents. The mathematical
height reduction and completeness arguments are in proof.md.
"""
from collections import Counter


def fine(height, arity):
    """One-edge enumeration, incremental bit-mask simple-path pruning."""
    ranks = list(range(height + 1))
    root = height
    adj = [0] * len(ranks)
    children = [[] for _ in ranks]

    def add(u, v):
        assert u != v and not (adj[u] >> v & 1)
        adj[u] |= 1 << v
        adj[v] |= 1 << u

    def remove(u, v):
        adj[u] ^= 1 << v
        adj[v] ^= 1 << u

    for i in range(1, height + 1):
        add(i, i - 1)
        children[i].append(i - 1)

    stat, chosen, leaves, mindeg, critical = (Counter() for _ in range(5))

    def path(u, target, length, used):
        # target may be reached only by the final edge; used includes u.
        if length == 1:
            return bool(adj[u] >> target & 1)
        options = adj[u] & ~used & ~(1 << target)
        while options:
            bit = options & -options
            options -= bit
            if path(bit.bit_length() - 1, target, length - 1, used | bit):
                return True
        return False

    def critical_after_deletions():
        n = len(adj)
        for omitted in range(n):
            live = ((1 << n) - 1) ^ (1 << omitted)
            while live:
                low = 0
                for v in range(n):
                    if (live >> v & 1) and (adj[v] & live).bit_count() < 3:
                        low |= 1 << v
                if not low:
                    return False
                live ^= low
        return True

    def dfs():
        stat["calls"] += 1
        unresolved = [
            v for v, r in enumerate(ranks)
            if r >= 2 and len(children[v]) < (arity if v == root else 2)
        ]
        if not unresolved:
            n = len(adj)
            leaves[n] += 1
            assert sum(a.bit_count() for a in adj) // 2 == 2 * n - 5 + arity
            if arity == 3 and min(a.bit_count() for a in adj) >= 3:
                mindeg[n] += 1
                if critical_after_deletions():
                    critical[n] += 1
            return
        u = min(unresolved, key=lambda v: (ranks[v], v))
        h, n = ranks[u], len(adj)
        chosen[h] += 1
        first = not children[u]
        assert first or ranks[children[u][0]] == h - 1
        # All old labels, then one fresh label for each admissible rank.
        for v in range(n + h):
            if v < n:
                if ranks[v] >= h or (first and ranks[v] != h - 1):
                    continue
                if v in children[u]:
                    continue
                stat["old_attempts"] += 1
                if path(u, v, 7, 1 << u):
                    stat["rejected"] += 1
                    continue
                add(u, v)
                children[u].append(v)
                dfs()
                children[u].pop()
                remove(u, v)
            else:
                r = v - n
                # Ranks 0 and 1 already have their unique vertex.
                if r < 2 or (first and r != h - 1):
                    continue
                stat["new_attempts"] += 1
                ranks.append(r)
                adj.append(0)
                children.append([])
                add(u, n)
                children[u].append(n)
                dfs()
                children[u].pop()
                remove(u, n)
                children.pop()
                adj.pop()
                ranks.pop()

    dfs()
    assert stat["calls"] == 1 + stat["old_attempts"] + stat["new_attempts"] - stat["rejected"]
    return stat, chosen, leaves, mindeg, critical


def chain(height, arity):
    """Fresh-parent-chain enumeration with full-graph cycle testing.

    Different graph representation and independent direct subset criticality
    test. Repeated labelled completions are counted, not deduplicated.
    """
    root = height
    stat, chosen, leaves, mindeg, critical = (Counter() for _ in range(5))

    def edge(u, v):
        return (min(u, v), max(u, v))

    def adjacency(n, edges):
        nbs = [set() for _ in range(n)]
        for u, v in edges:
            nbs[u].add(v)
            nbs[v].add(u)
        return nbs

    def has_c8(n, edges):
        if n < 8:
            return False
        nbs = adjacency(n, edges)
        # A cycle is found from its least-labelled vertex. All seven
        # subsequent vertices must be distinct and larger than that start.
        for start in range(n):
            def walk(v, route):
                if len(route) == 8:
                    return start in nbs[v]
                return any(
                    walk(w, route + (w,))
                    for w in nbs[v] if w > start and w not in route
                )
            if walk(start, (start,)):
                return True
        return False

    def critical_by_subsets(nbs):
        n = len(nbs)
        for mask in range(1, (1 << n) - 1):
            subset = {i for i in range(n) if mask >> i & 1}
            if all(len(nbs[i] & subset) >= 3 for i in subset):
                return False
        return True

    def dfs(ranks, edges, extra):
        stat["calls"] += 1
        n = len(ranks)
        unresolved = [i for i, k in enumerate(extra) if k]
        if not unresolved:
            leaves[n] += 1
            assert len(edges) == 2 * n - 5 + arity
            nbs = adjacency(n, edges)
            if arity == 3 and min(map(len, nbs)) >= 3:
                mindeg[n] += 1
                if critical_by_subsets(nbs):
                    critical[n] += 1
            return
        u = min(unresolved, key=lambda v: (ranks[v], v))
        h = ranks[u]
        chosen[h] += 1
        remaining = list(extra)
        remaining[u] -= 1

        def visit(new_ranks, new_edges, new_extra, kind):
            stat[kind + "_attempts"] += 1
            if has_c8(len(new_ranks), new_edges):
                stat["rejected"] += 1
            else:
                dfs(new_ranks, new_edges, new_extra)

        # Attach the additional outgoing edge to a previously named vertex.
        for z, r in enumerate(ranks):
            if r >= h:
                continue
            if edge(u, z) not in edges:
                visit(ranks, edges | {edge(u, z)}, tuple(remaining), "old")
            # Otherwise introduce an unknown child of rank k and its chain
            # descending through fresh parents to a first named vertex z.
            # The unique vertex of rank 1 is already present.
            if r >= 1:
                for k in range(r + 1, h):
                    length = k - r
                    vs = tuple(range(n, n + length))
                    new_edges = set(edges)
                    below = z
                    for v in vs:
                        new_edges.add(edge(below, v))
                        below = v
                    new_edges.add(edge(u, below))
                    visit(
                        ranks + tuple(range(r + 1, k + 1)),
                        frozenset(new_edges),
                        tuple(remaining) + (1,) * length,
                        "new",
                    )

    ranks = tuple(range(height + 1))
    edges = frozenset(edge(i, i - 1) for i in range(1, height + 1))
    extra = [0, 0] + [1] * (height - 1)
    extra[root] = arity - 1
    dfs(ranks, edges, tuple(extra))
    assert stat["calls"] == 1 + stat["old_attempts"] + stat["new_attempts"] - stat["rejected"]
    return stat, chosen, leaves, mindeg, critical


EXPECTED = {
    # h, arity: fine calls, chain calls, prunes, leaves, min-degree>=3,
    # critical completions, indexed by graph order.
    (7, 2): (4393, 627, 5751, {}, {}, {}),
    (2, 3): (2, 2, 0, {}, {}, {}),
    (3, 3): (20, 16, 0, {4: 2, 5: 4, 6: 1},
             {4: 2, 5: 4, 6: 1}, {4: 2, 5: 4, 6: 1}),
    (4, 3): (455, 314, 106, {5: 12, 6: 48, 7: 138, 8: 4},
             {5: 8, 6: 40, 7: 136, 8: 4}, {5: 8, 6: 40, 7: 112}),
    (5, 3): (1911, 863, 1245, {6: 72, 7: 488, 8: 22},
             {6: 48, 7: 392, 8: 6}, {6: 48, 7: 324}),
    (6, 3): (3848, 924, 3983, {7: 480, 8: 44},
             {7: 336, 8: 4}, {7: 272}),
}


def show(c):
    return ",".join(f"{n}:{c[n]}" for n in sorted(c)) or "-"


def main():
    print("NPS Problem 6.1, first unknown even length: exact C8 certificate")
    print("h  root-out  fine calls  chain calls  rejected  complete by order")
    all_critical = Counter()
    for (h, arity), expected in EXPECTED.items():
        f, fc, fl, fd, fk = fine(h, arity)
        c, cc, cl, cd, ck = chain(h, arity)
        assert (fl, fd, fk) == (cl, cd, ck)
        assert (f["calls"], c["calls"], f["rejected"], dict(fl), dict(fd), dict(fk)) == expected
        assert f["rejected"] == c["rejected"]
        if (h, arity) == (7, 2):
            assert not fl
            assert dict(fc) == {2: 1668, 3: 1112, 4: 738, 5: 455, 6: 268, 7: 152}
            assert dict(cc) == {2: 238, 3: 71, 4: 15, 5: 35, 6: 116, 7: 152}
        else:
            assert all(n <= 8 for n in fl)
            assert all(n <= 7 for n in fk)
            all_critical.update(fk)
        print(f"{h:1d}  {arity:8d}  {f['calls']:10d}  {c['calls']:11d}  {f['rejected']:8d}  {show(fl)}")
        if arity == 3:
            print(f"   min-degree 3 or more: {show(fd)}; degree-3-critical: {show(fk)}")
    assert all_critical and max(all_critical) == 7
    print("Height-7 binary cone: no completion without a simple C8.")
    print("All source cones of heights 2..6: no degree-3-critical completion of order >= 8.")
    print("PASS: finite certificate; mathematical reduction covers all graph orders.")


if __name__ == "__main__":
    main()
