"""Finite reproducibility checks for the three AVD constructions.

No external packages are required. The universal subcubic and independent-
transversal theorems are used in the proof, not established by this script.
"""
from itertools import combinations, permutations, product
from collections import Counter
from random import Random

rng = Random(20270101)


def edge(u, v):
    assert u != v
    return (min(u, v), max(u, v))


def adjacency(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        assert v not in adj[u]
        adj[u].add(v)
        adj[v].add(u)
    return adj


def check(n, edges, col, isolated_ok=False):
    adj = adjacency(n, edges)
    assert set(col) == set(edges)
    sig = [set(col[edge(u,v)] for v in adj[u]) for u in range(n)]
    assert all(len(sig[u]) == len(adj[u]) for u in range(n))
    for u, v in edges:
        if isolated_ok and len(adj[u]) == len(adj[v]) == 1:
            continue
        assert sig[u] != sig[v], (u, v, sig[u], sig[v])
    return len(edges)


def exact_small(n, edges, k=5, isolated_ok=False):
    """Small witness search only; uses colour symmetry and MRV."""
    edges = set(edges)
    adj = adjacency(n, edges)
    sig = [set() for _ in range(n)]
    col = {}
    palette = set(range(k))

    def dfs(unassigned, used):
        if not unassigned:
            return True
        def available(e):
            u,v = e
            return palette - sig[u] - sig[v]
        e = min(unassigned, key=lambda e:(len(available(e)),
                                         -sum(len(adj[x]) for x in e), e))
        u,v = e
        avail = available(e)
        for t in sorted(avail):
            if t > used:
                break
            sig[u].add(t); sig[v].add(t); col[e] = t
            ok = True
            for z in e:
                if len(sig[z]) == len(adj[z]):
                    for w in adj[z]:
                        if len(sig[w]) != len(adj[w]):
                            continue
                        if isolated_ok and len(adj[z]) == len(adj[w]) == 1:
                            continue
                        if sig[z] == sig[w]:
                            ok = False
            if ok and dfs(unassigned-{e}, max(used,t+1)):
                return True
            sig[u].remove(t); sig[v].remove(t); del col[e]
        return False

    if not dfs(edges,0):
        return None
    check(n,edges,col,isolated_ok)
    return col.copy()


def grouped(n, edges):
    adj = adjacency(n, edges)
    d = [len(a) for a in adj]
    if max(d,default=0)>4 or any(d[u]==d[v]==1 for u,v in edges):
        return None
    D = {u for u in range(n) if d[u]==4}
    L = set(range(n))-D
    gp = {}
    for u,v in sorted(edges):
        if d[u]==d[v]==2 and (adj[u]-{v})<=D and (adj[v]-{u})<=D:
            assert u not in gp and v not in gp
            gp[u]=gp[v]=(u,v)
    for u in L:
        gp.setdefault(u,(u,))
    choices={u:sorted({gp[v] for v in adj[u]&L}) for u in D}
    match={}
    def aug(u,seen):
        for p in choices[u]:
            if p in seen:
                continue
            seen.add(p)
            if p not in match or aug(match[p],seen):
                match[p]=u
                return True
        return False
    ok = all(aug(u,set()) for u in sorted(D))
    # Independent Hall count on finite D.
    hall = all(len(set().union(*(set(choices[u]) for u in X))) >= len(X)
               for r in range(len(D)+1) for X in combinations(sorted(D),r))
    assert ok == hall
    local = all(len(adj[u]&D)<=1 for u in D)
    if local:
        assert hall
    if not ok:
        return (0,0,0,0,0,0,None)
    M={edge(u,min(set(p)&adj[u])) for p,u in match.items()}
    assert len(M)==len(D)
    assert len(set(x for e in M for x in e))==2*len(M)
    H=edges-M
    assert max(map(len,adjacency(n,H)),default=0)<=3
    col=exact_small(n,H,5,True)
    assert col is not None
    residual_adj=adjacency(n,H)
    iso=sum(len(residual_adj[u])==len(residual_adj[v])==1 for u,v in H)
    col.update({e:5 for e in M})
    tested=check(n,edges,col)
    return (1,len(D),int(any(len(p)==2 for p in gp.values())),iso,
            int(any(len(adj[u]&D)>=2 for u in D)),tested,col)


def cycles(vertices):
    return {edge(vertices[i],vertices[(i+1)%len(vertices)]) for i in range(len(vertices))}


def pair_coloring(n, edges, f):
    adj=adjacency(n,edges)
    assert all(3<=len(x)<=4 for x in adj)
    assert all(f[u]!=f[v] for u,v in edges)
    assert all(sum(f[v]==k for v in adj[u])<=2 for u in range(n)
               for k in range(3) if k!=f[u])
    col={}
    for j,(a,b) in enumerate(combinations(range(3),2)):
        todo={edge(u,v) for u,v in edges if {f[u],f[v]}=={a,b}}
        while todo:
            neigh=adjacency(n,todo)
            start=next((u for u in range(n) if len(neigh[u])==1),None)
            if start is None:
                start=min(todo)[0]
            u=start; bit=0
            while True:
                nexts=sorted(v for v in neigh[u] if edge(u,v) in todo)
                if not nexts:
                    break
                v=nexts[0]; e=edge(u,v)
                col[e]=2*j+bit
                todo.remove(e)
                bit^=1; u=v
    return col


def balanced_tests():
    count=mixed=lines=checked=0
    for m in range(2,15):
        for rep in range(12):
            n=3*m
            f=[u//m for u in range(n)]
            es=set()
            for a,b in combinations(range(3),2):
                p=list(range(m)); rng.shuffle(p)
                for u in range(m):
                    es.add(edge(a*m+u,b*m+p[u]))
                    es.add(edge(a*m+u,b*m+p[(u+1)%m]))
            if rep%2:
                choices=sorted(es); rng.shuffle(choices)
                used=set()
                for u,v in choices:
                    if u not in used and v not in used and rng.random()<0.45:
                        used.update((u,v)); es.remove(edge(u,v))
                mixed+=1
            checked+=check(n,es,pair_coloring(n,es,f)); count+=1
    for m in range(2,16):
        # Simple cubic prisms with three-edge-colouring for even cycle lengths.
        n=4*m
        H={}
        for side in range(2):
            for i in range(2*m):
                H[edge(side*2*m+i,side*2*m+(i+1)%(2*m))]=i%2
        for i in range(2*m):
            H[edge(i,2*m+i)]=2
        assert len(H)==3*n//2
        orig=sorted(H); f=[H[e] for e in orig]
        es={edge(i,j) for i,j in combinations(range(len(orig)),2)
            if set(orig[i])&set(orig[j])}
        checked+=check(len(orig),es,pair_coloring(len(orig),es,f)); lines+=1
    # Nonbipartite base K4.
    esH=[edge(i,j) for i,j in combinations(range(4),2)]
    f=[(i^j)-1 for i,j in esH]
    es={edge(i,j) for i,j in combinations(range(len(esH)),2)
        if set(esH[i])&set(esH[j])}
    checked+=check(len(esH),es,pair_coloring(len(esH),es,f)); lines+=1
    print("Balanced palette graphs:",count,"with matching deletions:",mixed,
          "cubic line graphs:",lines,"verified edges:",checked)


def template(length):
    z=[1+i%3 for i in range(length)]
    if z[-1]==z[0]:
        z[-1]=2
    assert all(z[i]!=z[(i+1)%length] for i in range(length))
    return z


def planted_factor(lengths):
    n=sum(lengths); f=template(n); C=cycles(list(range(n)))
    templates=[template(k) for k in lengths]
    targets=Counter(f)
    assignment=None
    for perms in product(list(permutations((1,2,3))),repeat=len(lengths)):
        slots=[[p[x-1] for x in z] for p,z in zip(perms,templates)]
        if Counter(t for z in slots for t in z)==targets:
            assignment=slots; break
    if assignment is None:
        return None
    for _ in range(1500):
        pool={a:[v for v in range(n) if f[v]==a] for a in (1,2,3)}
        for v in pool.values():
            rng.shuffle(v)
        Fcycles=[[pool[a].pop() for a in z] for z in assignment]
        assert all(not q for q in pool.values())
        F=set().union(*(cycles(z) for z in Fcycles))
        if F&C:
            continue
        assert all(f[u]!=f[v] for u,v in F|C)
        assert all(len(a)==4 for a in adjacency(n,F|C))
        return f,C,F,Fcycles
    return None


def hamilton_colour(f,C,F,fc,variation):
    n=len(f)
    assert C==cycles(list(range(n)))
    assert not C&F
    S=0
    for a in f: S^=a
    short=[z for z in fc if len(z)%2 and len(z)<17]
    assert len(short)<=1
    where={u:i for i,z in enumerate(fc) for u in z}
    Fadj=adjacency(n,F); Cadj=adjacency(n,C)
    pin=None; pidx=None; modified=f.copy()
    if short:
        z=short[0]
        u=next(w for w in z if f[w]==S) if S else z[variation%len(z)]
        pidx=where[u]
    elif S:
        ss=[w for w in range(n) if f[w]==S]
        u=ss[variation%len(ss)]
        pidx=where[u]
    if short or S:
        v=sorted(Fadj[u])[variation%2]
        pin=edge(u,v)
        if S:
            modified[v]^=S
            assert modified[v] not in (0,modified[u])
    parts=[sorted(cycles(z)) for i,z in enumerate(fc) if len(z)%2 and i!=pidx]
    def conflict(a,b):
        return any(t in Cadj[u] for u in a for t in b)
    initial=sum(map(len,parts))
    if pin is not None:
        parts=[[e for e in p if not conflict(pin,e)] for p in parts]
    removed=initial-sum(map(len,parts))
    assert removed<=8
    # Exact cross-class conflict degree count, excluding edges in the same part.
    peak=max((sum(conflict(e,h) for j,p in enumerate(parts) if i!=j for h in p)
              for i,p0 in enumerate(parts) for e in p0),default=0)
    assert peak<=8
    for r in range(1,len(parts)+1):
        for I in combinations(range(len(parts)),r):
            assert sum(len(parts[i]) for i in I)>=17*r-8>16*(r-1)
    # Actual witnesses in finite test instances; not a proof of Haxell's theorem.
    def choose(i,acc):
        if i==len(parts):
            return acc
        for e in parts[i]:
            if all(not conflict(e,h) for h in acc):
                r=choose(i+1,acc+[e])
                if r is not None:
                    return r
        return None
    marks=choose(0,[pin] if pin else [])
    assert marks is not None
    assert all(not conflict(a,b) for a,b in combinations(marks,2))
    col={}
    total=0
    for a in modified: total^=a
    assert total==0 and all(modified)
    z=0
    col[edge(n-1,0)]=z
    for i in range(n-1):
        z^=modified[i]
        col[edge(i,i+1)]=z
    pairs=[{col[edge(v,w)] for w in Cadj[v]} for v in range(n)]
    assert all(len(p)==2 and (min(p)^max(p))==modified[v] for v,p in enumerate(pairs))
    markset=set(marks)
    for u,v in marks:
        missing=set(range(4))-(pairs[u]|pairs[v])
        assert len(missing)==1 and pairs[u]!=pairs[v]
        col[edge(u,v)]=missing.pop()
    for cycle in fc:
        indexes=[i for i in range(len(cycle))
                 if edge(cycle[i],cycle[(i+1)%len(cycle)]) in markset]
        if indexes:
            assert len(indexes)==1
            start=(indexes[0]+1)%len(cycle); length=len(cycle)-1
        else:
            assert len(cycle)%2==0
            start=0; length=len(cycle)
        for i in range(length):
            j=(start+i)%len(cycle)
            col[edge(cycle[j],cycle[(j+1)%len(cycle)])]=4+i%2
    checked=check(n,F|C,col)
    return (int(S!=0),int(bool(short)),int(pin is not None and len(fc[pidx])%2==0),
            len(marks),removed,peak,checked)


def hamilton_tests():
    specs=[(6,), (8,), (9,), (10,), (11,), (12,), (17,), (18,), (20,),
           (9,18),(5,17,17),(5,17,19),(3,17,18),(7,17,17),
           (17,18),(17,17,17),(17,17,17,17),(17,19,19),
           (16,17,18),(18,18),(19,20),(21,21),(24,25),(5,19,19)]
    successes=0; totals=[0]*7; maxpeak=0
    for lengths in specs:
        for j in range(5):
            data=planted_factor(lengths)
            if data is None:
                continue
            for variation in (j, j+5):
                vals=hamilton_colour(*data,variation)
                successes+=1
                totals=[a+b for a,b in zip(totals,vals)]
                maxpeak=max(maxpeak,vals[5])
    # Explicit circulant family, not an appeal to asymptotically almost sure results.
    for n in range(17,102,6):
        f=template(n)
        C=cycles(list(range(n)))
        z=[4*i%n for i in range(n)]
        F=cycles(z)
        assert all(f[u]!=f[v] for u,v in F|C)
        vals=hamilton_colour(f,C,F,[z],0)
        successes+=1
        totals=[a+b for a,b in zip(totals,vals)]
        maxpeak=max(maxpeak,vals[5])
    assert successes>100 and totals[0] and totals[1] and totals[2] and totals[4]
    print("Hamilton/two-factor constructions:",successes,"nonzero group sums:",totals[0],
          "single short odd cycle:",totals[1],"even-cycle pins:",totals[2])
    print("Marked edges:",totals[3],"excluded candidates:",totals[4],
          "peak conflict degree:",maxpeak,"verified edges:",totals[6])


def grouped_tests():
    total=fail=0; counts=[0]*6; pool=[]
    for n in range(1,6):
        allE=list(combinations(range(n),2))
        for mask in range(1<<len(allE)):
            es={e for i,e in enumerate(allE) if mask>>i&1}
            vals=grouped(n,es)
            if vals is None:
                continue
            total+=1
            if not vals[0]: fail+=1; continue
            counts=[a+b for a,b in zip(counts,vals[:6])]
            pool.append((n,es,vals[6]))
    for _ in range(850):
        n=rng.randrange(6,12)
        allE=list(combinations(range(n),2)); rng.shuffle(allE)
        es=set(); d=[0]*n
        for u,v in allE:
            if d[u]<4 and d[v]<4 and rng.random()<0.42:
                es.add((u,v));d[u]+=1;d[v]+=1
        vals=grouped(n,es)
        if vals is None: continue
        total+=1
        if not vals[0]: fail+=1; continue
        counts=[a+b for a,b in zip(counts,vals[:6])]
        pool.append((n,es,vals[6]))
    # Explicit 2-vertex group: each endpoint has its other neighbour in D.
    es={(0,1),(0,2),(0,3),(0,4),(1,5),(1,6),(1,7),(2,5)}
    vals=grouped(8,es); assert vals[0] and vals[2]
    total+=1; counts=[a+b for a,b in zip(counts,vals[:6])]
    pool.append((8,es,vals[6]))
    # Cubic induced D, with private leaf groups.
    for m in range(2,6):
        n=2*m
        core=cycles(list(range(m))) if m>=3 else set()
        if m<3: core=set(combinations(range(4),2)); n=4
        else:
            core |= {edge(u+m,v+m) for u,v in tuple(core)}
            core |= {edge(i,i+m) for i in range(m)}
        es=core|{edge(i,i+n) for i in range(n)}
        vals=grouped(2*n,es); assert vals[0] and vals[4]
        total+=1; counts=[a+b for a,b in zip(counts,vals[:6])]
        pool.append((2*n,es,vals[6]))
    print("Grouped Hall admissible inputs:",total,"Hall failures:",fail,
          "actual extensions:",counts[0],"matched degree-four vertices:",counts[1])
    print("Two-vertex group inputs:",counts[2],"residual isolated edges:",counts[3],
          "high-degree induced degree >=2:",counts[4],"verified edges:",counts[5])
    return pool


def glue_tests(pool):
    pieces=[]
    for n,es,col in pool:
        for x,a in enumerate(adjacency(n,es)):
            if len(a)==2:
                pieces.append((n,es,col,x))
    # Two neighbours of degree four at the designated degree-two vertex.
    es=set(combinations(range(5),2))-{(0,3),(0,4)}
    col=exact_small(5,es,6)
    assert col is not None
    pieces.append((5,es,col,0))
    ntries=0; total_perm=0; peak=0
    for t in range(121):
        a,b=(pieces[-1],pieces[-1]) if t==0 else (rng.choice(pieces),rng.choice(pieces))
        n,E,c,x=a; m,F,d,y=b
        # Bijection mapping y to x, other vertices to fresh labels.
        rel={y:x}; idx=n
        for w in range(m):
            if w!=y: rel[w]=idx;idx+=1
        mapF={edge(rel[u],rel[v]):d[u,v] for u,v in F}
        es=E|set(mapF); adj=adjacency(idx,es)
        P={c[e] for e in E if x in e}
        Q={d[e] for e in F if y in e}
        valid=bad=0; one=None
        for p in permutations(range(6)):
            if P.intersection(p[q] for q in Q):
                continue
            valid+=1
            mapped={e:p[z] for e,z in mapF.items()}
            col={**c,**mapped}
            sig={v:{col[edge(v,w)] for w in adj[v]} for v in range(idx)}
            if any(sig[w]==sig[x] for w in adj[x]): bad+=1
            else: one=col
        assert valid and bad*3<=2*valid and one is not None
        check(idx,es,one)
        ntries+=1;total_perm+=valid;peak=max(peak,bad)
    print("Two-plus-two gluing instances:",ntries,
          "conditioned permutations checked:",total_perm,"max bad permutations:",peak)


def identities():
    pairs=list(combinations(range(4),2))
    q=0
    for a,b in product(pairs,repeat=2):
        if (a[0]^a[1])!=(b[0]^b[1]):
            assert len(set(a)&set(b))==1
            d=set(range(4))-(set(a)|set(b))
            assert len(d)==1 and set(a)|d!=set(b)|d
            q+=1
    for r in range(1,10001):
        assert 17*r-8>16*(r-1)
    print("Distinct-sum Klein pair identities:",q,"transversal arithmetic checks:",10000)


if __name__=="__main__":
    pool=grouped_tests()
    balanced_tests()
    hamilton_tests()
    glue_tests(pool)
    identities()
    print("All finite construction checks passed; the general statements are proved in the text.")
