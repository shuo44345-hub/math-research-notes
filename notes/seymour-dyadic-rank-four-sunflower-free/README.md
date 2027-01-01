# A rank-four sunflower-free case of Seymour's dyadic conjecture

*AI-assisted research note, 1 January 2027. Internal mathematical verification; not external peer review.*

## Abstract

Let \(\mathcal C\) be a finite nontrivial ideal clutter whose members have size at most four. Suppose that no three distinct four-element members have all three pairwise intersections equal to the same singleton. We prove that \(\mathcal C\) satisfies Seymour's dyadic conjecture for every nonnegative integral weight vector. The proof reduces a maximal face failing dyadic row generation to a linear four-uniform family, then uses the lattice of an unsigned graph incidence matrix. We explain the relation to the previous general face-chain method of Guenin--Tunçel and Alghasi--Guenin--Tunçel, and give a connected nonbinary example not covered by the previous member--blocker intersection bound. The full rank-four conjecture and the arbitrary ideal-clutter conjecture remain open here.

## 1. Statement and perspective

A clutter \(\mathcal C\) on a finite ground set \(E\) is a family of subsets in which no distinct members contain one another. It is nontrivial if it is neither empty nor the family consisting of the empty set. Write \(\chi_S\) for the incidence vector of \(S\subseteq E\) and \(M\) for the matrix with rows \(\chi_S\), \(S\in\mathcal C\). Its covering polyhedron and the packing problem with capacities \(w\in\mathbb Z_{\geq0}^{E}\) are
\[
 P=\{x\in\mathbb R^E:x\geq0,\ Mx\geq\mathbf1\},
 \qquad
 \max\{\mathbf1^{\mathsf T}y:y\geq0,\ M^{\mathsf T}y\leq w\}.
\]
We say that \(\mathcal C\) is ideal if \(P\) is integral. Denote by \(b(\mathcal C)\) its blocker, the family of inclusion-minimal sets meeting all members. The vertices of an ideal covering polyhedron are precisely the vectors \(\chi_B\) with \(B\in b(\mathcal C)\).

Let \(\mathbb D=\mathbb Z[1/2]\) be the dyadic rationals. Seymour's conjecture, attributed to 1975 by Schrijver [1] and stated in weighted form in [3, Section 1.3] and [4, Conjecture 1], predicts a dyadic optimal packing for every ideal clutter and every integral nonnegative \(w\). The general unweighted formulation also appears in [2, Conjecture 1.1].

**Theorem 1.** Suppose \(\mathcal C\) is a finite nontrivial ideal clutter with
\[
 |S|\leq4\qquad(S\in\mathcal C).
\]
Assume that there do not exist three distinct members \(S,T,U\) of size four and an element \(e\in E\) such that
\[
 S\cap T=S\cap U=T\cap U=\{e\}.
\]
Then for every \(w\in\mathbb Z_{\geq0}^{E}\) the packing problem has an optimal solution in \(\mathbb D^{\mathcal C}\).

In particular it suffices that each element belong to at most two four-element members; there is no restriction on the number of shorter members through an element. The actual hypothesis of the theorem is the weaker exclusion of a sunflower with three four-element petals and singleton core.

The case of optimal value two is known [2; 3, Section 1.3]. Guenin--Tunçel [3, Theorem 5.1] prove total dual dyadicity if every member \(S\) and blocker member \(B\) satisfy \(|S\cap B|-1\in\{0,1,2,4,8,\ldots\}\). Their Corollary 5.2 includes the intersection bound three for arbitrary ideal clutters and five for binary ideal clutters. In [4, Theorem 1.1 and Proposition 13], further sufficient conditions concern local integral corners of binary clutters. The new step below is a reduction of any maximal face with a failure of dyadic row generation, in the rank-four setting, to a *linear* four-uniform family. The old face-chain and dyadic-generation framework is not new.

## 2. A maximal bad face

For all constraints use the orientation \(Ax\geq b\), where \(A\) consists of the rows of \(M\) and the coordinate unit rows, and \(b\) is one on the clutter rows and zero on the coordinate rows. For a nonempty face \(F\) of \(P\), let \(I(F)\) be the indices of the constraints tight everywhere on \(F\), and let \(A_F\) be the matrix of those rows. Call \(F\) **good** if
\[
 \operatorname{span}_{\mathbb R}(\operatorname{rows}A_F)
 \cap\mathbb Z^E
 \ \subseteq\
 \operatorname{span}_{\mathbb D}(\operatorname{rows}A_F).
 \tag{1}
\]
Here and below spans allow signed coefficients. Condition (1) is the dyadic generating-set-for-subspaces condition. It also gives the same inclusion with \(\mathbb D^E\) in place of \(\mathbb Z^E\), by multiplication by a power of two.

We use the following local argument, a direct form of the tilt-constraint and face-chain principles of [3, Theorem 2.2 and Proposition 3.1] and [4, Theorem 5.1]. We give it explicitly.

**Lemma 2.** If a face \(F\) of an integral \(P\) is maximal under inclusion among faces that are not good, and \(G\) is an immediate superface of \(F\), then there do not exist \(\rho\in\mathbb Z^E\cap\operatorname{aff}(G)\) and \(i\in I(F)\setminus I(G)\) for which
\[
 |a_i^{\mathsf T}\rho-b_i|=2^j,\qquad j\in\mathbb Z_{\geq0}.
 \tag{2}
\]

**Proof.** Choose an integral \(v\in F\), which exists because \(P\) is integral, and put \(d=\rho-v\). Then \(A_Gd=0\), but \(a_i^{\mathsf T}d\ne0\). Since \(G\) has dimension \(\dim F+1\), the row space of \(A_G\) has codimension one in that of \(A_F\). It is exactly the kernel of the functional \(z\mapsto z^{\mathsf T}d\) on that larger row space.

Given an integer \(w\) in the row space of \(A_F\), put \(\lambda=(w^{\mathsf T}d)/(a_i^{\mathsf T}d)\). By (2), \(\lambda\in\mathbb D\), and \(w-\lambda a_i\) belongs to the row space of \(A_G\) with dyadic coordinates. By maximality, \(G\) is good, so this difference is a dyadic linear combination of its rows. Adding \(\lambda a_i\) proves (1) for \(F\), a contradiction. \(\square\)

We will also use two elementary polyhedral observations. The recession cone of \(P\) is the nonnegative orthant. The recession cone of each face is a face of that orthant: indeed, for \(F\) it is the additional equality set \(A_Fd=0\) in the orthant. Thus it is generated by a subset of the coordinate unit vectors. Every nonempty face of \(P\) has vertices, since \(P\) is pointed, and is the convex hull of those vertices plus its recession cone.

**Lemma 3.** Suppose \(\mathcal C\) is ideal, with all member sizes at most four. If \(F\) is a maximal face that is not good, then no coordinate row belongs to \(I(F)\), and the clutter rows in \(I(F)\) form a four-uniform family in which distinct members meet in at most one element.

**Proof.** Fix any immediate superface \(G\) of \(F\). If all vertices of \(G\) belong to \(F\), then \(G\) must have a recession generator \(e_h\) not in \(\operatorname{rec}(F)\); otherwise \(G\subseteq F\). For an integral \(v\in F\), the point \(v+e_h\in G\setminus F\) increases at least one row tight on \(F\) by exactly one, since \(A\) is a zero-one matrix. This contradicts Lemma 2. Consequently \(G\) has a vertex \(\chi_B\notin F\), with \(B\in b(\mathcal C)\).

Every tight row released on \(G\) has positive slack at this vertex. In fact a released row vanishing there would define a proper face of \(G\) containing both \(F\) and that vertex, impossible for an immediate superface. A coordinate row has slack at most one at a zero-one vertex; a clutter row \(\chi_S\) has slack \(|S\cap B|-1\), at most three. Lemma 2 excludes slack one and two. Hence no released row is a coordinate row, and every released row is a four-element member contained in \(B\).

We justify that these conclusions constrain all of \(I(F)\), not only particular released rows. The tangent slack cone at a relative interior point \(x\in F\) is
\[
 K=\operatorname{im}_{\mathbb R}(A_F)\cap
       \mathbb R_{\geq0}^{I(F)}.
 \tag{3}
\]
For any \(r=A_Fz\geq0\), the point \(x+\varepsilon z\) is feasible for sufficiently small positive \(\varepsilon\): the other constraints are strict at \(x\). The tight rows there are precisely the rows of \(I(F)\) where \(r\) vanishes. The nonempty faces containing \(F\) therefore correspond to the faces of \(K\), including its zero face. For completeness, fixing zero coordinates of \(r\) imposes exactly the corresponding equalities on \(z\). Their solution space modulo \(\ker A_F\) is the span of that face of \(K\), because a relative interior point has all its remaining coordinates positive. Its dimension is the dimension increase over \(F\). In particular, the extreme rays of this pointed polyhedral cone correspond to immediate superfaces, and a coordinate of such a ray is positive exactly when the corresponding row is released.

Each column \(A_Fe_h\) belongs to \(K\). Write it as a nonnegative combination of extreme rays of \(K\), retaining only terms of positive coefficient. If a coordinate row \(x_h\geq0\) is tight on \(F\), the column \(A_Fe_h\) has a positive entry there, so some immediate superface releases it. This is impossible. Likewise, if a clutter row \(S\) of size at most three is tight, take \(h\in S\); there is an immediate superface releasing \(S\), again impossible. All tight rows are thus clutter members of size four.

Suppose two distinct tight members \(S,T\) meet in at least two elements. Choose \(h\in S\setminus T\), which is possible because both have size four. The column \(A_Fe_h\) has entry one on \(S\) and zero on \(T\). In its extreme-ray decomposition there is a ray with positive coordinate at \(S\), and every used ray has zero coordinate at \(T\). The corresponding immediate superface releases \(S\) but keeps \(T\) tight. As above, it has a vertex \(\chi_B\) outside \(F\), and \(S\subseteq B\). But then \(|T\cap B|\geq |T\cap S|\geq2\), contradicting tightness of \(T\). This proves the linearity assertion. \(\square\)

## 3. Sparse incidence matrices and the proof

**Lemma 4.** A zero-one matrix \(N\) with at most two ones in each column has dyadically generating rows: its real row space intersected with the integer lattice is contained in its dyadic row span.

**Proof.** Regard the rows as vertices of a graph. Each column with two ones is an edge between the two corresponding vertices; each column with a single one is a mark on its corresponding vertex. Zero columns impose no issue. Work separately in each connected component of the graph of edges (including isolated vertices). For a component on \(m\) vertices, use the following minors.

* If there is a mark, choose a spanning tree and one marked column. The resulting square matrix has determinant of absolute value one, by leaf elimination with the marked vertex as root. Its rows have full rank \(m\).
* If there is no mark and the component is bipartite, the signed sum of its rows by the two bipartition classes is zero. A spanning tree, with one row omitted, gives an \((m-1)\)-square minor of absolute determinant one. The rank is \(m-1\), including the zero-rank isolated case.
* Otherwise choose an odd cycle and extend it to a spanning unicyclic graph. The corresponding square minor has determinant of absolute value two: eliminate leaves, then the unsigned incidence matrix of the odd cycle has determinant of absolute value two (the two nonzero permutation terms have the same sign). The rank is \(m\).

Thus in each component one can select a row basis and as many columns giving a nonsingular minor of determinant a power of two up to sign. To express an integer vector in the real row space, solve for its coefficients on the row basis using just those columns. Cramer's rule gives dyadic coefficients. Equality on the chosen columns implies equality in the whole row space because restriction to the chosen columns is injective on that space. Different components use disjoint column supports, so combining their representations proves the assertion. \(\square\)

**Proof of Theorem 1.** The polyhedron \(P\) is full-dimensional (large positive coordinates make every inequality strict), hence \(P\) itself is good. Suppose there is a nonempty face that is not good; by finiteness of the face lattice choose one maximal by inclusion. Lemma 3 says that its tight rows are a linear four-uniform family. If some column had three or more ones, the corresponding three four-element members, all incident with that element, would form the excluded singleton-core sunflower. Every column thus has at most two ones. Lemma 4 gives (1), a contradiction. All faces are good.

For a nonnegative integral \(w\), the covering minimization over \(P\) has a nonempty optimal face \(F\). Its equality-form dual is
\[
 \max\{b^{\mathsf T}u:A^{\mathsf T}u=w,\ u\geq0\}.
 \tag{4}
\]
The variables for the coordinate rows are just capacity slacks, so the clutter coordinates of \(u\) are the packing variables. By complementary slackness, an optimal dual solution has support in \(I(F)\); by strict complementarity there is one positive on every index of \(I(F)\). In particular, \(w\) lies in the row space of \(A_F\). Goodness gives a signed dyadic solution of \(A_F^{\mathsf T}u=w\).

We detail why signs cause no problem. A rational homogeneous linear system has a basis of rational null vectors, which can be scaled individually to integral vectors. Translate the real nullspace of \(A_F^{\mathsf T}\) by the signed dyadic particular solution. Linear combinations of the integral null vectors with dyadic coefficients are dense in the real nullspace. Thus we can approximate the strictly positive optimum on \(I(F)\) by a dyadic point of the exact affine system, close enough that it is still positive on \(I(F)\). (If \(I(F)\) is empty the zero solution suffices.) Extend by zero on other indices. This gives a nonnegative dyadic solution of (4) supported on tight rows of \(F\), hence optimal by complementary slackness. Its packing coordinates prove the theorem. \(\square\)

The argument uses the pre-existing relation between dyadic row generation and dual dyadicity, also recorded in [4, Proposition 14]. It imposes no uniform bound on the exponent of two appearing in the nonnegative solution.

## 4. A connected example beyond the previous intersection criterion

We verify that the scope is not merely the already-known member--blocker intersection condition. Let
\[
 \mathcal Q=\{136,145,235,246\}
\]
on \(\{1,2,3,4,5,6\}\), where a string denotes the set of its entries. This is the familiar ideal clutter \(Q_6\) of the triangles of \(K_4\) [2, Introduction]. On a second ground set sharing only element \(1\), use
\[
 S=\{1,b,c,d\},\qquad
 \mathcal L=\{S,\{1,1'\},\{b,b'\},\{c,c'\},\{d,d'\}\},
\]
with all seven other elements new. Let \(\mathcal C=\mathcal Q\cup\mathcal L\).

First, \(\mathcal L\) is ideal. For a feasible \(x\), let \(s=(\min(1,x_i):i\in S)\). Then \(s\in[0,1]^4\) and \(\sum s_i\geq1\). The cube intersected with this last inequality is the convex hull of the nonzero binary vectors: a fractional vertex would either have two fractional coordinates permitting a perturbation preserving their sum, or one fractional coordinate, which cannot be determined by the integer equality \(\sum s_i=1\). Thus \(s\) is the vector of marginal probabilities of a random nonempty subset of \(S\). For each of its four omitted elements include the corresponding primed element. This gives a random cover of \(\mathcal L\) with expected incidence vector dominated by \(x\), since \(1-\min(1,x_i)\leq x_{i'}\). Hence its covering polyhedron is the dominant of the convex hull of binary covers.

We use the same dominant description for the known ideal clutter \(\mathcal Q\). For a vector \(x\) feasible for the union, choose distributions of covers of the two clutters with marginal vectors dominated by the respective restrictions of \(x\). Their common coordinate \(1\) can be made to have the same marginal \(p=\min(1,x_1)\) by adding it to a cover, with an appropriate probability conditional on its absence. Adding an element cannot destroy a cover and does not change other marginals. Couple the two distributions conditional on that common binary coordinate (when \(p=0\) or \(p=1\) only the corresponding event is used). The union of the coupled covers has marginal vector dominated by \(x\). It follows that \(\mathcal C\) is ideal.

There is only one member of size four, and the incidence structure is connected. The set
\[
 B=\{1,2,b,c,d\}
\]
is a minimal cover: each element of \(S\) is uniquely responsible for its corresponding two-element member of \(\mathcal L\), and \(2\) is uniquely responsible for the member \(235\). We have \(S\cap B=S\), giving intersection four. In particular \(\mathcal C\) is not binary (a binary clutter has all member--blocker intersections odd), and the hypothesis of [3, Theorem 5.1] fails.

Finally give all six elements of \(\mathcal Q\) weight one and all new elements weight zero. Every member of \(\mathcal L\) contains a zero-capacity element and hence has packing coefficient zero. The four members of \(\mathcal Q\) with coefficient \(1/2\) give a feasible packing of value two; \(\{1,2\}\) meets all four and has weight two, so this is optimal by duality on \(\mathcal Q\). In the union, \(B\) also has weight two. Since all four members of \(\mathcal Q\) pairwise intersect, at most one can be selected in an integer packing. Therefore the union is not totally dual integral. This example is only a demonstration of scope, not a claim that its individual dyadic packing was previously unavailable.

## 5. Reproducibility and limitations

The accompanying standard-library Python checker verifies the unsigned-incidence minor construction for every simple graph of order at most four with every set of marked vertices, including disconnected cases. It also exactly enumerates small covering-polyhedron vertices for the two example constituents, checks the glued family's minimal covers and the specified weight certificates, and checks the sunflower hypothesis and failure of the old intersection criterion. These finite regressions are not used as proof of the theorem for unbounded size.

Theorem 1 gives a sufficient structural condition for the rank-four case of the weighted dyadic conjecture, and is not a solution for unrestricted rank four, arbitrary ideal clutters, general optimum value three, or the stronger conjecture of quarter-integral optimal packings. The prior results quoted in Section 1 are credited; this note does not claim a new general face-chain theorem.

## References

[1] A. Schrijver, *Combinatorial Optimization: Polyhedra and Efficiency*, Springer, 2003, Section 79.3e. The 1975 attribution to Seymour is as recorded in [2--4].

[2] A. Abdi, G. Cornuéjols, B. Guenin and L. Tunçel, Clean clutters and dyadic fractional packings, *SIAM Journal on Discrete Mathematics* 36 (2022), 1012--1037, DOI: 10.1137/21M1397325. Conjecture 1.1, Theorem 1.5, Corollary 1.6, and the introductory \(Q_6\) example. Author PDF: https://www.andrew.cmu.edu/user/gc0v/webpub/dyadic-sidma.pdf.

[3] B. Guenin and L. Tunçel, Generalizations of total dual integrality, arXiv:2503.07925v1, 2025, https://arxiv.org/abs/2503.07925v1. Section 1.3, Theorem 2.2, Proposition 3.1, Theorem 5.1 and Corollary 5.2.

[4] M. Alghasi, B. Guenin and L. Tunçel, The local dyadic conjecture, arXiv:2610.29197v1, 2026, https://arxiv.org/abs/2610.29197v1. Conjectures 1 and 2, Theorem 1.1, Proposition 13, Theorem 5.1 and Proposition 14. A preliminary version appeared in IPCO 2026.
