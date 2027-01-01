---
title: "A removable pair in every poset of dimension at most four"
author: "AI-assisted mathematical research note"
date: "2027-01-01"
---

# Abstract

The removable-pair conjecture of Trotter asks whether any finite poset on at least three points has two points whose deletion reduces its Dushnik–Miller dimension by at most one. We prove this for every poset of dimension four, extending the previously established range of dimensions at most three. The argument uses the classical classification of 3-irreducible posets of Kelly and independently Trotter–Moore. A hypothetical four-dimensional counterexample must have every one-point deletion 3-irreducible. Its minimal points must lie below all its maximal points. Among the relevant large 3-irreducible posets, only two types (up to duality) can have this extremal comparability property. They are eliminated, respectively, by a width argument and by the different numbers of minimal predecessors of interior points. The proof is uniform in the number of points and uses no computer-assisted base case.

# 1. Problem, result, and prior work

Throughout this note a poset is finite, and its dimension $\dim P$ is its ordinary order dimension: the minimum number of linear extensions whose intersection is $P$. Deletion means taking the induced subposet, not deleting relations selectively. Write $x\parallel_P y$ for incomparable points, and $\operatorname{Min}(P)$ and $\operatorname{Max}(P)$ for the minimal and maximal points. Write $P^d$ for the order dual. Both dimension and the existence of a removable pair are invariant under duality.

For $|P|\geq3$, a pair of distinct points $\{x,y\}$ is removable if

$$
\dim(P-\{x,y\})\geq \dim P-1.
$$

Trotter's paper [1], Section 3, p. 315, first records the question in print in 1975; its manuscript was received in 1973. The earlier history and attribution are discussed in [2] and [8]. The modern statement is Conjecture 5.15 of [2], also Conjecture 3.5 of [3]. The general conjecture asks for such a pair without a dimension bound.

**Theorem 1.** Every finite poset $P$ with $|P|\geq3$ and $\dim P\leq4$ has a removable pair.

The earlier result for $\dim P\leq3$ is explicitly stated in Biró–Trotter [4, Theorem 2.6(1)], together with the result for interval orders of arbitrary dimension [4, Theorem 2.6(2)]. The new range addressed here is precisely $\dim P=4$, without any size, height, width, or representation restriction. In particular, dimension five and above are not settled by this note.

The fact that an incomparable minimal–maximal pair is removable goes back to Hiraguchi; it is stated as [3, Theorem 3.6]. The proof below uses that classical fact. The independent complete classifications of 3-irreducible posets by Kelly [6] and Trotter–Moore [7] are also essential prior results. We use Kelly's labels and do not claim a new classification.

There are different stronger assertions about which pairs must be removable. As reviewed in [2, Section 5.2.3] and [3, Section 3.2], Trotter–Monroe gave examples in which every pair chosen from the union of the minimal and maximal points reduces dimension by two. Reuter, and subsequently Kierstead–Trotter, disproved the assertion that every critical pair is removable. These do not disprove the original existential conjecture. Biró–Hamburger–Pór [8] proved the corresponding conjecture for fractional dimension, a different parameter. Theorem 1 concerns ordinary dimension, and asserts only the existence of some pair.

# 2. Classical facts and the deletion reduction

We use the following classical facts, with their usual finite-poset conventions.

* Dimension is monotone under induced subposets, and deleting one point reduces dimension by at most one [1, Section 1, introductory theorem (1); 6, Lemma 5].
* Dimension is at most width, the size of a largest antichain [1, Section 1, introductory theorem (3)]. One may use a minimum chain partition from Dilworth's theorem and, for each chain, a linear extension that places its elements above all points incomparable to them.
* Hiraguchi's inequality states that if $|P|\geq4$, then $\dim P\leq |P|/2$ [1, Section 1, introductory theorem (4); 4, Theorem 2.4]. On at most three points dimension is at most two.
* Bogart–Trotter [5, Theorem 3.1] characterize the equality case on $2d$ points: for $d\geq4$ a poset of dimension $d$ on $2d$ points is isomorphic to the standard example $S_d$. The two extra possibilities at $d=3$ are immaterial here.
* An incomparable minimal–maximal pair is removable [3, Theorem 3.6].

For completeness, the last assertion can be seen directly. Let $a\in\operatorname{Min}(P)$ and $b\in\operatorname{Max}(P)$ satisfy $a\parallel_P b$. Extend each order of a realizer of $P-\{a,b\}$ by placing $a$ first and $b$ last. Write $D(b)=\{z:z<_P b\}$ and $U(a)=\{z:a<_P z\}$, which are disjoint since $a\parallel_P b$. There is one more linear extension formed by taking the five consecutive blocks

$$
D(b),\quad b,\quad P-(D(b)\cup U(a)\cup\{a,b\}),
\quad a,\quad U(a),
$$

using a linear extension within each nonsingleton block. Indeed $D(b)$ is a down-set, $U(a)$ an up-set, $a$ is minimal and $b$ maximal, and $a,b$ are incomparable. The additional extension puts each point incomparable to $a$ before $a$ and each point incomparable to $b$ after $b$. Together the extensions realize $P$.

Suppose, toward a contradiction, that $P$ has dimension four but no removable pair. Let $N=|P|$. Hiraguchi's bound forces $N\geq8$. If $N=8$, [5, Theorem 3.1] gives $P\cong S_4$. With the standard labels $a_i,b_i$ ($1\leq i\leq4$), where $a_i<b_j$ precisely when $i\neq j$, deleting $a_1,b_1$ leaves $S_3$ of dimension three. This is a removable pair. Hence it suffices to consider

$$
N\geq9.
$$

The failure of every pair to be removable gives $\dim(P-\{x,y\})\leq2$ for all distinct $x,y$. Twice applying the one-point dimension bound gives the reverse inequality. Similarly, applying it once to $P$ and once to $P-\{x,y\}$ gives the exact one-point dimensions. Thus

$$
\begin{aligned}
\dim(P-x)&=3 &&(x\in P),\\
\dim(P-\{x,y\})&=2 &&(x,y\in P,\ x\neq y).
\end{aligned}
$$

Consequently every one-point deletion is a **3-irreducible poset** in the classical sense: its dimension is three and deleting any further point lowers that dimension.

Let $A=\operatorname{Min}(P)$ and $B=\operatorname{Max}(P)$. Since no incomparable minimal–maximal pair can exist in a counterexample, every distinct $a\in A,b\in B$ must satisfy $a<_P b$. In fact $A\cap B=\varnothing$: a point in the intersection would be incomparable with every other point, including some distinct maximal point (which exists in a nonempty finite poset after following an ascending chain from another point). We have

$$
a<_P b\qquad(a\in A,\ b\in B). \qquad\text{(1)}
$$

Let $W=P-(A\cup B)$ be the set of interior points. If $W$ were empty, (1) would describe two antichains with every point of the first below every point of the second. Ordering each antichain in opposite ways in two linear extensions proves $\dim P\leq2$, a contradiction. Thus $W\neq\varnothing$.

**Observation 2.** For any $x\in W$, the poset $P-x$ has the same sets $A,B$ of minimal and maximal points, and its interior set is exactly $W-\{x\}$.

To verify this, any element not originally minimal has an originally minimal point strictly below it, by finiteness. That point is not $x$. Such an element cannot become minimal after deleting $x$. The dual argument applies to maximal points. All original extremal points are retained and remain extremal. In particular the extremal comparability property (1) is inherited by each deletion of an interior point.

# 3. The portion of the 3-irreducible classification needed here

We spell out the required consequence of the existing classification rather than claiming a new forbidden-subposet list.

**Lemma 3.** Let $Q$ be 3-irreducible with $|Q|\geq8$, and suppose every minimal point of $Q$ is strictly below every maximal point. Then, up to duality, $Q$ is one of Kelly's $G_s$ or $I_s$. The following additional properties hold.

* For $G_s$, there are two chains of $m=s+3$ points each and a single extra point $c$. There are two minimal and two maximal points. Thus $|G_s|=2m+1$ and its width is at most three.
* For $I_s$, the minimal points are $a_1,\ldots,a_{s+2},c$, the maximal points are $d_1,d_2$, and the interior points are $b_1,\ldots,b_{s+3}$. There are $2s+8$ points. The point $b_1$ has exactly one minimal predecessor, while $b_2$ has exactly two.

Here $s$ is a nonnegative integer, and in the $G_s$ case the bound on $|Q|$ entails $s\geq1$.

**Verification from the classification.** Kelly's paper [6, p. 367 and Section 2, p. 373] gives the complete list, illustrated in its Figure 1, pp. 368–372. In Kelly's notation, up to duality, it consists of the seven families $A_s,E_s,F_s,G_s,H_s,I_s,J_s$, together with $B,C,D,CX_1,CX_2,CX_3,EX_1,EX_2,FX_1,FX_2$. The ten fixed types have six or seven points: $D$ has six and each of the other nine has seven. They cannot occur here.

For five of the remaining families, the following table gives a minimal point and a maximal point that are incomparable. The labels are those in Figure 1, and the witnesses persist for all nonnegative parameters, including the smallest members whenever they have enough points.

| Family | Minimal point | Maximal point | Page of [6] |
|:--|:--|:--|:--|
| $A_s$ | $a_1$ | $b_2$ | 368 |
| $E_s$ | $c$ | $b_1$ | 368 |
| $F_s$ | $a_{s+2}$ | $b_1$ | 369 |
| $H_s$ | $d$ | $a_{s+2}$ | 370 |
| $J_s$ | $c$ | $a_{s+3}$ | 372 |

For clarity, these observations follow from the comparabilities in the figure as follows. In the crown $A_s$, the only maximal points above $a_1$ are $b_1,b_{s+3}$. In $E_s$ the point $c$ lies immediately below $d$ without relation to the endpoint $b_1$. In $F_s$, the last $a$-point is minimal and lies below the last $b$-point and the top $e$, not the first, maximal $b_1$. In $H_s$, $d$ lies below the last point of the $b$-chain, not the last point of the $a$-chain. In $J_s$, $c$ lies below the last point of the $b$-chain and the separate point $d$, not the last point of the $a$-chain. Duality interchanges the witnesses and preserves incomparability, so it excludes their duals as well.

The two remaining families have precisely the properties stated in the lemma. For $G_s$ (p. 369), the two chains are $a_1<\cdots<a_m$ and $b_1<\cdots<b_m$; the extra point $c$ is interior, lying between $a_1$ and $b_m$. The minima are $a_1,b_1$ and the maxima are $a_m,b_m$. The two chains and the singleton $\{c\}$ cover the poset.

For $I_s$ (p. 371), the alternating fence has $a_i<b_i,b_{i+1}$ for $1\leq i\leq s+2$. All the $b$-points are below one or both of $d_1,d_2$: $b_1<d_1$, $b_{s+3}<d_2$, and the intermediate $b_i$ are below both. The additional minimum $c$ is below $d_1,d_2$ and is incomparable with the fence. In particular $b_1$ is above just $a_1$ among the minimal points, and $b_2$ is above exactly $a_1,a_2$. This also describes the $s=0$ member, which has eight points. No other cases in the classification remain. This proves Lemma 3 using the cited catalogue.

# 4. Proof of Theorem 1

Continue with the assumed dimension-four counterexample of Section 2. For any $x\in W$, the card $Q=P-x$ is 3-irreducible of size at least eight, and it satisfies (1) by Observation 2. Lemma 3 applies.

We use the term card only to refer to a one-point induced deletion. By Observation 2, the ordered pair $(|A|,|B|)$ is the same for every card obtained by deleting an interior point. The families in Lemma 3 have the following extremal counts and cardinalities:

$$
\begin{array}{c|c|c|c}
\text{type}&\text{number of points}&
  \text{number of minima}&\text{number of maxima}\\ \hline
G_s \text{ or }G_s^d&2s+7&2&2\\
I_s&2s+8&s+3&2\\
I_s^d&2s+8&2&s+3
\end{array}
$$

In particular, if one interior card has type $G_s$ up to duality, every interior card must have type $G_s$ up to duality for the same parameter $s$. If one has type $I_s$ or $I_s^d$, then every interior card is isomorphic to that same member with the same orientation: the counts of minima and maxima distinguish the two orientations, since $s+3\geq3$, and the cardinality determines $s$.

There are two cases.

## 4.1. The $G_s$ case

Let $m=s+3$. Since each interior card has $2m+1\geq8$ points, $m\geq4$ (the cardinality is odd). It follows that $P$ has $2m+2$ points. Exactly four are extremal, so $|W|=2m-2\geq6$.

The width of $P$ is at least four since its dimension is four. Choose a four-point antichain $C$ in $P$. As $|W|\geq6>|C|$, some $y\in W$ is not in $C$. Deleting $y$ leaves the antichain intact, so $P-y$ has width at least four. On the other hand, it is $G_s$ or its dual, both of width at most three by Lemma 3. This is a contradiction.

## 4.2. The $I_s$ case

By duality, we may assume all interior cards are isomorphic to $I_s$, rather than $I_s^d$. Define an indicator for each $w\in W$ by

$$
r(w)=
\begin{cases}
1,&|\{a\in A:a<_P w\}|\geq2,\\
0,&|\{a\in A:a<_P w\}|<2.
\end{cases}
$$

Let $R=\sum_{w\in W}r(w)$. Because the minimum set is unchanged under deletion of an interior point, its relation to every surviving point is also unchanged. Therefore the number of interior points having at least two minimal predecessors in the card $P-x$ is exactly

$$
R-r(x)\qquad(x\in W).
$$

But all these cards are isomorphic to the same $I_s$, so this number is independent of $x$. Subtracting for any two interior points shows that $r$ is constant on $W$. It must then be constant on the interior points of every card as well. This is impossible in $I_s$, where $b_1$ and $b_2$ have respectively one and two minimal predecessors. This is another contradiction.

Both cases contradict the existence of $P$. Hence every finite poset of dimension four has a removable pair. Combining with the classical dimensions-at-most-three result [4, Theorem 2.6] proves Theorem 1. $\square$

# 5. Verification and limits

The argument is a mathematical proof using the published classification; it does not depend on an enumeration of all four-dimensional posets or on a computer verification of that classification. The companion Python program reconstructs finite examples of the relevant indexed families from their displayed relations, checks the extremal witnesses and the two retained families' stated invariants, and exercises the interior-card profile calculation on admissible one-point extensions of small members. It also checks the standard-example deletion in the eight-point equality case. These finite regressions guard against indexing and induced-deletion errors but are not a substitute for the uniform proof.

The bounded prior-art check performed for this note inspected the original and later statements [1–4], the two classifications [6–7], and the fractional result [8], as well as recent scholarly searches for ordinary dimension four. A single GitHub code search for the exact phrase “removable pair conjecture” returned five results. The files at the returned fixed revisions were read; they concerned the fractional and local-dimension literature or an open-problem catalogue proposing finite computations on at most eight points. No result in that search established the uniform ordinary-dimension-four theorem. This report is not an assertion of absolute priority.

This note is an AI-assisted research result checked internally, not a peer-reviewed publication or a formal proof-assistant certification. Its claim is limited to Theorem 1, including the new full dimension-four case. The unrestricted conjecture remains outside the established scope; the argument uses the classification at dimension three and provides no corresponding classification at dimension four or higher.

# References

[1] W. T. Trotter, Jr., *Inequalities in dimension theory for posets*, Proceedings of the American Mathematical Society **47** (1975), 311–316. DOI: [10.1090/S0002-9939-1975-0369192-2](https://doi.org/10.1090/S0002-9939-1975-0369192-2). [Author-hosted published article](https://trotter.math.gatech.edu/papers/5.pdf), introductory theorem and Section 3, p. 315.

[2] W. T. Trotter, *Dimension for Posets and Chromatic Number for Graphs*, in *50 Years of Combinatorics, Graph Theory, and Computing* (2019), pp. 73–96. [Author-hosted chapter](https://trotter.math.gatech.edu/papers/149-Dimension_and_chromatic_number.pdf), Section 5.2.3, Conjecture 5.15, p. 82.

[3] W. T. Trotter and R. Wang, *Dimension and Matchings in Comparability and Incomparability Graphs*, Order **33** (2016), 101–119. DOI: [10.1007/s11083-015-9355-y](https://doi.org/10.1007/s11083-015-9355-y). [Author-hosted published article](https://trotter.math.gatech.edu/papers/138-Matchings.pdf), Section 3.2, Conjecture 3.5, Theorems 3.6–3.7, pp. 108–109.

[4] C. Biró and W. T. Trotter, *Segment Orders*, Discrete & Computational Geometry **43** (2010), 680–704. DOI: [10.1007/s00454-009-9202-2](https://doi.org/10.1007/s00454-009-9202-2). [Author-hosted published article](https://trotter.math.gatech.edu/papers/120.pdf), Section 2.1, Theorems 2.4 and 2.6, p. 684.

[5] K. P. Bogart and W. T. Trotter, Jr., *Maximal dimensional partially ordered sets II. Characterization of 2n-element posets with dimension n*, Discrete Mathematics **5** (1973), 33–43. DOI: [10.1016/0012-365X(73)90025-3](https://doi.org/10.1016/0012-365X(73)90025-3). [Author-hosted published article](https://trotter.math.gatech.edu/papers/3.pdf), Theorem 3.1, p. 38.

[6] D. Kelly, *The 3-irreducible partially ordered sets*, Canadian Journal of Mathematics **29** (1977), 367–383. DOI: [10.4153/CJM-1977-040-3](https://doi.org/10.4153/CJM-1977-040-3). [Publisher full text and Figure 1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/78D50B049DFA11AF30505EAE764B6365/S0008414X0002469Xa.pdf/div-class-title-the-3-irreducible-partially-ordered-sets-div.pdf), pp. 367–373.

[7] W. T. Trotter, Jr., and J. I. Moore, Jr., *Characterization problems for graphs, partially ordered sets, lattices, and families of sets*, Discrete Mathematics **16** (1976), 361–381. DOI: [10.1016/S0012-365X(76)80011-8](https://doi.org/10.1016/S0012-365X(76)80011-8). Independent classification of the 3-irreducible posets.

[8] C. Biró, P. Hamburger, and A. Pór, *The Proof of the Removable Pair Conjecture for Fractional Dimension*, Electronic Journal of Combinatorics **21** (2014), no. 1, P1.63. DOI: [10.37236/4008](https://doi.org/10.37236/4008); [arXiv:1312.7332v2](https://arxiv.org/abs/1312.7332v2). Section 1.1 for attribution and the distinction from the ordinary conjecture.
