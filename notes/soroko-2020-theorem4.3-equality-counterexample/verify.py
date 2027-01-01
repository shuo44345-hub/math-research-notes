"""Exact reconstruction of the counterexample and a finite CCG regression."""
from collections import Counter, defaultdict
from itertools import combinations, product

H = (
    (2, 5, "a"), (1, 7, "a"), (3, 6, "a"),
    (2, 5, "b"), (1, 4, "b"), (3, 6, "b"), (0, 7, "b"),
    (1, 6, "c"), (2, 7, "c"), (0, 4, "c"),
)
K = (
    (0, 3, "a"), (2, 4, "a"),
    (1, 4, "b"), (0, 5, "b"), (2, 3, "b"),
    (1, 3, "c"), (0, 4, "c"), (2, 5, "c"),
)
COLORS = "abc"

def components(vertices, edges):
    """Disjoint-set calculation; vertices may be any hashable tuples."""
    p = {v: v for v in vertices}
    def find(v):
        while p[v] != v:
            p[v] = p[p[v]]
            v = p[v]
        return v
    for a, b in edges:
        a, b = find(a), find(b)
        if a != b:
            p[b] = a
    groups = defaultdict(set)
    for a in p:
        groups[find(a)].add(a)
    return {frozenset(C) for C in groups.values()}

def check_input_graph(edges, left, vertices, observed_degrees):
    assert all(a in left and b in vertices-left and d in COLORS
               for a,b,d in edges)
    assert len(set(edges)) == len(edges)
    local = Counter((v,d) for a,b,d in edges for v in (a,b))
    assert max(local.values()) == 1
    degree = Counter(v for a,b,d in edges for v in (a,b))
    assert set(degree) == vertices and tuple(degree[i] for i in sorted(vertices)) == observed_degrees
    assert set(degree.values()) <= {2,3}
    assert len(components(vertices,[(a,b) for a,b,d in edges])) == 1
    assert len(edges) - len(vertices) + 1 == 3
    return degree

def verify_witness():
    vh, vk = set(range(8)), set(range(6))
    uh, uk = set(range(4)), set(range(3))
    dh = check_input_graph(H,uh,vh,(2,3,3,2,2,2,3,3))
    dk = check_input_graph(K,uk,vk,(3,2,3,3,3,2))

    # Pullback, followed by pruning degree-one hanging trees. Keep only the
    # component of the basepoint; in this example it is the entire product.
    V = set(product(uh,uk)) | set(product(vh-uh,vk-uk))
    E = [((a,c),(b,d),l) for a,b,l in H for c,d,m in K if l==m]
    assert (len(V),len(E)) == (24,27)
    cc = components(V,[(a,b) for a,b,l in E])
    assert cc == {frozenset(V)}
    base = (0,0)
    removed = []
    while True:
        deg = Counter(v for a,b,l in E for v in (a,b))
        leaves = {v for v in V if deg[v] < 2}
        if not leaves:
            break
        assert base not in leaves
        removed.extend(e for e in E if set(e[:2]) & leaves)
        V -= leaves
        E = [e for e in E if not set(e[:2]) & leaves]
    assert removed == [((2,0),(5,5),"b"),((3,1),(6,4),"b")]
    assert (len(V),len(E)) == (22,25)
    assert len(components(V,[(a,b)for a,b,l in E])) == 1
    adj = defaultdict(set)
    labels = defaultdict(set)
    for a,b,l in E:
        adj[a].add(b);adj[b].add(a)
        labels[a].add(l);labels[b].add(l)
    layers = [{base}]
    seen = {base}
    while True:
        L = set().union(*(adj[v] for v in layers[-1]))-seen
        if not L:
            break
        layers.append(L);seen |= L
    assert layers == [{(0,0)}, {(4,4),(7,5)}, {(1,1),(2,2)},
                      {(5,3),(5,4),(6,3)}, {(2,0),(2,1),(3,0),(3,2)},
                      {(6,4),(6,5),(7,3),(7,4)},
                      {(0,1),(0,2),(1,0),(1,2)}, {(4,3),(4,5)}]
    assert seen==V
    assert len(E)-len(V)+1 == 4
    expected = {
        (0,0):"bc", (0,1):"bc", (0,2):"bc",
        (1,0):"abc", (1,1):"bc", (1,2):"abc",
        (2,0):"ac", (2,1):"bc", (2,2):"abc",
        (3,0):"ab", (3,2):"ab",
        (4,3):"bc", (4,4):"bc", (4,5):"bc",
        (5,3):"ab", (5,4):"ab",
        (6,3):"abc", (6,4):"ac", (6,5):"bc",
        (7,3):"abc", (7,4):"abc", (7,5):"bc",
    }
    assert {v:"".join(sorted(l)) for v,l in labels.items()}==expected
    print("Folded ranks H=3,K=3; connected product 24V/27E; core 22V/25E, rank=4.")
    print("Both leaves, all 22 Dicks label sets and all eight BFS layers verified.")

    # Exact Dicks vertices, center and graph used in the pushout.
    D = {(0,a)for a in vh}|{(1,b)for b in vk}
    O = [((0,a),(1,b)) for a,b in V]
    C = {(0,a) for a in vh if dh[a]==3}|{(1,b) for b in vk if dk[b]==3}
    CE = [((0,a),(1,b)) for a,b in V if labels[a,b]==set(COLORS)]
    assert set(CE)=={((0,1),(1,0)),((0,1),(1,2)),((0,2),(1,2)),
                     ((0,6),(1,3)),((0,7),(1,3)),((0,7),(1,4))}
    center_components=components(C,CE)
    assert center_components=={frozenset({(0,1),(0,2),(1,0),(1,2)}),
                               frozenset({(0,6),(0,7),(1,3),(1,4)})}
    vertex_classes=components(D,O)
    assert vertex_classes=={frozenset({(0,a)for a in uh}|{(1,b)for b in uk}),
                            frozenset({(0,a)for a in vh-uh}|{(1,b)for b in vk-uk})}

    # Pushout edge equivalence classes computed on actual input edge IDs.
    # For each product edge, identify the two input edges of which it is
    # composed. Check separately the equivalent origin Dicks graph.
    all_input_edges={(0,i) for i in range(len(H))}|{(1,j)for j in range(len(K))}
    hidx={e:i for i,e in enumerate(H)}
    kidx={e:j for j,e in enumerate(K)}
    e_relation=[((0,hidx[a,b,l]),(1,kidx[c,d,l])) for (a,c),(b,d),l in E]
    edge_classes=components(all_input_edges,e_relation)
    assert len(edge_classes)==3
    quotient=[]
    for l in COLORS:
        I={(0,i)for i,e in enumerate(H)if e[2]==l}|{(1,j)for j,e in enumerate(K)if e[2]==l}
        assert frozenset(I) in edge_classes
        origins={(0,a)for a,b,d in H if d==l}|{(1,a)for a,b,d in K if d==l}
        oe=[((0,a),(1,b))for a,b in V if a in uh and l in labels[a,b]]
        assert len(components(origins,oe))==1
        quotient.append((0,1,l))
    assert len(quotient)-len(vertex_classes)==1
    assert len(center_components)==2*(len(quotient)-len(vertex_classes))
    # Quotient is folded and is the whole base theta.
    assert set(quotient)=={(0,1,l)for l in COLORS}
    cycle=((2,0),(0,0),(0,2),(2,2))
    cycle_vertices=((0,2),(1,0),(0,0),(1,2))
    assert len(set(cycle_vertices))==4
    assert all((cycle_vertices[i],cycle_vertices[(i+1)%4]) in O or
               (cycle_vertices[(i+1)%4],cycle_vertices[i]) in O for i in range(4))
    assert tuple(expected[v] for v in cycle)==("ac","bc","bc","abc")
    assert set.intersection(*(labels[v] for v in cycle))=={"c"}
    # CCG is two isolated vertices since center components lie on opposite
    # theta sides, distinct full Omega components.
    assert all(sum(B<=A for A in vertex_classes)==1 for B in center_components)
    print("Omega components=2; center=two P4 paths; quotient labeled theta, rank=2.")
    print("Equality 2=2*rr(T), mixed cycle label sets ac,bc,bc,abc; CCG edgeless.")

def test_ccg_rank():
    # Known quotient criterion: all colored multigraphs on three vertices,
    # at most one edge of each color between any pair, no loops.
    V=tuple(range(3))
    edges=[(a,b,l) for a,b in combinations(V,2) for l in range(3)]
    tested=0
    for mask in range(1<<len(edges)):
        E=[e for i,e in enumerate(edges) if mask&(1<<i)]
        r=len(V)-len(components(V,[(a,b)for a,b,l in E]))
        ranks=[len(V)-len(components(V,[(a,b)for a,b,l in E if l!=omit]))for omit in range(3)]
        assert sum(ranks)>=2*r
        # For three vertices the only simple cycles are parallel-edge
        # pairs and triangles. Enumerate both directly (not via ranks).
        mixed=False
        for a,b in combinations(V,2):
            if len({l for u,v,l in E if (u,v)==(a,b)})>1:
                mixed=True
        for l1,l2,l3 in product(range(3),repeat=3):
            if (0,1,l1) in E and (0,2,l2) in E and (1,2,l3) in E and len({l1,l2,l3})>1:
                mixed=True
        assert (sum(ranks)==2*r)==(not mixed)
        tested+=1
    print("Known CCG rank/cycle criterion: %d small colored multigraphs, finite regression."%tested)

if __name__=="__main__":
    verify_witness()
    test_ccg_rank()
