---
title: "Cartesian products and odd-fibre bundles in Hajós' cycle decomposition conjecture"
date: "2 January 2027"
---

## Abstract

We give two constructive families satisfying Hajós' sharp cycle-count bound. First, if two connected even graphs admit cycle decompositions in which each cycle owns at least two distinct vertices and at least one cycle owns a third vertex, then their Cartesian product admits a decomposition with the same property. If the factors have orders $n,m$ and their supplied decompositions have $c,d$ cycles, the constructed product decomposition has
$$
\frac{nm-(n-2c)(m-2d)}{2}
$$
cycles. Hall's theorem supplies such ownership in any connected nontrivial even graph all of whose even subgraphs satisfy Hajós' conjecture. The construction works with cycles of arbitrary length and uses a single rectangle switch for each pair of factor cycles. Second, every Cartesian graph bundle of an all-odd-degree graph with an all-odd-degree fibre admits a cycle decomposition of size exactly one fourth of its order, allowing arbitrary isomorphism-valued twists. We use the classical Lovász path-and-circuit theorem for the second construction. These statements imply the Hajós bound for every Eulerian Cartesian product of maximum degree at most six with two connected nontrivial factors, and give further higher-degree and twisted families. We exhibit a family of Cartesian-prime six-regular graphs with arbitrarily large clique minors which have no Hamilton decomposition and nevertheless satisfy our bound. No general maximum-degree-six theorem is asserted.

## 1. Problem and terminology

All graphs below are finite and simple. A graph is **even** if every vertex has even degree, and **all-odd** if every vertex has odd degree. A connected even graph is Eulerian. A cycle is simple and has at least three vertices. A decomposition means a partition of the edge set, not a possibly overlapping cover. Write $c(G)$ for the minimum number of cycles in a cycle decomposition of an even graph $G$.

Hajós' conjecture, recorded by Lovász in 1968 [1, p. 232], originally asks for a decomposition of an even graph of order $n$ into at most $\lfloor n/2\rfloor$ cycles. Dean's equivalence gives the equivalent sharp formulation
$$
c(G)\leq \left\lfloor\frac{|V(G)|-1}{2}\right\rfloor
$$
for every nonempty simple even graph; see [2, Conjecture 1 and footnote 1] and [3, Conjecture 1.2]. A graph of positive order with no edges satisfies this inequality by its empty decomposition. Componentwise bounds imply it for disconnected graphs, since the sum of the bounds on the components is at most the bound on their total order.

The conjecture is known for even graphs of maximum degree at most four (Granville--Moisiadis; see [2]), planar graphs (Seyffarth), projective-planar and $K_6^-$-minor-free graphs (Fan--Xu), graphs of pathwidth at most six (Fuchs--Gellert--Heinrich), even line graphs (Klimmek, as recorded in [12]), and graphs of order at most twelve (Heinrich--Natale--Streicher). Here $K_6^-$ is the complete graph on six vertices with one edge deleted. See [2,4]. Pathwidth and the relevant minor-free and surface-embedding conditions are inherited by subgraphs. The earlier toroidal bound is $\lfloor(n+3)/2\rfloor$ [5], and sufficiently dense graphs in certain ranges are covered by earlier results [6]. Kim's recent theorem [7] gives a linear bound for *all* even graphs through the Erdős--Gallai decomposition conjecture, but not the sharp Hajós coefficient. The tight covering theorem of Fan, where edge overlap is permitted, is not the same problem.

For graphs $G,H$, their Cartesian product $G\square H$ has vertices $(x,y)$ for $x\in V(G)$ and $y\in V(H)$. An edge changes exactly one coordinate, along an edge of its graph, and fixes the other. The edges changing the first coordinate are called horizontal; the others vertical. Existing Hamilton-decomposition results, such as the classical theorem of Kotzig for two cycles, give the Hajós inequality on graphs to which they apply. We do not claim those results as new. Our construction instead works without Hamilton decomposability of either factor.

## 2. Owned cycle decompositions

Let $G$ be a connected nontrivial even graph (that is, it has an edge). An **owned decomposition** is a cycle decomposition
$$
C_1,\ldots,C_c
$$
together with sets $A_i\subseteq V(C_i)$ that partition $V(G)$ and satisfy
$$
|A_i|\geq 2\quad (1\leq i\leq c).
$$
We require in addition that at least one $A_i$ has size at least three. Thus the slack of this supplied decomposition is
$$
a=|V(G)|-2c=\sum_{i=1}^c (|A_i|-2)\geq 1.
$$
It need not be a minimum cycle decomposition. Existence of an owned decomposition immediately implies Hajós' inequality. The extra assignment of vertices is used to compose decompositions. The condition is not asserted for every graph satisfying only the numerical conjectured inequality.

**Lemma 1 (Hall assignment).** Let $G$ be a connected nontrivial simple even graph. Suppose every edge-containing even subgraph of $G$ satisfies Hajós' conjecture. Then $G$ has an owned decomposition.

**Proof.** Choose a minimum cycle decomposition $C_1,\ldots,C_c$. For a nonempty subset $J\subseteq\{1,\ldots,c\}$, its cycles form an even subgraph on the set
$$
W_J=\bigcup_{i\in J}V(C_i).
$$
If $|W_J|\leq 2|J|$, the assumed conjectured bound on that subgraph gives a decomposition of its edges into at most
$$
\left\lfloor\frac{|W_J|-1}{2}\right\rfloor\leq |J|-1
$$
cycles. Replacing the cycles indexed by $J$ would reduce the size of the original decomposition, which is impossible. Consequently
$$
|W_J|\geq 2|J|+1.
$$
Make two copies of each index $i$ on the left of a bipartite incidence graph, with both copies adjacent to every vertex of $C_i$ on the right. Any nonempty left subset uses some indices $J$ and contains at most $2|J|$ copies. Its neighborhood is $W_J$ and has at least $2|J|+1$ vertices. Hall's theorem gives a matching covering all left copies. Assign to each cycle its two matched vertices. Every vertex of $G$ lies on a cycle because $G$ is connected, has an edge, and is even. Assign each still unassigned vertex to any cycle containing it. This gives a partition into sets of size at least two. Taking all indices in the inequality above shows $|V(G)|\geq 2c+1$, so at least one cycle receives an additional vertex. This proves the lemma.

The hypothesis is satisfied, for example, by connected nontrivial even graphs of maximum degree at most four and by connected even graphs in the old subgraph-closed classes listed in Section 1. For minor-free and surface classes it suffices that the relevant graph property is retained by even subgraphs; for the pathwidth class, deletion of vertices and edges cannot increase pathwidth. Connectedness and nontriviality are used only to avoid isolated vertices with no cycle to own them.

## 3. The even-factor product theorem

**Theorem 2.** Suppose connected nontrivial simple even graphs $G,H$ have owned decompositions of sizes $c,d$ and orders $n,m$, with respective positive slacks $a=n-2c$ and $b=m-2d$. Then $G\square H$ has an owned decomposition with exactly
$$
nd+mc-2cd=\frac{nm-ab}{2}
$$
cycles. Its slack is $ab$. In particular
$$
c(G\square H)\leq\left\lfloor\frac{nm-1}{2}\right\rfloor.
$$

**Proof.** Write the two supplied owned decompositions as $(C_i,A_i)$ and $(D_j,B_j)$. Put $r_i=|A_i|$ and $s_j=|B_j|$. For a pair of indices $i,j$ consider the subgraph $T_{ij}$ whose edge set is the union of:

- all horizontal copies of the cycle $C_i$ in the rows indexed by $B_j$;
- all vertical copies of the cycle $D_j$ in the columns indexed by $A_i$.

These subgraphs partition the product edge set. Indeed, a horizontal edge is in exactly one cycle $C_i$ of the first factor and its fixed second coordinate belongs to exactly one ownership set $B_j$ of the second factor. The same argument, with the roles interchanged, applies to vertical edges. Different subgraphs may share vertices; edge-disjointness is what is required.

Fix $i,j$ and abbreviate $C=C_i$, $D=D_j$, $A=A_i$, $B=B_j$, $r=|A|$, $s=|B|$. The vertices of $A\times B$ are the junctions of the rows and columns in $T_{ij}$. Initially it has a cycle decomposition consisting of $s$ row cycles and $r$ column cycles. Each row is a copy of $C$, each column a copy of $D$, and a row and a column intersect in exactly the corresponding junction. The remaining vertices of $T_{ij}$ lie in a row only or a column only.

Choose two consecutive members $x_1,x_2$ of $A$ in a cyclic ordering along $C$, and two consecutive members $y_1,y_2$ of $B$ along $D$. These choices are possible since $r,s\geq2$. Let $P$ be the segment of $C$ from $x_1$ to $x_2$ whose interior contains no member of $A$, and let $P'$ be its complementary segment. Likewise choose $Q$ in $D$ from $y_1$ to $y_2$ avoiding $B$ in its interior, with complementary segment $Q'$. All four segments have at least one edge. For $r=2$ or $s=2$, either of the two segments between the selected owners may be the first one; the other is complementary. No parallel edge is needed in the original graph.

Remove the chosen copy of $P$ from each of the two selected row cycles. Each row now consists of a path $P'$. Connect their corresponding endpoints by the two copies of $Q$ in the selected columns. This forms one cycle $R$. Symmetrically, remove the two selected copies of $Q$ from the column cycles, keep their complementary paths $Q'$, and join their endpoints using the two removed copies of $P$. This forms one cycle $S$. Explicitly, the two cycles traverse, in order,
$$
\begin{aligned}
R &: P'\text{ at }y_1,\ Q\text{ at }x_2,\
     P'\text{ reversed at }y_2,\ Q\text{ reversed at }x_1,\\
S &: Q'\text{ at }x_1,\ P\text{ at }y_2,\
     Q'\text{ reversed at }x_2,\ P\text{ reversed at }y_1.
\end{aligned}
$$
In this notation each of $P,P'$ is taken from $x_1$ to $x_2$ in its own direction, and each of $Q,Q'$ from $y_1$ to $y_2$.

The two cycles are simple. For $R$, the two row paths are vertex-disjoint because their second coordinates differ. The two connecting column paths are also disjoint, because their first coordinates differ. They can meet the selected two rows only at their endpoints: neither $y_1$ nor $y_2$ occurs in the interior of the simple path $Q$. Hence concatenation visits each vertex exactly once before closing. The same argument proves simplicity of $S$. They together use exactly the same edges as the two selected rows and two selected columns, and are edge-disjoint, because the chosen and complementary paths partition those four cycles' edges. All other rows and columns remain unchanged. Thus the switch gives
$$
r+s-2
$$
cycles. The ordinary four-edge cycle-combination switch is a classical operation in Cartesian products of cycles (see [8, Section 3 and Figure 14], where an earlier source is credited). Here it is performed on path segments, so it also works when the marked-cycle quotient would have two parallel edges.

We also obtain a new assignment of the $rs$ junction vertices. For every unchanged row $y\notin\{y_1,y_2\}$ assign $(x_1,y)$ and $(x_2,y)$ to that row cycle. For every unchanged column $x\notin\{x_1,x_2\}$ assign $(x,y_1)$ and $(x,y_2)$ to that column cycle. All four rectangle corners lie on both $R$ and $S$; assign two disjoint corners to each. The assigned pairs are all disjoint. They account for
$$
2(r+s-2)
$$
junctions. The unassigned junctions are precisely
$$
(A\setminus\{x_1,x_2\})\times(B\setminus\{y_1,y_2\}),
$$
of which there are $(r-2)(s-2)$. Each lies on an unchanged row and an unchanged column, so assign it to either one. Every resulting cycle has at least two assigned vertices, and all junctions are assigned. The number of spare vertices is exactly
$$
rs-2(r+s-2)=(r-2)(s-2).
$$

Repeat this switch independently in every $T_{ij}$. The sets $A_i\times B_j$ partition the product vertex set, and the pieces partition the edge set. Therefore the local assignments are globally disjoint and cover the vertex set. The total number of cycles is
$$
\begin{aligned}
\sum_{i,j}(r_i+s_j-2)
 &= nd+mc-2cd\\
 &=\frac{nm-(n-2c)(m-2d)}{2}.
\end{aligned}
$$
The total slack is
$$
\sum_{i,j}(r_i-2)(s_j-2)
=\left(\sum_i(r_i-2)\right)\left(\sum_j(s_j-2)\right)=ab.
$$
Both factors have positive slack, hence the output has positive slack. Since the cycle count is an integer, this proves the sharp inequality and the owned-decomposition conclusion. This is a constructive closure statement, not a hereditary claim about arbitrary even subgraphs of the product. The theorem is proved.

**Corollary 3 (iteration).** Any finite Cartesian product of connected nontrivial even graphs having owned decompositions has an owned decomposition and satisfies Hajós' inequality. If the supplied factor decompositions have positive slacks $a_i$ and orders $n_i$, the construction gives slack $\prod_i a_i$ and cycle count
$$
\frac{\prod_i n_i-\prod_i a_i}{2}.
$$
This follows by iterating Theorem 2 on the supplied output decompositions. In particular, the factors can independently be any of the old subgraph-closed classes to which Lemma 1 applies.

## 4. Odd-degree factors and bundles

The following construction does not require perfect matchings in either graph. We use the classical theorem of Lovász [1, Theorem 1]: a finite simple graph on $n$ vertices has a partition of its edges into at most $\lfloor n/2\rfloor$ simple paths and cycles.

**Lemma 4.** Every nonempty all-odd finite simple graph $G$ has a path decomposition into exactly $|V(G)|/2$ nontrivial simple paths such that every vertex is the endpoint of exactly one path.

**Proof.** In the decomposition of Lovász's theorem, an odd-degree vertex is the endpoint of a positive odd number of the paths. (Cycles and internal path occurrences contribute an even number of incident edges.) Thus at least $|V(G)|$ path endpoints are required, counted with multiplicity. Each nontrivial path has exactly two endpoints, so at least $|V(G)|/2$ paths are required. The handshaking identity shows $|V(G)|$ is even. The theorem's total budget is precisely this number, leaving no cycles and exactly one endpoint occurrence per vertex. Empty paths, if formally allowed, can be removed; they contribute no edges or required odd endpoint incidences. This proves the claim even if the graph is disconnected.

For clarity, a Cartesian bundle here has a finite simple base graph $G$, one copy $H_x$ of a finite simple graph $H$ over each base vertex $x$, and for each edge $xy$ of $G$ an arbitrary graph isomorphism
$$
\phi_{xy}:H_x\longrightarrow H_y,\qquad
\phi_{yx}=\phi_{xy}^{-1}.
$$
Its edges are all edges internal to the fibres and, across $xy$, the matching joining each $v\in V(H_x)$ to $\phi_{xy}(v)\in V(H_y)$. Identity maps in fixed fibre coordinates give the ordinary Cartesian product. We do not assume that compositions around base cycles are identity. The bundle is simple, because the base and fibre are simple, distinct base edges link distinct pairs of fibres, and each across-fibre matching is simple.

**Theorem 5 (odd bundle).** If both $G$ and $H$ are nonempty all-odd finite simple graphs, then every such bundle has a cycle decomposition with exactly
$$
\frac{|V(G)|\,|V(H)|}{4}
$$
cycles. Each cycle can be assigned four of its vertices, these assigned sets partitioning the entire bundle vertex set. In particular the bundle satisfies Hajós' bound. If both factors are connected, the bundle is connected and has an owned decomposition of positive slack.

**Proof.** Use Lemma 4 to partition the base edges into paths. Fix one such base path
$$
P=(x_0,x_1,\ldots,x_\ell),\qquad \ell\geq1.
$$
The composition of the fibre isomorphisms along $P$ gives an isomorphism $\Phi:H_{x_0}\to H_{x_\ell}$. For each $v\in V(H_{x_0})$, the horizontal edges over $P$ give a unique lift from $v$ to $\Phi(v)$, following the given matchings. Lifts for distinct starting vertices are vertex-disjoint: at each fibre over the simple base path the corresponding composition is a bijection, and distinct base vertices label disjoint fibres.

Choose a path decomposition of the first fibre given by Lemma 4. For each fibre path $Q$ from $u$ to $v$, form a cycle using:

1. the path $Q$ inside the first fibre,
2. the lift along $P$ from $v$ to $\Phi(v)$,
3. the inverse traversal of the transported path $\Phi(Q)$ inside the last fibre,
4. the inverse traversal of the lift from $u$ to $\Phi(u)$.

This is a simple cycle. The endpoints of $Q$ are distinct, each fibre path is simple, the two lifts are disjoint, and the two end fibres are different. The interiors of the lifts use neither end fibre because the base path is simple. Any possible intersection is therefore precisely the required concatenation endpoint.

For this base path $P$, every matching edge over it is used exactly once: every starting-fibre vertex is an endpoint of exactly one of the fibre paths, and every matching edge lies on exactly one of the lifts. All edges in the first and last fibres are used exactly once, since $Q$ ranges over a path decomposition and its image under $\Phi$ is another path decomposition. These fibre decompositions do not need to agree with any decompositions used for other base paths: a base vertex is an endpoint of exactly one base path. Internal fibre occurrences of base paths use no internal fibre edges. Each base edge is also in exactly one base path. Hence the cycles constructed for all base paths partition every edge of the bundle.

There are $|V(G)|/2$ base paths and $|V(H)|/2$ fibre paths per base path, giving exactly the displayed count. Assign to each constructed cycle its four endpoint corners in the two end fibres. Within each end fibre every vertex is the endpoint of exactly one relevant fibre path (or transported fibre path), and across different base paths their end fibres are distinct. Thus the corner sets partition all bundle vertices. The order $N=|V(G)||V(H)|$ is a positive multiple of four and is at least four. The cycle count $N/4$ is at most $\lfloor(N-1)/2\rfloor$. When both factors are connected, paths in the base can be lifted and fibre vertices are internally connected, so the bundle is connected. The four-corner ownership then has slack $N/2$, allowing further Cartesian products by Theorem 2. This completes the proof.

## 5. Applications to maximum degree six

**Corollary 6.** Let $G,H$ be connected nontrivial finite simple graphs such that $G\square H$ is even and has maximum degree at most six. Then $G\square H$ satisfies Hajós' conjecture.

Indeed,
$$
d_{G\square H}(x,y)=d_G(x)+d_H(y).
$$
Since this sum is even for all pairs, each factor has all degrees of the same parity, and the two factor parities agree. If both factors are all-odd, Theorem 5 applies to the untwisted product. If both are even, their maximum degrees are positive even integers with sum at most six; in particular each is at most four. Every even subgraph of either factor therefore belongs to the old maximum-degree-four case. Lemma 1 and Theorem 2 apply. This proves the corollary.

There is also a componentwise statement for possibly disconnected factors whenever the two factors both have at least one edge: each pair of nontrivial connected components satisfies the same argument, and pairs with a singleton factor reduce to a component of the other graph. In the all-odd case singletons are absent. In the even case, the global maximum-degree constraint and the presence of an edge in each factor imply that both factors have maximum degree at most four, so the singleton-factor components are covered by the old theorem. Pairs of singletons have no edges. Summing the component bounds proves the result. If one entire factor has no edges, the product merely consists of copies of the other factor and we do not claim a new general degree-six theorem for that case.

More generally, in a connected Cartesian product of several nontrivial factors, evenness forces a constant degree parity in each factor and an even number of all-odd factors. Pair those odd factors and apply Theorem 5. If each remaining even factor admits an owned decomposition, Theorem 2 can then be iterated on the products. In particular this covers such products with total maximum degree at most six and at least two nontrivial factors, because any even factor has maximum degree at most four if there is another nontrivial factor and the product has even degrees. The result does not require that all even subgraphs of an intermediate product satisfy the conjecture.

## 6. A nonproduct six-regular family outside earlier elementary cases

We illustrate the genuinely twisted scope and the absence of a Hamilton-decomposition hypothesis. Fix an integer $t\geq8$. Construct a simple cubic graph $X_t$ from $K_t$ by replacing each vertex $i$ by a cycle with $t-1$ vertices indexed by the other labels $j\ne i$. Join the port $(i,j)$ of its cycle to the port $(j,i)$ of the other cycle, once for every edge $ij$ of $K_t$. Each port has two neighbors in its own cycle and one in another cycle. The graph is connected, has $t(t-1)$ vertices, and has $K_t$ as a minor by contracting the port cycles.

Take three disjoint copies of $X_t$, subdivide one edge between two port cycles in each copy, and join each of the three new subdivision vertices by one edge to a fresh central vertex $z$. Call the resulting connected simple cubic graph $G_t$. Every lobe has odd order, being of order $t(t-1)+1$, with exactly one edge to $z$. In a perfect matching, that bridge would have to match its lobe to $z$, since an odd number of vertices cannot be perfectly matched internally. All three lobes would require their bridges to be in the matching, which is impossible at $z$. Thus $G_t$ has no perfect matching. The $K_t$ minor persists after the edge subdivision.

The base graph has girth at least six. A cycle of $X_t$ wholly inside one port cycle has length $t-1\geq7$. A cycle using edges between port cycles uses at least three of them: it cannot exit and return through a distinct edge between the same two port cycles, since there is only one such edge. Consecutive edges between port cycles in the cycle traversal must be separated by at least one edge within a port cycle, since each port has only one edge to another port cycle. Therefore such a cycle has length at least six. Subdivisions cannot shorten cycles and the three new edges at $z$ are bridges.

Use $G_t$ as base and $K_4$ as fibre, with the usual four fibre labels. Choose an edge of a surviving port cycle in one lobe, and twist its matching by the transposition of fibre labels 0 and 1. Use identity matchings on all other base edges. Denote this bundle by $Y_t$. It is connected, simple and six-regular. It has a subgraph isomorphic to $G_t$ using fibre label 2, which is fixed by the transposition. Therefore $Y_t$ contains a $K_t$ minor. Its pathwidth is at least $t-1$, so it is outside the old pathwidth-six class, and the large clique minor also excludes the planar, projective-planar and $K_6^-$-minor-free classes. The order is unbounded and the degrees stay six. Its fibres contain triangles, so large-girth counting is not the explanation for the following result. It is also not a line graph: the three horizontal neighbors of any bundle vertex lie in three distinct, pairwise nonadjacent base fibers because the base is triangle-free. Together with that vertex they induce a claw, which no line graph contains.

Above any bridge of $G_t$ there is a cut of four edges in $Y_t$, one matching between the two shores. Every Hamilton cycle would cross this cut at least twice. A Hamilton decomposition of a six-regular graph would have three Hamilton cycles, needing at least six cut edges, which is impossible here. Nonetheless Theorem 5 gives a cycle decomposition of $Y_t$ with precisely a quarter of its vertices in the cycle count, well within the conjectured bound. We do not assert that this is the minimum.

In addition $Y_t$ is Cartesian-prime, meaning that it is not a Cartesian product of two connected graphs each with at least two vertices. Here is a direct verification, to distinguish the twisted case from a mere relabelling of an untwisted product.

Suppose there is such a Cartesian factorization. An edge then has a type, according to which of the two coordinates it changes. Every triangle has all its edges of one type: on a closed walk each used coordinate must change at least twice. In every simple four-cycle, opposite edges have the same type. To see this, either all edges have one type or two edges have each type. In the latter case consecutive edges of the same type would have to return that coordinate to its starting value without altering the other coordinate, repeating a vertex. Thus the two types alternate.

All edges of a fibre $K_4$ have one type, because its triangles connect all its edges by shared triangle edges. A fibre edge and its transported edge over one base edge are opposite edges of a simple square formed with the two corresponding matching edges. It follows that all fibres have a common internal edge type, say $A$, by connectedness of the base. The same squares show that all four edges of any one across-fibre matching have the same type as one another.

Two different base edges incident at a base vertex cannot have lifts incident at a bundle vertex that belong to a simple four-cycle together. In fact, let the two other base endpoints be $v,w$ and the common base vertex $u$. The opposite bundle vertex in such a square would need to be adjacent to vertices in both fibres $v,w$. It cannot lie in fibre $v$ or $w$, since that would require a base triangle. If it lies in fibre $u$, applying the inverse of the appropriate matching gives the original bundle vertex, contradicting simplicity of the square. If it lies in some other fibre, the projected vertices form a base four-cycle, also impossible. But in a genuine Cartesian product, two incident edges of distinct types always admit such a square, by changing their independent coordinates in the other order. Hence the matching edge types of incident base edges must agree. The base is connected, so every horizontal matching edge has a common type $B$.

If $A=B$, all edges have one type, contrary to both Cartesian factors being nontrivial and connected. If $A\ne B$, every horizontal path keeps the coordinate of type $A$ fixed. Travel around the chosen port cycle of the base, using the horizontal lift starting at fibre label 0 at one end of the twisted edge. The single transposition sends the lift to label 1 in the original fibre after completing the base cycle. These distinct vertices are joined by a fibre edge of type $A$, which changes the coordinate of type $A$. This contradicts its constancy along the horizontal path. This proves Cartesian primeness.

The untwisted graph $G_t\square K_4$ independently supplies an unbounded six-regular Cartesian example with the same large-minor, no-perfect-matching-root and no-Hamilton-decomposition properties. The twisted example demonstrates that Theorem 5 is not restricted to such Cartesian products.

## 7. Exact finite checks and relation to earlier work

The included standard-library Python program checks the constructive operations on finite examples. It enumerates every pair of owner subsets of sizes at least two in cycles of lengths three through six, using the stated consecutive-junction switch, tests that the new cycles are simple and partition exactly the prescribed edges, and verifies the assignments and counts. It checks an iterated owned product, odd bundles with all automorphism choices on individual base edges and another deterministic assignment, a disconnected all-odd product, and three explicit cubic-base twisted witnesses. No finite enumeration is used to establish the universal theorems. The witnesses check the structural properties needed for the mathematical nonproduct argument; the program does not enumerate all Cartesian factorizations or solve a minimum-cycle-decomposition problem. Run

~~~
python3 -B verify.py
~~~

to reproduce the supplied deterministic output in verification.txt.

We use the classical Lovász path-and-circuit theorem, Hall's matching theorem, existing sharp Hajós results on the roots, and the elementary cycle-combination switch. None of these inputs is claimed as new. In particular the old result of Kotzig on products of cycles and subsequent Hamilton-decomposition and equal-cycle-length product results are not subsumed as new statements. Related small oriented cycle double cover results for Cartesian products are also distinct from the present undirected edge-partition bound [12, Section 4]. The difference is the use of minimum decompositions and Hall ownership to control arbitrary cycles of factor graphs, including those with many intersecting cycles and graphs which admit no Hamilton decomposition.

A bounded public-code priority check found a routed even-cut partial result [9] and a collection of conditional packet-scaffold and separator gluing results [10]. The former provides a weighted multigraph splice under routing, boundary and weight hypotheses; the latter include mixed-parity packet inflations, capped local pathwidth packets and multi-terminal profile composition under local witnesses. They are not a resolution of the unrestricted Hajós conjecture and we do not claim those partial results again. Our partition and ownership construction is instead a product/bundle method and does not rely on any of those routing conditions. A supplementary focused bounded public-code query located an open-problem catalogue [11], not an identical product or bundle theorem. Targeted current academic searches also did not identify this precise ownership product bound or the all-odd arbitrary-isomorphism bundle construction. This is not a claim of exhaustive priority.

The scope is limited: we establish these product and odd-fibre bundle families, including the Cartesian maximum-degree-six case of Corollary 6. The general Hajós conjecture, all Eulerian graphs of maximum degree six, arbitrary even-fibre twisted bundles, and hereditary closure of the product class under even subgraphs are not asserted. The mathematical arguments and the included exact finite checks have been subject to independent internal AI review, not external peer review or proof-assistant certification.

## References

[1] L. Lovász, On covering of graphs, in *Theory of Graphs* (Proceedings of the Colloquium, Tihany, 1966), Academic Press, 1968, pp. 231--236, especially Theorem 1 and p. 232. [Author-uploaded scan](https://www.researchgate.net/profile/Laszlo-Lovasz/publication/268652766_On_covering_of_graphs/links/5e1465b7299bf10bc3967731/On-covering-of-graphs.pdf#page=2).

[2] E. Fuchs, L. Gellert and I. Heinrich, Cycle decompositions of pathwidth-6 graphs, *J. Graph Theory* **94** (2020), 224--251, Conjecture 1, Theorems 2--3 and Appendix A. [DOI 10.1002/jgt.22516](https://doi.org/10.1002/jgt.22516); [author version arXiv:1705.07066v2](https://arxiv.org/abs/1705.07066v2). This records Dean's equivalence, the cited earlier maximum-degree-four and surface cases, and the degree-six reductions.

[3] C. Knierim, M. Larcher, A. Martinsson and A. Noever, Long cycles, heavy cycles and cycle decompositions in digraphs, *J. Combin. Theory Ser. B* **148** (2021), 125--148, Conjecture 1.2. [DOI 10.1016/j.jctb.2020.12.008](https://doi.org/10.1016/j.jctb.2020.12.008).

[4] G. Fan and B. Xu, Hajós' conjecture and projective graphs, *Discrete Math.* **252** (2002), 91--101. [DOI 10.1016/S0012-365X(01)00290-4](https://doi.org/10.1016/S0012-365X(01)00290-4). The projective and excluded-minor results are old.

[5] B. Xu and L. Wang, Decomposing toroidal graphs into circuits and edges, *Discrete Appl. Math.* **148** (2005), 147--159. [DOI 10.1016/j.dam.2004.10.006](https://doi.org/10.1016/j.dam.2004.10.006); [author copy](https://www.cs.cityu.edu.hk/~lwang/research/dam05.pdf).

[6] A. Girão, B. Granet, D. Kühn and D. Osthus, Path and cycle decompositions of dense graphs, *J. London Math. Soc.* **104** (2021), 1085--1134. [DOI 10.1112/jlms.12455](https://doi.org/10.1112/jlms.12455); [arXiv:1911.05501](https://arxiv.org/abs/1911.05501).

[7] J. Kim, A proof of the Erdős--Gallai cycle decomposition conjecture, [arXiv:2610.07840v2](https://arxiv.org/abs/2610.07840v2), 9 October 2026, Theorem 1.1 and the explanation on p. 2. The general linear bound is weaker than the precise Hajós coefficient.

[8] M. Aberle, S. Gold, R. Moshe and D. Offner, Cycle decompositions of Cartesian products of two cycles, *Graphs Combin.* **41** (2025), Article 84. [DOI 10.1007/s00373-025-02953-2](https://doi.org/10.1007/s00373-025-02953-2). Section 1 credits Kotzig's 1973 two-Hamilton-cycle result, and Section 3, Figure 14 presents the earlier cycle-combination operation.

[9] Public partial routed-splice claim, [fixed PROOF.md at commit c41c35010048389165cc7188c742e4e818aef12f](https://github.com/1337isnot1337/solved-conjectures/blob/c41c35010048389165cc7188c742e4e818aef12f/results/hajos-cycle-decomposition/PROOF.md) and [fixed scope of formalization](https://github.com/1337isnot1337/solved-conjectures/blob/c41c35010048389165cc7188c742e4e818aef12f/results/hajos-cycle-decomposition/FORMALIZATION.md). The reported formalization assumes the relevant routings and smaller decompositions; no full conjecture or independent verification is attributed to it.

[10] Public packet-splicing partial results, 11 December 2026, fixed commit 687c3017d0d196dd2b09f51bebb17da29016f407: [compressed planar scaffold with mixed ports](https://github.com/eliottcassidy2000/math/blob/687c3017d0d196dd2b09f51bebb17da29016f407/05-knowledge/results/hajos_mixed_packets_compressed_planar_scaffold_20261211.md), [mixed-port credits](https://github.com/eliottcassidy2000/math/blob/687c3017d0d196dd2b09f51bebb17da29016f407/05-knowledge/results/cauchy_hajos_mixed_port_packet_credits_20261211.md), [series-parallel exact gluing](https://github.com/eliottcassidy2000/math/blob/687c3017d0d196dd2b09f51bebb17da29016f407/05-knowledge/results/weil_hajos_packet_series_parallel_exact_20261211.md), and [three-terminal exact gluing](https://github.com/eliottcassidy2000/math/blob/687c3017d0d196dd2b09f51bebb17da29016f407/05-knowledge/results/hajos_three_terminal_through_route_exact_gluing_20261211.md). These are conditional or limited scaffold and interface results, not the stated Cartesian ownership theorem. We do not independently attest to their proofs.

[11] Public open-problem catalogue, [fixed source at cf81d46ebaab0535b38d82939d86112847f07cfa](https://github.com/RobertHildebrand/AI-papers/blob/cf81d46ebaab0535b38d82939d86112847f07cfa/open-problems/main.tex), entry "Partition an Eulerian graph into few cycles." It distinguishes Kim's linear bound from the stronger Hajós statement; no product result is claimed in that entry.

[12] B. Bagheri Gh. and B. Omoomi, Small oriented cycle double cover of graphs, [arXiv:1207.5122v1](https://arxiv.org/abs/1207.5122v1), Section 2, p. 6, credit to Klimmek [9] (1997 thesis) for the Hajós bound on even line graphs. Section 4 treats small oriented cycle double covers of Cartesian products; these directed double covers are not edge partitions into undirected cycles. The line-graph class is prior, not a new consequence claimed here.
