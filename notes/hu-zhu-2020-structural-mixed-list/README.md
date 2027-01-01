---
title: "Two structural criteria for Hu--Zhu mixed list coloring"
date: "2 January 2027"
---

**Status.** An internally checked research note, not a refereed publication. We give two sufficient conditions for Hu--Zhu's mixed-list conjecture on triangle-free planar graphs. Both allow three-list vertices to induce arbitrarily many closely spaced matching edges; one also applies to considerably more general induced bipartite sets. We do not prove the unrestricted conjecture.

# 1. The question and notation

All graphs are finite, simple and undirected. Let $G$ be a triangle-free planar graph and let $X\subseteq V(G)$. Put

$$f(v)=\begin{cases}3,&v\in X,\\4,&v\notin X.\end{cases}$$

An $f$-list assignment is a choice of a set $L(v)$ with $|L(v)|=f(v)$ for every vertex $v$; allowing larger sets is equivalent for the colorability guarantees here, by taking subsets. A proper $L$-coloring chooses one color from each list, assigning different colors to adjacent vertices.

Hu and Zhu [1, Conjecture 1] ask whether every such assignment permits a proper list coloring whenever the induced graph $G[X]$ is bipartite. In the corrected version of their paper, [1, Theorem 2] proves this when $X$ is independent. The original journal article appeared in 2020 (online in November 2019); the revised arXiv version v3 of March 2024 gives the corrected proof and is the version used below. Hartke, Li, Pappe, Soufan, Tian and Xiang [2, Definition 3 and Theorem 4] report the result when $G[X]$ consists of vertices and edges, with host-graph distance at least 15 between every pair of distinct components of which at least one is an edge. They explicitly ask about paths of arbitrary length, even cycles and an unrestricted union of matching edges and isolated vertices in [2, Section 5].

Our first result permits removing a bipartite region, using its available outdegree capacities to extend a coloring of the remainder. The second derives a contradiction from a degree-tight component of a minimal counterexample. Neither requires separation between the components of $G[X]$.

# 2. A known boundary consequence

We record precisely the old result that we need, not as a new theorem.

**Boundary consequence of [1, Theorem 3].** Suppose a triangle-free plane graph $H$ has lists of size three or four, and every edge joining two three-list vertices has at least one endpoint on the boundary of the same face. Then $H$ is list-colorable.

For clarity, in a connected component use the specified face as the outer face (one can first regard the embedding as on the sphere). The three-list vertices *strictly inside* the boundary induce an independent graph. If the component is isolated, color it directly; otherwise choose any vertex on its outer boundary and replace its list by a singleton taken from that list. Apply [1, corrected v3, Definitions 1 and 2 and Theorem 3] with the designated path $P$ consisting of this one vertex. Interior lists have sizes three or four, and the interior three-list vertices are independent. All other boundary lists have sizes three or four. Thus there is no bad edge or bad four-cycle (those require a two-element list), and the bad-vertex conditions require at least three vertices in $P$. The target is valid. With a singleton $P$, the graph $H-E(P)$ of that theorem is just $H$, so we obtain a proper coloring. Applying this componentwise gives the stated consequence, with the inherited corresponding face of each component or any face meeting its required edges. This argument also explains why a single edge among the three-list vertices, or all such edges met by a common face, is already covered by the corrected Hu--Zhu result. It is not an advance claimed here.

# 3. Removal and extension of bipartite patches

For a set $S\subseteq V(G)$ and $v\in S$, let $d_{\mathrm{out}}(v)=|N_G(v)\setminus S|$. Define its integer outdegree capacity by

$$c(v)=f(v)-1-d_{\mathrm{out}}(v).$$

For a vertex set $W$ we abbreviate $e_G(W)=|E(G[W])|$.

**Theorem 1 (bipartite-patch criterion).** Suppose there is a set $S\subseteq V(G)$, not necessarily connected, with the following properties.

1. $G[S]$ is bipartite.
2. Every $v\in S$ has $c(v)\geq0$, and for every $W\subseteq S$,

   $$e_G(W)\leq\sum_{v\in W}c(v).$$
3. In each connected component of $G-S$ there is a plane embedding and a face meeting (at an endpoint) every edge having both endpoints in $X\setminus S$.

Then every $f$-list assignment of $G$ admits a proper coloring. In particular, condition 3 holds if $G[X\setminus S]$ is independent. It also holds if $S$ is nonempty and connected in a fixed plane embedding and every edge of $G[X\setminus S]$ has an endpoint neighboring $S$.

The statement applies, in particular, under the conjecture's assumption that $G[X]$ is bipartite. The sufficient conditions here do not require $S$ to avoid $X$, or require the components of $G[S]$ or $G[X]$ to be far apart.

**Proof.** First color $G-S$ using the boundary consequence in Section 2, or directly [1, Theorem 2] in the independent-set subcase. If $G-S$ is empty, no first coloring is needed. Delete, from the list of each $v\in S$, the colors used on its neighbors in $G-S$. Denote the remaining list by $L'(v)$. There are at most $d_{\mathrm{out}}(v)$ deleted colors, so

$$|L'(v)|\geq f(v)-d_{\mathrm{out}}(v)=c(v)+1.$$

We need an orientation of $G[S]$ with outdegree at most $c(v)$ at $v$. The capacity inequality is precisely a sufficient matching condition for such an orientation. For each vertex $v\in S$ take $c(v)$ distinguishable slots, and make a bipartite incidence graph whose left vertices are the edges of $G[S]$ and whose right vertices are these slots. A left vertex corresponding to an edge is adjacent to all slots at either endpoint. For a set $F$ of left vertices, let $W$ be the set of their endpoints. Its neighborhood contains exactly $\sum_{v\in W}c(v)$ slots. By condition 2, this number is at least $e_G(W)$, which in turn is at least $|F|$. Hall's marriage theorem therefore gives a matching saturating the left side. Orient each edge outward from the endpoint whose slot it receives. This meets all of the capacities. Conversely, any such orientation gives condition 2 by counting the tails of edges internal to $W$; we use only the sufficient direction.

Now apply Alon--Tarsi's orientation theorem [3, Theorem 1.1]. In the oriented bipartite graph $G[S]$, every Eulerian directed subgraph has even edge count. For example, because its indegree and outdegree agree at every vertex, summing these degrees over one part shows that the number of arcs leaving that part equals the number entering it; their sum is the entire number of arcs. The empty subgraph is an even Eulerian subgraph. Thus the number of even Eulerian subgraphs is positive and the number of odd ones is zero. The Alon--Tarsi criterion, with lists of size at least the outdegree plus one, gives a proper $L'$-coloring of the patch. By construction it combines with the first coloring to give a proper $L$-coloring of $G$.

It remains to justify the final geometric sufficient condition. Fix a component $H$ of $G-S$ in the original embedding. The connected drawing of $G[S]$ lies in a single face of the drawing of $H$, since it is disjoint from $H$. Any edge joining a vertex of $S$ to a vertex of $H$ approaches that vertex through this same face; in particular each such endpoint in $H$ is on the boundary of this face. If every remaining $X$-edge has at least one endpoint neighboring $S$, that face meets every required edge in $H$. Apply this to each component. This reasoning works for faces with repeated vertices on their boundary and does not assert that all components of $G-S$ are connected to one another. $\square$

**Corollary 2 (degree-bounded cyclic patch).** In Theorem 1, condition 2 follows if $S$ is connected, $G[S]$ is bipartite and contains a cycle, and $d_G(v)\leq f(v)$ for every $v\in S$. More generally it follows when every component of $G[S]$ contains a cycle and the same degree bounds hold.

Indeed, orient one cycle in each connected component cyclically. Attach the other vertices by trees rooted at the cycle vertices (choose a spanning forest directed outward from the cycle), orienting each tree edge away from its root. Every vertex has an incoming edge. Orient all remaining edges arbitrarily. The resulting outdegree is at most $d_{G[S]}(v)-1$, which is at most $f(v)-1-d_{\mathrm{out}}(v)=c(v)$. The inequality and nonnegativity in condition 2 follow. This uses only the elementary fact that each component has a cycle; it includes even-cycle patches in which all vertices are degree-tight. A connected induced bipartite component with a cycle is also a degree-choosable graph by the old degree-choosability theorem used below.

# 4. An independent criterion using degree-tight components

Write

$$B=\{v\in V(G):d_G(v)>f(v)\}.$$

The defining threshold is *relative to the list size*: vertices of degree four belong to $B$ if they are in $X$, but not if they are outside $X$. We impose a restriction on the number of neighbors in this set, not a bound on its cardinality or on the maximum degree of $G$.

**Theorem 3 (one larger-degree neighbor).** Assume that $G[X]$ is bipartite and, for each $y\in V(G)\setminus X$, the induced graph $G[X\cup\{y\}]$ is bipartite. Assume also that every vertex of $G$ has at most one neighbor in $B$. Then every $f$-list assignment of $G$ permits a proper coloring.

The bipartiteness assumptions together are equivalent to forbidding any odd cycle with at most one vertex outside $X$ (equivalently any induced odd cycle of that type). In particular they are stronger than requiring just $G[X]$ bipartite. The additional neighbor restriction is needed in the proof; this is not a theorem for the unrestricted Hu--Zhu class.

**Proof.** Suppose some $f$-list assignment has no proper coloring, and choose a vertex-minimal induced subgraph $H$ of $G$ with no coloring from the restricted lists. Thus every proper induced subgraph of $H$ can be colored. For every vertex $v\in V(H)$,

$$d_H(v)\geq f(v),$$

since otherwise a coloring of $H-v$ could be extended to $v$: its neighbors would use fewer colors than the size of its list.

Put $A_H=\{v\in V(H):d_H(v)=f(v)\}$ and $B_H=V(H)\setminus A_H$. Since $H$ is an induced subgraph of $G$ and $d_H(v)\leq d_G(v)$, we have $B_H\subseteq B$. In particular every vertex in $H$ has at most one $B_H$-neighbor.

The set $A_H$ is nonempty. In fact every nonempty finite simple triangle-free planar graph has a vertex of degree at most three, by Euler's planar edge bound (with the graphs of order at most two immediate). In $H$ every vertex has degree at least its list size, and every list size is at least three. A degree-at-most-three vertex in $H$ must therefore be a degree-three vertex in $X$, tight for its list.

For every $v\in A_H$ we have

$$d_{H[A_H]}(v)\geq d_H(v)-1=f(v)-1\geq2.$$

Moreover, every connected component $K$ of $H[A_H]$ must be a Gallai tree, that is, a connected graph each of whose blocks is a complete graph or an odd cycle. This is the classical degree-choosability characterization of Erdős, Rubin and Taylor and, independently, Borodin [4]. To apply it, suppose $K$ is not a Gallai tree. Color the proper induced subgraph $H-V(K)$, or the empty graph if $K=H$. The remaining list at a vertex $v$ of $K$ has size at least

$$f(v)-|N_H(v)\setminus V(K)|=d_K(v),$$

using degree-tightness. A connected graph that is not a Gallai tree is colorable from any lists of size at least its vertex degrees. Thus one can extend the coloring over $K$, contradicting the choice of $H$. This proves the Gallai-tree assertion.

Choose one component $K$ of $H[A_H]$. It has minimum degree at least two. As $K$ is triangle-free, its Gallai blocks are edges or odd cycles of length at least five. If $K$ consists of one block, it is an odd cycle (the edge and singleton possibilities violate the minimum-degree condition). Otherwise the block-cut tree of $K$ has a leaf block, which contains exactly one cut vertex of $K$. That block also cannot be an edge: its other vertex would have degree one in $K$. Thus there is an odd cycle block $C$ with at most one cut vertex of $K$.

Every vertex of $C$ other than that possible cut vertex has exactly two neighbors in $K$. Because $K$ is a component of $H[A_H]$, it also has exactly two neighbors in $A_H$. It has at most one neighbor in $B_H$, hence $d_H(v)\leq3$. By tightness and $f(v)\geq 3$, this implies $d_H(v)=f(v)=3$, and therefore $v\in X$.

Consequently this odd cycle $C$ of $G$ has all its vertices in $X$ except possibly its unique cut vertex in $K$. If it has no outside vertex, it contradicts the bipartiteness of $G[X]$; if it has one outside vertex $y$, it contradicts that of $G[X\cup\{y\}]$. Both cases are impossible. Thus no minimal counterexample $H$ exists. $\square$

**Corollary 4 (complete bipartite components).** Suppose every nontrivial connected component of $G[X]$ is complete bipartite, and every vertex of $G$ has at most one neighbor in $B=\{v:d_G(v)>f(v)\}$. Then $G$ is $f$-choosable. This covers, in particular, an arbitrary number of matching edges and isolated vertices in $G[X]$, without a distance condition between them.

To see this, fix $y\notin X$. For a nontrivial complete bipartite component of $G[X]$, the vertex $y$ cannot have neighbors in both sides: those two neighbors would be adjacent and form a triangle with $y$. A singleton component is immediate. One may independently interchange the two sides of each component so that all neighbors of $y$ lie on the same side of the resulting bipartition of $G[X]$; placing $y$ on the other side yields a bipartition of $G[X\cup\{y\}]$. Thus Theorem 3 applies. The same corollary can be phrased as the case of an induced-$P_4$-free bipartite graph $G[X]$: each connected bipartite graph without an induced four-vertex path is complete bipartite. Indeed if opposite-side vertices of such a connected graph were nonadjacent, a shortest path between them would have length at least three, and its first four vertices would induce a four-vertex path.

Theorem 3 is not limited to complete bipartite components. For example, it allows a path or an even cycle in $G[X]$ whenever every outside vertex sees at most one bipartition side in each component. The parts for different components may be interchanged independently for each outside vertex; there is no requirement that a single bipartition works with all of those vertices added at once.

# 5. Unbounded examples and their scope

We give examples to show that the criteria permit nearby three-list edges on squares and need not be limited to the old common-face condition. In the examples, a face "meets" an $X$-edge if it contains an endpoint, the weaker boundary condition of Section 2. Whitney's uniqueness theorem for the sphere embedding of a simple 3-connected planar graph [5] is used only to exclude changing the embedding to make all of the $X$-edges cofacial.

## 5.1. A cyclic patch with a non-3-choosable host

Let $m\geq2$ and $\ell=6m$. Begin with the cylindrical grid $T=C_\ell\square P_3$: three concentric $\ell$-cycles, called rows 0, 1 and 2, with corresponding vertices joined between adjacent rows. It is a simple planar bipartite graph. In row 1, choose $X$ to consist of the endpoints of the edges joining columns $3i$ and $3i+1$, for $0\leq i<2m$, with indices taken modulo $\ell$. The induced graph $T[X]$ consists exactly of $2m$ matching edges. Consecutive selected edges are at distance two along their row. Each of their endpoints is in a square, and is adjacent to row 0. Let $S$ be the entire row 0.

To make a non-3-choosable host, take a disjoint connected triangle-free planar graph $Q$ that is not 3-choosable. Such a graph exists by Voigt [6]; one can also take a non-3-choosable connected component of the 97-vertex example constructed by Glebov, Kostochka and Tashkinov [7]. No particular list assignment or reconstruction of that example is needed. Choose a plane embedding of $Q$ and a face with at least four distinct boundary vertices. Such a face exists: $Q$ is connected and is not a forest, so it has a nonbridge edge whose incident faces are distinct; a facial walk containing this edge contains a cycle, since it uses the nonbridge edge once and a closed walk in a forest uses each edge an even number of times. Triangle-freeness then gives at least four distinct vertices.

Draw the grid in that face and join four distinct boundary vertices of $Q$, in their cyclic boundary order, to four distinct vertices of row 2 in corresponding cyclic order by four disjoint spokes. More explicitly, take a small regular neighborhood of the embedded connected graph $Q$ and use the boundary curve in the chosen face; this has the occurrences of its boundary vertices in facial order. Select one occurrence of each of the four distinct vertices, use small disjoint arcs from them to the curve, and route the four spokes across the annulus between that curve and the outer ring of the grid in the same order. No crossings are introduced, even if the original face has a nonsimple boundary walk. The spokes form a matching between the disjoint graphs $Q$ and $T$; they cannot form a triangle with internal edges, since a triangle containing cross edges would require two of them with a common endpoint. Denote the resulting connected triangle-free planar graph by $G$. The only vertices in $X$ are the specified middle-row vertices.

The set $S$ induces an even cycle, and every vertex of $S$ has degree three in $G$ and list size four. Every $X$-edge has an endpoint neighboring $S$, so Theorem 1 and Corollary 2 apply. The host itself is not 3-choosable, because $Q$ remains a subgraph and non-3-choosability is inherited by supergraphs. The four spokes avoid forming just a one-vertex or one-edge attachment between $Q$ and the grid.

Here is the noncofacial property. The grid $T$ is 3-connected: removing at most two vertices in different rows leaves each row connected and at least one vertical link between consecutive rows; if both removed vertices are in the same row, every surviving part of that row meets an intact adjacent row through vertical links. The single-vertex cases are included in this argument. By Whitney's theorem, all sphere embeddings of $T$ have its usual face boundaries, the two caps and the squares between adjacent rows. The caps meet no $X$-edge; and each square contains at most two consecutive middle-row vertices, which meet at most one of our selected edge components (the gap from one selected edge to the next is one unused middle-row vertex). Any face of an embedding of $G$ is contained in a face of the restricted embedding of $T$, and its vertices belonging to $T$ are on that face's boundary. Thus no face of any embedding of $G$ meets all the selected edges. This simultaneously supplies an unbounded number of close, noncofacial three-list edge components and a truly non-3-choosable host. The old girth-five and local-girth guarantees do not apply to these $X$ vertices, and the 15-sparse condition and the reported separated-edge conditions do not hold. We do not claim that no other older proof technique could ever apply to a particular example.

## 5.2. The high-neighbor criterion with unbounded maximum degree

For an integer $t\geq1$, let $\ell=9(2t+1)$, and take the prism $C_\ell\square K_2$ with a top and bottom $\ell$-cycle. Add a vertex $h$ inside the top cycle and join it to every top vertex with column index divisible by three. The added spokes form a noncrossing fan; two successive neighbors on the top ring are separated by three ring edges, so the added vertex creates no triangle. The result is planar and triangle-free. The odd rings make it nonbipartite.

Choose $X$ to consist of both endpoints of the top edges with column pairs $(9i+1,9i+2)$ and bottom edges with column pairs $(9i+4,9i+5)$ and $(9i+7,9i+8)$, for $0\leq i<2t+1$. All column indices are modulo $\ell$. The induced graph $G[X]$ is a matching of $3(2t+1)$ edges: distinct chosen pairs are not adjacent on their own ring, and the top and bottom column sets are disjoint, so no rung joins two vertices of $X$. Every chosen endpoint has degree three and lies on a square of the prism. Top vertices adjacent to $h$ are outside $X$ and have degree four. All remaining vertices except $h$ have degree three. The degree of $h$ is $\ell/3=3(2t+1)\geq9$, and $h\notin X$. It follows exactly that $B=\{h\}$. The hypothesis that every vertex has at most one neighbor in $B$ holds, even as the maximum degree grows without bound. Corollary 4 therefore proves the mixed-list property.

There are bottom edge components at distance two (columns $9i+5$ and $9i+7$ share a common neighbor in column $9i+6$), and the matching is not met by any one face. For the latter, restrict any embedding to the prism, which is 3-connected by the same ring-deletion argument as for $T$. Its sphere embeddings are unique; its cap faces meet only vertices of their own ring, and every rectangular face meets only two adjacent columns. None can meet all of the chosen top and bottom edges. Adding the hub does not change this conclusion. This family is nonbipartite, contains adjacent squares, has unbounded maximum degree, and does not satisfy the distant-matching or common-face assumptions. In contrast to Section 5.1 we do not assert that this particular host fails to be 3-choosable. The example demonstrates the stated structural degree condition and its flexibility, not a sharp characterization of its novelty relative to all possible older subclasses.

# 6. Relation to existing work

In addition to the corrected Hu--Zhu independent-set and boundary results used directly here, several old classes are relevant. Alon--Tarsi [3, Corollary 3.4] gives 3-choosability for planar bipartite hosts; Thomassen [8] gives 3-choosability for girth at least five. Any 3-choosable host satisfies the mixed-list property trivially. Postle and Smith-Roberge [9] give a more local sufficient condition: in a triangle-free planar graph lists of size three are allowed at vertices not contained in any four-cycle, while lists of size four elsewhere suffice. In particular that case is already covered even if $X$ is not independent. There are also established further 3-choosability criteria involving separation or restrictions of short cycles (for example [10]). None of those is being claimed here.

For matching components, the reported sparse result of Hartke et al. [2] is the preceding unrestricted-list-size result with distance 15 as described in Section 1. A public research note and expanded version on distant matching edges [11] report partial extensions: common-face/no-four-cycle matching precoloring under edge-component distance four and edge-to-other-component distance three; certain bounds on order and on the number or mutual distance of singletons under additional sparsity; and extensions for specified geodesic or isometric separators and bipartite regions with distant prescribed square boundaries. The same records report a counterexample to the *boundary* Theorem 8 of [2] using size-one and size-two lists; that is not a claimed counterexample to the original mixed-list Theorem 4. We treat these as reported public claims, not as externally reviewed results or as proof inputs here. In particular we do not assert a new common-face theorem, a new prescribed-square extension theorem, a counterexample to [2], or a new numerical sparsity threshold.

The two criteria proved here instead use a removable bipartite region with an explicit orientation budget and, separately, a restriction on neighbors of vertices exceeding their list-size degrees together with the one-outside-vertex odd-cycle condition. The orientation criterion reduces extension to an incidence matching and classical Alon--Tarsi; the second uses the classical degree-choosability characterization of Gallai trees. The inputs are credited and not claimed as new. The examples show that no distance requirement between matching components is inherent to either statement. They do not imply that arbitrary matching components with neither structural sufficient condition can be handled. Nor is the full induced-bipartite conjecture resolved. A bounded priority screen of the exact problem statements, current titles/abstracts and the public partial-result scopes did not locate the same two structural mixed-list criteria; this does not establish absolute priority.

# 7. Finite reproducible illustrations

The accompanying Python 3 script has no external dependencies. Run:

~~~
python3 -B verify.py
~~~

The recorded output is in verification.txt. It exhaustively compares capacity inequalities and bounded-outdegree orientations for small explicitly bipartite graphs and selected capacity vectors, checking the parity of every Eulerian edge subset for each chosen feasible orientation. It tests the cylindrical and odd-prism portions of our explicit examples at several parameter values, including connectivity after deleting up to two vertices of the cylinders, matching adjacency, square incidence, noncofaciality in the displayed embeddings, and the one-outside-vertex bipartiteness and high-neighbor conditions for the odd-prism witnesses. The existence of the external non-3-choosable graph $Q$ is an old cited theorem, not an example reconstructed by the script. These are finite structural illustrations, not computational proofs of the unrestricted conjecture or of any of the classical theorems used.

# References

[1] J. Hu and X. Zhu, *List coloring triangle-free planar graphs*, Journal of Graph Theory 94 (2020), 278--298. [DOI](https://doi.org/10.1002/jgt.22520); [corrected arXiv:1910.12480v3, March 2024](https://arxiv.org/pdf/1910.12480v3), especially Conjecture 1 p. 1 and Theorems 2 and 3 and Definitions 1--2 p. 2.

[2] S. G. Hartke, Y. Li, J. Pappe, F. Soufan, L. Tian and Z. Xiang, *List coloring C3-free planar graphs with a sparse matching of restricted lists*, arXiv:2609.00280v1 (2026), Definition 3, Theorem 4, Theorem 8 and Section 5. [Versioned author manuscript](https://arxiv.org/html/2609.00280v1).

[3] N. Alon and M. Tarsi, *Colorings and orientations of graphs*, Combinatorica 12 (1992), 125--134, Theorem 1.1 (variable outdegree lists), Lemma 3.1 and Corollary 3.4. [DOI](https://doi.org/10.1007/BF01204715); [author-hosted manuscript](https://www.tau.ac.il/~nogaa/PDFS/chrom3.pdf).

[4] P. Erdős, A. L. Rubin and H. Taylor, *Choosability in graphs*, Congressus Numerantium 26 (1980), 125--157, especially the degree-choosability characterization, printed p. 142. [Author archive PDF](https://www.renyi.hu/~p_erdos/1980-07.pdf#page=19). This characterization was obtained independently by O. V. Borodin (1977); see also the attribution and formulation in [Equitable colourings of Borel graphs, Forum of Mathematics, Pi](https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/equitable-colourings-of-borel-graphs/D89E627F6AD71F5652DA3C8C61BB6A27).

[5] Whitney's unique sphere-embedding theorem for simple 3-connected planar graphs; see the modern elementary proof by G. Brinkmann, *A simple and elementary proof of Whitney's unique embedding theorem*, Ars Mathematica Contemporanea 20 (2021), 195--197. [arXiv:2005.04895](https://arxiv.org/abs/2005.04895); [DOI](https://doi.org/10.26493/1855-3974.2334.331).

[6] M. Voigt, *A not 3-choosable planar graph without 3-cycles*, Discrete Mathematics 146 (1995), 325--328. [DOI](https://doi.org/10.1016/0012-365X(94)00180-9); [publisher abstract](https://www.sciencedirect.com/science/article/pii/0012365X94001809).

[7] A. N. Glebov, A. V. Kostochka and V. A. Tashkinov, *Smaller planar triangle-free graphs that are not 3-list-colorable*, Discrete Mathematics 290 (2005), 269--274. [DOI](https://doi.org/10.1016/j.disc.2004.10.015); [published author-hosted PDF](https://kostochk.web.illinois.edu/docs/2008/dm05gt.pdf).

[8] C. Thomassen, *3-list-coloring planar graphs of girth 5*, Journal of Combinatorial Theory, Series B 64 (1995), 101--107. [DOI](https://doi.org/10.1006/jctb.1995.1027). Also stated in [1, introduction].

[9] L. Postle and E. Smith-Roberge, *Local girth choosability of planar graphs*, Advances in Combinatorics (2022), paper 8. [DOI](https://doi.org/10.19086/aic.2022.8); [arXiv:2108.03315v3](https://arxiv.org/abs/2108.03315v3).

[10] Z. Dvořák, B. Lidický and R. Škrekovski, *3-choosability of triangle-free planar graphs with constraints on 4-cycles*, SIAM Journal on Discrete Mathematics (2010); [DOI](https://doi.org/10.1137/080743020). The result excludes a four-cycle sharing exactly one edge with another four- or five-cycle. Also see their [*Planar graphs without 3-, 7-, and 8-cycles are 3-choosable*](https://doi.org/10.1016/j.disc.2009.04.010).

[11] Public *mixed-list-coloring-distant-matching-edges* research records, original and expanded v2 introductions (scope statements), repository Toolbloxindex/solved-problems, fixed revision 194399f4efd0c721213a1360642736dbb8cbc16a. [Original scope](https://github.com/Toolbloxindex/solved-problems/blob/194399f4efd0c721213a1360642736dbb8cbc16a/research/mixed-list-coloring-distant-matching-edges/paper/mixed-list-coloring-distant-matching-edges.tex); [v2 scope](https://github.com/Toolbloxindex/solved-problems/blob/194399f4efd0c721213a1360642736dbb8cbc16a/research/mixed-list-coloring-distant-matching-edges/v2/paper/mixed-list-coloring-distant-matching-edges.tex). These are cited for their reported scope, including the reported distinct boundary obstruction, not for proof or peer-review status.
