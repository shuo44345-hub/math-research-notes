# Two classes of path-list multicolorable graphs and a sharp maximum-degree bound

## Abstract

For a finite simple graph, a path list multicoloring chooses \(r\) distinct colors at each vertex from its assigned list so that each color induces a linear forest. Chappell and Hartman conjectured that every planar graph admits this coloring when all lists have size \(3r\). We prove their conjecture for every subgraph of a stacked triangulation, with no bound on degree or on \(r\). Independently, we give a sharp universal maximum-degree bound: all graphs of maximum degree at most \(D\ge2\) are path \((q,r)\)-choosable exactly when \(2q\ge(D+1)r\). The latter follows from a stronger local list-size sufficient condition and in particular proves the conjecture for planar graphs of maximum degree at most five, for every \(r\). The general planar conjecture is not settled by these results.

## 1. Definitions and scope

All graphs are finite, simple and undirected. Let \(r\ge1\) be an integer. A list assignment \(L\) gives each vertex a finite set of available colors. A selection \(C(v)\subseteq L(v)\) with \(|C(v)|=r\) is a path list multicoloring if, for every color \(c\), the induced subgraph on \(\{v:c\in C(v)\}\) is a disjoint union of paths (including isolated vertices). In particular, every such induced subgraph must have maximum degree at most two **and** no cycles. We call \(G\) path \((q,r)\)-choosable when every assignment of lists of size \(q\) has a path list multicoloring.

The target is Conjecture 4.1 of Chappell and Hartman [1], which asks for path \((3r,r)\)-choosability of planar graphs for every positive integer \(r\). Their Theorem 2.1 treats \(r=1\), Theorem 3.4 treats outerplanar graphs with \(2r\)-element lists, and Theorem 4.7 treats infinitely many values of \(r\) for each fixed planar graph; none is a claim here. We use their induced-vertex-color convention, not edge linear arboricity, proper multicoloring, or a proper coloring whose pairs of color classes induce linear forests.

## 2. A sharp maximum-degree theorem

**Theorem 1 (local list bound).** Suppose that for each vertex \(v\),

\[
 |L(v)|\ge r,\qquad 2|L(v)|\ge(d_G(v)+1)r.
\tag{1}
\]

Then \(G\) has a path list multicoloring.

**Proof.** For any selection \(C\), define

\[
 a_v(c)=|\{u\in N_G(v):c\in C(u)\}|.
\]

First minimize \(E(C)=\sum_{uv\in E(G)}|C(u)\cap C(v)|\) over all selections. In an edge-minimizing selection, for every \(c\in C(v)\) and \(g\in L(v)\setminus C(v)\),

\[
 a_v(c)\le a_v(g),
\tag{2}
\]

because replacing \(c\) with \(g\) at \(v\) changes \(E(C)\) by \(a_v(g)-a_v(c)\). Also \(\sum_c a_v(c)=d_G(v)r\), summing over all available colors anywhere. If \(d_G(v)\le2\) there is no selected color of degree at least three. If \(d_G(v)\ge3\) and some selected color has at least three neighbors using it, (2) implies

\[
 d_G(v)r\ge3(|L(v)|-r+1)
 \ge \tfrac32(d_G(v)-1)r+3>d_G(v)r.
\]

Thus every edge-minimizing selection has each color subgraph of maximum degree at most two.

Among the edge-minimizing selections choose one minimizing the total number of cycle components across all colors. Suppose there is a cycle of color \(c\). For a vertex \(v\) on it put

\[
 S_v=\sum_{h\in C(v)\setminus\{c\}}a_v(h).
\]

We have \(a_v(c)=2\). Every unselected color in \(L(v)\) has count at least two by (2). Call a color bad at \(v\) if it occurs on a neighbor but is outside \(L(v)\), or if it is in \(L(v)\setminus C(v)\) and its count is at least three. Each such distinct color uses at least one incidence beyond the two incidences of \(c\), the \(S_v\) incidences of other selected colors, and the baseline two for each unselected list color. Therefore the number of bad colors is at most

\[
 d_G(v)r-2- S_v-2(|L(v)|-r).
\tag{3}
\]

Take consecutive vertices \(u,v\) of the \(c\)-cycle. At least \(r-1-S_u\) colors in \(C(u)\setminus\{c\}\) have \(a_u(g)=0\). Each such color \(g\) occurs on a neighbor of \(v\). It cannot be selected at \(v\), since \(a_u(g)=0\). If it belongs to \(L(v)\) and has \(a_v(g)=2\), replace \(c\) by \(g\) at \(v\). This remains an edge minimum, so every color still has maximum degree at most two. The \(c\)-cycle has been broken; the only possible new cycle is a \(g\)-cycle through \(v\). Since the cycle count cannot decrease, a new cycle must occur. It must use both \(g\)-neighbors of \(v\), one of which is \(u\). But before the change \(u\) was isolated in the \(g\)-subgraph and afterwards has only one \(g\)-neighbor, namely \(v\). This is impossible. Thus every one of these zero-count colors at \(u\) is bad at \(v\).

Combining with (3) yields

\[
 S_u-S_v\ge2|L(v)|-(d_G(v)+1)r+1\ge1.
\]

Interchanging \(u,v\) gives \(S_v-S_u\ge1\), a contradiction. There can be no cycle. Since all color subgraphs have maximum degree at most two, each is a linear forest. \(\square\)

**Corollary 2 (sharp universal threshold).** For integers \(D\ge2\) and \(q,r\ge1\), every graph of maximum degree at most \(D\) is path \((q,r)\)-choosable if and only if \(2q\ge(D+1)r\).

**Proof.** Sufficiency follows from Theorem 1; its local conditions hold, including \(q\ge r\). For necessity give every vertex of \(K_{D+1}\) the same \(q\)-element list. A color is used at most twice, since three vertices of a clique induce a triangle. Thus the required \((D+1)r\) color occurrences are at most \(2q\). For \(D=0,1\) the universal threshold instead is simply \(q\ge r\), because a graph of maximum degree at most one is already a linear forest. \(\square\)

This is a universal bound over all graphs, not a characterization for each individual graph. For \(q=3r\), it includes every graph of maximum degree at most five. The obstruction \(K_7\) at \(D=6\) is not planar and does not refute the planar conjecture. The first minimization is the usual kind of defective-coloring argument descending from Lovasz's decomposition theorem [2]; it is the additional cycle-minimization and zero-count comparison that give the multicoloring conclusion here.

## 3. Stacked triangulations

A rooted stacked triangulation starts with a triangle drawn with a designated internal face and repeatedly inserts a new vertex into an internal triangular face, connecting it to exactly the three corners of that face. This operation replaces that face by three internal triangular faces. We use the definition by construction, so no completion or embedding theorem for arbitrary partial 3-trees is needed.

**Theorem 3.** Every subgraph of a rooted stacked triangulation is path \((3r,r)\)-choosable for every positive integer \(r\).

**Proof.** It is enough to color the full stacked triangulation: any list assignment on a subgraph extends arbitrarily to its supergraph, and restriction of a linear forest after deleting vertices or edges is a linear forest. Use a fixed stacking sequence. At every intermediate colored graph, maintain the following invariants in addition to selecting \(r\) list colors at every existing vertex.

* Each internal triangular face has no color on all three corners. For a face with corners \(x_1,x_2,x_3\), let \(s\) count colors on exactly two corners. We have \(s\le r\).
* Each internal face reserves exactly \(r-s\) colors that are present at precisely one of its corners. Such a reservation is a token assigned to that corner and color.
* For every existing vertex \(v\) and every \(c\in C(v)\), its current degree in color \(c\) plus the number of tokens assigned to \((v,c)\) over all internal faces is at most two.

For the starting triangle choose the three \(r\)-sets pairwise disjoint by successive selection from lists of size \(3r\). Here \(s=0\), and we may give the sole internal face any \(r\) unique colors as reservations. All current degrees are zero and the token bound holds.

Now insert a new vertex \(z\) in a face with corners \(x_1,x_2,x_3\), retaining all tokens on other faces. Write \(K=r-s\) for this face's token count. The union of its boundary colors has size \(3r-s\), so forbidding all boundary colors except the \(K\) reserved colors forbids exactly \(2r\) colors. Choose an \(r\)-set \(C(z)\) from the remaining colors of its list. A chosen boundary color is reserved, hence occurs at exactly one corner; it adds just one new same-color edge at \(z\) and consumes the token for that old corner and color. Write \(t_i\) for the number of chosen colors also present at \(x_i\), and \(t=t_1+t_2+t_3\le K\). The other \(r-t\) chosen colors are fresh, meaning absent from this face's boundary (not necessarily absent globally).

Label the three new faces by \(i\), where face \(i\) omits \(x_i\) and contains \(z\) and the two other old corners. Let \(s_i\) be the number of colors shared by those two old corners. Then \(\sum_i s_i=s\). The new face \(i\) has precisely \(s_i+t-t_i\) shared colors and no triple color. Since \(s+t\le r\), its required reservation count \(r-s_i-t+t_i\) is nonnegative.

For each of the \(t_i\) shared new colors of \(z\) that occurred at \(x_i\), place a token at \(z\) in face \(i\): in this face the color occurs only at \(z\), and its current degree at \(z\) is one. The remaining demands of the three faces are

\[
 D_i=r-s_i-t,\qquad K-t\le D_i\le r-t.
\tag{4}
\]

There are \(K-t\) unused old tokens. Each has a unique old corner, occurs in the two child faces containing this corner, and remains unique there because its color was not chosen at \(z\). Transfer each token to either one of these two faces, without copying it. This cannot exceed any face's demand, since each \(D_i\) is at least the total number \(K-t\) being transferred.

Denote the residual demands by \(D'_i\). They satisfy \(0\le D'_i\le r-t\) and

\[
 \sum_i D'_i=3r-s-3t-(K-t)=2(r-t).
\]

Every fresh color of \(z\) is unique in every child face and currently has no same-color neighbor at \(z\). Assign each of the \(r-t\) fresh colors a token at \(z\) in exactly two distinct child faces. To meet the residual demands, prescribe \(r-t-D'_i\) fresh colors to omit face \(i\): these are nonnegative integers and their sum is \(r-t\). Partition the fresh colors into the three specified omission sets, which realizes the demands exactly.

The new faces thus satisfy the invariants. The token bound for older vertices is preserved: every consumed old token is replaced by exactly one current edge, and every unconsumed token is transferred only once. The new vertex has at most two units per color, with degree one and one token for a shared color, or degree zero and two tokens for a fresh color. All other faces and degrees are unchanged. Induction proves the degree bound throughout and at the end.

Finally no color cycle can be created. When \(z\) is inserted it has at most one earlier neighbor in each of its chosen colors, and the initial triangle has pairwise disjoint palettes. If a color cycle existed at the end, its latest vertex in the stacking sequence would have two earlier neighbors of that color, a contradiction. This proves the required induced-linear-forest property. \(\square\)

These graphs can have unbounded maximum degree (for example, repeatedly insert a vertex into a face containing a fixed boundary edge), and include nonouterplanar graphs such as \(K_4\). Theorem 3 is therefore not a consequence of the maximum-degree-five case or of the outerplanar theorem.

## 4. Prior results and verification

The single-color-selection case of the maximum-degree threshold is classical: Borodin, Kostochka and Toft [3, Section 4, Corollary 5'] established a stronger degree-condition result for a single selection; Chappell, Gimbel and Hartman [4, Theorems 2.1–2.2] explicitly gave the resulting path choosability bound (excluding the appropriate complete-graph or cycle components at the borderline). Theorem 1 above deals with simultaneous \(r\)-element selections and does not assert an extension of their sharper exceptional-component result. Neither classical vertex partition into bounded-degree subgraphs nor fractional vertex linear arboricity (a weighted covering by induced linear forests [5]) asserts the specified arbitrary-list, fixed-multiplicity property. Gu and Xu's recent negative result [6] concerns **proper** planar list multicoloring, which requires disjoint adjacent palettes and does not imply a counterexample to path list multicoloring.

Targeted literature and public-code searches did not locate the stated arbitrary-\(r\) degree theorem or stacked-triangulation extension. This is not an assertion of exhaustive priority. Both proofs are finite mathematical arguments for unbounded parameter ranges. The accompanying deterministic regression is only a consistency check of the respective constructions and degree/cycle conditions, not a finite-search proof. The general planar case of [1, Conjecture 4.1] remains outside the scope of this note.

## References

[1] G. G. Chappell and C. Hartman, Path Choosability of Planar Graphs, Electronic Journal of Combinatorics 25(4) (2018), P4.33. DOI: 10.37236/7139. https://www.combinatorics.org/ojs/index.php/eljc/article/download/v25i4p33/pdf/

[2] L. Lovasz, On decomposition of graphs, Studia Scientiarum Mathematicarum Hungarica 1 (1966), 237–238. Bibliographic record in the author's publication list: https://lovasz.web.elte.hu/public23.pdf

[3] O. V. Borodin, A. V. Kostochka and B. Toft, Variable degeneracy: extensions of Brooks' and Gallai's theorems, Discrete Mathematics 214 (2000), 101–112. https://kostochk.web.illinois.edu/docs/2000/dm2000BoTof.pdf

[4] G. G. Chappell, J. Gimbel and C. Hartman, Thresholds for Path Colorings of Planar Graphs, author preprint, November 18, 2005. Published in Topics in Discrete Mathematics (2006), 435–454, DOI: 10.1007/3-540-33700-8_21. https://www.cs.uaf.edu/~chappell/papers/path2col/path2col.pdf

[5] L.-C. Zuo, J.-L. Wu and J.-Z. Liu, The Fractional Vertex Linear Arboricity of Graphs, Ars Combinatoria 81 (2006), 175–191. Definition 2.1. https://cfc.nankai.edu.cn/_upload/article/files/c6/e1/a2c52bf04b1896f59003b5993582/32b8abdd-a835-41b0-b649-6ca1c86d4faa.pdf

[6] Y. Gu and R. Xu, The strong fractional choice number can exceed the choice number by an arbitrarily large amount, arXiv:2611.03236v3, Theorem 1.4, proper list multicoloring. https://arxiv.org/pdf/2611.03236v3
