#!/usr/bin/env python3
"""Exact finite illustrations of the structural projection obstructions.

The uniform arguments are in README.md. Fraction arithmetic is used even
when examples happen to have integer coordinates.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def mul(c, a):
    return tuple(c*x for x in a)


def cross2(a, b):
    return a[0]*b[1] - a[1]*b[0]


def proj(S, u):
    return {dot(p, u) for p in S}


def distances(X):
    return Counter(abs(x-y) for x, y in combinations(X, 2))


def odd_support(M):
    return {r for r, c in M.items() if c % 2}


def check_pair_collision(X, B, t):
    counts = Counter(x+t*b for x in X for b in B)
    m = sum(n*(n-1)//2 for n in counts.values())
    dx, db = distances(X), distances(B)
    expected = sum(dx[t*r]*n for r, n in db.items())
    assert m == expected and m % 2
    assert max(counts.values()) <= 2
    assert len(counts) == len(X)*len(B)-m and len(counts) % 2
    return len(counts)


def choose_linear_form(vectors):
    """Avoid perpendiculars to a finite collection of nonzero 2D vectors."""
    vectors = [v for v in vectors if v != (0, 0)]
    for m in range(len(vectors)+2):
        v = (1, m)
        if all(dot(v, x) for x in vectors):
            return v
    raise AssertionError("finite perpendicular avoidance")


def ratios(B):
    # For a sorted triple, middle/whole and its reflection encode shape
    # modulo all orderings and nonzero affine scale.
    result = set()
    for x, y, z in combinations(sorted(B), 3):
        r = Q(y-x, z-x)
        result.update((r, 1-r))
    return result


def collinear_ratios(A):
    result = set()
    for a, b, c in combinations(A, 3):
        if cross2(sub(b, a), sub(c, a)) != 0:
            continue
        j = 0 if len({a[0], b[0], c[0]}) == 3 else 1
        result.update(ratios([a[j], b[j], c[j]]))
    return result


def check_shapes(A, B):
    assert collinear_ratios(A).isdisjoint(ratios(B))
    # Try linear forms until the same check holds for the injective image.
    for m in range(1, 300):
        X = proj(A, (1, m))
        if len(X) == len(A) and ratios(X).isdisjoint(ratios(B)):
            dx, db = distances(X), distances(B)
            t = Q(max(odd_support(dx)), min(odd_support(db)))
            return check_pair_collision(X, B, t)
    raise AssertionError("no form in illustration")


def check_direction(A, B, d):
    assert d != (0, 0)
    D = Counter(cross2(d, a) for a in A)
    assert max(D.values()) <= 2
    M = Counter()
    j = 0 if d[0] else 1
    for a, ap in combinations(A, 2):
        diff = sub(a, ap)
        if cross2(d, diff) == 0:
            M[abs(Q(diff[j], d[j]))] += 1
    db = distances(B)
    s = Q(max(odd_support(M)), min(odd_support(db)))
    S = [(*a, b) for a in A for b in B]
    R = [d]
    for (x, y, b), (xp, yp, bp) in combinations(S, 2):
        R.append((x-xp-s*(b-bp)*d[0], y-yp-s*(b-bp)*d[1]))
    v = choose_linear_form(R)
    u = (*v, -s*dot(v, d))
    counts = Counter(dot(p, u) for p in S)
    assert max(counts.values()) <= 2
    m = sum(n*(n-1)//2 for n in counts.values())
    assert m == sum(M[s*r]*n for r, n in db.items())
    assert m % 2 and len(counts) == len(S)-m and len(counts) % 2
    return len(counts)


def hull(P):
    P = sorted(set(P))
    if len(P) <= 1:
        return P
    def half(points):
        L = []
        for p in points:
            while len(L) >= 2 and cross2(sub(L[-1], L[-2]),
                                        sub(p, L[-2])) <= 0:
                L.pop()
            L.append(p)
        return L
    return half(P)[:-1] + half(reversed(P))[:-1]


def check_facet(A, B):
    """B are the exterior points (b_x,b_y,z), all z positive."""
    assert len(hull(A)) >= 3 and all(z > 0 for x, y, z in B)
    S = [(*a, 0) for a in A]+list(B)
    assert len(S) == len(set(S)) and len(S) % 2 == 0
    W = {}
    for i, (x, y, z) in enumerate(B):
        for a in A:
            w = (Q(x-a[0], z), Q(y-a[1], z))
            W.setdefault(w, []).append((i, a))
    E = {(Q(x-xp, z-zp), Q(y-yp, z-zp))
         for (x, y, z), (xp, yp, zp) in combinations(B, 2) if z != zp}
    H = hull(W)
    assert len(H) >= 3
    # The surjection holds for these finite slope polygons without
    # assuming line-all-evenness.
    source = {}
    for w in H:
        aa = {a for _, a in W[w]}
        assert len(aa) == 1
        source[w] = next(iter(aa))
    assert set(source.values()) == set(hull(A))
    bad = [w for w in H if w not in E]
    assert bad
    w = bad[0]
    assert len(W[w]) == 1
    # Normalize each nonhorizontal secant to vertical component 1.
    n = 0
    for p, q in combinations(S, 2):
        d = sub(p, q)
        if d[2] and (Q(d[0], d[2]), Q(d[1], d[2])) == w:
            n += 1
    assert n == 1
    R = []
    for p, q in combinations(S, 2):
        d = sub(p, q)
        R.append((d[0]-d[2]*w[0], d[1]-d[2]*w[1]))
    v = choose_linear_form(R)
    u = (*v, -dot(v, w))
    m = len(proj(S, u))
    assert m == len(S)-1 and m % 2
    return len(hull(A)), len(H), len(E), m


def main():
    X = {-2, 1, 3}
    Y = {-1, 2, 5}
    counts = Counter(Q(x, y) for x in X for y in Y)
    assert sum(counts.values()) == len(X)*len(Y)
    lam = next(r for r, n in sorted(counts.items()) if n % 2)
    T = {(x, 0, x*x) for x in X} | {(0, y, y*y) for y in Y}
    assert len(X & {lam*y for y in Y}) == counts[lam]
    m = len(proj(T, (1, lam, 0)))
    assert m == len(X)+len(Y)-counts[lam] and m % 2
    print(f"intersecting planes: ratio entries={len(counts)}, odd projection={m}")

    A5 = [(0, 0), (3, 0), (4, 2), (2, 4), (-1, 2)]
    B3 = [(0, 0, 2), (2, 1, 3), (0, 2, 5)]
    A4 = [(0, 0), (3, 0), (3, 2), (0, 2)]
    B4 = [(0, 0, 1), (0, 2, 2), (0, -1, 3), (0, 4, 4)]
    for A, B in [(A5, B3), (A4, B4)]:
        v, h, e, m = check_facet(A, B)
        print(f"facet: base vertices={v}, slope vertices={h}, "
              f"outside slopes={e}, odd projection={m}")

    A = [(0, 0), (1, 0), (2, 0), (0, 1)]
    B = [0, 1, 4, 5]
    m = check_shapes(A, B)
    print(f"product (a), shape-disjoint despite collinear triple: {m}")

    # Here both factors contain an equally spaced triple, but the
    # vertical direction on A has a single pair.
    B = [0, 1, 2, 4]
    assert not collinear_ratios(A).isdisjoint(ratios(B))
    m = check_direction(A, B, (0, 1))
    print(f"product (b), selected planar direction: {m}")

    Agrid = [(x, y) for x in range(3) for y in range(2)]
    B = [0, 2, 3, 7]
    X = proj(Agrid, (1, 4))
    assert len(X) == len(Agrid)
    db = distances(B)
    delta = min(db)
    assert db[delta] % 2
    t = Q(max(X)-min(X), delta)
    m = check_pair_collision(X, B, t)
    print(f"product (c), smallest gap of B odd: {m}")

    A = [(0, 0), (1, 0), (3, 0), (0, 1)]
    B = [0, 1, 2, 4]
    # Large horizontal near-perpendicular ratio, v=(1,10).
    X = proj(A, (1, 10))
    assert len(X) == len(A)
    dx = distances(X)
    eta = min(dx)
    assert eta == 1 and dx[eta] % 2
    assert distances(B)[1] % 2 == 0
    t = Q(eta, max(B)-min(B))
    m = check_pair_collision(X, B, t)
    print(f"product (d), smallest directional gap of A odd: {m}")

    A = [(0, 0), (1, 0), (2, 0), (0, 1)]
    a0 = (0, 1)
    K = [-2, -1, 1, 3]
    assert len(K) % 2 == 0 and all(K)
    assert all(cross2(sub(a, a0), sub(b, a0))
               for a, b in combinations([a for a in A if a != a0], 2))
    T = {mul(k, sub(a, a0)) for a in A for k in K}
    assert len(T) == 1+(len(A)-1)*len(K) and len(T) % 2
    v = choose_linear_form([sub(a, b) for a, b in combinations(T, 2)])
    S = [(*mul(k, a), k) for a in A for k in K]
    u = (*v, -dot(v, a0))
    m = len(proj(S, u))
    assert m == len(T)
    print(f"homothetic layers: even scale count={len(K)}, odd projection={m}")
    print("PASS: exact geometric illustrations (not a size-cutoff proof).")


if __name__ == "__main__":
    main()
