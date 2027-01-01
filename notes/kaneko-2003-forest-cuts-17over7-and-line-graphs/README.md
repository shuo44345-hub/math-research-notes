# Forest cuts: a \(17/7\) density bound and the sharp threshold for subquartic-root line graphs

Two partial results on Kaneko's forest-cut conjecture (2003), restated as Conjecture 1 by Chernyshev, Rauch and Rautenbach (2025).

## 1. Statements and scope

All graphs are finite, simple and undirected. A forest cut is a set \(S\subset V(G)\) such that \(G[S]\) is acyclic and \(G-S\) has at least two nonempty connected components. Write \(e(G)\) for the number of edges. The empty set is a cut in a disconnected graph. A separation \((S,L,R)\) is a partition of the vertices with \(L,R\) nonempty and no edge joining \(L\) to \(R\). An independent cut is one with \(G[S]\) edgeless.

**Theorem A.** Every graph \(G\) of order \(n\geq4\) with

\[
e(G)<\frac{17n-26}{7}
\]

has a forest cut.

**Theorem B.** Let \(H\) be a connected simple graph of maximum degree at most four. Its line graph \(G=L(H)\) has a forest cut whenever \(e(G)<3|V(G)|-6\).

Theorem A improves the asymptotic general coefficient. Theorem B proves the original sharp inequality on an infinite class, including nonplanar examples with \(e(G)=3|V(G)|-8\). Neither proves the conjecture for all graphs. No general coefficient \(5/2\), characterization of extremal graphs, or result for arbitrary line graphs is asserted.

### Earlier results and relation to them

The conjecture [1, Conjecture 1] asks for a forest cut under \(e(G)<3n-6\). Its planar and universal-vertex cases are established in [1, Propositions 3 and 4]. The general thresholds in [1, Theorem 5], [2, Theorem 3(a)], and [3, Theorem 2] are respectively \((11n-18)/5\), \((9n-15)/4\), and \((19n-28)/8\). The Kaneko attribution is discussed in [4, Introduction]. Bipartite cuts and 2-degenerate cuts are weaker requirements than forest cuts.

We also account for the public Lean proof claim [5], whose pinned source states a forest-cut theorem under both \(m<3n-6\) and \(12m<29n\); it reports the whole conjecture for \(n\leq11\). We inspected the declared theorem and its imported proof, including the results named Base.big, Irred.cap29, Irred.count29 and forestCut29. We did not independently replay that formalization. In particular, Base.big already establishes the existence of a degree-at-least-six vertex in the high-degree triangle of a degree-four vertex in its irreducibility setting. We credit this structural observation; our proof below uses a simpler deletion-and-completion argument at the weaker density parameter. The new general slope satisfies

\[
\frac{17}{7}-\frac{29}{12}=\frac1{84}>0,
\]

and \((17n-26)/7>29n/12\) precisely for \(n>312\). This compares numerical sufficient-condition thresholds; integrality can make them coincide at some orders. Theorem A does not supersede the reported claim at every order. The proof uses a common-neighbor identification and an incidence bound in combination with the earlier independent-cut reduction, rather than reproducing the multiple transfer types of [5].

For Theorem B, the edge 2-cut theorem [6, Theorem 1] bounds crossing degrees but does not require both shores to contain an edge or exclude crossing cycles. Our proof obtains both additional properties, which are essential for the direct line-graph interpretation. Earlier stable-cutset work on line graphs [8] concerns independent separators, not the sharp forest-cut threshold here. No absolute priority claim is made. The arguments and auxiliary checks below are research-note results, internally checked, not external peer review.

## 2. General bound: preliminary reductions

We use the established independent-cut theorem of Chen and Yu [7]: a graph of order \(h\geq2\) and fewer than \(2h-3\) edges has an independent cut. We include the cut-lifting and degree-four reductions of [3, Sections 3--5] for clarity, with attribution. The remaining reductions and final count are proved here independently of [5].

Suppose Theorem A is false. Put

\[
\alpha=17/7,\qquad \beta=26/7=4\alpha-6,\qquad
q(J)=\alpha|V(J)|-e(J)-\beta.
\]

Choose a smallest-order graph \(G\) with \(n\geq4\), \(q(G)>0\), and no forest cut. It is connected. Every smaller graph of order at least four and positive quality has a forest cut. Write \(q(M)=q(G[M])\). In particular, obtaining a smaller graph and losing at least \(\alpha\) edges per removed vertex preserves positive quality.

### 2.1. Small separators

For a separation \((M,L,R)\), write \(G_L=G[L\cup M]\) and \(G_R=G[R\cup M]\). Vertices and edges count by inclusion-exclusion, so

\[
q(G_L)+q(G_R)=q(G)+q(M). \tag{1}
\]

We use two elementary lifting facts. Suppose a vertex cut \(S\) of \(G_L\) does not disconnect \(G\). Each component of \(G_L-S\) must meet \(M\setminus S\), since a component not meeting that set cannot leave the left shore in \(G-S\). Thus \(G[M\setminus S]\) is disconnected, and if \(M\setminus S=\{a,b\}\), the two vertices lie in distinct components of \(G_L-S\). Consequently any cut of \(G_L\) is a cut of \(G\) when \(G[M]\) is complete. More generally, if cuts of the left and right subgraphs both meet \(M\) in the same set and each separates the same two surviving vertices \(a,b\) of \(M\), their union separates \(a,b\) in \(G\): any path changing shores would have to meet one of these two vertices at every change and could not first connect them in either shore. The statements also apply after adding edges inside \(M\).

There is no separator of size at most two, since it induces a forest. If there is a separator of size three, it must induce \(K_3\), of quality \(3-\alpha>0\). A separator inducing \(K_4\) has quality zero. In either case (1) gives a smaller shore subgraph of positive quality and order at least four; its forest cut lifts by completeness. Thus \(G\) is 4-connected and has no separator inducing \(K_4\). For the order convention, a noncomplete graph on four vertices has a forest cut obtained by leaving two nonadjacent vertices, and \(q(K_4)=0\). The minimum counterexample has at least five vertices. Every vertex has degree at least four. For \(n\leq8\), \(e(G)\geq2n\geq(17n-26)/7\) contradicts positive quality, so \(n\geq9\).

There is no separator inducing a diamond \(K_4-e\). Its quality is one, so (1) implies either one shore has quality greater than one, or both have positive quality. In the first case complete the separator by adding its missing edge. The smaller graph still has positive quality and its forest cut lifts through the complete separator; deleting the added edge cannot hurt the cut or the forest property. In the second case take forest cuts of both smaller graphs. Neither can be a cut of \(G\). Each must therefore leave exactly the two nonadjacent vertices of the diamond in \(M\) and separate them. Their union separates these vertices. The two induced forests meet precisely in the other two vertices, which form an edge. Their union is a forest: any cycle not contained in one shore would require an alternative path between the endpoints of their common edge in a shore, impossible in a forest.

There is no separator inducing \(C_4\), whose quality is two. If one shore has quality greater than two, add both diagonals and argue by completeness. Otherwise (1) gives, after exchanging shores, \(q(G_L)>1\), \(q(G_R)>0\). Take a forest cut \(S_R\) of the right shore. It must leave exactly two opposite vertices \(a,b\) in the cycle (otherwise it lifts). Let \(c,d\) be the other two, so \(S_R\cap M=\{c,d\}\). Add edge \(cd\) on the left and take a forest cut \(S_L\) of this augmented left shore, which has positive quality. If it lifts to the augmented full graph then it lifts to the original graph. Otherwise the induced separator is now a diamond, and its only possible disconnected remainder in \(M\) is again \(\{a,b\}\). Both cuts leave and separate \(a,b\); their union separates \(a,b\). In the original graph it is acyclic, since in the left forest the artificial edge \(cd\) precludes any other \(c\)-to-\(d\) path. Removing that edge leaves no such path on the left, so combining with the right forest cannot create a cycle.

These are the separator arguments of [3, Lemmas 1--9]. They imply every four-vertex separator of \(G\) induces either a triangle and an isolated vertex or a triangle with one pendant edge (denoted \(T_0,T_1\)). Indeed a cyclic graph on four vertices not of either type is a four-cycle, a diamond or a complete graph. In particular the neighborhood of a degree-four vertex has type \(T_0\) or \(T_1\), since \(n\geq9\).

### 2.2. Low vertices and the high-degree core

Write \(U=\{u:d_G(u)=4\}\), with \(\ell=|U|\). Two vertices \(u,v\in U\) cannot belong to the same \(K_4\). Suppose they did, with other clique vertices \(a,b\), and let \(x,y\) be their respective fourth neighbors outside the clique. The set \(M=\{a,b,x,y\}\) separates \(\{u,v\}\) from the nonempty remainder. It has size four by 4-connectivity, and \(G[M]\) is \(T_0\) or \(T_1\). Neither \(x\) nor \(y\) can be adjacent to both \(a,b\), from the neighborhood description of \(u,v\). Thus edge \(ab\) is not in a triangle of \(G[M]\). Necessarily \(G[M]=T_1\), with four edges. Delete \(u,v\) (seven edges disappear) and complete \(M\) to \(K_4\) by adding two missing edges. The net loss of five edges is at least \(2\alpha\). The smaller graph has positive quality, and its forest cut lifts through the completed separator. Contradiction.

For each \(u\in U\), let \(T_u\) be the unique triangle in its neighborhood and \(x_u\) its fourth neighbor. By the preceding argument the three vertices of \(T_u\) have degree at least five. Any neighbor of \(u\) in \(U\) must be \(x_u\); consequently \(G[U]\) is a matching plus isolated vertices. These are [3, Lemma 12 and Corollary 2].

Let \(J=G-U\). It has no independent cut, as we recall from [3, Lemma 13]. If an independent cut \(S\) gives shores \(L,R\) in \(J\), at most one vertex of each high triangle \(T_u\) lies in \(S\) and its other vertices lie in one shore. Reinsert the singleton and two-vertex components of \(G[U]\) independently. For an isolated low vertex \(u\), retain it on the shore of its triangle unless \(x_u\) lies on the opposite shore, in which case put \(u\) into the cut. It then has at most one existing cut neighbor. For a pair \(uv\) of adjacent low vertices, assign \(u\) to its triangle's surviving shore and put \(v\) in the cut; \(v\) has at most one existing cut neighbor in its own triangle. Distinct low components have no edges between them, so the new cut is a forest and both original shores remain nonempty. Contradiction. This works even if different triangles share high vertices.

If \(U\) is nonempty then \(J\) contains a triangle; otherwise \(J=G\). The independent-cut theorem [7] yields \(e(J)\geq2(n-\ell)-3\). We remove \(4\ell-e(G[U])\geq7\ell/2\) edges in passing to \(J\). Hence the earlier core bound is

\[
e(G)\geq2n+\frac32\ell-3. \tag{2}
\]

## 3. General bound: triangle reductions and incidence count

### 3.1. A low vertex is the only common neighbor of its triangle

We prove a stronger restriction: if \(u\in U\), no vertex \(z\notin T_u\cup\{u\}\) is adjacent to all three members of \(T_u\).

Suppose \(z\) were such a vertex. Write \(T=T_u\) and \(x=x_u\). The \(T_0,T_1\) description shows that \(z\ne x\), so \(u,z\) are nonadjacent. Identify \(u,z\) into a new vertex \(w\) whose neighborhood is the union of their neighborhoods, suppressing duplicate edges. At least the three duplicated edges to \(T\) are lost. Since \(3>\alpha\), the smaller graph has positive quality and therefore a forest cut \(S'\), with shores \(L,R\).

If \(w\notin S'\), place both \(u,z\) on the shore containing \(w\), leaving the cut unchanged. Suppose \(w\in S'\), and put \(S_0=S'\setminus\{w\}\). The forest property implies that \(S_0\) contains at most one vertex of \(T\): two would give a triangle together with \(w\). Different neighbors of \(w\) in \(S_0\) belong to distinct components of the forest induced by \(S_0\); otherwise a path in \(S_0\) would close a cycle through \(w\).

The common neighbors of \(u,z\) are contained in \(T\cup\{x\}\). If \(x\in S_0\cap N_G(z)\), put \(u\) on the shore containing the surviving vertices of \(T\), which all occupy the same shore. Put \(z\) in the cut and leave the other assignments unchanged. All neighbors of \(u\) are then in the cut or its own shore. The new cut is a subgraph of the old forest with \(w\) replaced by \(z\), hence a forest.

In the remaining case there is at most one common neighbor of \(u,z\) in \(S_0\). Put both vertices into the cut. Each component of \(G[S_0]\) contains at most one old neighbor of \(w\). Thus each new vertex is adjacent to any such component by at most one edge, and at most one component is adjacent to both \(u,z\): any shared component would contain the same actual common neighbor. There is no edge \(uz\). Attaching these two vertices creates no cycle, including one through both vertices. Both original shores remain nonempty. In all cases a forest cut in \(G\) results, a contradiction. This argument is why we use the union of the two neighborhoods rather than an arbitrary edge contraction.

In particular \(u\mapsto T_u\) is injective on \(U\), since another degree-four vertex with the same triangle would be a forbidden common neighbor.

### 3.2. A degree-four vertex needs a triangle neighbor of degree at least six

This conclusion is also present as Base.big in [5]. The following proof uses our weaker inductive quality threshold and only a majority assignment. Suppose \(u\in U\) and \(T_u=\{a,b,c\}\) with \(d(a)=d(b)=d(c)=5\). The graph induced by \(Q=\{u,a,b,c\}\) is \(K_4\). For \(i\in\{a,b,c\}\) let \(E_i=N_G(i)\setminus Q\), a set of two distinct vertices. Let \(x=x_u\) be outside \(Q\).

Delete \(Q\) and join the two vertices of each \(E_i\) if they are nonadjacent. At most three edges are added even if the pairs overlap. Deletion loses \(4+3\cdot5-6=13\) edges, so the net loss is at least ten, greater than \(4\alpha\). The resulting graph has order at least five and positive quality. Take a forest cut \(S'\) and shores in this graph. The surviving contacts \(E_i\setminus S'\) all lie in a single shore when this set is nonempty, because the two contacts are adjacent in the augmented graph. Record that shore for each nonempty contact set; if both contacts belong to the cut, leave the label blank.

Choose a majority shore among the at most three nonblank labels (ties, including no labels, are arbitrary). Put \(a,b,c\) on this shore except any vertex whose label is opposite. There is at most one such vertex \(i\); put it into the cut. Since at least one of its two contacts is on the opposite shore, it has at most one old cut neighbor. Put \(u\) on the chosen shore unless \(x\) survives on the other shore, in which case put \(u\) into the cut. If added to the cut, \(u\) has no old cut neighbor. The newly added cut set is contained in \(\{u,i\}\) and the total number of its edges to the old cut is at most one. Its induced graph is a vertex, an edge or empty, so the enlarged cut is a forest. We use the original graph: artificial edges in the old cut can only be absent, which does not create cycles. All original edges between the two shores are excluded by these assignments, and the original shores remain nonempty. Contradiction.

### 3.3. Counting triangle incidences

For \(v\in V(J)\) let \(k(v)=|N_G(v)\cap V(J)|\), and let \(t(v)\) count those \(u\in U\) for which \(v\in T_u\). Put

\[
s=\sum_{v\in V(J)}(d_G(v)-5)\geq0.
\]

Each instance counted by \(t(v)\) uses a distinct pair of high neighbors of \(v\), since the triangles \(T_u\) are distinct. Also \(t(v)\leq d(v)-k(v)\). We claim

\[
t(v)\leq2(d(v)-5)\quad\text{if }d(v)\geq6. \tag{3}
\]

If \(d(v)=6\) and \(t(v)\geq3\), then \(k(v)\leq3\) and \(\binom{k(v)}2\geq3\), so \(k(v)=3\), with high neighbors \(a,b,c\), say. Three distinct low triangles through \(v\) use all three pairs among \(a,b,c\). These three high vertices are therefore pairwise adjacent. For the low vertex with triangle \(\{v,a,b\}\), the vertex \(c\) is another common neighbor of that triangle, contradicting Section 3.1. This gives \(t(v)\leq2\). If \(d(v)=7\), the bounds \(t(v)\leq7-k(v)\) and \(t(v)\leq\binom{k(v)}2\) imply \(t(v)\leq3\leq4\) (split \(k(v)\leq3\) and \(k(v)\geq4\)). For \(d(v)\geq8\), either \(t(v)=0\) or at least two high neighbors are used and \(t(v)\leq d(v)-2\leq2(d(v)-5)\). This proves (3).

By Section 3.2 every low vertex contributes at least one incidence to a vertex of degree at least six. Summing (3) over these vertices gives

\[
\ell\leq\sum_{d(v)\geq6}t(v)\leq2s.
\]

The degree sum therefore satisfies

\[
2e(G)=4\ell+5(n-\ell)+s=5n-\ell+s
\geq5n-\frac\ell2,
\]

or \(e(G)\geq5n/2-\ell/4\). Taking six sevenths of this inequality and one seventh of (2) cancels \(\ell\), giving

\[
e(G)\geq\frac{17}{7}n-\frac37.
\]

This contradicts \(q(G)>0\), namely \(e(G)<(17n-26)/7\). Theorem A follows. The intercept in the statement, rather than the stronger last inequality for the hypothetical counterexample, comes from \(4\alpha-\beta=6\) in the inductive separator reductions. We do not replace it by the last intercept without a proof that the reductions remain valid.

## 4. The sharp inequality for line graphs

For a root graph \(H\) let \(p=|V(H)|\), \(h=e(H)\) and \(G=L(H)\). Then \(|V(G)|=h\) and \(e(G)=\sum_{v\in V(H)}\binom{d_H(v)}2\), since distinct edges of a simple graph have at most one common endpoint. In particular the hypothesis of Theorem B is equivalent to

\[
D_*:=3h-e(L(H))=\frac12\sum_{v\in V(H)}d_H(v)(4-d_H(v))>6. \tag{4}
\]

A partition of \(V(H)\) into two shores \(A,B\) will suffice if both \(H[A]\) and \(H[B]\) have an edge and the graph consisting of the crossing edges \(E_H(A,B)\) is a disjoint union of paths (isolated vertices are immaterial). Indeed the crossing edges correspond to a vertex set \(S\) of the line graph. Its induced line graph is a union of paths and hence a forest. No edge internal to one shore meets an edge internal to the other, and both kinds of vertices exist. Thus \(G-S\) is disconnected. The extra conditions, not supplied by a bound on crossing degrees alone, matter: a crossing cycle would give a cycle among the cut vertices of \(G\), and a shore with no edge would not yield a nonempty side in the line graph.

### 4.1. Connected roots of minimum degree at least two

Assume \(2\leq d_H(v)\leq4\) for every vertex. Define \(D=2p-h=\tfrac12\sum_v(4-d_H(v))\). For \(d\in\{2,3,4\}\) we have \(d(4-d)\leq3(4-d)\). Consequently \(D_*\leq3D\), and (4) gives the integer inequality \(D\geq3\).

If \(H\) is a cycle, the triangle fails (4). Every longer cycle can be partitioned into two contiguous paths each having at least two vertices, with a matching of two crossing edges. This gives the desired partition. Assume henceforth \(H\) is not a cycle, and let \(C\) be a shortest cycle of length \(g\). It is chordless and proper, since a spanning chordless cycle in a simple graph with a shortest spanning cycle would be the whole graph.

If \(g\geq5\), an outside vertex cannot have two neighbors on \(C\): the shorter of the two cycle arcs, together with its two edges to \(C\), would give a shorter cycle of length at most \(\lfloor g/2\rfloor+2<g\). Put \(C\) on one shore and the rest on the other. Each cycle vertex has at most two outside neighbors and each outside vertex at most one cycle neighbor. All crossing components are paths of length at most two. The complement has an edge since it is nonempty and each of its vertices has degree at least two in \(H\). Both shores meet our condition, so now take \(g\in\{3,4\}\).

Starting with \(A=V(C)\), repeatedly adjoin any outside vertex having at least two neighbors already in \(A\), until none remains. If the final set is proper, the subgraph induced on \(A\) has minimum degree at least two (true initially and preserved at each step), and every complement vertex has at most one neighbor in \(A\). As before the crossing graph is a union of paths of length at most two and the complement has an edge. We are done in this case.

Suppose the process reaches every vertex. Keep the ordering of the adjoined, noncycle vertices. For a noncycle vertex \(v\) let \(i(v)\) count its neighbors earlier in the process, all cycle vertices being earlier, and let \(o(v)\) count its later neighbors. For a cycle vertex regard its two cycle neighbors as its two internal contacts and let \(o(v)\) count its noncycle neighbors. The cycle contributes exactly \(g\) edges and each noncycle vertex contributes exactly \(i(v)\geq2\) further edges upon addition. Hence

\[
h=g+\sum_{v\notin V(C)}i(v)\geq2p-g.
\]

Together with \(D\geq3\) this leaves precisely two possibilities:

* \(D=g\): every noncycle vertex has exactly two earlier neighbors;
* \(g=4,D=3\): exactly one noncycle vertex \(w\) has three earlier neighbors and every other one has two.

Call a vertex normal if it is in the cycle or has exactly two earlier neighbors. For the order just described, a vertex is a sink if it has no later neighbors (for a cycle vertex, no noncycle neighbors). Normal vertices have at most two later neighbors, and a normal sink outside the cycle has total degree two. In the second case \(w\) has at most one later neighbor and has degree three if it is a sink. This order only organizes the original edges.

### 4.2. Case with only normal vertices

There is a vertex with a later neighbor, since \(C\) is proper and the adjoining process reaches every vertex. Take a latest such vertex \(v\), ranking all cycle vertices before noncycle vertices (break ties in the cycle arbitrarily). Its one or two later neighbors are noncycle sinks. Put \(B=\{v\}\cup\{\text{later neighbors of }v\}\). The graph on \(B\) contains an edge. Each sink has at most one neighbor outside \(B\), and \(v\) has at most two. A crossing cycle is impossible, because \(v\) is the only inside vertex which can have crossing degree two. If every outside vertex has at most two crossing neighbors, this gives a path forest. The complement contains all but at most one cycle vertex and therefore has an edge.

There is only one obstruction to the outside-degree condition: \(v\) has two sink neighbors \(y,z\), and an outside vertex \(x\) is adjacent to all three members of \(B\). The sinks have degree two; their neighbors are exactly \(v,x\). Enlarge \(B\) by \(x\). Then \(x\) and \(v\) each have at most one crossing edge, and \(y,z\) have none. The crossing graph is a path forest even if both crossing edges have the same outside endpoint. The complement retains at least one vertex of \(C\), since the sinks were outside \(C\) and at most two cycle vertices moved. If the complement contained no edge, minimum degree two would force it to consist of just one vertex, adjacent to both \(v,x\). Then \(H\) would be \(K_{2,3}\) with an added edge between its two degree-four vertices. It has seven edges and its line graph has fifteen edges, hence \(D_*=21-15=6\), contrary to (4). Thus the enlarged partition works.

### 4.3. The single exceptional vertex

Now \(g=4,D=3\), the graph is triangle-free, and \(w\) is the unique vertex with three earlier neighbors. If a latest vertex \(v\) having a later neighbor is normal, use \(B\) as in Section 4.2. Its later neighbors are sinks. A special sink \(w\) among them can have crossing degree two, while any normal sink has crossing degree at most one. If \(B\) has three vertices they include an edge, so triangle-freeness forbids any outside vertex adjacent to all three. All crossing degrees are at most two. The only possible inside vertices having crossing degree two are \(v,w\); if both occur they are adjacent in \(H\). A crossing cycle would have to be a four-cycle using them and two common outside neighbors, but adjacency of \(v,w\) and triangle-freeness forbid even one common neighbor. Thus the crossing graph is a path forest. The complement again contains all but at most one cycle vertex.

It remains that the latest nonsink is \(w\), with exactly one later neighbor \(y\), a normal sink. There is a normal nonsink before \(w\): each of its three earlier neighbors is normal and has \(w\) as a later neighbor. Take the latest normal nonsink \(v\). Every later neighbor of \(v\) other than \(w\) is a sink. If \(w\) is not a later neighbor of \(v\), the usual \(B\) construction gives a normal vertex and its sinks and works by the preceding crossing-degree argument. If \(w\) is such a neighbor, take \(B\) to be \(v\), all its later neighbors and \(y\). The vertices \(v,w,y\) are distinct; \(y\) is not another later neighbor of \(v\), since that would create a triangle. The possible second later neighbor \(z\) of \(v\) is a normal sink distinct from \(y\). Triangle-freeness forbids \(wz\) and \(vy\); there is no edge \(yz\) since both are sinks outside the cycle. The graph on \(B\) is a path on three or four vertices, and \(v,w\) are the only possible inside vertices of crossing degree two. Every triple of vertices of such a path has an edge, so triangle-freeness ensures that outside vertices have crossing degree at most two. A crossing cycle would again require the adjacent pair \(v,w\) to have common outside neighbors, impossible. The complement contains at least three vertices of the initial four-cycle and thus has an edge. This completes the minimum-degree-two proof.

### 4.4. Roots with leaves and sharp-density examples

Return to arbitrary connected simple \(H\) of maximum degree at most four satisfying (4). If it has a bridge whose removal leaves an edge in each component, that single bridge is a crossing matching for the desired partition. Otherwise every bridge is incident to a leaf. If \(H\) is a tree, it is a star (including the single-edge or single-vertex cases); its line graph is complete on at most four vertices and cannot satisfy the strict hypothesis. Thus \(H\) contains a cycle. Deleting all its leaves leaves a connected graph \(H_0\) of minimum degree at least two. Indeed a nonleaf incident to only one other nonleaf would be attached to that other vertex by a bridge with an edge on both sides, contrary to the assumption. A connected cyclic graph retains at least its cycle vertices.

If a leaf is attached to a vertex \(v\) of core degree two, put \(v\) and all leaves at \(v\) on one side. Exactly two edges cross, both at \(v\), and the other shore contains an edge from a cycle of \(H_0\) after removing \(v\). The first shore has a leaf edge, so the partition works. Otherwise every leaf is attached to a vertex of core degree three (degree four cannot support a leaf); there is at most one per such vertex. Removing such a leaf decreases \(h\) by one and \(e(L(H))\) by three, since its neighbor's degree decreases from four to three and the leaf previously contributed zero to the line-graph edge count. Thus (4) is unchanged on \(H_0\). Apply the minimum-degree-two proof to \(H_0\), then put each removed leaf on its neighbor's shore. This adds no crossing edge and both shores retain an edge. Theorem B follows.

For an infinite nonplanar class near the sharp density, start with the square of a cycle on \(r\geq7\) vertices, meaning the graph with edges at cyclic distances one and two. It is simple, 4-regular and 2-connected. Subdivide four distinct edges once to obtain \(H_r\); the original vertices have degree four and the four subdivision vertices have degree two. The root is still 2-connected: subdividing an edge of a 2-connected graph preserves 2-connectivity, since the edge lies on a cycle and deleting either an old or a new vertex leaves the remaining vertices connected. Formula (4) gives \(D_*=4\cdot2=8\), so

\[
e(L(H_r))=3|V(L(H_r))|-8.
\]

For nonplanarity, take an original degree-four vertex \(v\) of \(H_r\). Its incident edges give a \(K_4\) in the line graph. The edges of \(H_r-v\) induce a connected nonempty line graph and are adjacent in aggregate to all four vertices of that \(K_4\), since each neighbor of \(v\) has degree at least two. Contract this connected subgraph to a single vertex to obtain a \(K_5\) minor. Hence \(L(H_r)\) is nonplanar. Its maximum degree is at most six while its order grows, so the universal-vertex case of [1] does not cover it. The density is eventually greater than both the old scholarly threshold and the reported \(29/12\) threshold. This is a substantive infinite-parameter part of the sharp conjecture, not a finite-order verification.

## 5. Auxiliary verification

The accompanying verify.py uses only Python's standard library. It checks exact density arithmetic, the contact-majority and forest-splitting arguments on finite auxiliary configurations, and the constructive line-root partition algorithm on small connected labeled subquartic graphs and deterministically generated larger roots. It checks crossing edges and both internal edges directly, rather than only counting degrees. The cycle-square examples are also checked for the claimed deficit. These are regression checks of the constructions; the proofs above establish the universal statements and do not depend on an exhaustive check of arbitrary large host graphs.

## References

[1] V. Chernyshev, J. Rauch and D. Rautenbach, *Forest cuts in sparse graphs*, Discrete Mathematics **348**(11) (2025), 114594. [DOI](https://doi.org/10.1016/j.disc.2025.114594); [author preprint, arXiv:2409.17724v1](https://arxiv.org/abs/2409.17724v1), Conjecture 1, Propositions 3--4, Theorem 5.

[2] F. Botler, Y. S. Couto, C. G. Fernandes, E. F. de Figueiredo, R. Gómez, V. F. dos Santos and C. M. Sato, *Extremal Problems on Forest Cuts and Acyclic Neighborhoods in Sparse Graphs*, [arXiv:2411.17885v2](https://arxiv.org/html/2411.17885v2), 26 May 2025, Theorem 3(a).

[3] I. I. Bogdanov, E. Neustroeva, G. Sokolov, A. Volostnov, N. Russkin and V. Voronov, *On forest and bipartite cuts in sparse graphs*, [arXiv:2505.16179v2](https://arxiv.org/html/2505.16179v2), 27 May 2025, Theorem 2, Sections 3--5 (Lemmas 1--13 and Corollaries 1--2), especially the independent-cut core bound.

[4] T. Hartel, J. Rauch and D. Rautenbach, *Degenerate Vertex Cuts in Sparse Graphs*, [arXiv:2512.21298v1](https://arxiv.org/html/2512.21298v1), 24 December 2025, Introduction (Kaneko attribution) and Theorems 1--3.

[5] Public repository grenadeComing/formal-conjectures-proofs, commit d0e1279f131b347954ec83166be8147f1d17f272, [declared solution](https://github.com/grenadeComing/formal-conjectures-proofs/blob/d0e1279f131b347954ec83166be8147f1d17f272/Palomar/ForestCuts29Twelfths/Solution.lean) and [imported proof](https://github.com/grenadeComing/formal-conjectures-proofs/blob/d0e1279f131b347954ec83166be8147f1d17f272/FormalConjecturesProofs/ForestCuts29Twelfths.lean) (not independently replayed), in particular Base.big, Irred.cap29, Irred.count29, forestCut29, forestCut_large and forestCut_small.

[6] A. Neopryatnaya, V. Verdenko and V. Voronov, *Edge cuts of bounded degree in sparse graphs*, [arXiv:2611.26556v1](https://arxiv.org/html/2611.26556v1), 19 November 2026, Introduction and Theorem 1. Edge 2-cuts are different from the crossing path forest with internal edges in both shores used here.

[7] G. Chen and X. Yu, *A note on fragile graphs*, Discrete Mathematics **249** (2002), 41--43. Independent-cut theorem, also stated in [3, Theorem 1] and [1, Theorem 2 and surrounding text].

[8] V. B. Le and B. Randerath, *On stable cutsets in line graphs*, Theoretical Computer Science **301** (2003), 463--475. Bibliographic reference and subject as in [1, Reference 12].
