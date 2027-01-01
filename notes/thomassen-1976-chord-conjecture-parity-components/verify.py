#!/usr/bin/env python3
"""Finite regression checks for the parity-component obstruction."""
from itertools import combinations, permutations
from collections import Counter

def edge_id(n):
    return {e:i for i,e in enumerate(combinations(range(n),2))}

def emask(ids, a, b):
    return 1 << ids[tuple(sorted((a,b)))]

def cmask(ids, cyc):
    return sum(emask(ids,a,b) for a,b in zip(cyc,cyc[1:]+cyc[:1]))

def chordmask(ids, cyc):
    return sum(emask(ids,a,b) for a,b in combinations(cyc,2)) ^ cmask(ids,cyc)

def all_cycles(n, ids):
    for k in range(3,n+1):
        for support in combinations(range(n),k):
            for tail in permutations(support[1:]):
                if tail[0] < tail[-1]:
                    cyc=(support[0],)+tail
                    yield (cyc, cmask(ids,cyc), chordmask(ids,cyc))

def adjacency(n, ids, mask):
    graph=[[] for _ in range(n)]
    for (a,b),i in ids.items():
        if mask >> i & 1:
            graph[a].append(b)
            graph[b].append(a)
    return graph

def forest(n, ids, mask):
    graph=adjacency(n,ids,mask)
    labels=[-1]*n
    parents=[-1]*n
    components=[]
    for root in range(n):
        if labels[root]>=0:
            continue
        c=len(components)
        labels[root]=c
        members=[root]
        for v in members:
            for w in graph[v]:
                if labels[w]<0:
                    labels[w]=c
                    parents[w]=v
                    members.append(w)
        components.append(members)
    return labels,parents,components

def odd_components(n, ids, g, cyc):
    labels,parents,components=forest(n,ids,g ^ cmask(ids,cyc))
    odd={i for i,k in Counter(labels[v] for v in cyc).items() if k%2}
    assert len(odd)%2==len(cyc)%2
    return labels,parents,components,odd

def choose_case(cyc, labels, odd):
    if not odd:
        return 0, set(), (cyc[0],cyc[1])
    if len(odd)==1:
        i=next(i for i,v in enumerate(cyc) if labels[v] in odd)
        return 1, {cyc[i]}, (cyc[i],cyc[(i+1)%len(cyc)])
    if len(odd)==2:
        for v,w in zip(cyc,cyc[1:]+cyc[:1]):
            if {labels[v],labels[w]}==odd:
                return 2, {v,w}, (v,w)
    return None

def parity_subgraph(n, ids, parents, components, target):
    parity=[int(v in target) for v in range(n)]
    join=0
    for comp in components:
        assert sum(parity[v] for v in comp)%2==0
        for v in reversed(comp[1:]):
            p=parents[v]
            if parity[v]:
                join |= emask(ids,v,p)
                parity[p] ^= 1
        assert parity[comp[0]]==0
    assert {i for i,a in enumerate(adjacency(n,ids,join)) if len(a)%2}==target
    return join

def good_cycles_through_edge(graph, edge, odd):
    """Exactly one oriented listing per undirected cycle containing edge."""
    u,v=edge
    path=[u,v]
    visited={u,v}
    def visit(w):
        for x in graph[w]:
            if x==u:
                if len(path)>=3 and odd<=visited:
                    yield tuple(path)
            elif x not in visited:
                path.append(x)
                visited.add(x)
                yield from visit(x)
                visited.remove(x)
                path.pop()
    yield from visit(v)

def check_case(n, ids, g, cyc, labels, parents, components, choice):
    kind,omitted,e=choice
    cedges=cmask(ids,cyc)
    assert all(v in e for v in omitted)
    target=set(cyc)-omitted
    assert len(target)>=2 and len(target)%2==0
    join=parity_subgraph(n,ids,parents,components,target)
    assert not join & cedges and join & g==join
    assert target=={i for i,a in enumerate(adjacency(n,ids,join|cedges)) if len(a)%2}
    hits=list(good_cycles_through_edge(adjacency(n,ids,join|cedges),e,target))
    assert len(hits)>=2 and len(hits)%2==0
    assert len({cmask(ids,c) for c in hits})==len(hits)
    assert cedges in {cmask(ids,c) for c in hits}
    for c in hits:
        assert set(cyc)<=set(c)
        if cmask(ids,c)!=cedges:
            assert len(c)>len(cyc)
    return kind

def small_exhaustion():
    summary=Counter()
    for n in range(3,7):
        ids=edge_id(n)
        cycles=list(all_cycles(n,ids))
        local=Counter()
        for g in range(1<<len(ids)):
            local["graphs"]+=1
            present=[(c,m,cm) for c,m,cm in cycles if g&m==m]
            if not present:
                continue
            circ=max(len(c) for c,m,cm in present)
            for cyc,m,chords in present:
                if g&chords:
                    continue
                local["induced_cycles"]+=1
                labels,parents,components,odd=odd_components(n,ids,g,cyc)
                choice=choose_case(cyc,labels,odd)
                if len(cyc)==circ:
                    local["induced_longest"]+=1
                    assert len(odd)>=2 and choice is None
                if choice is not None:
                    local[f"case{check_case(n,ids,g,cyc,labels,parents,components,choice)}"]+=1
        summary.update(local)
        print("n=%d:"%n, " ".join(f"{k}={local[k]}" for k in
            ["graphs","induced_cycles","induced_longest","case0","case1","case2"]))
    print("small totals:", " ".join(f"{k}={summary[k]}" for k in
        ["graphs","induced_cycles","induced_longest","case0","case1","case2"]))
    return summary

def bipartite_examples():
    # Two m-vertex sides; connect i to i+s (mod m), s=0,1,2,3.
    # Each displayed 4-cycle is induced. The checks concern the parity
    # argument and do not claim to enumerate all cycles of the original graph.
    count=0
    for m in range(4,13):
        n=2*m
        ids=edge_id(n)
        g=sum(emask(ids,i,m+(i+s)%m) for i in range(m) for s in range(4))
        assert all(len(row)==4 for row in adjacency(n,ids,g))
        for i in range(m):
            cyc=(i,m+(i+1)%m,(i+1)%m,m+(i+2)%m)
            assert g&cmask(ids,cyc)==cmask(ids,cyc) and not g&chordmask(ids,cyc)
            labels,parents,components,odd=odd_components(n,ids,g,cyc)
            for comp in components:
                # Independently check side-degree balance and the mod-4 step.
                qadj=adjacency(n,ids,g^cmask(ids,cyc))
                a=sum(len(qadj[v]) for v in comp if v<m)
                b=sum(len(qadj[v]) for v in comp if v>=m)
                assert a==b and sum(v in cyc for v in comp)%2==0
            assert not odd
            assert check_case(n,ids,g,cyc,labels,parents,components,
                              choose_case(cyc,labels,odd))==0
            count+=1
    print("4-regular bipartite examples: orders 8,10,...,24;",
          f"{count} planted induced 4-cycles checked")

if __name__=="__main__":
    totals=small_exhaustion()
    assert all(totals[f"case{i}"]>0 for i in range(3))
    bipartite_examples()
    print("PASS: finite regression only; general proof uses the cited parity theorem.")
