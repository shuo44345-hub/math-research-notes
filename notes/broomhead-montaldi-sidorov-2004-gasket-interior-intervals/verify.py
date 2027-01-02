"""Exact integer certificates for the triangular IFS interior intervals."""
from bisect import bisect_right
from itertools import groupby
from fractions import Fraction

Q = 10**8
H = 28
MAIN = (64214000, 64302000)
FIXED = (
    (64384900, 64385100),
    (64578990, 64579010),
    (64669000, 64671000),
    (64679900, 64680100),
    (64689990, 64690010),
    (64729000, 64731000),
    (64749900, 64750100),
    (64769900, 64770100),
)

def prefix_min(tree, i, infinity):
    value = infinity
    while i:
        value = min(value, tree[i])
        i -= i & -i
    return value

def update_min(tree, i, value):
    while i < len(tree) and tree[i] > value:
        tree[i] = value
        i += i & -i

def frontier(points, S):
    """Delete a lower-bound triple if an earlier triple is <= coordinatewise."""
    points = sorted(set(points))
    ys = sorted({v for _, v, _ in points})
    index = {v: i+1 for i, v in enumerate(ys)}
    tree = [S+1] * (len(ys)+1)
    result = []
    for x, y, z in points:
        i = index[y]
        if prefix_min(tree, i, S+1) <= z:
            continue
        result.append((x, y, z))
        update_min(tree, i, z)
    return result

def clip(v, S):
    p = tuple(max(x, 0) for x in v)
    return p if sum(p) <= S else None

def prune(words, kept, S):
    candidates = []
    for w in set(words):
        p = clip(w, S)
        if p is not None:
            candidates.append((p, w))
    if not kept:
        return [w for _, w in candidates]
    candidates.sort()
    ys = sorted({v for _, v, _ in kept})
    index = {v: i+1 for i, v in enumerate(ys)}
    tree = [S+1] * (len(ys)+1)
    j = 0
    result = []
    for (x, y, z), w in candidates:
        while j < len(kept) and kept[j][0] <= x:
            _, v, t = kept[j]
            update_min(tree, index[v], t)
            j += 1
        if prefix_min(tree, bisect_right(ys, y), S+1) > z:
            result.append(w)
    return result

def cover(kept, S):
    """All x-slabs, using only triangles started at or before the left end."""
    if not kept:
        return False, 0
    active = []
    last = 0
    checks = 0
    def slab(r):
        reach = 0
        top = S-r
        for y, s in sorted(active):
            if y > reach:
                return False
            upper = s-r
            if upper >= top:
                return True
            reach = max(reach, upper)
        return False
    for x, group in groupby(kept, lambda p: p[0]):
        if x > last:
            checks += 1
            if not slab(x):
                return False, checks
        active.extend((y, S-z) for _, y, z in group)
        last = x
    if last < S:
        checks += 1
        if not slab(S):
            return False, checks
    return True, checks

def certify(lo, hi, mode, H=H):
    assert 64*Q <= 100*lo <= 100*hi <= 65*Q
    # Common denominator Q^(H+1); S is the normalized coordinate scale.
    den = Q**H
    S = (2*lo-Q)*den
    T = [max((Q-lo)*lo**j, (Q-hi)*hi**j)*Q**(H-j)
         for j in range(H+1)]
    high = (Q-lo)*den
    low = (Q-hi)*den if mode == "variable" else high
    # Subtract target lower (a,a,0); first-letter cancellation is exact.
    words = [(0,-low,0), (-low,0,0), (-low,-low,high)]
    kept = []
    checks = 0
    for depth in range(1, H+1):
        words = prune(words, kept, S)
        r = (T[depth] if mode == "variable"
             else (Q-lo)*hi**depth*Q**(H-depth))
        new = []
        for x, y, z in words:
            for w in ((x+r,y+r,z), (x+r,y,z+r), (x,y+r,z+r)):
                p = clip(w, S)
                if p is not None:
                    new.append(p)
        kept = frontier(kept+new, S)
        if depth >= 8:
            ok, checks = cover(kept, S)
            if ok:
                return depth, len(kept), checks
        if not words:
            break
        w = T[depth]
        words = [v for x,y,z in words
                 for v in ((x+w,y,z), (x,y+w,z), (x,y,z+w))]
    return None

def adaptive(lo, hi):
    stack = [(lo,hi)]
    passed = []
    calls = 0
    while stack:
        l,h = stack.pop()
        calls += 1
        assert calls <= 2000
        result = certify(l,h,"variable")
        if result is not None:
            passed.append((l,h,*result))
            continue
        assert h-l > 1, (l,h)
        m = (l+h)//2
        stack.extend(((m,h),(l,m)))
    passed.sort()
    assert passed[0][0] == lo and passed[-1][1] == hi
    assert all(a[1] == b[0] for a,b in zip(passed,passed[1:]))
    return calls, passed

def endpoint(u):
    return f"{u//Q}.{u%Q:08d}"

def main():
    old = ((64390000,64410000),(64580000,64660000),
           (64700000,64720000))
    # Both thresholds are used only to state the exact scope of the results.
    f = lambda x: 3*x**4 - 3*x**3 + 2*x - 1
    g = lambda x: 2*x**3 - 2*x**2 + 2*x - 1
    assert f(Fraction(64212,100000)) < 0 < f(Fraction(MAIN[0],Q))
    assert g(Fraction(max(h for _,h in FIXED),Q)) < 0
    for l,h in (MAIN,)+FIXED:
        assert l < h and all(h<a or l>b for a,b in old)
    calls, rows = adaptive(*MAIN)
    print(f"variable overlap interval [{endpoint(MAIN[0])},{endpoint(MAIN[1])}]")
    print(f"adaptive calls={calls}, adjoining certified intervals={len(rows)}")
    print(f"max depth={max(r[2] for r in rows)}, max frontier={max(r[3] for r in rows)}, max slabs={max(r[4] for r in rows)}")
    width = MAIN[1]-MAIN[0]
    for lo,hi in FIXED:
        result = certify(lo,hi,"fixed")
        assert result is not None, (lo,hi)
        depth, triangles, slabs = result
        width += hi-lo
        print(f"fixed [{endpoint(lo)},{endpoint(hi)}] depth={depth}, frontier={triangles}, slabs={slabs}")
    print(f"total disjoint new interval length={endpoint(width)}")
    print("PASS: exact integer inner-triangle and complete-slab certificates")

if __name__ == "__main__":
    main()
