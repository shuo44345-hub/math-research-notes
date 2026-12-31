#!/usr/bin/env python3
"""Finite exact regression checks for the corner-eccentricity note.

Only the standard library is used. The proofs are in the note; this script
checks finite samples, explicit graph constructions and integer bounds.
"""
from collections import Counter, deque
from itertools import combinations, product
from random import Random
from math import gcd

STATS = Counter()


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1],
            a[2]*b[0]-a[0]*b[2],
            a[0]*b[1]-a[1]*b[0])


def rank3(rows, n):
    """Exact rank for length n <= 3 rows."""
    a = next((r for r in rows if any(r)), None)
    if a is None:
        return 0
    if n == 1:
        return 1
    if n == 2:
        return 2 if any(a[0]*b[1] != a[1]*b[0] for b in rows) else 1
    v = next((c for b in rows if any(c := cross(a, b))), None)
    if v is None:
        return 1
    return 3 if any(dot(v, b) for b in rows) else 2


class Graph:
    def __init__(self, pts, adj):
        self.pts = dict(pts)
        self.adj = {i: set(adj[i]) for i in self.pts}
        self.d = len(next(iter(self.pts.values())))
        assert self.pts and len(set(self.pts.values())) == len(self.pts)
        assert all(len(z) == self.d for z in self.pts.values())
        assert all(i not in self.adj[i] and
                   all(i in self.adj[j] for j in self.adj[i]) for i in self.pts)

    def face(self, ids):
        ids = set(ids)
        return Graph({i:self.pts[i] for i in sorted(ids)},
                     {i:self.adj[i] & ids for i in ids})

    def extrema(self, fun, maximize=False):
        vals = {i:fun(x) for i,x in self.pts.items()}
        opt = (max if maximize else min)(vals.values())
        return self.face(i for i,z in vals.items() if z == opt), opt

    def reflect(self, i, k):
        return Graph({a:tuple(k-z if j == i else z
                              for j,z in enumerate(x))
                      for a,x in self.pts.items()}, self.adj)

    def project_fixed(self, selected):
        selected = set(selected)
        assert all(len({x[i] for x in self.pts.values()}) == 1 for i in selected)
        return Graph({a:tuple(z for j,z in enumerate(x) if j not in selected)
                      for a,x in self.pts.items()}, self.adj)

    def bfs(self, a):
        dist = {a:0}
        q = deque([a])
        while q:
            x = q.popleft()
            for y in self.adj[x]:
                if y not in dist:
                    dist[y] = dist[x] + 1
                    q.append(y)
        assert len(dist) == len(self.pts)
        return dist


def exact_hull(points):
    """Face incidences and edges via exact integral support planes, d<=3.

    Work in an injective coordinate projection of the affine span.
    A point is a vertex iff its incident facet normals span the affine
    dimension; two distinct vertices are adjacent iff the common normals
    have rank at least affine dimension minus one.
    """
    points = sorted(set(map(tuple, points)))
    d = len(points[0])
    assert 0 <= d <= 3
    dif = [sub(p,points[0]) for p in points]
    coords = next(C for r in range(d,-1,-1)
                  for C in combinations(range(d),r)
                  if (r == 0 or rank3([tuple(z[i] for i in C) for z in dif],r)==r))
    r = len(coords)
    if r == 0:
        return Graph({0:points[0]}, {0:set()})
    q = [tuple(p[i] for i in coords) for p in points]
    if r == 1:
        a,b = min(range(len(q)),key=q.__getitem__), max(range(len(q)),key=q.__getitem__)
        return Graph({a:points[a],b:points[b]}, {a:{b},b:{a}})
    facets = {}
    for ids in combinations(range(len(q)),r):
        p = q[ids[0]]
        w = [sub(q[i],p) for i in ids[1:]]
        normal = ((w[0][1],-w[0][0]) if r==2 else cross(*w))
        if not any(normal):
            continue
        off = dot(normal,p)
        z = [dot(normal,x)-off for x in q]
        if min(z) < 0 < max(z) or not any(z):
            continue
        if max(z) <= 0:
            normal = tuple(-v for v in normal)
            off = -off
        g = 0
        for v in normal:
            g = gcd(g,abs(v))
        key = tuple(v//g for v in normal)+(off//g,)
        facets[key] = {i for i,z0 in enumerate(z) if z0==0}
    incid = {i:{h for h,f in facets.items() if i in f} for i in range(len(q))}
    V = [i for i in incid if rank3([h[:-1] for h in incid[i]],r)==r]
    E = {i:set() for i in V}
    for a,b in combinations(V,2):
        if rank3([h[:-1] for h in incid[a] & incid[b]],r) >= r-1:
            E[a].add(b)
            E[b].add(a)
    G = Graph({i:points[i] for i in V},E)
    G.bfs(V[0])
    return G


def cartesian(G,H):
    pairs = list(product(G.pts,H.pts))
    ids = {x:i for i,x in enumerate(pairs)}
    return Graph({i:G.pts[a]+H.pts[b] for i,(a,b) in enumerate(pairs)},
                 {i:{ids[(c,b)] for c in G.adj[a]} |
                    {ids[(a,c)] for c in H.adj[b]}
                  for i,(a,b) in enumerate(pairs)})


def para(k,d):
    # Independent generators: (1,...,1,k), and (k-1)e_j, j<d-1.
    # Last coordinate establishes independence of the first generator.
    # Their sum is (k,...,k), so this is a lattice parallelotope in the box.
    gens = [(1,)*(d-1)+(k,)]+[
        tuple(k-1 if j==i else 0 for j in range(d)) for i in range(d-1)]
    pts = {mask:tuple(sum(g[j] for i,g in enumerate(gens) if mask>>i&1)
                      for j in range(d))
           for mask in range(1<<d)}
    return Graph(pts,{m:{m^(1<<i) for i in range(d)} for m in pts})


def obj(I):
    return lambda x:sum(x[i] for i in I)


def descent(G,a,fun,maximize=False):
    F,opt = G.extrema(fun,maximize)
    t = 0
    start = fun(G.pts[a])
    while a not in F.pts:
        z = fun(G.pts[a])
        candidates = [b for b in G.adj[a]
                      if (fun(G.pts[b])>z if maximize else fun(G.pts[b])<z)]
        assert candidates
        a = min(candidates)
        t += 1
        STATS['objective edges'] += 1
    assert t <= abs(start-opt)
    return F,a,t


def T(k):
    return 3*k-3


def bound(d,k):
    return (k-1)*d + d//T(k)


def old_upper(s,k):
    if s==0:
        return 0
    if k==3:
        return (1 if s==1 else 2*s if s<=5 else 7*s//3-1)
    return k*s-(2*s+2)//3-(k-2)


def corner(G,u,v,k):
    """Construct the walks in Theorem 1, with exact-face recursion."""
    d = G.d
    assert all(x in (0,k) for x in G.pts[u])
    for i,z in enumerate(G.pts[u]):
        if z==k:
            G=G.reflect(i,k)
    if u==v:
        return 0
    I = {i for i,z in enumerate(G.pts[v]) if z<k}
    r = len(I)
    x,t = v,0
    if not I:
        x = max(G.adj[v])
        t = 1
        I = {i for i in range(d) if G.pts[x][i]!=k}
    assert I
    while True:
        D = sum(k-G.pts[x][i] for i in I)
        assert D >= t+len(I)-(r==0)
        assert all(G.pts[x][i]==k for i in range(d) if i not in I)
        if obj(I)(G.pts[x])==0:
            break
        y = min(y for y in G.adj[x] if obj(I)(G.pts[y])<obj(I)(G.pts[x]))
        I |= {i for i in range(d) if G.pts[y][i]!=G.pts[x][i]}
        x = y
        t += 1
        STATS['corner growth edges'] += 1
    s = len(I)
    STATS['corner blocks'] += 1
    STATS['largest corner block'] = max(STATS['largest corner block'],s)
    assert t <= (k-1)*s+(r==0)
    if not r and s<T(k):
        F = G.face(a for a,z in G.pts.items() if all(z[j]==k for j in range(d) if j not in I))
        assert F.bfs(v)[x] <= (k-1)*s
        t = F.bfs(v)[x]
        STATS['small-block replacements'] += 1
    if not r and s>=T(k):
        STATS['large corner blocks'] += 1
    F = G.face(a for a,z in G.pts.items() if all(z[j]==0 for j in I))
    Q = F.project_fixed(I)
    ans = t+corner(Q,u,x,k)
    assert ans <= (k-1)*d+(d-r)//T(k)
    assert G.bfs(u)[v] <= ans
    return ans


def near(G,u,v,k):
    assert sum(z not in (0,k) for z in G.pts[u])==1
    assert next(z for z in G.pts[u] if z not in (0,k)) in (1,k-1)
    d0 = G.d
    paid = 0
    while True:
        i0 = next(i for i,z in enumerate(G.pts[u]) if z not in (0,k))
        for j,z in enumerate(G.pts[u]):
            if j!=i0 and z==k:
                G=G.reflect(j,k)
        j=next((j for j in range(G.d) if j!=i0 and G.pts[v][j]<k),None)
        if j is None:
            break
        F,v,t=descent(G,v,lambda x:x[j])
        assert u in F.pts and t<=k-1
        G=F.project_fixed({j})
        paid+=t
        STATS['near peeled coordinates']+=1
    d=G.d
    if G.pts[u][i0]+G.pts[v][i0]>k:
        G=G.reflect(i0,k)
    assert G.pts[u][i0]+G.pts[v][i0]<=k
    assert min(G.pts[u][i0],G.pts[v][i0])<=1
    a,b = (u,v) if G.pts[u][i0]>=G.pts[v][i0] else (v,u)
    I,t={i0},0
    gamma=None
    for stage in (1,2):
        x,y=(a,b) if stage==1 else (b,a)
        while True:
            m=min(obj(I)(z) for z in G.pts.values())
            if stage==1:
                assert m<=1
            else:
                assert m==gamma==obj(I)(G.pts[y])
            assert all({G.pts[x][j],G.pts[y][j]}=={0,k}
                       for j in range(d) if j not in I)
            if obj(I)(G.pts[x])==m:
                break
            z=min(z for z in G.adj[x] if obj(I)(G.pts[z])<obj(I)(G.pts[x]))
            fresh={j for j in range(d) if j not in I and G.pts[x][j]!=G.pts[z][j]}
            for j in sorted(fresh):
                if G.pts[x][j]==0:
                    G=G.reflect(j,k)
                assert G.pts[x][j]==k and G.pts[y][j]==0 and G.pts[z][j]<k
            I|=fresh
            x=z
            t+=1
            assert sum(k-G.pts[x][j]-G.pts[y][j] for j in I)>=t+len(I)-1
            STATS['near growth edges']+=1
        if stage==1:
            a=x
            gamma=m
        else:
            b=x
    s=len(I)
    assert t<=(k-1)*s+1-2*gamma
    STATS['near gamma '+str(gamma)]+=1
    F=G.face(i for i,z in G.pts.items() if obj(I)(z)==gamma)
    if gamma==1:
        j=next(j for j in I if F.pts[a][j]==1)
        F,b,cost=descent(F,b,lambda x:x[j],True)
        assert a in F.pts and cost<=1
        t+=cost
        STATS['near one-hot steps']+=cost
    Q=F.project_fixed(I)
    assert all(z in (0,k) for z in Q.pts[a])
    ans=paid+t+corner(Q,a,b,k)
    assert ans<=bound(d0,k)+1
    return ans


def lex_lemma(G,a,b,I,k):
    d,s=G.d,len(I)
    F,x,t=descent(G,a,obj(I))
    H,y,u=descent(G,b,obj(I))
    assert F.pts==H.pts
    gamma=obj(I)(F.pts[x])
    start_sum=obj(I)(G.pts[a])+obj(I)(G.pts[b])
    assert t+u<=start_sum-2*gamma
    j=max(sorted(I),key=lambda j:F.pts[x][j]+F.pts[y][j])
    saving=(2*gamma+s-1)//s
    assert F.pts[x][j]+F.pts[y][j]>=saving
    cost=0
    maxima=[]
    for j in [j]+sorted(I-{j}):
        M,x,t0=descent(F,x,lambda z:z[j],True)
        N,y,t1=descent(F,y,lambda z:z[j],True)
        assert M.pts==N.pts
        maxima.append(M.pts[x][j])
        F=M
        cost+=t0+t1
    assert sum(maxima)==gamma
    assert cost<=2*gamma-saving
    Q=F.project_fixed(I)
    dd=Q.bfs(x)[y]
    assert dd<=old_upper(d-s,k)
    assert G.bfs(a)[b]<=t+u+cost+dd<=old_upper(d-s,k)+start_sum-saving
    STATS['lex tests']+=1
    STATS['positive gamma']+=(gamma>0)
    STATS['lex support >=4']+=(s>=4)


def run_case(G,k,rng,full=False):
    STATS['graphs']+=1
    ids=list(G.pts)
    for a in ids:
        x=G.pts[a]
        inside=[z for z in x if z not in (0,k)]
        if not inside:
            for b in (ids if full else rng.sample(ids,min(4,len(ids)))):
                assert G.bfs(a)[b]<=corner(G,a,b,k)
                STATS['corner pairs']+=1
        elif len(inside)==1 and inside[0] in (1,k-1):
            for b in (ids if full else rng.sample(ids,min(4,len(ids)))):
                assert G.bfs(a)[b]<=near(G,a,b,k)
                STATS['near pairs']+=1
        if not full and len(ids)>32:
            break
    for _ in range(18 if not full else 30):
        if G.d:
            a,b=rng.choices(ids,k=2)
            I=set(rng.sample(range(G.d),rng.randrange(1,G.d+1)))
            lex_lemma(G,a,b,I,k)


def main():
    rng=Random(72490)
    # Arithmetic including the previously available unrestricted recurrence.
    for k in range(3,36):
        for s in range(0,4*T(k)+1):
            if s<T(k):
                assert old_upper(s,k)<=(k-1)*s
            else:
                assert (k-1)*s+1<=bound(s,k)
            for r in range(s+1):
                assert bound(r,k)+bound(s-r,k)<=bound(s,k)
                STATS['integer bound checks']+=1
    for d in range(6,1000):
        assert max(old_upper(d-1,3)+2,old_upper(d-2,3)+4,
                   old_upper(d-3,3)+7)<=old_upper(d,3)
    # Exact low-dimensional supporting-plane constructions.
    for k in (3,4,5,7):
        for d in (1,2,3):
            for z in range(25):
                pts=[tuple(rng.randrange(k+1) for _ in range(d))
                     for _ in range(5+z%8)]
                pts.append((0,)*d)
                if z%2==0:
                    pts.append((k,)*d)
                if z%3==0:
                    pts.append((1,)+(0,)*(d-1))
                run_case(exact_hull(pts),k,rng,True)
        # The triangle has a near-corner pair which actually reaches gamma=1.
        tri=exact_hull([(1,0),(k-1,k),(0,1)])
        a=next(i for i,z in tri.pts.items() if z==(1,0))
        b=next(i for i,z in tri.pts.items() if z==(k-1,k))
        near(tri,a,b,k)
        run_case(cartesian(tri,exact_hull([(0,),(k,)])),k,rng,True)
        # A small (possibly non-full-dimensional) example with a zero axis.
        run_case(exact_hull([(0,0,0),(k,0,0),(1,k,0)]),k,rng,True)
    # Parallelotope with a single selected edge affecting every coordinate.
    # The first-edge tie rule may not select that edge, so set the mask labels
    # to place the shared generator in the highest bit and directly verify
    # the broad support bound by selecting its edge in the reverse labeling.
    for k in (3,4):
        G=para(k,T(k))
        n=len(G.pts)
        # max(neighbor of top mask) flips its lowest bit, i.e. shared generator.
        corner(G,0,n-1,k)
        for _ in range(20):
            a,b=rng.choices(list(G.pts),k=2)
            I=set(rng.sample(range(G.d),rng.randrange(1,G.d+1)))
            lex_lemma(G,a,b,I,k)
        STATS['explicit high-dimensional parallelotopes']+=1
    # Explicit higher-dimensional products, with corner and near-corner pairs.
    for k in (3,4,6):
        tri=exact_hull([(1,0),(k-1,k),(0,1)])
        square=exact_hull([(0,0),(k,0),(k,k),(0,k)])
        G=cartesian(cartesian(tri,square),exact_hull([(0,),(k,)]))
        for a in G.pts:
            if sum(z not in (0,k) for z in G.pts[a])==1:
                b=rng.choice(list(G.pts))
                assert G.bfs(a)[b]<=near(G,a,b,k)
                STATS['explicit product near pairs']+=1
        for _ in range(20):
            a,b=rng.choices(list(G.pts),k=2)
            lex_lemma(G,a,b,set(rng.sample(range(G.d),4)),k)
    assert STATS['near gamma 1']>0 and STATS['near gamma 0']>0
    assert STATS['large corner blocks']>0 and STATS['lex support >=4']>0
    print("PASS: finite exact supporting-facet graphs and explicit product graphs")
    for key in sorted(STATS):
        print(key+":",STATS[key])
    print("PASS: objective paths, growing supports, true faces, lex maxima, integer bounds")


if __name__ == "__main__":
    main()
