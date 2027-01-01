"""Exact finite certificate for the AP-rich five-point generator reduction."""
from itertools import combinations
from fractions import Fraction
from functools import lru_cache, reduce
from math import gcd

EXPECTED = [
    ((0,1,2,3,4), 163,81,4),
    ((0,1,2,3,5), 131,34,3),
    ((0,1,2,3,6), 140,44,3),
    ((0,1,2,4,6), 131,38,3),
    ((0,1,2,4,7), 139,31,3),
    ((0,1,2,4,8), 130,24,3),
    ((0,2,3,4,5), 131,34,3),
    ((0,2,3,4,6), 171,97,4),
    ((0,2,3,4,8), 130,28,3),
    ((0,2,4,5,6), 131,38,3),
    ((0,2,4,5,8), 139,32,3),
    ((0,3,4,5,6), 140,44,3),
    ((0,3,4,6,8), 139,32,3),
    ((0,3,5,6,7), 139,31,3),
    ((0,4,5,6,8), 130,28,3),
    ((0,4,6,7,8), 130,24,3),
]

def det3(a):
    return (
        a[0][0] * (a[1][1]*a[2][2] - a[1][2]*a[2][1])
        - a[0][1] * (a[1][0]*a[2][2] - a[1][2]*a[2][0])
        + a[0][2] * (a[1][0]*a[2][1] - a[1][1]*a[2][0])
    )

def aps(S):
    return frozenset(t for t in combinations(sorted(S), 3)
                     if t[0] + t[2] == 2*t[1])

def templates():
    rows = [
        tuple(-1 if i <= u < j else 1 if j <= u < k else 0
              for u in range(4))
        for i,j,k in combinations(range(5), 3)
    ]
    T = set()
    examined = positive = 0
    for R in combinations(rows, 3):
        examined += 1
        v = [(-1)**i * det3([[r[j] for j in range(4) if j != i]
                             for r in R])
             for i in range(4)]
        if all(x < 0 for x in v):
            v = [-x for x in v]
        if not all(x > 0 for x in v):
            continue
        positive += 1
        g = reduce(gcd, v)
        t = [0]
        for x in v:
            t.append(t[-1] + x//g)
        assert len(aps(t)) >= 3
        T.add(tuple(t))
    assert examined == 120 and positive == 22
    assert sorted(T) == [t for t,_,_,_ in EXPECTED]
    print(f"gap row choices {examined}; positive {positive}; templates {len(T)}")
    return sorted(T)

def candidates(A, T):
    out = set()
    for u0,u1,u2 in aps(A):
        for t in T:
            for v0,v1,v2 in aps(t):
                s = Fraction(u1-u0, v1-v0)
                B = tuple(u0+s*(x-v0) for x in t)
                assert B[0] < B[1] < B[2] < B[3] < B[4]
                assert set((u0,u1,u2)).issubset(B)
                assert len(aps(B)) >= 3
                out.add(B)
    return sorted(out)

def bits(x):
    while x:
        b = x & -x
        yield b.bit_length()-1
        x ^= b

def maximal_cliques(adj, root):
    """Pivoted Bron-Kerbosch, with the chosen root in every clique."""
    def visit(R, P, X):
        if not (P | X):
            yield tuple(bits(R))
            return
        u = max(bits(P | X), key=lambda j: (P & adj[j]).bit_count())
        for v in bits(P & ~adj[u]):
            b = 1 << v
            yield from visit(R | b, P & adj[v], X & adj[v])
            P ^= b
            X |= b
    yield from visit(1 << root, adj[root], 0)

def union_ie(D):
    """Group terms of inclusion-exclusion by union bitmask."""
    coeff = {}
    for d in D:
        new = {d: 1}
        for u,c in coeff.items():
            w = u | d
            new[w] = new.get(w, 0) - c
        for u,c in new.items():
            coeff[u] = coeff.get(u, 0) + c
        coeff = {u:c for u,c in coeff.items() if c}
    return sum((Fraction(c, 1 << u.bit_count()) for u,c in coeff.items()),
               Fraction(0))

def minimal(D):
    out = []
    for d in sorted(set(D), key=lambda d: (d.bit_count(), d)):
        if not any(d & e == e for e in out):
            out.append(d)
    return tuple(sorted(out))

@lru_cache(maxsize=None)
def shannon(D):
    """Exact conditioning on a point, on canonical minimal generators."""
    if not D:
        return Fraction(0)
    if D[0] == 0:
        return Fraction(1)
    U = 0
    for d in D:
        U |= d
    j = max(bits(U), key=lambda j: sum(bool(d & (1 << j)) for d in D))
    b = 1 << j
    absent = minimal(d for d in D if not d & b)
    present = minimal(d & ~b for d in D)
    return (shannon(absent) + shannon(present))/2

def check():
    T = templates()
    total = stars = 0
    for A,n,nc,ns in EXPECTED:
        C = candidates(A, T)
        assert len(C) == n
        a = C.index(A)
        AP = [aps(B) for B in C]
        adj = [
            sum(1 << j for j,V in enumerate(AP) if i != j and U & V)
            for i,U in enumerate(AP)
        ]
        assert adj[a] == ((1 << n)-1) ^ (1 << a)
        ground = sorted(set().union(*(set(B) for B in C)))
        index = {x:i for i,x in enumerate(ground)}
        masks = [sum(1 << index[x] for x in B) for B in C]
        seen = set()
        star = 0
        best = Fraction(0)
        for Q in maximal_cliques(adj, a):
            assert a in Q and Q not in seen
            seen.add(Q)
            clique = sum(1 << i for i in Q)
            common_neighbors = (1 << n)-1
            common = set(AP[a])
            for i in Q:
                assert (clique ^ (1 << i)) & ~adj[i] == 0
                common_neighbors &= adj[i]
                common &= AP[i]
            assert common_neighbors == 0
            if common:
                star += 1
                continue
            D = tuple(sorted(masks[i] for i in Q))
            p = union_ie(D)
            q = shannon(D)
            assert p == q
            assert p <= Fraction(511,4096) < Fraction(1,8)
            best = max(best,p)
        assert len(seen) == nc and star == ns
        assert best == Fraction(511,4096)
        total += len(seen)
        stars += star
        print(f"{A}: {n} candidates, {nc} cliques, {ns} star, "
              f"nonstar max {best}")
        shannon.cache_clear()
    assert total == 640 and stars == 50
    print(f"total {total} maximal cliques, {stars} star, {total-stars} nonstar")
    print("all sixteen exact nonstar maxima 511/4096; IE and conditioning agree")
    print("finite affine reduction certificate PASS")

if __name__ == "__main__":
    check()
