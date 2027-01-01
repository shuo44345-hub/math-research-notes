#!/usr/bin/env python3
"""Exact finite regression for the list classification and cut/parity arguments.

No external packages or data. This is illustrative verification, not the theorem.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations


def reflected(f):
    return tuple(7-i for i in reversed(f))


def case(f):
    if 0 in f or 7 in f:
        return "endpoint"
    if 3 not in f and 4 not in f:
        return "balanced"
    if all(b-a > 1 for a, b in zip(f, f[1:])):
        return "nonconsecutive"
    if f[-1]-f[0] == 2:
        return "contiguous"
    return {
        (1, 3, 4): "A",
        (2, 3, 5): "B",
        (1, 4, 5): "C",
        (1, 2, 4): "bridge parity",
    }[min(f, reflected(f))]


def list_checks():
    lists = list(combinations(range(8), 3))
    counts = Counter(case(f) for f in lists)
    expected = {
        "endpoint": 36, "balanced": 4, "nonconsecutive": 4,
        "contiguous": 4, "A": 2, "B": 2, "C": 2, "bridge parity": 2
    }
    assert dict(counts) == expected
    assert all(case(f) == case(reflected(f)) for f in lists)
    endpoint_local = 0
    for f in lists:
        if case(f) != "endpoint":
            continue
        for i in range(4):
            c = 7-i
            for out in sorted({i//2, (i+1)//2}):
                residual = [j-out for j in f if out <= j <= out+c]
                assert 2*len(residual) <= c
                endpoint_local += 1
    assert endpoint_local == 216
    print("All 56 lists:", ", ".join(f"{a}={b}" for a, b in expected.items()))
    print("Endpoint-list translated bound:", endpoint_local, "exact local cases")


def family_checks():
    a_count = b_count = c_count = 0
    for k in range(1, 41):
        d = 2*k+1
        whole = set(range(d+1))
        for a in range(k+1):
            b = k-a
            if a >= 1 and 2*b >= k+1:
                low = set(range(0, 2*a+1, 2))
                high = set(range(d-b, d+1))
                assert not low & high
                assert len(low | high) == k+2
                assert (2*b-1)**2+d <= 4*b*b
                assert (2*a+1)+(2*b-1) == d-1
                assert d-(2*a+1) == 2*b
                # Maximum Hall right-hand-side per vertex, exactly rational.
                hall = (1-Fraction(1, 2*b))*Fraction(2*b-1, 2)+Fraction(d, 4*b)
                assert hall <= b
                a_count += 1
                if k == 3 and a == 1 and b == 2:
                    assert whole-(low | high) == {1, 3, 4}
            if b >= 1:
                low = set(range(a+1))
                indeg = {0} | set(range(1, 2*b, 2))
                high = {d-j for j in indeg}
                assert not low & high
                assert len(low | high) == k+2
                assert min(high) == 2*a+2
                b_count += 1
                if k == 3 and a == 1 and b == 2:
                    assert whole-(low | high) == {2, 3, 5}
        for r in range(1, k):
            allowed = (set(range(k+1))-{r}) | {d-1, d}
            assert len(allowed) == k+2
            assert 0 <= r-1 <= k and 0 <= r+1 <= k
            assert whole-allowed == {r} | set(range(k+1, d-1))
            c_count += 1
            if k == 3 and r == 1:
                assert whole-allowed == {1, 4, 5}
    print(f"Odd-family parameter checks k<=40: A={a_count}, B={b_count}, C={c_count}")


def edge(u, v):
    assert u != v
    return (min(u, v), max(u, v))


def complete(vertices):
    return set(combinations(sorted(vertices), 2))


def cycle_edges(vertices):
    return {edge(a, b) for a, b in zip(vertices, vertices[1:]+vertices[:1])}


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask ^= bit


class Graph:
    def __init__(self, n, edges):
        self.n = n
        self.edges = set(edges)
        self.full = (1 << n)-1
        self.adj = [0]*n
        for u, v in self.edges:
            assert 0 <= u < v < n
            self.adj[u] |= 1 << v
            self.adj[v] |= 1 << u
        self.deg = [x.bit_count() for x in self.adj]
        assert sum(self.deg) == 2*len(self.edges)

    def neigh(self, v, mask):
        return (self.adj[v] & mask).bit_count()

    def e(self, mask):
        return sum(self.neigh(v, mask) for v in bits(mask))//2

    def cut(self, mask):
        return sum(self.neigh(v, self.full ^ mask) for v in bits(mask))

    def between(self, s, t):
        assert not s & t
        return sum(self.neigh(v, t) for v in bits(s))

    def components(self, mask):
        out = []
        while mask:
            c = 0
            frontier = mask & -mask
            while frontier:
                c |= frontier
                nxt = 0
                for v in bits(frontier):
                    nxt |= self.adj[v]
                frontier = nxt & mask & ~c
            out.append(c)
            mask ^= c
        return out

    def precompute(self):
        # Exact internal-edge counts and degree sums for efficient cut replay.
        size = 1 << self.n
        es, ds = [0]*size, [0]*size
        for m in range(1, size):
            bit = m & -m
            v = bit.bit_length()-1
            rest = m ^ bit
            es[m] = es[rest]+self.neigh(v, rest)
            ds[m] = ds[rest]+self.deg[v]
        return es, ds


def prepare_bounds(H, attachment, es, ds):
    eps = [int(v == attachment) for v in range(H.n)]
    h = H.deg
    assert min(h) >= 2 and max(h) <= 7
    assert all(h[v]+eps[v] <= 7 for v in range(H.n))
    assert len(H.components(H.full)) == 1
    cuts = [ds[m]-2*es[m] for m in range(1 << H.n)]
    assert min(cuts[1:-1]) >= 2
    f = [h[v]+eps[v] for v in range(H.n)]
    g = [i-4 for i in f]
    z = None
    reason = "unmodified"
    if (sum(f)-len(H.edges)) % 2:
        small = [v for v in range(H.n) if not eps[v] and h[v] <= 5]
        if small:
            z, reason = small[0], "small nonattachment"
        elif attachment is not None and h[attachment] <= 3:
            z, reason = attachment, "small attachment"
        else:
            lowcuts = [m for m in range(1, H.full) if cuts[m] <= 3]
            if lowcuts:
                p = min(lowcuts, key=lambda m: (m.bit_count(), m))
                assert p.bit_count() >= 7
                assert all(not (p & x and p & (H.full ^ x)) for x in lowcuts)
                roots = [v for v in bits(p)
                         if not eps[v] and not H.neigh(v, H.full ^ p)]
                assert roots
                z, reason = roots[0], "protected cut"
            else:
                z = next(v for v in range(H.n) if not eps[v])
                reason = "protected no cut"
            assert 6 <= h[z] <= 7 and not eps[z]
            assert len(H.components(H.full ^ (1 << z))) == 1
            assert all((m & (1 << z)) or not H.neigh(z, m) for m in lowcuts)
        f[z] = g[z] = h[z]+eps[z]-1
    assert (sum(f)-len(H.edges)) % 2 == 0
    assert all(g[v] <= f[v] and (f[v]-g[v]) % 2 == 0 for v in range(H.n))
    for v in range(H.n):
        allowed = {i+7-h[v]-eps[v] for i in range(h[v]+1)
                   if g[v] <= i <= f[v] and (i-f[v]) % 2 == 0}
        assert allowed and allowed <= {3, 5, 6, 7}
    return eps, f, g, z, reason, cuts


def sum_by_mask(values):
    vals = [0]*(1 << len(values))
    for m in range(1, len(vals)):
        bit = m & -m
        vals[m] = vals[m ^ bit]+values[bit.bit_length()-1]
    return vals


def verify_block(H, attachment=None, all_pairs=True):
    es, ds = H.precompute()
    eps, f, g, z, reason, cuts = prepare_bounds(H, attachment, es, ds)
    fm, gm, em = sum_by_mask(f), sum_by_mask(g), sum_by_mask(eps)
    checks = 0
    minimum = None
    critical = 0
    for s in range(1 << H.n) if all_pairs else (0,):
        remaining = H.full ^ s
        t = remaining
        while True:
            u = remaining ^ t
            comps = H.components(u)
            q = sum((fm[c]+es[c]+H.between(s, c)) % 2 for c in comps)
            eta = fm[s]-es[s]+ds[t]-es[t]-gm[t]-q
            correction = 0
            if z is not None:
                correction = int(bool(s & (1 << z)))+3*int(bool(t & (1 << z)))
            # Formula (8), multiplied by 2 to keep integers.
            twice = (cuts[s]+cuts[t]-2*q+ds[s]+2*em[s]
                     +8*t.bit_count()-ds[t]-2*em[t]-2*correction)
            assert twice == 2*eta
            assert eta >= 0 and eta % 2 == 0
            if s or t:
                assert 2*q <= cuts[s]+cuts[t]-2*H.between(s, t)
            if (reason.startswith("protected") and not s
                    and t & (1 << z) and t.bit_count() in (2, 3)):
                # Exact checks of (11) and (12).
                total = 0
                for c in comps:
                    m = H.neigh(z, c)
                    if m:
                        assert cuts[c] >= 4
                        assert H.between(c, t ^ (1 << z)) >= 1
                        assert 3*(cuts[c]-2) >= 2*m
                        total += m
                assert total >= H.deg[z]-(t.bit_count()-1) >= 4
                assert 3*(cuts[t]-2*q) >= 2*total >= 8
                critical += 1
            checks += 1
            minimum = eta if minimum is None else min(minimum, eta)
            if not t:
                break
            t = (t-1) & remaining
    assert minimum == 0
    assert checks == (3**H.n if all_pairs else 2**H.n)
    if reason.startswith("protected"):
        assert critical == (H.n-1)+(H.n-1)*(H.n-2)//2
    label = "all S,T" if all_pairs else "S=empty"
    print(f"Block n={H.n}, m={len(H.edges)}, {reason}, z={z}, "
          f"{label}: {checks} eta checks, {critical} critical small T, min={minimum}")
    return reason


def examples():
    # The 9-vertex leaf block in the no-perfect-matching example.
    leaf_edges = complete(range(9))-{(0, 1), (0, 2), (3, 4), (5, 6), (7, 8)}
    leaf = Graph(9, leaf_edges)
    assert leaf.deg == [6]+[7]*8
    assert verify_block(leaf, attachment=0) == "unmodified"

    # The low-degree exceptional-root branches of the proof.
    tri = Graph(3, complete(range(3)))
    assert verify_block(tri) == "small nonattachment"
    attach_edges = complete(range(1, 9))-{(1, 2), (3, 4)}
    attach_edges |= {(0, 1), (0, 2)}
    attach = Graph(9, attach_edges)
    assert attach.deg[0] == 2 and min(attach.deg[1:]) >= 6
    assert verify_block(attach, attachment=0) == "small attachment"

    assert verify_block(Graph(8, complete(range(8)))) == "unmodified"
    g10 = complete(range(10))-cycle_edges(list(range(10)))
    assert verify_block(Graph(10, g10)) == "protected no cut"

    # A two-edge-cut example with a protected root and required parity correction.
    # The ten-vertex side is K10 minus the cycle 8,9,...,17,8.
    g18 = complete(range(8)) | (complete(range(8, 18))-cycle_edges(list(range(8, 18))))
    g18 -= {(0, 1), (8, 10)}
    g18 |= {(0, 8), (1, 10)}
    H = Graph(18, g18)
    assert H.deg == [7]*18
    assert H.cut((1 << 8)-1) == 2
    assert verify_block(H, all_pairs=False) == "protected cut"

    # Verify the no-perfect-matching example without a matching search.
    edges = set()
    for j in range(7):
        shift = 1+9*j
        edges |= {(u+shift, v+shift) for u, v in leaf_edges}
        edges.add((0, shift))
    G = Graph(64, edges)
    assert G.deg == [7]*64 and len(G.components(G.full)) == 1
    comps = G.components(G.full ^ 1)
    assert len(comps) == 7
    assert all(c.bit_count() == 9 and G.cut(c) == 1 for c in comps)
    # Each of these odd components needs a different incident matching edge
    # to vertex 0, which can be incident with at most one matching edge.
    assert len(comps) > 1
    print("No-perfect-matching example: 64 vertices, seven odd components after deleting one vertex")


def main():
    list_checks()
    family_checks()
    examples()
    print("All finite regressions passed (not a proof of the universal theorem).")


if __name__ == "__main__":
    main()
