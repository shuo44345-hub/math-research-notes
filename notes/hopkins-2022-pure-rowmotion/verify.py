"""Exact finite illustrations of the unbounded proofs; no external packages."""
from collections import Counter
from functools import lru_cache
from itertools import product


class Order:
    def __init__(self, n, edges):
        self.n = n
        up = [set() for _ in range(n)]
        for i, j in edges:
            up[i].add(j)
        for k in range(n):
            for i in range(n):
                if k in up[i]:
                    up[i].update(up[k])
        assert all(i not in up[i] for i in range(n))
        self.up = tuple(tuple(sorted(s)) for s in up)
        self.down = tuple(tuple(i for i in range(n) if j in up[i])
                          for j in range(n))
        self.lin = tuple(sorted(range(n), key=lambda i: len(self.down[i])))
        assert all(self.lin.index(i) < self.lin.index(j)
                   for i in range(n) for j in self.up[i])
        self.cover = tuple(tuple(j for j in self.up[i]
                                 if not any(k in self.down[j]
                                            for k in self.up[i]))
                           for i in range(n))
        self.chains = tuple(self._chains())
        self.through = tuple(tuple(C for C in self.chains if i in C)
                             for i in range(n))
        self.edges = tuple((i, j) for i in range(n) for j in self.up[i])

    def _chains(self):
        def extend(C):
            if not self.cover[C[-1]]:
                yield C
            else:
                for j in self.cover[C[-1]]:
                    yield from extend(C + (j,))
        for i in range(self.n):
            if not self.down[i]:
                yield from extend((i,))

    def partitions(self, ell):
        f = [0] * self.n

        def gen(k):
            if k == self.n:
                yield tuple(f)
                return
            i = self.lin[k]
            for a in range(max((f[j] for j in self.down[i]), default=0), ell+1):
                f[i] = a
                yield from gen(k+1)
        yield from gen(0)

    def transfer(self, f, ell):
        return tuple(min((f[j] for j in self.up[i]), default=ell)-f[i]
                     for i in range(self.n))

    def inverse(self, c, ell):
        f = [0] * self.n
        for i in reversed(self.lin):
            f[i] = min((f[j] for j in self.up[i]), default=ell)-c[i]
        assert all(0 <= t <= ell for t in f)
        return tuple(f)

    def order_row(self, f, ell):
        g = list(f)
        for i in reversed(self.lin):
            g[i] = (max((g[j] for j in self.down[i]), default=0)
                    + min((g[j] for j in self.up[i]), default=ell) - g[i])
        return tuple(g)

    def chain_row(self, c, ell):
        w = list(c)
        for i in self.lin:
            w[i] = ell-max(sum(w[j] for j in C) for C in self.through[i])
            assert w[i] >= 0
        return tuple(w)

    def feasible(self, c, ell):
        return min(c, default=0) >= 0 and all(sum(c[i] for i in C) <= ell
                                             for C in self.chains)


def flip(P, A):
    A = set(A)
    for i in range(P.n):
        if i in A:
            continue
        signs = {(int(j in P.up[i]), int(i in P.up[j])) for j in A}
        assert len(signs) == 1
    return Order(P.n, [(j, i) if i in A and j in A else (i, j)
                       for i, j in P.edges])


def graph(P):
    return {tuple(sorted(e)) for e in P.edges}


class ModuleMap:
    def __init__(self, P, ranks, permutation=None):
        self.P = P
        self.ranks = tuple(tuple(R) for R in ranks)
        self.A = tuple(sorted(i for R in ranks for i in R))
        self.local = {p:i for i,p in enumerate(self.A)}
        self.Arank = tuple(tuple(self.local[p] for p in R) for R in ranks)
        R = Order(len(self.A), [(self.local[i],self.local[j])
                                for i,j in P.edges
                                if i in self.local and j in self.local])
        self.chains = R.chains
        self.through = R.through
        assert all(len(C) == len(ranks) and
                   all(len(set(C) & set(T)) == 1 for T in self.Arank)
                   for C in self.chains)
        self.permutation = permutation
        self.shape_reflect = {}
        if permutation is not None:
            assert sorted(permutation) == list(range(len(ranks)))
            assert len(self.chains) == prod(len(R) for R in ranks)

    def H(self, u):
        return max(sum(u[p] for p in C) for C in self.chains)

    def phi(self, u):
        H = self.H(u)
        for R in self.Arank:
            w = list(u)
            for p in R:
                w[p] = H-max(sum(u[q] for q in C) for C in self.through[p])
            u = tuple(w)
            assert min(u[p] for p in R) == 0
            assert min(u) >= 0 and self.H(u) == H
        return u

    def reflect(self, u):
        if u not in self.shape_reflect:
            cycle = [u]
            v = self.phi(u)
            while v != u:
                cycle.append(v)
                v = self.phi(v)
            j = cycle.index(min(cycle))
            cycle = cycle[j:] + cycle[:j]
            for i, v in enumerate(cycle):
                self.shape_reflect[v] = cycle[-i % len(cycle)]
        return self.shape_reflect[u]

    def __call__(self, c):
        a = tuple(min(c[p] for p in R) for R in self.ranks)
        u = list(c[p] for p in self.A)
        for i, R in enumerate(self.Arank):
            for p in R:
                u[p] -= a[i]
        u = tuple(u)
        if self.permutation is None:
            v = self.reflect(u)
            order = tuple(reversed(range(len(self.ranks))))
        else:
            v = u
            order = self.permutation
        d = list(c)
        for i, j in enumerate(order):
            for p in self.ranks[j]:
                d[p] = a[i]+v[self.local[p]]
        return tuple(d)


def prod(xs):
    p = 1
    for x in xs:
        p *= x
    return p


def relayer(P, ranks, perm):
    A = set(i for R in ranks for i in R)
    edges = [(i,j) for i,j in P.edges if not (i in A and j in A)]
    for k, i in enumerate(perm):
        for j in perm[k+1:]:
            edges.extend(product(ranks[i], ranks[j]))
    return Order(P.n, edges)


def check(label, P, Q, ranks, heights, perm=None):
    assert graph(P) == graph(Q)
    J = ModuleMap(P, ranks, perm)
    counts = []
    for ell in heights:
        states = {P.transfer(f, ell) for f in P.partitions(ell)}
        other = {Q.transfer(f, ell) for f in Q.partitions(ell)}
        assert states == other
        # Check every state of these finite examples, including exact
        # conjugacy and agreement with independently computed order toggles.
        permuted = set()
        for c in states:
            j = J(c)
            assert j not in permuted and j in other
            permuted.add(j)
            assert P.feasible(c, ell) and Q.feasible(j, ell)
            for R, z in ((P, c), (Q, j)):
                f = R.inverse(z, ell)
                assert R.transfer(f, ell) == z
                assert R.chain_row(z, ell) == R.transfer(R.order_row(f, ell), ell)
            assert J(P.chain_row(c, ell)) == Q.chain_row(j, ell)
        assert permuted == other
        unseen = set(states)
        used = set()
        hist = Counter()
        while unseen:
            c = next(iter(unseen))
            j = J(c)
            d, e = c, j
            s, t = [0]*P.n, [0]*P.n
            L = 0
            while True:
                assert d in unseen and e not in used
                unseen.remove(d)
                used.add(e)
                for i in range(P.n):
                    s[i] += d[i]
                    t[i] += e[i]
                L += 1
                d, e = P.chain_row(d, ell), Q.chain_row(e, ell)
                if d == c:
                    assert e == j
                    break
            assert s == t
            hist[L, sum(s)] += 1
        assert used == other
        counts.append((ell, len(states), sum(hist.values())))
    print(label + ": " + ", ".join(f"h={h}: {s} states, {o} orbits"
                                    for h,s,o in counts))
    return sum(s for h,s,o in counts), sum(o for h,s,o in counts)


def main():
    total_states = total_orbits = 0
    # Alternating path module, with a nonpure arbitrary exterior.
    for m in (3, 4):
        a = 2*m+1
        edges = [(i,j) for i in range(0,a,2) for j in (i-1,i+1) if 0<=j<a]
        P = Order(a+2, edges+[(i,a) for i in range(a)]+[(a+1,a)])
        Q = flip(P, range(a))
        assert min(map(len,P.chains)) == 2 and max(map(len,P.chains)) == 3
        assert sum(not P.down[i] for i in range(P.n)) == m+2
        assert sum(not Q.down[i] for i in range(Q.n)) == m+1
        s,o = check(f"nonpure path module m={m}",P,Q,
                    (tuple(range(0,a,2)),tuple(range(1,a,2))),
                    (2,3,4) if m == 3 else (2,3))
        total_states += s
        total_orbits += o
    # A non-complete three-rank module with an outside predecessor, successor,
    # and a vertex incomparable to the module but below the successor.
    ranks = ((0,1),(2,3,4),(5,6))
    edges = [(0,2),(0,3),(1,3),(1,4),
             (2,5),(3,5),(3,6),(4,6)]
    P = Order(10, edges+[(7,i)for i in range(7)]+[(i,8)for i in range(7)]
              +[(9,8)])
    Q = flip(P, range(7))
    s,o = check("three-rank module in nonpure exterior",P,Q,ranks,(2,3,4))
    total_states += s
    total_orbits += o
    # Same posets without exterior: pure order, differently oriented graph.
    P = Order(7, edges)
    Q = flip(P, range(7))
    s,o = check("pure three-rank whole module",P,Q,ranks,(2,3,4,5))
    total_states += s
    total_orbits += o
    # Arbitrary permutation of three unequal layers, with nonpure exterior.
    ranks = ((0,), (1,2), (3,4,5))
    edges = [(i,j) for a,R in enumerate(ranks) for S in ranks[a+1:]
             for i in R for j in S]
    P = Order(8, edges+[(i,6) for i in range(6)]+[(7,6)])
    Q = relayer(P,ranks,(1,0,2))
    s,o = check("non-reversal weak-order layer permutation",P,Q,ranks,
                (2,3,4,5),(1,0,2))
    total_states += s
    total_orbits += o
    print(f"Total: {total_states} matched state pairs; {total_orbits} matched orbits.")
    print("PASS: direct order/chain transfer, bijections, exact conjugacy and every labeled vertex orbit sum.")


if __name__ == "__main__":
    main()
