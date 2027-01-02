from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations

def bits(s):
    return sum(1 << v for v in s)

def vertices(mask):
    return [i for i in range(mask.bit_length()) if mask >> i & 1]

def pairs(n):
    return [bits(p) for p in combinations(range(n), 2)]

def shadow(n, edges):
    return {p: tuple(i for i,e in enumerate(edges) if e & p == p)
            for p in pairs(n) if any(e & p == p for e in edges)}

def deficiency(n, edges):
    return max(s.bit_count() - sum((s & e).bit_count() >= 2 for e in edges)
               for s in range(1 << n))

def matchable(P, N):
    owner = {}
    def augment(p, seen):
        for j in N[p]:
            if j in seen:
                continue
            seen.add(j)
            if j not in owner or augment(owner[j], seen):
                owner[j] = p
                return True
        return False
    return all(augment(p, set()) for p in P)

def linear_forest(P):
    adj = {}
    for p in P:
        u,v = vertices(p)
        adj.setdefault(u, []).append(v)
        adj.setdefault(v, []).append(u)
    if any(len(a)>2 for a in adj.values()):
        return False
    seen = set()
    for u in adj:
        if u in seen:
            continue
        stack = [u]
        comp = []
        while stack:
            v = stack.pop()
            if v in seen:
                continue
            seen.add(v)
            comp.append(v)
            stack.extend(adj[v])
        if sum(len(adj[v]) for v in comp)//2 >= len(comp):
            return False
    return True

def universal_sdr(n, edges):
    N = shadow(n, edges)
    ps = list(N)
    for z in range(1<<len(ps)):
        P = [p for i,p in enumerate(ps) if z>>i&1]
        if linear_forest(P) and not matchable(P, N):
            return False
    return True

def tight_strip(n, edges):
    N = shadow(n, edges)
    for s in range(3,n+1):
        for seq in permutations(range(n),s):
            pp = [bits((a,b)) for a,b in zip(seq,seq[1:])]
            if any(p not in N for p in pp):
                continue
            shared = [set(N[a]) & set(N[b]) for a,b in zip(pp,pp[1:])]
            if any(len(t)!=1 for t in shared):
                continue
            labels = [next(iter(t)) for t in shared]
            if len(set(labels))!=len(labels):
                continue
            if all(set(N[p]) == set(labels[max(0,i-1):i+1])
                   for i,p in enumerate(pp)):
                return True
    return False

def rare_condition(n, edges):
    N = shadow(n, edges)
    low = {p for p in N if len(N[p])<=2}
    while low:
        comp = {low.pop()}
        while True:
            labels = {j for p in comp for j in N[p]}
            more = {p for p in low if labels.intersection(N[p])}
            if not more:
                break
            comp |= more
            low -= more
        if sum(len(N[p])==1 for p in comp)>1:
            return False
    return True

def min_cover(n, edges):
    N = shadow(n, edges)
    options = [set() for _ in range(n)]
    def extend(last, P, L):
        for v in vertices(P):
            options[v].add((P,L))
        for v in range(n):
            if P>>v&1:
                continue
            for j in N.get(bits((last,v)),()):
                if not L>>j&1:
                    extend(v,P | 1<<v,L | 1<<j)
    for v in range(n):
        extend(v,1<<v,0)
    @lru_cache(None)
    def dp(V,L):
        if not V:
            return 0
        v = (V & -V).bit_length()-1
        return min(1+dp(V^p,L|l) for p,l in options[v]
                   if p&V==p and not l&L)
    return dp((1<<n)-1,0)

def private_bound(n, edges):
    deg = [sum(e>>v&1 for e in edges) for v in range(n)]
    L = bits(v for v in range(n) if deg[v]==1)
    U = ((1<<n)-1)^L
    E0 = [e for e in edges if not(e&L)]
    E1 = [e for e in edges if (e&L).bit_count()==1]
    E2 = [e for e in edges if (e&L).bit_count()>=2]
    q = max(I.bit_count()-sum(bool(I&e) for e in E1)
            for I in range(1<<n) if I&U==I
            and all((I&e).bit_count()<=1 for e in E0))
    return L.bit_count()-len(E2)+q,E0

def comps(V,N):
    V=set(V)
    while V:
        comp={V.pop()}
        while True:
            add={v for v in V if any(bits((v,u)) in N for u in comp)}
            if not add:
                break
            comp|=add
            V-=add
        yield comp

def hub_conditions(n, edges, T):
    if any((e&T).bit_count()>1 or (e.bit_count()==3 and not e&T)
           for e in edges):
        return None
    U = ((1<<n)-1)^T
    N = shadow(n, [e&U for e in edges])
    C = list(comps(vertices(U),N))
    cluster = all(bits(ab) in N for c in C for ab in combinations(c,2))
    orient = True
    for t in vertices(T):
        mark = {v for v in vertices(U) if bits((t,v)) in edges}
        links = [e^1<<t for e in edges if e.bit_count()==3 and e>>t&1]
        linkN = shadow(n,links)
        V = mark | {v for e in links for v in vertices(e)}
        for c in comps(V,linkN):
            b = bits(c)
            if not(c&mark) and sum(e&b==e for e in links)<len(c):
                orient=False
    return cluster, orient

def verify_cover(n, edges, paths):
    used = set()
    seen = 0
    for seq,lab in paths:
        assert len(seq)==len(lab)+1
        assert len(set(seq))==len(seq)
        b=bits(seq)
        assert not b&seen
        seen|=b
        for u,v,j in zip(seq,seq[1:],lab):
            assert j not in used and edges[j]&bits((u,v))==bits((u,v))
            used.add(j)
    assert seen==(1<<n)-1
    return len(paths)

def main():
    n=4
    possible=[s for s in range(1<<n) if s.bit_count()>=2]
    counts=Counter()
    for z in range(1<<len(possible)):
        edges=[e for i,e in enumerate(possible) if z>>i&1]
        d=deficiency(n,edges)
        p=min_cover(n,edges)
        b,E0=private_bound(n,edges)
        if max(map(int.bit_count,E0),default=0)<=2:
            assert b==d and p<=b
            counts["private rank2 core"]+=1
        if universal_sdr(n,E0):
            assert p<=b<=d
            counts["private SDR core"]+=1
        if max(map(int.bit_count,edges),default=0)<=3:
            lift=universal_sdr(n,edges)
            assert lift == (not tight_strip(n,edges))
            if rare_condition(n,edges):
                assert lift
                counts["rare pair"]+=1
            counts["rank3 strip"]+=1
            for T in range(1<<n):
                h=hub_conditions(n,edges,T)
                if h is None:
                    continue
                if T.bit_count()==1:
                    assert p<=d
                    counts["one hub"]+=1
                if h[0]:
                    assert p<=d
                    counts["cluster hubs"]+=1
                if h[1]:
                    N=shadow(n,edges)
                    a=max(s.bit_count() for s in range(1<<n)
                          if all(p&s!=p for p in N))
                    assert p<=a<=d
                    counts["oriented links"]+=1
    print("n=4 simple hypergraphs:",1<<len(possible))
    for name in sorted(counts):
        print(name,counts[name])
    # Low-pair blocks and one bridge; explicit one path per block.
    n=16
    edges=[]
    for start in (0,8):
        M={bits((i,i+1)) for i in range(start,start+8,2)}
        E=[bits(c) for c in combinations(range(start,start+8),3)
           if not any(bits(c)&p==p for p in M)]
        E += [p | 1<<next(v for v in range(start,start+8) if not(p>>v&1))
              for p in sorted(M)]
        edges+=E
    edges+=[bits((7,8))]
    assert len(edges)==len(set(edges))
    assert rare_condition(n,edges)
    N=shadow(n,edges)
    assert sum(len(N[p])==1 for p in N)==9
    seqs=[list(range(8)),list(range(8,16))]
    P=[bits((u,v)) for seq in seqs for u,v in zip(seq,seq[1:])]
    assert matchable(P,N)
    assert deficiency(n,edges)>=2
    print("16-vertex sparse-codegree example:",len(edges),"labels, 9 pairs of codegree one")
    # Two independent hubs, odd cyclic links; no private vertices.
    n=11
    U=list(range(9))
    edges=[bits((9+i,u,(u+step)%9))
           for i,step in enumerate((1,2)) for u in U]
    assert hub_conditions(n,edges,bits((9,10)))==(False,True)
    assert len(set(edges))==len(edges)==18
    N=shadow(n,edges)
    bad=[bits((u,v)) for u,v in zip((0,1,9,2),(1,9,2,3))]
    assert linear_forest(bad) and not matchable(bad,N)
    print("11-vertex oriented-link example: 18 labels, noncluster shadow, no universal SDR")
    # One hub with path links closed into a shadow cycle by a pair label.
    n=10
    edges=[bits((9,u,u+1)) for u in range(8)]+[bits((0,8))]
    assert hub_conditions(n,edges,1<<9)==(False,False)
    N=shadow(n,edges)
    bad=[bits((u,v)) for u,v in zip((0,1,9,2),(1,9,2,3))]
    assert not matchable(bad,N)
    assert verify_cover(n,edges,[([9,0]+list(range(8,0,-1)),[0,8]+list(range(7,0,-1)))])==1
    print("10-vertex single hub: noncluster and unmarked tree link, explicit 1-cover")
    # Three independent hubs with four triangle cliques.
    n=15
    edges=[bits((12+i,3*c+j,3*c+(j+1)%3))
           for c in range(4) for i,j in enumerate((0,1,2))]
    assert hub_conditions(n,edges,bits((12,13,14)))==(True,False)
    print("15-vertex clique-hub example: 12 labels, link orientation condition fails")
    # Arbitrary-rank private-leaf sector, five core and six leaves.
    n=11
    edges=[bits(c) for c in combinations(range(5),2)]
    edges += [bits(range(5)) | 1<<i for i in range(5,11)]
    b,E0=private_bound(n,edges)
    assert max(map(int.bit_count,E0))==2 and b==deficiency(n,edges)==6
    paths=[([v,5+v],[10+v]) for v in range(5)]+[([10],[])]
    assert verify_cover(n,edges,paths)==6
    print("11-vertex private source example: rank 6, d=6, explicit 6-cover")
    print("All finite checks passed.")

if __name__=="__main__":
    main()
