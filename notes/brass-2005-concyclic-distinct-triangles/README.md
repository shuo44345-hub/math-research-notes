---
title: "The minimum number of distinct triangles on a circle"
date: "2 January 2027"
---

## Abstract

Let $P$ be any set of $n\geq 3$ distinct points on a circle, and let $T(P)$ count the unordered triples of distinct points up to Euclidean congruence. We prove
$$
T(P)\ \geq\ \left\lfloor\frac{n^2+6}{12}\right\rfloor.
$$
The right side, the integer nearest to $n^2/12$, is the known exact count for the regular $n$-gon. Moreover, for $n\geq 9$, equality holds precisely for a regular $n$-gon. The proof splits according to the size of the difference set of the angular coordinates. In the smaller regime an elementary classical $3/2$-doubling argument gives a dense subset of a finite cyclic group; every triangle type of that group's regular polygon survives. In the other regime a count of rooted angular difference pairs suffices. This establishes the concyclic subcase of Brass's problem and Epstein--Lott--Miller--Palsson Conjecture 2.2, not the conjecture for general planar sets.

## 1. Problem and scope

Brass's Problem 7 in Section 6.1, p. 263 of [1] asks whether a regular $n$-gon minimizes distinct congruence classes of triangles among $n$ planar points. Epstein, Lott, Miller and Palsson [2, Conjecture 2.2 and Theorem 2.3] restate the extremal problem and prove that a regular $n$-gon realizes
$$
R(n)=\left\lfloor\frac{n^2+6}{12}\right\rfloor .
$$
The exact regular-polygon count and thus the upper construction are prior results. Their 2017 draft appeared in its final published form in 2018.

The all-plane problem requires care about collinear triples. In [2, Definitions 3.1--3.3] triangles are noncollinear. Palsson and Yu [3, Introduction] explicitly count all triples of distinct points, including collinear ones. Our claim concerns a set contained in a single circle of positive radius, so every three distinct points are noncollinear and these conventions coincide. We count shapes up to rigid motion, including reflection, not merely up to similarity.

Rudnev [4, Theorem 3(i)] gives the prior quadratic-order lower bound for general planar sets with no line containing more than half the points; identifying the optimal constant is part of the broader problem. The small triangle-count classifications of [2, Theorem 1.1] and [3, Theorem 1.1] are also prior: rectangles for one triangle type at order four, the regular pentagon and the square together with its center for two types at order five, and the regular hexagon for three types at order six (under the corresponding conventions). A public repository [5], checked at a fixed revision, additionally reports a Lean-verified solution of the four-type problem of [3] (Conjecture 4.1 in the arXiv version, Conjecture 10 in the published version): maximum seven points, with the regular heptagon as the unique extremal configuration up to similarity. We have read that claim but do not independently attest to its formal verification here. It covers the corresponding small orders seven and eight for the lower bound. We therefore do not present the small-order classifications, the count of a regular polygon, or merely the quadratic order of growth as new results. Mansfield and Passant's structural theorem [6, Theorem 1.4] on sets determining few triangle types gives a rich-circle or parallel-line alternative, not the sharp count in the full-circle setting.

**Theorem.** Let $n\geq 3$ and let $P$ be a set of $n$ distinct points on a circle. Then $T(P)\geq R(n)$. The minimum over such sets is $R(n)$. If $n\geq9$, an extremizer consists of the vertices of a regular $n$-gon.

The proof is for arbitrary real angular coordinates; no commensurability of their differences is assumed.

## 2. Rotations, reflections, and the known regular count

Fix the center and radius of the circle, and use turns to identify its points with the additive group
$$
G=\mathbb R/\mathbb Z .
$$
A rotation or a reflection about the center acts on $G$ as $x\mapsto t+x$ or $x\mapsto t-x$, respectively, for some $t\in G$. Conversely, an isometry taking one triangle of the circle to another must take its uniquely determined circumcircle onto the same circle. It therefore fixes the center and has one of these two forms on $G$. Let $A\subset G$ be the finite set of angular coordinates of $P$, with $|A|=n$. We write $T(A)=T(P)$.

For later use we recall the known count [2, Theorem 2.3]. A regular $q$-gon, $q\geq3$, corresponds to the subgroup
$$
H_q=\{0,1/q,\ldots,(q-1)/q\}\ \subset G.
$$
The three positive clockwise gaps of a triangle of its vertices, measured in units of $1/q$, have sum $q$. Rotation cyclically permutes the three gaps when a different initial vertex is chosen; reflection reverses their order. Together these operations generate all permutations of the three gaps. Conversely, matching the ordered gap lists after a cyclic permutation or reversal determines a rotation or reflection between the two triples. Thus the triangle types correspond exactly to unordered positive integer triples of sum $q$.

One way to verify the count is the orbit count for the six permutations of three entries. The identity fixes all $\binom{q-1}{2}$ ordered positive compositions of $q$ into three parts; each of the three transpositions fixes $\lfloor(q-1)/2\rfloor$; each of the two three-cycles fixes one if $3\mid q$ and none otherwise. Consequently
$$
T(H_q)=\frac{\binom{q-1}{2}
+3\lfloor(q-1)/2\rfloor+2\mathbf 1_{3\mid q}}{6}
=\left\lfloor\frac{q^2+6}{12}\right\rfloor=R(q).
$$
The floor identity follows by substituting the six residues of $q$ modulo $6$. The square residues modulo $12$ are $0,1,4,9$, so rounding $q^2/12$ never encounters a half-integer tie. In particular, $R$ is nondecreasing and $R(q+1)>R(q)$ for $q\geq9$, since the squared arguments divided by $12$ increase by $(2q+1)/12>1$.

## 3. Rooted angular differences

Define the finite difference set and its cardinality by
$$
D=A-A=\{b-a:a,b\in A\},\qquad m=|D|.
$$
Certainly $m\geq n$, since $A-a\subseteq D$ for any $a\in A$.

**Lemma 1.** Every finite $A\subset G$, $|A|=n\geq3$, satisfies
$$
12T(A)\ \geq\ (m-1)(n-2).
$$

*Proof.* Consider the set of ordered pairs of relative angular coordinates
$$
\mathcal S(A)=\{(b-a,c-a):a,b,c\in A
\text{ pairwise distinct}\}.
$$
For every nonzero $d\in D$, choose a single representation $d=b-a$. The remaining $n-2$ choices of $c$ yield $n-2$ distinct second coordinates of pairs in $\mathcal S(A)$ with first coordinate $d$. The pairs counted for distinct $d$ are disjoint. Hence
$$
|\mathcal S(A)|\ \geq\ (m-1)(n-2).
$$

Fix now one unordered congruence type represented by $a_1,a_2,a_3\in A$. Every ordered representative $a,b,c$ of this type has
$$
(a,b,c)=(t+\varepsilon a_{\pi(1)},
t+\varepsilon a_{\pi(2)},t+\varepsilon a_{\pi(3)})
$$
for some $t\in G$, sign $\varepsilon\in\{1,-1\}$ and permutation $\pi$ of $\{1,2,3\}$, by the circumcircle observation. Its pair of relative coordinates depends only on $\varepsilon$ and $\pi$. There are at most twelve possible pairs for this type, even if some coincide. Summing the upper bound over all types gives $|\mathcal S(A)|\leq12T(A)$, proving the lemma. $\square$

This counts *different pairs of angular differences*, not placements of a congruent triangle. An arbitrary number of placements of one shape cannot increase its contribution beyond these twelve pairs.

## 4. Small difference sets and dense subsets of regular polygons

We include a short proof of the classical small-doubling observation; it is the abelian form of the $3/2$ theorem attributed to Freiman in Tao [7, Theorem 5.0.5 and Propositions 5.0.6--5.0.7]. The stronger general addition theorem of Kneser (e.g. DeVos [8, Theorem 1]) also implies the subgroup conclusion. No general sumset theorem is needed for the following elementary argument.

**Lemma 2.** If $m<3n/2$, then $D$ is a subgroup of $G$, $A$ is contained in a translate of $H_m$, and
$$
T(A)=R(m).
$$

*Proof.* For $d=b-a\in D$ the two translates $A-a$ and $A-b$ are $n$-element subsets of $D$. Their intersection has size at least $2n-m$. Translating the intersection by $b$ yields
$$
|A\cap(A+d)|\ \geq\ 2n-m\ >\ n/2 .
$$
For any $d,e\in D$, also $-e\in D$. The two subsets $A\cap(A+d)$ and $A\cap(A-e)$ of $A$ both have size larger than $n/2$. They intersect in some $z$. Thus $z-d,z+e\in A$, giving $d+e\in D$. As $D$ contains zero and is closed under negation, this proves it is a subgroup.

A finite subgroup of $\mathbb R/\mathbb Z$ of cardinality $m$ must be $H_m$: every element is annihilated by $m$ by the order theorem for finite groups, and there are exactly $m$ solutions to $mx=0$ in $G$. For $a_0\in A$ we have $A-a_0\subseteq D=H_m$. A rotation does not change the triangle count, so after translating we can suppose $A\subseteq H_m$. Put $B=H_m\setminus A$, of cardinality $m-n$. The inequality $2m<3n$ means $3|B|<m$.

Let $U$ be any three-element subset of $H_m$. A shift $t\in H_m$ for which $(U+t)\cap B$ is nonempty belongs to
$$
\bigcup_{u\in U}(B-u).
$$
This union has at most $3|B|<m$ elements. Some shift therefore places all three points in $A$. This yields a triangle of the same shape, since the shift is a rotation. Every type of the regular $m$-gon is represented in $A$, and no other type is possible for a subset of that polygon. The prior count from Section 2 gives $T(A)=R(m)$. $\square$

## 5. Proof of the theorem

If $m<3n/2$, Lemma 2 yields $T(A)=R(m)\geq R(n)$, since $m\geq n$. If additionally $n\geq9$ and equality holds, strict monotonicity of $R$ for integers from $n$ onwards implies $m=n$. The inclusion $A-a_0\subseteq H_m$ of equal-cardinality sets is therefore equality, so $P$ is regular.

Suppose instead that $m\geq3n/2$. For $n\geq9$, Lemma 1 gives
$$
\begin{aligned}
12T(A)&\geq(m-1)(n-2)\\
&\geq (3n/2-1)(n-2)\\
&=n^2+\tfrac12(n-9)(n+1)+\tfrac{13}{2}\\
&> n^2+6.
\end{aligned}
$$
Because $12R(n)\leq n^2+6$, this case has $T(A)>R(n)$. The rounding inequality is used only as an upper bound on the rounded value, not as an asymptotic substitute.

For the small orders, $n=3,4$ trivially gives at least one triangle type, which is $R(n)$. For $n=5,6,7,8$ in this larger difference-set case, integrality of $m$ and Lemma 1 give the following exact bounds:

| $n$ | Minimum $m$ in this case | Lower bound on $12T(A)$ | $\lceil (m_{\min}-1)(n-2)/12\rceil$ | $R(n)$ |
|:---|:---|:---|:---|:---|
| 5 | 8 | 21 | 2 | 2 |
| 6 | 9 | 32 | 3 | 3 |
| 7 | 11 | 50 | 5 | 4 |
| 8 | 12 | 66 | 6 | 5 |

Thus the lower bound holds also in all small orders. The regular polygon attains $R(n)$ by Section 2. For $n\geq9$ only the first case permits equality, and in that case equality forced the full translated subgroup. This completes the proof. $\square$

## 6. Verification and limitations

The accompanying offline standard-library Python program, `verify.py`, is an exact finite regression, not a premise of the proof. It checks the formula for the regular count via an independent integer gap-partition enumeration. It then exhaustively checks subsets of size at least three in each finite cyclic group of orders 3 through 13, using both sorted circular gaps and sorted shorter-arc chord indices to identify triangle types. For a fixed circle radius and denominator $q$, chord length is strictly increasing with the shorter-arc index in the range $1,\ldots,\lfloor q/2\rfloor$, so this comparison is exact and does not need floating-point trigonometry. It checks the correspondence of the two keys, the rooted-pair counting inequalities, the elementary subgroup and dense-survival conclusions in the small-difference regime, the theorem's lower bound, and the claimed equality characterization for orders at least nine. Finally it checks the integral rounding arithmetic and the large-case strict bound on a finite interval.

The program runs with no external packages, input files, or network requests. Its deterministic output is recorded in `verification.txt`. These computations are checks on examples and the proof algebra, not an exhaustive test of arbitrary real angular coordinates. The two-regime mathematical proof above handles those coordinates without discretization.

The specific contribution is the sharp universal lower bound within the concyclic class and the equality characterization for $n\geq9$. The finite small-order examples and the classical additive lemma are credited above. A bounded search of relevant public repositories (including [5] and the separation of the four-type conjecture from the present problem), followed by targeted academic searches for the general circle theorem, difference-set approach, and its equality case, did not identify an already established identical result. This is not a claim of exhaustive priority. This note resolves neither the sharp lower bound nor the equality problem for arbitrary planar sets; in particular, it makes no such claims about nonconcyclic or collinear configurations. The result and verifier are presented for mathematical checking, without a claim of external peer review or proof-assistant formalization.

## References

[1] P. Brass, W. Moser and J. Pach, *Research Problems in Discrete Geometry*, Springer, 2005, Section 6.1, Problem 7, p. 263, [DOI 10.1007/0-387-29929-7](https://doi.org/10.1007/0-387-29929-7). The problem's page number and statement were checked in the indexed text; the bibliographic record is from the publisher.

[2] A. Epstein, A. Lott, S. J. Miller and E. A. Palsson, Optimal Point Sets Determining Few Distinct Triangles, *Integers* **18** (2018), #A16. Conjecture 2.2 and Theorem 2.3 (p. 4); Definitions 3.1--3.3 (p. 5); regular-polygon count proof in Section 6. [Published article](https://math.colgate.edu/~integers/s16/s16.pdf), [DOI 10.5281/zenodo.10675552](https://doi.org/10.5281/zenodo.10675552).

[3] E. A. Palsson and E. Yu, On Optimal Point Sets Determining Distinct Triangles, *Electron. J. Combin.* **31**(2) (2024), #P2.24. Theorem 1.1 in the [author version](https://arxiv.org/abs/2308.13107v2) and its Introduction; the corresponding published result and conjecture are in the [journal article](https://doi.org/10.37236/12360).

[4] M. Rudnev, On the number of classes of triangles determined by $N$ points in $\mathbb R^2$, arXiv:1205.4865 (2012), [author paper](https://arxiv.org/abs/1205.4865). Theorem 3(i) assumes that no line contains more than half the points. See also [3, Introduction] and [6, Introduction].

[5] Public self-reported computer-checked result on the four-triangle-type problem: [aliromman/math, fixed revision README](https://github.com/aliromman/math/blob/8788c03370e826d85caef6c0b6cb485924351faf/conjectures/PalssonYuTriangles/README.md); [archived counterpart](https://github.com/PalomarArchive/aliromman--math--0e477626bd10/blob/a287b97f4b89a8bcf8eba0d9c5994b817793a453/conjectures/PalssonYuTriangles/README.md). This is a reported separate small-type result, not an external evaluation of the present note.

[6] S. Mansfield and J. Passant, A Structural Theorem for Sets with Few Triangles, *Combinatorica* **44** (2024), 155--178, Theorem 1.4, [DOI 10.1007/s00493-023-00066-z](https://doi.org/10.1007/s00493-023-00066-z).

[7] T. Tao, *Expansion in Finite Simple Groups of Lie Type*, Graduate Studies in Mathematics 164, AMS, 2015, pp. 104--106, Theorem 5.0.5, Propositions 5.0.6--5.0.7 (classical small-product theorem, attributed there to Freiman), [author text](https://terrytao.wordpress.com/wp-content/uploads/2021/05/expander-book.pdf#page=116).

[8] M. DeVos, A short proof of Kneser's addition theorem for abelian groups, Theorem 1, [arXiv:1303.3539v1](https://arxiv.org/abs/1303.3539v1) (2013).
