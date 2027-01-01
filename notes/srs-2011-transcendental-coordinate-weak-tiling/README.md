---
title: "Weak multiple tilings for transcendental shift radix parameters"
subtitle: "A partial resolution of Berthé–Siegel–Steiner–Surer–Thuswaldner, Conjecture 7.3 (2011)"
date: "2 January 2027"
---

## Abstract

Let \(\mathbf r\) be a reduced, contractive shift radix parameter in any dimension \(d\). We prove that if at least one coordinate of \(\mathbf r\) is transcendental over \(\mathbb Q\), its SRS tiles give a weak multiple tiling. In fact, points of minimum covering degree are dense. If the system also has the finiteness property, the multiple tiling is a weak \(1\)-tiling. This replaces the algebraic-independence hypothesis of the transcendental case in Berthé et al. [1, Theorem 4.6] by the strictly weaker condition of one transcendental coordinate, completing the transcendental-parameter portion of their Conjecture 7.3. The new step is to apply the classical torus density criterion to all lattice directions jointly: a single transcendental companion eigenvalue rules out every nontrivial integral character relation. A triangular congruence then gives an open set of one-sided, carry-free finite orbit phases, whose lattice preimage is relatively dense. The remaining geometric step is the published finite-neighborhood criterion. We make no assertion about the general weak \(1\)-tiling conjecture or the Lebesgue measure of tile boundaries.

## 1. Setting and earlier results

Fix \(d\geq1\). We regard \(\mathbf r=(r_0,\ldots,r_{d-1})\) as a row vector and lattice points as columns. Write \(e_d=(0,\ldots,0,1)^{\mathsf T}\). The companion matrix and shift radix map are

\[
M=\begin{pmatrix}
0&1&0&\cdots&0\\
0&0&1&\cdots&0\\
\vdots&\vdots&\ddots&\ddots&\vdots\\
0&0&\cdots&0&1\\
-r_0&-r_1&\cdots&-r_{d-2}&-r_{d-1}
\end{pmatrix},
\qquad
\tau(x)=Mx+e_d\{\mathbf r x\},
\tag{1}
\]

where \(\{u\}=u-\lfloor u\rfloor\). For \(d=1\), \(M=(-r_0)\). The map \(\tau\) takes \(\mathbb Z^d\) to \(\mathbb Z^d\). Its last coordinate is \(-\lfloor\mathbf r x\rfloor\).

We assume \(\rho(M)<1\) and \(r_0\ne0\), so \(M\) is contractive and invertible. These are respectively the interior-parameter and reduced-parameter conditions used in [1]. The characteristic polynomial is

\[
p(X)=X^d+r_{d-1}X^{d-1}+\cdots+r_1X+r_0.
\tag{2}
\]

The SRS tile with index \(x\in\mathbb Z^d\) is the Hausdorff limit

\[
T(x)=\lim_{j\longrightarrow\infty}M^j\tau^{-j}(x).
\]

The compactness of these tiles, the uniform bound of tiles around their indices, and their covering of \(\mathbb R^d\) are established in [1, Lemma 3.3, Theorem 3.5 and Proposition 3.7]. We use the indexed SRS collection of that paper (in particular its notion of exclusive points in Section 3.3). Let \(m\) be the minimum, over \(u\in\mathbb R^d\), of the number of tiles containing \(u\). The minimum is a positive integer since the cover is locally finite. An \(m\)-exclusive point is a point in exactly \(m\) tiles. Weak \(m\)-tiling, in [1, Definition 4.1], means that the covering degree is \(m\) and that the interiors of any \(m+1\) differently indexed tiles have empty common intersection. The finiteness property (F) means that every lattice orbit eventually reaches \(0\).

The conjecture at issue is [1, Conjecture 7.3], that a weak \(m\)-tiling exists for every reduced contractive parameter. The stronger Conjecture 7.4 asks for \(m=1\) in every case. Theorem 4.6 of that paper proves the weaker conjecture for rational parameters, for parameters with \((X-\beta)p(X)\in\mathbb Z[X]\) for some \(\beta>1\), and for parameters whose coordinates are algebraically independent over \(\mathbb Q\). It also proves density of \(m\)-exclusive points. Theorem 4.9 already treats dimension one, and Corollaries 4.7 and 4.8 give weak \(1\)-tiling consequences under the hypotheses of Theorem 4.6. The second case of Theorem 4.6 has algebraic coordinates, since the roots of \((X-\beta)p(X)\) are algebraic. Steiner and Thuswaldner [3, Theorem 5] established tilings for rational parameters arising from expanding irreducible integral polynomials. The later survey [2, Theorem 7.11] records a weak tiling result for all reduced contractive rational parameters. The survey [2, Theorems 7.9--7.12 and Conjectures 7.13--7.14] records the weak tiling results and the stronger question.

**Theorem 1.** If some coordinate of \(\mathbf r\) is transcendental over \(\mathbb Q\), then the \(m\)-exclusive points of its SRS tile collection are dense in \(\mathbb R^d\). The collection is consequently a weak \(m\)-tiling. If (F) holds, it is a weak \(1\)-tiling.

We prove the theorem without requiring the coordinates to be algebraically independent. The algebraic-irrational parameter regime outside the known cases is not settled here.

## 2. Joint linear phase density

For each integer \(n\geq1\), define a homomorphism into the real \(n\)-torus by

\[
\Phi_n:\mathbb Z^d\longrightarrow \mathbb T^n=\mathbb R^n/\mathbb Z^n,\qquad
\Phi_n(a)=\big(\mathbf r M^k a+\mathbb Z\big)_{k=0}^{n-1}.
\tag{3}
\]

**Lemma 2.** Under the transcendence hypothesis of Theorem 1, the image of \(\Phi_n\) is dense for every \(n\). If \(U\subset\mathbb T^n\) is nonempty and open, \(\Phi_n^{-1}(U)\) is relatively dense in \(\mathbb R^d\).

*Proof.* By (2) and the elementary symmetric expressions for its coefficients, at least one root \(\lambda\) of \(p\) is transcendental: otherwise all its roots, hence all the \(r_i\), would be algebraic. Over \(\mathbb C\), take the right eigenvector

\[
v=(1,\lambda,\ldots,\lambda^{d-1})^{\mathsf T},\qquad
Mv=\lambda v,\qquad
\mathbf r v=-\lambda^d.
\tag{4}
\]

These identities hold even if \(\lambda\) is a repeated root.

For a nonzero integer vector \(h=(h_0,\ldots,h_{n-1})\), consider the row

\[
w=\sum_{k=0}^{n-1}h_k\mathbf r M^k.
\]

Suppose that \(w\in\mathbb Z^d\), say \(w=(w_0,\ldots,w_{d-1})\). Applying the row to \(v\) gives

\[
\sum_{i=0}^{d-1} w_i\lambda^i
+\lambda^d\sum_{k=0}^{n-1} h_k\lambda^k=0.
\tag{5}
\]

The polynomial on the left is an integer polynomial and is not identically zero: the first sum has degree less than \(d\), and the nonzero second sum has only degrees at least \(d\). This contradicts transcendence. Therefore \(w\notin\mathbb Z^d\) for every nonzero \(h\).

This is exactly the character criterion for density in the classical multidimensional Kronecker theorem. For completeness, we can see this directly by averaging over \(a\in\{0,\ldots,L-1\}^d\). The average of the torus character indexed by \(h\ne0\) along \(\Phi_n(a)\) factors as

\[
\frac1{L^d}\sum_a \exp(2\pi i\,h\cdot\Phi_n(a))
=\prod_{j=0}^{d-1}\frac1L
\sum_{b=0}^{L-1}\exp(2\pi i\, w_j b).
\]

At least one \(w_j\) is not an integer, so its geometric average tends to zero as \(L\to\infty\); the other factors are bounded by \(1\) in modulus. The constant character has average \(1\). By uniform approximation of continuous torus functions by trigonometric polynomials, these averages converge to the normalized torus integral for each continuous function. In particular, any nonempty open set can be detected by a continuous nonnegative function supported there with positive integral. Such an open set must meet the image.

Density alone suffices for the stronger recurrence of open sets. The translates \(U-\Phi_n(b)\), with \(b\in\mathbb Z^d\), cover the torus: for each \(s\), the open set \(U-s\) meets the dense image. By compactness, finitely many of these translates cover, with parameters \(b_1,\ldots,b_\ell\). For every \(x\in\mathbb Z^d\), some \(x+b_j\) therefore lies in \(\Phi_n^{-1}(U)\). The displacements \(b_j\) have a common finite bound, so the preimage has uniformly bounded distance from every lattice point, hence from every point of \(\mathbb R^d\). This proves relative density. \(\square\)

The essential distinction from the algebraic-independence proof in [1, Section 4.3, Case 3] is that (3) is tested against the *whole* lattice. It is not necessary that each individual coordinate direction by itself generate a dense phase orbit.

## 3. Relative density of small one-sided orbit phases

We next make the nonlinear floor map compatible with Lemma 2. Fix \(n\geq1\) and \(0<\varepsilon\leq1\).

**Lemma 3.** The set

\[
\Lambda(n,\varepsilon)=
\left\{a\in\mathbb Z^d:
0<\{\mathbf r\tau^k(a)\}<\varepsilon
\text{ for }0\leq k<n\right\}
\tag{6}
\]

is relatively dense in \(\mathbb R^d\).

*Proof.* Iterating (1) gives the exact orbit expansion

\[
\tau^k(a)=M^k a+\sum_{j=0}^{k-1}
       M^{k-1-j}e_d\,\{\mathbf r\tau^j(a)\}.
\tag{7}
\]

For any \(c=(c_0,\ldots,c_{n-1})\in\mathbb R^n\), let the linear map \(L_n\) be specified by

\[
(L_n c)_k=c_k-\sum_{j=0}^{k-1}
                  \mathbf r M^{k-1-j}e_d\,c_j,\qquad 0\leq k<n.
\tag{8}
\]

Its matrix is lower triangular with all diagonal entries \(1\); in particular it is invertible. Let \(\pi:\mathbb R^n\to\mathbb T^n\) denote the quotient map and define

\[
U=\pi\big(L_n((0,\varepsilon)^n)\big).
\]

This is nonempty and open because \(L_n\) is invertible and the quotient map is open. There is no need to choose a particular fractional-part convention for the coordinates of \(L_n c\).

Take any \(a\) for which \(\Phi_n(a)\in U\). There exists a vector \(c\in(0,\varepsilon)^n\) with

\[
\mathbf r M^k a\equiv
c_k-\sum_{j=0}^{k-1}\mathbf r M^{k-1-j}e_d\,c_j
\pmod{\mathbb Z},\qquad 0\leq k<n.
\tag{9}
\]

We claim that its coordinates are exactly the actual orbit phases \(\{\mathbf r\tau^k(a)\}\). For \(k=0\), this follows from the congruence and \(0<c_0<1\). If it has been established at all preceding indices, multiply (7) by \(\mathbf r\) and use (9) to obtain

\[
\mathbf r\tau^k(a)\equiv c_k\pmod{\mathbb Z}.
\]

Since \(0<c_k<1\), its fractional part is exactly \(c_k\). This completes the induction. Thus \(\Phi_n^{-1}(U)\subseteq\Lambda(n,\varepsilon)\), and relative density follows from Lemma 2. \(\square\)

Only ordinary fractional parts are used. In particular the proof does not need to assume the phases of a reference orbit avoid integer boundaries. This will matter for the next step.

## 4. Carry-free finite orbit translations and tile geometry

For any finite nonempty set \(X\subset\mathbb Z^d\) and any integer \(n\geq1\), define

\[
\varepsilon_X=\min_{\substack{x\in X\\0\leq k<n}}
       \big(1-\{\mathbf r\tau^k(x)\}\big).
\tag{10}
\]

This is positive (and at most \(1\)) because the set is finite and each fractional part lies in \([0,1)\). For \(a\in\Lambda(n,\varepsilon_X)\) we have

\[
\tau^k(x+a)=\tau^k(x)+\tau^k(a)
\quad(x\in X,\ 0\leq k\leq n).
\tag{11}
\]

Indeed the assertion at \(k=0\) is immediate. If it holds at \(k<n\), the next step follows from the floor identity \(\lfloor s+t\rfloor=\lfloor s\rfloor+\lfloor t\rfloor\) whenever \(\{s\}+\{t\}<1\). Here

\[
\{\mathbf r\tau^k(x)\}+\{\mathbf r\tau^k(a)\}
<\{\mathbf r\tau^k(x)\}+\varepsilon_X\leq1.
\]

In particular, when a reference phase is zero, the small positive phase of the translating orbit does not introduce a carry. This is precisely the one-sided stability required at the discontinuities. By Lemma 3, the translates in (11) form a relatively dense set of lattice points.

We now use the geometric arguments already proved by Berthé et al. [1]. For clarity we specify exactly which form of the results is needed. In the norm chosen there, let \(R\) be the uniform radius of formula (3.1) in [1]. The norm can be chosen so that the operator norm of \(M\) is less than \(1\). Their Proposition 4.3 and the opening of the proof of Theorem 4.6 supply a lattice point \(z\) and an integer \(n\geq1\) such that

\[
\#\{\tau^n(z+y):y\in\mathbb Z^d,\ \|y\|\leq R\}=m.
\tag{12}
\]

To recall the logic: take an \(m\)-exclusive point, use the approximating preimages from [1, Proposition 3.6] and the first part of Proposition 4.3 to obtain at most \(m\) images on the radius \(2R\) neighborhood; this also bounds the radius \(R\) neighborhood. The proof of the second part of Proposition 4.3 places every tile containing \(M^n z\) among the tiles with indices given by the radius \(R\) images. Since that point belongs to at least \(m\) tiles, equality holds. The value of \(n\) can be taken positive by making the approximation sufficiently fine.

Their Corollary 4.4 states that for such \(z,n\), if a lattice shift \(a\) satisfies

\[
\tau^n(z+a+y)=\tau^n(z+y)+b
\quad(\|y\|\leq R,\ y\in\mathbb Z^d)
\tag{13}
\]

with one \(b\in\mathbb Z^d\) independent of \(y\), then \(M^n(z+a)\) is \(m\)-exclusive. Their Lemma 4.5 states that applying \(M\) to an \(m\)-exclusive point again yields an \(m\)-exclusive point.

Apply (10)--(11) with the finite set \(X=\{z+y:y\in\mathbb Z^d,\ \|y\|\leq R\}\) from (12). Every \(a\in\Lambda(n,\varepsilon_X)\) satisfies (13) with \(b=\tau^n(a)\). The points

\[
S=\{M^n(z+a):a\in\Lambda(n,\varepsilon_X)\}
\]

are therefore \(m\)-exclusive. They form a relatively dense set in \(\mathbb R^d\) since \(\Lambda(n,\varepsilon_X)\) does and \(M^n\) is invertible. If \(C\) is a relative-density bound for \(S\), then for every \(u\in\mathbb R^d\) and every \(j\geq0\) there is \(s_j\in S\) with \(\|M^{-j}u-s_j\|\leq C\) (enlarging \(C\) if needed). Each \(M^j s_j\) is again \(m\)-exclusive by Lemma 4.5, and

\[
\|u-M^j s_j\|\leq \|M^j\| C\longrightarrow 0.
\]

Hence \(m\)-exclusive points are dense. Any common intersection of \(m+1\) tile interiors would be an open set containing no such point, which is impossible. Together with the minimum covering degree this proves weak \(m\)-tiling.

Finally, [1, Corollary 3.11] states that under (F), \(0\) lies in \(T(0)\) and no tile with a different index. Thus \(m=1\) in this case. This proves Theorem 1. The same minimum-degree argument gives weak \(1\)-tiling whenever an exclusive point is known to exist, as in the earlier Corollary 4.8. The latter observation does not establish the existence of such a point for arbitrary transcendental parameters.

## 5. Examples and an exact finite regression

The new hypothesis is strictly weaker than algebraic independence in every dimension \(d\geq2\), even within the reduced contractive region. For a transcendental \(t\) with \(0<t<1/(2d)\), consider

\[
\mathbf r_+=(t,\ldots,t),\qquad
\mathbf r_-=(-t,\ldots,-t).
\]

The coordinates satisfy a nontrivial rational polynomial relation \(r_0-r_1=0\). The first coordinate is nonzero and transcendental. Both companion matrices are contractive: if one had a root \(\lambda\) of (2) with \(|\lambda|\geq1\), the root equation would give

\[
|\lambda|^d\leq dt\,|\lambda|^{d-1},
\]

which is impossible because \(dt<1/2\). Thus both families are within Theorem 1 and outside the algebraically independent, all rational, and algebraic Pisot hypotheses of [1, Theorem 4.6].

For \(\mathbf r_+\), (F) can further be checked directly. If an initial integer vector has maximum coordinate modulus \(K\geq2\), each new last coordinate has modulus at most \(\lceil dtK\rceil\leq K-1\). This bound holds during the next \(d\) steps until every old coordinate has shifted out; the maximum modulus is then at most \(K-1\). Repeat until all coordinates have modulus at most \(1\). At that point any new last coordinate is either \(0\) or \(1\), since \(|\mathbf r_+x|\leq dt<1\). After \(d\) steps all coordinates are nonnegative and at most \(1\), so all subsequently inserted coordinates are \(0\); another \(d\) steps reach zero. In contrast, for the parameter \(\mathbf r_-\) the all-ones vector is fixed, since \(-dt\in(-1,0)\). That second example demonstrates a situation where (F) fails and we do not infer weak \(1\)-tiling.

The accompanying standalone Python verifier uses instances \(t=e/(10d)\) in dimensions \(2,3,4\), both signs; here the usual transcendence of \(e\) and \(2<e<3\) guarantee the stated parameter conditions. All arithmetic for the finite regressions is exact: integer polynomials in \(t\) are retained symbolically, and floors are certified by rational enclosures of \(e\) obtained from its factorial series. The code checks the orbit expansion, the triangular congruence, the first carry criterion and carry-free translations for specified finite lattice boxes. It also checks the positive-sign sample orbits reach zero and that the negative-sign all-ones vector is fixed. The accompanying log contains its actual output. The regressions are not a proof of phase density, relative density or tiling; those conclusions follow from the analytic argument above. Run the verifier with Python 3, without external packages.

## 6. Scope and prior-work check

The torus density criterion, the general geometric framework of [1], and the finite-orbit technique in that paper are prior work. The contribution here is the joint-character argument (5) and its direct triangular use for one-sided phase stability in the transcendental-parameter regime, not a new claim about Kronecker's theorem or the underlying SRS tile construction. The original algebraic independence case is included in the new theorem but was already established in [1]. Dimension one and the rational case are also prior results.

The original article [1] and survey [2] were checked against their actual text. A targeted search for the exact conjecture, algebraically dependent transcendental parameters, and joint torus/companion-eigenvalue arguments did not locate the extension stated here. The related rational self-affine tiling work [3] has a different parameter scope. A bounded public code-repository search likewise did not locate a matching claim in the relevant files examined. These checks give no assertion of absolute priority. This is a mathematical research note, not a journal publication or external peer-review report.

We do not resolve Conjecture 7.3 for all reduced contractive parameters, Conjecture 7.4 for all parameters, or the zero-boundary-measure Conjecture 7.1. Nor do we identify the covering degree \(m\) in general.

## References

[1] V. Berthé, A. Siegel, W. Steiner, P. Surer and J. M. Thuswaldner, “Fractal tiles associated with shift radix systems,” *Advances in Mathematics* **226** (2011), 139--175. DOI [10.1016/j.aim.2010.06.010](https://doi.org/10.1016/j.aim.2010.06.010). Author version [arXiv:0907.4872v2](https://arxiv.org/abs/0907.4872v2), especially Sections 3--4 and Conjectures 7.1, 7.3--7.4.

[2] P. Kirschenhofer and J. M. Thuswaldner, “Shift radix systems - a survey,” *RIMS Kôkyûroku Bessatsu* **B46** (2014), 1--59, [arXiv:1312.0386](https://arxiv.org/abs/1312.0386), [published text](https://www.kurims.kyoto-u.ac.jp/~kenkyubu/bessatsu/open/B46/pdf/B46_001.pdf), especially Section 7.2.

[3] W. Steiner and J. M. Thuswaldner, “Rational self-affine tiles,” *Transactions of the American Mathematical Society* **367** (2015), 7863--7894, [arXiv:1203.0758](https://arxiv.org/abs/1203.0758), especially Theorem 5 in the author version.
