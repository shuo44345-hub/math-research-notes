# Three structural restrictions on counterexamples to the adjacency row-space conjecture

**Partial progress on Akbari--Cameron--Khosrovshahi's Question 2 (2004), also BCC21.2, and Conjecture 1.1 of Akansha--Sivakumar (2026).**

Research note, 1 January 2027.

## Abstract

Let \(A\) be the ordinary real adjacency matrix of a finite simple graph having at least one edge. The Akbari--Cameron--Khosrovshahi (ACK) conjecture asks whether the row space of \(A\) contains a nonzero binary vector that is not a row of \(A\). We obtain three restrictions on a reduced connected counterexample of order \(n\) and nullity \(k\). First, if \(P\) is the set of endpoints of distance-three pairs and \(r\) is the dimension of the span of their induced three-coordinate kernel relations, then \(|P|\le 2r\le 2k\); if \(n>3k\), this improves to \(|P|\le 2(k-1)\). Second, if a real basis of the kernel consists of integral vectors with entries of absolute value at most \(M\), and \(q\) is the number of distinct kernel-coordinate profiles, then
\[
 n\le q\max\{4,k+1,(2kM+1)^k+1\}
 \le ((2M+1)^k-1)\max\{4,k+1,(2kM+1)^k+1\}.
\]
Third, defining a minimal neighborhood to be one that contains no proper nonempty neighborhood, at most \(k-1\) neighborhoods can be nonminimal. The first restriction follows from an exchange argument among sparse kernel relations, the second from row permutation orbits and the Steinitz lemma, and the third from a factorization through minimal neighborhoods. These results apply in particular to higher-nullity graphs and give explicit sufficient conditions for ACK. They are not a proof of the unrestricted conjecture. The proofs use exact linear algebra and finite combinatorial arguments; the accompanying code supplies regression checks only.

## 1. Statement, conventions, and earlier work

Let \(G=(V,E)\) be finite, undirected, and simple, with \(n=|V|\ge2\). Write \(N(v)\) for the open neighborhood of \(v\), \(d(v)=|N(v)|\), and \(a_v=\mathbf 1_{N(v)}\) for its binary adjacency row, written as a column when convenient. Here \(\mathbf 1_S\) denotes the indicator of \(S\subseteq V\), and \(e_v=\mathbf 1_{\{v\}}\). The adjacency matrix \(A\) is symmetric and has zero diagonal. All vector spaces, spans, ranks and dimensions are over \(\mathbb R\). Define \(K=\ker A\), \(k=\dim K\), and \(R=\operatorname{im} A=K^\perp\). By symmetry this image is also the row space, after transposing row vectors.

Say that \(G\) has the **ACK property** if there is a vector
\[
 b\in R\cap\{0,1\}^V,\qquad
 b\ne0,\qquad b\notin\{a_v:v\in V\}.
\]
The conjecture states that every finite simple graph with an edge has the property. A graph is **reduced** if its open neighborhoods are pairwise distinct. We prove our quantitative results for connected reduced graphs, so there are no isolated vertices. Results about reducing other graphs by their duplicate neighborhoods may be useful, but we do not rely on such reductions to transfer any particular numerical kernel bound.

The original authors S. Akbari, P. J. Cameron and G. B. Khosrovshahi asked the row-space question as Question 2 on printed p. 9 of their 2004 manuscript [1]. Cameron's subsequent problem list also states it as BCC21.2 [2] and reports the line-graph case and verification at small order. These versions ask about the ordinary hollow binary adjacency matrix over the reals, not about an arbitrary matrix, a binary-field row space, a vector permitted to be zero, or the separate question about ternary null-space bases.

There are important earlier positive cases. The reduced cograph case follows from the rank fact recalled in [3, p. 2]; it is not a new case here. Bera [3, Theorems 3.1--3.3] proves the diameter-at-least-four case, the stated small-rank case of diameter two or three, and a particular sparse case of diameter two. Sciriha, Kaur, Borg and Debono [4, Theorem 5.1] derive a class of necessary conditions for counterexamples, including that the graph is connected and nonbipartite, every vertex is a core vertex, zero is a main eigenvalue, the graph is not regular, every edge belongs to a triangle, and the diameter is two or three. They verify the conjecture for order at most ten. Akansha and Sivakumar [5] discuss the equivalent zero-sum-subset formulation and various satellite graphs, products and graph adjunctions. Priya and Sivakumar [6, Theorem 4.1] prove ACK for every nut graph of diameter three. A nut graph has nullity one and a kernel vector with no zero coordinate.

We do not present the nut case as a new goal here. There is also a literal broader assertion in [5, Theorem 10(b), p. 15], about adjoining independent vertices to a nonsingular induced base graph. Its proof is deferred in that version. As explained in the pinned formalization notes [8, item 8], the unguarded assertion, if accepted, would imply ACK for every nut graph by deleting a vertex with nonsingular remaining principal matrix. That note repairs the adjunction statements by adding suitable orthogonality, disjointness or Gram-matrix hypotheses; it is not a formal proof of the full ACK conjecture. We do not assert priority for that claimed adjunction domain or for the all-nut conclusion. Our results concern new quantitative necessary restrictions in terms of nullity, profiles and minimal neighborhoods, not a repetition of the unproved adjunction statement. We have not run the prior Lean development and do not claim independent verification of all its repairs.

In particular, a counterexample left by the known results would be very special. Our aim is to impose additional restrictions that do not require its nullity to be one. The three proofs below use a common failure assumption: the only nonzero binary vectors in \(R\) are the adjacency rows. They take this assumption seriously as a closure property on the family of neighborhoods.

## 2. Main results

For a connected graph, call a vertex a **distance-three endpoint** if it is an endpoint of at least one pair at distance exactly three; let \(P\) be the set of such vertices. This terminology is defined here even in graphs of larger diameter, so there is no ambiguity with eccentricity. In a reduced counterexample, the distance-three pair \(\{u,v\}\) will determine a unique vertex \(w(u,v)\) whose neighborhood is the disjoint union of \(N(u)\) and \(N(v)\). Denote the resulting vector by
\[
 z_{uv}=e_u+e_v-e_{w(u,v)}.
\]

**Theorem 1 (distance-three endpoints).** Suppose \(G\) is connected and reduced, has an edge, and lacks the ACK property. Each \(w(u,v)\) is well-defined as above. Let \(W\) be the span of all vectors \(z_{uv}\) and \(r=\dim W\), with \(W=\{0\}\) if there are no distance-three pairs. Then
\[
 W\subseteq K,\qquad |P|\le 2r\le 2k.
\]
If \(n>3k\), then \(r\le k-1\) and hence \(|P|\le2(k-1)\).

The theorem implies that a connected reduced graph satisfying either \(|P|>2k\), or both \(n>3k\) and \(|P|>2(k-1)\), has ACK. The sparse-relation observation for a single distance-three pair is the one used in the earlier proof for diameter-three nut graphs [6]; the lexicographic basis exchange yields the simultaneous endpoint count.

For a fixed real basis \(x_1,\ldots,x_k\) of \(K\) with \(k\ge1\), define the **profile** of \(v\) by \(p_v=(x_1(v),\ldots,x_k(v))\in\mathbb R^k\). If the basis vectors are integral and each coordinate has absolute value at most the integer \(M\ge1\), then at most \((2M+1)^k\) profiles are possible, including the zero profile. The value of \(M\) depends on the chosen basis, and our bound is stronger when a smaller integral basis is available. Every real kernel of an integer adjacency matrix has some integral basis (take a rational basis from elimination and clear denominators separately); we do not assume its entries are bounded uniformly over all graphs.

**Theorem 2 (bounded integral profiles).** Suppose \(G\) is connected and reduced, has an edge, and lacks ACK. Let \(k\ge1\) be its nullity. Suppose \(x_1,\ldots,x_k\) is an integral basis of \(K\) with \(|x_i(v)|\le M\) for every \(v,i\). Set
\[
 L=(2kM+1)^k,\qquad D=\max\{4,k+1,L+1\}.
\]
Every profile is nonzero and each profile occurs at most \(D\) times. In particular, if \(q=|\{p_v:v\in V\}|\), then
\[
 n\le qD\le ((2M+1)^k-1)D.
\]
Thus for every fixed \(k,M\), all sufficiently large connected reduced graphs admitting such a basis have ACK. More precisely, it is enough that \(n>qD\), or that any one profile occurs more than \(D\) times. When \(k=0\), ACK holds directly because \(R=\mathbb R^V\). No new all-nut claim is made; the estimate concerns all positive nullities as a single quantitative structural statement.

A neighborhood \(N(v)\) is **minimal** if no nonempty neighborhood of any other vertex is a proper subset of it. Write
\[
 B=\{v\in V:N(v)\text{ is minimal}\},\qquad m=|B|.
\]
This is inclusion-minimality among the open neighborhoods of the graph, not minimum degree, a minimal dominating set, nor a minimal support in an arbitrary vector space.

**Theorem 3 (minimal neighborhoods).** With the failure, connectivity and reduction hypotheses of Theorem 1,
\[
 n-m\le k-1.
\]
In other words, a connected reduced graph with an edge has ACK if the number of nonminimal neighborhoods is at least its nullity.

It follows, for instance, that the presence of many distinct containments of neighborhoods can certify the property even when all vertices are core vertices and all edges lie in triangles. The three criteria are necessary restrictions on counterexamples and sufficient conditions for ACK obtained by their contrapositives. No assertion is made that satisfying all three necessary restrictions suffices to be a counterexample.

## 3. Elementary consequences of failure

For every graph and every subset \(S\subseteq V\),
\[
 \mathbf 1_S\in R\ \Longleftrightarrow\
 \sum_{v\in S}x(v)=0\quad\text{for all }x\in K.
\]
For \(k\ge1\) this is also equivalent to \(\sum_{v\in S}p_v=0\), using any basis of \(K\). This characterization is the familiar zero-sum-subset formulation [4, Theorem 3.3; 5, Section 3]. In a graph lacking ACK it specializes to the exact statement
\[
 \{S\subseteq V:\mathbf 1_S\in R\}
   =\{\varnothing\}\cup\{N(v):v\in V\}.                 \tag{3.1}
\]
In a connected reduced graph, the nonempty members on the right are all different. From (3.1), any nonempty set difference \(N(v)\setminus N(u)\) with \(N(u)\subsetneq N(v)\) must also be a neighborhood, because the difference of two such row indicators is binary and belongs to \(R\). Likewise the union of two disjoint nonempty neighborhoods is a neighborhood. These are exact identities, not closure under arbitrary intersections or arbitrary unions.

We record the old core-vertex restriction with its short proof [4, Lemma 4.1 and Theorem 4.2]. If some \(v\) had \(x(v)=0\) for every \(x\in K\), then \(e_v\in R\). The vector \(a_v+e_v\) is nonzero and binary. If it equalled \(a_w\), its coordinate at \(v\) would force \(w\ne v\) and \(w\sim v\). Then \(w\in N(v)\), so its coordinate at \(w\) is one, whereas \(a_w(w)=0\). Contradiction. Thus failure implies that every \(v\) is a core vertex and every profile \(p_v\) is nonzero. In a connected graph with an edge this also forbids a leaf: if \(t\) has sole neighbor \(v\), the equation \((Ax)(t)=0\) forces \(x(v)=0\) for every \(x\in K\).

If \(k=0\), the all-ones vector lies in \(R\), is nonzero and is not a row because every diagonal entry is zero. In all proofs involving failure we may therefore assume \(k\ge1\), as well as minimum degree at least two. We do not need to assume that zero is a main eigenvalue or that the graph is nonregular separately; those restrictions are already known [4].

## 4. Simultaneous distance-three relations

Assume the hypotheses of Theorem 1. If \(u,v\) have distance three, then they are distinct and nonadjacent, \(N(u)\cap N(v)=\varnothing\), and both neighborhoods are nonempty. Hence
\[
 a_u+a_v=\mathbf 1_{N(u)\cup N(v)}
\]
is a nonzero binary vector in \(R\). By failure it is some row \(a_w\). Reduction makes \(w\) unique. Moreover, \(w\ne u,v\), since otherwise one of the two nonempty disjoint neighborhoods would have to be empty. It follows that \(A z_{uv}=0\). The head vertex \(w\), meaning the position with coefficient minus one, satisfies
\[
 d(w)=d(u)+d(v)>\max\{d(u),d(v)\}.                    \tag{4.1}
\]
This degree increase is essential; it uses the nonempty disjoint neighborhoods.

Take the finite collection of all relations \(z_{uv}\) and their span \(W\). If the collection is empty there is nothing to prove. Otherwise choose an ordered priority list of the vertices in decreasing degree, breaking equal-degree ties arbitrarily. Among all bases of \(W\) chosen from the actual relation collection, choose a basis \(\mathcal F\) for which the binary coverage vector of positive endpoints is lexicographically maximal in that priority list. A vertex is covered if it appears in at least one member of \(\mathcal F\) with coefficient \(+1\). The maximum exists because the collection of candidate bases is finite.

Suppose some \(x\in P\) is not covered. There is a relation \(z\) in the collection with \(z(x)=1\). Express \(z\) as a linear combination of the chosen basis. At coordinate \(x\), every basis vector has either coefficient \(0\) or coefficient \(-1\), since none has \(+1\) there. Consequently some basis vector \(f\) with \(f(x)=-1\) has a nonzero coefficient in the expansion of \(z\). Replacing \(f\) by \(z\) gives another basis of \(W\): the nonzero coefficient allows \(f\) to be solved for in terms of the new collection, so the new \(r\)-element collection spans an \(r\)-dimensional space.

The replacement covers \(x\). It can lose coverage only at the two positive endpoints of \(f\). But \(f\) has head \(x\), so by (4.1) those endpoints both have strictly smaller degree than \(x\). They occur later in the priority list. Nothing earlier than \(x\) loses coverage, and any additional earlier gains only help. The first changed coordinate is a gain, contradicting lexicographic maximality. Thus every vertex of \(P\) is covered by at least one basis relation. Each relation has exactly two positive endpoints; therefore
\[
 |P|\le2|\mathcal F|=2r.
\]
The inclusion \(W\subseteq K\) gives \(r\le k\).

Each basis relation is supported on exactly three vertices. Every vector of \(W\) is zero outside their union, a set of size at most \(3r\). If \(r=k\), then \(W=K\). The full core-vertex property proved in Section 3 would then imply that this union is all of \(V\), so \(n\le3r=3k\). Thus when \(n>3k\), necessarily \(r\le k-1\). This completes the proof of Theorem 1.

The use of degree-ordered basis exchange strengthens the immediate support-union estimate: the latter gives only a bound of \(3r\) on all vertices touched by the relations, while we bound the distance-three endpoints themselves by \(2r\). Degree ties cannot invalidate the argument, because a head has degree strictly larger than either positive endpoint. Notice also that the proof selects a basis from the actual relations, not an arbitrary basis of the kernel.

## 5. Orbit counting for bounded integral profiles

We first isolate the bounded-size zero-sum fact needed for Theorem 2. We use the classical Steinitz lemma with its dimension bound, as stated and discussed by Eisenbrand and Weismantel [7, Section 1.2, Theorem 1]: for a zero-sum sequence of vectors in the unit ball of a norm in \(\mathbb R^k\), one can reorder the sequence so that every partial sum has norm at most \(k\). In the integer-coordinate setting here, scale the vectors by \(M\) and use the infinity norm. If
\[
 p^{(1)},\ldots,p^{(\ell)}\in[-M,M]^k\cap\mathbb Z^k
\]
is a nonempty zero-sum sequence with no nonempty proper zero-sum subsequence, its reordered partial sums
\[
 0,\quad p^{(1)},\quad p^{(1)}+p^{(2)},\quad
 \ldots,\quad \sum_{j=1}^{\ell-1}p^{(j)}
\]
are \(\ell\) distinct integer vectors: equal partial sums would exhibit a nonempty proper consecutive zero-sum subsequence in that order. All lie inside \([-kM,kM]^k\), which has \((2kM+1)^k=L\) integer points. Therefore \(\ell\le L\). The sequence is allowed to contain repeated vectors because vertices may have equal profiles. Minimality is about the subset of vertices, and removing a repeated vector still means removing a particular distinct vertex.

Every nonempty zero-sum subset of vertices can be partitioned into pairwise disjoint nonempty inclusion-minimal zero-sum subsets: choose a minimal subset, remove it, and iterate on the zero-sum remainder until it is empty. The process terminates because it removes at least one vertex at each step. Thus every part in this decomposition has size at most \(L\).

Suppose now that \(G\) is as in Theorem 2 and \(C\subseteq V\) is a class of identical profiles of size \(h\). Assume toward a contradiction that
\[
 h>\max\{4,k+1,L+1\}.                                \tag{5.1}
\]
All profiles are nonzero by Section 3. Any permutation of the vertices of \(C\), fixing its complement pointwise, preserves the sum of profiles of every subset. It consequently preserves the family of all zero-sum subsets, which by (3.1) consists of the empty set and the neighborhoods. Hence this symmetric group acts by permutations on the family of distinct nonempty row indicators. This action is on subsets and rows; we do **not** need the permutations to be graph automorphisms.

An orbit of neighborhoods is determined by its common outside part \(U\subseteq V\setminus C\) and the fixed integer \(s\) giving the number of selected vertices of \(C\). In fact its members are exactly
\[
 \{U\cup I:I\subseteq C,\ |I|=s\}.
\]
Thus the orbit contains \(\binom hs\) distinct rows of \(A\), with distinct row indices because the graph is reduced.

Define
\[
 E_C=\{y\in\mathbb R^V:y(v)=0\text{ for }v\notin C,\
                       \sum_{v\in C}y(v)=0\}.
\]
This vector space has dimension \(h-1\). Differences of row indicators in the same orbit belong to \(E_C\). It follows that the span of all members of that orbit has dimension at most \(h\), since a single chosen row together with \(E_C\) spans all the rows in the orbit. Therefore the number of independent linear relations among the rows of the orbit is at least \(\binom hs-h\). Each such relation gives a linear dependency of rows of the whole matrix by placing zero coefficients outside the row indices of that orbit; by symmetry its coefficient vector belongs to \(K\). In particular
\[
 \binom hs-h\le k.                                   \tag{5.2}
\]
For \(2\le s\le h-2\), we have \(\binom hs\ge\binom h2\). Since \(h\ge5\) by (5.1),
\[
 \binom h2-h=\frac{h(h-3)}2\ge h-1>k.
\]
This contradicts (5.2). Hence the only possible values of \(s\) are \(0,1,h-1,h\). We call an orbit varying if \(s\notin\{0,h\}\).

At most one varying orbit is possible. Here is the coefficient-space argument in detail. In a varying orbit, which has \(h\) rows, index its elements by the vertices \(c\in C\), using the selected vertex when \(s=1\) or the omitted vertex when \(s=h-1\). On the sum-zero subspace of its coefficient space \(\mathbb R^C\), the map taking coefficients to the corresponding linear combination of rows is an isomorphism onto \(E_C\): the common outside part cancels, and on the coordinates of \(C\) the map is respectively the identity or its negative. If there were two varying orbits, the two families of row indices would be disjoint. For any \(y\in E_C\), take the coefficient vector in the first sum-zero space mapping to \(y\) and the coefficient vector in the second mapping to \(-y\). Place these vectors at their respective row indices and zero elsewhere. This is a linear dependency of the full row family. The construction is linear in \(y\) and injective because the coefficient vectors on the first orbit recover \(y\). Consequently \(K\) would have dimension at least \(h-1>k\), impossible.

There must be a varying orbit: otherwise every row would contain all or none of \(C\), and all columns indexed by \(C\) would be equal. Symmetry would make their corresponding rows equal, contrary to reduction and \(h>1\). Thus there is exactly one varying orbit.

Choose any \(c\in C\). As \(G\) has no isolated vertices, some neighborhood contains \(c\). Decompose that neighborhood into minimal zero-sum pieces as described at the beginning of the section. The piece containing \(c\) is itself a neighborhood by (3.1), and its size is at most \(L\). It cannot contain all of \(C\), since \(h>L+1\); it also cannot contain \(h-1\) vertices of \(C\), since \(h-1>L\). It therefore lies in the unique varying orbit, with \(s=1\). Let \(U\) be the common outside part of that orbit. This \(U\) is nonempty, because otherwise a singleton \(\{c\}\) would be zero-sum and the profile of \(c\) would be zero.

No neighborhood can contain all of \(C\). If it did, decompose it into minimal zero-sum pieces. Every piece meeting \(C\) would, by the preceding argument, be a member \(U\cup\{c\}\) of the unique varying orbit. There would be exactly one such piece for each \(c\in C\), because these pieces meet \(C\) in singletons. At least two would then contain the same nonempty \(U\), contradicting disjointness. Thus all rows meeting \(C\) lie in the unique varying orbit, and their supports meet \(C\) in exactly one vertex. For a given \(c\), exactly one such row contains \(c\). This says \(d(c)=1\), contrary to the core-vertex consequence from Section 3.

The contradiction proves \(h\le D\). Since each of the \(q\) classes has at most \(D\) vertices and none has zero profile, Theorem 2's order bounds follow:
\[
 n\le qD\le ((2M+1)^k-1)D.
\]
This completes Theorem 2.

The dependence on \(M\) cannot simply be omitted from this proof: it is used in the upper bound on minimal zero-sum pieces. The result is a uniform statement over graphs with a prescribed bounded integral basis, or an instance-specific statement with the actual profiles of a particular basis. No bound on integral kernel bases for all graphs of a given nullity is asserted.

## 6. Factorization through minimal neighborhoods

Assume a connected reduced graph with an edge fails ACK, and let \(B\) be the set of vertices with minimal neighborhoods, \(m=|B|\). We first show that every neighborhood can be partitioned into minimal neighborhoods.

For a nonminimal neighborhood \(N(v)\), choose a proper nonempty neighborhood \(N(u)\subsetneq N(v)\). By (3.1) the nonempty difference \(N(v)\setminus N(u)\) equals some neighborhood. Thus \(N(v)\) is the union of two disjoint nonempty strictly smaller neighborhoods. Apply the same step recursively to any nonminimal part. This process terminates by induction on the sizes of neighborhoods: in each split the two positive sizes are both strictly smaller than the original one. The final parts are pairwise disjoint minimal neighborhoods. For a minimal neighborhood take the one-part partition consisting of itself.

Make one such choice for every vertex \(v\), and let \(S_v\subseteq B\) be the set of row indices whose neighborhoods constitute its chosen partition. There are no repeated parts, since the neighborhoods are nonempty and disjoint. Reduction makes the indices of equal neighborhoods unique. For \(a\in B\) we choose \(S_a=\{a\}\). Form a binary \(n\)-by-\(m\) matrix \(X\) with \(X_{va}=1\) precisely when \(a\in S_v\), and let \(H=A[B,B]\) be the adjacency matrix of the induced graph on \(B\). In particular \(X[B,B]=I_m\), and the disjoint-partition identities give
\[
 A=X A[B,V].
\]
By symmetry and transposition, \(A=A[V,B]X^{\mathsf T}\). Restricting the latter to the rows of \(B\) yields \(A[B,V]=H X^{\mathsf T}\), and hence
\[
 A=X H X^{\mathsf T}.                               \tag{6.1}
\]
Because \(X\) contains the identity submatrix, it has full column rank. The product (6.1) has rank at most \(\operatorname{rank}H\); conversely \(H\) is a principal submatrix of \(A\), so its rank is at most \(\operatorname{rank}A\). Therefore
\[
 \operatorname{rank}A=\operatorname{rank}H.            \tag{6.2}
\]

The induced graph \(G[B]\) has no isolated vertices. Indeed if some row \(H[a,B]\) were zero, then its full row in \(A[B,V]=H X^{\mathsf T}\) would also be zero, contrary to connectivity and the presence of an edge. For every \(v\in V\) the set \(S_v\) is independent in \(G[B]\). To see this, the \(vv\) diagonal entry of (6.1) is
\[
 0=A_{vv}=\mathbf 1_{S_v}^{\mathsf T}H\mathbf 1_{S_v}
           =2|E(G[B][S_v])|.
\]
Thus no two members of \(S_v\) are adjacent in \(G[B]\). This uses nonnegativity and the zero diagonal, not a general statement about isotropic subsets of an arbitrary matrix.

We claim \(H\) is singular. Suppose instead that it is nonsingular. Then \(\operatorname{im} A=\operatorname{im} X\): inclusion follows from (6.1), and equality follows from (6.2) and the column rank of \(X\). For each \(a\in B\), the vector \(X e_a\) (where here \(e_a\) is in \(\mathbb R^B\)) is nonzero because its \(a\) coordinate is one. It is binary and belongs to \(\operatorname{im} A=R\), so failure forces it to equal the adjacency vector of some vertex \(v\). Restrict this equality to the coordinates of \(B\), using \(X[B,B]=I_m\) and (6.1). We obtain
\[
 H\mathbf 1_{S_v}=e_a.                              \tag{6.3}
\]
Every column of \(H\) is nonzero, and all its entries are nonnegative integers. Since \(S_v\) is nonempty, equality (6.3) implies that \(S_v\) is a singleton \(\{b\}\), and the only neighbor of \(b\) in \(G[B]\) is \(a\). Hence every vertex of \(G[B]\) has a neighbor of degree one in \(G[B]\).

This last property forces \(G[B]\) to be a disjoint union of edges. For an arbitrary \(a\) take a degree-one neighbor \(b\). The vertex \(b\) itself has a degree-one neighbor by the same property, and its only neighbor is \(a\); thus \(a\) also has degree one. This holds for every \(a\). There are no isolated vertices and \(B\ne\varnothing\), so \(H\) is the adjacency matrix of a nonempty perfect matching on \(B\).

Take one of its edges \(ab\). The vector \(X(e_a+e_b)\) is binary because each row of \(X\) is the indicator of an independent set \(S_v\), which cannot contain both \(a\) and \(b\). The vector is nonzero (its restriction to the coordinates \(B\) is \(e_a+e_b\)) and lies in \(\operatorname{im} X=R\). Failure again forces it to be some adjacency row. Restriction to \(B\) now gives
\[
 H\mathbf 1_{S_v}=e_a+e_b.
\]
For the matching matrix \(H\), multiplication simply swaps the coordinates in each matched pair. The equality therefore forces \(S_v=\{a,b\}\), contradicting its independence. The contradiction proves that \(H\) is singular.

Finally \(H\) has size \(m\), so by singularity and (6.2)
\[
 n-k=\operatorname{rank}A=\operatorname{rank}H\le m-1.
\]
Rearranging gives \(n-m\le k-1\), completing Theorem 3.

The factorization uses a chosen partition for each neighborhood; it is not claimed that the partitions are unique. Each possible choice with the stated properties gives (6.1) and the rank identity. The proof does not require deleting the nonminimal vertices to obtain a nonsingular base. In fact the induced graph on the minimal neighborhoods must be singular under the failure hypothesis, which makes this restriction complementary to the earlier independent-vertex adjunction approach.

## 7. Scope and reproducibility

The three results above are universal necessary conditions on reduced connected counterexamples and supply their contrapositives as sufficient ACK tests. Nullity, all distances, the profile multiplicities when a basis is given, and the minimal-neighborhood count can all be computed for a concrete graph.

The proof of Theorem 1 is a finite-dimensional basis argument and makes no assumption on the entries of a kernel basis. The proof of Theorem 2 adds the bounded-integral-basis hypothesis, but not any low-diameter, degree, or chosen adjunction hypothesis. The proof of Theorem 3 again has no integrality bound on the kernel. All three results are valid for larger nullities; they neither rely on the disputed wider claim in [5, Theorem 10(b)] nor treat the earlier diameter-three nut result as new.

It remains open here whether there can be a counterexample meeting all these necessary conditions. The criteria do not establish the full conjecture, and we have not derived a classification of such counterexamples. In particular, exact row-space closure often imposes more constraints than those exploited in the proofs. We have not proved that all graphs of diameter three or all graphs with a fixed arbitrary nullity satisfy ACK, nor that every graph has a uniformly bounded integral kernel basis.

The accompanying standard-library Python file performs exact finite regression checks of the mechanisms used in this paper. It computes rational null spaces for small labeled graphs, checks the zero-sum description and realized disjoint-neighborhood relations, checks the lexicographically selected relation bases for the finite tested families, and tests the minimal-neighborhood partition factorization and its nonsingular-base witness. It also verifies orbit dimensions and explicit cancellation of coefficient dependencies in abstract subset orbits. The code and recorded log are supporting checks, not a formal proof or enumeration establishing the unbounded theorems. Small graph checks are not a novelty claim; [4] already verifies graphs up to order ten.

We checked the original problem statement, the above research articles and preprints, and a bounded public code search. The closest formalization located in that search is the pinned development [8], which both formalizes and repairs results in [5]; see Section 1 for precise scope. Targeted scholarly checks for the ACK question together with the distance-three endpoint count, bounded integer kernel profiles and minimal-neighborhood factorization did not locate these three quantitative restrictions. This is a report of the accessible evidence, not an assertion of absolute priority. The mathematical claims and actual source files have had two independent internal AI reviews. This is not external peer review or a submitted journal article.

## References

[1] S. Akbari, P. J. Cameron and G. B. Khosrovshahi, *Ranks and signatures of adjacency matrices*, unpublished manuscript, draft dated 1 July 2004, Question 2 on printed p. 9. Author-hosted source listed in subsequent works: <https://maths.qmul.ac.uk/~pjc/preprints/ranksign.pdf>. That PDF was not directly readable on our access path; the actual text of the draft was read at <https://paperzz.com/doc/6999243/ranks-and-signatures-of-adjacency-matrices>.

[2] P. J. Cameron, problem list for British Combinatorial Conferences, **BCC21.2**, *The row space of an adjacency matrix*. Author's public source, pinned commit c17fdd85bab701c5b3a22e7d170d9de6164dde89: <https://github.com/cameroncounts/web/blob/c17fdd85bab701c5b3a22e7d170d9de6164dde89/QM/pjcatbcc.html#BCC21.2>. The whole subsection was read, including its earlier line-graph and small-order remarks.

[3] S. Bera, *Existence of a Non-Zero (0, 1)-Vector in the Row Space of Adjacency Matrices of Simple Graphs*, Bulletin of the Malaysian Mathematical Sciences Society **48** (2025), article 56, DOI <https://doi.org/10.1007/s40840-025-01838-0>; author version <https://arxiv.org/pdf/2204.02689v2>, Theorems 3.1--3.3.

[4] I. Sciriha, B. Kaur, J. L. Borg and M. Debono, *Potential counter-examples to a conjecture on the column space of the adjacency matrix*, Special Matrices **13** (2025), article 20250033, DOI <https://doi.org/10.1515/spma-2025-0033>; actual publisher text <https://www.degruyterbrill.com/document/doi/10.1515/spma-2025-0033/html>, especially Theorem 3.3, Lemma 4.1 and Theorem 5.1.

[5] S. Akansha and K. C. Sivakumar, *Affirmative Results on a Conjecture on the Column Space of the Adjacency Matrix*, arXiv:2601.02746v1 (6 January 2026), <https://arxiv.org/pdf/2601.02746v1>, Conjecture 1.1 on p. 1, Section 3, Theorems 8--11. Several proofs are deferred in this version; see [8] for publicly documented corrections. We do not treat the deferred all-nut implication of Theorem 10(b) as if the scope were a fresh conjecture.

[6] K. Kranthi Priya and K. C. Sivakumar, *Open Problems on the Null Space and Image Space of the Adjacency Matrix*, arXiv:2611.08244v1 (5 November 2026), <https://arxiv.org/pdf/2611.08244v1>, Problem 1.2 on p. 2, Theorem 4.1 on pp. 20--21.

[7] F. Eisenbrand and R. Weismantel, *Proximity Results and Faster Algorithms for Integer Programming Using the Steinitz Lemma*, ACM Transactions on Algorithms **16** (1), article 5 (published online November 2019, 2020 issue), DOI <https://doi.org/10.1145/3340322>; author preprint <https://arxiv.org/pdf/1707.00481v3>, Section 1.2, Theorem 1 and discussion of the dimension bound on pp. 3--4. We use only the classical zero-sum rearrangement bound with constant at most the dimension, attributed there to Sevast'anov.

[8] Google DeepMind, AI-generated Lean formalization of arXiv:2601.02746v1, pinned documentation commit f9d1bd914e884d4f49573abc7aa3f2ba82fec413, <https://github.com/google-deepmind/formal-papers-2026/blob/f9d1bd914e884d4f49573abc7aa3f2ba82fec413/arxiv/2601.02746/README.md>, blob 4521b6cb5ee02d829fde9f1509fa1eb5830ac4e7, especially Formalization Notes items 5 and 8. Read in full by the lead researcher in the bounded public code preflight. We do not claim to have recompiled the formalization or to have formalized our own theorems.
