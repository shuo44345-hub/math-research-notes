---
title: "Disconnected invariably generating graphs of soluble groups"
subtitle: "A negative answer to Garzoni's Question 3.1, with an unbounded supersoluble family"
date: "2027-01-02"
geometry: margin=1in
fontsize: 11pt
---

## Abstract

The invariably generating graph of a finite group has nonidentity conjugacy classes as vertices, with adjacency defined by generation for every pair of representatives. Garzoni asked in 2021 whether the graph remaining after isolated vertices are deleted must be connected for every invariably two-generated finite soluble group. We give a negative answer: the soluble group $S_3\times A_4$, of order $72$, has a nonisolated invariably generating graph consisting of two copies of $K_{1,2}$. There are also supersoluble examples of square-free order. In fact, for every integer $r\geq 1$ we construct a finite supersoluble metabelian group of square-free order that is invariably two-generated and has exactly $2^{r-1}$ connected components in its nonisolated graph. The proof uses elementary conjugacy in Frobenius groups, the subdirect-product criterion, and the classical graph tensor product. Exact finite computations accompany, but are not needed for, the proofs.

## 1. The question and notation

For a finite group $G$, let $\Lambda(G)$ be the undirected simple graph on its conjugacy classes other than $\{1\}$. Distinct classes $C,D$ are adjacent if

\[
\langle c,d\rangle=G\qquad\text{for every }c\in C,\ d\in D.
\]

Denote by $\Lambda^+(G)$ the graph obtained by deleting isolated vertices. The minimum size of an invariably generating set is denoted by $d_I(G)$. In particular, for a finite noncyclic group, the existence of an edge implies $d_I(G)=2$.

In [1, Question 3.1, p. 460], Garzoni asks if $\Lambda^+(G)$ is connected whenever $G$ is soluble and invariably two-generated. He establishes that the analogous disconnectedness phenomenon can occur with arbitrarily many components for nonsoluble direct powers of $\mathrm{PSL}_2(q)$, and notes that the nilpotent case of the question is positive, by the result for the ordinary generating graph [2]. The original question imposes no restriction on direct decomposability. Its answer is negative even for metabelian groups, as follows.

**Theorem 1.** The following assertions hold.

1. For $G=S_3\times A_4$, we have $d_I(G)=2$, and $\Lambda^+(G)$ is the disjoint union of two $K_{1,2}$. In particular, $G$ is a soluble counterexample of order $72$ involving only the primes $2$ and $3$.
2. There is a supersoluble counterexample of square-free order $210$, whose $\Lambda^+$ consists of two $K_{4,2}$.
3. For every integer $r\geq 1$, there is a finite supersoluble metabelian group $G_r$ of square-free order with $d_I(G_r)=2$ and exactly $2^{r-1}$ connected components in $\Lambda^+(G_r)$. Every such component is a complete bipartite graph with both parts nonempty.

No assertion of minimal counterexample order is made.

## 2. Direct products with independent quotients

For graphs $X_i$, write $\bigotimes_i X_i$ for their tensor product: its vertices are tuples of vertices of the factors, and two tuples are adjacent exactly when their entries are adjacent in every coordinate.

**Lemma 2 (product criterion).** Let $G_1,\ldots,G_r$ be finite noncyclic groups. Suppose every subgroup of $G=\prod_iG_i$ that projects onto every factor is all of $G$. Then

\[
\Lambda^+(G)\cong\bigotimes_{i=1}^r\Lambda^+(G_i).
\tag{1}
\]

The hypothesis holds if the factor orders are pairwise coprime. For two finite soluble groups it also holds if their abelianizations have coprime orders.

**Proof.** Every conjugacy class of $G$ has the form $\prod_i C_i$, where $C_i$ is a conjugacy class of $G_i$ (possibly its identity class). Two classes $\prod_i C_i$, $\prod_i D_i$ invariably generate $G$ only if each coordinate pair invariably generates $G_i$, by projection and the ability to choose representatives independently. Conversely, if all coordinate pairs invariably generate their factors, then for every choice of representatives the generated subgroup projects onto every factor. It is all of $G$ by hypothesis.

If $C_i=D_i$, the pair cannot invariably generate a noncyclic $G_i$: one may choose the same representative twice. If either class is the identity class, generation by the pair is likewise impossible. Thus no nonisolated vertex of $\Lambda(G)$ has an identity-class coordinate, and every coordinate of a nonisolated vertex belongs to $\Lambda^+(G_i)$. Conversely, a tuple of nonisolated factor vertices has a neighboring tuple by choosing any one neighbor per coordinate. This proves (1), respecting the deletion of isolated vertices and the simple-graph convention.

If the factor orders are pairwise coprime and $L\leq G$ projects onto all factors, each $|G_i|$ divides $|L|$. Their product divides $|L|$, and $|L|\leq|G|=\prod_i|G_i|$.

For the last assertion, let $L\leq G_1\times G_2$ be subdirect and set

\[
N_1=\{g:(g,1)\in L\},\qquad N_2=\{h:(1,h)\in L\}.
\]

The projections being surjective, these are normal in the respective factors. Sending $gN_1$ to $hN_2$ when $(g,h)\in L$ is a well-defined isomorphism $G_1/N_1\cong G_2/N_2$. Indeed, two lifts with the same first coordinate differ in the second by $N_2$, and changing the first coordinate by $N_1$ does not change the second coset. The map is a surjective homomorphism by closure of $L$, and the corresponding map from $G_1$ has kernel $N_1$. This is the elementary subdirect formulation of Goursat's lemma.

A nontrivial common quotient $Q$ of two soluble groups is soluble and has nontrivial abelianization: otherwise $Q'=Q$ and its derived series could never end at $1$. The abelianization $Q/Q'$ is a quotient of each factor's abelianization. Coprime factor abelianizations therefore force $Q=1$. The two normal subgroups in the preceding construction are then the whole factors, so $L$ contains both coordinate factors and equals their direct product. $\square$

The graph-theoretic part of the argument is classical. Weichsel [3, Theorem 1 and Corollary, pp. 49--50] proved that the tensor product of two connected bipartite graphs has exactly two connected components. Garzoni [1, Lemma 2.6 and Section 3] similarly used bipartiteness in the setting of invariably generating graphs of simple groups. We use the following explicit complete-bipartite version, giving its direct proof to specify every component.

**Lemma 3.** Suppose $X_i=K_{a_i,b_i}$ with $a_i,b_i\geq 1$ for $1\leq i\leq r$. Label the two respective parts $U_{i,0},U_{i,1}$. For $\varepsilon\in\{0,1\}^r$, set

\[
W_\varepsilon=\prod_{i=1}^rU_{i,\varepsilon_i},\qquad
\overline\varepsilon=(1-\varepsilon_1,\ldots,1-\varepsilon_r).
\]

Then the connected components of $\bigotimes_i X_i$ are precisely the induced graphs on $W_\varepsilon\cup W_{\overline\varepsilon}$, one per unordered complementary pair. In particular, there are exactly $2^{r-1}$ components. The component has part sizes $|W_\varepsilon|$ and $|W_{\overline\varepsilon}|$.

**Proof.** Every edge must switch the part in every coordinate, so it joins a tuple of type $\varepsilon$ to one of type $\overline\varepsilon$. All such pairs are edges, since every coordinate graph is complete bipartite. The type sets are nonempty, and the complement operation has no fixed point for $r\geq1$. Distinct complementary type pairs have no edges between them, whereas each pair gives a nonempty complete bipartite connected graph. $\square$

## 3. Prime-kernel Frobenius factors

Let $p,q$ be distinct primes, with $q\mid p-1$, and $u\in\mathbb F_p^\times$ of order $q$. Define $F(p,q;u)=C_p\rtimes C_q$ using multiplication by $u$ on the normal cyclic group of order $p$. In additive coordinates its elements are $(a,i)\in\mathbb F_p\times\mathbb Z/q\mathbb Z$, with multiplication

\[
(a,i)(b,j)=(a+u^ib,i+j).
\tag{2}
\]

The normal kernel is $N=\{(a,0):a\in\mathbb F_p\}$, and the complement is $H=\{(0,i):i\in\mathbb Z/q\mathbb Z\}$.

**Lemma 4.** The graph of this noncyclic group is

\[
\Lambda(F(p,q;u))=\Lambda^+(F(p,q;u))
   \cong K_{(p-1)/q,q-1}.
\tag{3}
\]

**Proof.** Nonidentity kernel conjugacy classes are the $u$-orbits on $\mathbb F_p^\times$, so there are $(p-1)/q$ of them. For $i\neq0$, conjugation of $(a,i)$ by a kernel element $(v,0)$ replaces its first coordinate by $a+(1-u^i)v$. The factor $1-u^i$ is nonzero. Thus all elements with fixed $i\neq0$ are conjugate to $(0,i)$, and different $i$ cannot be conjugate because the quotient by $N$ is abelian. The outside classes are exactly these $q-1$ classes.

Two kernel classes cannot invariably generate: all their representatives lie in $N$. Two outside classes cannot invariably generate, since their representatives can both be chosen in the proper subgroup $H$. For a nonidentity kernel element $x$ and any outside element $y$, the subgroup $\langle x,y\rangle$ contains $N$ (as $p$ is prime) and projects onto the quotient of order $q$ (as $q$ is prime). It equals the whole group. This applies to every choice of representatives, so the cross-part pairs are exactly the edges. Both parts are nonempty and every vertex survives deletion of isolated vertices. $\square$

The semidirect factor is metabelian, because both $N$ and the quotient are abelian. It is supersoluble, because $1<N<F(p,q;u)$ is a normal series with cyclic prime-order factors.

## 4. Two explicit counterexamples

First take $G_1=S_3$ and $G_2=A_4$.

The two nonidentity conjugacy classes of $S_3$ are the transpositions and the three-cycles. Equivalently $S_3=F(3,2;-1)$, and by Lemma 4 its graph is $K_{1,1}$.

In $A_4$, the normal Klein four subgroup $V$ has its three nonidentity elements in one conjugacy class. All eight elements outside $V$ are three-cycles, partitioned into two classes of size four each, corresponding to the two nonzero cosets of $V$. To see this directly, fix a three-cycle $t$. Then $A_4=V\rtimes\langle t\rangle$ and conjugation by $t$ cyclically permutes the three nonidentity elements of $V$. Therefore the map $v\mapsto v-t^iv$ on the additive group $V$ is bijective for $i=1,2$. Conjugation by $V$ sends $t^i$ through its whole coset, and each coset is a class. Two outside class representatives can be chosen as $t,t^2$ in the same proper cyclic subgroup; two kernel representatives lie in $V$. Conversely, any nonidentity $x\in V$ and any $y\notin V$ generate $A_4$: the action of $y$ on $V$ cyclically permutes the three nonidentity elements, so $\langle x,y\rangle$ contains $V$ and surjects onto $A_4/V$. It follows that

\[
\Lambda^+(S_3)=K_{1,1},\qquad \Lambda^+(A_4)=K_{1,2}.
\tag{4}
\]

There are no isolated nonidentity classes in either factor. Their abelianizations have orders $2$ and $3$ respectively: the commutator subgroup of $S_3$ is $A_3$ (a commutator of transpositions is a nontrivial three-cycle), and the commutator subgroup of $A_4$ is $V$. For the latter, the quotient by $V$ is abelian, while commutation with $t$ produces a nonidentity element of $V$ and its conjugates generate $V$.

The hypotheses of Lemma 2 are thus satisfied, and Lemma 3 gives

\[
\Lambda^+(S_3\times A_4)\cong K_{1,2}\sqcup K_{1,2}.
\tag{5}
\]

There are $3\cdot4-1=11$ nonidentity conjugacy classes in the product, six nonisolated vertices and five isolated ones. The product is of order $72$, noncyclic, and metabelian (a direct product of metabelian groups). Its graph has edges, hence $d_I=2$. This proves Theorem 1(1).

For an example with coprime factor orders, take

\[
G=F(5,2;-1)\times F(7,3;2).
\tag{6}
\]

The first factor is dihedral of order $10$; the second has order $21$ (the residue $2$ has order $3$ modulo $7$). The graph factors are $K_{2,1}$ and $K_{2,2}$. Since their orders are coprime, Lemmas 2--3 yield

\[
\Lambda^+(G)\cong K_{4,2}\sqcup K_{4,2}.
\tag{7}
\]

There are $4\cdot5-1=19$ nonidentity classes, twelve nonisolated vertices and seven isolated ones. The order $210=2\cdot3\cdot5\cdot7$ is square-free. Both factors have the normal prime-cyclic series described above; lifting the factors' series to the product gives such a series in $G$. Thus $G$ is supersoluble, metabelian and noncyclic, and by (7) it is invariably two-generated. This proves Theorem 1(2).

Here and below $\sqcup$ denotes disjoint union.

## 5. An arbitrary number of connected components

We now prove Theorem 1(3) without any result on primes in arithmetic progressions. For an arbitrary finite set $P$ of primes already used, choose an odd prime $q$ larger than all primes in $P$. Choose any prime divisor $p$ of $2^q-1>1$. Since $p$ is odd, $2$ is invertible modulo $p$. Its order divides the prime $q$ and cannot be $1$, because $p\nmid2-1$. It is thus exactly $q$. Consequently $q\mid p-1$ and $p>q$; both primes are new.

Iterating this construction gives $r$ pairs of distinct primes $(p_i,q_i)$, all $2r$ primes distinct, with $2$ of order $q_i$ modulo $p_i$. Set

\[
G_r=\prod_{i=1}^r F(p_i,q_i;2).
\tag{8}
\]

Each factor is supersoluble and metabelian; so is the product, as one sees by successively lifting normal series for the factors. Its order $\prod_i p_iq_i$ is square-free, and it is noncyclic. By Lemmas 2 and 4 its nonisolated graph is exactly

\[
\Lambda^+(G_r)\cong
\bigotimes_{i=1}^r K_{(p_i-1)/q_i,q_i-1}.
\tag{9}
\]

All parts are nonempty. Choose one vertex from either part in every coordinate, and a vertex in each opposite part to obtain an edge. This gives $d_I(G_r)=2$. Lemma 3 proves the exact component count $2^{r-1}$, and describes the sizes of their two parts. In particular the number of components is unbounded within the class of invariably two-generated supersoluble groups. $\square$

## 6. Scope and verification

The conclusion answers the literal Question 3.1 of [1] in the negative, not a modified question restricted to directly indecomposable or monolithic groups. The counterexample (5) has only two prime divisors; (8) proves a separate unbounded-component strengthening in the square-free-order supersoluble class. Neither claim is about the ordinary generating graph.

The standard graph product connectivity theorem and the elementary subdirect-product quotient lemma are not new. Garzoni's nonsoluble bipartite direct-power construction and the known positive nilpotent and ordinary soluble generating-graph results are prior work. The group-theoretic modular lifting criteria of Detomi and Lucchini [5] are related prior work on invariable generation but are not needed here. The point of the present argument is the explicit soluble direct-product obstruction for the question in [1], including the exact small examples and the unbounded soluble family. We make no claim of absolute priority; targeted checks of the original and later literature did not identify the same resolution.

The accompanying standard-library Python program independently enumerates conjugacy classes and checks generation for every representative pair of distinct nonidentity classes in both explicit product groups and their factors. It also checks a third Frobenius factor and the corresponding three-factor graph product as a finite illustration of the component formula. The arbitrary-$r$ statement follows from Lemmas 2--4 and the prime-selection argument, not from finite computation. The checked output is supplied separately.

## References

[1] D. Garzoni, Connected components in the invariably generating graph of a finite group, *Bull. Aust. Math. Soc.* **104** (2021), 453--463. [DOI 10.1017/S0004972721000149](https://doi.org/10.1017/S0004972721000149). Question 3.1 and Section 3; Lemma 2.6 and Theorem 2.11.

[2] E. Crestani and A. Lucchini, The generating graph of finite soluble groups, *Israel J. Math.* **198** (2013), 63--74. The ordinary generating-graph result cited by [1, p. 460].

[3] P. M. Weichsel, The Kronecker product of graphs, *Proc. Amer. Math. Soc.* **13** (1962), 47--52. [DOI 10.1090/S0002-9939-1962-0133816-6](https://doi.org/10.1090/S0002-9939-1962-0133816-6). Theorem 1 and its Corollary, pp. 49--50.

[4] D. Garzoni, The invariably generating graph of the alternating and symmetric groups, *J. Group Theory* **23** (2020), 1081--1102. [DOI 10.1515/jgth-2019-0187](https://doi.org/10.1515/jgth-2019-0187). Prior alternating and symmetric group results.

[5] E. Detomi and A. Lucchini, Invariable generation with elements of coprime prime-power order, [arXiv:1409.0997v1](https://arxiv.org/abs/1409.0997v1), 2014, Propositions 8 and 10. Prior affine-lifting and crown criteria.
