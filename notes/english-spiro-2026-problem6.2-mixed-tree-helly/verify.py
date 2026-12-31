#!/usr/bin/env python3
"""Finite checks of the tree note, using actual object coverage as reference."""
from functools import lru_cache
from itertools import combinations, product
from math import comb
from random import Random


def C(n, k):
    return comb(n, k) if n >= 0 and 0 <= k <= n else 0


def bound(a, b):
    if not a or not b:
        return a + b + 1
    p = a + b
    return 2*C(p, a)+C(p, a+1)-1-2*C(p-3, a-1)-3*C(p-4, a-2)


def bits(x):
    while x:
        v = x & -x
        yield v
        x ^= v


def adjacency(V, E):
    A = {v: [] for v in V}
    for e in E:
        x, y = tuple(bits(e))
        A[x].append(y)
        A[y].append(x)
    return A


@lru_cache(None)
def cover_masks(V, E, a, b):
    """All allowed actual vertex/edge selections, reduced by inclusion."""
    S = set()
    for i in range(min(a, len(E)) + 1):
        for es in combinations(E, i):
            em = 0
            for e in es:
                em |= e
            for j in range(min(b, len(V)) + 1):
                for vs in combinations(V, j):
                    S.add(em | sum(vs))
    maximal = []
    for m in sorted(S, key=int.bit_count, reverse=True):
        if not any(m & old == m for old in maximal):
            maximal.append(m)
    return tuple(maximal)


def possible(V, E, F, a, b):
    F = tuple(F)
    return any(all(m & S for S in F) for m in cover_masks(V, E, a, b))


def rooted(V, E):
    A = adjacency(V, E)
    root = V[0]
    parent = {root: 0}
    depth = {root: 0}
    Q = [root]
    for v in Q:
        for w in A[v]:
            if w not in parent:
                parent[w] = v
                depth[w] = depth[v] + 1
                Q.append(w)
    assert len(Q) == len(V)
    return A, parent, depth


def greedy(V, E, F, use_edge):
    A, parent, depth = rooted(V, E)
    Q = list(F)
    anchors, objects, tops = [], [], []
    if use_edge and len(V) == 1:
        return (), (), ()
    while Q:
        top = lambda S: min(bits(S), key=lambda x: (depth[x], x))
        S = max(Q, key=lambda S: (depth[top(S)], -S))
        v = top(S)
        t = v
        if use_edge:
            t |= parent[v] or A[v][0]
        anchors.append(S)
        objects.append(t)
        tops.append(v)
        Q = [R for R in Q if not R & t]
    return tuple(anchors), tuple(objects), tuple(tops)


def pure_certificate(V, E, F, a, b):
    if not b:
        if len(V) == 1:
            return {next(iter(F))}
        A, _, _ = greedy(V, E, F, True)
        assert len(A) > a
        return set(A[:a+1])
    assert not a
    A, _, _ = greedy(V, E, F, False)
    assert len(A) > b
    return set(A[:b+1])


def one_vertex_certificate(V, E, F, a):
    A, M, tops = greedy(V, E, F, True)
    r = len(A)
    assert all(sum(bool(S & e) for S in A) <= 1 for e in E)
    if r >= a+2:
        return set(A[:a+2])
    assert r == a+1
    _, parent, _ = rooted(V, E)
    B = []
    for v, e in zip(tops, M):
        assert parent[v] and e == v | parent[v]
        other = 0
        for f in M:
            if f != e:
                other |= f
        witness = next(S for S in F
                       if S & parent[v] and not S & (v | other))
        B.append(witness)
    return set(A).union(B)


def leaf_mask(V, E):
    return tuple(v for v, N in adjacency(V, E).items() if len(N) == 1)


def path_certificate(V, E, F, a, b):
    adj = adjacency(V, E)
    start = next(v for v in V if len(adj[v]) == 1)
    order = [start]
    while len(order) < len(V):
        w = next(v for v in adj[order[-1]] if v not in order)
        order.append(w)
    pos = {v: i for i, v in enumerate(order)}
    I = [S for S in F if not any(R != S and R & S == R for R in F)]
    I.sort(key=lambda S: min(pos[v] for v in bits(S)))
    L = [min(pos[v] for v in bits(S)) for S in I]
    R = [max(pos[v] for v in bits(S)) for S in I]
    m = len(I)
    vv = [sum(l <= r for l in L) for r in R] + [m]
    ee = [sum(l <= r+1 for l in L) for r in R] + [m]
    D = [[0]*(b+1) for _ in range(a+1)]
    for i in range(a+1):
        for j in range(b+1):
            if i:
                D[i][j] = max(D[i][j], ee[D[i-1][j]])
            if j:
                D[i][j] = max(D[i][j], vv[D[i][j-1]])
    assert D[a][b] < m
    return {I[q] for row in D for q in row}


def small_leaf_certificate(V, E, F, a, b):
    """Input has all leaf singletons and is nonpierceable.
    Use full-budget leaves, the path result, or the special (2,2) argument.
    Return None if the special leaf-count argument does not apply.
    """
    leaf = leaf_mask(V, E)
    p = a + b
    L = len(leaf)
    if L > p:
        return set(leaf[:p+1])
    if L == p:
        bad = set(leaf)
        parents = adjacency(V, E)
        for X in combinations(leaf, a):
            hit = sum(leaf)
            for x in X:
                hit |= parents[x][0]
            bad.add(next(S for S in F if not S & hit))
        return bad
    if L == 2:
        return path_certificate(V, E, F, a, b)
    if (a, b) != (2, 2) or L != 3:
        return None
    bad = set(leaf)
    adj = adjacency(V, E)
    parents = [adj[x][0] for x in leaf]
    inner = [S for S in F if not S & sum(leaf)]
    H0 = [S for S in inner if not any(S & v for v in parents)]
    point_fails = lambda family: not any(
        all(v & S for S in family) for v in V)
    if point_fails(H0):
        D, R = next((D, R) for D, R in combinations(H0, 2) if not D & R)
        bad.update([D, R])
        bridges = [e for e in E if e & D and e & R]
        if not bridges:
            return bad
        assert len(bridges) == 1
        e = bridges[0]
        for v in parents:
            bad.add(next(S for S in inner if not S & (v | e)))
        return bad
    assert len(set(parents)) == 3
    for v in parents:
        Hk = [S for S in inner if S & v and
              not any(S & u for u in parents if u != v)]
        D, R = next((D, R) for D in Hk for R in H0 if not D & R)
        bad.update([D, R])
    remaining_candidates = []
    for v in parents:
        rest = [S for S in bad if not S & (sum(leaf) | v)]
        candidates = [e for e in E if all(S & e for S in rest)]
        if candidates:
            assert len(candidates) == 1
            remaining_candidates.append((v, candidates[0]))
    assert len(remaining_candidates) <= 1
    for v, e in remaining_candidates:
        bad.add(next(S for S in inner if not S & (v | e)))
    return bad


def certificate(V, E, F, a, b):
    F = tuple(sorted(set(F)))
    assert not possible(V, E, F, a, b)
    if not a or not b:
        return pure_certificate(V, E, F, a, b)
    assert len(V) >= 3
    if b == 1:
        return one_vertex_certificate(V, E, F, a)
    leaf = leaf_mask(V, E)
    x = next((v for v in leaf if v not in F), None)
    if x is not None:
        V2 = tuple(v for v in V if v != x)
        E2 = tuple(e for e in E if not e & x)
        rep = {S & ~x: S for S in F}
        assert 0 not in rep
        bad = certificate(V2, E2, tuple(rep), a, b)
        return {rep[S] for S in bad}
    special = small_leaf_certificate(V, E, F, a, b)
    if special is not None:
        return special
    x = leaf[0]
    y = adjacency(V, E)[x][0]
    A = [S for S in F if not S & x]
    B = [S for S in F if not S & (x | y)]
    return {x}.union(certificate(V, E, A, a, b-1),
                     certificate(V, E, B, a-1, b))


def connected_subtrees(V, E):
    adj = adjacency(V, E)
    full = sum(V)
    out = []
    for S in range(1, full+1):
        if S & ~full:
            continue
        start = S & -S
        seen = start
        Q = [start]
        for v in Q:
            for w in adj[v]:
                if S & w and not seen & w:
                    seen |= w
                    Q.append(w)
        if seen == S:
            out.append(S)
    return out


def edges_from_parents(parents):
    n = len(parents)+1
    return tuple(1 << i for i in range(n)), tuple(sorted(
        (1 << v) | (1 << p) for v, p in enumerate(parents, 1)))


def check_family(V, E, F, a, b):
    if possible(V, E, F, a, b):
        return 0
    B = certificate(V, E, F, a, b)
    assert B <= set(F)
    assert len(B) <= bound(a, b), (V, E, F, a, b, B)
    assert not possible(V, E, B, a, b), (V, E, F, a, b, B)
    return 1


def small_and_random_checks():
    budget_checks = bad_checks = family_count = 0
    # All parent-ordered trees on <=4 vertices, including each shape,
    # all of their subtree systems, and small budgets per type.
    for n in range(1, 5):
        for parents in product(*(range(i) for i in range(1, n))):
            V, E = edges_from_parents(parents)
            S = connected_subtrees(V, E)
            for mask in range(1 << len(S)):
                F = [x for i, x in enumerate(S) if mask & (1 << i)]
                family_count += 1
                for a in range(3):
                    for b in range(3):
                        budget_checks += 1
                        bad_checks += check_family(V, E, F, a, b)
    # Actual coverage on deterministic larger examples, including
    # forced singleton leaves and varying connected subtrees.
    rng = Random(260406357)
    larger = 0
    for n in range(5, 12):
        for _ in range(18):
            V, E = edges_from_parents([rng.randrange(i) for i in range(1, n)])
            S = connected_subtrees(V, E)
            leaves = leaf_mask(V, E)
            for _ in range(8):
                F = set(rng.sample(S, rng.randrange(1, min(len(S), 2*n)+1)))
                if rng.randrange(2):
                    F.update(leaves)
                larger += 1
                for a, b in [(1, 1), (2, 1), (3, 1), (1, 2), (2, 2),
                             (1, 3), (2, 3), (3, 2), (3, 3)]:
                    budget_checks += 1
                    bad_checks += check_family(V, E, F, a, b)
    return family_count, larger, budget_checks, bad_checks


def star_checks():
    instances = witnesses = assignments = 0
    for a in range(1, 5):
        for b in range(1, 5):
            p = a+b
            c = 1
            v = [1 << (2*i+1) for i in range(p)]
            x = [1 << (2*i+2) for i in range(p)]
            all_indices = set(range(p))
            Xs = list(combinations(range(p), a))
            S = {X: c | sum(v[i] for i in all_indices-set(X)) for X in Xs}
            F = set(x).union(S.values())
            assert len(F) == p+C(p, a)
            assert len(F) <= bound(a, b)
            if a >= 2 and b >= 2:
                assert len(F) > (a+1)*(b+1)
            instances += 1
            for X in Xs:
                chosen_edges = [v[i]|x[i] for i in X]
                chosen_vertices = [x[i] for i in all_indices-set(X)]
                assert len(chosen_edges) == a and len(chosen_vertices) == b
                hit = 0
                for O in chosen_edges+chosen_vertices:
                    hit |= O
                assert hit == sum(x)|sum(v[i] for i in X)
                assert {S0 for S0 in F if not S0 & hit} == {S[X]}
                witnesses += 1
                assignments += 1
            for i in range(p):
                rest = sorted(all_indices-{i})
                X = rest[:a]
                edge_objects = [v[j]|x[j] for j in X]
                point_objects = [c]+[x[j] for j in rest[a:]]
                assert len(edge_objects) == a and len(point_objects) == b
                hit = 0
                for O in edge_objects+point_objects:
                    hit |= O
                assert all(S0 & hit for S0 in F-{x[i]})
                witnesses += 1
            if p <= 5:
                V = tuple(sorted([c]+v+x))
                E = tuple(sorted([c|u for u in v]+[u|w for u,w in zip(v,x)]))
                assert not possible(V, E, F, a, b)
                bad = certificate(V, E, tuple(F), a, b)
                assert bad == F  # all single-deletion feasibility forces equality
    return instances, assignments, witnesses


def recurrence_checks():
    count = 0
    for a in range(21):
        for b in range(21):
            u = bound(a, b)
            if a==0 or b==0:
                assert u==a+b+1
            elif b==1:
                assert u==2*a+2
            elif (a,b)==(1,2):
                assert u==6
            elif (a,b)==(2,2):
                assert u==10
            else:
                assert u==1+bound(a-1,b)+bound(a,b-1)
            if a and b:
                assert a+b+C(a+b,a) <= u
                assert u <= C(a+b+2,a+1)-1
            count+=1
    return count


if __name__ == "__main__":
    n, w, d = star_checks()
    print(f"Subdivided-star parameters (1..4 each): {n}; assignments {w}; deletion witnesses {d}")
    f, l, c, b = small_and_random_checks()
    print(f"Exhaustive short-tree systems: {f}; seeded larger-tree systems: {l}")
    print(f"Actual-cover budget checks: {c}; extracted obstruction certificates: {b}")
    print(f"Improved Pascal bounds and boundaries checked: {recurrence_checks()}")
    print("PASS (finite regression; no unproved general equality asserted)")
