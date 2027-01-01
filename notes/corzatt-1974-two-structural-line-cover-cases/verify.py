#!/usr/bin/env python3
"""Exact finite regressions, not proofs of the unbounded theorems."""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import gcd


def cross(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])


def hull(points):
    p = sorted(set(points))
    def half(seq):
        h = []
        for z in seq:
            while len(h) >= 2 and cross(h[-2], h[-1], z) <= 0:
                h.pop()
            h.append(z)
        return h
    h = half(p)[:-1] + half(reversed(p))[:-1]
    assert len(h) >= 3
    return h


def edges(p):
    return list(zip(p, p[1:] + p[:1]))


def bounds(p):
    return tuple(f(z[i] for z in p) for i in (0, 1) for f in (min, max))


def lattice_points(p):
    xmin, xmax, ymin, ymax = bounds(p)
    es = edges(p)
    return [(x, y) for x in range(xmin, xmax+1)
            for y in range(ymin, ymax+1)
            if all(cross(a, b, (x, y)) >= 0 for a, b in es)]


def chord(p, y):
    xs = []
    for (x0, y0), (x1, y1) in edges(p):
        if y0 == y1 == y:
            xs.extend([F(x0), F(x1)])
        elif y0 != y1 and min(y0, y1) <= y <= max(y0, y1):
            xs.append(F(x0) + F(y-y0, y1-y0)*(x1-x0))
    assert xs
    return max(xs)-min(xs)


def maximum_chord(p):
    return max(chord(p, y) for x, y in p)


def canonical(a, b, c):
    g = gcd(abs(a), abs(b))
    assert g and c % g == 0
    a, b, c = a//g, b//g, c//g
    if a < 0 or (a == 0 and b < 0):
        return -a, -b, -c
    return a, b, c


def line(z, w):
    a, b = w[1]-z[1], z[0]-w[0]
    return canonical(a, b, -a*z[0]-b*z[1])


def masks(points):
    d = defaultdict(int)
    for i, z in enumerate(points):
        d[0, 1, -z[1]] |= 1 << i
        for j in range(i):
            d[line(z, points[j])] |= (1 << i) | (1 << j)
    keys = sorted(d)
    return keys, [d[k] for k in keys]


def minimum_cover(points, upper, core=None):
    """Exhaustive decision with safe cardinality pruning (small inputs only)."""
    keys, ms = masks(points)
    N = len(points)
    full = (1 << N)-1
    coremask = sum(1 << j for j, z in enumerate(points)
                   if core is not None and 0 <= z[0] < core
                   and 0 <= z[1] < core)
    incident = [[] for _ in points]
    for j, mask in enumerate(ms):
        todo = mask
        while todo:
            bit = todo & -todo
            incident[bit.bit_length()-1].append(j)
            todo ^= bit
    @lru_cache(None)
    def search(rem, budget):
        if not rem:
            return ()
        if not budget:
            return None
        counts = [(rem & mask).bit_count() for mask in ms]
        gain = max(counts)
        total = rem.bit_count()
        if total > budget*gain:
            return None
        rc = rem & coremask
        core_counts = [(rc & mask).bit_count() for mask in ms]
        cg = max(core_counts)
        ct = rc.bit_count()
        if ct > budget*cg:
            return None
        need = total-(budget-1)*gain
        cn = ct-(budget-1)*cg
        # Any valid next line satisfies both bounds.  In a cover there is
        # one such line passing through every remaining point.
        viable = [q > 0 and q >= need and r >= cn
                  for q, r in zip(counts, core_counts)]
        todo = rem
        choose = None
        while todo:
            bit = todo & -todo
            candidates = [j for j in incident[bit.bit_length()-1] if viable[j]]
            if not candidates:
                return None
            if choose is None or len(candidates) < len(choose):
                choose = candidates
            todo ^= bit
        for j in sorted(choose, key=lambda j: (-counts[j], keys[j])):
            tail = search(rem & ~ms[j], budget-1)
            if tail is not None:
                return (j,) + tail
        return None
    low = (N+max(m.bit_count() for m in ms)-1)//max(m.bit_count() for m in ms)
    if core is not None:
        low = max(low, core)
    for k in range(low, upper+1):
        ans = search(full, k)
        if ans is not None:
            assert len(ans) == k
            witness = [keys[j] for j in ans]
            assert covered(points, witness)
            return k, witness
    raise AssertionError("upper bound was not attained")


def covered(points, ls):
    return all(any(a*x+b*y+c == 0 for a,b,c in ls) for x,y in points)


def directions(ls):
    return len({(a,b) for a,b,c in ls})


def horizontal_witness(points):
    rows = defaultdict(list)
    for z in points:
        rows[z[1]].append(z)
    ylo, yhi = min(rows), max(rows)
    eps = ylo < yhi and len(rows[ylo]) == len(rows[yhi]) == 1
    if eps:
        ls = [line(rows[ylo][0], rows[yhi][0])]
        ls += [(0,1,-y) for y in sorted(rows) if y not in (ylo,yhi)]
    else:
        ls = [(0,1,-y) for y in sorted(rows)]
    assert covered(points, ls)
    return ls


def square(m):
    return [(0,0),(m-1,0),(m-1,m-1),(0,m-1)]


def tips(m,t):
    return square(m)+[(1,m-1+t),(2,-t),(-t,1),(m-1+t,2)]


def elong(j):
    return [(0,0),(-5*j,j),(5*j,j),(1,3*j)]


def cap_check(p, points, m):
    xmin,xmax,ymin,ymax = bounds(p)
    assert xmin <= 0 and ymin <= 0 and xmax >= m-1 and ymax >= m-1
    assert 4*(xmax-xmin-(m-1)) <= m-1
    assert 4*(ymax-ymin-(m-1)) <= m-1
    S = set(points)
    assert all((x,y) in S for x in range(m) for y in range(m))
    results = []
    forced = 0
    for pp, qq in ((p,points), (hull([(y,x) for x,y in p]),[(y,x) for x,y in points])):
        _,_,lo,hi = bounds(pp)
        rows = defaultdict(list)
        for z in qq:
            rows[z[1]].append(z)
        assert set(rows) == set(range(lo,hi+1))
        T = [-lo, hi-(m-1)]
        h = T.copy()
        while max(h) >= 2:
            s = sum(h)
            active = [i for i in (0,1) if h[i]]
            lengths = {i:F((m-1)*(h[i]-1),T[i]) for i in active}
            i = max(active, key=lambda i: lengths[i])
            assert lengths[i] >= s+1
            y = (lo+h[0]-1) if i == 0 else (hi-h[1]+1)
            assert chord(pp,y) >= lengths[i]
            assert len(rows[y]) >= s+1
            h[i] -= 1
            forced += 1
        assert h == [int(t>0) for t in T]
        eps = all(T) and len(rows[lo]) == len(rows[hi]) == 1
        ls = [(0,1,-y) for y in sorted(rows) if not eps or y not in (lo,hi)]
        if eps:
            ls.append(line(rows[lo][0],rows[hi][0]))
        assert len(ls) == hi-lo+1-int(eps)
        assert covered(qq,ls) and directions(ls) <= 2
        results.append(len(ls))
    return min(results), forced


def main():
    # Exhaustive minimum-cardinality searches for a handful of small sets.
    # The line set is exhaustive for cardinality, since replacing a line
    # that hits just one point by that point's row cannot lose coverage.
    small_elongated = [
        [(0,0),(-3,1),(3,1),(0,2)],
        [(-2,0),(4,0),(2,2)],
        [(0,0),(-4,1),(4,1),(1,3)],
        [(-4,0),(4,0),(5,2),(-1,3)],
        [(0,0),(-4,2),(4,2),(0,4)],
        elong(2),
    ]
    n1 = 0
    for seed in small_elongated:
        p = hull(seed)
        points = lattice_points(p)
        _,_,lo,hi = bounds(p)
        w = hi-lo
        L = maximum_chord(p)
        assert 3*L >= 5*w
        k, ls = minimum_cover(points, hi-lo+1)
        if k == hi-lo+1:
            ls = [(0,1,-y) for y in range(lo,hi+1)]
        assert covered(points,ls) and directions(ls) <= 4
        if seed == elong(2):
            assert k == 6
        n1 += 1
    print("elongated: exact finite minima and <=4-direction witnesses:",n1)

    small_caps = [
        (4,square(4)), (5,square(5)+[(1,5)]),
        (9,tips(9,1)),
        (9,square(9)+[(1,9),(4,9),(3,-1)]),
    ]
    n2 = 0
    for m, seed in small_caps:
        p = hull(seed)
        points = lattice_points(p)
        predicted,_ = cap_check(p,points,m)
        k,ls = minimum_cover(points,predicted,core=m)
        assert k == predicted and covered(points,ls)
        n2 += 1
    print("square margins: exact finite minima equal formula:",n2)

    # Larger families: exact lattice points, explicit upper witnesses,
    # chord lower bounds and cap-iteration checks; no exhaustive search.
    n3 = 0
    for j in (3,5,10,20,40):
        p = hull(elong(j))
        points = lattice_points(p)
        _,_,lo,hi = bounds(p)
        assert hi-lo == 3*j and maximum_chord(p) == 10*j
        assert all(chord(p,y) >= 5 for y in range(lo+1,hi))
        ls = horizontal_witness(points)
        assert len(ls) == 3*j and directions(ls) == 2
        n3 += 1
    print("elongated larger explicit families:",n3)
    n4 = forced = 0
    for m,t in ((17,2),(33,4),(65,8),(101,12),(129,16)):
        p = hull(tips(m,t))
        points = lattice_points(p)
        predicted,count = cap_check(p,points,m)
        assert predicted == m+2*t-1
        assert 2*m-1 > predicted
        ls = horizontal_witness(points)
        assert len(ls) == predicted and directions(ls) == 2
        forced += count
        n4 += 1
    print("four-tip larger families:",n4,"; exact cap-force steps:",forced)
    print("PASS: all finite geometric regressions (not unbounded proofs)")


if __name__ == "__main__":
    main()
