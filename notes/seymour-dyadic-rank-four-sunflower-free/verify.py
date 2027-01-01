"""Finite exact regressions for the dyadic sunflower-free note (not its proof)."""
from fractions import Fraction as F
from itertools import combinations


def det(matrix):
    a = [list(map(F, row)) for row in matrix]
    n = len(a)
    d = F(1)
    for j in range(n):
        p = next((i for i in range(j, n) if a[i][j]), None)
        if p is None:
            return F(0)
        if p != j:
            a[j], a[p] = a[p], a[j]
            d = -d
        pivot = a[j][j]
        d *= pivot
        for i in range(j + 1, n):
            scale = a[i][j] / pivot
            for k in range(j, n):
                a[i][k] -= scale * a[j][k]
    return d


def solve(matrix, rhs):
    n = len(rhs)
    a = [list(map(F, row)) + [F(b)] for row, b in zip(matrix, rhs)]
    for j in range(n):
        p = next((i for i in range(j, n) if a[i][j]), None)
        if p is None:
            return None
        a[j], a[p] = a[p], a[j]
        pivot = a[j][j]
        a[j] = [v / pivot for v in a[j]]
        for i in range(n):
            if i != j:
                scale = a[i][j]
                a[i] = [u - scale * v for u, v in zip(a[i], a[j])]
    return [row[-1] for row in a]


def rank(matrix):
    a = [list(map(F, row)) for row in matrix]
    m = len(a)
    n = len(a[0]) if m else 0
    r = 0
    for j in range(n):
        p = next((i for i in range(r, m) if a[i][j]), None)
        if p is None:
            continue
        a[r], a[p] = a[p], a[r]
        for i in range(r + 1, m):
            scale = a[i][j] / a[r][j]
            for k in range(j, n):
                a[i][k] -= scale * a[r][k]
        r += 1
        if r == m:
            break
    return r


def subsets(seq):
    seq = list(seq)
    for k in range(len(seq) + 1):
        yield from combinations(seq, k)


def incidence_regression():
    instances = 0
    component_cases = [0, 0, 0]
    for n in range(1, 5):
        for edge_set in subsets(combinations(range(n), 2)):
            for marks in subsets(range(n)):
                columns = list(map(set, edge_set)) + [{i} for i in marks]
                matrix = [[int(i in col) for col in columns] for i in range(n)]
                unseen = set(range(n))
                total_rank = 0
                while unseen:
                    # Traverse this component and collect a spanning tree.
                    root = min(unseen)
                    colors = {root: 0}
                    queue = [root]
                    tree = []
                    for u in queue:
                        for j, (a, b) in enumerate(edge_set):
                            if a != u and b != u:
                                continue
                            v = b if a == u else a
                            if v not in colors:
                                colors[v] = 1 - colors[u]
                                queue.append(v)
                                tree.append(j)
                    vertices = sorted(colors)
                    unseen.difference_update(vertices)
                    marked = set(vertices).intersection(marks)
                    odd = [j for j, (u, v) in enumerate(edge_set)
                           if u in colors and v in colors and colors[u] == colors[v]]
                    if marked:
                        rows = vertices
                        pivot = tree + [len(edge_set) + marks.index(min(marked))]
                        expected = 1
                        component_cases[0] += 1
                    elif not odd:
                        rows = [v for v in vertices if v != root]
                        pivot = tree
                        expected = 1
                        component_cases[1] += 1
                    else:
                        rows = vertices
                        pivot = tree + [odd[0]]
                        expected = 2
                        component_cases[2] += 1
                    minor = [[matrix[i][j] for j in pivot] for i in rows]
                    assert len(rows) == len(pivot)
                    assert abs(det(minor)) == expected
                    all_columns = [j for j, c in enumerate(columns)
                                   if c.intersection(vertices)]
                    component = [[matrix[i][j] for j in all_columns] for i in vertices]
                    assert rank(component) == len(rows)
                    total_rank += len(rows)

                    # A signed integer row combination, reconstructed using
                    # only the selected basis rows and pivot columns.
                    coefficients = {i: (i % 3) - 1 for i in vertices}
                    target = [sum(coefficients[i] * matrix[i][j] for i in vertices)
                              for j in all_columns]
                    pivot_rhs = [sum(coefficients[i] * matrix[i][j] for i in vertices)
                                 for j in pivot]
                    reconstructed = solve([[matrix[i][j] for i in rows] for j in pivot],
                                          pivot_rhs)
                    assert reconstructed is not None
                    assert all(v.denominator & (v.denominator - 1) == 0
                               for v in reconstructed)
                    assert target == [sum(v * matrix[i][j] for v, i in zip(reconstructed, rows))
                                      for j in all_columns]
                assert total_rank == rank(matrix)
                instances += 1
    print("unsigned-incidence instances:", instances,
          "component types (marked, bipartite, odd):", component_cases)


def minimal_covers(ground, members):
    covers = []
    for cand in subsets(ground):
        c = frozenset(cand)
        if all(c & edge for edge in members):
            if all(any((c - {i}).isdisjoint(edge) for edge in members)
                   for i in c):
                covers.append(c)
    return covers


def covering_vertices(ground, members):
    """Every vertex has positive support of size at most number of members."""
    out = set()
    for support in subsets(ground):
        k = len(support)
        if not 0 < k <= len(members):
            continue
        for active in combinations(members, k):
            x = solve([[int(i in s) for i in support] for s in active], [1] * k)
            if x is None or any(v <= 0 for v in x):
                continue
            vals = dict(zip(support, x))
            if all(sum(vals.get(i, 0) for i in edge) >= 1 for edge in members):
                out.add(tuple(vals.get(i, 0) for i in ground))
    return out


def witness_regression():
    q = tuple(frozenset(s) for s in ("136", "145", "235", "246"))
    a = frozenset(("1", "b", "c", "d"))
    gadget = (a,) + tuple(frozenset((i, i+"'")) for i in sorted(a))
    for name, family in (("Q6", q), ("star gadget", gadget)):
        E = sorted(set.union(*(set(s) for s in family)))
        covers = minimal_covers(E, family)
        vertices = covering_vertices(E, family)
        assert vertices == {tuple(int(i in b) for i in E) for b in covers}
        print(name, "exact covering vertices/minimal covers:", len(vertices))
    family = q + gadget
    E = sorted(set.union(*(set(s) for s in family)))
    assert all(not (s <= t or t <= s) for s, t in combinations(family, 2))
    long_rows = [s for s in family if len(s) == 4]
    assert max(map(len, family)) == 4
    for s, t, u in combinations(long_rows, 3):
        assert not (s & t == s & u == t & u and len(s & t) == 1)
    E_seen = {"1"}
    while True:
        expanded = set.union(E_seen, *(set(s) for s in family if s & E_seen))
        if expanded == E_seen:
            break
        E_seen = expanded
    assert E_seen == set(E)
    blocker = minimal_covers(E, family)
    B = frozenset(("1", "2", "b", "c", "d"))
    assert B in blocker and len(B & a) == 4
    w = {e: int(e in "123456") for e in E}
    # Primes were labels, not digits; precise test of capacities.
    assert sum(w.values()) == 6
    assert sum(w[e] for e in B) == 2
    packing = {s: (F(1, 2) if s in q else F(0)) for s in family}
    assert sum(packing.values()) == 2
    assert all(sum(packing[s] for s in family if e in s) <= w[e] for e in E)
    assert all(any(w[e] == 0 for e in s) for s in gadget)
    assert all(s & t for s, t in combinations(q, 2))
    print("glued witness:", len(E), "elements,", len(family), "members,",
          len(blocker), "minimal covers; maximum member-blocker intersection",
          max(len(s & b) for s in family for b in blocker))
    print("packing certificate: dyadic optimum 2, integral optimum 1")


if __name__ == "__main__":
    incidence_regression()
    witness_regression()
