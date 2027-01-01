---
title: "The three-row case of Sokal's Hadamard Jacobi–Trudi positivity conjecture"
author: "Mathematical research notes"
date: "2027-01-01"
---

**Status.** A partial result on a publicly stated conjecture. We prove all three-row cases (with the indexing convention specified below), and a coefficient restriction valid for minors of arbitrary order. We do not claim the unrestricted conjecture, positivity of the Schur-basis expansion in the original alphabets, or the stronger immanant conjectures. The proof is mathematical; the accompanying exact-arithmetic checks illustrate and independently test its identities, but are not the proof. This is an internally reviewed research note, not a claim of external peer review or absolute priority.

# 1. Problem and result

Write \(e_j(x)\) for the elementary symmetric function of degree \(j\) in an alphabet \(x\), with \(e_0(x)=1\) and \(e_j(x)=0\) for \(j<0\). We use the convention of Angarone, Kim, Oh and Soskin [1]: for partitions \(\mu\subseteq\lambda\), padded by zeros to length \(n\), set
\[
 E_{\lambda/\mu}(x)=(e_{\lambda_i-\mu_j-i+j}(x))_{1\leq i,j\leq n}.
\]
Thus the indexing skew shape is the conjugate of the shape appearing in the usual symmetric-function identity \(\det E_{\lambda/\mu}(x)=s_{\lambda'/\mu'}(x)\). Here and below all alphabets are independent unless stated otherwise. The Hadamard product is entrywise. The question is whether
\[
 D_{\lambda/\mu}(x,y)=\det\big(E_{\lambda/\mu}(x)\mathbin{\circ}E_{\lambda/\mu}(y)\big)
\tag{1}
\]
has nonnegative coefficients in the ordinary monomials in \(x,y\), equivalently is positive in the product monomial symmetric-function basis. This conjecture was proposed by Alan Sokal in a 2024 talk [2]; Richard Stanley explicitly stated it and a stronger conjecture on MathOverflow in July 2024 [3]. It is Conjecture 1.1 of [1, p. 2], where it is stated for every minor of the infinite Toeplitz matrix \((e_{j-i}(x)e_{j-i}(y))_{i,j\geq 0}\).

A proof claimed in the first version of [4] was withdrawn by the authors in April 2025: their arXiv withdrawal notice states that the map in their Theorem 3.2 is not a bijection. The later paper [1, Theorem 1.3] proves the stronger Schur-positivity conclusion for the immanants considered there, provided that each indexing shape avoids a \(3\times2\) block of cells. Its Proposition 3.17 slightly extends the multiple-shape case through essentially avoiding collections. Proposition 3.18 identifies an obstruction to sign-reversing injections preserving the underlying lattice-path edge multiset. It does not disprove the monomial-positivity conjecture. In particular, [1, p. 2] states that the product determinant indexed by \((2,2,2)\) is not Schur-positive. The distinction between Schur positivity and monomial positivity is essential here.

**Theorem 1.** Let \(n\geq3\). Every coefficient of (1) for which each variable of both alphabets has exponent in
\[
\{0,1,n-1,n\}
\tag{2}
\]
is nonnegative. This assertion holds for every \(\mu\subseteq\lambda\) padded to length \(n\), and more generally for every order-\(n\) minor of \((e_{j-i}(x)e_{j-i}(y))\).

**Corollary 2.** Sokal's conjecture holds for every minor of order at most three. Equivalently it holds for all skew shapes with at most three rows in the indexing convention above, without any block-avoidance assumption.

For order three, every exponent in any product of three elementary symmetric functions is at most three, so (2) includes all possible nonzero coefficients. Smaller minors already follow from [1, Theorem 1.3]; alternatively a minor may be padded by adding separated indices to give a block upper-triangular matrix with extra diagonal entries \(e_0(x)e_0(y)=1\). In particular Theorem 1 includes all triples of row lengths, all skew inner shapes, and arbitrarily large shapes containing a \(3\times2\) block. For \(n\geq4\) it does not address monomials with intermediate exponents \(2,\ldots,n-2\).

The proof works directly with the coefficients and does not use a path edge-multiset-preserving involution. Its main ingredient is a coefficientwise total nonnegativity statement for a bilateral exponential kernel. A related public computation [5] proves factorial pair-balancing sufficient conditions at large dimension relative to a fixed shape and reports unit-weight checks through 18 boxes in a different balanced-array framework. Neither the criterion depending on the fixed shape nor those finite unit-weight checks is the general three-row coefficient result here. The elementary Laguerre approximation used below is classical; we give the required proof so that no additional result on Hadamard products is assumed.

# 2. Coefficientwise Toeplitz products

Let \(R=\mathbb R[a,b,c,d]\), ordered by coefficientwise nonnegativity. When a Laurent polynomial \(f(z)=\sum_{q\in\mathbb Z} f_q z^q\) has coefficients in \(R\), write \(T(f)=(f_{j-i})_{i,j\in\mathbb Z}\) for its bilateral Toeplitz matrix. We call it coefficientwise totally nonnegative if the determinant of every finite square submatrix with increasing row and column indices has nonnegative coefficients. We use real coefficients because the auxiliary factors will have positive real constants. All final coefficients are integers by definition.

If \(T(f),T(g)\) are coefficientwise totally nonnegative and \(f,g\) have finite Laurent support, then \(T(fg)=T(f)T(g)\) is coefficientwise totally nonnegative. Indeed, for a given finite choice of row indices and column indices, only finitely many intermediate indices contribute to the matrix product, owing to the finite Laurent support. The ordinary finite Cauchy–Binet formula expresses its minor as a finite sum of products of minors of the two matrices, in increasing intermediate index order. All terms have nonnegative coefficients. Multiplication of a symbol by a positive constant, or by \(z^r\) for an integer \(r\), preserves this property. The latter either acts as a column-index shift or is the permutation-shift matrix on the integer line, with all minors nonnegative.

We will also use a coefficientwise limit. Suppose each coefficient of \(z^q a^i b^j c^k d^l\) of a sequence of Laurent symbols converges to a finite real number, and every limiting entry is a formal power series in \(a,b,c,d\) supported on nonnegative exponents. For each finite minor and each fixed ordinary monomial in these four parameters, its determinant coefficient depends by a finite sum of products only on entry coefficients with parameter exponents bounded coordinate by coordinate by that monomial. Consequently coefficientwise total nonnegativity persists under such limits. We do not assert convergence of infinite matrix products of unrestricted matrices.

## 2.1. A tridiagonal lemma

**Lemma 3.** For any \(\kappa\geq0\), the Laurent symbol
\[
 1+\kappa P(z),\qquad P(z)=(az+d)(b/z+c)=ab+cd+ac z+bd/z,
\tag{3}
\]
has a coefficientwise totally nonnegative Toeplitz matrix.

*Proof.* Its diagonal is \(s=1+\kappa(ab+cd)\), upper diagonal \(p=\kappa ac\), lower diagonal \(q=\kappa bd\). All other entries vanish. First consider an arbitrary \(k\times k\) minor with increasing integer row indices \(r_1<\cdots<r_k\) and column indices \(c_1<\cdots<c_k\). In discussing the indices \(c_i\) here, the unsubscripted letter \(c\) in (3) is still the polynomial parameter.

A potentially nonzero determinant term corresponds to a permutation \(\sigma\) satisfying \(|r_i-c_{\sigma(i)}|\leq1\) for every \(i\). An inversion \(i<j\), \(c_{\sigma(i)}>c_{\sigma(j)}\), forces
\[
 r_j=r_i+1,\qquad c_{\sigma(i)}=r_i+1,\qquad c_{\sigma(j)}=r_i.
\tag{4}
\]
Indeed, \(c_{\sigma(i)}\leq r_i+1\) and \(c_{\sigma(j)}\geq r_j-1\); combining these with integrality and strict order of both index lists gives (4). Thus the inverted rows are consecutive positions in their sorted list and the inverted columns are consecutive positions in theirs. No two inversions can share a position: two consecutive-position inversions sharing one position would force a nonconsecutive-position inversion, which (4) forbids. Correcting such an inversion preserves admissibility and cannot change the inversion status of any comparison with an outside position, since both adjacent values are interchanged. Correcting every inversion therefore gives the identity permutation, and the original permutation was a product of disjoint adjacent transpositions relative to that identity.

If the identity term is not potentially nonzero, the preceding argument shows that the minor is zero. Otherwise, a swap at positions \(i,i+1\) is permitted precisely when
\[
 r_i=c_i,\quad r_{i+1}=c_{i+1}=r_i+1.
\tag{5}
\]
Conversely any disjoint collection of such swaps is admissible. Partition the aligned positions \(r_i=c_i\) into maximal runs of consecutive positions having consecutive integer indices. Each run of length \(m\) contributes the determinant \(D_m\) of the \(m\times m\) tridiagonal principal block: the expansion is exactly the sum over disjoint swaps within that run, each of sign minus. Every unmatched position is forced to contribute either \(p\) or \(q\). The minor thus factors into the corresponding \(D_m\)'s times a monomial in \(p,q\). This also handles singleton runs and the empty minor.

Set \(D_0=1\). Expansion of the last row gives \(D_1=s\) and
\[
 D_m=sD_{m-1}-pqD_{m-2}\quad(m\geq2).
\]
For the present values of \(s,p,q\), this recurrence gives the formal generating identity
\[
\begin{aligned}
 \sum_{m\geq0}D_m t^m
 &=\frac1{1-(1+\kappa ab+\kappa cd)t+\kappa^2abcd\,t^2}\\
 &=\frac1{(1-\kappa ab\,t)(1-\kappa cd\,t)-t}\\
 &=\sum_{j\geq0}\frac{t^j}{(1-\kappa ab\,t)^{j+1}(1-\kappa cd\,t)^{j+1}}.
\tag{6}
\end{aligned}
\]
Each coefficient of \(t^m\) on the last line is a finite sum of nonnegative multiples of monomials in \(a,b,c,d\), by the binomial series. Hence every \(D_m\) is coefficientwise nonnegative. This proves the lemma, including the degenerate \(\kappa=0\) case. \(\square\)

A one-sided linear Laurent symbol \(A+Bz\) or \(A+B/z\), with coefficientwise nonnegative \(A,B\), also has a coefficientwise totally nonnegative Toeplitz matrix: an admissible nonidentity permutation would have an inversion, but the opposite off-diagonal positions required by (4) cannot both occur. Thus any minor has at most the identity term, which has nonnegative sign. The same conclusion holds for powers of such symbols, by the finite convolution rule.

## 2.2. Positive-root polynomial approximation

For an integer \(h\geq0\), define the formal series
\[
 F_h(T)=\sum_{m\geq0}\frac{T^m}{m!(m+h)!}.
\tag{7}
\]
**Lemma 4.** For every \(h\geq0\), every finite minor of the matrix \(T(F_h(P(z)))\) is coefficientwise nonnegative as a formal power series in \(a,b,c,d\).

*Proof.* For positive integers \(N\), use the finite polynomial approximations
\[
 F_{h,N}(T)=\sum_{m=0}^N\frac{\binom Nm (T/N)^m}{(m+h)!}.
\tag{8}
\]
For each fixed degree \(m\), the coefficient in (8) tends to that in (7). The generalized Laguerre polynomial
\[
 L_N^{(h)}(x)=\sum_{m=0}^N\binom{N+h}{N-m}\frac{(-x)^m}{m!}
 =\frac{x^{-h}e^x}{N!}\frac{d^N}{dx^N}(e^{-x}x^{N+h})
\tag{9}
\]
satisfies
\[
 F_{h,N}(T)=\frac{N!}{(N+h)!}L_N^{(h)}(-T/N).
\tag{10}
\]
Formula (9) follows by differentiating the product, and (10) follows by comparing each coefficient.

For completeness, (9) implies that all \(N\) roots of \(L_N^{(h)}\) are simple and lie in \((0,\infty)\). Indeed, for any polynomial \(g\) of degree less than \(N\), repeatedly integrating by parts gives
\[
 \int_0^\infty g(x)L_N^{(h)}(x)x^h e^{-x}\,dx=0.
\]
There are no boundary contributions: derivatives of order at most \(N-1\) of \(e^{-x}x^{N+h}\) vanish at zero, and the exponential dominates polynomial growth at infinity. If there were fewer than \(N\) distinct sign-changing roots of \(L_N^{(h)}\) in \((0,\infty)\), take \(g\) to be the product of the linear factors at those roots. The product \(g L_N^{(h)}\) would have constant sign on the positive real line and would not vanish identically, contradicting the displayed orthogonality with its strictly positive weight. The degree is exactly \(N\), so there are \(N\) distinct positive roots. In particular (10), with its positive constant term, factors as
\[
 F_{h,N}(T)=\frac1{h!}\prod_{j=1}^N(1+\kappa_j T),\qquad \kappa_j>0.
\tag{11}
\]
The constants \(\kappa_j\) may depend on \(h,N\); no uniform root estimates are needed.

Substituting (3) into (11), each factor has a coefficientwise totally nonnegative Toeplitz matrix by Lemma 3, hence their finite convolution does also. Every monomial of \(P(z)\) has total parameter degree two. Thus, for fixed parameter exponents, only finitely many values of \(m\) in (7) can contribute after substitution. The coefficientwise limit of the matrices of the finite Laurent symbols \(F_{h,N}(P(z))\) is well defined and agrees with \(T(F_h(P(z)))\). Applying the finite-minor limit observation preceding Lemma 3 proves the result. \(\square\)

# 3. The exponential kernel

Let \(A,B\) be arbitrary integers, and for \(r\in\mathbb Z\) put
\[
 K_r=[w^{r-A}]\exp(aw+b/w)\,[v^{r-B}]\exp(cv+d/v).
\tag{12}
\]
The two coefficient extractions involve different auxiliary Laurent variables. Their results are multiplied as formal power series in the four nonnegative-exponent parameters \(a,b,c,d\). For each fixed parameter monomial there is at most one value of \(r\) in (12) that contributes; this makes the bilateral generating symbol well defined in the coefficientwise sense.

**Theorem 5 (exponential-kernel total nonnegativity).** Every finite ordered minor of \((K_{j-i})_{i,j\in\mathbb Z}\) is coefficientwise nonnegative in \(a,b,c,d\), for all integers \(A,B\).

*Proof.* Set \(h=A-B\), \(X=az+d\), and \(Y=b/z+c\). We calculate the bilateral symbol of (12) using formal constant-term extraction, denoted by \(\operatorname{CT}_w\):
\[
\begin{aligned}
 \sum_{r\in\mathbb Z}K_r z^r
 &=z^A\operatorname{CT}_w\big[w^{h}\exp(azw+b/(zw))\exp(c/w+dw)\big]\\
 &=z^A\operatorname{CT}_w\big[w^h\exp(Xw+Y/w)\big].
\tag{13}
\end{aligned}
\]
To see the first equality, the coefficient of \(w^p\) from the first exponential and that of \(w^{-q}\) from the second one contribute to the constant term precisely when \(h+p-q=0\). Since \(p=r-A\), \(q=r-B\), this is precisely the alignment required in (12); the power of \(z\) is \(A+p=r\).

If \(h\geq0\), expansion of the last expression gives
\[
 \sum_{r\in\mathbb Z}K_r z^r=z^A Y^h\sum_{m\geq0}\frac{(XY)^m}{m!(m+h)!}=z^A Y^h F_h(P(z)).
\tag{14}
\]
If \(h<0\), let \(g=-h\); then the corresponding expression is
\[
 \sum_{r\in\mathbb Z}K_r z^r=z^A X^g F_g(P(z)).
\tag{15}
\]
The sign of \(h\) matters: (14) uses the coefficient with the additional powers of \(Y\), while (15) uses the additional powers of \(X\).

The monomial shift \(z^A\), either one-sided linear factor \(X,Y\) and its finite powers, and every finite Laguerre approximation of \(F_{|h|}(P(z))\) have coefficientwise totally nonnegative Toeplitz matrices by Section 2. Their finite products have the same property. Now pass to the coefficientwise limit, using precisely the argument of Lemma 4 with the fixed finite prefactor. Each entry coefficient and each finite-minor coefficient converges; all limiting coefficients are nonnegative. The limiting symbol is (13) by (14) or (15), which proves the theorem. \(\square\)

# 4. Extracting monomial coefficients in the Jacobi–Trudi determinants

Fix \(n\geq3\). We first prove the coefficient statement for an arbitrary order-\(n\) minor. The special case (1) follows either directly below or by the index translation explained at the end of the proof.

Let \(\xi\), respectively \(\eta\), be a monomial in the alphabet \(x\), respectively \(y\), obeying (2). These are actual ordinary monomials, not sums over variable permutations. Let
\[
 (s,t,u),\quad (s',t',u')
\]
be the numbers of named variables occurring with exponents \(1,n-1,n\) in \(\xi,\eta\), respectively. Variables with exponent zero are omitted. Thus \(s,t,u,s',t',u'\) are nonnegative integers. Set
\[
 A=t+u,\quad B=t'+u'.
\tag{16}
\]
We make this choice from the target monomials before extracting any auxiliary coefficients; in particular \(A,B\) are fixed integers throughout the extraction.

For any sequence of integers \(r_1,\ldots,r_n\), consider \(\prod_i e_{r_i}(x)\). In its expansion, each variable of \(\xi\) with exponent one must belong to exactly one factor, each variable with exponent \(n-1\) must be absent from exactly one factor, and each variable with exponent \(n\) must belong to all factors. Every such assignment uniquely determines a term of the product. If \(p_i\) is the number of singleton variables assigned to factor \(i\), and \(q_i\) the number of \((n-1)\)-fold variables omitted from factor \(i\), the number of distinct variables in factor \(i\) is exactly
\[
 r_i=A+p_i-q_i.
\tag{17}
\]
The integers \(p_i,q_i\) are nonnegative and \(\sum_i p_i=s\), \(\sum_i q_i=t\). For fixed counts the number of assignments of the named variables is
\[
 \frac{s!t!}{\prod_i p_i!q_i!}.
\]
This counts each elementary-symmetric monomial once, because an individual factor contains no repeated variable. A negative \(r_i\) cannot arise in (17) since \(q_i\leq t\) and \(A=t+u\); the convention \(e_{r_i}=0\) is thus also respected. Similarly impossible degree or support constraints make the assignment count zero.

The exponential in (12) has the expansion
\[
 [w^{r_i-A}]\exp(aw+b/w)=\sum_{\substack{p_i,q_i\geq0\\p_i-q_i=r_i-A}}\frac{a^{p_i}b^{q_i}}{p_i!q_i!}.
\]
It follows that
\[
 [\xi]\prod_{i=1}^n e_{r_i}(x)
 =s!t![a^s b^t]\prod_{i=1}^n[w^{r_i-A}]\exp(aw+b/w).
\tag{18}
\]
There is an identical formula in \(y\) with \(c,d,B,s',t'\). The counts \(u,u'\) do not introduce factorials because the corresponding named variables have no choice: they appear in every factor. Formula (18) remains valid for an empty target monomial and for zero degree factors.

Now let \(i_1<\cdots<i_n\), \(j_1<\cdots<j_n\) be increasing integer indices. For the minor
\[
 D=\det(e_{j_v-i_u}(x)e_{j_v-i_u}(y))_{1\leq u,v\leq n},
\]
expand by permutations and use (18) for each term with \(r_u=j_{\sigma(u)}-i_u\). The independent coefficients in the two original alphabets become independent coefficient extractions in \(a,b,c,d\). For the fixed choices (16) the product of the two exponential coefficients is exactly the kernel (12). Therefore
\[
 [\xi\eta]D=s!t!s'!t'![a^s b^t c^{s'}d^{t'}]\det(K_{j_v-i_u})_{1\leq u,v\leq n}.
\tag{19}
\]
The determinant on the right is coefficientwise nonnegative by Theorem 5. The factorials are positive, so (19) proves the desired nonnegativity. The left side is an integer, even though auxiliary approximations in the proof used positive real constants.

For (1), let \(x_i^{\mathrm{ind}}=\lambda_i-i\) and \(y_j^{\mathrm{ind}}=\mu_j-j\). Both index sequences are strictly decreasing. The entries are \(e_{x_i^{\mathrm{ind}}-y_j^{\mathrm{ind}}}(x)e_{x_i^{\mathrm{ind}}-y_j^{\mathrm{ind}}}(y)\). Transposing and then reversing both row and column orders gives an increasing-index minor of the bilateral Toeplitz matrix, with no net change of determinant sign. If desired, shift both index lists by the same integer to make them nonnegative; the entries depend only on their differences. Thus the argument applies exactly to (1), including inner shapes and padding by zeros. Conversely arbitrary finite increasing index lists define the Toeplitz minors already covered by (19).

Finally, every coefficient of a determinant of order three is zero whenever either monomial includes a variable to exponent greater than three, because each individual determinant term is a product of exactly three elementary symmetric functions in that alphabet. All other monomials satisfy (2) for \(n=3\). This proves Corollary 2 for all independent finite alphabets. Each coefficient of the symmetric functions in countably many variables is determined by such a finite alphabet specialization, so the same proof gives the symmetric-function statement. \(\square\)

# 5. Scope and independent checks

In the convention of [1], the shapes \((L,L,L)\) with \(L\geq2\) are concrete examples not covered by their \(3\times2\)-avoidance assumption. Here the row number remains three and the row lengths may grow arbitrarily. Theorem 1 is uniform in these lengths, the inner partitions, the number of variables, and the target exponents in (2); it is not an assertion obtained by checking finitely many shapes. For larger determinants, (19) also treats every supported monomial for which each individual exponent is one of the two nontrivial extremes, or the full row number, even when the corresponding shape contains arbitrarily many forbidden blocks. The hypothesis is on the target monomial, not on the number of available variables or on the numerical specialization of the alphabets.

The companion program `verify.py` uses only the Python standard library and exact integer and rational arithmetic. It checks the tridiagonal minor factorization on a finite grid, compares independent expansions of the exponential coefficient kernel and its factor-symbol expression for both signs of the shift difference, and directly evaluates families of monomial coefficients by assignments of the named variables to rows. A separate exponential-kernel coefficient extraction is compared with these direct counts on selected minors. These computations are regression tests, not a finite reduction of the conjecture. The proof above establishes the unlimited parameters.

# References

[1] R. Angarone, J. S. Kim, J. Oh and D. Soskin, *Hadamard products of dual Jacobi–Trudi matrices*, arXiv:2511.08969v1, 12 November 2025. Conjectures 1.1–1.2 and Theorem 1.3 (p. 2), Remark 2.1 (p. 4), Propositions 3.17–3.18 (pp. 21–24), and Section 5 (p. 27). [Actual paper](https://arxiv.org/pdf/2511.08969v1).

[2] A. D. Sokal, *Some positivity conjectures for symmetric functions motivated by classical theorems from the analytic theory of polynomials*, talk at The Many Combinatorial Legacies of Richard P. Stanley, June 3–7, 2024. [Public talk recording](https://www.youtube.com/watch?v=6032p4o-_RQ). The attribution and scope also appear in [1, reference 16] and [3].

[3] R. P. Stanley, *An m-positivity conjecture related to bivariate Jacobi-Trudi matrices*, MathOverflow question 475478, 21 July 2024. [Actual question](https://mathoverflow.net/questions/475478/an-m-positivity-conjecture-related-to-bivariate-jacobi-trudi-matrices). The numbered formulation used here is that of [1], not Stanley's stronger conjecture about images of the monomial basis.

[4] J. S. Kim and J. Oh, *Total positivity of Hadamard product of dual Jacobi–Trudi matrices*, arXiv:2504.12583v2, 20 April 2025, withdrawn. [Actual withdrawal notice](https://arxiv.org/abs/2504.12583v2). This is not treated as a proof.

[5] ProgramComputer/open-math-research, *A terminating test for each skew minor of the balanced-array coefficients*, publicly available research repository, fixed revision `5518e19792170b6c9d400ce0878542ad8cc7a481`. [Actual fixed note](https://github.com/ProgramComputer/open-math-research/blob/5518e19792170b6c9d400ce0878542ad8cc7a481/topics/balanced-arrays/fixed-shapes/proof.md). This is a related public claim, not a journal publication or an independently certified resolution of Sokal's conjecture.
