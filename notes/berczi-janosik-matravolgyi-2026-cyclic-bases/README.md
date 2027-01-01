---
title: "Prescribed cyclic base orderings for laminar, co-laminar, and rank-three matroids"
date: "2027-01-01"
---

# Abstract

Bérczi, Jánosik, and Mátravölgyi conjectured that, for every matroid whose ground set is partitioned into prescribed bases, there is a cyclic ordering of the ground set in which each given basis is contiguous and every rank-sized cyclic interval is a basis. Their 2026 result establishes this for split matroids, even with the order of the basis blocks prescribed. We prove the same stronger statement for every laminar matroid and every dual of a laminar matroid, without any restriction on rank or on the number of blocks. The construction matches elements across consecutive blocks from the bottom up in a laminar hierarchy and orders them by their ages under the resulting cyclic permutation. A separate argument settles the prescribed-block question for every rank-three matroid, including nonsimple ones. For rank three we choose the first elements by a cyclic exchange and then solve a two-state cyclic compatibility problem for the last elements, using the incidence properties of rank-two flats. The unrestricted conjecture remains open.

# 1. The prescribed-block problem

All matroids and ground sets in this note are finite. We use \(M=(E,\mathcal B)\) for a matroid on ground set \(E\) with basis family \(\mathcal B\), \(r_M\) for its rank function, and \(r=r_M(E)\) for its rank. The closure of a subset \(X\) is denoted by \(\operatorname{cl}_M(X)\). If \(r\) is positive and \(B_1,\ldots,B_k\) are bases forming a partition of \(E\), then \(|E|=kr\). The cyclic indices \(i\) of the bases are taken modulo \(k\): \(B_{k+1}=B_1\).

A cyclic base ordering of a rank-\(r\) matroid is a cyclic ordering of its ground set in which every interval of \(r\) consecutive elements is a basis. The existence problem for such an ordering was posed in a general form by Kajitani, Ueno, and Miyano [2], and Gabow's two-base version [3] asks for such an ordering when \(E\) consists of two given disjoint bases, with the further requirement that each of the original bases be contiguous. The prescribed-block problem for arbitrary \(k\) is the following conjecture of Bérczi, Jánosik, and Mátravölgyi [1, p. 2, Conjecture 3 (BJM)]: for any partition of the ground set of a matroid into \(k\) given bases, a cyclic base ordering exists in which each of these given bases forms an interval. It does not require the intervals to follow each other in a preassigned order. Their Theorem 4 proves the conjecture for split matroids, and their Remark 5 notes that their result establishes the stronger conclusion with any prescribed cyclic order of the blocks.

We obtain the following additional cases of that stronger conclusion.

**Theorem 1.** Let \(M\) have positive rank \(r\), and let \((B_1,\ldots,B_k)\) be an ordered partition of \(E\) into bases, where \(k\geq 1\). If \(M\) is laminar, or if its dual \(M^*\) is laminar, there are linear orderings of the elements within the \(B_i\) whose concatenation, in the given cyclic block order, is a cyclic base ordering of \(M\).

**Theorem 2.** Let \(M\) have rank three, and let \((B_1,\ldots,B_k)\) be an ordered partition of \(E\) into bases, where \(k\geq1\). There are linear orderings of the elements within the \(B_i\) whose concatenation, in the given cyclic block order, is a cyclic base ordering of \(M\).

Theorem 1 covers arbitrary rank; it does not assert the result for all gammoids or for all strongly base-orderable matroids. Theorem 2 covers all rank-three matroids, including those with parallel elements. The case of a simple rank-three matroid is already included in the split-matroid result: simple rank-three matroids are paving, and paving matroids are split [1, p. 4]. We do not claim this old subcase as a new result. Neither theorem solves general BJM Conjecture 3. Rank zero has only an empty ground set under the stated partition condition and poses no substantive ordering problem; we take \(r\geq1\).

## 1.1. Relation to earlier results

The distinction between the conjectures is important. The ordinary cyclic-orderability conjecture asks for some ordering of the elements of a uniformly dense matroid, without specifying basis blocks. In particular, the coprime case of van den Heuvel and Thomassé, recalled in [1, p. 2], is not a result about retaining these prescribed blocks. A 2026 report by Fletcher [8] claims a solution of the remaining rank-three ordinary cyclic-orderability problem. Its stated result only requires a cyclic basis ordering of a uniformly dense rank-three matroid, not retaining a given partition or a prescribed cyclic order of that partition. We do not claim the ordinary rank-three cyclic-orderability result as new or independently verify that report's formalization. Split matroids with disjoint prescribed bases, in every rank and for all \(k\), are the full domain of [1, Theorem 4 and Remark 5], not part of the claimed new scope here. The introduction of [1] also lists the earlier positive cases of the two-base question, including graphic, sparse paving, rank at most five, split, regular, and strongly base-orderable matroids. Those cases with \(k=2\) must be distinguished from BJM's arbitrary-block problem. In particular the ordinary two-base theorem for transversal matroids, also illustrated by the common matching presentation in [7], is an older result. Indeed, choosing a rank-sized matching presentation and matching each basis to the same slots gives an immediate arbitrary-\(k\) construction for transversal matroids, by using one common slot order. We do not count that common-slot observation as a separate new theorem.

Another relevant earlier result is Lasoń's multiple cyclic exchange theorem [4, Theorem 1]. For \(k\) ordered bases and a prescribed subset of the first basis, there exist subsets of all the other bases such that shifting these subsets cyclically by one yields bases. For disjoint bases the shifted subsets have the same cardinality, by taking sizes of the new bases. In the notation of the present problem this resolves the existence of each individual cut position between two neighboring basis blocks, uniformly around the cycle; reversing the cyclic shift direction merely changes the indexing. What is additionally required in a cyclic base ordering is a **nested** choice for every possible cut position, all realized by the same ordered blocks. Theorem 2 will couple two different cut positions in rank three. It does not treat the existence of the individual cyclic exchanges as novel.

# 2. A simultaneous ordering lemma for laminar families

We first work with a set partition without assuming any matroid structure.

A family \(\mathcal L\) of subsets of \(E\) is *laminar* if any two of its members are either disjoint or one contains the other. Let \(B_1,\ldots,B_k\) partition \(E\), each of size \(r\geq1\). We assume \(k\geq2\) throughout this section; when \(k=1\), there is just the full block and the conclusions of the ordering lemma below are automatic. Define
\[
q_i(L)=|B_i\cap L| \qquad (L\in\mathcal L).
\]
For a linear ordering within \(B_i\), write \(P_i(j)\) for its prefix of length \(j\), including \(P_i(0)=\varnothing\) and \(P_i(r)=B_i\). All cyclic windows of length \(r\) in the concatenated blocks have the form
\[
W_i(j)=(B_i\setminus P_i(j))\cup P_{i+1}(j),\qquad 0\le j\le r.
\]
In particular, each such window has size \(r\).

**Lemma 2.1 (laminar crossing counts).** There exist linear orderings of all blocks, in their given cyclic order, such that for every \(L\in\mathcal L\), every \(i\), and every \(j\),
\[
|W_i(j)\cap L|\leq \max\{q_i(L),q_{i+1}(L)\}. \tag{1}
\]
Reversing the order within every block yields linear orderings such that for every \(L,i,j\) the associated crossing window \(\widetilde W_i(j)\) satisfies
\[
|\widetilde W_i(j)\cap L|\geq \min\{q_i(L),q_{i+1}(L)\}. \tag{2}
\]
The upper and lower inequalities are for the two specified orderings, not asserted simultaneously for a single ordering.

We prove this lemma by two steps. The first chooses bijections between successive blocks that preserve membership in laminar sets as much as possible; the second changes the within-block orderings so that those bijections have the needed prefix inequality even if they do not compose to the identity.

## 2.1. Hierarchy and maximal internal matchings

Discard an empty set if it occurs in \(\mathcal L\). Adjoin \(E\) and all singletons, retaining laminarity and not altering any original nonempty set. Regard the resulting family as the nodes of a rooted tree ordered by containment, root \(E\). Each non-root node has as parent its unique minimal proper superset in the enlarged family. The minimal nodes are singletons. The children of a nonsingleton node partition that node: laminarity gives disjointness of maximal proper subsets, and the presence of all singletons ensures coverage. Pad the tree by unary nodes below leaves as necessary until all leaves have the same depth \(D\). Each padded node carries the same subset as its singleton child or parent, as appropriate. Every element belongs to precisely one node at each depth. Call that node the element's category at that depth, and denote its category identifier by \(c_t(e)\) at depth \(t\), for \(0\le t\le D\). These identifiers can be any fixed distinct integer labels of the nodes at that depth. Root and singleton padding cause no ambiguity. For each original node \(L\) at depth \(d\), membership in \(L\) is equality of the category at depth \(d\) with that node's identifier.

For each ordered neighbor pair \((B_i,B_{i+1})\), choose a bijection
\[
F_i:B_i\longrightarrow B_{i+1}
\]
satisfying, simultaneously for every node \(L\) of this tree,
\[
|\{e\in B_i\cap L:F_i(e)\in L\}|=\min\{q_i(L),q_{i+1}(L)\}. \tag{3}
\]
Here and below the nodes introduced in the enlargement and padding are treated by the same membership convention.

Such a bijection is obtained by a bottom-up matching. For the pair \((B_i,B_{i+1})\) there are two sets of elements to match, of equal total size \(r\). At each leaf match as many pairs as possible from the two sets in that leaf. At an internal node, first retain all of the matches formed in its children and then pair arbitrary as-yet unmatched elements from the two sides within the node until one side in it is exhausted. Each child was already exhausted on at least one side, so no new match can have both endpoints in a previously processed child. The total number of pairs formed within a node is exactly the smaller of its two membership counts. This property cannot be disrupted by matches later formed at its ancestors: after processing the node only one side in it can be unmatched. At the root the total sizes are equal and all elements are matched. Thus the resulting bijection satisfies (3) for every node, including the original laminar sets.

Because the blocks partition \(E\), the bijections \(F_i\) together define a permutation \(F:E\to E\) taking block \(B_i\) to block \(B_{i+1}\). There is no assumption that \(F\) has order \(k\): its cycles can visit the blocks more than once.

## 2.2. Orders from backward ages

For \(e\in E\) and depth \(t\), define its *backward age* \(a_t(e)\) to be the largest nonnegative integer \(m\) such that all of
\[
e,\;F^{-1}(e),\;\ldots,\;F^{-m}(e)
\]
have the same category at depth \(t\), if such a largest integer exists. Set \(a_t(e)=\infty\) if all predecessors along that finite permutation cycle remain in the same category at that depth. We regard \(\infty\) as larger than every integer. For an element preserving its category from \(e\) to \(F(e)\), the age at that depth increases by one if it is finite and stays infinite otherwise. If its category changes, its new age is zero. In symbols,
\[
a_t(F(e))=
\begin{cases}
a_t(e)+1,&c_t(F(e))=c_t(e),\\
0,&c_t(F(e))\ne c_t(e),
\end{cases} \tag{4}
\]
where \(\infty+1=\infty\). This follows directly by comparing the predecessor sequence of \(F(e)\) to the one of \(e\).

Within every block sort its elements increasingly by the same lexicographic key
\[
\bigl(a_0(e),c_0(e),a_1(e),c_1(e),\ldots,a_D(e),c_D(e)\bigr). \tag{5}
\]
The last category identifies a singleton, so distinct elements have distinct keys and this is a strict linear order.

Fix a node \(L\) at depth \(d\) and an ordered neighbor pair of blocks \(B_i,B_{i+1}\). Let
\[
U=\{e\in B_i\cap L:F(e)\in L\}.
\]
Call the elements in \(U\) persistent in \(L\) across this pair. By (3), \(|U|=\min\{q_i(L),q_{i+1}(L)\}\). The crucial consequence of the sorting rule is the following.

**Claim.** If \(h\in B_i\setminus U\), \(e\in U\), and \(h\) precedes \(e\) in the order of \(B_i\), then \(F(h)\) precedes \(F(e)\) in the order of \(B_{i+1}\).

**Proof of the claim.** The element \(e\) and its image belong to \(L\), so their categories at every depth \(t\leq d\) are unchanged. At all such depths, the age of \(e\) therefore increases by one (with infinity unchanged), and the category identifier is unchanged.

First suppose the keys of \(h,e\) have a first differing pair of coordinates \((a_t,c_t)\) at some depth \(t\leq d\). At every depth before \(t\) the two keys agree. If \(h\) changes category at any depth at most \(t\), let \(s\) be the first such depth. For depths before \(s\), both elements preserve their categories, and the initially equal keys remain equal by (4). At depth \(s\), the age of \(F(h)\) becomes zero whereas the age of \(F(e)\) is at least one, or infinite. Therefore \(F(h)\) precedes \(F(e)\). If \(h\) does not change category at any depth at most \(t\), all common earlier coordinates remain common and the strict lexicographic comparison at depth \(t\) is preserved: adding one to finite ages and fixing infinity is strictly order preserving on the age set, and the category identifiers are unchanged. Again \(F(h)\) precedes \(F(e)\).

In the remaining case the keys agree at every depth at most \(d\), so \(h\) begins in the same category \(L\) as \(e\). Since \(h\notin U\), it must leave \(L\) under \(F\). It consequently changes category at some depth at most \(d\). The first such change makes its new age zero and leaves the earlier equal coordinates equal, as in the preceding case. This also gives \(F(h)\) before \(F(e)\). These cases exhaust the possibilities, proving the claim. \(\square\)

Notice that the argument handles changes between distinct children at any level of the hierarchy. A change at an earlier level overrides deeper comparisons, by the lexicographic choice. It also handles cycles permanently trapped in a category, through the infinite-age convention; no choice of an origin on a permutation cycle is required.

## 2.3. The prefix inequality

Write
\[
p_i(L,j)=|P_i(j)\cap L|.
\]
We first bound the number of persistent elements in the next prefix:
\[
|P_{i+1}(j)\cap F(U)|\leq |P_i(j)\cap U|. \tag{6}
\]
Indeed, suppose otherwise and let \(p=|P_i(j)\cap U|\). Some persistent element \(e\in U\setminus P_i(j)\) must have its image in \(P_{i+1}(j)\), since more than \(p\) images of persistent elements occur in that prefix. All \(j-p\) nonpersistent elements of the old prefix precede \(e\). The claim implies that their distinct images all precede \(F(e)\), and hence belong to the next prefix. Those images are disjoint from \(F(U)\) by the injectivity of \(F\); together with more than \(p\) images of persistent elements, this yields more than \(j\) distinct elements in the next prefix, a contradiction. This proves (6), also valid when \(j=0\) or \(j=r\).

Among the elements of \(B_{i+1}\cap L\), exactly \(|U|\) images arise from persistent elements of \(L\); the other \(q_{i+1}(L)-|U|\) are arrivals from outside \(L\). By (6),
\[
\begin{aligned}
p_{i+1}(L,j)
&\leq |P_i(j)\cap U|+q_{i+1}(L)-|U|\\
&\leq p_i(L,j)+q_{i+1}(L)-\min\{q_i(L),q_{i+1}(L)\}.
\end{aligned} \tag{7}
\]
The crossing window in the order (5) therefore satisfies
\[
\begin{aligned}
|W_i(j)\cap L|
&=q_i(L)-p_i(L,j)+p_{i+1}(L,j)\\
&\leq q_i(L)+q_{i+1}(L)-\min\{q_i(L),q_{i+1}(L)\}\\
&=\max\{q_i(L),q_{i+1}(L)\}.
\end{aligned}
\]
Every set \(L\) was included in the same hierarchy and the same sort, so the bound holds simultaneously for all of them.

Now reverse the order within each block. Its new prefix of length \(j\) consists precisely of the complement of the old prefix of length \(r-j\) in that block. Thus its new count is \(\widetilde p_i(L,j)=q_i(L)-p_i(L,r-j)\). Applying (7) with \(r-j\) in place of \(j\) gives
\[
\begin{aligned}
|\widetilde W_i(j)\cap L|
&=q_i(L)-\widetilde p_i(L,j)+\widetilde p_{i+1}(L,j)\\
&=q_{i+1}(L)+p_i(L,r-j)-p_{i+1}(L,r-j)\\
&\geq \min\{q_i(L),q_{i+1}(L)\}.
\end{aligned}
\]
This completes the proof of Lemma 2.1. \(\square\)

# 3. Application to laminar and co-laminar matroids

A laminar matroid \(M\) is specified by a laminar family \(\mathcal L\) of subsets of its ground set and capacities \(b(L)\) that are nonnegative integers. Its independent sets are exactly the sets \(I\subseteq E\) satisfying
\[
|I\cap L|\leq b(L)\qquad(L\in\mathcal L).
\]
This standard definition and the structural theory of the class are given by Fife and Oxley [5, p. 206]. We call a matroid *co-laminar* here if its dual is laminar.

**Proof of Theorem 1.** If \(k=1\), any order of the one basis works. Assume \(k\geq2\).

If \(M\) is laminar, each given basis \(B_i\) is independent, hence \(q_i(L)\leq b(L)\) for every \(i,L\). Construct the orderings of the blocks using the upper-bound part of Lemma 2.1. For each crossing window \(W_i(j)\) of size \(r\) and every constraint \(L\), (1) gives
\[
|W_i(j)\cap L|\leq \max\{q_i(L),q_{i+1}(L)\}\leq b(L).
\]
All such windows are independent sets of size equal to the rank of \(M\); they are bases. Therefore the concatenation with the prescribed cyclic block order gives the claimed cyclic base ordering.

If instead \(M^*\) is laminar, use a laminar presentation \((\mathcal L,b)\) of \(M^*\). The complements \(E\setminus B_i\) are dual bases by the definition of the dual matroid, so the laminar constraints imply
\[
q_i(L)=|B_i\cap L|\geq |L|-b(L)\qquad(i,L).
\]
Apply Lemma 2.1 directly to the equal-sized **primal** blocks \(B_i\), using its reversed, lower-bound ordering. For every \(r\)-window \(\widetilde W_i(j)\), (2) gives
\[
|\widetilde W_i(j)\cap L|\geq \min\{q_i(L),q_{i+1}(L)\}\geq |L|-b(L).
\]
Consequently \(|(E\setminus\widetilde W_i(j))\cap L|\leq b(L)\) for every dual constraint. The complement is dual-independent and has size \(|E|-r=r_{M^*}(E)\), so it is a dual basis. Hence \(\widetilde W_i(j)\) is a primal basis. Again the prescribed block order is retained. There is no need to partition \(E\) into bases of \(M^*\) or to assume its rank equals \(r\): the set-partition lemma was applied to the original primal blocks. \(\square\)

## 3.1. An example outside the known split and transversal classes

The following family illustrates the genuine scope of the laminar result. For every \(r\geq3\), let \(E\) consist of \(r+1\) disjoint classes \(Q_0,\ldots,Q_r\), each having \(r\) elements. Take the independence condition
\[
|I|\leq r,\qquad |I\cap Q_j|\leq1\quad(0\leq j\leq r).
\]
These are laminar constraints (root \(E\) and its disjoint children \(Q_j\)). The corresponding matroid is the parallel extension of the uniform matroid \(U_{r,r+1}\) in which each original element is replaced by a parallel class of size \(r\). There are \(k=r+1\) disjoint rank-\(r\) bases partitioning the ground set: label the elements of \(Q_j\) by the \(r\) indices \(i\in\{0,\ldots,r\}\setminus\{j\}\). Then \(B_i\) consists of the elements labeled \(i\), one in each class except \(Q_i\).

This matroid is connected, since elements of the same class form a two-element circuit and any elements from different classes can be placed together in a circuit consisting of one element from each of the \(r+1\) classes. Each \(Q_j\) is a proper rank-one cyclic flat (union of circuits), and \(Q_j\cup Q_\ell\) for \(j\ne\ell\) is a rank-two cyclic flat, still proper since \(r\geq3\). Thus the lattice of cyclic flats contains
\[
\varnothing\subsetneq Q_j\subsetneq Q_j\cup Q_\ell\subsetneq E.
\]
For a connected split matroid the proper nonempty cyclic flats must form a clutter, meaning that no two distinct such flats are comparable under inclusion; see Ferroni and Schröter [6, Definition 2.1]. Our family is therefore not split.

It is also not transversal. In a transversal matroid given by a family of allowable matching slots, two parallel nonloops must have the same single allowable slot: otherwise their nonempty lists of slots admit a pair of distinct representatives. Each \(Q_j\) has at least two parallel nonloops, so in any such presentation all its members must have that same single slot. Two different classes must use different slots, since their representatives are independent in pairs. This would permit a simultaneous matching of \(r+1\) representatives, one from every class, contradicting rank \(r\). Thus the family is not covered by either the earlier split theorem or the common-slot construction for transversal matroids. It illustrates a positive family with both rank and number of prescribed blocks unbounded; we do not claim novelty for the underlying matroids themselves.

# 4. The rank-three argument

In this section all bases have size three. A nonloop element is a point of the simplification of the matroid, with parallel elements identified. We can work with these points for incidence arguments while retaining the actual, distinct ground-set elements of the prescribed bases for all exchanges. A basis consists of three distinct, noncollinear points. For distinct points \(x,y\), the rank-two flat \(\operatorname{cl}(\{x,y\})\) is denoted by the line \(xy\). Two distinct lines have at most one point in common: otherwise their intersection would contain two distinct points and hence a rank-two subset spanning both lines. These statements about lines hold in an abstract simple rank-three matroid, without representability. In the original matroid they mean the closures of the corresponding parallel classes.

For a base block \(B_i\), choosing distinct first and last elements \(f_i,l_i\in B_i\) determines the middle element and hence a linear ordering of the three elements. Besides the original bases, the only rank-three windows that cross from \(B_i\) into \(B_{i+1}\) are the windows with one and with two elements from \(B_{i+1}\). These are exactly
\[
(B_i\setminus\{f_i\})\cup\{f_{i+1}\},\qquad
(B_{i+1}\setminus\{l_{i+1}\})\cup\{l_i\}. \tag{8}
\]
We seek a cyclic choice of the \(f_i\)'s satisfying the first group of basis conditions and a disjoint cyclic choice of the \(l_i\)'s satisfying the second group.

## 4.1. Interpolating an exchange through intermediate bases

The following elementary exchange observation is useful for forcing one first-element transition.

**Lemma 4.1.** Let \(A,B,C\) be pairwise disjoint bases of a matroid (of arbitrary positive rank). Suppose \(a\in A\), \(c\in C\), and \(A-a+c\) is a basis, where \(A-a+c\) denotes \((A\setminus\{a\})\cup\{c\}\). Then there exists \(b\in B\) such that both \(A-a+b\) and \(B-b+c\) are bases.

**Proof.** The first given basis condition says \(c\notin\operatorname{cl}(A\setminus\{a\})\). Let \(S=\{b\in B:B-b+c\in\mathcal B\}\); this is the fundamental circuit of \(c\) with respect to \(B\), with \(c\) removed. In particular \(c\in\operatorname{cl}(S)\). If every element of \(S\) were in \(\operatorname{cl}(A\setminus\{a\})\), then so would its closure and thus \(c\), a contradiction. Choose \(b\in S\) outside this closure. By definition of \(S\), both desired bases exist. \(\square\)

This same argument applied to the fundamental circuit of \(a\) with respect to \(B\) for two disjoint bases \(A,B\) shows that there is a symmetric exchange partner \(b\in B\) of any \(a\in A\): both \(A-a+b\) and \(B-b+a\) are bases. This is a standard symmetric basis exchange fact, not a new claim here.

By repeated application of Lemma 4.1, a directed exchange \(a\to c\) from one base to a later base can be interpolated through any ordered list of intermediate disjoint bases. Each interpolation replaces the direct edge by two legal edges. Consequently, in any cyclic list of distinct prescribed blocks \((B_1,\ldots,B_k)\) with \(k\geq2\), if a particular adjacent pair \(A=B_i,\ B=B_{i+1}\) admits a symmetric exchange \(a\leftrightarrow b\), then we can force \(f_i=a,\ f_{i+1}=b\) in a cyclic sequence of first choices satisfying all the first conditions of (8). Use the direct exchange \(a\to b\), and interpolate the return exchange \(b\to a\) through all the remaining blocks in their given cyclic order. If there are no intermediate blocks the return exchange already holds.

## 4.2. The two-state transitions for last elements

Fix any cyclic sequence of first choices \(f_i\) satisfying the first group of (8). Put \(R_i=B_i\setminus\{f_i\}\). Between \(R_i\) and \(R_{i+1}\), define a bipartite relation by an edge \(x\to y\) for \(x\in R_i,\ y\in R_{i+1}\) exactly when
\[
B_{i+1}-y+x\in\mathcal B.
\]
This is a relation on two elements at each side.

**Lemma 4.2.** Every such relation has no isolated row or column, and hence contains a perfect matching. If at least one relation has three or four edges, then there is a cyclic choice of \(l_i\in R_i\) following a legal edge at every successive pair.

**Proof.** Consider \(A=B_i\), \(B=B_{i+1}\), \(a=f_i\), \(b=f_{i+1}\), and write \(B\setminus\{b\}=\{s,t\}\). Since \(A-a+b\) is a basis, the other two elements of \(A\) are nonparallel to \(b\), are nonparallel to each other, and do not lie with \(b\) on one line. If \(x\in A\setminus\{a\}\) had no legal target in \(B\setminus\{b\}\), it would be on both lines \(bs\) and \(bt\). These lines are distinct because \(B\) is a basis, so their only common point is \(b\). This would make \(x\) parallel to \(b\), a contradiction. No row is isolated. If a column, say the target \(s\), had no legal predecessor, both elements of \(A\setminus\{a\}\) would lie on the line \(bt\). Together with \(b\) they could not form a basis, contrary to \(A-a+b\). Hence there is no isolated column either.

A bipartite relation on two elements per side with no isolated row or column contains a perfect matching (for two rows, the only obstruction would be that both rows have the same sole target, making the other column isolated). Choose one matching from every relation; each is a bijection between the two element sets. Their composition around the cycle is a bijection of a two-element set. If it is the identity, following the matchings from either choice gives the desired cyclic sequence of last elements. Otherwise the composition is the transposition. Start at a boundary having at least three edges, and let \(x\to y\) be an edge outside its chosen matching. At this boundary, instead of taking the matched edge out of \(x\), take \(x\to y\). There are two targets, so \(y\) is the other one. Following every other chosen matching around the cycle gives the opposite endpoint compared with following only the matching edges, since those other maps are bijections. The matching-only composition would return the other element of the initial two-element set, hence the modified route returns \(x\). This is a legal cyclic sequence. \(\square\)

For an allowed first transition \(a\to b\) between bases \(A,B\), call it *rigid* if this last-element relation has exactly two edges; these then form a perfect matching, by Lemma 4.2 applied locally. Call it *nonrigid* otherwise. We will need a symmetric first exchange which is nonrigid in the forward direction. To characterize rigidity, write the other elements of \(B\) as \(s,t\). An element \(x\in A\setminus\{a\}\) is an illegal predecessor of \(s\) precisely when \(x\) lies on \(bt\), and an illegal predecessor of \(t\) precisely when \(x\) lies on \(bs\). Since both elements of \(A\setminus\{a\}\) together with \(b\) form a basis, they cannot lie on the same line through \(b\) and neither is parallel to \(b\). Therefore:

**Rigidity test.** For an allowed first transition \(a\to b\), the last-element relation is rigid if and only if the two points of \(A-a\) lie one each on the two distinct lines through \(b\) and the two other points of \(B\). In particular, if either remaining point is outside both those lines, the first transition is nonrigid.

The test applies when points of \(A\) and \(B\) coincide in the simplification; only the actual ground elements of the two prescribed blocks are disjoint.

## 4.3. Existence of a nonrigid symmetric exchange

**Lemma 4.3.** Let \(A,B\) be disjoint bases of a rank-three matroid. If the unordered sets of their three parallel classes differ, there exist \(a\in A,\ b\in B\) such that \(a\leftrightarrow b\) is a symmetric exchange and its forward transition from \(A\) to \(B\) is nonrigid.

**Proof.** Use point notation in the simplification. Each basis represents three distinct noncollinear points. We separate the cases of two, one, or no common point between their unordered point sets. A common point \(p\) in this notation means two distinct ground-set elements in the original disjoint bases that are parallel; exchanging them symmetrically preserves both bases. All exchanges described below are exchanges of the original elements from the respective blocks.

**Case 1: two common points.** Write the two bases as \(A=\{p,q,x\}\), \(B=\{p,q,y\}\), where \(x\) and \(y\) are distinct points. The exchange \(p\leftrightarrow p\) is symmetric. If this first transition is rigid, the common remaining point \(q\) lies on \(pq\), so the remaining point \(x\) must lie on \(py\), by the rigidity test. Likewise rigidity for the symmetric exchange \(q\leftrightarrow q\) requires \(x\) to lie on the line \(qy\). If both transitions were rigid, the distinct \(x,y\) would lie on both lines \(py,qy\), hence their unique line would contain both \(p,q\). Then \(\{p,q,x\}\) would not be a basis. At least one of the two symmetric exchanges is nonrigid.

**Case 2: one common point.** Write
\[
A=\{p,a_2,a_3\},\qquad B=\{p,b_2,b_3\}.
\]
If the exchange \(p\leftrightarrow p\) is nonrigid we are done. Otherwise the rigidity test, after renaming the remaining points of \(B\) if necessary, gives
\[
a_2\in pb_2,\qquad a_3\in pb_3.
\]
The two lines are distinct. Exchanging \(a_2\leftrightarrow b_2\) is symmetric: the point \(b_2\) is on \(pa_2\) and is not \(p\), so it is outside \(pa_3\); similarly \(a_2\) is outside \(pb_3\). For this new first exchange, the two lines used in the rigidity test are \(b_2p\) and \(b_2b_3\). The point \(a_3\) lies on \(pb_3\), distinct from both \(p,b_3\). Since \(b_2\) is off the line \(pb_3\), its lines to \(p\) and \(b_3\) meet that line only at \(p\) and \(b_3\), respectively. Hence \(a_3\) is outside both \(b_2p\) and \(b_2b_3\). The exchange \(a_2\leftrightarrow b_2\) is thus nonrigid.

**Case 3: no common points.** Choose any symmetric exchange \(a_1\leftrightarrow b_1\) between \(A=\{a_1,a_2,a_3\}\) and \(B=\{b_1,b_2,b_3\}\); such an exchange exists by symmetric basis exchange. If it is nonrigid we are done. If it is rigid, rename the two remaining points of \(B\) so that
\[
a_2\in b_1b_2,\qquad a_3\in b_1b_3.
\]
The two lines are distinct because \(B\) is a basis, and all six points are distinct.

If the forward exchange \(a_2\to b_2\) preserves a basis, it is automatically symmetric: \(a_2\) lies on \(b_1b_2\), is not \(b_1\), and therefore is outside \(b_1b_3\). For the first exchange \(a_2\leftrightarrow b_2\), the rigidity test uses lines \(b_2b_1\) and \(b_2b_3\). The point \(a_3\) on \(b_1b_3\) is distinct from \(b_1,b_3\), and \(b_2\) is not on \(b_1b_3\), so \(a_3\) belongs to neither of those two lines. This gives a nonrigid symmetric exchange. If instead \(a_3\to b_3\) preserves a basis, the same reasoning with indices 2 and 3 interchanged gives a nonrigid symmetric exchange.

It remains that neither forward exchange preserves a basis. Then necessarily
\[
b_2\in a_1a_3,\qquad b_3\in a_1a_2.
\]
We claim that \(a_2\leftrightarrow b_1\) is symmetric and nonrigid. To see symmetry, \(b_1\) cannot be on \(a_1a_3\): otherwise that line, containing \(b_2\), would be the line \(b_1b_2\), and hence would contain \(a_2\). This contradicts the independence of \(A\). Thus \(A-a_2+b_1\) is a basis. Also \(a_2\) is outside \(b_2b_3\), since \(a_2\in b_1b_2\), \(b_1\notin b_2b_3\), and \(a_2\ne b_2\). Thus \(B-b_1+a_2\) is a basis.

Finally, for this first exchange, the remaining point \(a_3\) belongs to \(b_1b_3\). If the transition were rigid, the rigidity test would place \(a_1\) on \(b_1b_2\): \(a_3\) is already on \(b_1b_3\) and is not \(b_1\). Since \(a_2\) also lies on \(b_1b_2\), that line would equal \(a_1a_2\). It would then contain \(b_3\) by the failure of the exchange \(a_3\to b_3\). All three points of \(B\) would be collinear, impossible. Thus \(a_2\leftrightarrow b_1\) is nonrigid. This completes the last case and the proof. \(\square\)

## 4.4. Completing the cyclic ordering

**Proof of Theorem 2.** The case \(k=1\) is immediate, so suppose \(k\geq2\). If the sets of parallel classes in all prescribed bases \(B_i\) are identical, choose a common ordering of those three distinct classes and order the elements in each basis by that class order. Every three-element cyclic window then contains one element of each of those classes: it uses either a full block or a suffix of one block followed by the complementary prefix of the next. Representatives of the same three classes as a basis form a basis. This proves the result in this case.

Otherwise some adjacent pair of blocks in the specified cycle has different unordered parallel-class sets. Indeed if every adjacent pair had the same sets they would all be identical. Choose such a pair \(A=B_i,B=B_{i+1}\). By Lemma 4.3 there exists a symmetric exchange \(a\leftrightarrow b\) which is nonrigid from \(A\) to \(B\). Force these two elements to be the first choices in their blocks and interpolate the reverse exchange through the other blocks, using Lemma 4.1 as in Section 4.1. This gives a cyclic first-element sequence \(f_1,\ldots,f_k\) satisfying the first group of (8), with a nonrigid transition at the chosen boundary.

Construct all the two-state last-element relations of Section 4.2. Each contains a perfect matching and the chosen nonrigid boundary has at least one extra edge. Lemma 4.2 gives a cyclic last-element sequence \(l_1,\ldots,l_k\), with \(l_i\ne f_i\) in every block, satisfying the second group of (8). Order \(B_i\) with \(f_i\) first, \(l_i\) last, and its third element in the middle. Every cyclic window of size three is either an original basis or belongs to one of the two groups in (8). All are bases, proving the theorem. \(\square\)

The argument did not assume that the matroid is simple or that it is representable over any field. Parallel classes were used only to describe point incidences in its simplification, retaining distinct occurrences of the elements in the given disjoint bases throughout. The result thus includes rank-three cases beyond the known simple paving and split cases. We do not infer any general-rank result for strongly base-orderable matroids by this proof, and we do not extend the two-state argument by merely assuming a similar result for a larger set of states.

# 5. Exact finite regression and scope

The accompanying `verify.py` runs finite integer-incidence checks with Python's standard library. It is not a proof by exhaustive checking of all matroids. It tests the two constructive arguments above as follows.

* Given various equal-sized ordered set partitions and recursively generated laminar hierarchies, construct the bottom-up matching at every successive pair of blocks, verify (3) at every category, compute the backward ages including the infinite value, and sort by (5). Check the image-order claim on every tested node and transition, all upper prefix/window counts, and all lower counts on reversal. With capacities chosen from the block counts, the original blocks are bases of the resulting laminar matroid, or their complements are bases of the associated laminar dual presentation. Verify the full cyclic basis property for these test instances, including the explicit parallel-extension family described in Section 3.1.
* For rank three, use projective points over finite prime fields with distinct copies of a point in different blocks representing parallel matroid elements. Exact nonzero determinants test bases. Enumerate pairs of projective bases in the orders tested for the local nonrigid symmetric exchange lemma, including zero, one, and two common points. For multiple cyclic lists of bases, choose a forced nonrigid symmetric first edge, construct the remaining first choices using legal exchange paths, and use the two-state matching construction (including its extra-edge alternative) to choose disjoint last elements. Test every resulting crossing window. This also tests instances in which all blocks have the same point classes.

The generated `verification.txt` gives the actual fixed-seed finite regression counts. The proofs in Sections 2–4 establish the stated universal results over all the relevant matroids, including nonrepresentable rank-three matroids, and do not depend on the finite regressions.

The known arbitrary-block split-matroid theorem of BJM [1] is expressly credited, as are the older two-base cases, the individual-cut cyclic exchange theorem [4], and the immediate transversal common-slot construction. Our contribution is the simultaneous hierarchy-ordering and reversed dual construction for laminar and co-laminar matroids, and the rank-three cyclic compatibility result with arbitrary prescribed block order. We make no assertion of the general BJM conjecture, the unrestricted cyclic-orderability conjecture, or a proof for all strongly base-orderable matroids. This is an independently internally checked, AI-assisted research note; a bounded source and repository review was made, and no external peer review or absolute publication priority is claimed.

# References

[1] K. Bérczi, Á. Jánosik, and B. Mátravölgyi, *Cyclic Ordering of Split Matroids*, Electronic Journal of Combinatorics **33**(1) (2026), P1.20. DOI: [10.37236/13537](https://doi.org/10.37236/13537). [Published full text](https://real.mtak.hu/236600/1/13537-PDFfile-58658-1-10-20260115.pdf), pp. 1–3, Conjectures 1–3, Theorem 4 and Remark 5, including the arbitrary-order split theorem; p. 4 for the relation of paving to split matroids. Also [arXiv:2411.01061](https://arxiv.org/abs/2411.01061).

[2] Y. Kajitani, S. Ueno, and H. Miyano, *Ordering of the elements of a matroid such that its consecutive \(w\) elements are independent*, Discrete Mathematics **72** (1988), 187–194. DOI: [10.1016/0012-365X(88)90209-9](https://doi.org/10.1016/0012-365X(88)90209-9). Historical reference for the ordinary cyclic-orderability conjecture; the precise modern formulation as uniform density is given in [1, Conjecture 2].

[3] H. N. Gabow, *Decomposing symmetric exchanges in matroid bases*, Mathematical Programming **10** (1976), 271–276. DOI: [10.1007/BF01580672](https://doi.org/10.1007/BF01580672). Historical reference for the two-base conjecture; see [1, Conjecture 1]. The earlier author report, [1974 technical report](https://spl.cde.state.co.us/artemis/ucbserials/ucb51110internet/1974/ucb51110053internet.pdf), Section 4, is also accessible. The 1976 journal full text was not relied upon here.

[4] M. Lasoń, *Matroid multiple cyclic exchange property*, [arXiv:1605.09749v1](https://arxiv.org/pdf/1605.09749v1) (2016), pp. 1–2, Theorem 1. Multiple cyclic exchange for any prescribed subset of the first basis, distinct from the simultaneous nested-prefix requirement.

[5] T. Fife and J. Oxley, *Laminar matroids*, European Journal of Combinatorics **62** (2017), 206–216. DOI: [10.1016/j.ejc.2017.01.002](https://doi.org/10.1016/j.ejc.2017.01.002). [Author manuscript](https://www.math.lsu.edu/~oxley/LaminarMatroids_revised.pdf), p. 1 for the capacity definition of laminar matroids and the relationship to gammoids.

[6] L. Ferroni and B. Schröter, *The Merino–Welsh Conjecture for Split Matroids*, Annals of Combinatorics **27** (2023), 737–748. DOI: [10.1007/s00026-022-00628-w](https://doi.org/10.1007/s00026-022-00628-w). Definition 2.1 gives the characterization of connected split matroids by the clutter condition on proper nonempty cyclic flats, used to distinguish the example in Section 3.1.

[7] A. de Mier, *Transversal matroids*, [lecture notes/slides (2015)](https://web.mat.upc.edu/anna.de.mier/paperots/transversal_matroids.pdf#page=186), section on the cyclic ordering problem, the standard two-base matching-presentation argument. The common-slot observation in Section 1.1 uses that same presentation idea and is not counted as a separate new result.

[8] A. Fletcher, *Cyclic basis orderings of uniformly dense rank-three matroids* (2026), author-reported solution of the rank-three ordinary cyclic-orderability problem, [MathDB solution post](https://mathdb.com/p/d0bf9a54b236/rank-three-case-of-the-kajitani-ueno-miyano-cyclic-orderabil), deposited report [10.5281/zenodo.21813715](https://doi.org/10.5281/zenodo.21813715). Its stated theorem does not require prescribed basis blocks; the post reports a Lean formalization, which is not checked here.

This note is not an externally reviewed publication.
