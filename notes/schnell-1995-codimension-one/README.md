---
title: "The codimension-one case of Schnell's successive-minima conjecture"
subtitle: "An application of the sharp flat-torus Cheeger theorem of Lai and Sun"
date: "2 January 2027"
---

## Abstract

We prove the codimension-one case of Schnell's 1995 conjecture relating the successive minima of a convex body with respect to an arbitrary lattice to its intrinsic volumes, in the form for not necessarily centrally symmetric bodies stated by Aliev and Henk in 2023. The result is an application of the sharp Cheeger inequality and rigidity for arbitrary flat tori proved in the recent preprint of Lai and Sun (arXiv:2612.49617v1, 31 December 2026). At the critical dilation corresponding to the last successive minimum, a parity character of the lattice makes the positive and negative parts of a signed periodization disjoint almost everywhere. The Cheeger inequality on the associated double cover yields the desired bound. The slab equality classification and directional variation exclude equality for a compact full-dimensional convex body. The higher-codimension cases of the conjecture are not addressed.

## 1. The conjecture and the result

Let \(K\subset\mathbb R^n\) be a convex body, meaning a compact convex set with nonempty interior, and let \(\Lambda\subset\mathbb R^n\) be a full-rank lattice. Put \(K_s=(K-K)/2\). Write \(\lambda_j(K_s,\Lambda)\) for its \(j\)-th successive minimum, the least \(t>0\) for which \(tK_s\cap\Lambda\) contains \(j\) linearly independent vectors. Let \(V_i(K)\) denote the \(i\)-th intrinsic volume, in the standard normalization in which \(V_n(K)=\operatorname{vol}_n(K)\) and \(V_{n-1}(K)=S(K)/2\), with \(S(K)=\mathcal H^{n-1}(\partial K)\) the Euclidean surface area. Let \(\det_i(\Lambda)\) be the smallest \(i\)-dimensional Euclidean covolume of a rank-\(i\) sublattice of \(\Lambda\) in its own span; \(\det_n(\Lambda)=\det(\Lambda)>0\).

Schnell [1, p. 234, Eq. (2)] proposed the inequality for origin-symmetric \(K\). Its extension to general \(K\) is explicitly stated by Aliev and Henk [2, p. 42, Conjecture 3.5]:

\[
 \left(\prod_{j=i+1}^n\lambda_j(K_s,\Lambda)\right)
 \operatorname{vol}_n(K)
 <
 2^{n-i} V_i(K)\,\frac{\det(\Lambda)}{\det_i(\Lambda)},
 \qquad 1\leq i\leq n-1.
 \tag{1}
\]

The strict inequality sign occurs in both statements. For the standard lattice, Henk [3] previously proved the corresponding intrinsic-volume bound in the symmetric case; see [1, Eq. (1)] and [2, Eq. (10)] for its formulation and the extension to \(K_s\) for arbitrary bodies. Schnell credits Wills [4] with the arbitrary-lattice inequality in the symmetric setting with an extra factor \(i!\) on the right, giving the \(i=1\) bound. Schnell [1, Theorem 1] established an inequality with the related lattice constant \(C_{n-i}(\Lambda)\) in place of \(\det(\Lambda)/\det_i(\Lambda)\), in general weaker than the desired constant; for rectangular lattices the two constants agree by his Proposition (b). We do not claim any of these earlier ranges as new. The case considered here is the last index \(i=n-1\), including arbitrary lattices in all dimensions.

**Theorem.** Let \(n\geq2\), \(K\) be a convex body in \(\mathbb R^n\), and \(\Lambda\) be a full-rank lattice. Set

\[
 \Lambda^*=\{\xi\in\mathbb R^n:\langle\xi,v\rangle\in\mathbb Z
                       \text{ for all }v\in\Lambda\},
 \qquad
 \alpha=\min_{\xi\in\Lambda^*\setminus\{0\}}|\xi|.
\]

Then

\[
 \boxed{\ \lambda_n(K_s,\Lambda)\operatorname{vol}_n(K)\,\alpha<S(K).\ }
 \tag{2}
\]

By the identity \(\det_{n-1}(\Lambda)=\det(\Lambda)\alpha\), this proves (1) at \(i=n-1\), with the stipulated strict inequality, also for general nonsymmetric \(K\).

The analytic input is the recent human-authored preprint [5] of Lai and Sun, *A sharp Buser inequality on closed manifolds with nonnegative Ricci curvature*, arXiv:2612.49617v1, dated 31 December 2026. In particular we use that work's Theorem 1.3, both the sharp Cheeger constant and its equality characterization. The argument below is a consequence of this cited theorem, not an independent proof of the flat-torus Cheeger theorem. We have checked the relevant argument in [5, Lemma 2.2, Theorem 2.1, Lemma 2.3, Lemmas 3.1 and 4.2, and the proof of Theorem 1.3]. The paper is a recent preprint; we do not claim it has undergone peer review.

## 2. Lattice preliminaries

First we establish two elementary lattice identities used in the proof. For a primitive nonzero \(q\in\Lambda^*\), meaning that \(\langle q,\Lambda\rangle=\mathbb Z\), let \(H=q^\perp\) and \(\Lambda_H=\Lambda\cap H\). Choose \(w\in\Lambda\) with \(\langle q,w\rangle=1\). Every lattice element decomposes uniquely into a vector in \(\Lambda_H\) and an integer multiple of \(w\). The lattice \(\Lambda_H\) has rank \(n-1\); taking one of its bases followed by \(w\) gives

\[
 \det(\Lambda)=\det(\Lambda_H)\frac1{|q|},
 \qquad
 \det(\Lambda_H)=|q|\det(\Lambda).
 \tag{3}
\]

Indeed the height of \(w\) above \(H\) is \(1/|q|\). Conversely, any rank-\((n-1)\) sublattice \(L\) spans a lattice hyperplane, the kernel of such a primitive \(q\). To see this, express its generators in an integer basis of \(\Lambda\): their rank-\((n-1)\) integer matrix has a nonzero rational vector in the left nullspace, which can be scaled to a primitive integer vector (integer coordinates of greatest common divisor \(1\)). This gives \(q\) after passing to the dual basis. The saturation \(\Lambda\cap\operatorname{span}_{\mathbb R}L\) contains \(L\) with finite index, so has no larger determinant. A shortest nonzero dual vector is primitive, since any proper integer divisor in the dual lattice would be shorter. Minimizing (3) proves

\[
 \det_{n-1}(\Lambda)=\det(\Lambda)\alpha.
 \tag{4}
\]

This is the usual complementary-lattice determinant identity in codimension one (compare [1, Eq. (9)] and its referenced determinant duality).

For primitive \(q\), define the index-two sublattice

\[
 \Gamma=\{v\in\Lambda:\langle q,v\rangle\in2\mathbb Z\}.
\]

Thus \(\Gamma=\Lambda_H+\mathbb Z(2w)\), \(\Lambda=\Gamma\sqcup(w+\Gamma)\), and the flat torus \(T=\mathbb R^n/\Gamma\) has volume \(2\det(\Lambda)\). Since \(2\Lambda\subset\Gamma\), every vector in \(\Gamma^*\) has its double in \(\Lambda^*\). In particular, for \(\beta=\lambda_1(B_2^n,\Gamma^*)\),

\[
 2\Gamma^*\subset\Lambda^*,\qquad
 \beta\geq\alpha/2.
 \tag{5}
\]

There is no assumption that \(q\) is shortest. It will instead be selected by the span of the lattice vectors at the last successive minimum.

## 3. A signed periodization at the critical minimum

Put \(\lambda=\lambda_n(K_s,\Lambda)>0\) and \(C=(\lambda/2)K\). The compact symmetric set \(C-C=\lambda K_s\) has the property

\[
 \dim\operatorname{span}_{\mathbb R}
       \bigl(\operatorname{int}(C-C)\cap\Lambda\bigr)\leq n-1.
 \tag{6}
\]

Otherwise \(n\) independent lattice vectors in its interior would all lie in \(tK_s\) for some common \(t<\lambda\), by continuity of the gauge of \(K_s\) and the finiteness of that selected list. This contradicts the definition of \(\lambda\). Choose a lattice hyperplane \(H\) containing the span in (6). Such a choice can always be made: the lattice vectors generating the span have integer coordinates in a lattice basis, so a nonzero rational linear functional vanishes on the span, and clearing denominators and dividing by the common divisor yields a primitive dual vector \(q\). Use the double cover \(\Gamma\) and \(w\) of Section 2 for this \(q\).

For almost every \(x\in\mathbb R^n\) define the signed integer-valued function

\[
 f(x)=\sum_{v\in\Lambda}(-1)^{\langle q,v\rangle}\boldsymbol 1_C(x-v).
 \tag{7}
\]

Because \(C\) is compact and \(\Lambda\) discrete, the sum is locally finite, is bounded on a fundamental domain, and defines a bounded integer-valued function on \(T\), by \(\Gamma\)-periodicity. Changing the summation index gives

\[
 f(x+w)=-f(x).
 \tag{8}
\]

We claim that positive-sign and negative-sign translates of \(C\) have disjoint interiors. Indeed, if \(x-v_1,x-v_2\in\operatorname{int}C\), then \(v_1-v_2\in\operatorname{int}(C-C)\); by (6) and the choice of \(q\), its pairing with \(q\) must be zero. The two translates cannot have opposite signs. The boundary of a convex body is Lebesgue-null, and the translates form a countable collection, so away from a null set the same assertion holds for all summands in (7). Hence the absolute value removes the signs:

\[
 |f(x)|=\sum_{v\in\Lambda}\boldsymbol 1_C(x-v)
       \quad\text{for almost every }x.
\]

Integrating over the torus with its Euclidean volume measure, each of the two \(\Gamma\)-cosets gives exactly \(\operatorname{vol}_n(C)\): this follows by unfolding the sum over a fundamental region for \(\Gamma\), whose translated copies partition Euclidean space up to null sets. Thus

\[
 \int_T |f|=2\operatorname{vol}_n(C).
 \tag{9}
\]

This reasoning works at the critical value \(\lambda\) itself: contact of closed translates on their boundaries does not affect (9). It also makes no symmetry assumption on \(K\).

A convex body has a finite-perimeter indicator, with distributional derivative of total variation equal to its surface area. Let \(|Df|(T)\) denote the total variation of the distributional derivative of \(f\) on \(T\). For a unit vector \(e\), \(|D_ef|(T)\) denotes the variation of its directional derivative in the constant torus direction \(e\). The finite-perimeter identity and the triangle inequality for the two periodizations give

\[
 \begin{split}
 |Df|(T)&\leq 2S(C),\\
 |D_ef|(T)&\leq2\int_{\partial C}|\langle e,\nu_C(x)\rangle|
                          \,d\mathcal H^{n-1}(x).
 \end{split}
 \tag{10}
\]

Here \(\nu_C\) is the outer unit normal defined almost everywhere on the boundary. To justify the periodization bound without boundary terms from the fundamental region, if \(\pi:\mathbb R^n\to T\) is the quotient and \(\varphi\) a smooth torus test vector field, then

\[
 \int_T\Big(\sum_{v\in\Gamma}\boldsymbol 1_C(x-v)\Big)
                          \operatorname{div}\varphi(x)\,dx
 =\int_C\operatorname{div}(\varphi\circ\pi)(x)\,dx.
\]

Integration by parts for the convex body gives the boundary integral. In particular the distributional derivative of the positive periodization is the pushforward of \(D\boldsymbol 1_C\), which has total variation no larger than \(S(C)\). The negative coset periodization is its translate, with the same bound. Testing scalar functions against a fixed directional derivative gives the second inequality in (10) in exactly the same way. This proves \(f\in BV(T)\). All finite-perimeter and variation assertions here are the standard ones, as in [6, Chapter 3].

## 4. The Cheeger estimate and strictness

For a flat torus \(T=\mathbb R^n/\Gamma\), let \(\operatorname{Per}_T(E)\) denote the perimeter of a finite-perimeter measurable set. The Cheeger constant is

\[
 h(T)=\inf_{0<|E|<|T|}
       \frac{\operatorname{Per}_T(E)}{\min\{|E|,|T|-|E|\}}.
\]

The cited theorem of Lai and Sun [5, Theorem 1.3] states precisely that

\[
 h(T)=4\min_{\xi\in\Gamma^*\setminus\{0\}}|\xi|=4\beta,
 \tag{11}
\]

and characterizes every minimizing set, up to null sets, as a half-volume slab

\[
 E=\{[x]\in T:\langle\xi,x\rangle\bmod1\in J\},
 \qquad
 \xi\in\Gamma^*,\quad |\xi|=\beta,
 \tag{12}
\]

where \(J\subset\mathbb R/\mathbb Z\) is an interval of length \(1/2\). In particular every minimizer has volume \(|T|/2\). We apply this exact statement to the index-two torus, not to an assumed rectangular torus. Its constants use the same unnormalized Euclidean measure and dual-lattice convention as Section 2.

Since \(f\) is bounded and integer-valued, for positive integers \(j\) define

\[
 E_j^+=\{f\geq j\},\qquad E_j^-=\{f\leq-j\}.
\]

Only finitely many of these sets have positive measure. By (8), translation by \(w\) interchanges \(E_j^+\) and \(E_j^-\); they are disjoint and have equal measure, hence each has measure at most \(|T|/2\). The coarea formula for BV functions and the elementary level-set decomposition of the \(L^1\)-norm yield

\[
 \begin{split}
 |Df|(T)&=\sum_{j\geq1}
               \bigl(\operatorname{Per}_T(E_j^+)
                      +\operatorname{Per}_T(E_j^-)\bigr),\\
 \int_T|f|&=\sum_{j\geq1}(|E_j^+|+|E_j^-|).
 \end{split}
 \tag{13}
\]

For the negative levels, the usual superlevel-set coarea formula applies by taking complements; perimeter is unchanged by that operation. All level perimeters in (13) are finite, since \(f\in BV(T)\) and each threshold between consecutive integer values has the same level set. Applying (11) to these levels gives

\[
 2S(C)\ \geq\ |Df|(T)\
 \geq 4\beta\int_T|f|
 = 8\beta\operatorname{vol}_n(C)\
 \geq 4\alpha\operatorname{vol}_n(C).
 \tag{14}
\]

In the last step we used (5). Since \(C=(\lambda/2)K\), its ratio of surface area to volume is \(2S(K)/(\lambda\operatorname{vol}_n(K))\). Thus (14) proves (2) with a non-strict inequality.

We now exclude equality. Suppose \(S(C)=2\alpha\operatorname{vol}_n(C)\). Since its volume is positive, every inequality in (14) is then an equality. Each nonnull positive or negative level of \(f\) must attain the Cheeger bound individually: all differences between the corresponding summands in (13) are nonnegative and their sum is zero. By (12), all such levels are half-volume slabs. There is at least one nonnull positive level, by (9) and (8). The positive levels are nested and have the same half-volume, so they coincide almost everywhere with one slab \(E\). The negative levels are their translates by \(w\), disjoint from the corresponding positive levels, and hence are almost everywhere the complement of \(E\). If \(m\geq1\) is the number of nonnull positive levels, the level representation of an integer-valued function shows

\[
 f=m(2\boldsymbol 1_E-1)\quad\text{almost everywhere on }T.
 \tag{15}
\]

Thus the vector measure \(Df\) has its direction parallel to the single unit vector \(e=\xi/|\xi|\) normal to the slab in (12). In this situation its variation equals that of its scalar directional derivative \(D_ef\), as can also be seen directly from the two smooth parallel boundary components. By (10) and equality in (14),

\[
 2S(C)=|Df|(T)=|D_ef|(T)
 \leq 2\int_{\partial C}|\langle e,\nu_C\rangle|\,d\mathcal H^{n-1}
 \leq 2S(C).
 \tag{16}
\]

The last inequality cannot be an equality. If it were, the unit normal \(\nu_C\) would be parallel to \(e\) almost everywhere on \(\partial C\). For any unit vector \(u\perp e\) (one exists because \(n\geq2\)), Cauchy's projection formula would then give

\[
 0=\frac12\int_{\partial C}|\langle u,\nu_C\rangle|
               \,d\mathcal H^{n-1}
   =\operatorname{vol}_{n-1}(P_{u^\perp}C).
\]

But \(C\) has nonempty interior, so its orthogonal projection onto any hyperplane has positive \((n-1)\)-dimensional volume. This contradiction proves \(S(C)>2\alpha\operatorname{vol}_n(C)\), equivalently (2), with the required strict sign. Finally (4) and \(2V_{n-1}(K)=S(K)\) give precisely (1) at \(i=n-1\). \(\square\)

## 5. Illustration and finite checks

The proof does not depend on computations. To illustrate the critical-scale argument, choose any invertible real matrix \(B\), and write \(\Lambda=B\mathbb Z^n\). Let

\[
 C=B([0,l_1]\times\cdots\times[0,l_{n-1}]\times[0,1]),
 \qquad l_i\in\mathbb Z_{\geq1}.
\]

Here \(K=C\) has \(K_s=(C-C)/2\) and \(\lambda_n(K_s,\Lambda)=2\), because its last basis-coordinate width in \(K_s\) is \(1\) and the \(n-1\) others are at least \(1\). More explicitly, \(K_s=B\prod_i[-l_i/2,l_i/2]\) with \(l_n=1\); below dilation \(2\) the last lattice coordinate must vanish, and dilation \(2\) contains every basis vector. Thus \(C\) is already the critical body in Section 3. Choose \(q=B^{-T}e_n\), where \(e_n\) denotes the last coordinate unit vector, and \(\Gamma=B\operatorname{diag}(1,\ldots,1,2)\mathbb Z^n\). Except on the translated boundary faces, the signed multiplicity in (7) is constant \(M=\prod_{i<n}l_i\) on one slab of this double cover and \(-M\) on the other, according to whether the last basis coordinate modulo \(2\) lies between \(0\) and \(1\) or between \(1\) and \(2\).

If \(D=|\det B|\) and \(q_i=B^{-T}e_i\), the elementary face area formula for a parallelotope gives

\[
 \operatorname{vol}_n(C)=DM,\qquad
 S(C)=2DM\sum_{i=1}^n |q_i|/l_i,\qquad l_n=1.
\]

The slab variation is \(4DM|q_n|<2S(C)\), since there are additional faces whose normals are not parallel to the slab normal. Thus even when the multiplicity itself is exactly a signed step function on two slabs, the strict inequality for the Euclidean body is preserved. The illustration applies equally to skew basis matrices; it is not a claimed new classification of parallelotopes or rectangular lattices.

The standalone Python verifier accompanying this note checks the determinant and dual-basis identities in (3)--(5) on a finite range of rational lattice bases, the coset/character identities and the pointwise signed count in the displayed parallelotope illustration, using exact rational arithmetic. The verification log is the actual output of that program. It is only a regression check of the discrete ingredients and illustration. The general BV estimates, the cited Cheeger theorem, and the strict inequality are mathematical statements, not established by finite experiments.

## 6. Scope and credits

The part of Schnell's conjecture proved here is the full codimension-one index for all lattices, including the nonsymmetric version posed in [2]. The result relies essentially on Lai and Sun's very recent sharp flat-torus Cheeger theorem and rigidity [5], whose proof is not reproduced or claimed as our contribution. The application is the signed lattice periodization at the critical last minimum and the strict directional-variation argument. In particular this is an explicitly attributed consequence of new analytic work, not an independent solution of the underlying isoperimetric problem. If [5] is revised, the exact analytic input needed here is its Theorem 1.3 as stated in (11)--(12).

The earlier standard-lattice results, \(i=1\) bound for symmetric bodies and results with freer lattice constants or for rectangular lattices are credited in Section 1. This note proves no further index \(2\leq i\leq n-2\) of (1). The lattice-point enumerator inequalities of Betke, Henk and Wills are different statements. In targeted searches of the mathematical literature and a bounded public-repository search we did not locate the signed-periodization application to Schnell's conjecture. This does not establish absolute priority or independent external peer review.

## References

[1] U. Schnell, "Successive minima, intrinsic volumes, and lattice determinants," *Discrete & Computational Geometry* **13** (1995), 233--239, [DOI:10.1007/BF02574040](https://doi.org/10.1007/BF02574040), [publisher PDF](https://link.springer.com/content/pdf/10.1007/BF02574040.pdf), p. 234, Eq. (2), Proposition and Theorem 1.

[2] I. Aliev and M. Henk, "Minkowski's successive minima in convex and discrete geometry," *Communications in Mathematics* **31** (2023), 35--59, [DOI:10.46298/cm.11155](https://doi.org/10.46298/cm.11155), [published PDF](https://cm.episciences.org/11331/pdf), p. 42, Conjecture 3.5.

[3] M. Henk, "Inequalities between successive minima and intrinsic volumes of a convex body," *Monatshefte für Mathematik* **110** (1990), 279--282. The specific result is recalled as Eq. (1) in [1] and Eq. (10) in [2].

[4] J. M. Wills, "Minkowski's successive minima and the zeros of a convexity-function," *Monatshefte für Mathematik* **109** (1990), 157--164. The \(i!\)-factor result and its credit to Wills are explicitly stated at p. 234 of [1].

[5] M. Lai and G. Sun, "A sharp Buser inequality on closed manifolds with nonnegative Ricci curvature," [arXiv:2612.49617v1](https://arxiv.org/abs/2612.49617v1), 31 December 2026, [full preprint](https://arxiv.org/html/2612.49617v1). Theorem 1.3; relevant proof ingredients in Sections 2--4. The analytic theorem including equality is used in its stated form.

[6] L. Ambrosio, N. Fusco and D. Pallara, *Functions of Bounded Variation and Free Discontinuity Problems*, Oxford University Press, 2000, [Chapter 3](https://doi.org/10.1093/oso/9780198502456.003.0003), standard finite-perimeter calculus and BV coarea formula.

[7] R. Schneider, *Convex Bodies: The Brunn--Minkowski Theory*, 2nd expanded edition, Cambridge University Press, 2014, [DOI:10.1017/CBO9781139003858](https://doi.org/10.1017/CBO9781139003858), standard intrinsic volumes and Cauchy projection formula.
