#!/usr/bin/env python3
"""Finite regressions for the capacity criterion and explicit graph witnesses."""
from itertools import combinations, product
from collections import deque


def e(u, v):
    assert u != v
    return tuple(sorted((u, v)))


def adj(n, edges):
    a = [set() for _ in range(n)]
    for u, v in edges:
        a[u].add(v)
        a[v].add(u)
    return a


def bipartite(a, vertices):
    s = set(vertices)
    c = {}
    for u in sorted(s):
        if u in c:
            continue
        c[u] = 0
        q = deque([u])
        while q:
            v = q.popleft()
            for w in a[v] & s:
                if w not in c:
                    c[w] = 1-c[v]
                    q.append(w)
                elif c[w] == c[v]:
                    return False
    return True


def connected_after(a, removed):
    s = set(range(len(a))) - set(removed)
    if not s:
        return True
    seen = {min(s)}
    todo = list(seen)
    while todo:
        u = todo.pop()
        for v in (a[u] & s) - seen:
            seen.add(v)
            todo.append(v)
    return seen == s


def trianglefree(a):
    return all(not (a[u] & a[v]) for u in range(len(a)) for v in a[u])


def hall(n, edges, cap):
    for mask in range(1 << n):
        w = {i for i in range(n) if mask >> i & 1}
        if sum(u in w and v in w for u, v in edges) > sum(cap[v] for v in w):
            return False
    return True


def orientations(edges, cap):
    for b in range(1 << len(edges)):
        arcs = [(v, u) if b >> i & 1 else (u, v)
                for i, (u, v) in enumerate(edges)]
        out = [0]*len(cap)
        for u, v in arcs:
            out[u] += 1
        if all(x <= y for x, y in zip(out, cap)):
            yield arcs


def parity(arcs, n):
    # Every balanced directed subset has even size.
    for mask in range(1 << len(arcs)):
        d = [0]*n
        for i, (u, v) in enumerate(arcs):
            if mask >> i & 1:
                d[u] += 1
                d[v] -= 1
        if all(x == 0 for x in d):
            assert mask.bit_count() % 2 == 0


def capacity_checks():
    total = good = 0
    for n, p, q, caps in [
        (4, 2, 2, list(product(range(3), repeat=4))),
        (6, 3, 3, [(a,)*3+(b,)*3 for a in range(3) for b in range(3)])
    ]:
        host = [(u, v) for u in range(p) for v in range(p, p+q)]
        for mask in range(1 << len(host)):
            edges = [x for i, x in enumerate(host) if mask >> i & 1]
            for cap in caps:
                h = hall(n, edges, cap)
                witness = next(orientations(edges, cap), None)
                assert h == (witness is not None)
                total += 1
                if witness is not None:
                    good += 1
                    parity(witness, n)
    print("capacity/orientation equivalence cases, feasible:", total, good)


def cylinder(length, rows):
    v = lambda r, i: r*length+(i % length)
    edges = {e(v(r,i),v(r,i+1)) for r in range(rows) for i in range(length)}
    edges |= {e(v(r,i),v(r+1,i)) for r in range(rows-1) for i in range(length)}
    faces = [{v(0,i) for i in range(length)},
             {v(rows-1,i) for i in range(length)}]
    faces += [{v(r,i),v(r,i+1),v(r+1,i),v(r+1,i+1)}
              for r in range(rows-1) for i in range(length)]
    return edges, faces


def matching_components(a, x):
    assert all(len(a[v] & x) == 1 for v in x)
    return {e(v, w) for v in x for w in a[v] & x}


def near_noncofacial(a, x, faces):
    pairs = matching_components(a, x)
    assert all(not all(set(pair) & face for pair in pairs) for face in faces)
    # At least two different components are at distance exactly two.
    assert any((a[u] & a[v]) for u in x for v in x if
               v != u and v not in a[u])
    return len(pairs)


def test_patch(m):
    l = 6*m
    edges, faces = cylinder(l, 3)
    a = adj(3*l, edges)
    s = set(range(l))
    x = {l+3*i+j for i in range(2*m) for j in (0,1)}
    assert trianglefree(a) and bipartite(a,s)
    assert all(len(a[v]) <= 4 for v in s)
    pairs = matching_components(a,x)
    assert all(any(a[u] & s for u in pair) for pair in pairs)
    cap = {v:3-len(a[v]-s) for v in s}
    # Explicit cyclic orientation of inner ring.
    assert all(cap[v] >= 1 for v in s)
    assert all(e(v,(v+1)%l) in edges for v in s)
    assert near_noncofacial(a,x,faces) == 2*m
    deletion_checks = 0
    for k in range(3):
        for removed in combinations(range(3*l),k):
            assert connected_after(a,removed)
            deletion_checks += 1
    return len(a),len(edges),len(pairs),deletion_checks


def test_hub(t):
    l = 9*(2*t+1)
    edges, faces = cylinder(l,2)
    hub = 2*l
    edges |= {e(hub,i) for i in range(0,l,3)}
    a = adj(2*l+1, edges)
    x = {9*i+j for i in range(2*t+1) for j in (1,2)}
    x |= {l+9*i+j for i in range(2*t+1) for j in (4,5,7,8)}
    f = [3 if i in x else 4 for i in range(len(a))]
    b = {i for i in range(len(a)) if len(a[i]) > f[i]}
    assert trianglefree(a) and not bipartite(a,range(len(a)))
    assert min(map(len,a)) == 3 and b == {hub}
    assert all(len(a[v] & b) <= 1 for v in range(len(a)))
    assert bipartite(a,x)
    assert all(bipartite(a,x|{y}) for y in range(len(a)) if y not in x)
    assert all(len(a[v]) == 3 for v in x)
    pairs = near_noncofacial(a,x,faces) # restriction to the prism
    assert pairs == 3*(2*t+1)
    # Every X vertex is on a square in the prism.
    assert all(any(v in F and len(F)==4 for F in faces) for v in x)
    return len(a),len(edges),len(b),len(a[hub]),pairs


def main():
    capacity_checks()
    for m in (2,3,4,5):
        print("cylinder patch m, vertices, edges, X-edges, deletion checks:",
              m, *test_patch(m))
    for t in (1,2,3,4):
        print("odd prism hub t, vertices, edges, |B|, hub degree, X-edges:",
              t, *test_hub(t))
    print("finite structural checks passed; external non-3-choosable Q is cited, not reconstructed")


if __name__ == "__main__":
    main()
