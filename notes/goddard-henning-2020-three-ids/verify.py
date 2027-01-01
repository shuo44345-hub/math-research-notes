#!/usr/bin/env python3
"""Exact finite regression for the four constructive statements in README.md.

All computations use integer labels and finite graph incidence data.
The regression checks examples; the general proofs are in the note.
"""
from collections import Counter, defaultdict, deque
from itertools import combinations, product


def edge(u, v):
    assert u != v
    return tuple(sorted((u, v)))


def cycle_edges(cyc):
    return [edge(u, v) for u, v in zip(cyc, cyc[1:] + cyc[:1])]


def face_edges(faces):
    return {e for f in faces for e in cycle_edges(f)}


def adjacency(edges, vertices=None):
    a = {v: set() for v in (vertices or set())}
    for u, v in edges:
        a.setdefault(u, set()).add(v)
        a.setdefault(v, set()).add(u)
    return a


def distances(a, root):
    dist = {root: 0}
    q = deque([root])
    while q:
        u = q.popleft()
        for v in sorted(a[u]):
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist


def link_cycle(faces, v):
    local = [tuple(x for x in f if x != v) for f in faces if v in f]
    assert all(len(e) == 2 for e in local)
    assert len(local) == len(set(edge(*e) for e in local))
    a = adjacency(local)
    assert all(len(ns) == 2 for ns in a.values())
    start = min(a)
    cyc = [start, min(a[start])]
    while True:
        nxt, = a[cyc[-1]] - {cyc[-2]}
        if nxt == start:
            break
        assert nxt not in cyc
        cyc.append(nxt)
    assert set(cyc) == set(a)
    return cyc


def check_sphere(faces, expected_edges=None):
    assert all(len(f) == len(set(f)) == 3 for f in faces)
    assert len({tuple(sorted(f)) for f in faces}) == len(faces)
    cnt = Counter(e for f in faces for e in cycle_edges(f))
    assert all(n == 2 for n in cnt.values())
    es = set(cnt)
    if expected_edges is not None:
        assert es == expected_edges
    a = adjacency(es)
    assert len(distances(a, min(a))) == len(a)
    assert len(a) - len(es) + len(faces) == 2
    for v in a:
        assert set(link_cycle(faces, v)) == a[v]
    return a


def check_partial(a, labels, blank_set=None, interior=None, independent=True):
    assert set(a) == set(labels)
    assert set(labels.values()) <= {0, 1, 2, 3}
    for u in a:
        for v in a[u]:
            assert labels[u] != labels[v] or (labels[u] == 0 and not independent)
    if interior is None:
        interior = set(a)
    for u in interior:
        assert {1, 2, 3} <= {labels[v] for v in a[u] | {u}}
    if blank_set is not None:
        assert {v for v in labels if labels[v] == 0} == set(blank_set)


def check_no_nonfacial_triangle(a, faces):
    face_set = {tuple(sorted(f)) for f in faces}
    triangles = set()
    for u in a:
        for v, w in combinations(sorted(a[u]), 2):
            if w in a[v]:
                triangles.add(tuple(sorted((u, v, w))))
    assert triangles == face_set


def cycle_base(n):
    f = list(range(n))
    return [tuple(f), tuple(reversed(f))]


def tetra_base():
    return [(0, 1, 2), (0, 3, 1), (1, 3, 2), (2, 3, 0)]


def wheel_base(n):
    s = n
    return [tuple(reversed(range(n)))] + [
        (s, i, (i+1) % n) for i in range(n)
    ]


def chorded_even_cycle(n):
    assert n >= 4 and n % 2 == 0
    return [(0, 1, 2), tuple([0] + list(range(2, n))),
            tuple(reversed(range(n)))]


def prism_base(rings):
    # A cylinder of square rings, capped by a face at both ends.
    vs = [[4*i+j for j in range(4)] for i in range(rings)]
    fs = [tuple(reversed(vs[0])), tuple(vs[-1])]
    for low, high in zip(vs, vs[1:]):
        for j in range(4):
            k = (j+1) % 4
            fs.append((low[j], low[k], high[k], high[j]))
    return fs


def cone(faces):
    verts = {v for f in faces for v in f}
    count = Counter(e for f in faces for e in cycle_edges(f))
    assert all(n == 2 for n in count.values())
    n = max(verts) + 1
    centers = [n+i for i, _ in enumerate(faces)]
    out = [(z, u, v) for z, f in zip(centers, faces)
           for u, v in zip(f, f[1:] + f[:1])]
    return out, centers


def fixed_color_factor(a, faces, odd):
    # Equality of the third-vertex color across a shared edge
    # expresses the local face-label transport. Its equivalence
    # classes recover the invariant singleton-color factor.
    parent = {v: v for v in a}

    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x

    across = defaultdict(list)
    for f in faces:
        for e in cycle_edges(f):
            third, = set(f) - set(e)
            across[e].append(third)
    for xs in across.values():
        assert len(xs) == 2
        parent[find(xs[0])] = find(xs[1])
    cls = {v for v in a if find(v) == find(odd[0])}
    assert set(odd) <= cls
    assert all(len(set(f) & cls) == 1 for f in faces)
    return cls


def bipartition(a):
    lab = {}
    for start in sorted(a):
        if start in lab:
            continue
        lab[start] = 2
        q = deque([start])
        while q:
            u = q.popleft()
            for v in sorted(a[u]):
                if v not in lab:
                    lab[v] = 5 - lab[u]
                    q.append(v)
                assert lab[v] != lab[u]
    return lab


def check_two_odd(frame_faces):
    fs, centers = cone(frame_faces)
    a = check_sphere(fs)
    odd = sorted(v for v in a if len(a[v]) % 2)
    assert len(odd) == 2
    C = fixed_color_factor(a, fs, odd)
    assert C == set(centers)
    common = a[odd[0]] & a[odd[1]]
    assert common
    for v in sorted(common):
        hverts = set(a) - C - {v}
        hes = {edge(x, y) for x in hverts for y in a[x] & hverts}
        h = adjacency(hes, hverts)
        assert min(map(len, h.values())) >= 1
        assert len(distances(h, min(h))) == len(h)
        lab = bipartition(h) | {x: 1 for x in C} | {v: 0}
        check_partial(a, lab, {v})
    return len(common), fs, lab


def orient_three_edges(base, lengths):
    es = set(base)
    a = adjacency(es)
    assert min(map(len, a.values())) >= 2
    j = adjacency({e for e in es if lengths[e] == 3}, set(a))
    support = set()
    while j.keys() - support:
        start = min(j.keys() - support)
        component = set(distances(j, start))
        support |= component
        if len(component) == 1:
            continue
        # Independently find either a cycle, or a root leaf of a tree.
        n_edge = sum(len(j[x]) for x in component) // 2
        if n_edge == len(component) - 1:
            root = min(x for x in component if len(j[x]) == 1)
            assert any(lengths[edge(root, y)] != 3 for y in a[root])
            roots = [root]
        else:
            assert n_edge >= len(component)
            # An edge outside a chosen BFS tree closes a simple cycle.
            par = {start: None}
            q = deque([start])
            while q:
                x = q.popleft()
                for y in sorted(j[x]):
                    if y not in par:
                        par[y] = x
                        q.append(y)
            tree = {edge(x, y) for x, y in par.items() if y is not None}
            extras = sorted(e for e in es if lengths[e] == 3
                            and e[0] in component and e not in tree)
            u, v = extras[0]
            ta = adjacency(tree)
            dq = deque([(u, [u])])
            seen = {u}
            while dq:
                x, p = dq.popleft()
                if x == v:
                    break
                for y in sorted(ta[x] - seen):
                    seen.add(y)
                    dq.append((y, p + [y]))
            roots = p
        for x, y in zip(roots, roots[1:] + roots[:1]):
            if x != y:
                yield x, y
        discovered = set(roots)
        q = deque(roots)
        while q:
            y = q.popleft()
            for x in sorted(j[y] - discovered):
                discovered.add(x)
                q.append(x)
                yield x, y
        assert discovered == component


def subdivided_cone(base_faces, lengths):
    es = face_edges(base_faces)
    assert set(lengths) == es and min(lengths.values()) >= 2
    verts = {v for f in base_faces for v in f}
    direct = {edge(u, v): (u, v) for u, v in orient_three_edges(es, lengths)}
    # Remaining length-three edges may be oriented arbitrarily.
    for e in es:
        if lengths[e] == 3:
            direct.setdefault(e, e)
    paths = {}
    lab = {v: 2 for v in verts}
    n = max(verts) + 1
    for u, v in sorted(es):
        q = lengths[u, v]
        p = [u] + list(range(n, n+q-1)) + [v]
        n += q-1
        paths[u, v] = p
        if q % 2 == 0:
            colors = [2+i % 2 for i in range(q+1)]
        elif q == 3:
            colors = [2, 3, 0, 2]
            if direct[u, v] == (v, u):
                colors.reverse()
        else:
            assert q >= 5
            colors = [2, 3, 0, 2, 3, 2] + [3, 2]*((q-5)//2)
        assert len(colors) == len(p)
        assert colors[0] == colors[-1] == 2
        lab.update(zip(p, colors))
    sub_faces = []
    for f in base_faces:
        bf = []
        for u, v in zip(f, f[1:] + f[:1]):
            p = paths[edge(u, v)]
            if p[0] != u:
                p = p[::-1]
            assert p[0] == u and p[-1] == v
            bf.extend(p[:-1])
        assert len(bf) == len(set(bf))
        sub_faces.append(tuple(bf))
    faces, centers = cone(sub_faces)
    lab.update({z: 1 for z in centers})
    a = check_sphere(faces)
    check_no_nonfacial_triangle(a, faces)
    check_partial(a, lab)
    return faces, centers, lab


def fan_surgery(faces, lab, roots):
    a = check_sphere(faces)
    assert set(lab.values()) == {1, 2, 3}
    assert all(len(ns) % 2 == 0 and len(ns) >= 4 for ns in a.values())
    check_partial(a, lab, set())
    for w, u in roots:
        assert u in a[w]
        for z, _ in roots:
            if z != w:
                assert distances(a, w)[z] >= 5
    # Keep precisely the extant edges other than edges at removed centers.
    removed = {w for w, _ in roots}
    expected = {e for e in face_edges(faces) if not (set(e) & removed)}
    out = [f for f in faces if not (set(f) & removed)]
    blanks = set()
    newlab = dict(lab)
    for w, u in roots:
        cyc = link_cycle(faces, w)
        assert set(cyc) == a[w]
        assert {edge(x, y) for x, y in combinations(cyc, 2)
                if y in a[x]} == set(cycle_edges(cyc))
        i = cyc.index(u)
        cyc = cyc[i:] + cyc[:i]
        for j in range(2, len(cyc)-1):
            e = edge(u, cyc[j])
            assert e not in expected
            expected.add(e)
        for j in range(1, len(cyc)-1):
            out.append((u, cyc[j], cyc[j+1]))
        del newlab[w]
        newlab[u] = 0
        blanks.add(u)
    new_a = check_sphere(out, expected)
    assert sum(len(ns) % 2 for ns in new_a.values()) == 2*len(roots)
    check_partial(new_a, newlab, blanks)
    return out, newlab


def match_disk(sfaces, slab, boundary, prescribed, fresh):
    """Return mapped disk faces, labels, checking the controlled boundary."""
    sa = check_sphere(sfaces)
    ncol = len(set(slab.values()))
    assert ncol in {3, 4}
    assert boundary in sfaces
    # Fill a proper permutation on the boundary. In the Eulerian case,
    # each zero corner is completed temporarily with one distinct color.
    perm = {}
    for x, c in zip(boundary, prescribed):
        if c:
            assert slab[x] not in perm and c not in perm.values()
            perm[slab[x]] = c
    if ncol == 3:
        for x, c in zip(boundary, prescribed):
            if not c:
                color = min({1, 2, 3} - set(perm.values()))
                perm[slab[x]] = color
    else:
        for x, c in zip(boundary, prescribed):
            if not c:
                perm[slab[x]] = 4
        for c in set(slab.values()) - set(perm):
            missing, = {1, 2, 3, 4} - set(perm.values())
            perm[c] = missing
    assert len(set(perm.values())) == len(perm) == ncol
    dlab = {x: perm[c] if perm[c] != 4 else 0 for x, c in slab.items()}
    dlab.update(zip(boundary, prescribed))
    check_partial(sa, dlab, interior=set(sa) - set(boundary),
                  independent=(prescribed.count(0) <= 1))
    internal = sorted(set(sa) - set(boundary))
    mapping = dict(zip(internal, range(fresh, fresh+len(internal))))
    # Boundary vertex mapping is provided by the caller.
    return dlab, mapping


def insert(faces, lab, face, sfaces, slab, boundary):
    prescribed = tuple(lab[v] for v in face)
    dlab, mapping = match_disk(sfaces, slab, boundary, prescribed, max(lab)+1)
    m = mapping | dict(zip(boundary, face))
    out = list(faces)
    out.remove(face)
    out += [tuple(m[v] for v in f) for f in sfaces if f != boundary]
    newlab = lab | {m[v]: dlab[v] for v in mapping}
    a = check_sphere(out)
    check_partial(a, newlab)
    assert all(newlab[v] == c for v, c in lab.items())
    return out, newlab


def main():
    total = 0
    frames = [cycle_base(n) for n in (3, 5, 7, 9, 11)]
    frames += [chorded_even_cycle(n) for n in (4, 6, 8, 10, 12)]
    for f in frames:
        t, fs, lab = check_two_odd(f)
        total += t
    print(f"two-odd common-neighbor regressions: {len(frames)} frames, {total} deletions")

    tested = 0
    # Exhaust all small length choices on three cycle bases and K4.
    for f in [cycle_base(3), cycle_base(4), cycle_base(5), tetra_base()]:
        es = sorted(face_edges(f))
        for qs in product((2, 3, 4, 5), repeat=len(es)):
            subdivided_cone(f, dict(zip(es, qs)))
            tested += 1
    # Wheel instances include mixtures of length-three trees and cycles.
    for n in range(4, 9):
        f = wheel_base(n)
        es = sorted(face_edges(f))
        for j in range(12):
            qs = [2+((i*i+3*i+j*(i+1))%6) for i in range(len(es))]
            subdivided_cone(f, dict(zip(es, qs)))
            tested += 1
    print(f"face-coned subdivisions: {tested} checked triangulations")

    fans = 0
    for n in (4, 6, 8, 10, 12):
        fs, centers = cone(cycle_base(n))
        lab = {v: 2+v%2 for v in range(n)} | {z: 1 for z in centers}
        for w in centers:
            for u in range(n):
                fan_surgery(fs, lab, [(w, u)])
                fans += 1
    for rings in (4, 5, 6):
        f = prism_base(rings)
        fs, cs, lab = subdivided_cone(f, {e: 2 for e in face_edges(f)})
        a = check_sphere(fs)
        assert distances(a, cs[0])[cs[1]] >= 5
        for u in sorted(a[cs[0]]):
            for v in sorted(a[cs[1]]):
                fan_surgery(fs, lab, [(cs[0], u), (cs[1], v)])
                fans += 1
    print(f"Eulerian fan surgeries: {fans} checked choices")

    octa, oc = cone(cycle_base(4))
    octlab = {v: 2+v%2 for v in range(4)} | {z: 1 for z in oc}
    tetra = tetra_base()
    tlab = {v: v+1 for v in range(4)}
    _, fs, lab = check_two_odd(cycle_base(7))
    assert any(0 in [lab[v] for v in f] for f in fs)
    assert any(0 not in [lab[v] for v in f] for f in fs)
    glue = 0
    for face in fs:
        for source, slab in [(octa, octlab), (tetra, tlab)]:
            for boundary in source:
                insert(fs, lab, face, source, slab, boundary)
                glue += 1
    for prescribed in product(range(4), repeat=3):
        colored = [c for c in prescribed if c]
        if len(colored) == len(set(colored)):
            match_disk(octa, octlab, octa[0], prescribed, 100)
    print(f"triangle insertions: {glue} checked; all 34 admissible Eulerian boundary labelings")
    print("PASS: finite integer incidence and coloring regressions; general proofs are in README.md.")


if __name__ == "__main__":
    main()
