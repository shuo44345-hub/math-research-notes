---
title: "Jones' conjecture with degree-four vertices on two faces"
subtitle: "A bounded facial-cover case and a triangle-reduction consequence"
---

# Abstract

For a planar multigraph \(G\), let \(\tau(G)\) be the smallest size of a feedback vertex set and let \(\nu(G)\) be the largest number of vertex-disjoint cycles. We prove \(\tau(G)\le 2\nu(G)\) for maximum degree at most four provided that, in each connected component, some plane embedding has at most two faces whose boundaries contain all degree-four vertices. In particular the number of such vertices is not bounded. We also obtain the inequality whenever each component has at most two degree-four vertices not belonging to a triangle with a vertex of degree at most three. The argument combines small-edge-cut reductions preserving the facial-cover hypothesis, planar cubic splitting, a dual coloring with selected faces removed, and a prescribed-edge refinement of the cubic feedback vertex bound. This is a structural partial result toward Jones' conjecture, not a proof for all planar graphs of maximum degree four.

# 1. Statement and earlier results

Throughout, graphs are finite and undirected. Multigraphs may have loops and parallel edges; a loop contributes two to the degree. A cycle may be a loop, two parallel edges, or an ordinary cycle with distinct vertices. A feedback vertex set is a set \(D\) such that \(G-D\) is a forest (in particular without loops or pairs of parallel edges). The quantities \(\tau(G)\) and \(\nu(G)\) are additive over connected components.

Jones' conjecture asks whether every planar graph satisfies
\[
\tau(G)\le 2\nu(G).
\]
It was recorded as Conjecture 2 in Section 6 of Kloks, Lee and Liu [1], and is attributed there to Jones. Their Theorem 11 proves the outerplanar case. The attribution is also recorded in [2]. We use the usual undirected vertex-disjoint cycle packing, not edge-disjoint packing or packing restricted to facial boundaries. The general factor-three bound and its three independent proofs are surveyed in [3, Introduction].

Bonamy, Dross, Masařík, Munaro, Nadara, Marcin Pilipczuk and Michał Pilipczuk [3, Theorem 2] prove the inequality for all subcubic planar multigraphs. Their Theorem 9 gives the precise feedback vertex number for a simple cyclically 4-edge-connected cubic graph. In the proof below we use that theorem and adapt their small-cut reductions (Claims 4--7). Munaro [4, Theorem 17] proves the planar claw-free maximum-degree-four case. Bärnkopf and Győri [5, Theorem 1.7] prove the conjecture for based planar graphs (simple planar graphs admitting an embedding with a face edge-adjacent to all other faces); their Corollary 1.8 includes Halin graphs. None of these established cases is claimed as new here.

**Theorem 1.** Let \(G\) be a planar multigraph of maximum degree at most four. Suppose each connected component admits a plane embedding with a collection of at most two faces such that every vertex of degree four belongs to the boundary of at least one of these faces. Then
\[
\tau(G)\le2\nu(G).
\]

The embedding and the faces may be chosen independently for each component. A face boundary may repeat vertices in a multigraph; the hypothesis means incidence with at least one sector of the face. When there are no degree-four vertices, the empty collection is permitted. When there are at most two, the hypothesis is automatic.

**Corollary 2.** Let \(G\) be a planar multigraph of maximum degree at most four. Call a degree-four vertex protected if it belongs to a triangle on three distinct vertices, at least one of which has degree at most three. If each connected component has at most two unprotected degree-four vertices, then \(\tau(G)\le2\nu(G)\).

The two conclusions are sufficient conditions, not a characterization. The second need not assume the existence of the facial cover for all protected vertices.

# 2. Preserving the facial-cover condition

Let \(\mathcal C\) be the class in Theorem 1. Work on the sphere so no face needs to be designated outer. We first describe a useful way to retain the hypothesis during reductions.

In a connected member with a specified facial cover, assign each degree-four vertex to just one covering face incident with it. For each used face insert a new auxiliary vertex in that face and join it to all degree-four vertices assigned there. The edges of such a star can be drawn within the face without crossing existing edges or each other. For a repeated boundary vertex, select an occurrence of it on the boundary; equivalently draw the star in the disk representing the face with its boundary occurrences before identifying them. Stars in different faces have disjoint interiors. There are at most two auxiliary vertices. They are devices for tracking incidences, not vertices of the graph on which \(\tau\) or \(\nu\) is computed.

Whenever a plane minor operation is performed on the original graph, retain the auxiliary vertices and their edges to the surviving assigned vertices of degree four. Delete their edges to vertices about to be discarded or contracted away. The auxiliary vertices are not contracted. On removing an auxiliary vertex from the resulting embedding, its former neighbors are incident with a common face, because the incident face regions merge. Removing the other auxiliary vertex can only merge further regions and cannot destroy this incidence. Isolated auxiliary vertices may simply be removed.

Consequently, in each of the specific operations below, it suffices to check that the retained original vertices have no increased degree, that every new vertex has degree at most three, and that the operation can be realized as indicated by plane minor operations. These facts ensure all remaining degree-four vertices are tracked by the auxiliary stars. Face choices in a disconnected result are restricted separately to each component; the star argument also applies before deleting the auxiliary vertices in that result.

Vertex deletions and edge deletions have this property. Suppressing a vertex of degree two in a simple graph, replacing the two incident edges by one edge between its distinct neighbors, is contraction of one incident edge (with the original neighboring vertex retained as the name of the merged vertex). Its degree is unchanged and all other retained degrees are unchanged.

We will also use edge cuts of size two or three with connected shores. If the cut edges are labeled, the terminal of a label in a shore is the endpoint of that cut edge there; different labels may have the same terminal. A *pair cap* of a shore adds one edge joining its terminals for a specified pair of labels. If the terminals coincide this is a loop. To realize the cap as a plane minor, retain just the two specified cut edges and a path between their other endpoints in the opposite connected shore. The path may have length zero. Delete other edges and vertices of that opposite shore, then contract the retained path and one of the two cut edges, leaving the required edge. A *star cap* of a shore of a three-edge cut adds one new vertex joined by the three edges to the three labeled terminals. It is obtained by contracting a spanning tree of the opposite shore to one vertex, discarding other internal edges of that shore. Thus the star cap's new vertex has degree three. In each construction, edges to an auxiliary vertex from the opposite shore are removed beforehand; the retained marked vertices and their auxiliary incidences need not change. Each degree at a retained vertex is at most its old degree, since the added cap replaces at most the corresponding cut incidences, counting a loop twice.

It follows that these capped graphs belong to \(\mathcal C\). If both shores of a cut have at least two vertices, each cap also has fewer vertices than the original graph. These observations allow the small-cut proof to be used without assuming that the original graph was cubic.

# 3. Reducing a minimum counterexample

Suppose Theorem 1 is false, and take a counterexample \(G\) in \(\mathcal C\) of minimum order. It is connected by additivity. We give the reductions explicitly, using the ideas of [3, Claims 4--7].

## 3.1. Loops, parallel edges, low degree, and bridges

If there is a loop at \(x\), pack that loop together with a packing of \(G-x\), and add \(x\) to a feedback vertex set of \(G-x\). Thus \(\tau(G)\le\tau(G-x)+1\) and \(\nu(G)\ge\nu(G-x)+1\), contrary to minimality. If two vertices \(x,y\) have parallel edges, their digon gives
\[
\tau(G)\le\tau(G-\{x,y\})+2,\qquad
\nu(G)\ge\nu(G-\{x,y\})+1,
\]
again a contradiction. Therefore \(G\) is simple.

A vertex of degree zero or one may be deleted without changing either parameter. For a vertex of degree two, the suppression described in Section 2 gives a smaller multigraph; cycles before and after suppression correspond, with the same maximum packing size. A feedback vertex set of the suppressed graph lifts to one in \(G\) by using the identical vertices, since the added edge is merely subdivided in \(G\), and if an endpoint has been deleted the subdivision vertex cannot be on a cycle. This is again contrary to minimality. We have \(\delta(G)\ge3\).

If \(G\) has a bridge, its removal separates connected shores and no cycle uses the bridge. The parameters therefore add across the shores, contradicting minimality on their induced graphs.

## 3.2. Cuts of size two

If there is a two-edge cut, the absence of bridges ensures its two vertex shores are connected. They are each of order at least two, by the minimum degree. Denote their induced graphs by \(L_1,L_2\), write \(p_i=\nu(L_i)\) and \(f_i=\tau(L_i)\), and form the pair caps \(P_i\) using the two cut labels. By minimality, both the shores and the caps satisfy the desired inequality. Adding one edge increases the packing number by at most one.

If \(\nu(P_i)=p_i\) on some side \(i\), choose a feedback vertex set of \(P_i\) of size at most \(2p_i\), and one of \(L_j\) of size at most \(2p_j\) for the other side. The first set kills all paths between its two surviving terminals: such a path together with the added edge would make a cycle in \(P_i\). In case the two terminals coincide, the loop in the cap forces that vertex to be deleted. Thus their union is a feedback vertex set of \(G\), and the inequality follows since \(\nu(G)\ge p_1+p_2\).

Otherwise each cap has a packing of \(p_i+1\) cycles. Exactly one of these cycles uses its extra edge, leaving \(p_i\) cycles on the shore and a terminal path (possibly just one vertex for a loop) disjoint from these cycles. Combine the two paths and the two cut edges into one crossing cycle. We get \(\nu(G)\ge p_1+p_2+1\). On the other hand, deleting a feedback vertex set of each shore and one endpoint of one cut edge is sufficient to leave a forest, so that
\[
\tau(G)\le f_1+f_2+1\le2(p_1+p_2)+1.
\]
This too contradicts the assumed failure. Hence \(G\) is 3-edge-connected.

## 3.3. Nontrivial cuts of size three

Assume there is a cut of three edges whose shores each contain at least two vertices. By 3-edge-connectivity both shores are connected. Retain the notation \(L_i,p_i,f_i\) and now use three labels \(1,2,3\). For a shore with a feedback vertex set removed, its remaining induced graph is a forest. Within that forest, deleting at most one further vertex separates every pair of surviving labeled terminals: if all three are in the same tree, choose the common intersection of the three pairwise paths (the median, allowing repeated terminals); if only one pair is connected, choose a vertex on its path; otherwise no deletion is necessary. A cycle using cut edges must use precisely two of them, and requires internally connected terminals for this pair on both shores.

It follows that \(\tau(G)\le f_1+f_2+1\), whereas \(\nu(G)\ge p_1+p_2\). Minimality says \(f_i\le2p_i\). Failure of the inequality can then occur only if
\[
f_i=2p_i\quad(i=1,2),\qquad
\nu(G)=p_1+p_2,\qquad
\tau(G)=f_1+f_2+1.
\qquad\text{(1)}
\]

Let \(C_i\) denote a star cap. We have \(\tau(G)\le \tau(C_i)+f_j\). Indeed, if a minimum feedback vertex set of \(C_i\) does not contain the cap vertex, it separates all surviving terminal pairs in its shore. If it contains the cap vertex, omit that vertex when passing to \(G\) and instead use at most one extra separating vertex in the other shore, by the forest observation above. From (1), and also by taking the cap vertex and a feedback vertex set of the shore, this gives \(\tau(C_i)=f_i+1\). The inductive inequality now gives \(\nu(C_i)\ge p_i+1\). A packing can gain at most one cycle by adding the cap vertex, so equality holds. Such a packing contains a cycle using exactly two labeled cut incidences at that cap vertex. Shortening the cycle across the cap gives a packing of \(p_i+1\) in the pair cap of the corresponding pair of labels.

Let \(\mathcal P=\{\{1,2\},\{1,3\},\{2,3\}\}\), and for \(p\in\mathcal P\) let \(P_i(p)\) be the associated pair cap. Define
\[
\begin{aligned}
S_i&=\{p\in\mathcal P:\nu(P_i(p))=p_i+1\},\\
T_i&=\{p\in\mathcal P:\tau(P_i(p))=f_i+1\}.
\end{aligned}
\]
Both parameters can increase by at most one in the pair cap, by deleting an endpoint of the added edge if necessary for the feedback vertex number. By (1) and the inductive inequality, \(T_i\subseteq S_i\). The star computation gives \(S_i\ne\varnothing\). Also \(S_1\cap S_2=\varnothing\), since for a common pair the two enhanced packings would give a crossing cycle and \(p_1+p_2\) other cycles, just as for a two-edge cut.

For \(p\notin T_i\), take a feedback vertex set of \(P_i(p)\) of size \(f_i\). The resulting forest on \(L_i\) disconnects the pair \(p\), with at least one terminal absent if needed. Among the other two label-pairs at most one can still be connected: if both were connected, transitivity would connect \(p\). This reasoning is valid also for repeated terminals, regarding a surviving vertex as connected to itself. If neither is connected, an arbitrary minimum feedback vertex set in \(L_j\) yields a feedback vertex set of \(G\) of size \(f_1+f_2\), contrary to (1). If the one connected pair is \(q\), then \(q\in T_j\), since otherwise the analogous minimum feedback vertex set of \(P_j(q)\) would disconnect \(q\) and give the same contradiction. We have proved the rule
\[
p\notin T_i\ \Longrightarrow\
\text{there exists }q\in T_j\text{ with }q\ne p .
\qquad\text{(2)}
\]

Since \(S_i\) are nonempty and disjoint, each has a nonmember; applying (2) shows that both \(T_i\) are nonempty. But the disjoint subsets \(T_1,T_2\) of the three-element set \(\mathcal P\) must have one singleton, say \(T_i=\{p\}\). Then \(p\notin T_j\), and (2) requires a different member of \(T_i\), a contradiction.

This rules out every three-edge cut with at least two vertices on each side. We call a connected graph essentially 4-edge-connected here if there is no such partition into two shores of at least two vertices with cut size at most three. Our minimum counterexample is simple, essentially 4-edge-connected and 3-edge-connected, and all degrees are three or four.

It is also 2-vertex-connected. If deleting \(v\) gave at least two components, each component would need at least three edges to \(v\), violating \(d(v)\le4\). Therefore in the specified plane embedding all face boundaries are cycles. In particular each face occurs in at most one angular sector at any vertex.

# 4. Planar cubic splitting

We next use a splitting lemma and prove it directly. Fix the circular order of the edges at any vertex \(v\) of degree four in a simple, 3-edge-connected and essentially 4-edge-connected plane graph with all degrees three or four. A planar split replaces \(v\) by adjacent vertices \(v_1,v_2\), distributing its four old edges two to each half in consecutive pairs around \(v\). There are two choices of pair partition. Both new vertices have degree three, and the graph remains simple and planar.

**Lemma 3.** Unless the graph is the wheel \(W_4\) (a four-cycle with an adjacent hub joined to all four cycle vertices), at least one of the two planar splits preserves both 3-edge-connectivity and essential 4-edge-connectivity.

**Proof.** Let \(H\) be one split. Suppose a cut of size at most three in \(H\) places the halves on opposite sides. Let \(A_0\) and \(B_0\) be the old vertices on the sides of \(v_1\) and \(v_2\). If one is empty, this cut isolates a half of degree three, and is harmless. Otherwise let \(c_0\) be the number of old edges between \(A_0,B_0\), let \(c_1\) count edges from \(v_1\) to \(B_0\), and let \(c_2\) count edges from \(v_2\) to \(A_0\). Then
\[
1+c_0+c_1+c_2\le3 .
\]
Writing \(\delta_G(S)\) for the edges with exactly one endpoint in \(S\) in the unsplit graph, its 3-edge-connectivity gives
\[
\begin{aligned}
3&\le|\delta_G(A_0)|=c_0+2-c_1+c_2,\\
3&\le|\delta_G(B_0)|=c_0+2+c_1-c_2 .
\end{aligned}
\]
The first right side is at most \(4-2c_1\), the second at most \(4-2c_2\). Thus \(c_1=c_2=0\). Each of \(A_0,B_0\) contains its two distinct assigned neighbors, so is of size at least two. The old essential connectivity implies \(|\delta_G(A_0)|\ge4\), hence \(c_0=2\). Conversely, such a two-edge cut of \(G-v\) separating the prescribed pairs of neighbors yields a nontrivial three-edge cut after the split.

If both halves are on the same shore of a cut, contract their connecting edge. The cut size stays the same. A cut of size less than three would contradict old 3-edge-connectivity. A nontrivial cut of size three can only become trivial upon contraction if the two halves were alone on their shore; but their cut has size four. This proves that failure of a split is exactly the existence of a two-edge cut of \(G-v\) separating its two assigned pairs.

If both pairings fail, their respective cuts give two intersecting bipartitions of \(V(G-v)\). The four intersections each contain one of the four neighbors of \(v\), because the pair partitions are the two distinct planar pairings. Let these intersections be \(Q_1,\ldots,Q_4\). In \(G-v\) every \(Q_i\) has cut size at least two: its cut in \(G\) has size at least three, and exactly one neighbor of \(v\) is in \(Q_i\). On the other hand, any edge between intersections crosses one or both of the two two-edge cuts, so at most four edges in total join different intersections. Summing their cut sizes in \(G-v\) gives at most eight. Therefore each has cut size exactly two in \(G-v\), and exactly three in \(G\). Its complement contains \(v\) and the other three terminal vertices. Old essential connectivity forces each \(Q_i\) to be a singleton. The simple graph \(G-v\) is then a 2-regular graph on four vertices, necessarily a four-cycle. This is \(W_4\), as asserted. \(\square\)

The small wheel \(W_4\) satisfies the conjecture: deleting the hub and one rim vertex leaves a path, and there is a cycle. Since a simple graph with a degree-four vertex has at least five vertices, after the first split the graph has at least six vertices and cannot be \(W_4\). Lemma 3 can thus be iterated for a non-wheel until all vertices of degree four have been split. There is no need to maintain the facial-cover condition in the split graphs; it will be used in the original graph.

For \(G\) as reduced in Section 3, put \(n=|V(G)|\) and let \(t\) be its number of degree-four vertices. The resulting graph \(H\) is simple, cubic, 3-edge-connected, essentially 4-edge-connected and planar, of order
\[
N=n+t.
\]
In particular \(N\) is even. For cubic graphs of this connectivity the essential and cyclic versions of 4-edge-connectivity coincide: a connected forest shore with \(s\) vertices in a cubic graph has boundary \(s+2\), so a shore of a three-edge cut that contains at least two vertices cannot be acyclic. This also follows from [3, Section 2.1].

If \(t=0\), the result is already [3, Theorem 2]. Suppose now \(t>0\). By [3, Theorem 9],
\[
\tau(H)=\left\lceil\frac{N+1}{4}\right\rceil .
\qquad\text{(3)}
\]
The edges between the split pairs are disjoint, one for each original degree-four vertex. Contraction of all these edges reconstructs \(G\). A feedback vertex set of \(H\) maps to a feedback vertex set of \(G\): before contracting, if it contains one endpoint of a split edge delete the other as well, and contract the remaining split edges in the residual forest. This leaves a forest in \(G\). The size of the resulting vertex set in \(G\) is at most that of the original set in \(H\); it is at least one smaller if both endpoints of one split edge were selected in \(H\).

# 5. A packing bound in the original embedding

Write \(f\) for the number of faces of the embedding of \(G\) from the hypothesis. By Euler's formula and the degrees of \(G\),
\[
|E(G)|=(3n+t)/2,\qquad
f=2+(n+t)/2=2+N/2 .
\]
Consider its plane dual. Because \(G\) is 2-vertex-connected, each face boundary in \(G\) is a cycle, so the three sectors at any cubic vertex involve three distinct faces, the four sectors at a degree-four vertex involve four distinct faces. At a cubic vertex any two incident faces are edge-adjacent. At a degree-four vertex, consecutive sectors are edge-adjacent, and only the two opposite pairs may not share an edge there. The corresponding dual face is a quadrilateral with distinct vertices.

Assign each degree-four vertex to one of the at most two covering faces incident with it. In the corresponding dual quadrilateral, add the diagonal joining the opposite pair *not* containing the assigned face. Each addition can be made inside its own dual face. The resulting dual graph is planar, allowing parallel edges, and has no loops (there are no bridges of \(G\), and the diagonal endpoints are distinct). The four-color theorem applies to its underlying simple graph.

Discard the dual vertices of the covering faces, at most two vertices in all. Two of the remaining faces with equal color cannot share a vertex in \(G\). At a vertex of degree three, or at consecutive sectors of one of degree four, such faces would be adjacent in the dual. At opposite sectors of a degree-four vertex, one pair contains a covering face already discarded, and the other is adjacent via the added diagonal. Hence the surviving faces of any one color give vertex-disjoint facial cycles of \(G\).

There are at least \(f-2=N/2\) surviving faces, so the largest color class gives
\[
\nu(G)\ge\left\lceil\frac{N}{8}\right\rceil .
\qquad\text{(4)}
\]
This uses only the original specified embedding and the placement of the degree-four vertices on the two faces. We do not assert that every planar graph of maximum degree four has this packing bound.

# 6. The rounding case and a prescribed split edge

The bounds (3)--(4) and the contraction argument prove the conjecture for the minimum counterexample unless \(N\equiv0\pmod8\). Indeed, for the three other possible even residues,
\[
2\left\lceil\frac{N}{8}\right\rceil
\ \ge\ \left\lceil\frac{N+1}{4}\right\rceil .
\]
For \(N=8a\) the right side is \(2a+1\), whereas (4) gives only \(a\) cycles. We need one unit of improvement in the feedback vertex bound; the prescribed edge form below gives it.

**Lemma 4 (rooted cubic bound).** In a simple 3-edge-connected cubic graph \(K\) with no cyclic three-edge cut, of order \(N\equiv0\pmod4\), every prescribed edge \(xy\) has both endpoints in some feedback vertex set of size \(N/4+1\).

This is the cyclically 4-edge-connected special case of a rooted lemma in the earlier note [9, Lemma 2]. We include its derivation rather than treat it as a new separate result. The classical embedding tools used here are Nebeský's criterion, the Jungerman--Xuong criterion and the adjacent-pair decomposition of an even cotree, as recorded in [7, Theorems 3.2--3.3 and Lemma 3.1].

**Proof.** A 3-edge-connected cubic simple graph is 3-vertex-connected [3, Section 2.1]. Consequently \(L=K-\{x,y\}\) is connected. It has \(N-2\) vertices and \(3N/2-5\) edges. For a graph \(Q\), put \(\beta(Q)=|E(Q)|-|V(Q)|+c(Q)\), where \(c(Q)\) counts its components. Then
\[
\beta(L)=N/2-2
\]
is even. Four edges join the removed pair to \(L\).

For any \(X\subseteq E(L)\), let \(e\) and \(o\) count components of \(L-X\) with even and odd Betti numbers, respectively. Each component's vertex set \(S\) has cut size at least three in \(K\). If the component is odd, \(K[S]\) contains a cycle (even if some internal edges were deleted in \(X\)). Its complementary induced graph contains \(x,y\). If this complement is cyclic the absence of cyclic three-edge cuts gives \(|\delta_K(S)|\ge4\). Otherwise the complement is a forest on \(s\ge2\) vertices with \(q\ge1\) components, so the cubic degree sum gives \(|\delta_K(S)|=s+2q\ge4\). Summing the cut sizes across the components therefore yields
\[
3e+4o\le 2|X|+4.
\]
Deleted edges internal to a component are counted zero times rather than twice; the displayed inequality remains valid. In particular
\[
|X|\ge e+2o-2 .
\]
Since \(\beta(L)\) is even and the sum of the component Betti numbers is \(\beta(L)-|X|+e+o-1\), reduction modulo two shows \(|X|\equiv e-1\pmod2\). The lower bound \(e+2o-2\) has the opposite parity. Thus
\[
|X|\ge e+2o-1.
\qquad\text{(5)}
\]

Nebeský's criterion [8], in the form [7, Theorem 3.3], says that a connected graph is upper-embeddable if and only if \(e+2o-2\le |X|\) for every such \(X\). Inequality (5) suffices. Because \(\beta(L)\) is even, upper-embeddability means one-face orientable embeddability. By the Jungerman--Xuong criterion there is a spanning tree \(T\) of \(L\) whose cotree has even-edge components.

The cotree has maximum degree at most two (the graph is subcubic and every vertex has a tree edge); its components are paths, cycles or isolated vertices. Pair its edges into adjacent pairs along each nontrivial even-edge component. For each pair choose its common vertex. These chosen vertices are distinct since two different pairs centered at the same vertex would require four cotree edges. Each cotree edge has at least one chosen endpoint. Therefore deleting the chosen vertices from \(L\) leaves a subgraph of the tree \(T\), hence a forest. Their total number is \(\beta(L)/2=N/4-1\). Including \(x,y\) makes a feedback vertex set of \(K\) of the required size. \(\square\)

Apply this lemma to \(H\) in the remaining case \(N\equiv0\pmod8\). Since \(t>0\), there is a split edge; prescribe that edge. The feedback vertex set of \(H\) furnished by the lemma contains both its endpoints. On passing to \(G\) these count as a single vertex. By the contraction argument this yields
\[
\tau(G)\le N/4=2\left\lceil N/8\right\rceil\le2\nu(G).
\]
Thus in every residue case the reduced counterexample obeys the conjectured inequality. This contradiction completes the proof of Theorem 1.

# 7. Triangle reduction

We prove Corollary 2 by induction on the number of vertices; disconnected components can be considered separately. If there is no protected vertex, there are at most two degree-four vertices in each component, so Theorem 1 applies directly.

Otherwise choose a triangle \(C\) witnessing protection of some degree-four vertex. Write its vertices as \(x,y,z\) so that \(d(z)\le3\). This vertex already has at least two incident edges to \(x,y\), including the case of parallel edges, and thus has at most one edge from it to the rest of the graph. After deletion of \(x,y\), it cannot lie on a cycle (it cannot have a loop with the given triangle incidences). Hence
\[
\tau(G)\le\tau(G-V(C))+2,\qquad
\nu(G)\ge\nu(G-V(C))+1 .
\]
This is a local triangle reduction of the familiar kind used, for example, by Munaro [6, Section 3.4, Claim 15] in the claw-free case and in [5] for good triangles.

Any vertex of degree four surviving with degree four in \(G-V(C)\) lost no incident edge. In particular if it was protected before deletion, the two edges incident with it in a witnessing triangle still survive, and their other endpoints are still present. The edge between these endpoints survives too, and the low-degree witness still has degree at most three. Thus that surviving degree-four vertex stays protected. No new degree-four vertex appears, so every component of \(G-V(C)\) has at most two unprotected degree-four vertices. Induction proves the required bound there, and the two displayed inequalities give the corollary.

# 8. Examples with unbounded degree-four counts

Here are two infinite families to separate the new hypothesis from the old subcubic, claw-free and based planar cases already listed.

Let \(r\ge2\), let \(m\ge5r+3\) be an integer, and start with the prism graph \(C_m\square K_2\). Name its cyclic top and bottom vertices \(u_i,v_i\), \(i\in\{0,\ldots,m-1\}\), with rung \(u_iv_i\) and consecutive cycle edges interpreted modulo \(m\). In the usual prism embedding its faces are the two \(m\)-gons and the \(m\) side quadrilaterals. Inside the top face add the chords
\[
u_{5j}u_{5j+3}\qquad (0\le j<r).
\]
They have disjoint endpoints, and the length-three intervals of the rim that they cut off are pairwise disjoint, so these chords can be drawn without crossings. Each cuts off a quadrilateral, leaving one residual face of length \(m-2r\). The \(2r\) chord endpoints are precisely the degree-four vertices, and all of them occur on that residual face.

For a second family, add the corresponding chords on both the top and bottom faces. Now there are \(4r\) degree-four vertices. The two residual faces cover all of them; no single face in this embedding contains them all, since each nonside face is contained in one layer and each side face has only four vertices.

The prism is 3-vertex-connected: upon deleting at most two vertices, if both deletions are on one layer the other cycle is intact and all remaining vertices have their rungs; if one is on each layer, the remaining paths in both layers are connected and a rung survives between them. Edge additions preserve this connectivity. These are simple planar 3-vertex-connected graphs, so by Whitney's uniqueness of embeddings their face boundaries are invariant up to spherical embedding equivalence. In particular the one-face impossibility in the second family is embedding-independent.

There is no triangle. A triangle entirely within one layer cannot use two chord edges, since the chord endpoints are disjoint, and one chord joins vertices at cyclic distance three. A triangle using vertices of both layers would need two rungs, and distinct rungs have no common endpoint. Consequently every degree-four vertex is unprotected. There are also cubic vertices (most rim vertices are not chord endpoints), and each induces a claw with its three neighbors by triangle-freeness. Thus neither family is subcubic or claw-free.

The first family has \(m+2+r\) faces and the second \(m+2+2r\). Every face has boundary length at most \(m\) since the side and ear faces have length four and the residual faces have length at most \(m\). To be edge-adjacent to every other face, a face would need at least the total number of other faces as boundary edges, greater than \(m\) in both families. No such face exists in the specified embedding, hence by uniqueness in any embedding. These examples are not based planar graphs. Theorem 1 applies to both, with arbitrarily many unprotected degree-four vertices. They illustrate a facial-cover hypothesis even when the numerical bound of Corollary 2 does not apply.

# 9. Checks, provenance and limits

The accompanying standard-library Python program checks the finite cut algebra used in Lemma 3, the small three-cut label-set logic, the rounding and Betti parity inequalities, and the explicit prism embeddings for a range of sizes. It constructs their actual lists of faces and verifies all edge incidences, connectivity, degrees, triangle-freeness, claws and face-cover assertions. It also checks the splitting and rooted feedback-vertex arguments on small illustrative graphs. These are regression checks, not an enumeration establishing the unbounded theorems.

The new structural input is the facial-cover condition combined with the proof above. The small-cut cases use the classical reductions of [3], with the auxiliary face-marker argument ensuring that all smaller graphs still satisfy the required hypothesis. The precise cubic bound, four-color theorem, embedding criteria and earlier rooted lemma are established tools or previously recorded results, not independent claims of originality. The protected triangle corollary uses the local deletion reduction in a hereditary way.

This note does not prove the unrestricted Jones conjecture, the whole maximum-degree-four case, or the stronger facial packing conjecture [3, Conjecture 14]. It makes no claim of absolute priority. Bounded public-repository and current scholarly searches located the cited older results but not the two-face-cover criterion. This is an AI-assisted research note, with independent internal mathematical and reproducibility review, not external peer review.

# References

[1] T. Kloks, C.-M. Lee and J. Liu, *New algorithms for k-face cover, k-feedback vertex set, and k-disjoint cycles on plane and planar graphs*, in Graph-Theoretic Concepts in Computer Science (WG 2002), LNCS 2573, 282--295. DOI: [10.1007/3-540-36379-3_25](https://doi.org/10.1007/3-540-36379-3_25). In particular printed p. 293, Conjecture 2, and p. 294, Theorem 11. [Public author manuscript](https://www.researchgate.net/publication/220752622_New_Algorithms_for_k-Face_Cover_k-Feedback_Vertex_Set_and_k-Disjoint_Cycles_on_Plane_and_Planar_Graphs).

[2] C.-M. Lee, *Jones' conjecture*, Open Problem Garden, [problem entry](https://www.openproblemgarden.org/op/jones_conjecture). This records the conjecture and earlier outerplanar case.

[3] M. Bonamy, F. Dross, T. Masařík, A. Munaro, W. Nadara, Marcin Pilipczuk and Michał Pilipczuk, *Jones' conjecture in subcubic graphs*, Electronic Journal of Combinatorics **28**(4) (2021), P4.5. DOI: [10.37236/9192](https://doi.org/10.37236/9192). [Final journal PDF](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p5/pdf/). Conjecture 1 and Theorem 2, printed p. 2; Claims 4--7, pp. 3--6; Theorem 9, p. 7; separate Conjecture 14. We use the published numbering rather than the earlier arXiv version.

[4] A. Munaro, *On line graphs of subcubic triangle-free graphs*, Discrete Mathematics **340** (2017), 1210--1226. DOI: [10.1016/j.disc.2017.01.006](https://doi.org/10.1016/j.disc.2017.01.006). Theorem 17 (planar claw-free graphs of maximum degree at most four, as numbered in the author manuscript).

[5] P. Bärnkopf and E. Győri, *Jones' conjecture for Halin graphs and a bit more*, [arXiv:2401.07376v3](https://arxiv.org/pdf/2401.07376v3), 27 February 2026. Definition 1.2, Theorem 1.7 and Corollary 1.8; numbering refers to version 3.

[6] A. Munaro, PhD thesis (2016), [author-hosted text](https://andreamunaro.github.io/munaro-thesis.pdf), Section 3.4, Claim 15, for the local triangle deletion approach.

[7] R. Nedela, M. Seifrtová and M. Škoviera, *Decycling cubic graphs*, Discrete Mathematics **347** (2024), 114039. DOI: [10.1016/j.disc.2024.114039](https://doi.org/10.1016/j.disc.2024.114039). [arXiv:2309.11606v1](https://arxiv.org/pdf/2309.11606v1), Section 3, Lemma 3.1 and Theorems 3.2--3.3, contains the classical adjacent-pair and orientable embedding criteria with the numbering cited here.

[8] L. Nebeský, *A new characterization of the maximum genus of a graph*, Czechoslovak Mathematical Journal **31** (1981), 604--613. DOI: [10.21136/CMJ.1981.101776](https://doi.org/10.21136/CMJ.1981.101776).

[9] *Coherent decycling with at most two disjoint odd cut shores*, earlier AI-assisted research note, [public note](https://github.com/shuo44345-hub/math-research-notes/tree/main/notes/nedela-seifrtova-skoviera-2024-odd-shore-packing), Section 2, Lemma 2. The cyclically 4-edge-connected case of that prescribed-edge argument is rederived in Section 6 above.
