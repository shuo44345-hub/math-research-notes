---
title: "Three disjoint independent dominating sets in several classes of plane triangulations"
date: "2027-01-01"
---

# Abstract

Goddard and Henning asked in Question 1 of their 2020 paper whether every plane triangulation has three pairwise disjoint independent dominating sets. We establish this property for a plane triangulation having exactly two odd-degree vertices with a common neighbor, with the stronger conclusion that every vertex except that neighbor belongs to one of the three sets. The proof combines the established Fisk coloring-frame construction with a deletion and domination argument on its plane frame. We also prove the property for face-coned subdivisions of arbitrary simple 2-connected plane graphs with every original edge subdivided at least once, and for a family of simultaneous, separated fan surgeries on Eulerian triangulations. Finally, we give a closure statement under insertion of Eulerian or suitably four-colored triangulations into faces. The latter three results preserve an independent set of unused vertices. These are partial results toward the 2020 question, not a resolution of it.

# 1. Problem, conventions, and scope

An independent dominating set (IDS) in a graph \(G\) is a set \(D\subseteq V(G)\) such that no edge has both endpoints in \(D\), and every vertex belongs to \(D\) or has a neighbor in \(D\). An IDS is equivalently a maximal independent set, not necessarily one of maximum cardinality.

For a vertex \(v\), let \(N_G(v)\) be its open neighborhood and \(N_G[v]=N_G(v)\cup\{v\}\) its closed neighborhood. We use the following vocabulary.

* A **partial three-coloring** is a map \(c:V(G)\to\{0,1,2,3\}\) such that adjacent vertices cannot have the same nonzero label. Label \(0\) means unused or blank.
* It is **dominating** if \(\{1,2,3\}\subseteq c(N_G[v])\) for every vertex \(v\).
* It has **independent blanks** if no two adjacent vertices carry label \(0\).

A dominating partial three-coloring is exactly a choice of three pairwise disjoint IDSs, namely its nonzero color classes. Independent blanks are an additional property, not part of the original question. We write \(\mathcal P\) for the stronger property of admitting a dominating partial three-coloring with independent blanks.

All triangulations in this note are finite, simple, connected plane graphs with all faces triangular, including the outer face. We freely regard the embedding as one on the sphere. The triangle \(K_3\) has \(\mathcal P\), by assigning its three distinct labels. A simple sphere triangulation of order at least four is a simplicial triangulation with every vertex of degree at least three. The incident neighbors of a vertex occur in a cyclic order, and consecutive neighbors in that order form triangular faces with it. We call this cycle its link. We use the elementary facts that such a triangulation is 3-connected and that a simple sphere triangulation of order at least five is 4-connected precisely when it has no nonfacial triangle. These follow from the planar cyclic neighbor structure: in a maximal planar graph a minimal separating set of at most three vertices must consist of the vertices of a separating triangle. Alternatively, 4-connectivity of our coned subdivisions is not required for any coloring argument; it is only a description of that family.

Goddard and Henning [1, p. 9, Question 1] ask for three disjoint independent dominating sets in every planar triangulation. In [2, p. 2] this question is explicitly recalled, including the established positive result for Eulerian triangulations. In an Eulerian sphere triangulation, transporting three face labels consistently yields a proper 3-coloring; the three color classes dominate because every vertex lies in a triangle. Reference [1, p. 10] discusses outerplanar and k-tree constructions; the positive case of planar 3-trees is explicit in [2, Section 4]. These results are outside the new scope here. The result of Francis, Illickan, Jose, and Rajendraprasad [3, Theorem 1] gives a single IDS of size at most \(n/3\) in every \(n\)-vertex planar triangulation. It is a separate theorem; three such sets are not obtained merely by applying that result repeatedly.

We prove the following precise statements.

**Theorem 1 (two odd vertices with a common neighbor).** Let \(T\) be a simple plane triangulation with exactly two odd-degree vertices \(a,b\). If \(v\) is a common neighbor of \(a\) and \(b\), there is a dominating partial three-coloring of \(T\) whose blank set is exactly \(\{v\}\).

**Theorem 2 (coned edge subdivisions).** Let \(R\) be any finite simple 2-connected plane graph. Replace each edge \(e\) of \(R\) by a path of integer length \(q_e\geq2\), using disjoint new interior vertices on the paths. In every face of the resulting plane graph, introduce a new vertex and join it to every vertex on that face boundary. The resulting triangulation has \(\mathcal P\) and is 4-connected.

**Theorem 3 (separated fan surgeries).** Let \(E\) be a simple Eulerian plane triangulation of order at least four. Let \(W\) be a set of vertices at pairwise graph distance at least five in \(E\), each of whose link cycles is chordless in \(E\). For every \(w\in W\), choose an arbitrary vertex \(u_w\) of its link, remove \(w\), and triangulate its link polygon by adding all fan diagonals from \(u_w\). The resulting simple plane triangulation has \(\mathcal P\); in fact it has a dominating partial three-coloring with blank set exactly \(\{u_w:w\in W\}\).

**Theorem 4 (triangle insertion).** Suppose a simple plane triangulation \(T\) has \(\mathcal P\). Into any face of \(T\), insert a copy of a simple plane triangulation \(S\) by identifying the boundary of a chosen triangular face of \(S\) with that face of \(T\), and using the complement of the chosen open face of \(S\) as the inserted triangulated disk. If \(S\) is Eulerian, or admits a proper 4-coloring in which every closed neighborhood meets all four colors, the resulting triangulation has \(\mathcal P\). This holds for an arbitrary finite sequence of such insertions.

Theorem 1 does not cover two odd vertices without a common neighbor. Theorems 2–4 describe specific positive classes, not arbitrary plane triangulations. Our proofs employ earlier structural coloring facts explicitly identified below; we distinguish those facts from the IDS consequences.

# 2. Exactly two odd vertices

## 2.1. The established coloring-frame construction

The following is the Fisk frame description of 2-odd sphere triangulations. We recall its construction to make clear which aspects of the proof are standard and which are used subsequently for domination. Fisk's coloring monodromy dates to [4]; see the explicit coloring transport in Izmestiev [5, Definition 2.1 and the second proof of Theorem 1]. For the frame formulation and its attribution to Fisk, see Matsumoto, Nakamoto, and Wakayama [7, p. 3], also referring to Asayama, Matsukawa, Matsumoto, and Nakamoto [6]. We do not claim novelty for the frame or for the nonadjacency of the two odd vertices.

**Lemma 2.1 (old frame fact).** A simple plane triangulation \(T\) with exactly two odd-degree vertices \(a,b\) has an independent vertex set \(C\) containing \(a,b\) such that every triangular face contains exactly one vertex of \(C\). The graph \(H=T-C\), with its inherited embedding, is connected, each face of \(H\) is bounded by the link cycle of one vertex of \(C\), and precisely two of these face cycles are odd, those corresponding to \(a,b\).

**Proof.** Choose a triangular face of \(T\) and label its vertices bijectively with three abstract labels. When crossing an edge into an adjacent triangle, retain both shared vertex labels and assign the third label to the third vertex of the new triangle. Transport along a walk in the dual graph thus gives a bijective labeling of the terminal face. In particular each closed dual walk based at the initial face induces a permutation of the labels. Reversing an edge of the walk reverses the corresponding transport, so backtracking induces the identity.

Around a primal vertex \(z\), the dual cycle through its incident triangles preserves the label of \(z\) and alternately changes which of the other two labels occurs on the next neighbor of \(z\). The permutation after the full circuit is the identity when \(d_T(z)\) is even, and the transposition of the other two labels when \(d_T(z)\) is odd. This can be checked by writing the incident triangles as \(zz_i z_{i+1}\) in cyclic order: knowing the labels of \(z\) and \(z_i\) forces the label of \(z_{i+1}\).

For completeness, why is there a single global fixed label when only \(a,b\) have odd degree? Embed the dual cellularly, with one dual 2-cell surrounding each primal vertex. Delete the two primal points \(a,b\) from the respective interiors of those 2-cells, and fill in the dual 2-cells of all even vertices. The punctured sphere deformation retracts to the resulting dual graph with its even cells attached: retract each punctured closed dual cell to its boundary, keeping the boundary fixed. The removed objects are two points, so this reasoning does not require the closures of the two dual cells to be disjoint. The fundamental group of the twice-punctured sphere is infinite cyclic, generated (after choosing a connecting path from the base face) by a circuit around one puncture. Transport is unchanged by homotopies across even cells, whose boundary permutations are the identity, and by deletion of successive inverse dual steps. Consequently the label permutations form the image of a cyclic group generated by a transposition. All of them fix the same unique label, denoted \(\lambda\).

For any face, defining its \(\lambda\)-vertex by transport from the base face is path-independent: two paths to the same face differ by a based closed walk, whose action fixes \(\lambda\). If a vertex lies in two adjacent faces sharing an edge that contains it, its status as a \(\lambda\)-vertex agrees in the two faces. Its incident faces form a cyclic sequence of precisely such adjacencies, so this status is globally well defined. Let \(C\) be the set of vertices with this status. Every face has exactly one \(C\)-vertex. Since every edge belongs to a face, \(C\) is independent. At each odd vertex the local circuit transposes the two labels other than the vertex's own label. Transporting this circuit to the base face gives a transposition fixing \(\lambda\); hence the odd vertex must carry \(\lambda\). This proves \(a,b\in C\), in particular they are not adjacent.

Now take \(H=T-C\). The link of each \(z\in C\) is a cycle consisting of vertices of \(H\), since \(C\) is independent. These link cycles give the boundaries of the faces of \(H\): the triangular faces incident to each \(z\) merge on deletion of \(z\), and each triangular face belongs to exactly one such star. Each edge of \(H\) has a distinct \(C\)-vertex on each incident side. Indeed, its two incident triangular faces are distinct in a simple sphere triangulation of order at least four. Thus deleting \(C\) produces exactly those face regions, the open regions remaining separated by the retained edges. Each region has the simple link cycle as boundary. Connectivity follows by taking any path in \(T\) between vertices of \(H\), and bypassing each intermediate \(C\)-vertex along its link cycle. The face length belonging to \(z\in C\) is \(d_T(z)\). Exactly \(a,b\) have odd degree, which yields the stated two odd faces. \(\square\)

## 2.2. A common-neighbor deletion and three dominating classes

**Proof of Theorem 1.** Use the set \(C\) and the frame \(H\) from Lemma 2.1. The common neighbor \(v\) of \(a,b\) lies outside \(C\) by independence. Let the two odd faces of \(H\) be \(f_a,f_b\). Both are incident to \(v\).

We need three details about \(H-v\). First, \(H-v\) is connected. This follows either from connectivity of \(H\) and the fact that every facial boundary of \(H\) is a simple cycle, or directly from the 3-connectivity of \(T\): use a path in \(T-v\) between vertices outside \(C\), and replace a passage through a \(C\)-vertex by a walk on its link with \(v\) removed if necessary. The latter link is still connected since it was a cycle.

Second, \(H-v\) has minimum degree at least one. Every neighbor cycle in \(T\) around a vertex \(x\notin C\) alternates between neighbors in \(C\) and neighbors not in \(C\): each incident triangle has exactly one \(C\)-vertex, and \(x\notin C\). In particular
\[
d_H(x)=\frac{d_T(x)}2\geq2.
\]
The lower bound holds because \(d_T(x)\geq3\) is even. Deleting \(v\) can remove at most one neighbor of any other vertex.

Third, \(H-v\) is bipartite. The facial boundaries incident to \(v\) in \(H\) are simple cycles. Thus there is one distinct incident face between each consecutive pair of edges at \(v\), and deleting \(v\) merges all of these incident faces into one face. Its boundary walk length, counting edge-sides with their multiplicity, is
\[
\sum_{f\ni v}|\partial f|-2d_H(v).
\]
This equality follows by concatenating the paths obtained by removing the two edges at \(v\) from each incident face boundary; remaining edges on a bridge, if any, are counted on both sides. The sum contains the lengths of both odd faces and no other odd length. The merged boundary walk therefore has even length, and all other face boundaries have unchanged even lengths. Every simple cycle in a connected plane graph with even facial boundary walk lengths is even: sum the lengths of all faces on one side of the cycle and reduce modulo two, as each edge off that cycle contributes twice or not at all. Hence \(H-v\) has no odd cycle and admits a proper bipartition.

We emphasize the old structural input in this step. The face-subdivision frame was already established by Fisk. Related deletion of a common degree-two boundary vertex of odd faces to obtain a bipartite graph also occurs in the annulus-quadrangulation setting of [7, Lemma 2.3]. Here the deletion argument uses only the two odd face cycles and their common vertex, which may have any degree in \(H\). We now use these facts to obtain the three disjoint IDSs.

Give all vertices of \(C\) label 1, give the two parts of \(H-v\) labels 2 and 3, and give \(v\) label 0. The resulting partial coloring is proper on the nonzero labels. To prove domination, consider the following types of vertices.

* Each vertex \(x\) of \(H-v\) sees label 1 in its original incident triangles, sees its own bipartition label, and has a neighbor of the other bipartition label in \(H-v\) by the minimum-degree argument.
* Each vertex \(z\in C\) sees label 1 at itself. Its link cycle in \(H\) has length at least three. Even if \(v\) lies on the cycle, the remaining vertices contain an edge of that cycle. The edge belongs to \(H-v\) and has opposite bipartition labels. Both endpoints are neighbors of \(z\).
* The blank vertex \(v\) sees label 1 through \(a\) and \(b\). In the odd cycle bounding \(f_a\), of length \(L\), removal of \(v\) leaves a path of length \(L-2\). That length is odd. Its endpoints are both neighbors of \(v\) and have opposite bipartition labels in \(H-v\). This gives labels 2 and 3 in \(N_T(v)\).

Thus every closed neighborhood meets all three labels. Exactly \(v\) is blank. Each nonzero color class is independent and dominating, completing the proof. \(\square\)

In particular, the conclusion is about all three classes simultaneously; it does not follow from a bound on the size of a single IDS. The hypothesis that the odd vertices share a common neighbor is essential to the deletion argument as given. We make no assertion here about an arbitrary pair of odd vertices.

# 3. Face-coned edge subdivisions

Theorem 2 supplies 4-connected examples from arbitrary simple 2-connected plane graphs, including graphs having vertices and faces of large degree. In this construction lengths two and three require some care: simply using a long subdivided path pattern on every edge would miss these cases.

## 3.1. The plane triangulation and its connectivity

Let \(R'\) be the plane graph obtained from \(R\) by replacing each edge \(e\) by its path \(P_e\) of length \(q_e\). A 2-connected simple plane graph has simple face boundary cycles; replacing edges by paths preserves this fact. For each face \(f\) of \(R'\), add an interior vertex \(z_f\) and edges from \(z_f\) to its boundary vertices, subdividing the face into triangles. Call the resulting graph \(T\). This includes the face that would be the outer face in a plane drawing. The resulting sphere triangulation is simple: the original boundary cycles are simple, interior vertices on different edge paths are distinct, and the face centers are distinct vertices, with no edges between centers.

There are no triangles in \(R'\), since all paths have length at least two and the simple graph \(R\) has no cycle of length smaller than three. Every triangle in \(T\) therefore contains one face center \(z_f\), and its other two vertices must be adjacent on \(R'\) and both on the boundary of \(f\). If an edge of \(R'\) belongs to a replacement path \(P_e\), at least one of its endpoints is internal to that path. Whenever such an internal vertex lies on the boundary of a face of \(R'\), the boundary contains the two incident edges of its path since that vertex has degree two in \(R'\). Continuing along the path shows that the edge belongs to the boundary of that face. Thus the other two vertices of the triangle are consecutive on the boundary of \(f\), so the triangle is facial. This proves there are no separating triangles. The order of \(T\) is at least eight: even the triangle base \(R=K_3\) with all \(q_e=2\) yields six subdivided-base vertices and two centers. Consequently the usual characterization of 4-connectivity for simple sphere triangulations applies.

## 3.2. Filling the paths

Give all face centers label 1 and all original vertices of \(R\) label 2. We now label the internal vertices of the paths \(P_e\) with labels from \(\{0,2,3\}\). Each path has endpoints of label 2.

For even \(q_e\), give the path alternating labels 2 and 3, starting and ending with 2. Every internal vertex then sees both 2 and 3 in its closed path neighborhood, and both endpoints have a path neighbor of label 3.

For odd \(q_e\geq5\), use the path of length five with vertex-label sequence
\[
(2,3,0,2,3,2)
\]
and append alternating pairs \((3,2)\) until the required odd length is reached. Every internal vertex, including the blank vertex between the first 3 and the next 2, has both labels 2 and 3 in its closed path neighborhood. Again both endpoints have a path neighbor of label 3. The nonzero labels are proper along each path.

For \(q_e=3\), the pattern in the direction from one endpoint to the other is
\[
(2,3,0,2).
\]
This still supplies both labels to both internal vertices, but provides an adjacent 3 to only the initial endpoint. We choose an orientation of the length-three edges in the base graph so that every original vertex not already supplied with a 3-neighbor by a path of one of the other lengths is the initial endpoint of at least one such oriented edge.

Here is an explicit existence proof for this choice. Let \(J\) have vertex set \(V(R)\) and precisely those edges \(e\) with \(q_e=3\). Work component by component.

* In a component of \(J\) containing a cycle, orient a chosen simple cycle cyclically, and orient the edges of a spanning forest attached to that cycle toward the cycle. Such a forest can be chosen by assigning every vertex outside the cycle an edge to a vertex one step nearer the cycle. Orient any remaining edges arbitrarily. Every vertex of this component has an outgoing edge.
* In a nontrivial tree component of \(J\), choose any leaf as a root. Since \(R\) is 2-connected, its minimum degree is at least two. The root thus has an incident edge in \(R\) outside \(J\), whose path already supplies a 3-neighbor. Orient every edge of the tree toward that root. Every non-root vertex has an outgoing edge.
* A singleton component has no incident length-three edge and is already supplied by its incident edges in \(R\).

Orienting each length-three path with this chosen direction and applying the stated sequence supplies a 3-neighbor to every original vertex of \(R\).

## 3.3. Domination and independent blanks

All edges of \(R'\) lie on the labeled paths. They have distinct nonzero labels at their two endpoints whenever both are nonblank. Each vertex on a subdivided path is incident to one or more faces of \(R'\), so it sees label 1 at a center in \(T\). Every internal vertex sees labels 2 and 3 by the corresponding path pattern, and every original vertex has own label 2 and a neighbor of label 3 by the orientation construction. Each center sees label 1 at itself; every boundary edge-path contains both a 2 and a 3, so its boundary neighbors supply both other labels. Therefore all closed neighborhoods meet all three labels.

A path uses at most one blank and always has nonblank endpoints. No blank is a center. Edges of \(T\) other than the path edges have a center as one endpoint, so distinct blanks cannot be adjacent. This completes the proof of Theorem 2. \(\square\)

For example, start with a triangle \(R\) and edge lengths \(2,2,3\). Its subdivided rim is a cycle of length seven. The resulting double wheel has two nonadjacent centers each of degree seven, and seven rim vertices each of degree four. It is non-Eulerian and 4-connected, so it is not a nontrivial planar 3-tree. The construction is not merely a consequence of the earlier observation about proper four-colorings in which each closed neighborhood meets all four colors. In this example there can be no such four-coloring: if the two centers receive distinct colors, the odd rim must use just the other two colors, impossible; if they receive the same color, the remaining three colors must recur with period three on the rim, because each rim vertex and its two consecutive rim neighbors must exhibit all three. A 7-cycle does not admit this recurrence. This is the familiar double-wheel obstruction to a 3-dynamic four-coloring, and the direct explanation here is included only to distinguish the present positive class from the older four-color sufficient condition.

# 4. Separated fan surgeries on Eulerian triangulations

A simple Eulerian sphere triangulation is properly 3-colorable, as recalled in Section 1. For \(E\) of order at least four all degrees are even and at least four. In any proper 3-coloring, the neighbors of a vertex alternate between the two other colors along its link. In particular each vertex has at least two neighbors of each of those two other colors. This elementary surplus of one neighbor is what makes the following simultaneous surgery possible.

**Proof of Theorem 3.** Fix a proper 3-coloring of \(E\) with labels 1, 2, and 3. The closed vertex stars of the chosen vertices \(w\in W\) are disjoint, since their pairwise distances are at least five; in particular their link polygons are vertex-disjoint. Remove each \(w\), leaving a disk bounded by its link cycle of even length \(2k_w\geq4\). By the chordlessness hypothesis there is no preexisting edge whose endpoints are nonconsecutive vertices of that link. Every fan diagonal from \(u_w\) is therefore new. These diagonals can be drawn without crossings inside the disk and triangulate it. The surgeries thus give a simple sphere triangulation, with no duplicate edges and no overlaps between distinct filled disks.

Retain the original labels of the surviving vertices other than \(u_w\), and set each \(u_w\) to 0. Every newly added edge has some \(u_w\) as an endpoint. Therefore such edges create no equal nonzero adjacent pair, and the retained edges inherit their proper labels.

We verify all degrees of domination, always comparing with the original graph \(E\). Fix a surviving vertex \(x\). A possible loss of an original labeled neighbor is due to either a removed vertex \(w\) or a neighbor \(u_w\) now blank. If either occurrence affects \(x\), then \(d_E(x,w)\leq2\), where \(d_E\) denotes graph distance. The radius-two balls around distinct elements of \(W\) are disjoint, because otherwise there would be a path of length at most four between those elements. Hence a surviving vertex loses original labeled neighbors from at most one surgery. Within that surgery \(w\) and \(u_w\) had different original colors, as they were adjacent. Thus \(x\) loses at most one neighbor of each particular original color. In particular a vertex still carrying a nonzero label retains at least one neighbor of each of the other two colors, and sees its own color at itself.

For a vertex \(u_w\) now carrying label 0, its two original foreign colors both still occur on its neighbors: it had at least two neighbors of each, and can lose only the removed neighbor \(w\) from its own surgery. No other surgery affects it. Its own original color occurs on another vertex of the link of \(w\) at cyclic distance two from \(u_w\), because that link alternates between the two original colors other than \(c(w)\). The cyclic distance-two vertex exists in a link of length at least four, differs from \(u_w\), is nonconsecutive to \(u_w\), and is not removed or made blank by another surgery. The fan adds the edge from \(u_w\) to this vertex. It gives the third required color to the blank vertex.

Finally the blanks are pairwise nonadjacent: in the original graph any edge \(u_wu_{w'}\) would give a path of length three from \(w\) to \(w'\), and added edges lie entirely in one link polygon. We have obtained a dominating partial three-coloring with the stated independent blank set. \(\square\)

When \(W\) is nonempty these surgeries really leave the Eulerian class. In a link of length \(2k_w\), the two original consecutive link neighbors of \(u_w\) lose the edge to \(w\) and gain no diagonal; each of their degrees changes by \(-1\). The nonconsecutive link vertices lose that edge and gain exactly one fan edge, so their degrees are unchanged. The vertex \(u_w\) loses one edge and gains \(2k_w-3\) diagonals, an even net change of \(2k_w-4\). No vertex outside that link changes degree. Different surgery link polygons are disjoint, and therefore there are exactly two odd-degree vertices per surgery in the resulting graph. The theorem applies to arbitrary chordless even link sizes and to many separated surgeries at once. We do not assume the resulting triangulation remains 4-connected.

# 5. Triangle insertion closure

We prove the two allowed insertions separately. In this section an insertion identifies the triangular boundary of a triangulated disk with a face of the original triangulation. The internal vertices of the disk are new. The original vertices and edges are retained, including the three boundary edges. There are no edges from the new internal vertices to original vertices off the boundary.

**Eulerian insertion lemma.** Let \(D\) be the disk obtained by deleting one open triangular face of a simple Eulerian sphere triangulation \(S\). Prescribe partial labels 1, 2, 3, 0 on its three boundary vertices, with distinct nonzero labels whenever two or more are prescribed. Then the interior of \(D\) can be labeled so that every interior vertex sees all three nonzero labels in its closed neighborhood and no two adjacent vertices have the same nonzero label. No interior vertex is blank.

To prove this, first complete the three prescribed boundary labels to a bijective labeling of the boundary vertices with 1, 2, 3, giving the unused distinct labels temporarily to the boundary blanks. The proper 3-coloring of \(S\) can be permuted to match these three labels because that face has all three colors. If \(S=K_3\), the interior is empty and there is nothing to prove. Otherwise all vertices of \(S\) have even degree at least four, so every interior vertex in the proper 3-coloring has at least two neighbors of each foreign color. Restore the prescribed blanks by removing the temporary labels from the boundary only. There was exactly one boundary vertex of each color; each interior vertex can therefore lose at most one occurrence of either foreign color and still sees both, as well as its own color. Erasing colors cannot create an equal nonzero adjacent pair. This proves the lemma, even if all three prescribed boundary vertices were blank.

**Four-color insertion lemma.** Suppose \(S\) has a proper 4-coloring such that every closed neighborhood meets all four colors. If its boundary triangle is prescribed three distinct nonzero labels or two distinct nonzero labels and one blank, there is an extension to the interior of the disk satisfying the analogous interior domination condition and having independent blanks.

Permute the four colors to match the nonzero prescribed labels. If the boundary has one blank, map its remaining boundary color to 4; if the boundary has no blank, map the fourth unused color to 4. Now omit color 4 everywhere, namely make every vertex with that color blank. Each interior vertex saw all four colors in \(S\), and none of the edges incident to an interior vertex have been removed, so after the omission every interior closed neighborhood still meets 1, 2, and 3. Properness of the four-coloring ensures that every nonzero class and the blank set are independent within the disk. The prescribed boundary is unchanged.

**Proof of Theorem 4.** Start with a fixed dominating partial three-coloring of \(T\) having independent blanks. On the chosen face there are at most one blank and distinct nonzero labels, since its boundary vertices form a triangle. If the inserted triangulation is Eulerian, the first lemma applies, with no new blanks. If it has the stated proper four-coloring, the second lemma applies, possibly creating independent blanks only internally and without an adjacency between them and any blank boundary vertex. Original vertices are still dominated because their labels and all their old edges are unchanged, and new vertices are dominated by the appropriate lemma. There is no new edge from a new interior vertex to an old vertex off the boundary. Hence the resulting coloring has independent blanks, in addition to satisfying the three IDS requirements. Apply the same argument after each insertion to obtain the finite-sequence statement. \(\square\)

The four-color hypothesis used in this closure theorem is a known sufficient condition for three disjoint IDSs in \(S\) itself: after any one of the four colors is omitted, the other three independent color classes dominate. As a useful older example, if every vertex of a simple plane triangulation has odd degree, then in any proper 4-coloring every vertex sees the three other colors. Indeed, its cyclic link of odd length cannot be colored using just two colors. The Four Color Theorem supplies such a coloring; see [2, Section 4] for the use of all-odd degree and related conditions. This argument gives the needed local hypothesis, not a new claim about all-odd triangulations. Another example is \(K_4\). The content here is the controlled-boundary extension that allows those previously solved local pieces, and Eulerian pieces, to be combined along triangles with the new positive classes. It does not assert triangle insertion closure for arbitrary triangulations having three IDSs without further hypotheses.

# 6. Reproducibility and limitations

The accompanying `verify.py` is a standalone Python 3 exact finite regression using integer vertex identifiers, edge sets, face boundaries, and color labels. It checks the following instances independently of any numerical graph optimization.

1. Explicit frames with two odd faces and common boundary vertices give sphere triangulations with the specified two odd-degree centers. The code recovers the fixed color factor by identifying opposite vertices of adjacent triangular faces (an equivalent finite consistency check on face-label transport), deletes each common neighbor, bipartitions the retained frame, and verifies all three IDS requirements, with exactly one blank.
2. Coned subdivisions of cycle, tetrahedral, and wheel bases, for multiple assignments of path lengths, are checked for sphere face incidences, connectivity, absence of nonfacial triangles, and domination by the constructed labels. The tests include length-three-edge components that are cycles and trees and the 7-rim double wheel.
3. Fan surgeries are checked on even double wheels and on a larger Eulerian coned subdivision with two separated cap centers. The code checks the initial proper 3-coloring, the link cycles and distance conditions, actual edge modifications, resulting sphere incidences, domination, and independent blanks.
4. Both types of face insertion are tested on a triangulation with a blank boundary vertex and on a triangle with three nonzero labels. Original vertex labels are retained and all new vertices are checked. The Eulerian interior extension is also tested on a triangle with all boundary labels blank, using the precise local, rather than global, conclusion of its lemma.

The accompanying `verification.txt` records the deterministic output. These finite checks test the implementation of the constructions; the universal statements are proved in Sections 2–5 and do not depend on establishing any claim by a finite scan.

This note makes no claim of the full Goddard–Henning Question 1. It provides an all-orders positive subcase when exactly two odd vertices have a common neighbor, an infinite 4-connected constructive family, a local-surgery family, and a controlled triangle-insertion closure. The old Fisk frame, Eulerian colorability, old planar 3-tree and four-color sufficient cases, and the one-set size bound are not claimed as new. An original-source and recent-literature review and a bounded repository search were made before this work; this is an internal mathematical research note, not a referee report, and it does not establish absolute publication priority.

# References and checked source locations

[1] W. Goddard and M. A. Henning, *Independent domination, colorings and the fractional idomatic number of a graph*, Applied Mathematics and Computation **382** (2020), 125340. DOI: [10.1016/j.amc.2020.125340](https://doi.org/10.1016/j.amc.2020.125340). [Author manuscript, p. 9](https://people.computing.clemson.edu/~goddard/papers/fractIndepNoBibFinal.pdf#page=9), Question 1; pp. 9–10 discuss the triangulation question and the earlier treewidth constructions.

[2] F. Botler, C. G. Fernandes, and J. Gutiérrez, *Independent Dominating Sets in Planar Triangulations*, Electronic Journal of Combinatorics **31**(2) (2024), P2.12. DOI: [10.37236/12548](https://doi.org/10.37236/12548). [Publisher PDF](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v31i2p12/pdf/), p. 2 for the question and Eulerian case, Section 4 for earlier coloring-based sufficient cases.

[3] P. Francis, A. M. Illickan, L. M. Jose, and D. Rajendraprasad, *Independent Domination Number of Planar Triangulations*, Journal of Graph Theory **110**(4) (2025), 426–430. DOI: [10.1002/jgt.23285](https://doi.org/10.1002/jgt.23285). [Preprint, titled *Maximal Independent Sets in Planar Triangulations*, arXiv:2410.21808v1](https://arxiv.org/pdf/2410.21808v1), pp. 1–2, Theorem 1. This proves a bound on a single IDS, not the three-set statement.

[4] S. Fisk, *Geometric coloring theory*, Advances in Mathematics **24** (1977), 298–340. Historical source for the coloring-monodromy and frame structure; see the explicit attribution in [5, Section 2] and [7, p. 3]. We rely on the accessible later accounts for the historical frame statement, not on a claimed independent full-text inspection of the 1977 article.

[5] I. Izmestiev, *Color or cover*, [arXiv:1503.00605v3](https://arxiv.org/pdf/1503.00605v3) (2015). Definition 2.1 introduces the coloring monodromy, and the second proof of Theorem 1 on pp. 3–4 uses it for a sphere triangulation with two odd-degree vertices. This is the prior structural argument behind Lemma 2.1.

[6] Y. Asayama, R. Matsukawa, N. Matsumoto, and A. Nakamoto, *N-Flips in Triangulations with Two Odd Degree Vertices*, Graphs and Combinatorics **36** (2020), 469–490. DOI: [10.1007/s00373-019-02130-2](https://doi.org/10.1007/s00373-019-02130-2). Its role as another proof of the earlier frame description is reported by [7, p. 3]; the bibliographic record was checked, but the paywalled full article was not used in the proof.

[7] N. Matsumoto, A. Nakamoto, and K. Wakayama, *Kempe equivalence of 3-colorings of triangle-free annulus quadrangulations*, author-uploaded manuscript (8 April 2026), [author-posted full text](https://www.researchgate.net/publication/403622761_Kempe_equivalence_of_3-colorings_of_triangle-free_annulus_quadrangulations). DOI of the posted manuscript: [10.13140/RG.2.2.26511.96169](https://doi.org/10.13140/RG.2.2.26511.96169). Page 3 credits the 2-odd frame description to Fisk and cites [6] for another proof; Lemma 2.3 discusses a common degree-two vertex of the two odd faces in its distinct Kempe-equivalence setting.

The present work is a mathematical research note with independent internal checking. It is not represented as an externally reviewed article.
