"""Deterministic regression only; the theorems have mathematical proofs."""
from collections import Counter
from itertools import combinations, product
from random import Random

rng = Random(7139)

def adjacency(n, edges):
    adj = [set() for _ in range(n)]
    for u,v in edges:
        adj[u].add(v)
        adj[v].add(u)
    return adj

def inspect(adj, C):
    """Check the actual induced color graphs, not only the chosen edges."""
    cycles = 0
    maxdeg = 0
    for c in set().union(*C):
        nodes = {i for i,A in enumerate(C) if c in A}
        remaining = nodes.copy()
        while remaining:
            start = min(remaining)
            stack = [start]
            remaining.remove(start)
            count = 0
            degsum = 0
            while stack:
                v = stack.pop()
                neighbors = adj[v] & nodes
                maxdeg = max(maxdeg,len(neighbors))
                count += 1
                degsum += len(neighbors)
                for u in sorted(neighbors & remaining):
                    remaining.remove(u)
                    stack.append(u)
            cycles += degsum//2-count+1
    return maxdeg,cycles

def stack_test(r,n,mode):
    # Actual triangular face insertion, with dynamically adversarial lists.
    adj = adjacency(3,[(0,1),(0,2),(1,2)])
    C = [set(range(i*r,(i+1)*r)) for i in range(3)]
    L = [set(range(3*r)) for _ in range(3)]
    faces = {(0,1,2):{c:0 for c in C[0]}}
    shared_total = 0
    all_demand_checked = 0
    def check():
        total = Counter()
        for corners, tokens in faces.items():
            counts = Counter(c for x in corners for c in C[x])
            s = sum(v==2 for v in counts.values())
            assert max(counts.values())<=2 and s<=r
            assert len(tokens)==r-s
            for c,x in tokens.items():
                assert x in corners and c in C[x] and counts[c]==1
                total[x,c]+=1
        for v, A in enumerate(C):
            assert len(A)==r and A<=L[v]
            for c in A:
                assert sum(c in C[u] for u in adj[v])+total[v,c]<=2
        assert inspect(adj,C)[1]==0

    for z in range(3,n):
        if mode==0:
            corners=sorted(faces)[rng.randrange(len(faces))]
        elif mode==1:
            corners=next(f for f in sorted(faces) if 0 in f and 1 in f)
        else:
            corners=sorted(faces)[-1]
        tokens=faces.pop(corners)
        K=len(tokens)
        boundary=set.union(*(C[x] for x in corners))
        forbidden=boundary-set(tokens)
        assert len(forbidden)==2*r
        t=rng.randrange(K+1)
        chosen=set(rng.sample(sorted(tokens),t))
        fresh=set(rng.sample(sorted(set(range(15*r))-boundary),r-t))
        Z=chosen|fresh
        # Force the specified valid selection by putting exactly r nonforbidden
        # colors in the list. Also test highly overlapping boundary lists.
        palette=forbidden|Z
        assert len(palette)==3*r
        assert palette-forbidden==Z
        L.append(palette)
        C.append(Z)
        adj.append(set(corners))
        for x in corners:
            adj[x].add(z)
        children=[tuple(sorted((z,)+tuple(x for x in corners if x!=i)))
                  for i in corners]
        tok=[{} for _ in corners]
        demands=[]
        for j,i in enumerate(corners):
            for c in sorted(chosen):
                if tokens[c]==i: tok[j][c]=z
            other=[x for x in corners if x!=i]
            s_i=len(C[other[0]]&C[other[1]])
            demands.append(r-s_i-t)
            assert K-t<=demands[-1]<=r-t
        for c,x in sorted(tokens.items()):
            if c in chosen: continue
            j=rng.choice([j for j,i in enumerate(corners) if i!=x])
            assert demands[j]>0
            demands[j]-=1
            tok[j][c]=x
        omitted=[]
        for j,d in enumerate(demands):
            assert 0<=d<=r-t
            omitted += [j]*(r-t-d)
        assert len(omitted)==r-t
        rng.shuffle(omitted)
        for c,k in zip(sorted(fresh),omitted):
            for j in range(3):
                if j!=k: tok[j][c]=z
        faces.update(zip(children,tok))
        shared_total+=t
        all_demand_checked+=3
        check()
    assert inspect(adj,C)[0]<=2
    return shared_total,all_demand_checked,max(map(len,adj))

def bounded_bruteforce(adj,lists,r):
    # Exact minimization for tiny instances; no assumption on local search.
    sets=[list(map(set,combinations(sorted(L),r))) for L in lists]
    best=None
    count=0
    edges=[(u,v) for u,N in enumerate(adj) for v in N if u<v]
    for C in product(*sets):
        E=sum(len(C[u]&C[v]) for u,v in edges)
        count+=1
        if best is not None and E>best[0]: continue
        md,cyc=inspect(adj,C)
        if best is None or E<best[0]:
            best=(E,cyc,md)
        elif (cyc,md)<best[1:]:
            best=(E,cyc,md)
    assert best[1]==0 and best[2]<=2
    return count

def main():
    graphs=shared=demands=maxd=0
    for r in range(1,9):
        for mode in range(3):
            for trial in range(4):
                a,b,d=stack_test(r,45+trial*2,mode)
                graphs+=1;shared+=a;demands+=b;maxd=max(maxd,d)
    print("stacked cases",graphs,"shared new incidences",shared,
          "child demands",demands,"max degree",maxd,"PASS")
    tested=choices=0
    for n in range(2,5):
        e=list(combinations(range(n),2))
        for mask in range(1<<len(e)):
            adj=adjacency(n,[p for j,p in enumerate(e) if mask>>j&1])
            for r in [1,2]:
                lists=[]
                for N in adj:
                    q=max(r,((len(N)+1)*r+1)//2)
                    lists.append(set(rng.sample(range(q+2),q)))
                choices+=bounded_bruteforce(adj,lists,r)
                tested+=1
    print("bounded/local list cases",tested,"exact selections",choices,"PASS")
    print("All deterministic regressions passed.")

if __name__=="__main__":
    main()
