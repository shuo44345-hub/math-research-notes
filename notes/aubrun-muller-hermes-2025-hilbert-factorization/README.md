---
title: "The real Hilbert space factorization property forces a Hilbert space"
date: "2027-01-02"
---

# Abstract

Aubrun and Müller-Hermes conjectured that a pair of real Banach spaces has the Hilbert space factorization property if and only if at least one of the two spaces is Hilbert. They reduced this to an ellipse-sandwich problem for centrally symmetric planar convex bodies. We prove the planar statement without a boundary regularity assumption. Normalize the bodies separately by their extremal centered ellipses. On the circle of rank-one projectors in the trace-one plane, rotate one contact set so that a gap of it interlaces a gap of the other. The two crossing chords give a common convex combination of contact projectors that cannot be a combination of common contacts. An infinitesimal linear perturbation then preserves containment but makes any intermediate ellipse impossible. We give the reduction to arbitrary real Banach spaces, including the factorization infimum, and an exact rational illustration. This establishes Conjectures 5.5 and 5.2 of [1] in their intended real, origin-symmetric setting.

# 1. Statement and previous results

For real Banach spaces \(X,Y\), the Hilbert space factorization norm of a bounded linear operator \(T:X\to Y\) is
\[
 \gamma_2(T)=\inf\{\|A\|\|B\|: T=BA,\ A:X\to H,\ B:H\to Y,\ H\text{ a real Hilbert space}\},
\]
with value \(+\infty\) if there is no such factorization. Always \(\gamma_2(T)\geq\|T\|\). The pair \((X,Y)\) has the **Hilbert space factorization property** (HFP) when equality holds for every bounded linear \(T:X\to Y\).

Aubrun and Müller-Hermes [1], Conjecture 5.2, ask whether HFP for real Banach spaces is equivalent to one of the spaces being a Hilbert space (with its given norm). Their Proposition 5.4 establishes heredity under taking a quotient of the domain and a subspace of the codomain. They reduce the conjecture to the following planar formulation (Conjecture 5.5):

**Planar theorem.** Let \(K,L\subset\mathbb R^2\) be origin-symmetric convex bodies, meaning compact convex sets with nonempty interior and \(K=-K,\ L=-L\). If every linear map \(T\) with \(TK\subset L\) admits an ellipse \(E\) with \(TK\subset E\subset L\), then \(K\) or \(L\) is an ellipse.

We use origin symmetry, as appropriate for the unit balls in the stated equivalence in [1]; arbitrary translated pairs with respect to a fixed origin are not the assertion here. An ellipse is a filled ellipse. In our obstruction \(T\) is invertible, so any intermediate ellipse necessarily has positive area.

The following related results are already known. In [2, Proposition 5.3], a disjoint-contact criterion for the nuclear tensorization property (NTP) detects a failure when the John contacts of the source can be placed away from the Löwner contacts of the target in their common ellipsoid coordinates. By the duality in [1, Section 5.2], the NTP for finite-dimensional pairs is the HFP with source and target reversed. In particular the older criterion covers many pairs with finitely many contacts. The real \(\ell_p\)-pairs and a real square space paired with an arbitrary non-Euclidean space are covered by [2, Propositions 5.4 and 5.6]. The later [1, Proposition 5.3] also excludes all pairs of non-strictly convex real spaces. These special cases are earlier results, not claims of novelty here. The pair of complex spaces in [1, Proposition 5.1] is a nontrivial complex HFP pair; the following result is specifically real. The related Lorentz-cone factorization property studied in [3] concerns positive maps and direct sums of Lorentz cones, and is not the assertion proved here.

Our central additional point is to use an *intersection of convex hulls of contact projectors*, rather than requiring disjoint contact sets.

# 2. Normalization and a perturbation lemma

Let \(D=\{x\in\mathbb R^2:|x|\leq 1\}\), where \(|\cdot|\) is the usual Euclidean norm, and write \(S^1=\partial D\). The support function of a compact convex set \(C\) is \(h_C(u)=\max_{x\in C}\langle u,x\rangle\). We use the elementary facts
\[
 C_1\subset C_2\ \Longleftrightarrow\ h_{C_1}(u)\leq h_{C_2}(u)\text{ for every }u\in S^1,\qquad
 h_{TC}(u)=h_C(T^{\mathsf T}u).
\]
For completeness, the first equivalence follows from separation of a point from a closed convex set, and the second follows by maximizing the scalar product. The support function is Lipschitz on \(\mathbb R^2\): if \(C\subset RD\), then \(|h_C(v)-h_C(w)|\leq R|v-w|\).

An ellipse with center \(c\) has support function \(h_E(u)=\langle c,u\rangle+\sqrt{u^{\mathsf T}P u}\) for a positive-definite real symmetric matrix \(P\). If \(TK\subset E\subset L\) and \(K,L\) are origin-symmetric, then reflection gives \(TK\subset -E\subset L\); taking Minkowski averages gives \(TK\subset(E+(-E))/2=P^{1/2}D\subset L\). Thus one may assume an intermediate ellipse centered at the origin.

The property of admitting an intermediate ellipse for every containment is unchanged by independent invertible linear changes of each body: for invertible \(U,V\), an operator from \(UK\) into \(VL\) corresponds to \(V^{-1}TU\) from \(K\) into \(L\), and one transports any ellipse by \(V\).

Choose a centered minimum-area ellipse enclosing \(K\), and a centered maximum-area ellipse contained in \(L\). Their existence follows directly from compactness. In fact, if \(rD\subset C\subset RD\) for \(0<r\leq R\), a centered enclosing ellipse \(P^{1/2}D\) satisfies \(P\geq r^2 I\) in positive-semidefinite order, and for minimizing area it is enough to require \(\det P\leq R^4\). Consequently the eigenvalues are bounded above as well as away from zero. The enclosure condition is closed by support functions; minimizing the continuous area \(\pi\sqrt{\det P}\) on this compact class gives an extremum. For the inscribed ellipse use \(P\leq R^2 I\) and \(\det P\geq r^4\) instead. These are the usual centered Löwner and John extremal ellipses; only their extremality and existence are needed here.

Make the separate invertible changes that send these two ellipses to \(D\). We retain the notation \(K,L\) for the normalized bodies, so
\[
 K\subset D\subset L.
\]
Define their projective contact sets, using the unit-vector representatives,
\[
 \mathcal{A}=\{u\in S^1:h_K(u)=1\},\qquad
 \mathcal{B}=\{u\in S^1:h_L(u)=1\}.
\]
The sets are compact and antipodally invariant. Since \(K\subset D\), the condition \(h_K(a)=1\) is equivalent to \(a\in K\cap S^1\), by equality in Cauchy--Schwarz. The definition of \(\mathcal{B}\) is in terms of the support of the circumscribed body \(L\), not merely membership in \(L\). If \(K\) and \(L\) are not ellipses, then neither contact set fills \(S^1\), since all the supports equal to 1 would characterize \(D\).

**Lemma 1 (small admissible perturbation).** Suppose \(C\subset D\subset F\) are origin-symmetric convex bodies. Let \(M\) be a real symmetric \(2\times2\) matrix such that \(u^{\mathsf T}Mu<0\) whenever \(h_C(u)=h_F(u)=1\), \(u\in S^1\). If the set of such common contacts is empty, this condition is vacuous. For all sufficiently small \(\varepsilon>0\), the invertible map \(S=I+\varepsilon M\) satisfies \(SC\subset F\).

*Proof.* If the common set is nonempty, compactness and continuity give an open neighborhood of it in \(S^1\) and a constant \(\eta>0\) on which \(u^{\mathsf T}Mu\leq-\eta\). In this neighborhood
\[
 |S^{\mathsf T}u|^2=1+2\varepsilon u^{\mathsf T}Mu+\varepsilon^2|Mu|^2<1
\]
for sufficiently small positive \(\varepsilon\), uniformly in \(u\). It follows there that \(h_{SC}(u)\leq |S^{\mathsf T}u|<1\leq h_F(u)\). On the compact complement of the neighborhood, \(h_F-h_C\) is strictly positive, because \(h_C\leq1\leq h_F\) and equality would be a common contact. The Lipschitz bound for \(h_C\) gives \(h_C(S^{\mathsf T}u)-h_C(u)=O(\varepsilon)\) uniformly on the sphere, so the inequalities persist there as well. If the common set is empty, the compact-complement argument applies to all directions. Invertibility holds for sufficiently small \(\varepsilon\). \(\square\)

**Lemma 2.** Each of \(\mathcal{A},\mathcal{B}\) contains at least two distinct directions modulo sign.

*Proof.* Suppose \(\mathcal{A}\) were empty or only \(\{a,-a\}\). In the empty case take \(M=I\); otherwise take \(M\) with eigenvalue \(-1\) along \(a\) and \(2\) perpendicular to \(a\). Then \(\operatorname{tr}M>0\), and Lemma 1 applied to \(C=K,F=D\) ensures \(SK\subset D\) for all sufficiently small positive \(\varepsilon\). Since \(\det(I+\varepsilon M)=1+\varepsilon\operatorname{tr}M+\varepsilon^2\det M>1\), the ellipse \(S^{-1}D\) encloses \(K\) and has smaller area than \(D\), a contradiction. The same argument when \(\mathcal{B}\) is empty or a single pair, using \(C=D,F=L\), produces an inscribed ellipse \(SD\) of larger area than \(D\). \(\square\)

# 3. Interlacing two gaps of contact projectors

For each unit vector \(u\), let \(P_u=uu^{\mathsf T}\). This depends only on the direction modulo sign. All such matrices lie on a circle in the affine plane of symmetric \(2\times2\) matrices of trace one. Indeed under the affine coordinates
\[
 \Phi(P)=(P_{11}-P_{22},\,2P_{12}),
 \qquad
 \Phi(P_{(\cos\theta,\sin\theta)})=(\cos(2\theta),\sin(2\theta)).
\]
The matrix \(P_{(\cos\theta,\sin\theta)}\) has eigenvalues 0 and 1. Rotation of the body by an angle \(\theta\) adds \(2\theta\) in this circle; no rotation is lost by using projective directions.

Put \(A=\{P_a:a\in\mathcal{A}\}\) and \(B=\{P_b:b\in\mathcal{B}\}\). Assume henceforth that both bodies are not ellipses. By Lemma 2, each of \(A,B\) is a proper closed subset of the circle containing at least two different points. It therefore has a nonempty complementary open arc with distinct endpoints in the set. Choose one such gap from each set. We may rotate \(K\), without losing \(K\subset D\) or changing its extremal-ellipse property, to make the endpoints of these two gaps strictly interlace. To see this in circle coordinates, if the two gap lengths are \(a,b\in(0,2\pi)\), place the endpoints of the first at \(0,a\) and of the second at \(v,v+b\), where
\[
 \max(0,a-b)<v<\min(a,2\pi-b).
\]
This interval is nonempty: both \(a\) and \(2\pi-b\) are positive, and \(a-b<a,\ a-b<2\pi-b\). Hence \(0<v<a<v+b<2\pi\). Only relative rotation is involved, so this arrangement can be achieved by rotating \(K\) and then choosing circle coordinates with first endpoint 0. We replace \(K,\mathcal{A},A\) by their rotated versions.

Let \(Q\) be the crossing point of the two closed chords of the gaps, considered in the affine trace-one plane. Distinct endpoints in alternating order on a circle give a strictly convex quadrilateral; its diagonals cross once, strictly in the interior of both. Thus \(Q\in\operatorname{conv}(A)\cap\operatorname{conv}(B)\). More explicitly there are positive coefficients summing to 1 representing \(Q\) using the two endpoints of either chord. It is not a point of the rank-one circle.

For each gap chord, its line supports the convex hull of the corresponding contact set. The contact set has no point on its open gap and all its other points are on the complementary circular arc, which is on one side of the chord. Let \(\ell_A,\ell_B\) be affine functions on the plane that vanish on the respective chord lines and are nonpositive on \(A,B\), respectively. In particular, \(\ell_A(Q)=\ell_B(Q)=0\), and
\[
 \ell_A(P)+\ell_B(P)<0\qquad(P\in A\cap B).
\]
In fact, if both terms vanished, \(P\) would belong to the intersection of the two distinct lines, which is \(Q\), not a circle point. If \(A\cap B\) is nonempty, its compactness permits adding a small constant \(\delta>0\) so that the affine functional
\[
 \ell=\ell_A+\ell_B+\delta
\]
is strictly negative on \(A\cap B\) but positive at \(Q\). If \(A\cap B\) is empty, take \(\ell=1\) on the plane.

Every affine functional on the trace-one plane has the form \(\ell(P)=\operatorname{tr}(MP)\) for a real symmetric matrix \(M\): this follows immediately from the above affine coordinates and \(\operatorname{tr}P=1\). We obtain
\[
 \operatorname{tr}(MQ)>0,\qquad u^{\mathsf T}Mu<0\quad(u\in\mathcal{A}\cap\mathcal{B}).
\]
Equivalently, the special common convex combination \(Q\) need not be a combination of common contact points. The displayed strict inequalities, not disjointness of the original sets, are what we use.

# 4. The planar obstruction

Choose \(S=I+\varepsilon M\) as in Lemma 1, with \(\varepsilon>0\) also sufficiently small that \(a^{\mathsf T}Sa>0\) for every unit \(a\). Then \(SK\subset L\). Suppose an ellipse lies between these two bodies. By the centering observation in Section 2, write it \(P^{1/2}D\), where \(P\) is positive definite symmetric.

For \(a\in\mathcal{A}\), we have \(a\in K\), so \(Sa\in SK\). The support-function inequality in direction \(a\) implies
\[
 a^{\mathsf T}P a
 \ \geq\ h_{SK}(a)^2
 \ \geq\ (a^{\mathsf T}Sa)^2
 \ = (1+\varepsilon a^{\mathsf T}Ma)^2
 \ \geq\ 1+2\varepsilon a^{\mathsf T}Ma.
\]
Squaring is legitimate because \(a^{\mathsf T}Sa>0\). On the other hand, for \(b\in\mathcal{B}\) the inclusion \(P^{1/2}D\subset L\) gives
\[
 b^{\mathsf T}P b\leq h_L(b)^2=1.
\]
Take the convex combination on the \(A\)-chord representing \(Q\) in the first inequalities, and that on the \(B\)-chord in the second. They give, respectively,
\[
 \operatorname{tr}(PQ)\ \geq\ 1+2\varepsilon\operatorname{tr}(MQ)>1,\qquad
 \operatorname{tr}(PQ)\ \leq\ 1,
\]
which is impossible.

Undo the independent linear normalizations and the rotation; the resulting invertible map sends the original \(K\) into the original \(L\) without an intermediate ellipse. This proves the planar theorem, the full assertion of [1, Conjecture 5.5], without assumptions of smoothness, strict convexity or finiteness of either contact set. \(\square\)

# 5. Real Banach spaces and the factorization infimum

**Theorem.** A pair of real Banach spaces \((X,Y)\) has the Hilbert space factorization property if and only if at least one of \(X\) and \(Y\), with its original norm, is a Hilbert space.

*Proof.* If one space is Hilbert, factor through that space by using the identity and \(T\), which gives \(\gamma_2(T)=\|T\|\). This includes the zero and one-dimensional real cases.

For the converse, first consider two-dimensional real spaces \(G,E\) that are not Euclidean. Apply the planar theorem to their unit balls \(K,L\) to obtain an invertible \(T:G\to E\) with \(TK\subset L\) but with no intermediate ellipse, so \(\|T\|\leq1\).

If \(\gamma_2(T)\leq1\), for each positive integer \(j\) take a factorization \(T=B_jA_j\) through a real Hilbert space with \(\|A_j\|\|B_j\|\leq1+1/j\), and rescale its factors so that \(\|A_j\|=1\) and \(\|B_j\|\leq1+1/j\). The map \(A_j\) is injective and its range is a two-dimensional Hilbert space. The restriction of \(B_j\) to this range is an isomorphism onto \(E\), as \(T\) is invertible. Hence the image under \(B_j\) of the Hilbert unit ball of \(A_j(G)\) is a centered ellipse \(P_j^{1/2}D\) in planar coordinates for \(E\), with
\[
 TK\subset P_j^{1/2}D\subset (1+1/j)L.
\]
The fixed body \(TK\) contains \(rD\) for some \(r>0\), and \(L\subset RD\) for some finite \(R\). Thus \(r^2I\leq P_j\leq(1+1/j)^2R^2 I\). Passing to a subsequence in the finite-dimensional space of symmetric matrices, \(P_j\) converges to a positive-definite matrix \(P\); support-function continuity implies \(TK\subset P^{1/2}D\subset L\), a contradiction. This explicitly handles the possibility that the factorization infimum is not achieved. We conclude \(\gamma_2(T)>1\geq\|T\|\), so the pair \((G,E)\) does not have HFP.

To pass to arbitrary real Banach spaces we use the quotient/subspace heredity of [1, Proposition 5.4]. Here is the short argument for the needed case. For a closed subspace \(F\subset X\), a closed subspace \(E\subset Y\), a bounded \(T:X/F\to E\), the quotient map \(q:X\to X/F\) and the inclusion \(j:E\hookrightarrow Y\), one has
\[
 \gamma_2(jTq)=\gamma_2(T),\qquad \|jTq\|=\|T\|.
\]
The inequality in one direction follows by composing a factorization with \(q,j\), both contractions. Conversely suppose \(jTq=BA\) factors through \(H\). Replace \(H\) by \(H_0=\overline{A(X)}\); \(B(H_0)\subset j(E)\) by continuity and closedness. The subspace \(H_F=\overline{A(F)}\subset H_0\) lies in the kernel of \(B\). Orthogonal projection onto \(H_F^\perp\) within \(H_0\) makes \(A\) descend to a map on \(X/F\) with norm at most \(\|A\|\); restricting \(B\) to this orthogonal complement and identifying \(j(E)\) with \(E\) gives the other factor with norm at most \(\|B\|\). The original map \(T\) factors in this way. Taking the infimum gives the other inequality, including the case of infinite factorization norm. The equality of operator norms follows from the definition of the quotient norm and isometric inclusion. Thus HFP of \((X,Y)\) implies HFP of \((X/F,E)\).

If \(Y\) is not Hilbert, by the parallelogram characterization [4] there is a non-Euclidean two-dimensional subspace \(E\subset Y\). If \(X\) is not Hilbert, then \(X^*\) is not Hilbert: otherwise \(X^{**}\) would be Hilbert and its canonical isometric copy of the complete space \(X\) would be a closed Hilbert subspace. Choose a non-Euclidean two-dimensional subspace \(U\subset X^*\). Let \(F=\bigcap_{\phi\in U}\ker\phi\). It is closed, and \(X/F\) has dimension two: the two independent defining linear functionals give a map onto \(\mathbb R^2\) with kernel \(F\). The natural identification of \((X/F)^*\) with the annihilator of \(F\) identifies it isometrically with \(U\). Therefore \(X/F\) is non-Euclidean, since the dual of a Euclidean space is Euclidean. By the planar result the pair \((X/F,E)\) lacks HFP; heredity now rules out HFP for \((X,Y)\). \(\square\)

This establishes the full real assertion of [1, Conjecture 5.2], not merely its planar special case. In finite dimensions, the trace duality and identification of the tensor-power limit with the 2-dominated norm in [1] also give the corresponding real NTP classification. We make no assertion about the full complex case or Lorentz-cone factorization.

# 6. An exact rational illustration

Consider the strictly convex body and hexagon
\[
 K=D\cap\{(x,y):2x^2+y^2\leq 41/25\},
 \qquad
 L=\{(x,y): |x|\leq1,\ |y|\leq1,\ |(3x+4y)/5|\leq1\}.
\]
Both are nonellipses: \(K\) is a proper subset of \(D\) whose boundary includes an open circular arc, so if \(K\) were an ellipse, its defining centered quadratic form would equal 1 on that arc and would necessarily be the identity form; \(L\) has line segments on its boundary. The intersection of the two strictly convex ellipsoid disks defining \(K\) is strictly convex (the open segment between any two distinct points lies in both interiors). The three pairs of normals of the defining inequalities for \(L\) are genuinely supporting, since the unit normal to each facet has scalar product of absolute value strictly less than 1 with each other normal.

For \(K\) the two orthogonal directions \((1,1)/\sqrt2,(1,-1)/\sqrt2\) are contacts with \(D\), so any centered enclosing ellipse has inverse shape matrix with trace at most 2 in this orthonormal basis and hence determinant at most 1. Its area is therefore at least \(\pi\). For \(L\), the two coordinate normals impose diagonal entries at most 1 on any inscribed centered ellipse shape matrix, so its determinant is at most 1 and its area at most \(\pi\). Thus the normalizations in Section 2 already hold. Modulo sign the \(K\)-contacts are exactly the directions with \(|x|\leq4/5\), and their complement is one open projective arc of length \(2\arccos(4/5)<\pi/2\). Because \(L\) has both orthogonal coordinate contact normals, their contact set cannot lie inside that single gap under any relative rotation. This example is not covered by the older disjoint-contact criterion or the both-non-strictly-convex criterion.

Take the rational map
\[
 S=\begin{pmatrix}21/20&0\\0&19/20\end{pmatrix}.
\]
For \((x,y)\in K\),
\[
 |(S(x,y))_1|^2\leq(21/20)^2(41/50)=18081/20000<1,\qquad
 |(S(x,y))_2|\leq19/20.
\]
With \(n=(3/5,4/5)\), the remaining support bound follows from \(K\subset D\):
\[
 |\langle n,S(x,y)\rangle|^2\leq|S^{\mathsf T}n|^2=9745/10000<1 .
\]
Hence \(SK\subset L\). Let \(a_\pm=(4/5,\pm3/5)\) and \(e=(1,0)\). They give an exact equality of convex combinations
\[
 Q=\frac{25}{32}P_{a_+}+\frac{7}{32}P_{a_-}
   =\frac{7}{16}P_e+\frac{9}{16}P_n
   =\begin{pmatrix}16/25&27/100\\27/100&9/25\end{pmatrix}.
\]
The two \(a_\pm\) are contacts of \(K\), and \(a_\pm^{\mathsf T}Sa_\pm=507/500\). The two \(e,n\) have \(h_L=1\). If there were an intermediate centered ellipse of shape \(P\), the first combination would imply \(\operatorname{tr}(PQ)\geq(507/500)^2>1\), whereas the second implies \(\operatorname{tr}(PQ)\leq1\).

This concrete certificate illustrates why a common-contact condition alone is not sufficient. The accompanying verifier checks all rational identities and inequalities in this certificate and also checks exact crossing and strict affine separation for finite families of interlacing chord endpoints on a rational unit circle. These are finite illustrations of the geometry, not an algorithmic or numerical substitute for the general proof.

# References

[1] Guillaume Aubrun and Alexander Müller-Hermes, *Limit formulas for norms of tensor power operators*, Journal of Functional Analysis **289** (10), 111113 (2025). [DOI](https://doi.org/10.1016/j.jfa.2025.111113); [arXiv:2410.23063v1](https://arxiv.org/abs/2410.23063v1), Section 5.2, Propositions 5.1, 5.3, 5.4 and Conjectures 5.2, 5.5.

[2] Guillaume Aubrun and Alexander Müller-Hermes, *Asymptotic Tensor Powers of Banach Spaces*, Annales de l'Institut Fourier **76** (3), 1341--1368 (2026), first arXiv version 2021. [DOI](https://doi.org/10.5802/aif.3736); [arXiv:2110.12828v1](https://arxiv.org/abs/2110.12828v1), Section 5.2, Propositions 5.3--5.6.

[3] Guillaume Aubrun, Francesca La Piana, and Alexander Müller-Hermes, *Factorization through Lorentz cones* (2026), [arXiv:2606.27825v1](https://arxiv.org/abs/2606.27825v1).

[4] Pascual Jordan and John von Neumann, *On inner products in linear, metric spaces*, Annals of Mathematics (2) **36** (3), 719--723 (1935). [DOI](https://doi.org/10.2307/1968653).

---

This is an AI-assisted research note with independent internal mathematical review and reproducible exact arithmetic illustrations. It is not externally peer-reviewed, and no claim of absolute priority is made.
