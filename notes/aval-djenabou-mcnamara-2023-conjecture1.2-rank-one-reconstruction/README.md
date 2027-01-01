---
title: "Reconstruction of several classes of rank-one tree posets from order quasisymmetric functions"
date: "1 January 2027"
---

## Abstract

Hasebe and Tsujie asked in 2017 whether the strict order quasisymmetric function distinguishes all oriented trees. Aval, Djenabou and McNamara restated this as their Conjecture 1.2 and singled out rank-one trees as an unresolved test case. We establish several cases of that test. A rank-one tree poset is distinguished from every tree poset by its order quasisymmetric function if either side has four vertices; if, on one side, all counts of pendant neighbors are distinct; or if its upper nonleaf degrees are distinct and satisfy either of two specified conditions. The proofs use ordered completion profiles of pointed partitions and principal-ideal deletions. The previous result for height at most two and comparability matching number at most three, reported by Barritz in 2026, is credited. The unrestricted conjecture and the unrestricted rank-one case remain open in this note.

This is an AI-assisted research note with finite exact regression checks, not a claim of external peer review.

## 1. Statement and scope

A tree poset is a finite poset whose undirected Hasse diagram is a tree. We use *rank one* to mean a tree poset with at least two vertices and no chain of three vertices. Its two disjoint parts \(L,U\) consist of the minimal and maximal vertices, respectively. Every Hasse edge goes from \(L\) to \(U\), and all strict comparisons are Hasse edges. Write \(d(v)\) for the degree of a vertex in this tree. A leaf is a vertex of degree one.

For a finite poset \(P\) let \(K_P\) be the enumerator of weakly order-preserving maps \(f:P\longrightarrow\mathbb{Z}_{>0}\):
\[
K_P(\mathbf{x})=\sum_f\prod_{p\in P}x_{f(p)}.
\]
The strict enumerator is denoted \(\overline K_P\), with the additional condition \(f(p)<f(q)\) whenever \(p<q\). Equality of weak enumerators, equality of strict enumerators and equality of weak enumerators of duals are equivalent; see [2, Sections 2.2 and 3.3], building on [6]. We work mostly with \(K_P\).

Hasebe and Tsujie's Problem 6.1 [1] asks whether the strict enumerator distinguishes the posets associated with oriented trees. Conjecture 1.2 of Aval, Djenabou and McNamara (ADM) [2] states this for tree posets. Its affirmative solution would imply their Conjecture 1.1 for the chromatic quasisymmetric function of directed trees. ADM Section 3.3 and Figure 3.1 identify rank-one trees as a difficult test case.

**Theorem.** Let \(P\) be a rank-one tree poset. If any of the following holds, then \(P\) is determined up to poset isomorphism by \(K_P\) among all tree posets.

1. One of \(L,U\) has at most four vertices.
2. The numbers of leaf neighbors in the opposite part are pairwise distinct as the vertex ranges over \(L\), or as it ranges over \(U\).
3. After possibly dualizing, one of these conditions holds:
   (a) all upper degrees are at least two and pairwise distinct;
   (b) all upper nonleaf degrees are at least three and any two of them differ by at least two. Upper leaves are allowed in (b), and there is no restriction on the lower degrees.

The theorem holds equally for the strict enumerator. The at-most-three-vertex part of (1) is already covered by the height-at-most-two, comparability-matching-number-at-most-three result reported in [7, Theorem 1.1]; the new small-side case here is four. This is not a claim for every rank-one tree with matching number four.

We recall several relevant known cases. In addition to rooted trees and the \((N,\text{bowtie})\)-free posets [1], the series-parallel (N-free) case of the other question in [1, Problem 6.1], width-two posets and certain Greene shapes are known; see the survey [2, Section 3.2] and [4,5]. Fair rooted trees and the more general class of labeled posets treated in [2, Section 4] are different restrictions. Here all comparisons use one uniform type (weak or strict). We do not use the stronger quasisymmetric \(B\)-function, or the ordinary chromatic symmetric function as a replacement for \(K_P\).

The class restrictions do not have to be given in advance to the reconstruction. Indeed, the total degree of \(K_P\) is \(|P|\). The smallest positive integer \(k\) for which the strict enumerator evaluated at \(k\) ones is nonzero equals the size of a longest chain: the chain requires \(k\) colors, and the longest-chain length below each vertex is a valid strict map. Thus a tree-poset competitor has rank one. The numbers of minimal and maximal elements are determined by \(K_P\) [4, Lemma 3.2]. The data recovered in the proofs below detect the other hypotheses. Consequently these proofs distinguish \(P\) even if the competing tree poset is not initially assumed to satisfy the listed hypothesis. Duality allows us to exchange the two sides when necessary.

## 2. Pointed partitions and completion of neighborhoods

Let \(L=\{1,\ldots,m\}\) and write \(t_i\) for the number of upper leaves adjacent to \(i\). Form a family \(\mathcal E\) of subsets of \(L\) by taking the neighborhood of each nonleaf upper vertex. Every member has size at least two. Distinct members meet in at most one vertex, because a common pair would give a four-cycle in the original tree. In particular there are no repeated members. Removing upper leaves preserves connectivity among the remaining vertices, unless the original tree is a star centered at a single lower vertex. The incidence count gives, in all cases,
\[
\sum_{E\in\mathcal E}(|E|-1)=m-1.
\tag{1}
\]
Indeed, the original edge count is \(m+\sum_i t_i+|\mathcal E|-1\), and also equals \(\sum_i t_i+\sum_{E\in\mathcal E}|E|\).

A pointed weak \(P\)-partition is a weak surjection onto an initial interval \([k]\) with a unique minimal element in every fiber. Its weight is the composition of fiber sizes. The number of pointed partitions of each weight is determined by \(K_P\), using the unnormalized type-I quasisymmetric power sums \(\psi_\alpha\) [3, Theorem 5.6; 2, Section 3.3]. Equivalently, iterated coproducts and the unique-minimum indicator in [4, Lemma 3.2] count ideal flags with this condition on each successive block.

Consider those pointed partitions with exactly \(m\) fibers. The lower vertices have distinct colors, since two lower vertices in a fiber would give two minimal elements. Hence each fiber contains exactly one lower vertex. For an upper vertex to share that fiber's unique minimum, it must be adjacent to that lower vertex. All its other neighbors have colors at most its color by weak order preservation. It follows that the upper vertex is assigned the color of its latest neighboring lower vertex. Conversely, for every permutation \(\pi=(i_1,\ldots,i_m)\) of \(L\), giving the lower vertices colors \(1,\ldots,m\) in this order and each upper vertex the color of its latest neighbor defines a pointed partition with exactly \(m\) fibers. This is a bijection.

If \(S_j=\{i_1,\ldots,i_j\}\), the size of fiber \(j\), minus one for its lower vertex, is
\[
a_j(\pi)=t_{i_j}+\#\{E\in\mathcal E:E\subseteq S_j,\ E\not\subseteq S_{j-1}\}.
\tag{2}
\]
Here \(S_0=\varnothing\). Therefore \(K_P\) determines the polynomial
\[
F(z_1,\ldots,z_m)=\sum_{\pi}\prod_{j=1}^m z_j^{a_j(\pi)}.
\tag{3}
\]
For \(1\leq k\leq m\), define the prefix marginal
\[
P_k(z_1,\ldots,z_k)=\frac{F(z_1,\ldots,z_k,1,\ldots,1)}{(m-k)!}.
\tag{4}
\]
This is a polynomial with integer coefficients summing the corresponding monomials over all ordered \(k\)-tuples of distinct lower vertices. It depends only on hyperedges completed within the prefix.

In particular,
\[
P_1(z)=\sum_{i=1}^m z^{t_i}.
\tag{5}
\]
Let \(G_2\) denote the multiset of unordered pairs of endpoint weights \(\{t_i,t_j\}\), over the hyperedges \(\{i,j\}\) of size two. Repetitions of weights are allowed. Subtracting the baseline with only upper leaves gives
\[
\frac{P_2(x,y)-\sum_{i\ne j}x^{t_i}y^{t_j}}{y-1}
=\sum_{\substack{\{i,j\}\in\mathcal E\\|\{i,j\}|=2}}
  (x^{t_i}y^{t_j}+x^{t_j}y^{t_i}).
\tag{6}
\]
The baseline is computable from (5), and the right-hand side determines \(G_2\) with multiplicity (the equal-weight monomial occurs twice for each such pair).

These are the fundamental completion identities for our first two cases.

## 3. Four lower vertices

We now prove case (1) for \(m=4\). By (1), the multiset of nonleaf upper-neighborhood sizes must be one of
\[
(4),\qquad(3,2),\qquad(2,2,2).
\]
The three cases have respectively zero, one and three size-two hyperedges, so (6) distinguishes them.

In the first case the single hyperedge is \(L\), and (5) recovers all pendant counts up to a permutation of \(L\). This immediately reconstructs the tree.

In the second case the sole pair and sole triple meet in exactly one vertex, and their union is \(L\). The weighted pair is recovered by (6). With (5), it determines a weighted four-vertex baseline with this pair and two other vertices, ignoring the triple. Its prefix marginal \(P_3^0(x,y,z)\) can therefore be calculated from (2) using only the pair. The only additional contribution to \(P_3\) occurs if the ordered prefix consists of the three members of the triple. This prefix contains at most one member of the pair. Accordingly there is no completion from the pair in that prefix, and subtracting the baseline gives
\[
\frac{P_3(x,y,z)-P_3^0(x,y,z)}{z-1}
=\sum_{(i,j,k)\text{ an ordering of the triple}}
 x^{t_i}y^{t_j}z^{t_k}.
\tag{7}
\]
This determines the multiset of weights of the triple. The multiset sum of the pair weights and the triple weights, minus the full weight multiset, consists of the shared vertex's weight. Thus the weighted pair--triple configuration is determined up to weight-preserving isomorphism, including when weights repeat.

In the last case all three hyperedges are pairs. They give an ordinary tree \(T\) on the four lower vertices by replacing each two-element neighborhood with an edge. It is connected and acyclic by incidence connectivity and acyclicity. We must reconstruct the vertex-weighted tree \((T,(t_i))\). For the final position in any permutation every incident edge is completed, so (3) also determines
\[
D(z)=\frac{F(1,1,1,z)}{3!}=\sum_{i=1}^4 z^{t_i+d_T(i)}.
\]
Together with (5), form
\[
J(z)=\frac{D(z)-\sum_i z^{t_i+1}}{z-1}.
\tag{8}
\]
If \(T\) is a star with center weight \(a\), then \(J(z)=z^{a+1}+z^{a+2}\). If it is a path with interior weights \(p,q\), then \(J(z)=z^{p+1}+z^{q+1}\).

Within stars, \(J\) identifies the center weight, and (5) identifies the three leaf weights. Within paths, \(J\) gives the unordered interior weights \(\{p,q\}\), and (5) gives the unordered endpoint weights \(\{c,d\}\). The two possible endpoint assignments, after subtracting the interior edge \(\{p,q\}\) from \(G_2\), have pair multisets
\[
\{\{c,p\},\{d,q\}\},\qquad
\{\{c,q\},\{d,p\}\}.
\]
If these pair multisets agree, matching the first pair on the left to a pair on the right and cancelling a common entry gives \(p=q\) or \(c=d\). In either case the assignments are isomorphic as weighted paths.

It remains to exclude confusion between a star and a path. If their \(J\)'s agree, the path interior weights must be \(a,a+1\). Every star pair has an endpoint of weight \(a\). Hence the path endpoint adjacent to its interior vertex of weight \(a+1\) must have weight \(a\); write \(b\) for the other endpoint's weight. With these weights the path has edge-weight multiset
\[
\{\{a,b\},\{a,a+1\},\{a,a+1\}\}.
\]
The star, with the same overall weight multiset, has
\[
\{\{a,b\},\{a,a+1\},\{a,a\}\}.
\]
They differ since \(a+1\ne a\). Thus (6) separates the two possibilities.

In all cases the recovered hypergraph of nonleaf upper neighborhoods and the \(t_i\)'s recover the original bipartite tree: place one upper vertex incident with every member of each hyperedge and attach \(t_i\) upper leaves to lower vertex \(i\). This completes the four-lower-vertex proof. By duality the four-upper-vertex case follows as well. The smaller-side cases are credited to [7], as above.

## 4. Arbitrarily many lower vertices with distinct pendant counts

Assume that all \(t_i\)'s are distinct. By (5) these values are known, and they give canonical labels for the lower vertices.

We show by induction on \(k\geq2\) that all size-\(k\) hyperedges of \(\mathcal E\) can be recovered. The prefix marginal \(P_k\) is known by (4). Suppose all hyperedges of size smaller than \(k\) have been recovered, and calculate a baseline \(P_k^0\) from these and the known \(t_i\)'s only. Larger hyperedges cannot be completed in a prefix of length \(k\).

A length-\(k\) prefix completes a size-\(k\) hyperedge precisely when the unordered set of its vertices is that hyperedge. It can complete at most one such edge. Moreover, such a prefix contains no smaller nonleaf hyperedge: otherwise two distinct neighborhoods in \(\mathcal E\) would intersect in at least two vertices. Thus the baseline exponent of every variable for this prefix is simply the corresponding \(t_i\), and the additional completion increases only the exponent of \(z_k\) by one. It follows that
\[
\frac{P_k(z_1,\ldots,z_k)-P_k^0(z_1,\ldots,z_k)}{z_k-1}
=\sum_{\substack{E\in\mathcal E\\|E|=k}}\ 
  \sum_{(i_1,\ldots,i_k)\text{ an ordering of }E}
  \prod_{j=1}^k z_j^{t_{i_j}}.
\tag{9}
\]
The distinct values \(t_i\) allow us to read the ordered list of vertices from each monomial. Consequently (9) recovers all size-\(k\) hyperedges, completing the induction. Reassembling upper leaves and nonleaf neighborhoods as in Section 3 recovers the whole tree. This proves case (2), including its dual.

For example, one may take any tree on \(m\) lower vertices, insert one upper vertex into every edge, and attach distinct positive numbers of upper leaves to the lower vertices. This condition therefore allows unbounded \(m\) and matching number; the proof is not a bounded-order argument.

## 5. Reconstruction by principal-ideal deletions

We use a second method, based on Liu and Weselcouch [4]. Let \(P\) for this section denote an arbitrary finite naturally labeled poset, with \(n=|P|\). For weak enumerators let \(\zeta\) be evaluation at the alphabet \((1,0,0,\ldots)\); thus \(\zeta(K_P)=1\), including the empty poset. The homogeneous coproduct satisfies
\[
\Delta_{k,n-k}K_P=\sum_{\substack{I\text{ order ideal}\\|I|=k}}
  K_I\otimes K_{P\setminus I}.
\tag{10}
\]
Let \(\max_1\) be the linear functional of [4, Lemma 3.2] taking value one on \(K_R\) if the nonempty poset \(R\) has a unique maximal element, and zero otherwise. In a finite poset, every ideal with a unique maximal element is a principal ideal, and every principal ideal has this property. Therefore \((\max_1\otimes\zeta)\Delta_{k,n-k}K_P\) counts principal ideals of size \(k\). In the situation of interest, if there is exactly one ideal \(I\) of size \(k\) with one maximal element, then
\[
K_{P\setminus I}=(\max_1\otimes\mathrm{id})\Delta_{k,n-k}K_P.
\tag{11}
\]
This is exactly [4, Corollary 3.6] in the case of one maximal element. No connectedness assumption is needed.

Return to a rank-one tree. In any induced subposet, every principal ideal of size \(d+1\), \(d\geq1\), corresponds to a surviving upper vertex of positive degree \(d\); the dual gives surviving lower vertices of positive degree \(d\). Hence (10) determines both positive degree histograms even for the disconnected residual posets in our argument. Isolated vertices contribute only principal ideals of size one and are not counted in these histograms.

### 5.1 Recovering the graph of shared lower neighbors

Let \(U_0\) be the set of upper vertices of degree at least two. Assume that their degrees are distinct. Each \(u\in U_0\) of degree \(d\) has a unique principal ideal \(I_u\) of size \(d+1\). It consists of \(u\) and its adjacent lower vertices. Thus (11) determines \(K_{P\setminus I_u}\).

For \(k\geq1\), let \(h_k\) denote the number of original upper vertices of degree \(k\), except for \(u\), and let \(h'_k\) be the number of surviving positive-degree upper vertices of degree \(k\) after this deletion. Any other upper vertex \(v\) loses at most one lower neighbor: two shared neighbors of \(u,v\) would make a four-cycle. It loses one exactly when it shares a lower neighbor with \(u\). Denote by \(c_k\) the number of original degree-\(k\) upper vertices, other than \(u\), which lose one neighbor. Then
\[
h'_k=h_k-c_k+c_{k+1}\qquad(k\geq1).
\tag{12}
\]
Both histograms are determined, and starting with \(c_{k+1}=0\) above the maximum original degree, equation (12) recursively recovers all \(c_k\) for positive \(k\). In particular each degree-\(k\) vertex of \(U_0\) is distinguished by its degree label, and its adjacency to \(u\) in the shared-neighbor graph is known. We write \(H\) for this graph on \(U_0\): two vertices are adjacent whenever they share a lower neighbor in the original tree.

Every subset of \(U_0\) of size at least two forming a maximal clique of \(H\) is the set of nonleaf upper neighbors of a single lower vertex. To see this, a pair in \(H\) has a unique common lower neighbor \(z\). If a third vertex is adjacent to both but is not incident with \(z\), the two other common-neighbor witnesses must be distinct (otherwise the first pair has two witnesses), and they form a six-cycle with \(z\) and the three upper vertices. This is impossible. All vertices of a clique of size at least three therefore have the same witness as its first pair. The maximality of the clique implies it is the entire set of nonleaf upper neighbors of that witness. Conversely each such lower vertex with at least two neighbors in \(U_0\) gives a maximal clique, because any putative larger clique has the same witness as a pair. Distinct such lower vertices cannot give the same clique.

### 5.2 No upper leaves

Under condition (3a), \(U_0=U\). Construct one lower vertex for each maximal clique of \(H\) of size at least two, incident with its members. These are all lower vertices of degree at least two. For each \(u\in U\), its original degree minus the number of these cliques containing \(u\) is precisely its number of lower leaves; attach that many. This reconstructs the whole tree, proving (3a).

### 5.3 Upper leaves and separated nonleaf degrees

Assume (3b). If there are no nonleaf upper vertices, the connected tree is a star centered at a lower vertex (including the two-vertex case), already determined. Otherwise, every lower vertex is adjacent to at least one nonleaf upper vertex. Indeed, a lower vertex with only upper-leaf neighbors and those neighbors would form a whole connected component, contradicting the presence of a nonleaf upper vertex.

For every \(u\in U_0\), let \(T(u)\) be the multiset of original degrees of all its lower neighbors. The single deletion \(I_u\) determines \(T(u)\): every surviving original lower vertex is not adjacent to \(u\), and so keeps all its incident upper vertices and its original positive degree. An isolated upper vertex created by deletion has degree zero and is ignored. Thus subtracting the residual positive lower degree histogram from the original one gives exactly \(T(u)\).

It remains to find the degree of each lower vertex \(z\) corresponding to a maximal clique of \(H\) of size at least two. Select distinct members \(u,v\) of that clique. The unique lower neighbor they share is \(z\). In \(P\setminus I_u\), \(v\)'s degree becomes \(d(v)-1\), still at least two. The other original nonleaf upper vertices lose at most one neighbor, and their original degrees differ from \(d(v)\) by at least two. Thus no other surviving upper vertex has degree \(d(v)-1\); upper leaves have degrees at most one. Consequently we can apply (11) a second time in the possibly disconnected residual poset, deleting the principal ideal of \(v\) there.

By subtracting the positive lower histograms before and after this second deletion, we obtain the degree multiset of the lower neighbors of \(v\) in \(P\setminus I_u\). These neighbors have their original degrees, and \(z\) is exactly the one original lower neighbor of \(v\) which is missing. Hence this multiset is \(T(v)\) with one entry \(d(z)\) removed. We recover \(d(z)\) by multiset difference.

We can now reconstruct all lower vertices with at least two nonleaf upper neighbors. For a maximal clique \(C\) of size at least two in \(H\), create a lower vertex \(z\) incident with its members and attach \(d(z)-|C|\) upper leaves to \(z\). For each \(u\in U_0\), subtract from \(T(u)\) one entry \(d(z)\) for each such shared lower vertex \(z\) incident with it. The remaining multiset gives the degrees of the private lower neighbors of \(u\), those having exactly one neighbor in \(U_0\). For every such degree \(e\), create a lower vertex incident with \(u\) and \(e-1\) new upper leaves. All lower vertices are accounted for, as are all upper vertices, since every upper leaf has exactly one lower neighbor. This reconstructs the entire original poset and proves (3b).

For example, one can start with an arbitrary tree whose vertices constitute the nonleaf uppers of a desired rank-one tree, insert lower vertices into edges, attach arbitrary further upper leaves to these lower vertices, and add enough private lower neighbors to each nonleaf upper to give it a distinct specified degree separated from the others by at least two and at least three. The number of nonleaf uppers can be arbitrary. The positive upper degree labels ensure that no information about the identities of upper leaves is needed.

## 6. Checks and limits

The two reconstruction mechanisms are mathematically independent of the finite verifications. The supplied Python code generates all unlabelled trees up to a bounded order and considers both bipartite orientations. It checks pointed completion identities and profile collisions in the four-vertex-side case, also comparing a selection of profiles with a direct enumeration of pointed maps. It checks the degree-histogram and ideal-deletion reconstruction on the applicable trees, plus larger explicit examples. It does not replace any infinite-family proof.

Our results settle the enumerator reconstruction only in the stated rank-one regimes. They do not prove the full rank-one case or ADM Conjecture 1.2 for arbitrary orientations. They also do not settle the mixed strict/weak labeled-tree question. A bounded scholarly and public-code search found no same-scope resolution of these regimes beyond the earlier cases credited here. We do not claim absolute priority.

## References

[1] T. Hasebe and S. Tsujie, *Order quasisymmetric functions distinguish rooted trees*, Journal of Algebraic Combinatorics **46** (2017), 499--515. [arXiv:1610.03908v3](https://arxiv.org/abs/1610.03908v3). Theorems 1.3 and 5.1; Problem 6.1.

[2] J.-C. Aval, K. Djenabou and P. R. W. McNamara, *Quasisymmetric functions distinguishing trees*, Algebraic Combinatorics **6** (3) (2023), 595--614. DOI: [10.5802/alco.273](https://doi.org/10.5802/alco.273). [arXiv:2201.11763v3](https://arxiv.org/abs/2201.11763v3). Conjectures 1.1--1.3; Sections 2.2, 3.2--3.3 and 4.

[3] P. Alexandersson and R. Sulzgruber, *P-partitions and p-positivity*, International Mathematics Research Notices **2021** (14), 10848--10907. DOI: [10.1093/imrn/rnz130](https://doi.org/10.1093/imrn/rnz130). [arXiv:1807.02460](https://arxiv.org/abs/1807.02460). Theorem 5.6.

[4] R. I. Liu and M. Weselcouch, *P-partition generating function equivalence of naturally labeled posets*, Journal of Combinatorial Theory, Series A **170** (2020), 105136. DOI: [10.1016/j.jcta.2019.105136](https://doi.org/10.1016/j.jcta.2019.105136). [arXiv:1807.02865v2](https://arxiv.org/abs/1807.02865v2). Lemma 3.2 and Corollary 3.6.

[5] R. I. Liu and M. Weselcouch, *P-partitions and quasisymmetric power sums*, International Mathematics Research Notices **2021**, 12707--12747. DOI: [10.1093/imrn/rnz375](https://doi.org/10.1093/imrn/rnz375). [arXiv:1903.00551v2](https://arxiv.org/abs/1903.00551v2). Theorem 5.2.

[6] P. R. W. McNamara and R. E. Ward, *Equality of P-partition generating functions*, Annals of Combinatorics **18** (2014), 489--514. DOI: [10.1007/s00026-014-0236-7](https://doi.org/10.1007/s00026-014-0236-7). Section 3.

[7] R. Barritz, *P-partition uniqueness for posets of height two*, preprint version 2 (7 November 2026), [Hexagon:2612.02457v1](https://hexagonmath.org/2612.02457v1) (posted 15 December 2026). Theorem 1.1. The public record reports formal verification within its stated scope and does not document qualified human mathematical examination.
