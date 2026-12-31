#!/usr/bin/env python3
"""Finite auxiliary checks; the mathematical proof is in README.md."""
from bisect import bisect_right
from itertools import combinations


def minimal_intervals(intervals):
    return sorted(I for I in set(intervals)
                  if not any(J != I and I[0] <= J[0] <= J[1] <= I[1]
                             for J in intervals))


def prefix_table(intervals, t, a, b):
    """Rows are edge budgets, columns vertex budgets."""
    I = minimal_intervals(intervals)
    m = len(I)
    L = [l for l, _ in I]
    V = [bisect_right(L, r) for _, r in I] + [m]
    if t >= 2:
        E = [bisect_right(L, min(t, r + 1)) for _, r in I] + [m]
    else:
        # There is no edge on a one-vertex path; skip the edge choice.
        E = list(range(m + 1))
    D = [[0] * (b + 1) for _ in range(a + 1)]
    for i in range(a + 1):
        for j in range(b + 1):
            if i:
                D[i][j] = max(D[i][j], E[D[i - 1][j]])
            if j:
                D[i][j] = max(D[i][j], V[D[i][j - 1]])
    return I, D, V, E


def hitting_mask(intervals, vertices):
    return sum(1 << u for u, (l, r) in enumerate(intervals)
               if any(l <= x <= r for x in vertices))


def brute_cover_masks(intervals, t, a, b):
    """Enumerate actual edge sets, actual vertex sets; not greedy."""
    masks = set()
    for i in range(min(a, t - 1) + 1):
        for ee in combinations(range(1, t), i):
            ends = {x + d for x in ee for d in (0, 1)}
            for j in range(min(b, t) + 1):
                for vv in combinations(range(1, t + 1), j):
                    masks.add(hitting_mask(intervals, ends.union(vv)))
    # A dominated mask cannot add feasible interval subfamilies.
    return [x for x in masks if not any(x != y and x & y == x for y in masks)]


def brute_possible(family_mask, cover_masks):
    return any(family_mask & x == family_mask for x in cover_masks)


def small_family_checks():
    families = budgets = obstructions = 0
    for t in range(1, 6):
        universe = [(l, r) for l in range(1, t + 1) for r in range(l, t + 1)]
        index = {I: u for u, I in enumerate(universe)}
        cover_masks = {(a, b): brute_cover_masks(universe, t, a, b)
                       for a in range(4) for b in range(4)}
        for mask in range(1 << len(universe)):
            family = [I for u, I in enumerate(universe) if mask & (1 << u)]
            families += 1
            for (a, b), covers in cover_masks.items():
                I, D, _, _ = prefix_table(family, t, a, b)
                feasible = D[a][b] == len(I)
                assert feasible == brute_possible(mask, covers), (t, family, a, b)
                budgets += 1
                if not feasible:
                    bad = {I[q] for row in D for q in row}
                    assert bad <= set(family)
                    assert len(bad) <= (a + 1) * (b + 1)
                    badmask = sum(1 << index[J] for J in bad)
                    assert not brute_possible(badmask, covers), (t, family, a, b, bad)
                    obstructions += 1
    return families, budgets, obstructions


def lower_instance(a, b):
    states = sorted(((i, j) for i in range(a + 1) for j in range(b + 1)),
                    key=lambda s: (sum(s), s[0]))
    d = {s: k for k, s in enumerate(states)}
    N = len(states)
    V, E = [], []
    for i, j in states:
        v = d[i, j + 1] if j < b else (d[i + 1, b] if i < a else N)
        e = d[i + 1, j] if i < a else (v + 1 if j < b else N)
        V.append(v)
        E.append(e)
    assert all(q < v <= e <= N and e - v <= 1
               for q, (v, e) in enumerate(zip(V, E)))
    assert all(e <= v for e, v in zip(E, V[1:]))
    L = [1 + (N + 2) * q for q in range(N + 1)]
    R = [L[v] - 1 if e == v + 1 else L[v - 1] + q
         for q, (v, e) in enumerate(zip(V, E))]
    t = L[-1]
    I = list(zip(L[:-1], R))
    assert all(1 <= l <= r < t for l, r in I)
    assert all(r < s for r, s in zip(R, R[1:]))
    I2, D, V2, E2 = prefix_table(I, t, a, b)
    assert I2 == I
    assert V2[:-1] == V and E2[:-1] == E
    assert all(D[i][j] == d[i, j] for i, j in states)
    assert D[a][b] == N - 1
    return I, t, states, d, V, E


def witness_for_deletion(I, t, states, d, V, E, a, b, q):
    """Explicit objects, using the proof's grid walk, not an exhaustive solver."""
    N = len(I)
    i, j = states[q]
    vertices, edges = set(), set()
    pos = 0

    def step(kind):
        nonlocal pos
        assert pos < N
        r = I[pos][1]
        if kind == "v":
            vertices.add(r)
            pos = V[pos]
        else:
            assert r + 1 <= t
            edges.add(r)  # edge {r,r+1}
            pos = E[pos]

    for _ in range(i):
        step("e")
    for _ in range(j):
        step("v")
    assert pos == q
    pos = q + 1  # deleted interval does not require a piercing object
    if pos < N:
        ii, jj = states[pos]
        if ii + jj == i + j:
            assert (ii, jj) == (i + 1, j - 1)
            for _ in range(b - j):
                step("v")
            for _ in range(a - i - 1):
                step("e")
            assert pos == d[a, b - 1]
            step("e")
        else:
            u = i - ii
            assert u >= 0 and jj - j == u + 1
            for _ in range(a - i):
                step("e")
            for _ in range(b - jj):
                step("v")
            assert pos == d[a - u, b]
            for _ in range(u + 1):
                step("v")
    assert pos == N
    assert len(vertices) <= b and len(edges) <= a
    assert all(1 <= x <= t for x in vertices)
    assert all(1 <= e < t for e in edges)
    ends = vertices.union(x + off for x in edges for off in (0, 1))
    remaining = [J for p, J in enumerate(I) if p != q]
    assert hitting_mask(remaining, ends) == (1 << (N - 1)) - 1


def lower_checks():
    instances = states_total = deletions = 0
    for a in range(1, 13):
        for b in range(1, 13):
            I, t, states, d, V, E = lower_instance(a, b)
            instances += 1
            states_total += len(states)
            for q in range(len(I)):
                witness_for_deletion(I, t, states, d, V, E, a, b, q)
                deletions += 1
    return instances, states_total, deletions


def pure_checks():
    cases = 0
    for b in range(11):
        I = [(x, x) for x in range(1, b + 2)]
        assert prefix_table(I, b + 1, 0, b)[1][0][b] < len(I)
        for q in range(len(I)):
            J = I[:q] + I[q + 1:]
            assert prefix_table(J, b + 1, 0, b)[1][0][b] == len(J)
        cases += 1
    for a in range(1, 11):
        I = [(x, x) for x in range(1, 2 * a + 2, 2)]
        assert prefix_table(I, 2 * a + 2, a, 0)[1][a][0] < len(I)
        for q in range(len(I)):
            J = I[:q] + I[q + 1:]
            assert prefix_table(J, 2 * a + 2, a, 0)[1][a][0] == len(J)
        cases += 1
    return cases


if __name__ == "__main__":
    f, b, o = small_family_checks()
    print(f"Exhaustive short paths P_1 through P_5: {f} interval families")
    print(f"Actual-cover vs greedy budget checks (0..3 per type): {b}")
    print(f"Obstruction subfamilies checked by actual covers: {o}")
    n, s, d = lower_checks()
    print(f"Grid constructions (1..12 per budget): {n} parameter pairs, {s} states")
    print(f"Explicit single-deletion piercing witnesses checked: {d}")
    print(f"Pure-budget sharp examples (0..10): {pure_checks()}")
    print("PASS (finite regression only; the full theorem is proved in README.md)")
