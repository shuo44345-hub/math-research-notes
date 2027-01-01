#!/usr/bin/env python3
"""Exact constructive regressions for the cycle-owner and odd-bundle results.
The general proofs are mathematical. This script checks finite examples only.
No network, external data, or third-party Python modules.
"""
from collections import Counter, deque
from itertools import combinations, permutations, product


def edge(u, v):
    assert u != v
    return frozenset((u, v))


def edges_of_walk(w, cyclic=False):
    assert len(set(w)) == len(w)
    assert len(w) >= (3 if cyclic else 2)
    pairs = list(zip(w, w[1:]))
    if cyclic:
        pairs.append((w[-1], w[0]))
    return [edge(u, v) for u, v in pairs]


def check_owned(V, E, records):
    used = Counter(e for C, _ in records for e in edges_of_walk(C, True))
    assert used == Counter(E)
    owner = Counter(v for C, A in records for v in A)
    assert owner == Counter(V)
    assert all(len(A) >= 2 and set(A) <= set(C) for C, A in records)
    assert len(V) - 2 * len(records) >= 1
    return len(V) - 2 * len(records)


def cycle_path(C, x, y):
    j = C.index(x)
    R = C[j:] + C[:j]
    return R[:R.index(y) + 1]


def join_cycle(*paths):
    W = []
    for P in paths:
        if W:
            assert W[-1] == P[0]
            W.extend(P[1:])
        else:
            W.extend(P)
    assert W[0] == W[-1]
    W.pop()
    assert len(set(W)) == len(W) and len(W) >= 3
    return tuple(W)


def pair_switch(C, A, D, B):
    # Owner order is induced by chosen orientation of each cycle.
    X = tuple(v for v in C if v in A)
    Y = tuple(v for v in D if v in B)
    assert len(X) == len(A) >= 2 and len(Y) == len(B) >= 2
    x1, x2 = X[:2]
    y1, y2 = Y[:2]
    a = cycle_path(C, x1, x2)
    ac = tuple(reversed(cycle_path(C, x2, x1)))
    b = cycle_path(D, y1, y2)
    bc = tuple(reversed(cycle_path(D, y2, y1)))
    assert not (set(a[1:-1]) & set(A))
    assert not (set(b[1:-1]) & set(B))
    def row(P, y):
        return tuple((x, y) for x in P)
    def col(P, x):
        return tuple((x, y) for y in P)
    R = join_cycle(row(ac, y1), col(b, x2),
                   row(tuple(reversed(ac)), y2),
                   col(tuple(reversed(b)), x1))
    S = join_cycle(col(bc, x1), row(a, y2),
                   col(tuple(reversed(bc)), x2),
                   row(tuple(reversed(a)), y1))
    out = [(R, {(x1, y1), (x2, y1)}),
           (S, {(x1, y2), (x2, y2)})]
    for y in Y[2:]:
        out.append((row(C, y), {(x1, y), (x2, y)} |
                    {(x, y) for x in X[2:]}))
    for x in X[2:]:
        out.append((col(D, x), {(x, y1), (x, y2)}))
    initial = Counter(e for y in Y for e in edges_of_walk(row(C, y), True))
    initial.update(e for x in X for e in edges_of_walk(col(D, x), True))
    assert all(k == 1 for k in initial.values())
    final = Counter(e for W, _ in out for e in edges_of_walk(W, True))
    assert final == initial
    assert Counter(v for _, O in out for v in O) == Counter(product(X, Y))
    assert all(len(O) >= 2 and O <= set(W) for W, O in out)
    assert len(out) == len(X) + len(Y) - 2
    assert len(X)*len(Y) - 2*len(out) == (len(X)-2)*(len(Y)-2)
    return out


def cartesian(V, E, U, F):
    X = set(product(V, U))
    Y = {edge((a, h), (b, h)) for a, b in map(tuple, E) for h in U}
    Y |= {edge((g, a), (g, b)) for a, b in map(tuple, F) for g in V}
    assert len(Y) == len(E)*len(U) + len(F)*len(V)
    return X, Y


def owned_product(G, H):
    V, E, C = G
    U, F, D = H
    slackG = check_owned(V, E, C)
    slackH = check_owned(U, F, D)
    X, Y = cartesian(V, E, U, F)
    records = [r for P, A in C for Q, B in D
               for r in pair_switch(P, A, Q, B)]
    assert check_owned(X, Y, records) == slackG*slackH
    assert len(records) == len(U)*len(C)+len(V)*len(D)-2*len(C)*len(D)
    return X, Y, records


def make_owned(records):
    V = {v for C, _ in records for v in C}
    E = {e for C, _ in records for e in edges_of_walk(C, True)}
    check_owned(V, E, records)
    return V, E, records


def check_paths(V, E, paths):
    assert Counter(e for P in paths for e in edges_of_walk(P)) == Counter(E)
    assert Counter(v for P in paths for v in (P[0], P[-1])) == Counter(V)
    assert 2*len(paths) == len(V)


def path_graph(paths):
    V = {v for P in paths for v in P}
    E = {e for P in paths for e in edges_of_walk(P)}
    check_paths(V, E, paths)
    return V, E, paths


def bundle_edges(V, E, U, F, phi):
    # phi[u,v] is a bijection of U, represented by a tuple.
    T = len(U)
    assert U == set(range(T))
    for a, b in map(tuple, E):
        f = phi[a, b]
        g = phi[b, a]
        assert set(f) == U and set(g) == U
        assert all(g[f[x]] == x for x in U)
        assert {edge(f[x], f[y]) for x, y in map(tuple, F)} == F
    Y = {edge((a, x), (a, y)) for x, y in map(tuple, F) for a in V}
    Y |= {edge((a, x), (b, phi[a, b][x]))
          for a, b in map(tuple, E) for x in U}
    assert len(Y) == len(E)*T + len(V)*len(F)
    return set(product(V, U)), Y


def odd_bundle(G, H, phi):
    V, E, P = G
    U, F, Q = H
    check_paths(V, E, P)
    check_paths(U, F, Q)
    X, Y = bundle_edges(V, E, U, F, phi)
    out = []
    for path in P:
        a, b = path[0], path[-1]
        lifts = {}
        for x in U:
            t = x
            w = [(a, t)]
            for u, v in zip(path, path[1:]):
                t = phi[u, v][t]
                w.append((v, t))
            lifts[x] = tuple(w)
        for q in Q:
            x, y = q[0], q[-1]
            start = tuple((a, z) for z in q)
            finish = tuple(lifts[z][-1] for z in reversed(q))
            C = join_cycle(start, lifts[y], finish,
                           tuple(reversed(lifts[x])))
            A = {lifts[x][0], lifts[y][0], lifts[x][-1], lifts[y][-1]}
            assert len(A) == 4
            out.append((C, A))
    assert check_owned(X, Y, out) == len(X)//2
    assert 4*len(out) == len(X)
    return X, Y, out


def adj(V, E):
    A = {v: set() for v in V}
    for x, y in map(tuple, E):
        A[x].add(y)
        A[y].add(x)
    return A


def connected_set(A, S):
    seen = {next(iter(S))}
    q = list(seen)
    for u in q:
        for v in A[u] & S:
            if v not in seen:
                seen.add(v)
                q.append(v)
    return seen == S


def no_short_cycle(A, maxlen):
    # If a cycle of length <=maxlen exists, one of its edges has
    # an alternative path of length <=maxlen-1.
    for u in A:
        for v in A[u]:
            dist = {u: 0}
            q = deque([u])
            while q:
                x = q.popleft()
                if dist[x] == maxlen-1:
                    continue
                for y in A[x]:
                    if edge(x, y) == edge(u, v) or y in dist:
                        continue
                    dist[y] = dist[x]+1
                    q.append(y)
            assert v not in dist


def witness(m):
    # Three odd lobes, each a one-edge subdivision of a cubic K_m expansion.
    V = {-1}
    E = set()
    lobes = []
    branch = []
    for k in range(3):
        start = 1 + k*(m*(m-1)+1)
        labels = {pair: start+i for i, pair in
                  enumerate((i,j) for i in range(m) for j in range(m) if i!=j)}
        z = start+m*(m-1)
        L = set(labels.values()) | {z}
        V |= L
        lobes.append(L)
        for i in range(m):
            C = tuple(labels[i,j] for j in range(m) if i!=j)
            E.update(edges_of_walk(C, True))
            if k == 0:
                branch.append(set(C))
        for i,j in combinations(range(m),2):
            u,v = labels[i,j],labels[j,i]
            if (i,j)==(0,1):
                E.update((edge(u,z),edge(z,v),edge(z,-1)))
                if k == 0:
                    branch[0].add(z)
            else:
                E.add(edge(u,v))
        if k == 0:
            ring = tuple(labels[1,j] for j in range(m) if j!=1)
    A = adj(V,E)
    assert all(len(A[v])==3 for v in V)
    assert connected_set(A,V)
    no_short_cycle(A,5)
    for L in lobes:
        assert len(L)%2 == 1 and connected_set(A,L)
        assert sum(len(A[v]-L) for v in L)==1
    assert all(connected_set(A,S) for S in branch)
    for S,T in combinations(branch,2):
        assert any(A[x] & T for x in S)
    F = {edge(x,y) for x,y in combinations(range(4),2)}
    U = set(range(4))
    twist = edge(ring[0],ring[1])
    phi = {}
    for u,v in map(tuple,E):
        f = (1,0,2,3) if edge(u,v)==twist else (0,1,2,3)
        phi[u,v] = phi[v,u] = f  # involutions
    X,Y = bundle_edges(V,E,U,F,phi)
    B = adj(X,Y)
    assert all(len(B[v]) == 6 for v in X)
    assert connected_set(B,X)
    for u,x in X:
        horizontal=[(v,y) for v,y in B[u,x] if v!=u]
        assert len(horizontal)==3
        assert all(edge(a,b) not in Y for a,b in combinations(horizontal,2))
    for L in lobes:
        W = set(product(L,U))
        assert sum(len(B[w]-W) for w in W)==4
    assert all(edge((u,2),(v,2)) in Y for u,v in map(tuple,E))
    x=0
    for u,v in zip(ring,ring[1:]+ring[:1]):
        x=phi[u,v][x]
    assert x==1
    return len(V),len(X)


def main():
    grids=0
    for a,b in product(range(3,7), repeat=2):
        C,D=tuple(range(a)),tuple(range(b))
        for r in range(2,a+1):
            for s in range(2,b+1):
                for A,B in product(combinations(C,r),combinations(D,s)):
                    pair_switch(C,set(A),D,set(B))
                    grids+=1
    print(f"marked-grid four-switch cases: {grids}")
    figure8=make_owned([((0,1,2),{0,1,2}),((0,3,4),{3,4})])
    k5=make_owned([((0,1,2,3,4),{0,1}),((0,2,4,1,3),{2,3,4})])
    c3=make_owned([((0,1,2),{0,1,2})])
    p=owned_product(figure8,k5)
    q=owned_product(p,c3)
    print("owned product counts:",len(p[0]),len(p[2]),len(q[0]),len(q[2]))
    g=path_graph([(0,1,2,3),(2,0,3,1)])
    h=path_graph([(1,0,2),(0,3)])
    # Use every one-edge twist in K4×K4 and K4×star; additionally
    # a deterministic multiedge twist. These are examples, not a search proof.
    bundles=0
    for H in (g,h):
        V,E,_=g
        U,F,_=H
        autos=[p for p in permutations(sorted(U))
               if {edge(p[x],p[y]) for x,y in map(tuple,F)}==F]
        for u,v in sorted(tuple(sorted(e)) for e in E):
            for p in autos:
                phi={}
                for a,b in map(tuple,E):
                    phi[a,b]=phi[b,a]=tuple(sorted(U))
                phi[u,v]=p
                phi[v,u]=tuple(p.index(x) for x in sorted(U))
                odd_bundle(g,H,phi)
                bundles+=1
        phi={}
        for i,(u,v) in enumerate(sorted(tuple(sorted(e)) for e in E)):
            p=autos[(i+1)%len(autos)]
            phi[u,v]=p
            phi[v,u]=tuple(p.index(x) for x in sorted(U))
        R=odd_bundle(g,H,phi)
        bundles+=1
    print(f"odd bundle examples: {bundles}")
    T=owned_product(R,c3)
    print("odd bundle then even product:",len(T[0]),len(T[2]))
    # A disconnected odd root also has valid endpoint ownership.
    separate=path_graph([(0,1),(2,3,4),(3,5)])
    V,E,_=separate
    U=sorted(g[0])
    phi={(a,b):tuple(U) for e in E for a,b in (tuple(e),tuple(reversed(tuple(e))))}
    z=odd_bundle(separate,g,phi)
    print("disconnected odd product:",len(z[0]),len(z[2]))
    for m in (8,9,10):
        a,b=witness(m)
        print(f"twisted witness m={m}: base={a}, bundle={b}, cut=4, fixed section and nontrivial lift checked")
    print("PASS: finite exact constructive regressions only")


if __name__=="__main__":
    main()
