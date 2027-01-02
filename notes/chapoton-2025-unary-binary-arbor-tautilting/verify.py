"""Exact finite regression checks; no external packages.

A shape is an ordered tuple of its child shapes. Unary-side orientation
choices are enumerated separately in the polygon test.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import comb


@lru_cache(None)
def shapes(n):
    if n == 1:
        return ((),)
    return tuple((x,) for x in shapes(n - 1)) + tuple(
        (x, y)
        for i in range(1, n - 1)
        for x in shapes(i)
        for y in shapes(n - 1 - i)
    )


def multiply(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return tuple(c)


def product_poly(polys):
    r = (1,)
    for p in polys:
        r = multiply(r, p)
    return r


@lru_cache(None)
def defects(t):
    # Given a child defect sum s, each new defect 0,...,s+1
    # is available once.
    h = product_poly(defects(c) for c in t)
    return tuple(sum(h[max(0, j - 1):]) for j in range(len(h) + 1))


@lru_cache(None)
def balances(t):
    h = product_poly(balances(c) for c in t)
    shifted = multiply((1, 2, 1), h)
    assert shifted[0] == h[0]
    return shifted[1:]


def shift(p):
    return tuple(sum(p[k] * comb(k, j) for k in range(j, len(p)))
                 for j in range(len(p)))


def descendant_sets(t):
    sets = []
    def visit(s):
        i = len(sets)
        sets.append(None)
        for c in s:
            visit(c)
        sets[i] = tuple(range(i, len(sets)))
    visit(t)
    return tuple(sets)


def direct_lattice(ds):
    n = len(ds)
    counts = Counter()
    for x in product(*(range(len(s) + 1) for s in ds)):
        if all(sum(x[i] for i in s) <= len(s) for s in ds):
            counts[n - sum(x)] += 1
    return tuple(counts[i] for i in range(n + 1))


def direct_endpoints(ds):
    n = len(ds)
    counts = Counter()
    # Each pair is distinct, including the two difference-zero choices.
    for pairs in product(((0, 0), (0, 1), (1, 0), (1, 1)), repeat=n):
        delta = tuple(d - u for d, u in pairs)
        b = tuple(sum(delta[i] for i in s) for s in ds)
        if min(b) < 0:
            continue
        d, u = zip(*pairs)
        k = tuple(bv + uv for bv, uv in zip(b, u))
        # Check side consistency against the local recurrence, using
        # immediate child intervals recovered independently.
        for v, s in enumerate(ds):
            child = []
            j = v + 1
            while j < v + len(s):
                child.append(j)
                j += len(ds[j])
            assert j == v + len(s)
            assert k[v] == d[v] + sum(k[w] - u[w] for w in child)
            assert k[v] >= u[v]
        counts[b[0]] += 1
    return tuple(counts[i] for i in range(n + 1))


def unary_count(t):
    return (len(t) == 1) + sum(unary_count(c) for c in t)


def polygon(t, unary):
    # Cyclic boundary is counterclockwise. Attach along a->b by
    # inserting fresh x,y between a,b; new cell (a,x,y,b).
    # Its internal sides (y,b),(b,a),(a,x) in counterclockwise order
    # give incoming child, parent, outgoing child for binary nodes.
    boundary = [0, 1, 2, 3]
    cells = [(0, 1, 2, 3)]
    diagonals = []
    serial = 4
    choose = iter(unary)

    def attach(s, a, b):
        nonlocal serial
        i = boundary.index(a)
        assert boundary[(i + 1) % len(boundary)] == b
        x, y = serial, serial + 1
        serial += 2
        boundary[i + 1:i + 1] = [x, y]
        cells.append((a, x, y, b))
        diagonals.append((a, b))
        if len(s) == 2:
            attach(s[0], y, b)
            attach(s[1], a, x)
        elif len(s) == 1:
            attach(s[0], *((a, x) if next(choose) else (y, b)))

    attach(t, 0, 1)
    assert next(choose, None) is None
    n = len(diagonals)
    assert len(cells) == n + 1 and len(boundary) == 2 * n + 4
    pos = {x: 2*i for i, x in enumerate(boundary)}
    return tuple(tuple(pos[x] for x in c) for c in cells), len(boundary)


def crosses(e, f):
    a, b = sorted(e)
    c, d = sorted(f)
    if len({a, b, c, d}) < 4:
        return False
    return (a < c < b) != (a < d < b)


def maximal_chord_sets(cells, m):
    # Hollow vertices are even; solid vertices odd.  A solid chord is
    # an accordion iff it crosses 0 or 2 adjacent sides per cell.
    sides = [tuple(zip(c, c[1:] + c[:1])) for c in cells]
    chords = []
    for e in combinations(range(1, 2*m, 2), 2):
        if e[1] - e[0] in (2, 2*m - 2):
            continue
        ok = True
        for cell in sides:
            inds = [j for j, f in enumerate(cell) if crosses(e, f)]
            if inds and (len(inds) != 2 or (inds[1] - inds[0]) not in (1, 3)):
                ok = False
                break
        if ok:
            chords.append(e)

    adj = {i: {j for j, f in enumerate(chords)
               if j != i and not crosses(e, f)}
           for i, e in enumerate(chords)}
    counts = Counter()

    # Exact maximal clique enumeration (Bron--Kerbosch with pivot).
    def visit(size, p, x):
        if not p and not x:
            counts[size] += 1
            return
        pivot = max(p | x, key=lambda i: len(adj[i] & p))
        for v in sorted(p - adj[pivot]):
            visit(size + 1, p & adj[v], x & adj[v])
            p.remove(v)
            x.add(v)

    visit(0, set(adj), set())
    return counts


def main():
    polynomial_count = direct_count = polygon_count = 0
    for n in range(1, 11):
        for t in shapes(n):
            d, b = defects(t), balances(t)
            assert shift(d) == b
            assert sum(d) == b[0]
            polynomial_count += 1
            if n <= 6:
                ds = descendant_sets(t)
                assert direct_lattice(ds) == d
                assert direct_endpoints(ds) == b
                direct_count += 1
            if n <= 5:
                for unary in product((0, 1), repeat=unary_count(t)):
                    cells, m = polygon(t, unary)
                    assert maximal_chord_sets(cells, m) == {n: sum(d)}
                    polygon_count += 1
    # Original example: root with leaf and unary-child-then-leaf.
    assert sum(defects(((), ((),)))) == 33
    chain = ()
    for n in range(1, 11):
        assert sum(defects(chain)) == comb(2*n + 2, n + 1) // (n + 2)
        chain = (chain,)
    print("ordered unary-binary shapes n=1..10:", polynomial_count)
    print("direct lattice and Boolean endpoint spectra n=1..6:", direct_count)
    print("maximal noncrossing accordion sets, all unary orientations n=1..5:",
          polygon_count)
    print("original four-vertex example: 33")
    print("old Catalan chain checks: 10")
    print("Finite exact illustrations only; uniform equality is proved in the note.")


if __name__ == "__main__":
    main()
