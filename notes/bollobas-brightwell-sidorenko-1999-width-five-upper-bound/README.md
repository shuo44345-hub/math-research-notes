---
title: "A reverse Sidorenko upper bound for conjugate posets of width at most five"
author: "AI-assisted research note"
date: "1 January 2027"
---

## Abstract

Let $P,Q$ be complementary posets on the same $n$ elements: every distinct pair is comparable in exactly one of the two orders. Write $e(P)$ for the number of linear extensions. We prove that, if one of the two posets has width at most $w$, where $2\le w\le5$, then

$$
\frac{e(P)e(Q)}{n!}\le \left(\frac{2w}{w+\sqrt2}\right)^n.
\tag{1}
$$

The bases for $w=2,3,4,5$ are approximately $1.171573,1.359246,1.477592,1.559038$, respectively, all strictly below the classical universal upper base $\pi/2$. A more general hereditary condition permits choosing either order or its dual separately on each induced ground set. The estimate follows from a two-coordinate chain-polytope slice inequality and a summation over pairs of minimal elements. It gives a restricted upper bound in the reverse Sidorenko problem, not an improvement of the universal constant over all dimension-two posets.

**Status.** This is an AI-assisted mathematical research note with internally checked proofs and an independently repeatable exact-integer/rational regression program. It is not peer-reviewed or formally verified in Lean. No claim of absolute priority is made.

## 1. Problem and scope

The reverse Sidorenko problem concerns posets $P,Q$ whose comparability graphs are complements. In particular, a poset $P=L_1\cap L_2$ of dimension at most two has a conjugate $Q=L_1\cap L_2^{\mathrm{rev}}$. The comparability graphs of $P$ and $Q$ determine their numbers of linear extensions, so the choice of conjugate orientation does not affect the product [1, Corollary 4.5]. The classical lower bound $e(P)e(Q)\ge n!$ is due to Sidorenko [2]. Bollobás, Brightwell and Sidorenko [3] established the companion geometric upper bound, giving the exponential constant at most $\pi/2$.

Question 5.7 in Chan and Pak's survey [4] asks for the reverse Sidorenko constant, and records the proposed upper bound below $1.2$. We use the complementary-comparability interpretation of the question, as in [3] and [4, Theorem 5.6]. The literal reference to condition (5.1) in the question is insufficient: that condition only rules out pairs comparable in both posets and would allow two antichains. Tao's current optimization problem 117a [5] gives the complementary-pair definition explicitly:

$$
\kappa=\sup_{P,Q}\left(\frac{e(P)e(Q)}{n!}\right)^{1/n}.
$$

Here the supremum runs over nonempty finite complementary pairs. For the unrestricted problem, the latest consulted record [5] lists the same universal upper bound $\pi/2$, and reported, unrefereed lower bounds extending to $1.145209$ (marked pending independent verification). We do not redo those lower-bound constructions. Pak's author webpage [6] explicitly identifies an improved upper bound as open. The original BBS publication's bibliographic record and abstract were accessible; the numerical upper bound and precise conjectural context were checked in [4, Theorem 5.6 and Question 5.7] and [5], not against a claim of a directly read full original BBS text. A bounded search of relevant publications, public preprints and GitHub did not identify the width-restricted upper estimates proved below.

We use the ordinary width of a poset: the largest cardinality of an antichain. Complementarity implies that the width of $P$ equals the height of $Q$. The result applies to either member of the pair and hence also when one member has height at most $w$. In contrast, no mere bound on the order dimension is assumed to imply a bound on width. The general problem still includes pairs in which both widths are arbitrarily large.

## 2. Chain polytopes and coordinate deletion

For a poset $Q$ on a finite ground set $X$, its chain polytope [1, Definition 2.1] is

$$
K(Q)=\left\{x\in\mathbb R_{\ge0}^{X}:
\sum_{i\in C}x_i\le1\text{ for every chain }C\text{ of }Q\right\}.
$$

It is a full-dimensional compact set, since it contains the standard simplex and is contained in the unit cube. It is downward closed in the nonnegative orthant: if $0\le y_i\le x_i$ for all $i$ and $x\in K(Q)$, then $y\in K(Q)$.

Write $V=\operatorname{vol}_{|X|}K(Q)$ and $V_i=\operatorname{vol}_{|X|-1}K(Q-i)$, with the empty coordinate space assigned volume one. We use Stanley's volume identity [1, Corollary 4.2]:

$$
V=\frac{e(Q)}{|X|!}.
\tag{2}
$$

The coordinate projection of $K(Q)$ obtained by deleting coordinate $i$ is exactly $K(Q-i)$. Indeed, restriction preserves every chain inequality of the induced order. Conversely, any point on the induced chain polytope extends with $x_i=0$, because deleting $i$ from a chain leaves a chain. The same argument holds when several coordinates are deleted. In particular all the volumes $V_i$ are positive.

Define the projection ratios $r_i=V/V_i$. Let $Y$ be uniform on $K(Q)$. Fixing all coordinates except $i$ gives a segment $[0,b_i(z)]$ by downward closure. Fubini's theorem and Cauchy--Schwarz yield

$$
V=\int b_i(z)\,dz,\qquad
\mathbb E Y_i=\frac{1}{2V}\int b_i(z)^2\,dz
\ \ge\ \frac{V}{2V_i}=\frac{r_i}{2}.
\tag{3}
$$

The domain of integration is the full $(|X|-1)$-dimensional coordinate projection. Zero-length fibers cause no problem. Equation (3) is used only for the actual full-dimensional chain polytope.

## 3. Two-coordinate slice inequality

Put

$$
C_*=4-2\sqrt2.
$$

Suppose $a,b$ are two comparable elements of $Q$. Fix all remaining coordinates at $z$. The two-dimensional slice of $K(Q)$ has the form

$$
0\le x\le A(z),\qquad 0\le y\le B(z),\qquad x+y\le c(z),
\tag{4}
$$

provided the fixed coordinates satisfy the chain inequalities not involving $a,b$. This follows by separating the chain inequalities into those involving neither, exactly one, or both of the distinguished elements. There is always a chain constraint involving both, since they are comparable. All limits are measurable (finite minima of affine functions). Nonempty slices have $c\ge0$; when the area is positive, the limits can be made effective by taking $A$ and $B$ each at most $c$. Thus $A$ and $B$ are precisely the projected lengths onto the $x$ and $y$ axes. On the projections with the other variable set to zero, these agree with the corresponding one-coordinate fibers of $K(Q-b)$ and $K(Q-a)$.

Denote the area of (4) by $T$. On positive-area slices $A,B,c>0$, and

$$
T=AB-\tfrac12(A+B-c)_+^2.
\tag{5}
$$

Here $t_+=\max(t,0)$. Indeed, for $A+B>c$ the removed corner is a right isosceles triangle; $A,B\le c$ ensures that its legs have length $A+B-c$.

**Lemma 1 (planar ratio inequality).** For every positive-area slice of the form (4),

$$
\frac{T}{A}+\frac{T}{B}\le C_*c.
\tag{6}
$$

**Proof.** Divide the coordinates by $c$, so it suffices to prove the inequality at $c=1$. Let $s=A+B\in(0,2]$. If $s\le1$, the left side is $s\le1<C_*$. If $s>1$, equation (5) and $AB\le s^2/4$ give

$$
T\left(\frac1A+\frac1B\right)
=s-\frac{s(s-1)^2}{2AB}
\le s-\frac{2(s-1)^2}{s}
=4-s-\frac2s
\le4-2\sqrt2.
$$

The final inequality is the arithmetic-geometric mean inequality for $s$ and $2/s$. The case $s=\sqrt2$ and $A=B=1/\sqrt2$ attains the planar constant. Scaling back establishes (6). $\square$

The lemma concerns the two-dimensional ratio; its attaining parameters do not assert sharpness of the global poset bound.

## 4. A projection bound for every chain

**Theorem 2.** For any chain $M$ of $m\ge2$ elements of an arbitrary finite poset $Q$,

$$
\sum_{i\in M}\frac{\operatorname{vol}K(Q)}
{\operatorname{vol}K(Q-i)}
\le \frac{2m}{m+\sqrt2}.
\tag{7}
$$

For a one-element set the ratio is at most one.

**Proof.** Fix distinct $a,b\in M$. Apply (4)--(6) to the fibers in these coordinates. The chain $M$ itself gives the constraint

$$
c(z)\le1-\sum_{i\in M\setminus\{a,b\}} z_i
\tag{8}
$$

on positive-area slices. The marginal density of the other coordinates of uniform $Y\in K(Q)$ is $T(z)/V$. Use $\mathbb E$ with this marginal when the integrand is a function of $z$.

Under this probability law, $T>0$ almost surely, and $A,B>0$. The coordinate projection of $K(Q)$ deleting $a$ has volume $V_a=\int B(z)\,dz$; in the same manner $V_b=\int A(z)\,dz$. These latter integrals can include slices with zero area. Consequently,

$$
\mathbb E\frac{B}{T}
=\frac{1}{V}\int_{\{T>0\}}B(z)\,dz
\le\frac{V_a}{V}
=\frac{1}{r_a}.
$$

The expectation is finite and positive because the polytope has positive volume and all projected lengths are bounded. By Jensen's inequality for the reciprocal,

$$
r_a\le\frac{1}{\mathbb E(B/T)}
\le\mathbb E\frac{T}{B}.
\tag{9}
$$

Interchanging $a,b$ gives the corresponding bound for $r_b$. This argument does not require equality of the integrals over the positive-area support with the full projection volumes. It also applies when the base of the slicing is zero-dimensional, using the volume-one convention.

Using Lemma 1 and (8),

$$
r_a+r_b
\le C_*\left(1-\sum_{i\in M\setminus\{a,b\}}\mathbb E Y_i\right).
\tag{10}
$$

This is an inequality in the full chain polytope, rather than an estimate only for a reduced polytope. Put $R=\sum_{i\in M}r_i$ and $s=\mathbb E\sum_{i\in M}Y_i$. Summing (10) over the $\binom m2$ unordered pairs gives

$$
(m-1)R\le C_*\left(\binom m2-\binom{m-1}{2}s\right),
$$

since each ratio appears $m-1$ times and each omitted coordinate occurs in $\binom{m-1}{2}$ pairs. Divide by $m-1$ and use $s\ge R/2$ from (3). Then

$$
R\le C_*\left(\frac m2-\frac{m-2}{2}s\right)
\le C_*\left(\frac m2-\frac{m-2}{4}R\right).
$$

As $4/C_*=2+\sqrt2$, solving for $R$ yields exactly (7). In the one-coordinate case, every fiber is a segment of length at most one, so $V\le V_i$. $\square$

Theorem 2 is valid without dimension or width restrictions on $Q$; the restriction below arises from choosing a chain that is the set of minimal elements of the complementary order.

## 5. Restricted reverse Sidorenko upper bounds

For a nonempty complementary pair on $X$, put

$$
F(P,Q)=\frac{e(P)e(Q)}{|X|!},
$$

and set $F(\varnothing,\varnothing)=1$. Let $\min(P)$ be the set of minimal elements and $\max(P)$ the set of maximal elements. If $M=\min(P)$, then $M$ is an antichain in $P$, and hence a chain in $Q$. Every linear extension of $P$ has a unique first element in $M$, giving

$$
e(P)=\sum_{i\in M}e(P-i).
$$

With (2), we obtain the exact recurrence

$$
F(P,Q)=\sum_{i\in M}
F(P-i,Q-i)\,
\frac{\operatorname{vol}K(Q)}{\operatorname{vol}K(Q-i)}.
\tag{11}
$$

No quotient of extension counts involving a forbidden ordering is being approximated here. All induced posets remain complementary.

**Theorem 3.** For an integer $w\ge2$, set $D_w=2w/(w+\sqrt2)$. Suppose the following hereditary condition holds: for each nonempty subset $S\subseteq X$, at least one of the four sets

$$
\min(P|_S),\quad\max(P|_S),\quad
\min(Q|_S),\quad\max(Q|_S)
$$

has cardinality at most $w$. Then

$$
F(P,Q)\le D_w^{|X|}.
\tag{12}
$$

In particular (12) holds whenever either poset has width at most $w$, equivalently whenever either poset has height at most $w$.

**Proof.** Use induction on $|X|$, starting with the empty posets. Symmetry permits exchanging $P,Q$. Reversing an order preserves its comparability graph and number of linear extensions. It also exchanges its minimal and maximal elements. Therefore the hypothesis allows a choice of order (possibly reversing it) whose minimal set $M$ has size $m\le w$. Perform (11) after this choice, which preserves $F$.

Every deletion inherits the hereditary hypothesis. By induction, every factor $F(P-i,Q-i)$ is at most $D_w^{|X|-1}$, with the same conclusion if the pair has been exchanged or reversed. For $m\ge2$, Theorem 2 bounds the sum of the remaining nonnegative coefficients by $D_m=2m/(m+\sqrt2)\le D_w$. The latter inequality follows from strict increase of $2m/(m+\sqrt2)$ in positive $m$. For $m=1$ the sum of coefficients is at most one, also at most $D_w$. Thus (11) proves (12).

If one order has width at most $w$, its minimal set in every induced subposet has size at most $w$; the hereditary condition follows. The height statement follows by swapping the two complementary orders. $\square$

The condition in Theorem 3 need not select the same side or the same orientation at every stage of the induction. For example, the ordinal sum of a chain of length $k$ and an antichain of size $k$ has width $k$ and height $k+1$; its conjugate has width $k+1$ and height $k$. On every nonempty restriction, if a chain element is present then the original order has a unique minimal element; otherwise the conjugate restricted order is a chain. Such examples show that the hereditary condition is not just another formulation of the bounded-width condition.

## 6. Comparison and limitations

The bases supplied by (12) are:

- $D_2=4-2\sqrt2\approx1.1715728753$, below the proposed unrestricted bound $1.2$.
- $D_3=6/(3+\sqrt2)\approx1.3592455180$.
- $D_4=8/(4+\sqrt2)\approx1.4775922501$.
- $D_5=10/(5+\sqrt2)\approx1.5590375816$.

Indeed $\sqrt2>7/5$, so $D_5<25/16<\pi/2$. The last comparison uses the classical elementary bound $\pi>25/8$. By monotonicity all four bases are strictly smaller than the classical universal exponential base. The bound is uniform in the number of elements, including arbitrarily large complementary orders satisfying the hereditary condition. The exact planar inequality, the Fubini step and the induction constitute the mathematical proof; the regression script is supplementary.

For $w\ge6$, the same formula (12) remains valid but no longer gives an improvement over $\pi/2$. We neither claim that our restricted bounds are best possible nor claim a bound on the unrestricted constant smaller than $\pi/2$. Determining that constant, or proving the proposed universal bound below $1.2$, remains open. The note concerns complementary posets and is unrelated to the graph-homomorphism Sidorenko conjecture.

## 7. Reproducibility

Run using Python 3:

```text
python3 -B verify.py
```

The script checks rational planar slice instances, including degeneracy boundaries; verifies the exact algebraic comparisons of the $D_w$ bases; enumerates small dimension-two permutation realizers and independently counts induced linear extensions by a deletion dynamic program; tests the chain projection inequality, the recurrence, and both the ordinary and hereditary width-related bounds on finite regressions. All count and inequality checks use exact integers and rational arithmetic. The proof is not inferred from these tests.

The accompanying verification log is a reproducible output. The two mathematical source formats are README.md and proof.tex.

## References

[1] R. P. Stanley, *Two poset polytopes*, Discrete & Computational Geometry 1 (1986), 9--23. Definition 2.1, Corollaries 4.2 and 4.5. [Author PDF](https://math.mit.edu/~rstan/pubs/pubfiles/66.pdf).

[2] A. Sidorenko, *Inequalities for the number of linear extensions*, Order 8 (1991), 331--340. [DOI 10.1007/BF00571183](https://doi.org/10.1007/BF00571183).

[3] B. Bollobás, G. Brightwell and A. Sidorenko, *Geometrical techniques for estimating numbers of linear extensions*, European Journal of Combinatorics 20 (1999), 329--335. [Publisher record and abstract](https://www.sciencedirect.com/science/article/pii/S0195669899902998). DOI 10.1006/eujc.1999.0299. The upper bound is identified in [5] as Theorem 10.

[4] S. H. Chan and I. Pak, *Linear extensions of finite posets*, EMS Surveys in Mathematical Sciences (2025). [DOI 10.4171/emss/97](https://doi.org/10.4171/emss/97); [author survey PDF](https://www.math.ucla.edu/~pak/papers/LEsurvey11.pdf), Theorem 5.6 and Question 5.7, printed p. 12.

[5] T. Tao, *Optimization Constants in Mathematics*, 117a, reverse Sidorenko constant. [Dated public record, fixed repository revision 7ae97081fe22dddf0032de7b07a399c08e6e44ae](https://github.com/teorth/optimizationproblems/blob/7ae97081fe22dddf0032de7b07a399c08e6e44ae/constants/117a.md). This is a changing compilation of literature and reported results, not a peer-reviewed confirmation of every listed bound.

[6] I. Pak, [Research webpage](https://www.math.ucla.edu/~pak/papers/research.htm), entry for *Linear extensions of finite posets*, update to Question 5.7.

## Provenance

This mathematical note and its regression program were developed with AI collaboration. The proofs and reproducible checks received two independent internal AI reviews. These reviews are not independent human expert peer review. Literature claims are limited to the actual consulted sources and the scope stated above.
