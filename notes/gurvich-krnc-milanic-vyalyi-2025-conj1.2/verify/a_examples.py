"""Regression for explicit examples. Not used in the theorem proof."""
from itertools import combinations, permutations

def graph(n, edges):
    A = [set() for _ in range(n)]
    for i, j in edges:
        assert i != j and 0 <= i < n and 0 <= j < n
        A[i].add(j); A[j].add(i)
    return A

def cycle(nodes):
    return list(zip(nodes, nodes[1:]+nodes[:1]))

def induced(A, B):
    """Find an induced B in A by subset degrees and bijections."""
    n = len(B)
    deg = [len(row) for row in B]
    for S in combinations(range(len(A)), n):
        D = {v:len(A[v].intersection(S)) for v in S}
        if sorted(D.values()) != sorted(deg):
            continue
        for f in permutations(S):
            if any(D[f[i]] != deg[i] for i in range(n)):
                continue
            if all((f[j] in A[f[i]]) == (j in B[i])
                   for i, j in combinations(range(n), 2)):
                return f
    return None

def count_avoidable(A):
    """Direct exact reformulated Conj. 1.2 check for ordered P3s."""
    V=set(range(len(A)))
    paths=avoidable=extensions=0
    witness=None
    for a,b,c in permutations(V,3):
        if b not in A[a] or c not in A[b] or c in A[a]:
            continue
        paths+=1
        P={a,b,c}
        X=A[a]-A[b]-A[c]-P
        Y=A[b]-A[a]-A[c]-P
        outside=V-P-A[a]-A[b]-A[c]
        bad=False
        for x in X:
            for y in Y:
                if x==y or y in A[x]:
                    continue
                extensions+=1
                allowed=outside | {x,y}
                reached={x}
                stack=[x]
                while stack:
                    v=stack.pop()
                    nxt=(A[v] & allowed)-reached
                    reached.update(nxt); stack.extend(nxt)
                if y not in reached:
                    bad=True
        if not bad:
            avoidable+=1
            if witness is None:
                witness=(a,b,c)
    return paths,extensions,avoidable,witness

F=graph(7,cycle([0,1,2,3,4])+[(5,2),(5,4),(5,6)])
C5K1=graph(6,cycle([0,1,2,3,4]))
P5=graph(5,[(i,i+1) for i in range(4)])
banner=graph(5,cycle([0,1,2,3])+[(0,4)])
claw=graph(4,[(0,1),(0,2),(0,3)])
C4=graph(4,cycle([0,1,2,3]))
motifs=[('C5+K1',C5K1),('P5',P5),('banner',banner),('claw',claw),('C4',C4)]
assert induced(F,F) is not None
assert max(map(len,F))==3
assert all(induced(F,H) is not None for _,H in motifs)
print('F contains all five listed motifs; maximum degree 3')

cactus=graph(10,cycle(list(range(5)))+cycle(list(range(5,9)))+[(0,5),(5,9)])
assert induced(cactus,F) is None
assert max(map(len,cactus))==4
assert all(induced(cactus,H) is not None for _,H in motifs)
got=count_avoidable(cactus)
assert got[2]>0
print('10-vertex cactus: F-free and contains all five motifs; degree 4')
print('rooted paths, extensions, avoidable paths, witness:',got)

def line_graph(edges):
    return graph(len(edges),[(i,j) for i,j in combinations(range(len(edges)),2)
                             if set(edges[i])&set(edges[j])])
# Cycle vertices 0..4, path vertices 5..12, plus 5 new leaves.
edges=cycle(list(range(5)))+[(i,i+1) for i in range(5,12)]+[(0,5)]+[(12,i) for i in range(13,18)]
L=line_graph(edges)
assert induced(L,claw) is None
assert induced(L,F) is None
assert induced(L,C5K1) is not None and induced(L,P5) is not None
assert max(map(len,L))>3
got=count_avoidable(L)
assert got[2]>0
print('line-graph example: vertices',len(L),'degree',max(map(len,L)),
      'F-free, claw-free, contains C5+K1 and P5')
print('rooted paths, extensions, avoidable paths, witness:',got)
# Classical Hoffman--Singleton pentagon/pentagram graph.
R=lambda i,j:5*i+j%5
B=lambda i,j:25+5*i+j%5
hs_edges=([(R(i,j),R(i,j+1)) for i in range(5) for j in range(5)]
          +[(B(i,j),B(i,j+2)) for i in range(5) for j in range(5)]
          +[(R(i,j),B(k,i*k+j)) for i in range(5) for j in range(5) for k in range(5)])
H=graph(50,hs_edges)
assert all(len(row)==7 for row in H)
assert all(not (H[i]&H[j]) for i,j in combinations(range(50),2) if j in H[i])
assert all(len(H[i]&H[j])<=1 for i,j in combinations(range(50),2))
S={R(0,j) for j in range(5)}
anti=set(range(50))-S-set.union(*(H[i] for i in S))
assert len(anti)>=20
path=[R(0,0),R(0,1),R(0,2),B(0,2),B(0,4)]
assert all((path[j] in H[path[i]])==(j==i+1) for i,j in combinations(range(5),2))
npaths,nexts,nav,witness=count_avoidable(H)
# Each P3 has exactly 6*5 possible forks in this girth-five graph.
assert npaths>0 and nexts==30*npaths and nav>0
print('50-vertex Hoffman--Singleton example: 7-regular, no triangle or square,',
      len(anti),'vertices anticomplete to red cycle; explicit P5')
print('rooted paths, extensions, avoidable paths, witness:',(npaths,nexts,nav,witness))
print('PASS: explicit examples only; theorem is proved analytically.')
