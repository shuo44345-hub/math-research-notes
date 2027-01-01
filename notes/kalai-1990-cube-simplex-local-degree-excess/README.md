---
title: "Simple faces in polytopes of small local degree excess"
date: "2027-01-01"
---

**AI-assisted research note.** The result below was internally checked by two independent reviewers; this is not external peer review.

## 1. Statement and scope

Kalai's 1990 cube--simplex conjecture [1] asks for a dimension threshold \(f(\ell,k)\), for each pair of positive integers \(\ell,k\), forcing either an \(\ell\)-simplex face or a combinatorial \(k\)-cube face in every convex polytope of at least that dimension. The diagonal formulation appears as Conjecture 4.2 in the author version of [2]. The asymmetric formulation is Definition 1.1 and Conjecture 1.3 in [3], and is also explicitly recalled by Kalai in [4]. Here faces are actual faces of convex polytopes over the reals, not arbitrary sections.

The case \(f(2,2)=5\) is old [1]. For simple polytopes, De Loera, Fang, Guo, Lu and Zheng prove in [3, Theorem A] that
\[
 f_s(2,k)\leq 2k^2-1,\qquad
 f_s(\ell,k)\leq \frac12 k^2\ell 2^k\quad(\ell,k\geq3),
\]
where the first bound is for \(k\geq3\). Their Theorem C forces a three-dimensional face with at most 13 facets in every polytope of dimension at least 15, without a rationality restriction. That is a different conclusion from a cube or simplex face. Older special cases such as zonotopes are discussed in [3, Section 1].

We give a sufficient condition for the existence of a simple face of a prescribed dimension in a possibly nonsimple polytope. The condition depends only on its graph degrees and does not require any simple vertices in the ambient polytope. Together with [3, Theorem A], it implies the cube--simplex conclusion for polytopes whose maximum vertex-degree excess is bounded, or is at most a sufficiently small fixed fraction of the dimension. It also gives a criterion involving the entire degree distribution, rather than only the maximum degree. We do not settle the conjecture for unrestricted convex polytopes.

Throughout, \(d\geq1\), \(P\) is a \(d\)-polytope, and the whole polytope counts as a face. The graph degree \(s_v\) of a vertex \(v\) is its number of incident edges; \(s_v\geq d\). The local degree excess is \(s_v-d\), not the sum of these quantities over all vertices. A face of dimension \(K\) is called **simple** if it is simple as a \(K\)-polytope in its own affine hull, regardless of whether its vertices are simple in \(P\). Write \(S_K(P)\) for the number of simple \(K\)-faces. For nonnegative integers \(a,j\), set \(\binom{a}{j}=0\) if \(a<j\).

**Theorem 1.** For every \(1\leq K\leq d\), let
\[
 B_K(s)=\binom{\lfloor s/2\rfloor}{K}
        +\binom{\lceil s/2\rceil}{K},\qquad
 D_K(s,d)=\binom{s}{K}-\binom{d}{K}.
\]
Then
\[
 2 S_K(P)\ \geq\
 \sum_{v\in V(P)}\bigl(B_K(s_v)-4D_K(s_v,d)\bigr).
 \tag{1}
\]
In particular, if the sum on the right is positive, \(P\) has a simple \(K\)-face.

The right side may be negative; the estimate is useful when the degrees are sufficiently close to the dimension, in the indicated aggregate sense.

## 2. Counting tuples in vertex figures

We first recall the elementary face-count lower bound: an \(m\)-polytope \(Q\) has at least \(\binom{m+1}{j+1}\) faces of each dimension \(0\leq j\leq m\). For completeness, the case \(j=0\) follows from affine dimension, and the case \(j=m\) is immediate. For \(0<j<m\), choose a vertex \(u\) and a facet \(H\) not containing it. Such a facet exists: otherwise all facet hyperplanes pass through \(u\), making the full-dimensional intersection of their defining halfspaces an unbounded cone with apex \(u\). By induction on dimension, the vertex figure at \(u\) has at least \(\binom{m}{j}\) faces of dimension \(j-1\); these correspond to the \(j\)-faces of \(Q\) through \(u\). The facet \(H\) has at least \(\binom{m}{j+1}\) faces of dimension \(j\), none through \(u\). Pascal's identity gives the lower bound.

Fix a vertex \(v\) of \(P\), and let \(Q_v\) denote its \((d-1)\)-dimensional vertex figure. Its \(s_v\) vertices correspond to the edges of \(P\) through \(v\). Its \((K-1)\)-faces correspond bijectively to the \(K\)-faces of \(P\) containing \(v\), including the top faces if \(K=d\). A \(K\)-face is simple at \(v\) (it has exactly \(K\) edges there) if and only if the corresponding face of \(Q_v\) is a simplex.

In an arbitrary polytope, two distinct equal-dimensional faces cannot share an affinely independent vertex subset spanning that dimension: their intersection is a face of smaller dimension, or is empty. Every \((K-1)\)-face of \(Q_v\) contains an affine basis of \(K\) vertices. If this face is not a simplex, choose an extra vertex in addition to a basis. Its affine coordinates relative to that basis sum to one, so at least one coordinate is nonzero; replacing the corresponding basis vertex gives a different affine basis. Thus each nonsimplex face has at least two distinct \(K\)-element affine bases, and all these bases are disjoint as collections of tuples between distinct \((K-1)\)-faces.

Let \(a_v=f_{K-1}(Q_v)\), let \(h_v\) be the number of its nonsimplex \((K-1)\)-faces, and put
\[
 e_v=\binom{s_v}{K}-a_v.
\]
The total number of \(K\)-element vertex subsets is \(\binom{s_v}{K}\), whether or not they span faces. The preceding disjointness gives \(a_v+h_v\leq\binom{s_v}{K}\). The elementary face-count bound gives \(a_v\geq\binom{d}{K}\). Consequently
\[
 0\leq h_v\leq e_v\leq D_K(s_v,d).
 \tag{2}
\]
Exactly \(a_v-h_v\) of the \(K\)-element subsets are vertex sets of simplex \((K-1)\)-faces; the number of other subsets is therefore \(e_v+h_v\).

## 3. Opposite orientations and the global estimate

Choose a linear functional on the affine hull of \(P\) with distinct values on all its vertices; such a choice exists by avoiding finitely many proper hyperplanes in the dual vector space. Let \(m_v\) be the number of incident edges along which this functional increases away from \(v\). The number of decreasing edges is \(s_v-m_v\).

Consider both the functional and its negative. A tuple of \(K\) increasing edges corresponds to a simplex \((K-1)\)-face of \(Q_v\) whenever it is not one of the \(e_v+h_v\) exceptional subsets just counted. It then determines a \(K\)-face of \(P\) having \(v\) as its unique minimizing vertex. Indeed, all the edges of that face incident to \(v\) increase, and they generate its tangent cone at \(v\); thus the functional increases toward every other point of the face. The analogous assertion holds for decreasing tuples and the negative functional.

For \(K\geq1\), the \(K\)-element subsets made entirely of increasing edges and those made entirely of decreasing edges are disjoint. The total number of exceptional subsets in these two collections is at most \(e_v+h_v\), not twice that number. Summing over \(v\) and counting the unique minimum of each face in each orientation yields
\[
 2 f_K(P)\ \geq\ \sum_v\left(
   \binom{m_v}{K}+\binom{s_v-m_v}{K}-e_v-h_v
 \right).
 \tag{3}
\]
Every nonsimple \(K\)-face fails to be simple at at least one of its vertices. At such a vertex its figure is a nonsimplex; hence the number of nonsimple \(K\)-faces is at most \(\sum_v h_v\). Subtracting twice this upper bound from (3) gives the intermediate estimate
\[
 2 S_K(P)\ \geq\ \sum_v\left(
   \binom{m_v}{K}+\binom{s_v-m_v}{K}-e_v-3h_v
 \right).
 \tag{4}
\]

For fixed \(K\), the function \(x\mapsto\binom{x}{K}\) on the nonnegative integers is discretely convex: its first difference is \(\binom{x}{K-1}\), which is nondecreasing (constant for \(K=1\)). Moving a unit from the larger of two arguments differing by at least two to the smaller cannot increase their sum. Therefore
\[
 \binom{m_v}{K}+\binom{s_v-m_v}{K}\geq B_K(s_v).
\]
Using (2), we have \(e_v+3h_v\leq4D_K(s_v,d)\). Substitution into (4) proves (1). The proof uses actual face--vertex incidences and does not require simpliciality, simplicity, or rational coordinates of \(P\).

## 4. Consequences for cube--simplex containment

**Corollary 2 (maximum local excess).** Suppose every vertex of \(P\) has degree at most \(d+b\), where \(b\geq0\) is an integer. If
\[
 B_K(d)>4\left(\binom{d+b}{K}-\binom{d}{K}\right),
 \tag{5}
\]
then \(P\) has a simple \(K\)-face.

Indeed, \(s_v\geq d\) implies \(B_K(s_v)\geq B_K(d)\); also \(D_K(s_v,d)\leq D_K(d+b,d)\). Every summand in (1) is then positive.

For each fixed \(K\geq1\), condition (5) holds for all sufficiently large \(d\) whenever \(b=o(d)\). More generally, for a fixed real \(\varepsilon\geq0\) satisfying
\[
 (1+\varepsilon)^K-1<2^{-K-1},
 \tag{6}
\]
it holds for all sufficiently large \(d\) with \(b\leq\varepsilon d\). To see this, divide (5) by \(d^K/K!\). Its left side tends to \(2^{1-K}\). If \(b\leq\varepsilon d\), the limit superior of the normalized right side is at most \(4((1+\varepsilon)^K-1)\), strictly smaller by (6). For \(b=o(d)\), that normalized right side tends to zero. The asymptotics use only the fixed-degree binomial polynomial and are uniform for the indicated upper bound on \(b\).

**Corollary 3 (restricted cube--simplex conjecture).** Fix positive integers \(\ell,k\). For any fixed bound \(b\) on the maximum local degree excess, there is a dimension threshold such that every polytope in this class above the threshold has an \(\ell\)-simplex face or a combinatorial \(k\)-cube face. The same conclusion holds in any family with maximum excess \(o(d)\) as \(d\to\infty\). For fixed \(\ell,k\) it also holds when the maximum excess is at most \(\varepsilon d\) and \(\varepsilon\) satisfies (6) for the choice of \(K\) below.

If \(\ell=1\) or \(k=1\), an edge suffices. Otherwise put \(t=\max\{k,3\}\), and use the simple-polytope dimension bound from [3, Theorem A]:
\[
 K=\begin{cases}
 2t^2-1,&\ell=2,\\
 \ell t^2 2^{t-1},&\ell\geq3.
 \end{cases}
 \tag{7}
\]
For sufficiently large ambient \(d\geq K\), Corollary 2 supplies a simple \(K\)-face \(F\) of \(P\). Applying the cited theorem to \(F\) produces an \(\ell\)-simplex face or a \(t\)-cube face of \(F\). In the latter case choose one of its \(k\)-faces. A face of a face of a polytope is a face of the original polytope, so this gives exactly the asserted containment. In particular, for the triangle or three-cube case we may use \(K=17\).

The class is not restricted to polytopes with some simple vertices: the Cartesian product of the three-dimensional octahedron with a \((d-3)\)-cube, for \(d\geq3\), has degree \(4+(d-3)=d+1\) at every vertex. All vertices are nonsimple, but the maximum local degree excess is one. This example illustrates the hypotheses, not a new cube--simplex instance requiring the theorem. The aggregate criterion (1) also permits degree sequences with nonuniform excesses when its sum is positive.

## 5. Exact finite regression

The accompanying Python program builds explicit face lattices of small simplices, cubes, cross-polytopes, a pentagon, a square pyramid, and Cartesian products. It counts simple faces from their edge degrees, computes the vertex-figure counts via incidences, and verifies the affine-basis disjointness by exact rational rank checks on edge-ray vectors. Integer linear objectives and their negatives check the two-orientation inequalities directly. The program checks (1)--(5) on these examples, together with finite binomial-criterion arithmetic. These finite regression checks are not the proof of the unbounded-dimensional statements.

## References

[1] G. Kalai, *On low-dimensional faces that high-dimensional polytopes must have*, Combinatorica 10 (1990), 271--280. DOI: [10.1007/BF02122781](https://doi.org/10.1007/BF02122781). The original attribution is corroborated by [3, Section 1] and Kalai's own account [4]; the full 1990 article was not accessible in our source check.

[2] G. Kalai, P. Kleinschmidt and G. Meisinger, *Flag numbers and FLAGTOOL*, in Polytopes -- Combinatorics and Computation (2000), 75--103. [Author draft dated October 3, 1999](https://math.huji.ac.il/~kalai/mmf.pdf), printed p. 11, Conjecture 4.2.

[3] Jesús A. De Loera, Ethan X. Fang, Shengtao Guo, Junwei Lu and Hailun Zheng, *On Unavoidable Faces of High-Dimensional Polytopes*, [arXiv:2609.00397v1](https://arxiv.org/abs/2609.00397v1), August 31, 2026. Definition 1.1, Conjecture 1.3, Theorems A and C.

[4] G. Kalai, [Jesús A. De Loera, Ethan X. Fang, Shengtao Guo, Junwei Lu, and Hailun Zheng Proved the Simplex--Cube Conjecture for Simple Polytopes](https://gilkalai.wordpress.com/2026/09/11/jesus-a-de-loera-ethan-x-fang-shengtao-guo-junwei-lu-and-hailun-zheng-proved-the-simplex-cube-conjecture-for-simple-polytopes/), Combinatorics and more, September 11, 2026.
