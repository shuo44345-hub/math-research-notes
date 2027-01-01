#!/usr/bin/env python3
"""Exact finite examples of the rooted block recursion, not a proof by search."""
from dataclasses import dataclass
from itertools import combinations_with_replacement, product


def require(flag, why):
    if not flag:
        raise AssertionError(why)


calls = 0
moves = 0


@dataclass(frozen=True)
class Graph:
    n: int
    edges: tuple

    def adj(self):
        out = [[] for _ in range(self.n)]
        for a, b in self.edges:
            require(0 <= a < self.n and 0 <= b < self.n and a != b, "loop or index")
            out[a].append(b)
            out[b].append(a)
        return out

    def g(self):
        return len(self.edges) - self.n + 1

    def connected(self):
        adj = self.adj()
        seen = {0}
        todo = [0]
        while todo:
            for w in adj[todo.pop()]:
                if w not in seen:
                    seen.add(w)
                    todo.append(w)
        return len(seen) == self.n


def budget(g):
    return (g + 3) // 2


def reach(A, q, k, adj):
    """Return effective equivalent representative with >=k at q, or None.

    We run the integer Dhar procedure on A-k*q. If q remains negative,
    ignite q and fire the complement of the burning set; each such firing
    is legal off q. Restore k at q when the debt is cleared. Multiple
    edges are represented as repeated neighbors.
    """
    global calls, moves
    calls += 1
    require(all(x >= 0 for x in A), "input effective")
    B = list(A)
    B[q] -= k
    seen = set()
    while B[q] < 0:
        state = tuple(B)
        require(state not in seen, "no repeated debt configuration")
        seen.add(state)
        burned = [False] * len(A)
        exposure = [0] * len(A)
        burned[q] = True
        todo = [q]
        while todo:
            v = todo.pop()
            for w in adj[v]:
                if not burned[w]:
                    exposure[w] += 1
                    if exposure[w] > B[w]:
                        burned[w] = True
                        todo.append(w)
        if all(burned):
            return None
        for v in range(len(A)):
            if not burned[v]:
                require(exposure[v] <= B[v], "legal cut fire")
                for w in adj[v]:
                    if burned[w]:
                        B[v] -= 1
                        B[w] += 1
        moves += 1
        require(all(x >= 0 for i, x in enumerate(B) if i != q),
                "debt remains only at target")
    B[q] += k
    require(sum(B) == sum(A) and B[q] >= k and min(B) >= 0, "reach result")
    return B


def rank_one(A, adj):
    return all(reach(A, v, 1, adj) is not None for v in range(len(adj)))


def chip(n, p, k):
    A = [0] * n
    A[p] = k
    return A


def canonical(adj):
    return [len(row) - 2 for row in adj]


def two_point(adj, u, v):
    """Search the promised degree-3 representative 2u+a in finite samples."""
    n = len(adj)
    for a in range(n):
        D = chip(n, u, 2)
        D[a] += 1
        if reach(D, v, 2, adj) is not None and rank_one(D, adj):
            return D
    raise AssertionError("genus-two two-point sample failed")


def one_point_three(adj, p):
    """Search degree 3 starting with two chips at the specified vertex."""
    n = len(adj)
    for a in range(n):
        D = chip(n, p, 2)
        D[a] += 1
        if rank_one(D, adj):
            return D
    raise AssertionError("genus-three pointed sample failed")


def search_rank_one(adj, d):
    n = len(adj)
    for support in combinations_with_replacement(range(n), d):
        A = [0] * n
        for p in support:
            A[p] += 1
        if rank_one(A, adj):
            return A
    raise AssertionError("sample gonality search failed")


def local_divisor(H, q, odd_attachments):
    h, o = H.g(), len(odd_attachments)
    adj = H.adj()
    req = list(odd_attachments) + ([q] if (h + o) % 2 else [])
    B = (h + o + 3) // 2
    if h == 0:
        D = chip(H.n, q, 2 if req else 1)
    elif h == 1:
        D = chip(H.n, req[0] if o <= 1 else q, 2 if o <= 1 else 3)
    elif h == 2:
        if o == 0:
            D = canonical(adj)
        elif o <= 2:
            require(len(req) == 2, "two quotas")
            D = two_point(adj, *req)
        else:
            D = chip(H.n, q, 4)
    elif h == 3:
        D = one_point_three(adj, req[0]) if o <= 1 else canonical(adj)
    elif h == 4 and o == 0:
        D = search_rank_one(adj, 3)
    elif h >= 4 and o >= h - 1:
        D = canonical(adj)
        # In the sampled cyclic blocks, K is effective; choose an effective
        # F<=K of degree h-3 to represent K-F without a reduction.
        require(min(D) >= 0, "sample block canonical effective")
        remaining = h - 3
        for v in range(H.n):
            take = min(D[v], remaining)
            D[v] -= take
            remaining -= take
        require(remaining == 0, "canonical residual degree")
    else:
        raise AssertionError("inadmissible rooting")
    require(all(x >= 0 for x in D) and sum(D) <= B, "local budget")
    require(rank_one(D, adj), "local positive rank")
    for p in req:
        require(reach(D, p, 2, adj) is not None, "individual double quota")
    return D


@dataclass
class Piece:
    block: Graph
    q: int
    children: tuple = ()


checked_subtrees = 0
checked_targets = 0
checked_odd = 0


def assemble(piece):
    """Construct the divisor of (10) bottom-up on the actual union graph."""
    global checked_subtrees, checked_targets, checked_odd
    H, q = piece.block, piece.q
    require(H.connected() and 0 <= q < H.n, "rooted block")
    sub = [(p, child.q, *assemble(child)) for p, child in piece.children]
    odd_p = [p for p, _, G, _ in sub if G.g() % 2]
    A = local_divisor(H, q, odd_p)
    edges = list(H.edges)
    n = H.n
    for p, cq, G, D0 in sub:
        require(0 <= p < H.n, "attachment")
        c = 2 if G.g() % 2 else 1
        D = reach(D0, cq, c, G.adj())
        require(D is not None and D[cq] >= c, "child reserve quota")
        mapping = {}
        for v in range(G.n):
            if v == cq:
                mapping[v] = p
            else:
                mapping[v] = n
                n += 1
                A.append(0)
        edges.extend((mapping[u], mapping[v]) for u, v in G.edges)
        for v in range(G.n):
            A[mapping[v]] += D[v] - (c if v == cq else 0)
    union = Graph(n, tuple(edges))
    require(union.connected() and union.g() == H.g() + sum(G.g() for _, _, G, _ in sub),
            "genus additivity")
    require(len(A) == n and min(A) >= 0 and sum(A) <= budget(union.g()),
            "whole-divisor budget")
    adj = union.adj()
    require(rank_one(A, adj), "global independent rank-one check")
    checked_targets += n
    if union.g() % 2:
        A = reach(A, q, 2, adj)
        require(A is not None and A[q] >= 2, "odd root double")
        checked_odd += 1
    checked_subtrees += 1
    return union, A


def subdivide(H, lengths):
    require(len(lengths) == len(H.edges), "length count")
    n, edges = H.n, []
    for (a, b), ell in zip(H.edges, lengths):
        require(ell >= 1, "positive lengths")
        for _ in range(ell - 1):
            edges.append((a, n))
            a = n
            n += 1
        edges.append((a, b))
    return Graph(n, tuple(edges))


def complete(n):
    return Graph(n, tuple((i, j) for i in range(n) for j in range(i + 1, n)))


def block(h, variant=0):
    if h == 0:
        return Graph(2, ((0, 1),))
    if h == 1:
        return Graph(3 + variant % 3, tuple((i, (i + 1) % (3 + variant % 3))
                                           for i in range(3 + variant % 3)))
    if h == 2:
        return subdivide(Graph(2, ((0, 1),) * 3),
                         (1, 1 + variant % 3, 2 + (variant + 1) % 3))
    if h == 3:
        K4 = complete(4)
        return subdivide(K4, tuple(1 + (i + variant) % 3 for i in range(len(K4.edges))))
    if h == 4:
        return subdivide(Graph(6, tuple((i, j) for i in range(3) for j in range(3, 6))),
                         (1,) * 8 + (2,))
    if h == 5:
        return Graph(8, tuple((v, v ^ (1 << i)) for v in range(8) for i in range(3)
                              if v < (v ^ (1 << i))))
    if h == 6:
        return complete(5)
    if h == 10:
        return complete(6)
    raise ValueError("unlisted sample block")


def piece(h, variant=0, children=()):
    H = block(h, variant)
    return Piece(H, variant % H.n, tuple(children))


def main():
    pairs = 0
    for lengths in ((1, 1, 1), (1, 2, 3), (2, 2, 3), (2, 4, 5)):
        H = subdivide(Graph(2, ((0, 1),) * 3), lengths)
        adj = H.adj()
        for u, v in product(range(H.n), repeat=2):
            two_point(adj, u, v)
            pairs += 1
    print(f"Genus-two double quotas: {pairs} ordered point pairs in four exact theta models PASS.")

    models = []
    # Every row of the low-genus local table, including o=0 and repeated
    # attachments. Include even-genus branches and bridges in each model.
    for h in range(4):
        for o in range(5):
            H = block(h, o)
            child = [(i % H.n, piece(1, i)) for i in range(o)]
            child.extend([(0, piece(2, o)), (0, piece(0))])
            models.append(Piece(H, (o + 1) % H.n, tuple(child)))
    # Leaves and one vertex explicitly (the latter is the genus-zero case).
    models.append(Piece(Graph(1, ()), 0))
    models.extend(piece(h, h) for h in range(4))
    # Mixed deep block trees with both distinct and shared attachments.
    for j in range(4):
        a = piece(3, j)
        for h in (1, 2, 0, 3, 2, 1, 3):
            H = block(h, j + h)
            a = Piece(H, (j + 1) % H.n, ((0, a), (0, piece(1, j))))
        models.append(a)
    # Genus-four o=0 case (children have even genus).
    models.append(piece(4, 1, ((0, piece(2, 1)), (1, piece(0)))))
    # Boundary o=h-1 of the high-genus criterion, including genus 10.
    for h in (4, 5, 6, 10):
        H = block(h)
        models.append(Piece(H, 0, tuple((i % H.n, piece(1, i)) for i in range(h - 1))))
    genera = []
    for model in models:
        G, D = assemble(model)
        genera.append(G.g())
        require(sum(D) <= budget(G.g()), "final result")
    print(f"Rooted block trees: {len(models)} complete examples, total genus "
          f"{min(genera)}--{max(genera)}; {checked_subtrees} subtree divisors, "
          f"{checked_targets} rank-one targets, {checked_odd} odd-root quotas PASS.")
    print(f"Integer equivalence checks: {calls} target tests, {moves} legal set firings.")
    print("Finite exact regression checks PASS (the all-dimensional proof is independent).")


if __name__ == "__main__":
    main()
