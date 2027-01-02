---
title: "The support tau-tilting count of a unary-binary arbor"
date: "2 January 2027"
---

# Abstract

We prove Conjecture 5.2 of Chapoton's 2025 paper on arbors: the number of basic support $\tau$-tilting objects of the associated gentle bound quiver is the number of lattice points in the arbor polytope, for every unary-binary arbor and every allowed orientation. The proof uses the established correspondence with Stokes complexes and serpent nests. In a quadrangulation built from the rooted tree, the local serpent counts have a simple description by two Boolean endpoint indicators on each internal diagonal. Their generating polynomial for the unmatched endpoint balance obeys precisely the recursion for the lattice-point defect polynomial after a shift of its argument. The argument is uniform in the size and shape of the tree. The existing correspondence theorems and a recent independent lattice-point counting formula are credited explicitly. The more refined Conjecture 5.3 about triangles of invariants is not addressed here.

# 1. Statement and scope

Let $t$ be a nonempty finite rooted tree. Every vertex carries exactly one label, and each vertex has zero, one, or two children; this is a unary-binary arbor in [1, Section 5]. Write $V(t)$ for its vertex set, $n=|V(t)|$, $r$ for its root, and $D(v)$ for the set of descendants of $v$ including $v$ itself. We use the defining polytope of [1, equation (1)], in this special case:

$$Q_t=\left\{x\in\mathbb R_{\geq0}^{V(t)}:\ \sum_{w\in D(v)}x_w\leq |D(v)|\quad(v\in V(t))\right\}.$$

The underlying set of the poset $P_t$ is $Q_t\cap\mathbb Z^{V(t)}$; the partial order is coordinatewise comparison. We only need its cardinality.

Choose a planar embedding of $t$. In the bound quiver $G_t$, the vertices are the vertices of $t$, and each tree edge is an arrow. At a binary vertex, one child arrow points into the vertex and the other points out, according to the top-to-bottom convention of [1, Section 5]. Their composition is a zero relation. At a unary vertex the child arrow may have either orientation. These are exactly the choices allowed in [1]. The algebra is finite-dimensional since the underlying graph is a tree, and it is gentle (see [1, Lemma 5.1]).

**Theorem 1.** For every such arbor and allowed choice of arrows, the number of isomorphism classes of basic support $\tau$-tilting objects for $G_t$ is $|P_t|$. In particular it is independent of the allowed orientation choices. This proves [1, Conjecture 5.2] in full, using its ordinary support $\tau$-tilting convention (basic objects up to isomorphism, or equivalently facets of the support $\tau$-tilting complex).

The paper [1, Section 5.1] already identifies its setup with compatible quadrangulations and their Stokes polytopes. Its small-size computations, including the example with $33$ objects on four vertices, are prior evidence. The chain case is classical: the support $\tau$-tilting complex of an oriented path is a simplicial associahedron [4, Example II.15], and its facet count and the corresponding lattice count are Catalan numbers. The new argument is for general branched unary-binary arbors, of unrestricted size.

# 2. A realization by squares

We specify the quadrangulation used below, in order to control both the arrow orientations and the possible paths of serpents. Start with a square $C_*$, called the cap. On one boundary edge of it glue a new square $C_r$. Call their shared edge $e_r$. Recursively, for each vertex $v$ whose square $C_v$ has been attached along its incoming edge $e_v$, use sides of $C_v$ adjacent to $e_v$ to attach the squares of its children. If there are two children, use both adjacent sides, so these two new gluing edges are opposite sides of $C_v$. If there is one child, either adjacent side may be chosen. An edge used to attach $C_w$ is denoted $e_w$.

The construction produces a disk of $n+1$ quadrilateral cells with $n$ internal edges $e_v$. Its boundary is a cycle of $2n+4$ vertices: each gluing along a single boundary edge replaces that edge by three edges, inserting two new vertices. The cells can equivalently be drawn in a convex polygon with those vertices in the same cyclic order. Indeed, insertion of the two new vertices between the endpoints of a boundary edge followed by retaining that edge as an internal diagonal preserves the noncrossing property of the previously drawn diagonals and separates the new quadrilateral. Thus this is a quadrangulation in the usual combinatorial sense; no metric assumption about squares is needed. The cap is a leaf in the dual tree of cells.

Use the dissection bound-quiver convention of [4, Section 2.1.2]: its vertices are internal diagonals; counterclockwise consecutive internal sides of a cell give an arrow, and three consecutive internal sides in the same cell give the corresponding zero relation. At a binary $v$, the three internal sides occur consecutively, the middle one being $e_v$. The child sides are opposite, so they have no arrow directly between them. The three sides give one arrow into $e_v$, one out, and their composition is the specified zero relation. Assign the two children to the respective sides in their prescribed order. At a unary $v$ either orientation of its child arrow is realized by the choice of adjacent side. For a leaf there is only its incoming side. The cap also has just one internal side. All the arrows arise in this way, and no other cell yields a zero relation. Hence the dissection bound quiver is precisely $G_t$, including the prescribed orientations and relations. Denote the resulting quadrangulation by $\mathcal Q(t)$.

The reduced non-kissing complex of a dissection bound quiver is its accordion complex [4, Example II.15], and the support $\tau$-tilting complex is isomorphic to that reduced complex [4, Theorem II.46]. For a quadrangulation the accordion complex is the Stokes complex. By Manneville's theorem [3, Theorem 6], its facets are counted by serpent nests. These are existing correspondences; we use them, and do not reprove their representation-theoretic or geometric parts. In particular,

$$\#\{\text{basic support }\tau\text{-tilting objects of }G_t\}
=\#\{\text{serpent nests in }\mathcal Q(t)\}.$$

# 3. Boolean endpoints describe the nests

We use the original local-pattern description of serpent nests [2, Section 4]. A serpent is a path of cells in the dual tree with at least one crossed internal edge, such that each turn inside an intermediate cell connects adjacent sides. In a nest there is at most one terminal segment at each side of a cell. The local pattern records each such terminal indicator and the number of transit segments between each adjacent pair of sides. Two realizations with equal patterns in every cell represent the same nest. This is the equivalence in [2]; it is important not to count different arbitrary matchings of the strands across an internal side as different nests.

Manneville's theorem is stated in terms of compatible serpents. Its local description [3, Section 3.1 and Figure 5] gives the corresponding canonical valid pattern: at each side of a cell, the strands turning toward the first endpoint form one consecutive group, then comes an optional terminal strand, then the group turning toward the second endpoint. This is the order of strands along the side. The two turning groups (when present) are drawn near their respective corners, and the terminal strand stops inside the cell. Thus the assigned nonnegative transit multiplicities and the single optional terminal determine the side pattern. The gluing must match the strands in physical order across a shared side. In particular, patterns with equal numbers of strands on the two sides glue to the compatible representative, as illustrated by [3, Figure 5]; one can also use the local-pattern equivalence and gluing rule of [2, Section 4.2, Proposition 4.8]. We use this established local enumeration, not the more refined triangle conjectures.

In the quadrangulation of Section 2, the only two-side transits in $C_v$ connect $e_v$ with a child side. Two child sides at a binary cell are opposite and cannot be joined by a serpent turn. Consequently each serpent, oriented toward the cap, follows a chain of parent-child sides. Its two terminal segments lie at the downstream and upstream ends of that chain, respectively. The cap has no transit.

For each $v\in V(t)$ let

- $d_v\in\{0,1\}$ indicate a terminal in $C_v$ at the side $e_v$ (the downstream side);
- $u_v\in\{0,1\}$ indicate a terminal at $e_v$ in its other incident cell (the upstream side);
- $k_v\in\mathbb Z_{\geq0}$ be the number of strands crossing $e_v$.

For a child $w$ of $v$, its upstream terminal is in $C_v$. Of the $k_w$ strands crossing the child side, $u_w$ end there and the remaining $k_w-u_w$ turn toward $e_v$. These are all possible transits. The balance at the parent side is therefore

$$k_v=d_v+\sum_{w\text{ child of }v}(k_w-u_w).$$

Put $b_v=k_v-u_v$. This is nonnegative. Subtracting $u_v$ from the preceding equation and inducting from the leaves gives

$$b_v=d_v-u_v+\sum_{w\text{ child of }v}b_w
=\sum_{w\in D(v)}(d_w-u_w). \tag{1}$$

At the cap every strand crossing $e_r$ must terminate. Hence $k_r=u_r$, or $b_r=0$.

**Lemma 2.** Serpent nests in $\mathcal Q(t)$ are in bijection with pairs of Boolean indicators $(d_v,u_v)_{v\in V(t)}$ such that

$$b_v=\sum_{w\in D(v)}(d_w-u_w)\geq0\quad(v\in V(t)),\qquad b_r=0. \tag{2}$$

**Proof.** Necessity was just shown. Conversely suppose that the indicators satisfy (2). Assign $k_v=b_v+u_v$, and in $C_v$ assign exactly $b_w$ transits between its parent side $e_v$ and each child side $e_w$. Assign the prescribed terminals. The total number of endpoints along each side agrees with $k_v$ or $k_w$: along $e_v$ in $C_v$ this follows from (1), and along $e_w$ in $C_v$ the number is $b_w+u_w$. In the cap the count is $u_r=k_r$. Every count is nonnegative. All required transits are between adjacent sides.

These are valid local patterns: in a binary cell the two bundles can be placed at the two distinct corners of the incoming side, with its terminal if present between them. In a unary cell just one such bundle is used; in a leaf or the cap only a terminal is possible. Each child-side terminal, if present, is between the two corner groups, the unused group having size zero. These are exactly the valid arrangements described above. Choose ordered marks on each shared side and glue corresponding marks. No path branches, and at every transit a path continues monotonically up the rooted tree. A path cannot return to a previous cell or form a cycle. It begins and ends at the stipulated terminals and traverses at least one internal edge. Two copies of the same serpent would have two terminals on the same side of one cell, which is impossible. The local valid patterns and the ordered gluing give the nest in the sense of [2,3]. Equivalently, in the local-pattern class the choice of how to name strands is immaterial. Its endpoint bits are the given ones.

Finally (1) determines every $k_v$, and each possible transit count was prescribed as $b_w$. Thus these endpoint bits determine every local pattern. The construction is inverse to recording the endpoint indicators. $\square$

No compatibility of serpents is inferred solely from the fact that they are paths: it is the local ordering and the equal counts at every internal side that give the compatible nest. The absence of child-to-child turns is essential to the form of (1).

# 4. Matching polynomial recurrences

For the subtree rooted at $v$ define $T_v(z)$ by summing $z^{b_v}$ over all pairs of endpoint bits on that subtree satisfying the nonnegative subtree balances in (2), but without imposing total balance zero for this subtree. Its coefficients are finite nonnegative integers. At the full tree the cap imposes balance zero, and Lemma 2 gives

$$N_t:=\#\{\text{serpent nests in }\mathcal Q(t)\}=T_r(0). \tag{3}$$

Set $H_v(z)=\prod_{w\text{ child of }v}T_w(z)$, with the empty product equal to $1$. For the two new endpoint bits at $v$, the difference $d_v-u_v$ has values $-1,0,1$ with multiplicities $1,2,1$. By (1), this difference is added to the sum of child balances. The only negative total possible is $-1$, obtained when all child balances are zero and the difference is $-1$. Removing that term gives the polynomial recurrence

$$T_v(z)=\frac{(1+z)^2H_v(z)-H_v(0)}{z}. \tag{4}$$

In particular $T_v(z)=2+z$ at a leaf. This recursion counts endpoint choices, not arbitrary pairings of paths.

On the lattice side, for $v\in V(t)$ write $t_v$ for its subtree and define the defect polynomial

$$L_v(y)=\sum_{x\in P_{t_v}} y^{\,|D(v)|-\sum_{w\in D(v)}x_w}.$$

All exponents are nonnegative by the defining subtree inequality. Fix a legal lattice assignment on every child subtree, and let $s$ be the sum of their defects. The coordinate at $v$ can be any integer in $[0,1+s]$, since $|D(v)|=1+\sum_w|D(w)|$. The new defect can therefore take each integer value in $[0,1+s]$ once. Thus, putting $J_v(y)=\prod_{w\text{ child of }v}L_w(y)$, we have

$$(1-y)L_v(y)=J_v(1)-y^2J_v(y). \tag{5}$$

Equation (5) also holds for a leaf, when $L_v(y)=1+y$. The quotients in (4) and (5) are polynomial identities, including at their removable evaluation points.

**Proposition 3.** For every vertex $v$,

$$T_v(z)=L_v(1+z). \tag{6}$$

**Proof.** At a leaf the identity is $2+z=1+(1+z)$. Suppose it holds for the children of $v$. Substitute $y=1+z$ into (5):

$$L_v(1+z)=\frac{(1+z)^2\prod_w L_w(1+z)-\prod_w L_w(1)}{z}.$$

By the induction hypothesis this is the right side of (4). The induction proves the identity. $\square$

Evaluate (6) at the full root with $z=0$. By (3),

$$N_t=T_r(0)=L_r(1)=|P_t|.$$

Combining with the known correspondences in Section 2 establishes Theorem 1.

# 5. Relation to a prior endpoint-counting formula

The Boolean description also explains precisely how this enumeration relates to a recent independent lattice-point formula. Order the vertices of $t$ by the descendant relation, with a descendant below an ancestor. Every order ideal is a disjoint union of complete descendant subtrees, so the ideal inequalities of the preorder polytope for this order are equivalent to the defining inequalities of $Q_t$.

For endpoint bits in Lemma 2 put

$$a_v=1+u_v-d_v.$$

Then $a_v\in\{0,1,2\}$, and (2) is equivalent to $a\in Q_t$ and $\sum_v a_v=n$. For $a_v=0$ or $2$ there is a unique pair $(d_v,u_v)$; for $a_v=1$ there are two. Consequently

$$N_t=\sum_{\substack{a\in Q_t\cap\{0,1,2\}^{V(t)}\\\sum_v a_v=n}}2^{|\{v:a_v=1\}|}. \tag{7}$$

The same lattice-point formula for $|P_t|$ follows directly from Zhong [5, Theorem 1] by evaluating the support enumerator at all variables equal to $1$. Equivalently the pairs $(\{v:u_v=1\},\{v:d_v=1\})$ obey exactly the subtree Hall conditions for matched ancestor targets and descendant resources, as in [5, Proposition 2]. More strongly, [5, Theorem 5 and Corollary 6] already imply (4)–(6) for their weighted ternary assignment counts, using $T_v(w)=2^{|D(v)|}C_{t_v}(w/2,1/4)$ in their notation. The new step is identifying those counts with serpent nests of the constructed quadrangulations. These prior algebraic-combinatorial identities are not new here. Our endpoint-to-serpent description connects them to the support $\tau$-tilting count in [1, Conjecture 5.2]. Equations (4)–(6) already give a self-contained proof of the needed lattice-count equality, independent of [5].

# 6. Prior results and finite checks

Chapoton's original paper [1] introduces the arbor enumeration recursions and states the Stokes reformulation. The local serpent equivalence and the open-nest gluing method are in [2]; the established bijection between serpent nests and maximal compatible dissections is [3, Theorem 6]. The non-kissing / support $\tau$-tilting identification is [4]. All these are used as prior results. The new step is Lemma 2, identifying serpent nests with endpoint choices in the constructed quadrangulations. The recurrence comparison (4)–(6) supplies a self-contained proof of the needed specialization of the prior lattice-point identity in [5, Theorem 5 and Corollary 6]. We make no priority claim for the known correspondence theorems, the general support enumerator identities of [5], the earlier chain cases, or the finite examples.

The later work of Athanasiadis [6, Theorem 1.3] proves [1, Conjecture 3.1] concerning reversed linear arbors and their Ehrhart and zeta polynomials. The subsequent study of preorder polytopes [7] and the gamma-positivity result [5] concern different assertions from the support $\tau$-tilting enumeration posed in [1, Conjecture 5.2]. In particular the numbering of conjectures in [7] is distinct. We consider no assertion about the refined $F$-triangle or the transmuted $M$-triangle in [1, Conjecture 5.3].

The accompanying standard-library Python program independently checks polynomial recurrences and their shifts on finite ordered unary-binary shapes, and directly enumerates lattice assignments and endpoint bits at small sizes. It also constructs the quadrangulations in a cyclically ordered polygon for all allowed unary orientations at smaller sizes, enumerates the compatible chords and their maximal noncrossing sets, and compares their number with the lattice count. The four-vertex example of [1] and the old Catalan chain counts are included. These exact computations are illustrations and regression checks only; the proof above covers every size and shape.

The targeted documentation and title/abstract search found no matching prior proof of the full literal arbor/support $\tau$-tilting cardinality statement beyond the cited ingredients. This is a bounded search statement, not a claim of absolute priority. This note is AI-assisted and has undergone independent internal mathematical review; it is not externally peer reviewed.

# References

[1] F. Chapoton, *On posets and polytopes attached to arbors*, Mathematica Scandinavica **131** (2025), no. 3. DOI [10.7146/math.scand.a-159563](https://doi.org/10.7146/math.scand.a-159563). [arXiv:2503.04247v2](https://arxiv.org/abs/2503.04247v2), equation (1), Sections 1 and 5, Lemma 5.1, Conjectures 5.2 and 5.3. The version pinned here is dated 25 August 2025.

[2] F. Chapoton, *Stokes posets and serpent nests*, Discrete Mathematics and Theoretical Computer Science **18** (2016), no. 3, paper 18, 30 pp. DOI [10.46298/dmtcs.1382](https://doi.org/10.46298/dmtcs.1382). [arXiv:1505.05990](https://arxiv.org/abs/1505.05990), Section 4, especially the definition by local patterns and Section 4.2, Proposition 4.8.

[3] T. Manneville, *The serpent nest conjecture for accordion complexes*, European Journal of Combinatorics **67** (2018), 230--238. DOI [10.1016/j.ejc.2017.08.005](https://doi.org/10.1016/j.ejc.2017.08.005). [arXiv:1704.01534v2](https://arxiv.org/abs/1704.01534v2), Section 3.1, Figure 5, and Theorem 6.

[4] Y. Palu, V. Pilaud, P.-G. Plamondon, *Non-kissing complexes and tau-tilting for gentle algebras*, Memoirs of the American Mathematical Society **274** (2021), no. 1343. DOI [10.1090/memo/1343](https://doi.org/10.1090/memo/1343). [arXiv:1707.07574v4](https://arxiv.org/abs/1707.07574v4), Section 2.1.2, Example II.15 and Theorem II.46.

[5] Y. Zhong, *Gamma-positivity of support enumerators of preorders*, [arXiv:2611.16858v1](https://arxiv.org/abs/2611.16858v1), 12 November 2026, Theorems 1 and 5, Proposition 2 and Corollary 6.

[6] C. A. Athanasiadis, *Lattice point enumeration of polytopes associated to integer compositions*, Annals of Combinatorics (2026). DOI [10.1007/s00026-026-00812-2](https://doi.org/10.1007/s00026-026-00812-2), Theorem 1.3.

[7] C. A. Athanasiadis and F. Chapoton, *Polytopes and posets associated to preorders*, [arXiv:2605.26916v1](https://arxiv.org/abs/2605.26916v1), 26 May 2026.
