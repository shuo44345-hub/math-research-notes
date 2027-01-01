"""Exact regression checks of the interval-cover coloring construction.

An arc is (tail, head, red: bool); its position is its unique label.
No external graph libraries are used.
"""
from collections import deque
from random import Random


def reach(n, edges):
    adj = [[] for _ in range(n)]
    for u, v, _ in edges:
        adj[u].append(v)
    out = []
    for root in range(n):
        seen = {root}
        todo = [root]
        while todo:
            for v in adj[todo.pop()]:
                if v not in seen:
                    seen.add(v)
                    todo.append(v)
        out.append(seen)
    return out


def condense(n, edges):
    rr = reach(n, edges)
    comp = [-1] * n
    nc = 0
    for u in range(n):
        if comp[u] != -1:
            continue
        for v in rr[u]:
            if u in rr[v]:
                assert comp[v] == -1
                comp[v] = nc
        nc += 1
    assert all(x >= 0 for x in comp)
    ce, labels = [], []
    for i, (u, v, red) in enumerate(edges):
        if comp[u] != comp[v]:
            ce.append((comp[u], comp[v], red))
            labels.append(i)
    return nc, ce, labels, comp


def ideals(n, edges):
    """Enumerate ideals of a DAG, including those with empty boundaries."""
    pred = [0] * n
    succ = [[] for _ in range(n)]
    indeg = [0] * n
    for u, v, _ in edges:
        pred[v] |= 1 << u
        succ[u].append(v)
        indeg[v] += 1
    todo = deque(i for i in range(n) if not indeg[i])
    order = []
    while todo:
        u = todo.popleft()
        order.append(u)
        for v in succ[u]:
            indeg[v] -= 1
            if not indeg[v]:
                todo.append(v)
    assert len(order) == n
    def rec(i, mask):
        if i == n:
            if mask not in (0, (1 << n) - 1):
                yield mask
            return
        u = order[i]
        yield from rec(i+1, mask)
        if pred[u] & mask == pred[u]:
            yield from rec(i+1, mask | (1 << u))
    yield from rec(0, 0)


def red_cut(edges, mask):
    return [i for i, (u, v, red) in enumerate(edges)
            if red and (mask >> u) & 1 and not (mask >> v) & 1]


def reverse_paths(n, edges, a, b, k):
    """Integral max-flow in a labelled parallel-arc network.

    Original arcs have capacity k and label None; a reverse copy has
    capacity one and its own original red-arc index.
    """
    adj = [[] for _ in range(n)]
    to, cap, start, orig, label = [], [], [], [], []
    def add(u, v, c, lab):
        i = len(to)
        adj[u].append(i)
        adj[v].append(i+1)
        to.extend((v, u))
        start.extend((u, v))
        cap.extend((c, 0))
        orig.extend((c, 0))
        label.extend((lab, None))
    for i, (u, v, red) in enumerate(edges):
        add(u, v, k, None)
        if red:
            add(v, u, 1, i)
    def path(available):
        pred = [-1] * n
        pred[b] = -2
        queue = deque([b])
        while queue and pred[a] == -1:
            u = queue.popleft()
            for e in adj[u]:
                if available[e] > 0 and pred[to[e]] == -1:
                    pred[to[e]] = e
                    queue.append(to[e])
        assert pred[a] >= 0, "expected b-to-a path"
        result, v = [], a
        while v != b:
            e = pred[v]
            result.append(e)
            v = start[e]
        result.reverse()
        assert len({b} | {to[e] for e in result}) == len(result)+1
        return result

    for _ in range(k):
        for e in path(cap):
            cap[e] -= 1
            cap[e ^ 1] += 1
    # Ignore all cycles; decompose only the positive original-arc flow.
    remaining = [orig[e] - cap[e] if e % 2 == 0 else 0
                 for e in range(len(to))]
    assert all(x >= 0 for x in remaining)
    chosen = []
    for _ in range(k):
        p = path(remaining)
        used = []
        for e in p:
            remaining[e] -= 1
            if label[e] is not None:
                used.append(label[e])
        chosen.append(used)
    flat = [e for p in chosen for e in p]
    assert len(flat) == len(set(flat))
    return chosen


def pack(n, edges, a, b, k):
    N, E, labels, comp = condense(n, edges)
    if N <= 1:
        return {i: 0 for i, (_, _, red) in enumerate(edges) if red}, 0, 0
    a, b = comp[a], comp[b]
    rr = reach(N, E)
    assert b in rr[a]
    I = {v for v in rr[a] if b in rr[v]}
    assert all(not red or u in I or v in I for u, v, red in E)
    col = {}
    chosen_count = 0
    if a != b:
        paths = reverse_paths(N, E, a, b, k)
        for i, red_edges in enumerate(paths):
            for e in red_edges:
                assert e not in col
                col[e] = i
                chosen_count += 1
    out = [[] for _ in range(N)]
    inc = [[] for _ in range(N)]
    for i, (u, v, _) in enumerate(E):
        out[u].append(i)
        inc[v].append(i)

    stars = []
    for u in range(N):
        if u in I:
            continue
        if not inc[u]:
            stars.append([e for e in out[u] if E[e][2]])
        if not out[u]:
            stars.append([e for e in inc[u] if E[e][2]])
    edges_seen = set()
    for star in stars:
        assert len(star) >= k and not edges_seen.intersection(star)
        edges_seen.update(star)
        prescribed = [col[e] for e in star if e in col]
        assert len(set(prescribed)) == len(prescribed)
        missing = sorted(set(range(k)) - set(prescribed))
        free = [e for e in star if e not in col]
        assert len(free) >= len(missing)
        col.update(zip(free, missing))
    col = {labels[i]: col.get(i, 0) for i, e in enumerate(E) if e[2]}
    for i, (_, _, red) in enumerate(edges):
        if red:
            col.setdefault(i, 0)
    return col, chosen_count, len(stars)


def verify(n, edges, a, b, k):
    """Verify all cuts via the bijective condensation shore map."""
    N, E, labels, _ = condense(n, edges)
    col, selected, stars = pack(n, edges, a, b, k)
    assert set(col) == {i for i, e in enumerate(edges) if e[2]}
    count = 0
    for m in ideals(N, E):
        cross = [labels[i] for i in red_cut(E, m)]
        assert len(cross) >= k
        assert {col[e] for e in cross} == set(range(k))
        count += 1
    return count, selected, stars


def explicit(k, q, r):
    assert k >= 3 and q >= 2*k+2 and r >= 3
    # hubs 0..q-1; sources x, z; sinks y, w; extra vertex v
    x = list(range(q, q+r))
    z = q+r
    y = list(range(z+1, z+r+1))
    w, v = z+r+1, z+r+2
    C = [(i, j, True) for i in range(q) for j in range(i+1, q)]
    for u in x:
        C += [(u, j, True) for j in range(q-k-1, q)]
    C += [(z, j, True) for j in range(q-k, q)]
    for u in y:
        C += [(j, u, True) for j in range(k+1)]
    C += [(j, w, True) for j in range(k)]
    C += [(x[i], y[j], False) for i in range(3)
          for j in (i, (i+1) % 3)]
    C += [(0, v, True), (1, v, False), (v, q-1, False)]
    n = v+1
    rr = reach(n, C)
    assert w not in rr[z]
    outside = x[:3] + y[:3]
    relations = {(u,t) for u in outside for t in outside
                 if u != t and t in rr[u]}
    assert relations == {(x[i], y[j]) for i in range(3)
                         for j in (i, (i+1) % 3)}
    assert sum(red and (u == v or t == v) for u,t,red in C) == 1
    d = [0] * n
    for u,t,red in C:
        if red:
            d[u] += 1
            d[t] -= 1
    assert sum(a%k for a in d) >= r*k
    assert sum((-a)%k for a in d) >= r*k
    cut_min, minimum = len(C)+1, set()
    for m in ideals(n, C):
        weight = len(red_cut(C,m))
        if weight < cut_min:
            cut_min, minimum = weight, {m}
        elif weight == cut_min:
            minimum.add(m)
    assert cut_min == k and minimum == {1<<z, ((1<<n)-1) ^ (1<<w)}
    # Independently check pseudo-cut condition by degree-zero cuts after
    # deleting each vertex. Contract red-connected components in D-u.
    for u in range(n):
        remain = [i for i in range(n) if i != u]
        comps = {i:i for i in remain}
        def find(x):
            while comps[x] != x:
                x = comps[x]
            return x
        for s,t,red in C:
            if red and s != u and t != u:
                comps[find(s)] = find(t)
        ids = {c:i for i,c in enumerate(sorted({find(t) for t in remain}))}
        E = [(ids[find(s)],ids[find(t)],False) for s,t,_ in C
             if s != u and t != u and find(s) != find(t)]
        assert all(len(l)==len(ids) for l in reach(len(ids),E))
    return n, C, 0, q-1


def lift_tree(n, E, a, b):
    """Keep a red spanning tree and split non-tree red edges into leaves."""
    par=list(range(n))
    def find(u):
        while par[u]!=u:
            u=par[u]
        return u
    rr=reach(n,E)
    I={v for v in rr[a] if b in rr[v]}
    N=n
    H=[]
    old=[]
    for u,v,red in E:
        if not red:
            H.append((u,v,False))
        elif find(u)!=find(v):
            par[find(u)]=find(v)
            H.append((u,v,True))
        else:
            if u in I:
                H.append((u,N,True))
                replaced=v
            else:
                assert v in I
                H.append((N,v,True))
                replaced=u
            H.extend(((N,replaced,False),(replaced,N,False)))
            old.append(replaced)
            N+=1
    assert len({find(u) for u in range(n)})==1
    assert sum(red for _,_,red in H)==N-1
    # A connected spanning graph with N-1 edges is a tree.
    und=[]
    for u,v,red in H:
        if red:
            und.extend(((u,v,False),(v,u,False)))
    assert len(reach(N,und)[0])==N
    nc,ce,_,comp=condense(N,H)
    assert nc==n
    assert all(comp[n+i]==comp[u] for i,u in enumerate(old))
    inv={comp[i]:i for i in range(n)}
    assert sorted((inv[u],inv[v],red) for u,v,red in ce)==sorted(E)
    return N,H,a,b


def main():
    rng=Random(20270101)
    cases, cuts, precolored, stars=0,0,0,0
    def run(n,E,a,b,k):
        nonlocal cases,cuts,precolored,stars
        c,p,s=verify(n,E,a,b,k)
        cases+=1; cuts+=c; precolored+=p; stars+=s
    # Trivial, SCC, a=b, labelled parallel arcs, and disconnected
    # red support (where it still meets the single interval).
    run(1,[(0,0,True)],0,0,6)
    run(2,[(0,1,True),(1,0,False)],0,1,4)
    run(3,[(0,1,True)]*3+[(1,2,True)]*3,1,1,3)
    # Disconnected red support with nonzero dicuts, connected by black ties:
    run(4,[(0,1,True),(2,3,True),(1,2,False),(0,2,False),(2,0,False)],
        0,3,1)
    for n in range(3,10):
        for trial in range(60):
            a=rng.randrange(n); b=rng.randrange(a,n)
            E=[]
            for u in range(a,b):
                E.append((u,u+1,True))
            for u in range(a):
                E.append((u,rng.randrange(a,b+1),True))
            for u in range(b+1,n):
                E.append((rng.randrange(a,b+1),u,True))
            for u in range(n):
                for v in range(u+1,n):
                    if rng.randrange(4)==0:
                        red=(a<=u<=b or a<=v<=b) and bool(rng.randrange(2))
                        E.extend([(u,v,red)]*(1+rng.randrange(3)))
            weights=[len(red_cut(E,m)) for m in ideals(n,E)]
            assert min(weights)>=1
            for k in range(1,min(weights)+1):
                run(n,E,a,b,k)
    print(f"General regression: {cases} packings, {cuts} ideal checks,"
          f" {precolored} path-precolored arcs, {stars} outside stars")
    cases=cuts=precolored=stars=0
    for k in range(3,7):
        for r in (3,4):
            n,E,a,b=explicit(k,2*k+2,r)
            run(n,E,a,b,k)
            N,H,aa,bb=lift_tree(n,E,a,b)
            run(N,H,aa,bb,k)
    print(f"Explicit family and tree lifts: {cases} packings, {cuts} ideal checks,"
          f" {precolored} path-precolored arcs, {stars} outside stars")
    print("PASS: exact regression checks; all-parameter theorem is by proof.")


if __name__=="__main__":
    main()
