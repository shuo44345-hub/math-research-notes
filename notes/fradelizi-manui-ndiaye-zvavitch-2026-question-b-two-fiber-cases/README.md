---
title: "Two reflection-symmetric cases of the weak Firey projection inequality"
date: "2027-01-01"
---

**Scope.** This note proves two sufficient conditions for the weak volume-to-projection comparison in Question B of Fradelizi--Manui--Ndiaye--Zvavitch (2026). The dimension is arbitrary and the exponent satisfies \(1<p<2\). In one condition the projected summands are homothetic; in the other the first summand has centered chords whose lengths depend only on the gauge of its projection, and there is no restriction on the second summand. These are partial results on Question B, not a resolution of its unrestricted three-dimensional or higher-dimensional versions.

This is AI-assisted research with internal mathematical and computational checks, not external peer review or an assertion of absolute priority.

# 1. Statement

Throughout, \(n\geq 2\), \(1<p<2\), and \(q=p/(p-1)>2\). Volumes in their ambient subspaces are Lebesgue volumes. We write \(H=u^\perp\) for a hyperplane with unit normal \(u\), \(P=P_H\), and use coordinates \((x,z)\in H\times\mathbb R\) with vertical direction \(u\). The Firey sum of two compact convex sets containing the origin is defined by

\[
h_{A\oplus_p B}(w)^p=h_A(w)^p+h_B(w)^p.
\]

An \(L_p\)-zonotope is a finite Firey sum of origin-symmetric segments; an \(L_p\)-zonoid is a Hausdorff limit of such zonotopes. Both classes are origin-symmetric and closed under linear images and Firey addition. A zonoid here is allowed to be lower dimensional, but \(A\) will always have nonempty interior in \(\mathbb R^n\).

Let \(D=PA\), let \(g_D\) be the gauge of \(D\) (a norm on \(H\)), and set

\[
L_A(x)=\operatorname{length}\{z:(x,z)\in A\},\qquad x\in D.
\]

Say that the fibers of \(A\) are *centered after a shear* if there is a linear functional \(\ell:H\to\mathbb R\) for which the map \((x,z)\mapsto(x,z-\ell(x))\) sends \(A\) to a body invariant under \((x,z)\mapsto(x,-z)\). This map preserves volume, \(P\), vertical chord lengths, and the \(L_p\)-zonoid class. It commutes with Firey addition, acting on both summands.

**Theorem 1.** Let \(A,B\) be \(L_p\)-zonoids, with \(A\) full dimensional and with fibers centered after a shear. Each of the following is sufficient for

\[
\frac{|A\oplus_p B|}{|P(A\oplus_p B)|}\geq\frac{|A|}{|PA|}. \tag{1}
\]

(a) \(PB=cD\) for some \(c\geq0\).

(b) There is a function \(f:[0,1]\to[0,\infty)\) such that \(L_A(x)=f(g_D(x))\) on \(D\).

In (a) there is no additional chord-profile restriction on \(A\). In (b) there is no additional restriction on \(B\). The second summand need not be full dimensional or reflection symmetric about \(H\); the denominators in (1) are positive because \(A\subseteq A\oplus_p B\). For an origin-symmetric \(L_p\)-zonoid of revolution about the line \(\mathbb Ru\), the hypothesis of (b) holds with \(D\) a Euclidean ball in \(H\). More generally, centered homothetic cross-sections perpendicular to \(u\) give such a gauge-radial profile.

# 2. Prior context

The precise open question is [1, Section 1.1, Question B, (4)]. The authors prove (1) in dimension two for all \(1\leq p\leq2\) (Theorem 2), and explicitly conjecture an affirmative answer for \(1<p<2\) in dimension three and a negative answer for each intermediate exponent in every dimension at least four. They describe the known endpoints: \(p=1\) holds through dimension three and fails in higher dimensions [2--4], hence also fails for exponents sufficiently close to \(1\) by continuity; \(p=2\) holds in every dimension and \(p>2\) admits counterexamples [2]. The strong two-term question and the determinant-power questions in [1] are separate; the determinant representation of volume at the endpoints does not identify those questions with (1) at intermediate exponents.

In particular, [1, Section 2.2, Lemma 7, (23)] proves the normalized chord-profile monotonicity on a planar \(L_p\)-zonoid, without a fiber-reflection hypothesis. Its Proposition 8 and (40) use that monotonicity to compare the old chord with a chord after adding a horizontal segment and rescaling the projection. The proof below adapts this idea to an arbitrary-dimensional projection for a reflection-symmetric first body. It uses the inverse normalized duality map and the scalar monotonicity inequality explicitly; the planar lemma is not assumed to apply to higher-dimensional fibers without proof.

Related common-projection Brunn--Minkowski refinements appear in the preliminary 2025 manuscript [5, Theorem 1.3], with a power-mean lower bound involving exponent \((n+p-1)/n\). A weighted mean of the two input volumes (under a common projection) is not in general a lower bound by the first input volume, as required by (1) after normalization. The anti-blocking results in [6, Section 5, Theorem 16, (31)] concern a two-term comparison with a multiplicative constant for positive-orthant anti-blocking bodies and Firey difference \(A\oplus_p(-B)\) along coordinate subspaces. They do not assert (1) for the symmetric addition considered here. We use the classical Firey definition [7] and the elementary dual-budget representation, not a new addition operation.

# 3. A normalized chord lemma in arbitrary dimension

**Lemma 2.** Suppose \(A\) is a full-dimensional \(L_p\)-zonoid invariant under \((x,z)\mapsto(x,-z)\). For every \(a\in\partial D\), the function

\[
t\longmapsto \frac{L_A(ta)}{(1-t^q)^{1/q}}
\tag{2}
\]

is nonincreasing on \(0\leq t<1\). The profile in (2) can depend on the ray \(a\).

**Proof for finite zonotopes.** Write \(A=T B_q^m\) where \(T:\mathbb R^m\to\mathbb R^n\) is the linear map whose columns are the segment generators, and \(B_q^m=\{v:\|v\|_q\leq1\}\). This representation follows by comparing support functions. Write \(T=(F,b^\top)\) with \(F:\mathbb R^m\to H\) and \(b\in\mathbb R^m\). Then \(D=F B_q^m\) and

\[
H_0(s)=h_A(s,1)=\|F^\top s+b\|_p,\qquad s\in H.
\]

Here \(H_0\) denotes a function, not the horizontal subspace. It is even: origin symmetry and vertical reflection imply \(h_A(s,1)=h_A(-s,1)\). Since \(T\) is surjective, its transpose is injective. Thus \(F^\top s+b\) is nonzero for every \(s\), and two such vectors for distinct \(s\) cannot be positive scalar multiples. Strict convexity of the \(\ell_p\) norm now makes \(H_0\) strictly convex; it is also differentiable.

Let \(\varphi(x)=\max\{z:(x,z)\in A\}\). By vertical reflection, \(L_A(x)=2\varphi(x)\). The function \(-\varphi\), extended by \(+\infty\) outside \(D\), is closed and convex, and its convex conjugate is \(H_0\), directly from the support function definition. Therefore

\[
\varphi(ta)=\min_{s\in H}\{H_0(s)-t\langle s,a\rangle\},\quad 0<t<1. \tag{3}
\]

Indeed the objective is at least \((1-t)h_D(s)-\|b\|_p\), which tends to infinity since \(0\in\operatorname{int}D\). The minimizer \(s=s(t)\) exists and is unique. Its first-order equation is \(\nabla H_0(s)=ta\). The minimizer for \(-ta\) is \(-s\), by evenness. The unique minimizer is continuous locally in \(t\): the coercivity estimate is uniform on compact subintervals of \((0,1)\), and any subsequential limit of minimizers minimizes the limiting objective. Comparing (3) at two parameters using their respective minimizing vectors then gives

\[
\frac{d}{dt}\varphi(ta)=-\langle s,a\rangle,\qquad \varphi(ta)=H_0(s)-t\langle s,a\rangle. \tag{4}
\]

For \(r>1\), define the normalized dual map \(J_r(v)_i=|v_i|^{r-2}v_i/\|v\|_r^{r-1}\) for \(v\ne0\), with a zero numerator when \(v_i=0\). Set

\[
U=F^\top s+b,\quad V=-F^\top s+b,\quad
v_+=J_p(U),\quad v_-=J_p(V),\quad M=H_0(s).
\]

The vectors \(U,V\) have the same norm \(M\); \(v_+,v_-\) have \(q\)-norm one and satisfy

\[
Fv_+=ta,\quad Fv_-=-ta,\quad
J_q(v_+)=U/M,\quad J_q(v_-)=V/M.
\tag{5}
\]

Because \(F B_q^m=D\) and \(g_D(a)=1\), \(g_D(Fw)\leq\|w\|_q\) for every \(w\), so

\[
\|v_+-v_-\|_q\geq 2t. \tag{6}
\]

For real numbers \(\xi,\eta\) and \(q\geq2\),

\[
(\xi|\xi|^{q-2}-\eta|\eta|^{q-2})(\xi-\eta)
\geq2^{2-q}|\xi-\eta|^q. \tag{7}
\]

For \(\xi>\eta\), integrate the derivative \((q-1)|r|^{q-2}\) between \(\eta\) and \(\xi\); for fixed interval length its integral is minimized by the interval centered at zero. Multiplying by \(\xi-\eta\) proves (7); the other orders follow by symmetry or equality.

Apply (7) coordinatewise to \(v_+\) and \(v_-\). Their unit norms mean that the unnormalized powers in (7) equal the normalized \(J_q\) values. By (5)--(6),

\[
\begin{aligned}
\frac{4t\langle s,a\rangle}{M}
&=\left\langle\frac{U-V}{M},v_+-v_-\right\rangle\\
&=\langle J_q(v_+)-J_q(v_-),v_+-v_-\rangle\\
&\geq 2^{2-q}\|v_+-v_-\|_q^q\geq4t^q .
\end{aligned} \tag{8}
\]

In particular \(\langle s,a\rangle\geq t^{q-1}M\). If \(l(t)=L_A(ta)\), identities (4) imply

\[
-l'(t)=2\langle s,a\rangle,\qquad l(t)-t l'(t)=2M.
\]

Consequently

\[
-l'(t)\geq t^{q-1}(l(t)-t l'(t)).
\tag{9}
\]

This is exactly the differential inequality for (2) to be nonincreasing. Continuity of the chord length at the interior point \(0\) includes \(t=0\).

**Passage to Hausdorff limits.** Choose finite \(L_p\)-zonotopes \(Z_j\to A\) and replace them by \(A_j=2^{-1/p}(Z_j\oplus_p R Z_j)\), where \(R(x,z)=(x,-z)\). These are reflection-symmetric finite zonotopes, and they converge to \(A\), as is immediate from their support functions and \(RA=A\). They are full dimensional eventually: since \(A\) contains a ball about \(0\), uniform support convergence gives inclusions

\[
(1-\varepsilon_j)A\subseteq A_j\subseteq(1+\varepsilon_j)A,\qquad \varepsilon_j\downarrow0
\]

(after choosing suitable positive \(\varepsilon_j<1\) tending to zero). For \(D_j=P A_j\), put \(a_j=a/g_{D_j}(a)\in\partial D_j\); the same inclusions on projections give \(a_j\to a\). For any fixed \(t<1\), the upper half-height of \(A_j\) at \(ta_j\) is squeezed between \((1-\varepsilon_j)\varphi(ta_j/(1-\varepsilon_j))\) and \((1+\varepsilon_j)\varphi(ta_j/(1+\varepsilon_j))\) for all large \(j\). Both tend to \(\varphi(ta)\), by continuity of the finite concave \(\varphi\) on \(\operatorname{int}D\). Thus (2) passes to the limit at every pair of parameters less than one. \(\square\)

# 4. Transfer of chord lengths

We use the elementary formula

\[
K\oplus_p L=\{\alpha k+\beta l:\ k\in K,\ l\in L,\ \alpha,\beta\geq0,\ \alpha^q+\beta^q\leq1\}. \tag{10}
\]

To see this, the displayed set is compact. It is convex because the nonnegative \(q\)-budget set is convex, and combining two weighted points of \(K\) (or \(L\)) gives a point in the corresponding convex body with the combined weight. Its support in any direction is \(\max_{\alpha^q+\beta^q\leq1}(\alpha h_K+\beta h_L)=(h_K^p+h_L^p)^{1/p}\), by Hölder's inequality and its equality case. The formula also works when either input lies in a proper subspace.

By the preceding shear observation we can assume \(RA=A\). Let \(E=PB\), \(D'=D\oplus_p E=P(A\oplus_p B)\), and \(C=A\oplus_p B\). Both \(D,D'\) are full dimensional in \(H\).

Fix \(0\leq t<1\), \(y\in\partial D'\), and choose from (10) a decomposition

\[
y=\alpha a+\beta b_0,\qquad a\in D,\quad b_0\in E,\quad
\alpha,\beta\geq0,\quad \alpha^q+\beta^q\leq1 .
\]

Take any lift \((b_0,z_0)\in B\). Define

\[
\beta'=t\beta,\qquad \alpha'=(1-t^q\beta^q)^{1/q},
\qquad \tau=t\alpha/\alpha'. \tag{11}
\]

Then \(\alpha'>0,\ \alpha'^q+\beta'^q=1,\ 0\leq\tau\leq t\), and

\[
\alpha'^q(1-\tau^q)=1-t^q(\alpha^q+\beta^q)\geq1-t^q. \tag{12}
\]

Indeed \(\alpha'^q\geq1-\beta^q\geq\alpha^q\). The translate by \(\beta'(b_0,z_0)\) of the fiber of \(\alpha' A\) over \(\alpha'\tau a\) lies in \(C\), over \(ty\), by (10) and (11). It is an interval of length \(\alpha' L_A(\tau a)\), irrespective of its center. Thus

\[
L_C(ty)\geq\alpha' L_A(\tau a). \tag{13}
\]

## 4.1. Homothetic projections

In case (a), let \(r=(1+c^p)^{1/p}\). Then \(D'=rD\). If \(c=0\), \(D'=D\) and \(A\subseteq C\) gives (1) immediately.

For \(c>0\), given any \(a\in\partial D\), take \(y=ra\), \(b_0=ca\), and

\[
\alpha=r^{1-p},\qquad\beta=(c/r)^{p-1}.
\]

Here \(\alpha^q+\beta^q=(1+c^p)/r^p=1\), and \(\alpha+c\beta=r\), so this is a decomposition as above. Lemma 2 on the *same ray* \(a\) gives, using (11)--(12),

\[
\alpha' L_A(\tau a)
\geq \alpha' (1-\tau^q)^{1/q}
\frac{L_A(ta)}{(1-t^q)^{1/q}}
=L_A(ta). \tag{14}
\]

By (13), \(L_C(rx)\geq L_A(x)\) for every \(x\in\operatorname{int}D\). This includes \(x=0\), either directly from \(A\subset C\) or by continuity. Fubini's theorem and horizontal dilation therefore give

\[
|C|\geq r^{n-1}|A|,\qquad |PC|=r^{n-1}|D|.
\]

These inequalities prove (1) in case (a).

## 4.2. Gauge-radial fibers

In case (b), Lemma 2 implies that \(f(t)/(1-t^q)^{1/q}\) is nonincreasing for \(0\leq t<1\). Alternatively this particular consequence of Lemma 2 follows directly from old planar Lemma 7 in [1]: choose \(a_*\in\partial D\) and a norming linear functional \(w\) with \(w(a_*)=1,\ |w(x)|\leq g_D(x)\). The linear image \((x,z)\mapsto(w(x),z)\) of \(A\) is a planar \(L_p\)-zonoid whose chord at \(s\in[-1,1]\) is the centered interval of length \(f(|s|)\). Indeed \(f\) is nonincreasing by evenness and concavity of \(L_A\) along rays, \(g_D(x)\geq|w(x)|\), and equality is attained at \(x=sa_*\). Thus this projection has exactly the required chord profile. For case (a), by contrast, the ray profile can vary with \(a\) and this two-dimensional argument alone does not establish Lemma 2.

Return to arbitrary \(y\in\partial D'\), with the decomposition and weights of (11). The gauge satisfies \(\sigma=g_D(\tau a)\leq\tau\leq t\), even if \(a\) is interior or \(\alpha=0\). Hence (12) gives

\[
\alpha'(1-\sigma^q)^{1/q}\geq(1-t^q)^{1/q}.
\]

Using the normalized profile comparison at \(\sigma\leq t\) in (13) yields

\[
L_C(ty)\geq\alpha' f(\sigma)\geq
\alpha'(1-\sigma^q)^{1/q}\frac{f(t)}{(1-t^q)^{1/q}}\geq f(t). \tag{15}
\]

In other words, \(L_C(x')\geq f(g_{D'}(x'))\) at every interior \(x'\in D'\).

For any full-dimensional convex \(Q\subset H\) containing zero in its interior and any bounded nonnegative measurable \(f\), the sublevel sets of \(g_Q\) have volume \(t^{n-1}|Q|\) for \(0\leq t\leq1\). Therefore

\[
\frac{1}{|Q|}\int_Q f(g_Q(x))\,dx
=(n-1)\int_0^1 f(t)t^{n-2}\,dt. \tag{16}
\]

The common value is independent of the shape of \(Q\). Integrating (15) on \(D'\) and applying (16) for both \(D'\) and \(D\) proves (1) in case (b). Boundary points of the projections have zero \((n-1)\)-volume and no endpoint division by \(1-t^q\) is needed. This completes the proof. \(\square\)

# 5. Examples beyond direct products

For all \(n\geq3\), let \(e_n=u\) and take \(A=B_2^n\oplus_p[-\lambda u,\lambda u]\) with \(\lambda>0\), where \(B_2^n\) is the Euclidean unit ball. The ball is an \(L_p\)-zonoid: the integral of \(|\langle v,w\rangle|^p\) over the normalized rotation-invariant sphere measure equals a positive constant times \(\|w\|_2^p\), and finite positive-sum approximations converge uniformly on the sphere. This \(A\) is full dimensional, origin-symmetric, and rotationally symmetric about \(u\), so satisfies (b) for arbitrary \(B\), including bodies with nonhomothetic projections. It is not an ellipsoid or a single \(\ell_s\) sum of a horizontal Euclidean ball and a vertical segment (for any finite \(s\geq1\)). On unit horizontal \(w\) its support obeys

\[
h_A(w,z)^p=(1+z^2)^{p/2}+\lambda^p|z|^p .
\]

The first nonconstant term for small \(z\) has order \(|z|^p\) and coefficient \(\lambda^p\) on this \(p\)th-power scale. A single \(\ell_s\) support sum would have form \(h^s=1+d^s|z|^s\), and hence force \(s=p,\ d=\lambda\); but on the vertical axis the actual support is \((1+\lambda^p)^{1/p}\), not \(\lambda\).

For a different class already in dimension three, use the four generators

\[
v_1=e_1+e_3,\quad v_2=e_1-e_3,\quad v_3=v_4=e_2,
\]

and let \(A\) be the Firey sum of their symmetric segments. This \(A\) is full dimensional and reflection symmetric about \(H=e_3^\perp\). Its projection has support \(h_D(x_1,x_2)^p=2(|x_1|^p+|x_2|^p)\). Yet \(A\) is not gauge-radial: choosing \((e_1,1)\) and \((e_2,1)\) in the horizontal/vertical notation, their support \(p\)th powers are respectively \(2^p\) and \(4\), although the horizontal gauge-dual values \(h_D(e_1),h_D(e_2)\) are equal. Centered gauge-radial fibers would give support depending only on \(h_D(w)\) and \(z\), because maximizing \(\langle w,x\rangle+|z| f(g_D(x))/2\) can be performed on the dilates \(tD\). Thus case (a) genuinely allows the ray profile to vary. For instance, take \(B\) with projection \(D\) generated by the segments in directions \(2^{1/p}(e_1+e_3)\), \(2^{1/p}e_2\), and \(e_3\); \(B\) is full dimensional and its fibers need not be centered. Case (a) applies.

# 6. Verification and limitations

The accompanying standalone Python verifier uses exact rational arithmetic. It checks the scalar inequality (7) on a finite signed grid at several integer conjugate exponents, the transfer identities and inequalities (11)--(12) on finite rational \(q\)-power budgets, and the normalized dual-ray inequality (8) for a family of actual three-dimensional reflected four-generator zonotopes. The latter uses dual inputs whose signed \((q-1)\)st powers remove radicals upon taking \(q\)th powers. It also tests the exact support distinction in the nonradial example. These finite checks are regressions for constants, signs, and normalization, not a proof for all real exponents or convex bodies; the analytic proof is in Sections 3--4.

A bounded GitHub-first and scholarly search was made for Question B and the two specific structural conditions. The relevant fixed GitHub source was a copy of the original arXiv paper [1], not a separate solution. We did not locate an identical assertion in that bounded search. This does not certify priority. In particular, we make no claim on the unrestricted Question B, on the strong two-term inequality, or on the determinant-power analogues; the endpoint cases are not claimed as new.

# References

[1] M. Fradelizi, A. Manui, C. S. Ndiaye, and A. Zvavitch, *Volume and Projection Inequalities II: Determinants and Lp-Sums*, arXiv:2608.24081v1 (25 August 2026), Section 1.1, Question B, (4), Theorem 2; Section 2.2, Lemma 7 and Proposition 8. <https://arxiv.org/html/2608.24081v1>.

[2] M. Fradelizi, M. Madiman, M. Meyer, and A. Zvavitch, *On the volume of the Minkowski sum of zonoids*, Journal of Functional Analysis 286(3) (2024), 110247. DOI: <https://doi.org/10.1016/j.jfa.2023.110247>. The endpoint and related-result attributions here use [1]'s explicit summary and the accessible journal metadata/abstract.

[3] M. Fradelizi, A. Hubard, A. Manui, C. S. Ndiaye, S. Wang, and A. Zvavitch, *Volume and Projection Inequalities I: Zonoids and Courtade's Conjecture*, arXiv:2608.12681v1 (13 August 2026), Sections 1 and 3. <https://arxiv.org/html/2608.12681v1>.

[4] R. Skorupinski, *Zonoid volumes are not log-submodular*, arXiv:2608.07702v1 (7 August 2026), Theorem 3.1 and Corollary 3.2. <https://arxiv.org/html/2608.07702v1>.

[5] A. Colesanti, N. Lombardi, E. Saorin Gomez, and J. Yepes Nicolas, *Refinements of Lp Brunn-Minkowski type inequalities*, preliminary author manuscript (10 July 2025), Question 1.1 and Theorem 1.3. <https://user.informatik.uni-bremen.de/esaoring/Refinements_L_p_BM.pdf>. The citation concerns the preliminary manuscript, not a claim of journal publication.

[6] A. Manui, C. S. Ndiaye, and A. Zvavitch, *On the volume of sums of anti-blocking convex bodies*, Communications in Contemporary Mathematics 28(10) (2026), 2550095, published online in 2025. DOI: <https://doi.org/10.1142/S0219199725500956>; author version <https://arxiv.org/abs/2409.14214v1>, Section 5, Theorem 16.

[7] W. J. Firey, *p-means of convex bodies*, Mathematica Scandinavica 10 (1962), 17--24. <https://doi.org/10.7146/math.scand.a-10510>.
