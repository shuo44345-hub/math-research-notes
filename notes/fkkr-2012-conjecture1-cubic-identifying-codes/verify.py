#!/usr/bin/env python3
"""Finite regressions for the port/resource construction; not a proof."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import ceil, floor
from random import Random

rng = Random(201203242027)
stats = Counter()


def components(adj, vertices):
    unseen = set(vertices)
    result = []
    while unseen:
        root = min(unseen)
        seen = {root}
        todo = [root]
        unseen.remove(root)
        while todo:
            v = todo.pop()
            for w in sorted(adj[v] & unseen):
                unseen.remove(w)
                seen.add(w)
                todo.append(w)
        result.append(seen)
    return result


def make_graph(m, edges, T):
    """Build the actual simple cubic graph, with distinct labels on all ports."""
    T = set(T)
    U = set(range(m)) - T
    deg = Counter(x for edge in edges for x in edge)
    if any(a == b for a, b in edges) or any(deg[x] != 3 for x in range(m)):
        return
    if any(v > 1 and not set(edge) <= T for edge, v in Counter(edges).items()):
        return
    blockadj = [set() for _ in range(m)]
    for a, b in edges:
        blockadj[a].add(b)
        blockadj[b].add(a)
    if len(components(blockadj, range(m))) != 1:
        return
    if any((blockadj[a] & blockadj[b] & U) for a, b in edges
           if a in U and b in U):
        return
    # Ordinary vertices are still labelled by their block. Triangle ports
    # use distinct integers >= m, one for each corresponding incident edge.
    ports = {}
    tri = defaultdict(set)
    next_id = m
    for j, edge in enumerate(edges):
        for a in edge:
            if a in T:
                ports[a, j] = next_id
                tri[a].add(next_id)
                next_id += 1
            else:
                ports[a, j] = a
    vertices = U.union(*tri.values())
    adj = {v: set() for v in vertices}

    def add(a, b):
        assert a != b and b not in adj[a]
        adj[a].add(b)
        adj[b].add(a)

    ext = {}
    owner = {}
    for block, pp in tri.items():
        assert len(pp) == 3
        for a, b in combinations(sorted(pp), 2):
            add(a, b)
        for a in pp:
            owner[a] = block
    for j, (a, b) in enumerate(edges):
        x, y = ports[a, j], ports[b, j]
        add(x, y)
        if a in T:
            ext[x] = y
        if b in T:
            ext[y] = x
    assert all(len(adj[v]) == 3 for v in vertices)
    assert len(components(adj, vertices)) == 1
    N = {v: adj[v] | {v} for v in vertices}
    assert len({frozenset(q) for q in N.values()}) == len(vertices)
    actual_triangles = {
        frozenset((v, a, b))
        for v in vertices
        for a, b in combinations(sorted(adj[v]), 2)
        if a in adj[b]
    }
    assert actual_triangles == {frozenset(v) for v in tri.values()}
    return U, T, adj, N, tri, ext, owner, ports


def factor(m, edges):
    # Match directed copies of the physical edges, not just block pairs.
    available = {x: [] for x in range(m)}
    for j, (a, b) in enumerate(edges):
        available[a].append((b, j))
        available[b].append((a, j))
    all_arcs = {(a, b, j) for a in range(m) for b, j in available[a]}
    result = []
    for d in (3, 2, 1):
        assert all(len(x) == d for x in available.values())
        incoming = {}

        def augment(a, seen):
            for b, j in available[a]:
                if b in seen:
                    continue
                seen.add(b)
                if b not in incoming or augment(incoming[b][0], seen):
                    incoming[b] = (a, j)
                    return True
            return False

        order = list(range(m))
        rng.shuffle(order)
        for a in order:
            assert augment(a, set())
        match = {a: (b, j) for b, (a, j) in incoming.items()}
        assert set(match) == set(range(m)) and set(incoming) == set(range(m))
        for a, (b, j) in match.items():
            available[a].remove((b, j))
        result.append(match)
    assert {(a, b, j) for match in result for a, (b, j) in match.items()} == all_arcs
    assert sum(len(match) for match in result) == len(all_arcs)
    assert all(not row for row in available.values())
    return result


def valid_code(N, code):
    I = [q & code for q in N.values()]
    return all(I) and len(set(map(frozenset, I))) == len(N)


def edge_addition_check(adj, N, tri):
    F = {v: set(row) for v, row in adj.items()}
    removed = []
    for pp in tri.values():
        a, b = sorted(pp)[:2]
        F[a].remove(b)
        F[b].remove(a)
        removed.append((a, b))
    assert len(components(F, F)) == 1
    assert all(not (F[a] & F[b]) for a in F for b in F[a])
    NF = {v: row | {v} for v, row in F.items()}
    # A greedy code for F suffices to check the signature-count lemma.
    C = set(F)
    assert valid_code(NF, C)
    for v in sorted(F):
        if valid_code(NF, C - {v}):
            C.remove(v)
    start = len(C)

    def traces(neigh):
        return {v: frozenset((row | {v}) & C) for v, row in neigh.items()}

    prev = traces(F)
    for a, b in removed:
        F[a].add(b)
        F[b].add(a)
        nxt = traces(F)
        assert all(nxt.values())
        assert sum(prev[v] != nxt[v] for v in F) <= 2
        assert len(set(nxt.values())) >= len(set(prev.values())) - 2
        stats["edge restoration steps"] += 1
        prev = nxt
    assert F == adj
    assert len(set(prev.values())) >= len(F) - 2 * len(removed)
    while len(set(prev.values())) != len(F):
        groups = {}
        for v in sorted(F):
            signature = prev[v]
            if signature in groups:
                u = groups[signature]
                break
            groups[signature] = v
        witness = min(N[u] ^ N[v])
        assert witness not in C
        C.add(witness)
        nxt = traces(F)
        assert len(set(nxt.values())) > len(set(prev.values()))
        stats["witness repairs"] += 1
        prev = nxt
    assert len(C) <= start + 2 * len(removed)
    assert valid_code(N, C)


def smallest_code(N):
    V = sorted(N)
    for k in range(1, len(V) + 1):
        for code in combinations(V, k):
            if valid_code(N, set(code)):
                return k
    raise AssertionError("identifiability required")


def check(m, edges, T, category, brute=False):
    edges = tuple(sorted(tuple(sorted(e)) for e in edges))
    data = make_graph(m, edges, T)
    if data is None:
        return False
    U, T, adj, N, tri, ext, owner, ports = data
    u, t = len(U), len(T)
    n = len(adj)
    eU = sum(len(adj[v] & U) for v in U) // 2
    h = 3 * u - 2 * eU
    assert h == sum(ext[v] in U for v in ext)
    comps = components(adj, U)
    iso = {next(iter(P)) for P in comps if len(P) == 1}
    pairs = [P for P in comps if len(P) == 2]
    i, p = len(iso), len(pairs)
    assert n == 3 * t + u
    matches = factor(m, edges)
    match = min(matches, key=lambda M: sum(a in T and b in U
                                           for a, (b, j) in M.items())).copy()
    intoU = sum(a in T and b in U for a, (b, j) in match.items())
    assert 3 * intoU <= h
    for a in sorted(T):
        b, j = match[a]
        if b in T and a < b and match[b][0] == a:
            if match[b][1] != j:
                stats["normalizations"] += 1
            match[b] = (a, j)
    assert set(b for b, j in match.values()) == set(range(m))
    assert intoU == sum(a in T and b in U for a, (b, j) in match.items())
    for a, (b, j) in match.items():
        assert set(edges[j]) == {a, b}
    D0 = {ports[a, j] for a, (b, j) in match.items() if a in T}
    C0 = set(adj) - D0
    assert len(D0) == t and U <= C0
    assert all(len({ext[v] for v in tri[a]} & D0) <= 1 for a in T)
    Q = {v for v in C0 if v in ext and ext[v] in U}
    assert 3 * len(Q) >= 2 * h
    cand = {a: sorted(tri[a] & Q) for a in T}
    qU = {x: sorted(adj[x] & Q) for x in U}
    assert all(len(qU[x]) == 2 for x in iso)
    pair_candidates = [set().union(*(set(qU[x]) for x in P)) for P in pairs]
    assert all(len(v) >= 2 for v in pair_candidates)
    pc_of = {v: k for k, row in enumerate(pair_candidates) for v in row}

    # Construct exactly the three types of groups from the paper.
    gs = {}
    group_rows = []

    def add_group(vs):
        assert 1 <= len(vs) <= 2 and not set(vs) & set(gs)
        for v in vs:
            gs[v] = len(group_rows)
        group_rows.append(set(vs))

    for a in sorted(T):
        if len(cand[a]) == 2:
            add_group(cand[a])
    for a in sorted(T):
        if len(cand[a]) != 1:
            continue
        v = cand[a][0]
        if v in gs:
            continue
        mate = next(iter(tri[a] & C0 - {v}))
        w = ext[mate]
        b = owner[w]
        if len(cand[b]) == 1 and w in C0:
            v2 = cand[b][0]
            assert w != v2 and v2 not in gs
            add_group([v, v2])
        else:
            add_group([v])
    assert set(gs) == Q
    assert set.union(set(), *group_rows) == Q
    assert sum(map(len, group_rows)) == len(Q)

    singles = []
    bundles = []
    same = []
    for x in sorted(U):
        if x not in iso:
            singles.extend((v,) for v in qU[x])
        else:
            a, b = qU[x]
            if gs[a] == gs[b]:
                same.append(x)
                singles.extend([(a,), (b,)])
            else:
                bundles.append((a, b))
    actions = singles + bundles
    rng.shuffle(actions)
    chosen = set()
    used = set()
    usage = Counter()

    def feasible(act):
        groups = {gs[v] for v in act}
        if len(groups) != len(act) or groups & used:
            return False
        trial = Counter(pc_of[v] for v in act if v in pc_of)
        return all(usage[k] + qtd <= len(pair_candidates[k]) - 1
                   for k, qtd in trial.items())

    for act in actions:
        if feasible(act):
            chosen.update(act)
            used.update(gs[v] for v in act)
            usage.update(pc_of[v] for v in act if v in pc_of)
    assert not any(feasible(act) for act in actions)

    def verify_selection(S):
        assert S <= Q
        assert len({gs[v] for v in S}) == len(S)
        assert all(len(S & P) <= len(P) - 1 for P in pair_candidates)
        for x in iso:
            a, b = qU[x]
            if gs[a] != gs[b]:
                assert (a in S) == (b in S)
        C = C0 - S
        assert len(C) == 2 * t + u - len(S)
        for a in T:
            assert len(tri[a] & C) in (1, 2)
            assert len({ext[v] for v in tri[a]} - C) <= 1
        assert valid_code(N, C), (m, edges, sorted(T), sorted(S))
        stats["trace checks"] += len(N)
        return C

    # Count all three kinds of unused-group obstructions independently.
    used_unchosen = {v for v in Q - chosen if gs[v] in used}
    free_unchosen = Q - chosen - used_unchosen
    assert len(used_unchosen) <= len(chosen)
    for v in free_unchosen:
        x = ext[v]
        if x in iso:
            assert any(gs[w] in used for w in qU[x] if w != v)
        else:
            assert v in pc_of and usage[pc_of[v]] == len(pair_candidates[pc_of[v]]) - 1
    assert sum(ext[v] in iso for v in free_unchosen) <= i
    assert sum(ext[v] not in iso for v in free_unchosen) <= p
    s = len(chosen)
    assert len(Q) <= 2 * s + p + i
    C = verify_selection(chosen)
    bound = 2 * t + u - max(0, ceil(Fraction(h, 3) - Fraction(i + p, 2)))
    assert bound == min(2 * t + u, 2 * t + floor(Fraction(2 * eU, 3)
                                                       + Fraction(i + p, 2)))
    assert len(C) <= bound
    if 4 * eU <= 4 * u - 3 * (i + p):
        assert 3 * len(C) <= 2 * n
        stats["density condition"] += 1
    if all(sum(len(adj[x] & P) for x in P) <= 2 * len(P) for P in comps):
        assert 4 * eU <= 4 * u - 3 * (i + p)
        stats["pseudoforest"] += 1
        if any(len(adj[x] & U) == 3 for x in U):
            stats["pseudoforest cubic interior"] += 1

    if eU == 0:
        stats["independent"] += 1
        S = {qU[x][0] for x in same}
        active = iso - set(same)
        aux = {x: set() for x in active}
        group_users = defaultdict(set)
        for x in active:
            for v in qU[x]:
                group_users[gs[v]].add(x)
        for xs in group_users.values():
            for x, y in combinations(sorted(xs), 2):
                aux[x].add(y)
                aux[y].add(x)
        assert all(len(row) <= 2 for row in aux.values())
        assert not {gs[v] for v in S} & set(group_users)
        g = len(active)
        count = 0
        while active:
            x = min(active)
            S.update(qU[x])
            active -= {x} | aux[x]
            count += 1
        assert 3 * count >= g
        code = verify_selection(S)
        assert len(code) <= 2 * t + u // 3
        if not u:
            assert len(code) == 2 * t
            stats["all triangle old exact class"] += 1
        if brute:
            assert smallest_code(N) <= len(code)
    elif brute:
        assert smallest_code(N) <= len(C)
    edge_addition_check(adj, N, tri)
    stats["same group isolates"] += len(same)
    stats["K2 components"] += p
    stats["resource groups"] += len(group_rows)
    stats["instances"] += 1
    stats[category] += 1
    if t and u:
        stats["mixed"] += 1
    return True


def all_multigraphs(m):
    """All labelled loopless cubic multigraphs, using nondecreasing edges."""
    def row_options(remaining, a, start, amount, partial):
        if not amount:
            yield partial
            return
        for b in range(start, m):
            if remaining[b] > partial.count(b):
                yield from row_options(remaining, a, b, amount - 1, partial + [b])

    def go(a, remaining, result):
        if a == m:
            if not any(remaining):
                yield tuple(result)
            return
        for row in row_options(remaining, a, a + 1, remaining[a], []):
            nxt = remaining.copy()
            nxt[a] = 0
            for b in row:
                nxt[b] -= 1
            yield from go(a + 1, nxt, result + [(a, b) for b in row])
    yield from go(0, [3] * m, [])


def main():
    # Named exact old case and genuinely mixed base examples.
    assert check(2, [(0, 1)] * 3, {0, 1}, "named", brute=True)
    k4 = list(combinations(range(4), 2))
    assert check(4, k4, set(range(4)), "named", brute=True)
    assert check(4, k4, {0, 1}, "named", brute=True)
    k33 = [(a, b) for a in range(3) for b in range(3, 6)]
    assert check(6, k33, {0, 1, 2}, "named", brute=True)
    assert check(6, k33, set(), "named", brute=True)

    # One central ordinary degree-three vertex, three ordinary leaves of
    # G[U], and four triangle blocks completing a cubic contracted graph.
    # The induced U is a tree, so tests beyond maximum degree two in G[U].
    edges = [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5),
             (2, 5), (2, 6), (3, 6), (3, 7),
             (4, 7), (4, 7), (5, 6)]
    assert check(8, edges, {4, 5, 6, 7}, "named")

    for m in (2, 4, 6):
        for edges in all_multigraphs(m):
            for mask in range(1 << m):
                check(m, edges, {x for x in range(m) if mask >> x & 1}, "exhaustive")

    for m in (8, 12, 20, 36):
        accepted = 0
        attempts = 0
        while accepted < 180:
            attempts += 1
            assert attempts < 50000
            stubs = [x for x in range(m) for _ in range(3)]
            rng.shuffle(stubs)
            edges = list(zip(stubs[::2], stubs[1::2]))
            numerator = rng.randrange(1, 10)
            T = {x for x in range(m) if rng.randrange(10) < numerator}
            accepted += check(m, edges, T, "seeded")
    assert stats["normalizations"] and stats["same group isolates"]
    assert stats["K2 components"] and stats["pseudoforest cubic interior"]
    print("Named graphs:", stats["named"])
    print("Exhaustive compressed-graph expansions:", stats["exhaustive"])
    print("Seeded compressed-graph expansions:", stats["seeded"])
    print("Accepted instances:", stats["instances"], "; mixed:", stats["mixed"])
    print("Actual identifying signatures checked:", stats["trace checks"])
    print("Resource groups:", stats["resource groups"],
          "; matching parallel-edge normalizations:", stats["normalizations"])
    print("Isolated vertices with a shared resource:", stats["same group isolates"],
          "; ordinary K2 components:", stats["K2 components"])
    print("Density-condition instances:", stats["density condition"])
    print("Ordinary pseudoforests:", stats["pseudoforest"],
          "; with ordinary cubic interior:", stats["pseudoforest cubic interior"])
    print("Independent ordinary parts:", stats["independent"],
          "; all-triangle old exact class:", stats["all triangle old exact class"])
    print("Edge restoration steps:", stats["edge restoration steps"],
          "; witness repairs:", stats["witness repairs"])
    print("PASS (finite regressions only; the mathematical proof is all-input)")


if __name__ == "__main__":
    main()
