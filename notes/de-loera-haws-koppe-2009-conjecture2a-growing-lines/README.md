---
title: "Unimodality of rank-three paving matroid Ehrhart numerators with bounded large lines"
date: "2027-01-01"
---

**AI-assisted research note.** The mathematical argument and the accompanying finite regression checks have been internally reviewed by two independent reviewers. This is not external peer review.

## 1. Result and scope

For a matroid \(M\) on a finite set \(E\), its base polytope is
\[
 P(M)=\operatorname{conv}\{\mathbf{1}_B:B\text{ is a basis of }M\}.
\]
Writing \(d=\dim P(M)\), its Ehrhart numerator is defined by
\[
 \sum_{q\geq0}|qP(M)\cap\mathbb{Z}^E|z^q
 =\frac{h_M^*(z)}{(1-z)^{d+1}}.
\]
De Loera, Haws and Köppe [1, Conjecture 2(A)] conjectured that the coefficients of \(h_M^*\) are unimodal for every matroid \(M\). This is distinct from their Conjecture 2(B), about monomial coefficients of the Ehrhart polynomial, which was disproved by Ferroni [2]. It is also weaker than Ferroni's real-rootedness conjecture [3, Conjecture 1.3], which was disproved in rank two by Fu [4, Theorem 1.1]. Fu nevertheless establishes the stronger-than-unimodality property of ultra log-concavity for all rank-two and corank-two matroid Ehrhart numerators [4, Theorem 1.2]. Adiprasito and Zhang [5, Theorem I] establish unimodality for all hypersimplices, and their Theorem II establishes simple negative real zeros in rank three (with the stated size range). Eriksson [6] has reported a proof of real-rootedness for all sparse paving matroids of ranks and coranks three, four and five. We treat this reported result as prior coverage of that class, without asserting independent verification of it.

We prove the original unimodality conclusion in a growing-size region for simple matroids of rank three. Such matroids are paving, since they have no circuits of cardinality less than three. Their rank-two flats will be called lines. In particular, the result permits nonsparse paving matroids, with lines of size four and larger.

**Theorem 1.** Let \(M\) be a simple rank-three matroid on \(n\) elements, and let \(A\) be its maximum line cardinality. Suppose
\[
 n\geq512,\qquad 216(A+1)^3\leq n^2.
 \tag{1}
\]
Then \(h_M^*(z)\) has a unimodal coefficient sequence. More precisely, writing \(h_M^*(z)=\sum_{j\geq0}h_jz^j\) and allowing trailing zero coefficients, we have
\[
 h_0<h_1<\cdots<h_{A+1},
 \qquad [z^j]h_M^*(z)=[z^j]h_{U_{3,n}}^*(z)\quad(j>A).
 \tag{2}
\]
Here \(U_{3,n}\) is the uniform rank-three matroid.

For example, for every fixed maximum line cardinality \(A\), the theorem applies whenever \(n\) is sufficiently large; it also permits \(A+1\) as large as \(n^{2/3}/6\). The proof does not require representability. It does not establish unimodality for unrestricted rank-three matroids, for all rank-three paving matroids, or for the entire conjecture.

## 2. Excision and the support of the corrections

Throughout, we use the ordinary counting convention \(\binom{u}{v}=0\) for integers \(v\geq0\) and \(u<v\), unless a polynomial binomial coefficient is explicitly indicated.

For a simple rank-three matroid, each pair of distinct elements spans a unique line; different lines intersect in at most one element. Under (1), the matroid is connected: a disconnected simple rank-three matroid is a direct sum with positive component ranks summing to three. A rank-one component of a simple matroid is a singleton. Hence either \(n=3\), or one component has rank two and contains \(n-1\) elements. In the latter case its ground set is a line of size \(n-1\), incompatible with (1). Indeed (1) implies \(A+1\leq n^{2/3}/6<n\). We therefore have \(\dim P(M)=n-1\).

By the standard rank-inequality description of a matroid base polytope, the constraints on \(P(M)\) are precisely
\[
 0\leq x_i\leq1,\qquad \sum_i x_i=3,\qquad
 \sum_{i\in L}x_i\leq2\quad (L\text{ a line with }|L|\geq3).
 \tag{3}
\]
Indeed the rank-one constraints are the coordinate upper bounds, rank-two constraints follow from those for the corresponding closed flats, and rank-three constraints follow from the total sum and nonnegativity. Lines of size two impose no additional inequalities.

Write \(U=U_{3,n}\) and \(L_M(q)=|qP(M)\cap\mathbb{Z}^n|\), and define \(L_U(q)\) similarly. Within \(qP(U)\), the regions violating distinct line constraints are disjoint: if \(L,L'\) each have sum greater than \(2q\), their sum on the union exceeds \(4q-q=3q\), since \(|L\cap L'|\leq1\) and each coordinate is at most \(q\). Thus no point violates both.

For a line of size \(a\geq3\) write \(b=n-a\geq1\). Let \(Q_a\) be the part of the uniform base polytope with sum on the complementary \(b\) elements at most one, and \(H_a\) the face of \(Q_a\) where that sum equals one. These are lattice polytopes. In particular, \(Q_a\) is the base polytope of a rank-three truncation of the direct sum of a rank-three uniform matroid on the \(a\) elements and a rank-one uniform matroid on the other \(b\) elements; its defining inequalities are the coordinate bounds, the total sum three, and the complementary sum at most one. In the affine hyperplane of total sum three, choose a strictly positive complementary sum less than one, spread equally over the \(b\) coordinates, and divide the remaining mass equally among the \(a\geq3\) coordinates. All coordinate bounds and the complementary constraint are strict. Hence \(\dim Q_a=n-1\). The face \(H_a\) is the product of the hypersimplices \(\Delta_{2,a}\) and \(\Delta_{1,b}\), so it has dimension \(n-2\), also when \(b=1\).

The removed count for the line of size \(a\) is
\[
 R_a(q)=|qQ_a\cap\mathbb{Z}^n|-|qH_a\cap\mathbb{Z}^n|.
\]
This counts complementary sums strictly less than \(q\). Disjointness of the violated regions gives
\[
 L_M(q)=L_U(q)-\sum_{L:\,|L|\geq3} R_{|L|}(q).
 \tag{4}
\]
This cap-excision identity is a rank-three specialization of the known paving-matroid formula of Hanely et al. [7, Proposition 5.10 and Theorem 5.11]. It is also within the scope of the valuative formula of Ferroni and Schröter [8, Theorem 5.3]. We have given its elementary geometric reason here; the identity itself is not new.

Define the correction numerator by the common ambient denominator
\[
 D_a(z)=(1-z)^n\sum_{q\geq0}R_a(q)z^q.
 \tag{5}
\]
This denominator is legitimate because \(Q_a\) and \(U\) have dimension \(n-1\), and the product face \(H_a\) of dimension \(n-2\) has its Ehrhart numerator multiplied by \(1-z\) when put over the same denominator. In particular \(D_a\) is a polynomial of degree at most \(n-1\). Equation (4) gives
\[
 h_M^*(z)=h_U^*(z)-\sum_{L:\,|L|\geq3}D_{|L|}(z).
 \tag{6}
\]

The crucial support bound is
\[
 \deg D_a\leq a.
 \tag{7}
\]
To prove it, let \(I_Q(q)\) and \(I_H(q)\) denote the counts in the relative interiors of \(qQ_a\) and \(qH_a\), respectively, for positive integers \(q\). By Ehrhart reciprocity in dimensions \(n-1\) and \(n-2\), respectively, we have
\[
 (-1)^{n-1}R_a(-q)=I_Q(q)+I_H(q).
 \tag{8}
\]
Every complementary coordinate is positive in \(\operatorname{relint}(qQ_a)\), since that coordinate is nonnegative on the polytope and not identically zero. In \(\operatorname{relint}(qH_a)\) every complementary coordinate is likewise positive (if \(b=1\) it is exactly \(q\)). Since the complementary sum is at most \(q\), both interior counts vanish for integer \(1\leq q<b\).

Write \(D_a(z)=\sum_{j=0}^{n-1}d_jz^j\). For nonnegative integer \(q\), (5) gives
\[
 R_a(q)=\sum_{j=0}^{n-1}d_j\binom{q+n-1-j}{n-1}.
\]
Both sides are polynomials in \(q\) when the binomial coefficients are interpreted polynomially, so the equality holds at negative integers as well. The binomial reflection identity then gives
\[
 (-1)^{n-1}R_a(-q)=\sum_{j=0}^{n-1}d_j\binom{q+j-1}{n-1}\quad(q\geq1).
 \tag{9}
\]
At \(q=1\) only \(d_{n-1}\) can contribute, at \(q=2\) the first possible term is \(d_{n-2}\), and so on. The vanishing for \(1\leq q<b\) therefore forces \(d_j=0\) for \(j>n-b=a\). For \(b=1\), this follows already from the degree bound \(n-1=a\). This proves (7), and is also consistent with the polynomial factor in [7, Theorem 5.9]. Equations (6)--(7) prove the tail identity in (2).

## 3. A uniform lower bound on the small dilations

Fix \(1\leq j\leq A+1\). Condition (1) implies
\[
 j\leq\frac{n^{2/3}}6,\qquad
 \frac{3j}{n}\leq\frac1{16},\qquad
 \frac{A+2j}{n}\leq\frac{3(A+1)}n\leq\frac1{16}.
 \tag{10}
\]
Consider a uniformly random weak composition \((x_1,\ldots,x_n)\) of \(R=3j\) into \(n\) parts. Let
\[
 F_j=\binom{n+3j-1}{3j},
\]
the total number of these compositions, with \(F_0=1\). To belong to \(jP(M)\), the composition must satisfy \(x_i\leq j\) for every \(i\), and \(x(L)\leq2j\) for every line of size at least three.

First, the probability of \(x_i\geq j+1\) equals \(F_j^{-1}\binom{n+2j-2}{2j-1}\), by subtracting \(j+1\) from that part. By writing it as a product of \(j+1\) ratios, it is at most \((3j/n)^{j+1}\). The union bound for the coordinate violations is therefore
\[
 n(3j/n)^{j+1}=3j(3j/n)^j
 \leq 3j/16^j\leq 3/16.
 \tag{11}
\]
The last inequality follows from \(j/16^{j-1}\leq1\) for integers \(j\geq1\).

For a given line \(L\) of size \(a\geq3\), put \(S=x(L)\) and \(r=2j+1\). Use the rising factorial \(u^{\overline r}=u(u+1)\cdots(u+r-1)\). The factorial moment of \(S\) is
\[
 \mathbb{E}\binom{S}{r}
 =\binom{R}{r}\frac{a^{\overline r}}{n^{\overline r}}.
 \tag{12}
\]
For completeness, the number of compositions with a given sum \(S=s\) is \(\binom{s+a-1}{a-1}\binom{R-s+n-a-1}{n-a-1}\). The identity
\[
 \binom{s+a-1}{a-1}\binom{s}{r}
 =\binom{a+r-1}{r}\binom{s+a-1}{a+r-1}
\]
and convolution of the generating functions for the two groups show that the sum of \(\binom{S}{r}\) over the compositions is \(\binom{a+r-1}{r}\binom{n+R-1}{R-r}\). Dividing by \(F_j=\binom{n+R-1}{R}\) gives (12).

For \(S\geq r\) we have \(\binom{S}{r}\geq1\), so (12) bounds the probability of a line violation. By the unique line through two distinct elements, the sum of \(a(a-1)\) over the lines of size at least three is at most \(n(n-1)\). Since \(a\geq3\) implies \(a(a+1)\leq2a(a-1)\), and each of the remaining \(r-2\) factors of \(a^{\overline r}\) is at most \(A+r-1=A+2j\), we have
\[
 \sum_{L:\,|L|\geq3}\frac{|L|^{\overline r}}{n^{\overline r}}
 \leq 2\left(\frac{A+2j}{n}\right)^{r-2}.
\]
Here we used \(n^{\overline r}\geq n(n-1)n^{r-2}\). Combining with (12), the probability of violating any line constraint is at most
\[
 2\binom{3j}{2j+1}\left(\frac{A+2j}{n}\right)^{2j-1}.
 \tag{13}
\]
For \(j=1\), this is at most \(2/16=1/8\). For \(j\geq2\), use \(\binom{3j}{2j+1}\leq2^{3j}\) and (10) to bound it by \(32\cdot32^{-j}\leq1/32\). In particular the bound \(1/8\) holds for all \(j\) in question. No independence assumption is used in either union bound.

Subtracting the bounds (11) and (13) from one, we obtain
\[
 L_M(j)\geq\left(1-\frac3{16}-\frac18\right)F_j
 =\frac{11}{16}F_j.
 \tag{14}
\]
For every nonnegative \(q\), we also have \(L_M(q)\leq F_q\), because the constraints merely restrict the weak compositions.

## 4. The strict increasing prefix and unimodality

Since the matroid is connected, the numerator relation uses the factor \((1-z)^n\). Thus
\[
 h_j=\sum_{p=0}^j(-1)^p\binom{n}{p}L_M(j-p).
 \tag{15}
\]
For \(1\leq p\leq j\), the ratio of the weak-composition counts satisfies
\[
 \frac{F_{j-p}}{F_j}
 =\prod_{t=3(j-p)+1}^{3j}\frac{t}{n+t-1}
 \leq (3j/n)^{3p}.
\]
Using \(\binom{n}{p}\leq n^p/p!\), we consequently have
\[
 \frac1{F_j}\sum_{p=1}^j\binom{n}{p}L_M(j-p)
 \leq \sum_{p\geq1}\frac{\lambda^p}{p!}
 \leq \frac17,\qquad
 \lambda=\frac{(3j)^3}{n^2}\leq\frac18.
 \tag{16}
\]
The last inequality follows by comparison to the geometric series with ratio \(1/8\). Together (14)--(16) give
\[
 h_j\geq\left(\frac{11}{16}-\frac17\right)F_j
 =\frac{61}{112}F_j>\frac12 F_j.
 \tag{17}
\]
On the other hand, the nonnegativity of the Ehrhart numerator coefficients (Stanley's theorem) and the denominator expansion show that \(h_{j-1}\leq L_M(j-1)\), since the coefficient multiplying \(h_{j-1}\) in \(L_M(j-1)\) is one. Thus
\[
 h_{j-1}\leq F_{j-1}\leq (3j/n)^3 F_j\leq F_j/16^3<h_j.
\]
This proves the strict prefix through \(A+1\).

By (6)--(7), the coefficients from index \(A+1\) onward agree with those of the uniform rank-three matroid. They are a terminal segment of a unimodal sequence by [5, Theorem I] (alternatively, the rank-three statement in [5, Theorem II and Corollary III]). Such a terminal segment is unimodal, and attaching a strictly increasing prefix ending at its first coefficient preserves unimodality. This completes the proof of Theorem 1.

## 5. Exact finite regression

The accompanying standard-library Python checker uses exact integer and rational arithmetic. It verifies the cap-count formula by direct enumeration of weak compositions on small ground sets; computes the correction numerators and checks (9) against independent relative-interior counts, including \(b=1\); and checks the factorial-moment identity (12) by direct summation. It also checks selected small rank-three paving examples using explicit bases and lattice-point enumeration. Finally it tests the explicit threshold and inequalities on several concrete nonsparse paving examples with \(n\geq512\) whose specified large lines are disjoint, using the uniform numerator formula [5, (2.2)] and the exact cap correction. These finite regressions are not part of the proof of the general growing-size class.

## References

[1] J. A. De Loera, D. C. Haws and M. Köppe, *Ehrhart polynomials of matroid polytopes and polymatroids*, Discrete & Computational Geometry 42 (2009), 670--702. DOI: [10.1007/s00454-008-9080-z](https://doi.org/10.1007/s00454-008-9080-z). Conjecture 2(A); [author draft](https://www.math.ucdavis.edu/~deloera/researchsummary/Matroidpolys.pdf), p. 3.

[2] L. Ferroni, *Matroids are not Ehrhart positive*, Advances in Mathematics 402 (2022), 108337. DOI: [10.1016/j.aim.2022.108337](https://doi.org/10.1016/j.aim.2022.108337). Theorem 1.7.

[3] L. Ferroni, *On the Ehrhart polynomial of minimal matroids*, Discrete & Computational Geometry 68 (2022), 255--273. DOI: [10.1007/s00454-021-00313-4](https://doi.org/10.1007/s00454-021-00313-4). Conjecture 1.3.

[4] H. Fu, *Real-rootedness and ultra log-concavity of rank-two matroid Ehrhart \(h^*\)-polynomials*, [arXiv:2609.37439v3](https://arxiv.org/abs/2609.37439v3), December 28, 2026. Theorems 1.1 and 1.2.

[5] K. A. Adiprasito and M. Zhang, *Unimodality of the hypersimplex*, [arXiv:2612.39016v1](https://arxiv.org/abs/2612.39016v1), December 23, 2026. Theorems I and II, Corollary III, equation (2.2).

[6] L. Eriksson, *Unconditional Real-Rootedness of Ehrhart \(h^*\)-Polynomials for Higher Hypersimplices Delta_{3,n}, Delta_{4,n}, Delta_{5,n} and Rank-k Sparse Paving Matroids*, [AIRR record ARR-2026-74QH2Q65AJ8JKS0W v1](https://airr.science/papers/ARR-2026-74QH2Q65AJ8JKS0W/versions/v1/), November 29, 2026. The public abstract reports the stated sparse-paving results; it is not external peer review.

[7] D. Hanely, J. L. Martin, D. McGinnis, D. Miyata, G. D. Nasr, A. R. Vindas-Meléndez and M. Yin, *Ehrhart theory of paving and panhandle matroids*, Advances in Geometry 23 (2023), 501--526. DOI: [10.1515/advgeom-2023-0020](https://doi.org/10.1515/advgeom-2023-0020); [arXiv:2201.12442v3](https://arxiv.org/abs/2201.12442v3), Theorems 5.9 and 5.11, Proposition 5.10.

[8] L. Ferroni and B. Schröter, *Valuative invariants for large classes of matroids*, Journal of the London Mathematical Society 110 (2024), e12984. DOI: [10.1112/jlms.12984](https://doi.org/10.1112/jlms.12984). Theorem 5.3.
