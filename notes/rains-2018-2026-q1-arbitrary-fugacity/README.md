---
title: "Rains' positivity conjecture at q = 1 with arbitrary fugacity"
author: "Research note"
date: "1 January 2027"
---

## Abstract

For every pair of partitions \(\mu\subseteq\lambda\) padded to a common length \(n\), the minimal numerator of the rescaled Koornwinder mixed moment \(M^Z_{\lambda,\mu}(\xi;\alpha,\beta,\gamma,\delta;1)\) has nonnegative integer coefficients in the five remaining ASEP parameters. Its minimal denominator is the known factor \((\alpha\beta-\gamma\delta)^{|\lambda|-|\mu|}\). In particular this proves the \(q=1\) specialization of Rains' original conjecture for all partitions, without specializing the fugacity \(\xi\), and the corresponding specialization of the later generalized conjecture for mixed moments. The proof rewrites the normalized Jacobi recurrence using four auxiliary nonnegative polynomial weights. A formal generating function for each consecutive principal minor of its production matrix has a first-order differential equation with nonnegative coefficients. Classical total-positivity arguments then give the result. The full conjecture with indeterminate \(q\) is not proved here.

## 1. Setting and scope

Rains' conjecture was recorded by Corteel and Williams in Conjecture 4.4 of [1]. It concerns positivity of the Koornwinder moments \(K_\lambda(\xi)\) in ASEP variables after appropriate normalization, at the specialization \(t=q\) of the two Koornwinder deformation parameters. The six variables for the resulting rational function are \(\xi,\alpha,\beta,\gamma,\delta,q\); \(\xi\) is the fugacity. The normalization has since been made precise in [2, Conjecture 4.4, Proposition 6.4]. The one-row case, with arbitrary padding, is known from the rhombic staircase-tableau model [3]. The one-column case was proved in [4, Theorem 3.1]. All shapes at \(\xi=q=1\) were previously treated in [1, Corollary 8.8 in arXiv v3]; see also [2, Theorem 6.3] for the corresponding mixed moments. The case \(\xi=1,q=0\) is another established specialization [2, Theorem 6.2]. We retain arbitrary fugacity at \(q=1\).

We use the notation of [2]. For \(n\geq1\), a partition in \(\operatorname{Par}_n\) is a weakly decreasing \(n\)-tuple of nonnegative integers (trailing zeros allowed). Its size is the sum of its entries; \(\mu\subseteq\lambda\) means \(\mu_i\leq\lambda_i\) for all \(i\). Let \(P^Z_j(x)\) be the rescaled monic Askey--Wilson polynomials of [2, Definition 3.4], with \(P^Z_{-1}=0\), \(P^Z_0=1\), and define their mixed moments by
\[
 x^r=\sum_{k=0}^{r}\sigma^Z_{r,k}P^Z_k(x),\qquad
 \sigma^Z_{r,k}=0\quad(k>r).
\]
Here dependence on the six parameters is suppressed. As in [2, Definition 4.2],
\[
 M^Z_{\lambda,\mu}
 =\det\!\left(\sigma^Z_{\lambda_i+n-i,\ \mu_j+n-j}\right)_{i,j=1}^n,
 \qquad M^Z_\lambda=M^Z_{\lambda,0}.
 \tag{1}
\]
In particular \(K_\lambda=M^Z_\lambda\) by [2, Remark 4.3]. The equality is one of rational functions; at \(q=1\) we use their specialization via the recurrence, rather than substituting into an expression with an apparent singularity in \(1-q\).

For unspecialized \(q\) the minimal denominator of \(M^Z_\lambda\), with the sign normalization used in [2], is
\[
 \prod_{(i,j)\in\lambda}
     (\alpha\beta-q^{2n-2-i+j}\gamma\delta).
 \tag{2}
\]
This is [2, Proposition 6.4]. After specializing \(q=1\), put \(D=\alpha\beta-\gamma\delta\); all of these factors coincide. The generalized conjecture [2, Conjecture 4.7] permits certain zero-one substitutions (including \(q=1\)) and asks for positivity of the minimal numerator of the mixed moment. In the \(q=1\) specialization the denominator convention is simply a smallest nonnegative power of \(D\). The formula for that denominator in the nonzero containment case was already noted in [2, Remark 6.8]. We prove the positivity statement for this specialization.

**Theorem 1.** For every \(n\geq1\) and \(\mu\subseteq\lambda\) in \(\operatorname{Par}_n\),
\[
 D^{|\lambda|-|\mu|}
  M^Z_{\lambda,\mu}(\xi;\alpha,\beta,\gamma,\delta;1)
 \ \in\ \mathbb Z_{\geq0}[\xi,\alpha,\beta,\gamma,\delta]
 \setminus\{0\}.
 \tag{3}
\]
The displayed normalized polynomial is the minimal numerator: no factor \(D\) can be canceled when its exponent in (3) is positive. If \(\mu\not\subseteq\lambda\), the moment is identically zero (minimal denominator 1).

Taking \(\mu=0\) gives the original conjecture at \(q=1\) for every partition and every allowable length \(n\), with the normalization in (2). The general \(q\) conjecture, including general two-row shapes, is not addressed by this statement.

## 2. The normalized recurrence

Work first over the field of rational functions in the five remaining indeterminates, and define \(Q_j(x)=D^jP^Z_j(x/D)\) with \(q=1\). This is monic. Write its recurrence as
\[
 Q_{j+1}(x)=(x-b_j)Q_j(x)-c_jQ_{j-1}(x)
 \quad(j\geq0),
 \tag{4}
\]
where \(c_0=0\). By the specialization of the rescaled Askey--Wilson recurrence in [2, Corollary 3.8],
\[
\begin{aligned}
 b_j={}&\xi\alpha+\beta+\gamma+\xi\delta\\
 &+j\big((1+\xi)(\alpha\beta+\gamma\delta)
                   +2(\beta\gamma+\xi\alpha\delta)\big),\\
 c_j={}&j(\xi\alpha+\gamma)(\beta+\xi\delta)
       \big((j-1)(\alpha+\gamma)(\beta+\delta)
                    +\alpha+\beta+\gamma+\delta\big).
\end{aligned}
 \tag{5}
\]
Indeed these are respectively \(D b^Z_j\) and \(D^2\lambda^Z_j\) in the notation of that corollary. The coefficient \(c_0\) is zero. The change of scale in (4) gives
\[
 O_{r,k}=D^{r-k}\sigma^Z_{r,k}(\xi;\alpha,\beta,\gamma,\delta;1)
 \qquad(0\leq k\leq r),
 \tag{6}
\]
where \(O_{r,k}\) is the coefficient of \(Q_k\) in \(x^r\); for \(k>r\) set \(O_{r,k}=0\).

Introduce the four polynomials
\[
 X=\xi\alpha+\gamma,\quad Y=\beta+\xi\delta,\quad
 U=(\alpha+\gamma)Y,\quad V=(\beta+\delta)X.
 \tag{7}
\]
They have nonnegative integer coefficients and are nonzero. They satisfy
\[
 \begin{aligned}
 X+Y&=\xi\alpha+\beta+\gamma+\xi\delta,\\
 U+V&=(1+\xi)(\alpha\beta+\gamma\delta)
                 +2(\beta\gamma+\xi\alpha\delta),\\
 UV&=XY(\alpha+\gamma)(\beta+\delta),\\
 UX+VY&=XY(\alpha+\beta+\gamma+\delta).
 \end{aligned}
\]
As a result (5) becomes
\[
 b_j=X+Y+j(U+V),\qquad
 c_j=j\big((j-1)UV+UX+VY\big).
 \tag{8}
\]
We can now prove an algebraic positivity statement with \(U,V,X,Y\) independent, before making the substitution (7). For an infinite matrix over the ring \(\mathbb Z[U,V,X,Y]\), coefficientwise total positivity means that every finite square minor, with row and column indices each in increasing order, has nonnegative integer coefficients. We show this for the production matrix
\[
 T_{j,j+1}=1,\quad T_{j,j}=b_j,\quad T_{j,j-1}=c_j\quad(j\geq1),
 \tag{9}
\]
with \(T_{0,1}=1,\ T_{0,0}=b_0\), and all other entries zero.

## 3. Consecutive principal minors

For \(m,r\geq0\) let \(E_{m,r}\) be the determinant on rows and columns \(m,\ldots,m+r-1\) of \(T\), with \(E_{m,0}=1\) and \(E_{m,1}=b_m\). Tridiagonal expansion gives the continuant recurrence
\[
 E_{m,r+1}=b_{m+r}E_{m,r}-c_{m+r}E_{m,r-1}
 \qquad(r\geq1).
 \tag{10}
\]
Every \(E_{m,r}\) has integer polynomial coefficients. We prove that they are nonnegative. Set
\[
 A=X+Y,\quad B=U+V,\quad C=UV,\quad L=UX+VY,
 \qquad F_m(z)=\sum_{r\geq0}E_{m,r}\frac{z^{m+r}}{(m+r)!}.
\]
The power series are formal over \(\mathbb Q[U,V,X,Y]\), so there is no convergence requirement. Equations (8) and (10) imply
\[
 (1-Bz+Cz^2)F'_m(z)=(A-Lz)F_m(z)+H_m(z),
 \tag{11}
\]
where \(H_0=0\) and \(H_m(z)=z^{m-1}/(m-1)!\) for \(m\geq1\).

For completeness, at \(z^j\), \(j\geq m+1\), multiplying the equation by \(j!\) gives the recurrence with \(r=j-m\):
\[
 E_{m,r+1}-BjE_{m,r}+Cj(j-1)E_{m,r-1}
 = A E_{m,r}-LjE_{m,r-1}.
\]
At \(j=m\) it asserts \(E_{m,1}=A+mB\). If \(m\geq1\), at \(j=m-1\) the only contribution on the left is \(1/(m-1)!\) from \(F'_m\); lower coefficients vanish. If \(m=0\) there is instead the initial condition \(F_0(0)=1\). This verifies (11) at every coefficient.

The factorizations
\[
 1-Bz+Cz^2=(1-Uz)(1-Vz),\qquad
 A-Lz=X(1-Uz)+Y(1-Vz)
\]
turn (11) into
\[
 F_m'=
 \left(\frac{X}{1-Vz}+\frac{Y}{1-Uz}\right)F_m
 +\frac{H_m(z)}{(1-Uz)(1-Vz)}.
 \tag{12}
\]
Both the multiplier of \(F_m\) and the inhomogeneous series have nonnegative coefficients as series in \(z,U,V,X,Y\). For \(m\geq1\), \(F_m(0)=0\). For \(m=0\), \(F_0(0)=1\). The coefficient of \(z^j\) on the right of (12) therefore gives \((j+1)[z^{j+1}]F_m\) as a nonnegative combination of coefficients already shown nonnegative (and a known nonnegative coefficient of the forcing term). Induction on \(j\) proves that every coefficient of \(F_m\) is nonnegative. Multiplying by the appropriate factorial and recalling integer coefficients from (10) proves
\[
 E_{m,r}\in\mathbb Z_{\geq0}[U,V,X,Y]\qquad(m,r\geq0).
 \tag{13}
\]

One may also read (12) as a subtraction-free integer recurrence. With \((j)_a=j(j-1)\cdots(j-a+1)\) and \((j)_0=1\), it is
\[
\begin{aligned}
 E_{m,r+1}
 &=\sum_{a=0}^r(m+r)_a(XV^a+YU^a)E_{m,r-a}
     +G_{m,r},\\
 G_{m,r}
 &=\begin{cases}
 0,&m=0,\\[2pt]
 \displaystyle\frac{(m+r)!}{(m-1)!}
          \sum_{i=0}^{r+1}U^i V^{r+1-i}, &m\geq1 .
 \end{cases}
\end{aligned}
 \tag{14}
\]
This is valid also for \(r=0\), and follows by multiplying the coefficient of \(z^{m+r}\) in (12) by \((m+r)!\).

## 4. From consecutive minors to all moments

We recall two standard facts about total positivity and give short proofs for the specific matrices used here; the general production-matrix theorem is [5, Theorem 9.4], and the corresponding tridiagonal criterion is, for example, stated in [6, Section 3] and [7, Lemma 7.6].

**Lemma 2.** If a tridiagonal matrix has coefficientwise nonnegative entries and all its consecutive principal minors have nonnegative coefficients, then it is coefficientwise totally positive.

**Proof.** Consider a minor with finite increasing index sets \(I,J\) of the same size. If \(I=J\), split the common set into consecutive runs; the submatrix is block diagonal and the determinant is a product of the prescribed principal minors. Otherwise let \(a\) be the smallest index in the symmetric difference of \(I,J\), and let \(S\) be their common indices below \(a\). Suppose \(a\in I\setminus J\). Any nonzero term of the determinant must map the \(|S|+1\) rows in \(S\cup\{a\}\) into distinct columns. There are only \(|S|\) columns below \(a\), and no column equal to \(a\). By tridiagonality the only possible edge from these rows to a column above \(a\) is \(a\) to \(a+1\). Hence the minor vanishes if \(a+1\notin J\); otherwise every nonzero term uses that edge, and all rows in \(S\) match the columns in \(S\). The forced edge has position \(|S|+1\) on both sides, so its cofactor has positive sign. The determinant factors into the principal minor on \(S\), the entry \(T_{a,a+1}\), and a remaining smaller minor with indices \(I\setminus(S\cup\{a\})\) and \(J\setminus(S\cup\{a+1\})\). The case \(a\in J\setminus I\) follows by transposition. Induction on minor size proves the lemma. \(\square\)

By (8), (9) and (13), \(T\) satisfies Lemma 2. Define its output matrix \(O\) over the abstract polynomial ring by \(O_{r,k}=(T^r)_{0,k}\). This is well defined since each row of \(T\) has finite support. It is lower triangular, and from (4) the mixed coefficients for the normalized polynomials are precisely its entries after substitution (7): multiplication by \(x\) in the monic basis uses the three entries in (9). In particular \(O_{0,k}\) is 1 at \(k=0\) and 0 otherwise.

**Lemma 3.** The matrix \(O\) is coefficientwise totally positive.

**Proof.** Let \(O^{[N]}\) denote its leading square block with indices \(0,\ldots,N\). For \(N\geq1\), let \(W_N\) have first row \((1,0,\ldots,0)\) and remaining rows the block of \(T\) on rows \(0,\ldots,N-1\), columns \(0,\ldots,N\). We have the finite matrix identity
\[
 O^{[N]}=
 \begin{pmatrix}1&0\\0&O^{[N-1]}\end{pmatrix} W_N,
 \tag{15}
\]
by \(O_{r+1,k}=\sum_{i=0}^r O_{r,i}T_{i,k}\) for \(r<N\). Each minor of \(W_N\) is a minor of the corresponding block of \(T\) if row 0 is absent, is zero if row 0 is present but column 0 absent, or equals a smaller minor of \(T\) by expansion along its first row. Thus \(W_N\) is coefficientwise totally positive. The block diagonal matrix in (15) is coefficientwise totally positive whenever \(O^{[N-1]}\) is. The Cauchy--Binet identity expresses any minor of their product as a sum of products of nonnegative minors. Starting with \(O^{[0]}=(1)\), induction proves the assertion for every \(N\), and hence for \(O\). \(\square\)

For partitions in (1), let \(r_i=\lambda_i+n-i\) and \(s_j=\mu_j+n-j\). Both lists are strictly decreasing. Reversing the rows and columns simultaneously multiplies the determinant by the square of the reversing sign, namely 1. Thus from Lemma 3,
\[
 \det(O_{r_i,s_j})_{i,j=1}^n\in\mathbb Z_{\geq0}[U,V,X,Y].
 \tag{16}
\]
Substitute (7), which preserves integer coefficientwise nonnegativity. In the rational function field, (6) and determinant row and column scaling give
\[
 \begin{aligned}
 \det(O_{r_i,s_j})_{i,j=1}^n
 &=D^{\sum_i r_i-\sum_j s_j}\det(\sigma^Z_{r_i,s_j})_{i,j=1}^n\\
 &=D^{|\lambda|-|\mu|}M^Z_{\lambda,\mu}(\xi;\alpha,\beta,\gamma,\delta;1).
 \end{aligned}
 \tag{17}
\]
Here (6) is interpreted as zero on the entries with \(r_i<s_j\), with \(D\ne0\) in the rational function field. This proves the polynomial inclusion in (3).

## 5. Nonvanishing and minimality

If \(\mu\not\subseteq\lambda\), some \(r_i<s_i\). With the index lists reversed to increasing order, the first \(i'\) rows, for the corresponding index \(i'\), have support in at most \(i'-1\) of the selected columns. This follows from lower triangularity and \(r'_{i'}<s'_{i'}\) for the reversed lists \(r',s'\). No determinant term is nonzero, so (1) vanishes.

Assume \(\mu\subseteq\lambda\). We show the abstract polynomial in (16) is nonzero, independently of the original parameters. Specialize \(U=V=0\) (still retaining the independent \(X,Y\)). Then \(c_j=0\) and \(b_j=X+Y\) for all \(j\), so
\[
 O_{r,s}=\binom{r}{s}(X+Y)^{r-s}\quad(r\geq s),
 \qquad O_{r,s}=0\quad(r<s).
 \tag{18}
\]
For the ascending lists \(r',s'\), we have \(0\leq s'_i\leq r'_i\) and each list strictly increases. The determinant \(\det(\binom{r'_i}{s'_j})\) is positive. To see this, use the standard nonintersecting-path argument: \(\binom{r'_i}{s'_j}\) counts paths from \((-r'_i,0)\) to \((0,s'_j)\) with steps \((1,0),(1,1)\). Intersecting path tuples in the determinant expansion cancel by swapping the two tails at a distinguished intersection (the Lindström--Gessel--Viennot lemma). Nonidentity endpoint permutations cannot give disjoint paths: for an inversion \(i<j\), path \(j\) weakly lies above path \(i\) at \(x=-r'_i\), but ends strictly below it at \(x=0\), forcing equality at an integer abscissa since each step changes height by at most one. The identity matching has a disjoint tuple: for each \(i\), take \(s'_i\) steps \((1,1)\) first, followed by \(r'_i-s'_i\) horizontal steps. At a common abscissa \(x\), its height is \(\min(s'_i,x+r'_i)\); both arguments are strictly greater for the larger index, so these paths have disjoint vertices. This gives at least one term with positive sign. Equivalently, when \(\mu=0\) the binomial determinant is a Vandermonde on the \(r'_i\), divided by the product of factorials \(0!,\ldots,(n-1)!\).

In the specialization (18), pulling out powers of \(X+Y\) in the determinant gives this positive integer times \((X+Y)^{|\lambda|-|\mu|}\). Consequently (16) is nonzero as an abstract polynomial. Since all of its coefficients are nonnegative and every polynomial in (7) is nonzero with nonnegative coefficients, its image under (7) is again nonzero, by expansion without cancellation.

Finally, let \(N\) be the polynomial in (17). Because it has nonnegative integer coefficients and is nonzero, its evaluation at \(\xi=\alpha=\beta=\gamma=\delta=1\) is strictly positive. At the same values \(D=0\). Thus \(D\) cannot divide \(N\) in the polynomial ring. This evaluation is of the polynomial \(N\), not of the possibly singular original moment. It follows that the known denominator \(D^{|\lambda|-|\mu|}\) of (17) is indeed minimal under the sign convention of [2]. This proves all claims of Theorem 1, including \(\lambda=\mu\), where the determinant is 1. \(\square\)

## 6. Prior work, boundaries and checks

The recurrence (5), the underlying definition of the mixed moment, the denominator formula, and the general total-positivity tools are prior results. The specific new step here is the use of (7) and the positive formal equation (12) to obtain all the normalized mixed minors at \(q=1\) with arbitrary fugacity. In related work on refined Eulerian polynomials, Zhu [8, Section 5.5, Proposition 5.10] considers the same abstract Catalan--Stieltjes recurrence: with his parameters \((a_1,b_0\ell,a_2,b_2\ell)=(U,V,Y,X)\), where \(\ell\) is his auxiliary weight, the diagonal is \(X+Y+j(U+V)\) and the subdiagonal is \(j((j-1)UV+UX+VY)\). His positivity result there carries the restriction that one of \(a_2,b_2,a_1-a_2,b_0-b_2\) is zero. That hypothesis is not satisfied for general ASEP data (7), so we use the direct proof of the consecutive minors rather than invoke that restricted result. This note makes no separate claim about Eulerian polynomials.

The literature check covered the exact original conjecture and the modern explicitly normalized form, the 2026 one-column result, the prior two endpoint cases with \(\xi=1\), related specialized Askey--Wilson positivity, and production-matrix total positivity. Cho [9, Section 2.3 and Theorem 5.1] treats different, specialized Askey--Wilson parameters, rather than arbitrary ASEP data at \(q=1\). In a bounded GitHub-first search, the relevant pinned files were problem listings in the public repositories Javiops/open-lemma and AccelerateHumanity/open-math-swarm and a bibliography on Jang Soo Kim's author page, not an identified proof of the scope (3). Further targeted ordinary scholarly searches did not locate a result with this exact scope. This is a limited priority check, not an assertion of absolute novelty.

No result is claimed for indeterminate \(q\), for \(q=0\) with arbitrary fugacity, or for any specialization of standard Macdonald or Jack coefficients. The counterexample for unrestricted skew data with indeterminate \(q\) in [2, Example 4.6] does not contradict (3).

The accompanying standalone Python checker performs finite exact symbolic checks of the two continuant recurrences (10) and (14), all square minors of small production and output matrices over four independent variables, and numerical rational-function checks of the normalization (6), (17) against (5). It also checks nonvanishing at \(D=0\) for several admissible minors, zero outside containment, and the earlier \(\xi=q=1\) product formula of [2, Proposition 5.8]. These are regressions and consistency tests only; the argument in Sections 2--5 proves the infinite families.

## References

[1] S. Corteel and L. K. Williams, *Macdonald--Koornwinder moments and the two-species exclusion process*, Selecta Math. (N.S.) **24** (2018), 2275--2317. DOI [10.1007/s00029-017-0375-x](https://doi.org/10.1007/s00029-017-0375-x); author's revised [arXiv:1505.00843v3](https://arxiv.org/abs/1505.00843v3), Definition 4.2, Conjecture 4.4, Corollary 8.8.

[2] Y. Cho, D. Kim, J. S. Kim, H. Lee, J. Liu and M. Song, *An explicit formula for Koornwinder moments and Rains' positivity conjecture*, preprint, 12 June 2026, [arXiv:2606.14241v1](https://arxiv.org/html/2606.14241v1), especially Corollary 3.8, Definition 4.2, Conjectures 4.4 and 4.7, Corollary 5.10, Theorems 6.2--6.3, Proposition 6.4 and Remark 6.8.

[3] S. Corteel, O. Mandelshtam and L. K. Williams, *Combinatorics of the two-species ASEP and Koornwinder moments*, Adv. Math. **321** (2017), 160--204, [arXiv:1510.05023](https://arxiv.org/abs/1510.05023), one-row moments and rhombic staircase tableaux.

[4] Y. Cho, D. Kim and J. S. Kim, *Askey--Wilson polynomials with ASEP parameters*, preprint, 21 September 2026, [arXiv:2609.24091v1](https://arxiv.org/html/2609.24091v1), Conjecture 2.4 and Theorem 3.1.

[5] M. Pétréolle, A. D. Sokal and B.-X. Zhu, *Lattice paths and branched continued fractions: An infinite sequence of generalizations of the Stieltjes--Rogers and Thron--Rogers polynomials, with coefficientwise Hankel-total positivity*, Mem. Amer. Math. Soc. **291** (2023), no. 1450, [arXiv:1807.03271v2](https://arxiv.org/html/1807.03271v2), Proposition 9.3 and Theorem 9.4 (production matrices).

[6] B.-X. Zhu, *Stieltjes moment properties and continued fractions from combinatorial triangles*, Adv. Appl. Math. **130** (2021), 102232, [arXiv:2007.14924v2](https://arxiv.org/abs/2007.14924v2), Section 3 (tridiagonal matrices).

[7] C. Xu and J. Zeng, *The (p,q)-analogues of bi-Stirling Eulerian polynomials via continued fractions*, [arXiv:2609.14386v1](https://arxiv.org/html/2609.14386v1), Lemma 7.6 (tridiagonal criterion).

[8] B.-X. Zhu, *Coefficientwise Hankel-total positivity of the row-generating polynomials for the output matrices of certain production matrices*, Adv. Math. **447** (2024), 109695, DOI [10.1016/j.aim.2024.109695](https://doi.org/10.1016/j.aim.2024.109695), [arXiv:2202.03793v2](https://arxiv.org/html/2202.03793v2), Theorem 2.1 and Section 5.5, Proposition 5.10.

[9] Y. Cho, *Positivity and multivariate extensions of two-parameter Askey--Wilson moments*, preprint, November 2026, [arXiv:2611.30684v1](https://arxiv.org/html/2611.30684v1), Section 2.3 and Theorem 5.1.
