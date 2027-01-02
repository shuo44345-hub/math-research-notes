"""Exact finite checks for the structural strong-arboricity bounds."""
from itertools import combinations, product
from random import Random


def edge(u, v):
    assert u != v
    return tuple(sorted((u, v)))


def neighbors(E, v):
    return {b if a == v else a for a, b in E if v in (a, b)}


def component(E, v):
    W, todo = {v}, [v]
    while todo:
        x = todo.pop()
        for y in neighbors(E, x) - W:
            W.add(y)
            todo.append(y)
    return W


def check(E, C, q, star=False, ambient=None):
    if ambient is None:
        ambient=E
    assert set(C) == E and all(0 <= c < q for c in C.values())
    for c in range(q):
        F = {e for e in E if C[e] == c}
        todo = set().union(*map(set, F)) if F else set()
        while todo:
            W = component(F, min(todo))
            todo -= W
            induced = {e for e in ambient if set(e) <= W}
            same = {e for e in F if set(e) <= W}
            assert induced == same and len(same) == len(W) - 1
            if star:
                assert max(len(neighbors(same, x)) for x in W) == len(W)-1


def clique_seed(k):
    # Round-robin matchings of K_(2k), and a balanced orientation.
    m = 2*k-1
    C, O = {}, {}
    for c in range(m):
        C[edge(c,m)] = c
        for j in range(1,k):
            C[edge((c+j)%m,(c-j)%m)] = c
    for u,v in C:
        if v == m:
            O[(u,v)] = (v,u) if u < k else (u,v)
        else:
            O[(u,v)] = (u,v) if (v-u)%m < k else (v,u)
    assert len(C) == k*(2*k-1)
    for u in range(2*k):
        assert sum(x==u for x,y in O.values()) <= k
        assert len({C[e] for e in C if u in e}) == 2*k-1
    return C,O


def distinct(lists):
    def rec(i, used):
        if i == len(lists):
            return []
        for c in sorted(lists[i]-used):
            tail = rec(i+1, used|{c})
            if tail is not None:
                return [c]+tail
        return None
    out=rec(0,set())
    assert out is not None, lists
    return out


def acyclic(arcs, W):
    W=set(W)
    while W:
        src=[v for v in W if not any(y==v and x in W for x,y in arcs)]
        if not src:
            return False
        W.remove(src[0])
    return True


def extend(k, Ns, oriented=False, allow_k3=False):
    C,O=clique_seed(k)
    H=set(range(2*k))
    P={}
    if oriented:
        for u in H:
            P[u]=set(range(2*k))-{C[e] for e in O if O[e][0]==u}
            assert len(P[u])>=k
    for x,N in enumerate(Ns,2*k):
        N=set(N)
        assert len(N)<=k and all(v<x for v in N)
        if oriented:
            assert acyclic(list(O.values()),N)
            W=sorted(N)
            L=[P[v]-{C[e] for e in O if O[e][1]==v and O[e][0] in N}
               for v in W]
            cols=distinct(L)
        else:
            A,B=sorted(N&H),sorted(N-H)
            t=len(A)
            h=sum(len(neighbors(set(C),w)&H) for w in B)
            assert not t or h<=2*k-2*t+1 or (allow_k3 and k==3)
            L=[]
            for v in A:
                ok=set(range(2*k))
                for c in range(2*k):
                    F={e for e in C if C[e]==c}
                    if component(F,v)&(N-{v}):
                        ok.discard(c)
                L.append(ok)
            cols=distinct(L)
            for i,w in enumerate(B):
                ban={C[edge(w,z)] for z in B[i+1:] if edge(w,z) in C}
                options=P[w]-ban-set(cols)
                assert options
                cols.append(min(options))
            W=A+B
        for v,c in zip(W,cols):
            e=edge(v,x)
            C[e]=c
            O[e]=(x,v)
        P[x]=set(range(2*k))-set(cols)
        assert len(P[x])>=k
        check(set(C),C,2*k,oriented)
    return len(Ns)


def slot_indices(arcs, G, a):
    # The merged-slot bipartite edge-coloring constraints, for tau=1.
    # Finite check by exact backtracking (the proof uses Konig's theorem).
    arcs=sorted(arcs)
    n=len(arcs)
    A=set(arcs)
    adj=[set() for _ in arcs]
    def conflict(i,j):
        if i!=j:
            adj[i].add(j); adj[j].add(i)
    for i,(x,y) in enumerate(arcs):
        for j,(z,w) in enumerate(arcs[:i]):
            if x==z or (y==w and edge(x,z) in G):
                conflict(i,j)
    seen=set()
    for x,y in arcs:
        for z,w in arcs:
            if z==y and w!=x and (w,x) in A:
                T=tuple(sorted(((x,y),(y,w),(w,x))))
                seen.add(T)
    for T in seen:
        i,j=map(arcs.index,T[:2])
        conflict(i,j)
    cols=[-1]*n
    def rec():
        if -1 not in cols:
            return True
        i=max((i for i in range(n) if cols[i]<0),
              key=lambda i:(len({cols[j] for j in adj[i] if cols[j]>=0}),
                            len(adj[i]),-i))
        for c in range(a):
            if all(cols[j]!=c for j in adj[i]):
                cols[i]=c
                if rec():
                    return True
                cols[i]=-1
        return False
    assert rec()
    return dict(zip(arcs,cols))


def general_indices(A,G,a,tau):
    arcs=sorted(A)
    C={e:set() for e in arcs}
    def pair(e,f):
        C[e].add(f); C[f].add(e)
    for (u,v),(w,z) in combinations(arcs,2):
        if u==w or (v==z and edge(u,w) in G):
            pair((u,v),(w,z))
    T=set()
    for u,v in arcs:
        for w,z in arcs:
            if w==v and z!=u and (z,u) in A:
                T.add(tuple(sorted(((u,v),(v,z),(z,u)))))
    for e,f,g in T:
        pair(e,f)
    assert max(map(len,C.values()))<=a-1+tau
    cols={}
    for e in arcs:
        cols[e]=min(set(range(a+tau))-{cols[f] for f in C[e] if f in cols})
    return cols


def odd_cycles(I):
    cycles=set()
    nxt=dict(I)
    assert len(nxt)==len(I)
    for x in nxt:
        path=[]
        while x in nxt and x not in path:
            path.append(x); x=nxt[x]
        if x in path:
            V=path[path.index(x):]
            if len(V)%2:
                cycles.add(tuple(sorted((v,nxt[v]) for v in V)))
    return sorted(cycles)


def is_forest(E):
    seen=set()
    for v in sorted(set().union(*map(set,E))) if E else []:
        if v not in seen:
            W=component(E,v);seen|=W
            if sum(set(e)<=W for e in E)!=len(W)-1:
                return False
    return True


def forest_shades(G,E,tau):
    assert is_forest(E)
    seen=set(); C={}
    for r in sorted(set().union(*map(set,E))) if E else []:
        if r in seen:
            continue
        seen.add(r)
        todo=[(r,None,None)]
        while todo:
            u,p,c=todo.pop()
            children=sorted(neighbors(E,u)-({p} if p is not None else set()))
            used={}
            for v in children:
                ban={c}|{used[w] for w in used if edge(v,w) in G}
                q=min(set(range(tau+2))-ban)
                C[edge(u,v)]=q
                used[v]=q
                seen.add(v)
                todo.append((v,u,q))
    return C


def functional_shades(A):
    nxt=dict(A)
    assert len(nxt)==len(A)
    D={}
    for u,v in sorted(A):
        if u in D:
            continue
        path=[]
        while u in nxt and u not in path and u not in D:
            path.append(u);u=nxt[u]
        if u in path:
            i=path.index(u)
            assert (len(path)-i)%2==0
            for j in range(i,len(path)):
                D[path[j]]=(j-i)%2
            path=path[:i]
        c=D.get(u,1)
        for w in reversed(path):
            c=1-c;D[w]=c
    assert all(v not in nxt or D[u]!=D[v] for u,v in A)
    return {(u,v):D[u] for u,v in A}


def triangle_test():
    # Two odd directed cycles, one directed triangle; one even cycle.
    V=[[0,1,2,3,4],[4,5,6,7,8],[8,9,10],[11,12,13,14]]
    A={(v[i],v[(i+1)%len(v)]) for v in V for i in range(len(v))}
    G={edge(*e) for e in A}
    Aidx=slot_indices(A,G,2)
    cycles=[]
    for i in range(2):
        I=[e for e in A if Aidx[e]==i]
        cy=odd_cycles(I)
        assert all(len(c)>=5 for c in cy)
        cycles.extend(cy)
    R=next(set(T) for T in product(*cycles)
           if is_forest({edge(*e) for e in T}))
    C={}
    for i in range(2):
        I=[e for e in A if Aidx[e]==i and e not in R]
        for e,c in functional_shades(I).items():
            C[edge(*e)]=2*i+c
    for e,c in forest_shades(G,{edge(*e) for e in R},1).items():
        C[e]=4+c
    check(G,C,7,True)
    assert cycles
    # A fixed-ambient forest: the missing edge is a chord.
    E={(0,1),(0,2),(0,3),(0,4)}
    G=E|{(1,2),(3,4)}
    C=forest_shades(G,E,1)
    assert C[(0,1)]!=C[(0,2)] and C[(0,3)]!=C[(0,4)]
    check(E,C,3,True,G)
    # General triangle-multiplicity conflict bound on K4, tau=2.
    E,O=clique_seed(2)
    G=set(E);A=set(O.values())
    I=general_indices(A,G,2,2)
    C={}
    for j in range(4):
        F=[e for e in A if I[e]==j]
        assert odd_cycles(F)==[]
        for e,c in functional_shades(F).items():
            C[edge(*e)]=2*j+c
    check(G,C,8,True)
    return len(cycles),len(R)


def cap(a,tau):
    if a==1:
        return tau+2
    q=a if tau==1 else a+tau
    return min(a*(tau+2),2*q+cap((a+4)//5,tau))


def log5ceil(a):
    l,p=0,1
    while p<a:
        l+=1;p*=5
    return l


def witness(k,N):
    d=2*k-1
    # The stronger two-hub triangle-sparse example.
    x,y=2*d*N,2*d*N+1
    E=set()
    for i in range(N):
        L=range(2*d*i,2*d*i+d)
        R=range(2*d*i+d,2*d*(i+1))
        E.update(edge(u,v) for u in L for v in R)
        E.update((edge(x,L[0]),edge(y,L[1])))
    assert min(len(neighbors(E,v)) for v in range(y+1))>=d
    assert len(neighbors(E,x))==len(neighbors(E,y))==N>2*k
    W=[2*d*i+d for i in range(N)]
    z=y+1;E|={edge(0,z),edge(d,z)}
    for u,v in combinations(W,2):
        z+=1;E|={edge(u,z),edge(v,z)}
    assert max(len(neighbors(E,u)&neighbors(E,v)) for u,v in E)==1
    for r in range(1,d+1):
        for s in range(1,d+1):
            assert r*s<=k*(r+s-1)
    assert d*d>(k-1)*(2*d-1)
    return len(E)


rng=Random(391)
total=0
for k in (2,3,4,5):
    for trial in range(10):
        Ns=[]
        C,O=clique_seed(k)
        for x in range(2*k,2*k+12):
            t=min(2,rng.randrange(k+1))
            A=rng.sample(range(2*k),t)
            s=rng.randrange(min(k-t,x-2*k)+1)
            B=rng.sample(range(2*k,x),s)
            Ns.append(A+B)
        total+=extend(k,Ns)
        total+=extend(k,Ns,oriented=True)
# k=3 special mixed step with two prior core-degree-three vertices.
total+=extend(3,[[1,2,3],[1,4,5],[0,6,7]],allow_k3=True)
# All-core attachment with acyclic predecessor orientation, then mixed
# high-core-degree neighbors (outside the uniform h<=2 sufficient case).
total+=extend(4,[[0,1,2],[0,1,2],[8,9,3]],oriented=True)
cycles,removed=triangle_test()
bounds=0
for tau in range(1,7):
    for a in range(1,501):
        l=log5ceil(a)
        c=cap(a,tau)
        assert c<=a*(tau+2)
        assert 2*c<=5*a+4*(tau+1)*l+2*(tau+2)
        if tau==1:
            assert 2*c<=5*a+4*l+6
        bounds+=1
for k in range(3,8):
    witness(k,2*k+3)
print("BCGM Conjecture 2: exact illustrative checks")
print("ordered extensions verified:",total)
print("odd directed cycles / representatives:",cycles,removed)
print("fixed-ambient sibling-chord and general conflict checks: PASS")
print("integer recurrence bounds:",bounds)
print("two-hub triangle-sparse examples:",5)
print("All checks passed; the general proofs are in the note.")
