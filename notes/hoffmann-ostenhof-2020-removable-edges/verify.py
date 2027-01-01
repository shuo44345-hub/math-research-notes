#!/usr/bin/env python3
"""Exact finite regressions for the accompanying mathematical note."""
from collections import deque
from fractions import Fraction
from itertools import permutations, combinations


def edge(u, v):
    assert u != v
    return tuple(sorted((u, v)))


def directed_path(n, arcs, start, finish, omit=None, allowed=None):
    """Return a shortest directed path as arc indices, or None."""
    todo = deque([start])
    pred = {start: None}
    while todo:
        u = todo.popleft()
        if u == finish:
            break
        for i, (a, b) in enumerate(arcs):
            if i == omit or a != u or b in pred:
                continue
            if allowed is not None and b not in allowed:
                continue
            pred[b] = (u, i)
            todo.append(b)
    if finish not in pred:
        return None
    out = []
    u = finish
    while u != start:
        v, i = pred[u]
        out.append(i)
        u = v
    return out[::-1]


def strongly_connected(n, arcs, vertices):
    vertices = set(vertices)
    return all(directed_path(n, arcs, a, b, allowed=vertices) is not None
               for a in vertices for b in vertices)


def has_bypass(n, arcs, i, allowed=None):
    a, b = arcs[i]
    return directed_path(n, arcs, a, b, omit=i, allowed=allowed) is not None


def ear_order(n, arcs, vertices):
    """Find an initial cycle and successive ears in a strong component."""
    C = set(vertices)
    assert len(C) >= 2 and strongly_connected(n, arcs, C)
    start = min(C)
    for i, (a, b) in enumerate(arcs):
        if a == start and b in C:
            back = directed_path(n, arcs, b, start, allowed=C)
            if back is not None:
                cycle = [i] + back
                break
    else:
        raise AssertionError("missing directed cycle")
    order = [arcs[i][0] for i in cycle]
    used = set(order)
    used_arcs = set(cycle)
    ell = len(order)
    assert len(used) == ell and ell >= 2
    ears = []
    while used != C:
        # Find an outgoing arc to a new vertex, then a path back to used.
        for i, (u, v) in enumerate(arcs):
            if u in used and v in C - used:
                candidates = []
                # Only one old endpoint allowed during the returning path.
                for z in sorted(used):
                    path = directed_path(n, arcs, v, z,
                                         allowed=(C - used) | {z})
                    if path is not None:
                        candidates.append(path)
                if candidates:
                    tail = min(candidates, key=lambda p: (len(p), p))
                    ear = [i] + tail
                    break
        else:
            raise AssertionError("no directed ear found")
        interior = [arcs[j][1] for j in ear[:-1]]
        assert interior and len(set(interior)) == len(interior)
        assert set(interior) <= C - used
        assert arcs[ear[-1]][1] in used
        assert not (used_arcs & set(ear))
        ears.append(len(interior))
        order.extend(interior)
        used.update(interior)
        used_arcs.update(ear)
    actual = {i for i, (a, b) in enumerate(arcs) if a in C and b in C}
    # The inputs to this routine have no bypassable internal arc.
    assert used_arcs == actual
    kappa = 2 * len(C) - len(actual)
    assert kappa == ell + sum(m - 1 for m in ears)
    checks = 0
    for j in range(len(order) + 1):
        W = set(order[:j])
        e = sum(a in W and b in W for a, b in arcs)
        assert 2 * len(W) - e <= kappa
        checks += 1
    return order, kappa, checks


def components(n, arcs):
    reach = [{b for b in range(n)
              if directed_path(n, arcs, a, b) is not None}
             for a in range(n)]
    comps = []
    todo = set(range(n))
    while todo:
        a = min(todo)
        C = {b for b in todo if b in reach[a] and a in reach[b]}
        comps.append(C)
        todo -= C
    return comps


def check_layout(n, arcs, b):
    """All arcs are non-bypassable; test a pair-prefix order."""
    assert b > 0 and b % 2 == 0
    comps = components(n, arcs)
    idx = {v: i for i, C in enumerate(comps) for v in C}
    DAG = [(idx[u], idx[v]) for u, v in arcs if idx[u] != idx[v]]
    assert len(DAG) == len(set(DAG))
    todo = set(range(len(comps)))
    order = []
    count = 0
    while todo:
        j = min(i for i in todo
                if not any(v == i and u in todo for u, v in DAG))
        C = comps[j]
        if len(C) == 1:
            order.extend(C)
        else:
            local, kappa, checks = ear_order(n, arcs, C)
            assert kappa == sum(v in C and u not in C for u, v in arcs)
            assert kappa <= 2 * b
            order.extend(local)
            count += checks
        todo.remove(j)
    assert sorted(order) == list(range(n))
    for j in range(n + 1):
        W = set(order[:j])
        cut = sum((u in W) != (v in W) for u, v in arcs)
        assert cut <= 6 * b
        count += 1
    return count


def flow_check(n, p, phase):
    """Two n-rims, where n is even, with a matching p between them."""
    vertices = range(2 * n)
    side = {u: (u % n) % 2 ^ (phase if u >= n else 0)
            for u in vertices}
    pairs = [(i, n + p[i]) for i in range(n)]
    mates = {v: u for u, v in pairs} | {u: v for u, v in pairs}
    node = {v: i for i, pair in enumerate(pairs) for v in pair}
    rim_edges = []
    for off in (0, n):
        for u in range(n):
            a, b = off + u, off + ((u + 1) % n)
            assert side[a] != side[b]
            rim_edges.append((a, b) if side[a] == 0 else (b, a))
    arcs = [(node[a], node[b]) for a, b in rim_edges]
    orientations = {edge(a, b): (a, b) for a, b in rim_edges + pairs}
    initial = {edge(a, b): 1 for a, b in rim_edges}
    initial.update({edge(a, b): 2 for a, b in pairs})

    def conserve(vals):
        balance = [0] * (2 * n)
        for e, value in vals.items():
            a, b = orientations[e]
            balance[a] += value
            balance[b] -= value
        assert all(x % 4 == 0 for x in balance)

    conserve(initial)
    checks = 0
    for i, (tail, head) in enumerate(arcs):
        alt = directed_path(n, arcs, tail, head, omit=i)
        if alt is None:
            continue
        a, b = rim_edges[i]
        current = a
        traversal = []
        for j in alt:
            u, v = rim_edges[j]
            if current != u:
                assert mates[current] == u
                traversal.append((current, u))
            traversal.append((u, v))
            current = v
        if current != b:
            assert mates[current] == b
            traversal.append((current, b))
        traversal.append((b, a))
        assert all(v == traversal[(j + 1) % len(traversal)][0]
                   for j, (_, v) in enumerate(traversal))
        assert len({u for u, _ in traversal}) == len(traversal)
        vals = initial.copy()
        for u, v in traversal:
            e = edge(u, v)
            vals[e] = (vals[e] + (1 if orientations[e] == (u, v) else -1)) % 4
        assert {e for e, x in vals.items() if x == 0} == {edge(a, b)}
        conserve(vals)
        checks += 1

    prefixes = 0
    if not checks:
        b = sum(side[u] == side[v] for u, v in pairs)
        prefixes = check_layout(n, arcs, b)
    return checks, prefixes


def run_small_digraphs():
    tested = checks = 0
    for n in (2, 3, 4):
        candidates = [(u, v) for u in range(n) for v in range(n) if u != v]
        for mask in range(1 << len(candidates)):
            arcs = [a for j, a in enumerate(candidates) if mask >> j & 1]
            if any(sum(a == v for a, _ in arcs) > 2 or
                   sum(b == v for _, b in arcs) > 2 for v in range(n)):
                continue
            if not strongly_connected(n, arcs, set(range(n))):
                continue
            if any(has_bypass(n, arcs, i) for i in range(len(arcs))):
                continue
            _, _, c = ear_order(n, arcs, set(range(n)))
            tested += 1
            checks += c
    return tested, checks


def explicit_no_bypass_layouts():
    # Pure source/sink orientation of K_{4,4}.
    D1 = [(u,v) for u in range(4) for v in range(4,8)]
    assert not any(has_bypass(8,D1,i) for i in range(len(D1)))
    # Two directed four-cycles with four sources/sinks each. Each source
    # enters its own cycle once and has arcs to three opposite sinks.
    D2 = []
    for block in (0,1):
        S = [8*block+i for i in range(4)]
        T = [8*block+4+i for i in range(4)]
        U = [16+4*block+i for i in range(4)]
        Topp = [8*(1-block)+4+i for i in range(4)]
        for i in range(4):
            D2.extend([(S[i],U[i]),(U[i],T[i]),(U[i],U[(i+1)%4])])
            D2.extend((S[i],Topp[j]) for j in range(4) if j != i)
    assert len(D2) == 48
    assert not any(has_bypass(24,D2,i) for i in range(len(D2)))
    for v in range(24):
        indeg = sum(w == v for _,w in D2)
        outdeg = sum(w == v for w,_ in D2)
        assert (indeg,outdeg) in {(0,4),(4,0),(2,2)}
    return check_layout(8,D1,8)+check_layout(24,D2,16)


def moore(d, g):
    r = g // 2
    total = sum((d - 1) ** i for i in range(r))
    return 2 * total if g % 2 == 0 else 1 + d * total


def adjacent(edges, u):
    return {b if a == u else a for a, b in edges if u in (a, b)}


def check_coloring(edges, colors):
    assert set(colors) == set(edges)
    for v in {v for e in edges for v in e}:
        assert {colors[e] for e in edges if v in e} == {0, 1, 2}
        assert sum(v in e for e in edges) == 3


def color_bipartite(edges, sides):
    """Extract two perfect matchings by elementary augmenting paths."""
    rem = set(edges)
    colors = {}
    A = sorted(v for v in sides if sides[v] == 0)
    for color in (0, 1):
        match = {}
        def augment(u, seen):
            for v in sorted(adjacent(rem, u)):
                if v in seen:
                    continue
                seen.add(v)
                if v not in match or augment(match[v], seen):
                    match[v] = u
                    return True
            return False
        assert all(augment(u, set()) for u in A)
        chosen = {edge(u, v) for v, u in match.items()}
        assert len(chosen) == len(A) == len(sides) // 2
        colors.update({e: color for e in chosen})
        rem -= chosen
    colors.update({e: 2 for e in rem})
    check_coloring(edges, colors)
    return colors


def replacement_regressions():
    # The exact 50-vertex auxiliary construction B from Section 8.
    P = {edge(i, (i+1) % 5) for i in range(5)}
    P |= {edge(5+i, 5+(i+2) % 5) for i in range(5)}
    P |= {edge(i, 5+i) for i in range(5)}
    assert len(P) == 15
    P = sorted(P)
    E = set()
    labels = {}
    for co in (0, 25):
        for v in range(25):
            labels[co+v] = (v >= 10) ^ (co != 0)
        for i, (a, b) in enumerate(P):
            E.add(edge(co+a, co+10+i))
            E.add(edge(co+b, co+10+i))
    E |= {edge(10+i, 35+i) for i in range(15)}
    assert len(E) == 75
    # For finite regression only, attach K_{3,3}, not the actual 50-vertex H_0.
    E.remove(edge(10, 35))
    for v in range(50, 56):
        labels[v] = int(v >= 53)
    E |= {edge(a,b) for a in range(50,53) for b in range(53,56)}
    E.remove(edge(50,53))
    # 10-side label 1, 35-side label 0. Pair to opposite labels.
    E.update({edge(10,50), edge(35,53)})
    assert all(labels[a] != labels[b] for a,b in E)
    C = color_bipartite(E, labels)
    # Triangle expansion, with vertices 3*v+c.
    T, TC, TL, X = set(), {}, {}, set()
    for v in labels:
        for c in range(3):
            TL[3*v+c] = labels[v] ^ (c == 0)
        for c,d in combinations(range(3), 2):
            e = edge(3*v+c,3*v+d)
            T.add(e)
            TC[e] = 3-c-d
            if TC[e] == 0:
                X.add(e)
    for (a,b),c in C.items():
        e = edge(3*a+c,3*b+c)
        T.add(e)
        TC[e] = c
    check_coloring(T, TC)
    assert {e for e in T if TL[e[0]] == TL[e[1]]} == X
    assert len(X) == len(labels) == 56
    # Inflate by punctured K_{3,3}. Vertex0 removed, ports 3,4,5.
    J = {edge(a,b) for a in range(3) for b in range(3,6)}
    JL = {v: int(v >= 3) for v in range(6)}
    JC = color_bipartite(J, JL)
    port = {JC[edge(0,u)]: u for u in (3,4,5)}
    assert set(port) == {0,1,2}
    def V(v,u):
        assert 1 <= u <= 5
        return 5*v+(u-1)
    I, IC, IL, XI = set(), {}, {}, set()
    for v in TL:
        for u in range(1,6):
            IL[V(v,u)] = JL[u] ^ 1 ^ TL[v]
        for a,b in J:
            if a == 0:
                continue
            f = edge(V(v,a),V(v,b))
            I.add(f)
            IC[f] = JC[edge(a,b)]
    for (v,w),c in TC.items():
        f = edge(V(v,port[c]),V(w,port[c]))
        I.add(f)
        IC[f] = c
        if (v,w) in X:
            XI.add(f)
    check_coloring(I, IC)
    assert {e for e in I if IL[e[0]] == IL[e[1]]} == XI
    assert len(XI) == 56 and all(IC[e] == 0 for e in XI)
    # Each triangle expands to a disjoint 9-cycle: use a two-edge port path
    # through the vertex1 in a punctured K_{3,3}.
    used = set()
    for v in labels:
        tris = [3*v+c for c in range(3)]
        lifted = []
        for i, t in enumerate(tris):
            before, after = tris[(i-1)%3], tris[(i+1)%3]
            c1 = TC[edge(t,before)]
            c2 = TC[edge(t,after)]
            assert c1 != c2
            lifted.extend([V(t,port[c1]), V(t,1), V(t,port[c2])])
        assert len(set(lifted)) == len(lifted) == 9
        assert not (set(lifted) & used)
        assert all(edge(a,b) in I for a,b in zip(lifted,lifted[1:]+lifted[:1]))
        used.update(lifted)
    return len(labels), len(TL), len(IL), len(XI), len(used)


def main():
    cases = bypasses = prefixes = nobypass = 0
    for n in (4,6):
        for p in permutations(range(n)):
            for phase in (0,1):
                b, a = flow_check(n, p, phase)
                cases += 1
                bypasses += b
                prefixes += a
                nobypass += (b == 0)
    print(f"two-rim phase instances: {cases}; checked lifted bypass flows: {bypasses}")
    print(f"no-bypass instances: {nobypass}; checked layout prefixes: {prefixes}")
    print(f"two explicit no-bypass layouts (one with nontrivial SCCs): {explicit_no_bypass_layouts()} checked prefixes")
    t,c = run_small_digraphs()
    print(f"strong no-bypass digraphs on 2..4 vertices: {t}; checked ear prefixes: {c}")
    for g in range(3,101):
        d = Fraction(3) - Fraction(2,g)
        h = (g-1)//2
        B = moore(d,g)
        assert B >= 2*(d-1)**h >= 2**h
        assert moore(d,g+1)-B == (d-1)**(g//2)
    print("exact rational Moore and monotonicity checks: girths 3..100")
    for g in (10,16,24,40,60):
        q = moore(Fraction(3)-Fraction(2,g),g)/(3*g)
        cutoff = (q.numerator+q.denominator-1)//q.denominator-1
        print(f"g={g}: exact Moore sufficient integer k <= {cutoff}")
    h,t,i,x,o = replacement_regressions()
    print(f"replacement regression: base {h}, triangle {t}, inflated {i}, bad matching {x}, disjoint odd-cycle vertices {o}")
    print("PASS: finite regressions; general claims use the written proofs.")


if __name__ == "__main__":
    main()
