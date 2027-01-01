---
title: "Eleven-list-coloring squares of plane graphs with triangular and quadrangular faces"
author: "Research note"
date: "2027-01-01"
---

## Abstract

We prove that the square of every finite simple connected bridgeless plane graph of maximum degree at most four and face lengths three or four is 11-choosable. In particular this applies to all four-graphs, namely plane 4-regular graphs with only triangular and quadrangular faces. Feder, Hell and Subi explicitly asked whether every four-graph is square 9-colorable, as a special case of Wegner's conjecture. Our argument uses the cyclic order of length-one and length-two walks, propagation of excluded vertices in a minimal uncolorable induced subgraph, and a list-coloring extension around a triangular face. It improves on the general 12-color bound in this range, including the full named class of four-graphs, but does not settle its 9-color question or the unrestricted maximum-degree-four conjecture.

## 1. Statement and context

All graphs in the proof are finite and simple. A plane graph comes with a fixed embedding on the sphere, including the face that would be unbounded in a plane drawing. Its square \(G^2\) has the same vertices, with edges between distinct vertices at graph distance at most two in \(G\). The graph \(G^2\) is \(k\)-choosable if, for every assignment of lists of at least \(k\) colors to its vertices, there is a proper coloring choosing a color from each list.

Wegner's 1977 conjecture [1] asserts, in particular, that \(\chi(G^2)\leq9\) for planar \(G\) of maximum degree at most four. The conjectured bound is sharp in general. The modern statement appears, for example, in [3, Conjecture 1.1] and [4, Conjecture 1].

Feder, Hell and Subi [2, Section 6] defined four-graphs, meaning plane quartic graphs with triangular and quadrangular faces only. Their closing question asks whether all four-graphs have a distance-two 9-coloring. They also exhibit a four-graph requiring nine colors. Their classification of the four-graphs admitting a distance-two 5-coloring is not an upper bound on all four-graphs.

**Theorem 1.** Let \(G\) be a finite simple connected bridgeless plane graph of maximum degree at most four, in which every face boundary walk has length three or four. Then
\[
\operatorname{ch}(G^2)\leq 11.
\]
Here \(\operatorname{ch}\) is the list chromatic number.

In particular, every four-graph satisfies \(\chi(G^2)\leq\operatorname{ch}(G^2)\leq11\). Indeed a simple connected 4-regular graph is bridgeless: all its edge cuts have even size by summing degrees on a shore. Thus the theorem includes all simple connected four-graphs, with no additional assumption of 3-connectivity. It also covers graphs of lower and mixed degrees under the stated face-length and bridgelessness hypotheses. If a graph is a disjoint union of such connected components, the same bound follows by coloring one component at a time.

Bousquet, Deschamps, De Meyer and Pierron [3, Theorem 1.2 in the author preprint] proved the upper bound 12 for ordinary square coloring of all planar graphs of maximum degree four. Liu, Xu and Zhang [5, Section 1] still identify 12 as the best unrestricted upper bound when \(\Delta=4\); their new results allow certain color classes to be merely independent in \(G\) rather than in \(G^2\). Similarly, the 9-color relaxation of [4] is not a proper coloring of \(G^2\). The triangle-free 11-list theorem of La and Štorgel [6, Theorem 3] is a different class, as is the 10-color theorem of Al Hajjar [7, Theorem 2.1], which requires that degree-four vertices be pairwise nonadjacent. Every connected four-graph has triangular faces and every vertex has degree four, so these latter restrictions do not contain even the named subclass of our theorem. In particular the triangle-free portion of the theorem overlaps the known result [6] and is not claimed as a new upper bound there. The theorem here is limited to the stated face lengths and bridgeless graphs; it does not improve the unrestricted maximum-degree-four bound.

## 2. Counting the distinct endpoints of short walks

Write \(H=G^2\), \(d_H(v)=|N_H(v)|\), \(d(v)=d_G(v)\), and let \(t(v)\) be the number of triangular faces incident with \(v\). For a simple bridgeless plane graph, a facial walk of length three or four is a simple cycle. Indeed, a repeated vertex would split such a walk into shorter closed walks, at least one of length at most two; the only possible length-two closed walk in a simple graph retraces an edge, which would be a bridge if both its sides belonged to that face. Consequently the faces incident with any vertex of the graph in Theorem 1 are simple cycles. The one-vertex graph, if considered, has a trivially colorable square; otherwise a connected bridgeless graph has minimum degree at least two.

**Lemma 2 (local endpoint count).** For a graph satisfying the hypotheses of Theorem 1, we have:

* \(d_H(v)\leq12\) for every \(v\);
* \(d_H(v)\leq9\) if \(d(v)\leq3\);
* \(d_H(v)\leq11\) if \(d(v)=4\) and \(v\) has a neighbor of degree at most three.

Moreover, if every vertex of \(G\) has degree four, then
\[
d_H(v)\leq12-t(v). \tag{1}
\]

**Proof.** If \(d(v)\leq2\), counting walks of length one or two without an immediate return gives \(d_H(v)\leq4d(v)\leq8\). We can henceforth take \(d=d(v)\in\{3,4\}\). List the neighbors of \(v\) in cyclic order as \(x_1,\ldots,x_d\), with subscripts modulo \(d\). There are exactly \(\sum_{i=1}^d d(x_i)\) occurrences of endpoints of walks: the \(d\) walks \(vx_i\) and the walks \(vx_iw\) where \(w\neq v\) is a neighbor of \(x_i\). Several occurrences can have the same endpoint \(w\neq v\).

For a fixed endpoint \(w\), represent its occurrences by a subset of the \(d\) positions. If \(w=x_i\), the direct occurrence \(vx_i\) occupies position \(i\). If \(w\neq x_i\), position \(i\) is occupied exactly when the walk \(vx_iw\) exists. At position \(i\) there is at most one occurrence of a given endpoint. In particular the direct occurrence at \(w=x_i\) cannot coexist with a length-two occurrence through \(x_i\), since there are no loops.

Join certain pairs of consecutive occupied positions; call these links of the occurrence graph for \(w\).

* A triangular face \(v x_i x_{i+1}\) supplies two links. In the graph for endpoint \(x_i\) it links the direct occurrence to the walk through \(x_{i+1}\); in the graph for endpoint \(x_{i+1}\) it links the direct occurrence to the walk through \(x_i\).
* A quadrangular face \(v x_i w x_{i+1}\) supplies one link, in the occurrence graph for its opposite vertex \(w\).

The resulting graph for any endpoint is a subgraph of the cyclic graph \(C_d\) on the \(d\) positions. For \(d\in\{3,4\}\) the different face sectors provide distinct possible links for a fixed endpoint. If a non-direct position \(i\) is incident with two links for one endpoint \(w\), both faces on the two sides of the edge \(vx_i\) continue from \(x_i\) along \(x_iw\). In the cyclic order of edges at \(x_i\), the edges \(x_iv\) and \(x_iw\) are then consecutive on both sides, forcing \(d(x_i)=2\).

Let \(c(v)\) be the number of endpoints whose occurrence graph contains a cycle. Such a cycle must be the full \(C_d\), so every position is occupied, and at least \(d-1\) positions are non-direct. All those non-direct positions have intermediary of degree two by the previous paragraph. There cannot be full cycles for two distinct endpoints \(w,w'\): each has at most one direct position, so the two cycles share at least \(d-2\geq1\) non-direct positions. Such a shared intermediary of degree two, already adjacent to \(v\), has exactly one other neighbor, forcing \(w=w'\). Thus \(c(v)\in\{0,1\}\); if \(c(v)=1\), at least \(d-1\) neighbors of \(v\) have degree two.

If an endpoint occurs \(p_w>0\) times, its occurrence graph has at most \(p_w-1\) links unless it contains a cycle, in which case it has exactly \(p_w\) links. The sum of the numbers of links over the endpoints is exactly \(2t(v)+(d-t(v))=d+t(v)\), one per specified face sector for a quadrangle and two for a triangle. Counting the possible excess of occurrences over distinct endpoints gives
\[
\begin{aligned}
\sum_{i=1}^d d(x_i)-d_H(v)
   &=\sum_{w\in N_H(v)}(p_w-1)\\
   &\ge d+t(v)-c(v),
\end{aligned}
\]
so
\[
d_H(v)\leq3d-t(v)-\sum_{i=1}^d(4-d(x_i))+c(v). \tag{1a}
\]
When \(c(v)=0\) this is at most \(3d-t(v)\), and if \(v\) has a neighbor of degree at most three then the sum of degree deficits is at least one. When \(c(v)=1\), the sum of degree deficits is at least \(2(d-1)\), and (1a) is at most \(3d-t(v)-2(d-1)+1\), hence at most \(3d-1\). In particular the possible extra cycle is more than absorbed by the degree deficits. These observations prove all three local bounds.

In the 4-regular case there can be no cycle (all non-direct intermediaries have degree four), \(\sum_i d(x_i)=16\), and (1a) reduces to (1). \(\square\)

We will use the equality information in the 4-regular case. If \(G\) is 4-regular, \(t(v)=1\), and \(d_H(v)=11\), then for every endpoint with \(p_w>0\), its occurrence graph has exactly \(p_w-1\) links and hence is connected. A direct position has at most one link, since such a link must come from a triangular face incident with \(v\), and there is only one. A non-direct position has at most one link because its intermediary has degree four. Consequently every nonempty occurrence graph consists of either one vertex or one edge. Any repeated endpoint occurs exactly twice, and the two occurrences must be joined by the link supplied by the appropriate intervening face. We refer below to this as the equality rule.

## 3. A minimal induced obstruction

Fix arbitrary lists of at least 11 colors. Suppose \(H\) has no coloring from those lists, and take a nonempty inclusion-minimal set \(S\subseteq V(H)\) for which \(H[S]\) is not colorable from the restricted lists. Then
\[
d_{H[S]}(v)\geq11 \quad (v\in S), \tag{2}
\]
since otherwise a coloring of \(H[S\setminus\{v\}]\) could be extended to \(v\). By Lemma 2 every vertex of \(H\) has degree at most 12.

**Lemma 3 (propagation).** Two adjacent vertices of \(G\) cannot both be outside \(S\).

**Proof.** Suppose \(xy\in E(G)\) with \(x,y\notin S\). Any vertex \(z\notin\{x,y\}\) adjacent in \(G\) to either \(x\) or \(y\) has both \(x\) and \(y\) as neighbors in \(H\). If \(z\in S\) its degree in \(H[S]\) would be at most \(12-2=10\), contradicting (2). Thus each newly excluded neighbor is joined by a \(G\)-edge to an already excluded vertex. Repeating the same implication along paths in connected \(G\) puts every vertex outside \(S\), a contradiction. \(\square\)

First we show that \(G\) must be 4-regular. If \(d(v)\leq3\) for some vertex \(v\), then \(d_H(v)\leq9\) by Lemma 2, so \(v\notin S\) by (2). Take any original neighbor \(u\) of \(v\); such a neighbor exists because the graph is nontrivial and connected. If \(d(u)\leq3\) then \(d_H(u)\leq9\), and \(u\notin S\). Otherwise \(d(u)=4\) and \(u\) has its low-degree neighbor \(v\); Lemma 2 gives \(d_H(u)\leq11\). Since it loses the neighbor \(v\) in \(H[S]\), it must again be outside \(S\). We have found an adjacent excluded pair, contrary to Lemma 3. Therefore every vertex of \(G\) has degree four.

In this remaining case there is at least one triangular face: writing \(n=|V(G)|\), Euler's formula gives \(|E(G)|=2n\) and \(|F(G)|=n+2\). Counting lengths yields \(3f_3+4f_4=4n\) and \(f_3+f_4=n+2\), so \(f_3=8\).

Choose a triangular face \(T\), and also use \(T\) for its three vertices. By (1) each of its vertices has \(H\)-degree at most 11. If one of these vertices were outside \(S\), each of the other two would lose at least one \(H\)-neighbor and hence also be outside \(S\) by (2). This would contradict Lemma 3. Therefore all three vertices are in \(S\) and necessarily
\[
d_H(v)=11,\qquad t(v)=1\qquad(v\in T). \tag{3}
\]
Each of their entire \(H\)-neighborhoods is in \(S\), because their degree in \(H[S]\) must be at least 11. In particular all their original neighbors are in \(S\).

## 4. The six neighbors of a triangular face

Write \(T=\{a,b,c\}\). Each vertex \(i\in T\) has two neighbors outside \(T\), forming a set \(U_i\); put \(U=U_a\cup U_b\cup U_c\). We first determine the configuration forced by (3).

**Lemma 4.** The sets \(U_a,U_b,U_c\) are disjoint, \(|U|=6\), and:

1. \(G[U]\) consists of exactly three disjoint edges, one joining the exterior neighbors on either side of each edge of \(T\) in its neighboring quadrangular face.
2. Each vertex of \(T\) is adjacent in \(H\) to all of \(U\).
3. \(H[U]\) contains a six-cycle and is not a complete graph.

**Proof of parts 1 and 2.** If an exterior vertex \(w\) were adjacent in \(G\) to two different vertices of \(T\), say \(a,b\), then the length-two walks from \(c\) via \(a,b\) to \(w\) give two distinct occurrences of endpoint \(w\). Positions \(a,b\) at \(c\) have the intervening face \(T\), which supplies no link for this exterior endpoint. This contradicts the equality rule at \(c\). Hence the six outside neighbors are distinct.

Every edge of \(T\) has a quadrangular face on its other side, since each of its endpoints lies on just one triangular face. For instance the face on the other side of \(ab\) has form
\[
a b u_b u_a
\]
where \(u_a\in U_a\), \(u_b\in U_b\). The other two such faces have the analogous form. The quadrangle on \(ab\) uses one exterior edge at \(a\) and one at \(b\); the quadrangle on \(ac\) uses the other exterior edge at \(a\), by the cyclic order. The three opposite edges therefore form a matching on all six vertices in \(U\).

There are no other edges in \(G[U]\). An edge \(xy\) between the two exterior neighbors of the same vertex \(a\) would give an additional triangular circuit \(axy\). At \(a\) the direct occurrence of \(x\) and the occurrence via \(y\) have no link from the unique triangular face \(T\); the equality rule rules out the edge. Now take \(x\in U_a,y\in U_b\) with \(xy\in E(G)\). At \(a\) the endpoint \(y\) is reached both via \(b\) and via \(x\). The equality rule forces a face link joining those two occurrences, which must be the quadrangular face \(abyx\). Thus \(xy\) is exactly the already specified matching edge. This argument applies to each pair of different base vertices. This proves part 1.

Any vertex of \(T\) is at distance at most two from each exterior neighbor of any vertex in \(T\); part 2 follows. \(\square\)

For part 3, the matching edges of \(G[U]\), together with the three edges joining the two vertices in each \(U_i\) in \(H\), form an alternating six-cycle \(C\). We show that \(H[U]\) has a drawing with all six vertices on the boundary of one disk and every edge drawn in that disk with at most one crossing.

On the sphere, the triangular face \(T\) and its three neighboring quadrangular faces across its three edges form a closed disk. Indeed, all six exterior vertices are distinct, and the four distinct faces have interior-disjoint closures except for the prescribed common edges and vertices. Its boundary is a simple nine-cycle: three of its edges are the matching edges on \(U\); the other edges form three paths of length two with middle vertices \(a,b,c\), respectively. Replace each path by a single boundary curve joining its two exterior endpoints. These six boundary curves represent the edges of \(C\). All original edges from \(U\) not belonging to the matching or the three boundary paths lie on the exterior side of the disk, because the triangular face and each adjoining quadrangle occupy the stated sectors. There are no additional edges at vertices of \(T\). The exterior is itself a disk on the sphere.

All remaining edges of \(H[U]\) can be represented by length-two walks through vertices outside \(T\cup U\). A walk through \(T\) gives a boundary pair in \(U_i\); a walk through \(U\) cannot join two distinct vertices of \(U\), since \(G[U]\) is a matching. For each vertex \(z\) outside \(T\cup U\), retain its edges to \(U\) and ignore all other edges. Its at most four neighbors in \(U\) can be joined pairwise by drawing a clique in a small disk around \(z\), with parallel tracks along the incident edge corridors to those neighbors. For up to three neighbors the clique is drawn without crossing; for four neighbors draw the perimeter edges and the two crossing diagonals in the disk. The disks and the corridors of different edges of the original plane graph can be chosen disjoint except for their common endpoint neighborhoods. At vertices of \(U\), tracks converge to that boundary vertex without additional crossings. Each resulting edge has at most one crossing, confined to its own witness disk. If an edge is supplied more than once, retain just one copy, retaining the boundary copy of any edge of \(C\). Deleting duplicate copies cannot increase the number of crossings. Thus the asserted disk drawing of \(H[U]\) exists.

This drawing cannot be a drawing of \(K_6\). Number the six boundary vertices \(1,2,\ldots,6\) in cyclic order. The chord joining 1 to 4 separates the two intervening boundary vertices 2,3 from the intervening vertices 5,6 on the other side. Any arc inside the disk between a vertex of \(\{2,3\}\) and a vertex of \(\{5,6\}\) must intersect that chord in its interior by the Jordan curve theorem. In \(K_6\) there are four such edges, none sharing endpoints with the chord. The drawing constructed above has crossings only between pairs of edges and at most one crossing per edge; this is impossible for the chord \(1\text{--}4\). Therefore \(H[U]\neq K_6\), proving part 3. \(\square\)

## 5. A list extension on the triangle and its six neighbors

We use a small elementary fact that does not require enumerating the possible graphs.

**Lemma 5.** Suppose a graph \(J\) on six vertices contains a six-cycle and is not complete. Either \(J\) is precisely the cycle, or some distinct nonadjacent vertices \(u,v\) of \(J\) satisfy \(d_J(u)+d_J(v)\geq5\).

**Proof.** Every vertex has degree at least two. If the desired pair does not exist, any vertex of degree at least three must be adjacent to every other vertex. If such a universal vertex exists, its three nonneighbors along the underlying six-cycle obtain an extra edge beyond the cycle, and hence are also universal. There are then at least four universal vertices, so every remaining vertex has degree at least four and is universal as well. This would make \(J\) complete. Hence all vertices have degree two and \(J\) is the six-cycle. \(\square\)

Now all nine vertices of \(D=T\cup U\) belong to \(S\). By the minimality of \(S\), color \(H[S\setminus D]\) from the prescribed lists (the empty graph has the empty coloring). For \(v\in D\), let \(L'(v)\) be its list with all colors used by its already colored \(H\)-neighbors removed. Put \(J=H[U]\). By (3) and Lemma 4, each vertex of \(T\) has exactly eight \(H\)-neighbors in \(D\); each vertex of \(U\) has exactly \(3+d_J(v)\) such neighbors. Using the degree bound (1) and (3) gives
\[
|L'(t)|\ge 11-(11-8)=8\quad(t\in T),
\qquad
|L'(u)|\ge 11-(12-(3+d_J(u)))=d_J(u)+2\quad(u\in U). \tag{4}
\]

We color \(U\) first. Without any additional requirements this is possible greedily from the lists in (4). If a vertex \(t\) in \(T\) has \(|L'(t)|\geq9\), this suffices: coloring the six vertices of \(U\) leaves at least three colors at that \(t\) and at least two at each of the others.

It remains to handle the case \(|L'(t)|=8\) at every vertex of \(T\). Fix one vertex \(t_0\in T\). We choose at most two initial colors on \(U\) so that the six vertices of \(U\) will use at most five distinct colors in \(L'(t_0)\).

If Lemma 5 supplies a nonadjacent pair \(u,v\) with degree sum at least five, then by (4),
\[
|L'(u)|+|L'(v)|\ge d_J(u)+d_J(v)+4\ge9.
\]
If either list contains a color outside \(L'(t_0)\), use such a color there. Otherwise both lists are contained in the eight-color list \(L'(t_0)\), so they have a common color. Use a common color at both vertices; they are nonadjacent in \(J\).

In the remaining case \(J\) is the six-cycle. It has an independent set of size three (the alternate vertices). Each of these three lists has size at least four by (4). If any contains a color outside \(L'(t_0)\), use it; otherwise their total size is at least 12, so two have a common color in the eight-element set \(L'(t_0)\). Use a common color on that nonadjacent pair.

In all cases the initial choices are proper on their chosen vertices. Extend to the rest of \(U\) greedily: at any uncolored vertex the original list in (4) has size at least \(d_J(u)+2\), and already colored neighbors can forbid at most \(d_J(u)\) colors in total. The designated saving remains regardless of subsequent choices. Consequently \(t_0\) has at least \(8-5=3\) colors left, and the other two vertices of \(T\) each have at least \(8-6=2\). This also holds in the earlier case with an initial list of size at least nine at a triangle vertex.

The remaining three vertices form a clique. Their three available lists satisfy Hall's condition: every singleton has a nonempty list, every pair has union of size at least two, and the union of all three contains at least three colors. We can give them distinct available colors. This extends the coloring of \(H[S\setminus D]\) to all of \(H[S]\), which contradicts minimality. Theorem 1 follows. \(\square\)

## 6. Scope and accompanying checks

The class is infinite even among polyhedral examples. For every integer \(m\ge1\), subdivide each of the six faces of a cube into an \(m\)-by-\(m\) quadrangular grid, identifying the grid subdivisions along cube edges. The resulting cell decomposition of the sphere has a simple connected dual graph: any two different small squares share at most one edge, and each small square has four different neighbors. Every mesh vertex is incident with four small squares except for the eight original cube corners, which are incident with three. Its dual is therefore a four-graph with \(6m^2\) vertices, eight triangular faces and only quadrangular remaining faces. The theorem applies to the entire family, not only to such symmetric examples.

The accompanying standard-library Python program tests the local combinatorial facts used above: occurrence-position forests and equality in the regular case, the absorbed cycle correction for feasible low-degree patterns, the six-vertex degree-sum dichotomy, alternating chords, and the explicit list-extension algorithm on a collection of generated lists. It also constructs both cube-grid meshes and their duals and checks their degree bounds, the duals' equality configurations and facial incidence counts, and a few small exceptional graphs with degree-two intermediaries. These finite checks are auxiliary regression tests. The proof of the theorem is the argument in Sections 2–5 and does not depend on enumerating plane graphs or on random sampling. The example family is infinite by its construction, not by extrapolation from the tests.

The 9-color question posed by Feder, Hell and Subi remains unanswered by the theorem. No claim is made about the optimal list bound for these classes, or about all planar graphs of maximum degree four. The mixed-degree proof relies on the stated bridgelessness and face-length hypotheses; in particular no general result for graphs with bridges is asserted. In a general such graph a face of length five or more may provide none of the short-walk links used in (1); the global degree bound and the propagation argument are therefore not available directly.

## References

[1] G. Wegner, *Graphs with given diameter and a coloring problem*, Technical Report, University of Dortmund, 1977. [Repository metadata](https://doi.org/10.17877/DE290R-16496). The original report is identified by the references in [2–4]; its full text was not accessible in our direct lookup. The exact conjecture used here is stated in those later sources.

[2] T. Feder, P. Hell, C. Subi, *Distance-two colourings of Barnette graphs*, European Journal of Combinatorics 91 (2021), 103210 (online 2020). [DOI](https://doi.org/10.1016/j.ejc.2020.103210); [author manuscript](https://theory.stanford.edu/~tomas/disttwo.pdf), Section 6, especially the definition on printed p. 13 and the closing question and Figure 11 on pp. 15–16.

[3] N. Bousquet, Q. Deschamps, L. De Meyer, T. Pierron, *Square Coloring Planar Graphs with Automatic Discharging*, SIAM Journal on Discrete Mathematics 38 (2024), 504–528. [DOI](https://doi.org/10.1137/22M1492623); [arXiv:2204.05791v1](https://arxiv.org/pdf/2204.05791v1), Conjecture 1.1 and Theorem 1.2.

[4] E.-K. Cho, I. Choi, B. Lidický, *Relaxation of Wegner's planar graph conjecture for maximum degree 4*, Discrete Applied Mathematics 358 (2024), 254–261. [DOI](https://doi.org/10.1016/j.dam.2024.07.011); [arXiv:2212.10643v1](https://arxiv.org/pdf/2212.10643v1), Conjecture 1 and the relaxed coloring statement.

[5] X. Liu, Z. Xu, X. Zhang, *Between proper and square colorings of planar graphs with maximum degree at most four*, 2026. [arXiv:2604.01126v1](https://arxiv.org/html/2604.01126v1), Section 1 and Theorems 1.1–1.2.

[6] H. La, K. Štorgel, *2-distance, injective, and exact square list-coloring of planar graphs with maximum degree 4*, Discrete Mathematics 346 (2023), 113405. [DOI](https://doi.org/10.1016/j.disc.2023.113405); [arXiv:2205.07968v1](https://arxiv.org/pdf/2205.07968v1), Theorem 3.

[7] S. Al Hajjar, *2-Distance Coloring of 4-Irregular Planar Graphs*, 2026. [arXiv:2608.23590v1](https://arxiv.org/pdf/2608.23590v1), definition of 4-irregularity and Theorem 2.1.
