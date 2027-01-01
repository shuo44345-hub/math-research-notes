#!/usr/bin/env python3
"""Exact finite regression checks for the note; no external dependencies."""
from itertools import combinations, permutations
from fractions import Fraction
from math import factorial

def canonical_edge(u,v):
    assert u!=v
    return (u,v) if u<v else (v,u)

def order_counts():
    total=0
    for l in range(4,9):
        good=0
        for p in permutations(range(l)):
            total+=1
            # An increasing traversal is possible iff the vertices in increasing
            # colour order are consecutive around the undirected cycle.
            q=tuple(sorted(range(l),key=lambda i:p[i]))
            good+=all((q[i+1]-q[i])%l in (1,l-1) for i in range(l-1))
        assert good==2*l
        assert Fraction(good,factorial(l))==Fraction(2,factorial(l-1))
    print(f"exact colour-order enumeration: lengths 4..8, {total} permutations; 2l favourable each")

def chord_checks():
    count=0
    for n in range(4,8):
        path={canonical_edge(i,i+1) for i in range(n-1)}
        possible=[(i,j) for i in range(n) for j in range(i+2,n)]
        for mask in range(1,1<<len(possible)):
            chords={e for q,e in enumerate(possible) if mask>>q&1}
            edges=path|chords
            if any(all(canonical_edge(u,v) in edges for u,v in combinations(t,2))
                   for t in combinations(range(n),3)):
                continue
            i,j=min(chords,key=lambda e:(e[1]-e[0],e))
            assert j-i>=3
            actual={e for e in edges if i<=e[0]<e[1]<=j}
            wanted={(q,q+1) for q in range(i,j)}|{(i,j)}
            assert actual==wanted
            count+=1
    print(f"minimum-gap chord: {count} triangle-free small path-with-chords graphs; induced intervals verified")

def forced_colour_patterns():
    count=0
    for k in range(5,101):
        # The four labelled paths at the final contradiction all use k
        # distinct colours, including k=5 where k-4=1.
        paths=[
            [k,k-2,k-1]+list(range(k-3,0,-1)),
            list(range(1,k-3))+[k-1,k,k-2,k-3],
            [k,k-2,k-1]+list(range(k-4,0,-1))+[k-3],
            list(range(1,k-2))+[k-1,k,k-2],
        ]
        for p in paths:
            assert len(p)==k and set(p)==set(range(1,k+1))
            count+=1
        assert len({k,1,k-2,k-3})==4
        # Verify number of vertices in each direction of the neighbour lemma.
        cyc=list(range(k))
        for i in range(k):
            for d in (1,-1):
                segment=[(i+d*j)%k for j in range(k-1)]
                assert len(set(segment))==k-1 and (i-d)%k not in segment
                shared=[(i-d*j)%k for j in range(3)]
                assert len(set(shared))==3
    print(f"final forced-vertex paths: {count} primary-colour patterns; rainbow quartet for k=5..100")

def all_simple_cycles(n,edges):
    adj=[set() for _ in range(n)]
    for u,v in edges:
        adj[u].add(v)
        adj[v].add(u)
    answer=set()
    for start in range(n):
        def dfs(path):
            end=path[-1]
            for v in adj[end]:
                if v==start and len(path)>=3:
                    t=tuple(path)
                    answer.add(min(t,(start,)+tuple(reversed(t[1:]))))
                elif v>start and v not in path:
                    dfs(path+[v])
        dfs([start])
    return answer

def skeleton(k):
    label=[]
    def vertex(c):
        label.append(c)
        return len(label)-1
    A=[vertex(i) for i in (0,1,2,3)]
    B=[A[1] if i==1 else A[2] if i==2 else vertex(i)
       for i in (0,2,1,3,*range(4,k))]
    def cycle_edges(c):
        return {canonical_edge(c[i],c[(i+1)%len(c)]) for i in range(len(c))}
    a,b=cycle_edges(A),cycle_edges(B)
    assert a&b=={canonical_edge(A[1],A[2])}
    E=a|b
    assert len(E)==4+k-1
    represented={canonical_edge(label[u],label[v]) for u,v in E}
    assert len(represented)==len(E)
    complete_pairs=set(combinations(range(k),2))
    for u,v in sorted(complete_pairs-represented):
        E.add(canonical_edge(vertex(u),vertex(v)))
    assert len(E)==len(complete_pairs)
    assert {canonical_edge(label[u],label[v]) for u,v in E}==complete_pairs
    return label,E,A,B

def check_examples():
    deletion_cases=0
    for k in range(5,15):
        label,E,A,B=skeleton(k)
        n=len(label)
        assert set(label)==set(range(k))
        cycles=all_simple_cycles(n,E)
        assert sorted(map(len,cycles))==[4,k,k+2]
        def is_hole(c):
            return sum(u in c and v in c for u,v in E)==len(c)
        assert sorted(len(c) for c in cycles if is_hole(c))==[4,k]
        assert {canonical_edge(A[i],A[(i+1)%4]) for i in range(4)}&{
            canonical_edge(B[i],B[(i+1)%k]) for i in range(k)}=={
                canonical_edge(A[1],A[2])}
        assert len(set(A)&set(B))==2
        beta=list(range(n))
        beta[A[0]]=beta[A[2]]
        assert all(beta[u]!=beta[v] for u,v in E)
        assert len({beta[u] for u in A})==3
        assert len({beta[u] for u in B})==k
        beta[A[1]]=beta[A[3]]
        assert all(beta[u]!=beta[v] for u,v in E)
        assert len({beta[u] for u in A})==2
        assert len({beta[u] for u in B})==k
        # Verify the abstract K_k-edge removal colouring after deletion of
        # each skeleton port; equality gadget interiors are covered by
        # the analytic terminal-extension argument, not constructed here.
        for chosen in range(n):
            incident=next(e for e in E if chosen in e)
            i,j=canonical_edge(*(label[u] for u in incident))
            abstract=list(range(k))
            abstract[j]=abstract[i]
            assert len(set(abstract))==k-1
            assert all(abstract[label[u]]!=abstract[label[v]]
                       for u,v in E if chosen not in (u,v))
            deletion_cases+=1
        value=Fraction(2,factorial(3))+Fraction(2,factorial(k-1))
        assert value<=Fraction(5,12)<1
    print(f"labelled skeletons k=5..14: unique edges, cycles and both colourings; {deletion_cases} port-deletion colourings verified")
    print("hole count on these skeletons: <= 5/12 < 1")

if __name__=="__main__":
    order_counts()
    chord_checks()
    forced_colour_patterns()
    check_examples()
    print("PASS: exact finite regression only; see analytic proofs and high-girth existence input")
