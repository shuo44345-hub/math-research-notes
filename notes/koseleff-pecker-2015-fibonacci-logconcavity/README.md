---
title: "Log-concavity of Fibonacci-basis Conway coefficients under a spectral condition"
date: 2027-01-02
---

# 1. The problem and the three families

Koseleff and Pecker [1, Conjecture 6.1, p. 228] pose a unimodality conjecture for the Fibonacci-basis coefficients of the Conway polynomial of every oriented two-bridge link or knot. Their normalization is essential: these are neither the ordinary monomial coefficients of the Conway polynomial nor the absolute coefficients of the Alexander polynomial.

Write the Fibonacci polynomials as

$$
f_0(z)=0,\quad f_1(z)=1,\quad
f_{k+2}(z)=zf_{k+1}(z)+f_k(z).
$$

For a two-bridge link with Conway polynomial $\nabla_m$ of degree $m$ and nonzero leading coefficient $c_m$, define $\alpha_i$ by

$$
\nabla_m(z)=c_m\sum_{i=0}^{\lfloor m/2\rfloor}
(-1)^i\alpha_i f_{m+1-2i}(z),\qquad \alpha_0=1.
\tag{1}
$$

The conjecture asks for an index $n$ such that

$$
0\leq\alpha_0\leq\cdots\leq\alpha_n
\geq\alpha_{n+1}\geq\cdots\geq\alpha_{\lfloor m/2\rfloor}\geq0.
$$

The authors establish nonnegativity and the absence of internal zeros in Theorem 4.6; their equation (6) also gives a monotonicity between successive continuant prefixes. They report checks on the 131,839 two-bridge links and knots with at most 20 crossings. We use the continuant parametrization in their Section 3: the Conway polynomial of the oriented link represented by $C(2b_1,-2b_2,\ldots,(-1)^{m-1}2b_m)$ is the Euler continuant polynomial

$$
D_m(z)=b_m zD_{m-1}(z)+D_{m-2}(z),
\qquad D_0(z)=1,\quad D_1(z)=b_1 z,
\tag{2}
$$

for nonzero integers $b_1,\ldots,b_m$ (where each shorter continuant uses the corresponding prefix). In particular $c_m=\prod_{j=1}^m b_j$. Both parities of $m$ are included: even length gives a knot, odd length a two-component link in the indicated presentation. Our calculations retain the leading-coefficient normalization even for negative $c_m$.

The main result gives the stronger property of log-concavity, namely

$$
\alpha_i^2\geq\alpha_{i-1}\alpha_{i+1}
\quad\text{for}\quad 1\leq i<\lfloor m/2\rfloor ,
\tag{3}
$$

together with nonnegativity and no internal zeros, for three unbounded families. Such a sequence is unimodal because consecutive positive ratios are nonincreasing.

**Theorem 1.** Let $b_1,\ldots,b_m$ be arbitrary nonzero integers, and put $c_j=(b_j b_{j+1})^{-1}$ for $1\leq j<m$. Let $J$ be the $m$-by-$m$ complex symmetric tridiagonal matrix with zero diagonal and with both entries at positions $(j,j+1)$ and $(j+1,j)$ equal to any fixed square root of $c_j$. The sequence $\alpha$ in (1) satisfies (3), is nonnegative and has no internal zeros if any of the following holds:

1. Every eigenvalue of $J$ has absolute value at most one.
2. The signs of the $b_j$ alternate, that is, $b_j b_{j+1}<0$ for all $j<m$.
3. All $b_j$ have the same sign, and $|b_j b_{j+1}|\geq2$ for all $j<m$.

In particular, the first condition holds whenever

$$
|b_j b_{j+1}|\geq4\qquad(1\leq j<m).
\tag{4}
$$

This allows arbitrary sign patterns and arbitrary length. It includes all words with $|b_j|\geq2$, and also words having entries of magnitude one provided their neighbors satisfy (4). The second family places no lower bound beyond one on the magnitudes. The third family allows isolated unit magnitudes with all other entries arbitrary of the same sign. The spectral condition can hold even when the entrywise bound (4) fails. The one-term continuant is immediate, and the empty continuant has just coefficient one.

We do not claim the conjecture for all two-bridge links, or log-concavity of the normalized Fibonacci coefficients outside these hypotheses. In particular the following proof is not based on a numerical test of all sign patterns.

# 2. Symmetric polynomials from normalized continuants

Let $E_m(z)=D_m(z)/\prod_{j=1}^mb_j$, with $E_0=1$. Equation (2) becomes

$$
E_m(z)=zE_{m-1}(z)+c_{m-1} E_{m-2}(z),
\qquad E_0=1,\quad E_1=z.
\tag{5}
$$

Introduce a formal indeterminate $x$, put $q=-x^{-2}$, and set $z=x-x^{-1}=x(1+q)$. Then

$$
P_m(q)=x^{-m}E_m(x-x^{-1})
$$

is a polynomial in $q$. Indeed its recurrence and initial values are

$$
P_m(q)=(1+q)P_{m-1}(q)-c_{m-1}qP_{m-2}(q),
\qquad P_0=1,\quad P_1=1+q.
\tag{6}
$$

For $f_{r+1}(x-x^{-1})$, the analogous normalized polynomial is $1+q+\cdots+q^r$, by the same recurrence with every $c_j=1$. Hence substituting into (1) gives

$$
P_m(q)=\sum_{i=0}^{\lfloor m/2\rfloor}
\alpha_i q^i(1+q+\cdots+q^{m-2i}),
\quad
(1-q)P_m(q)=\sum_{i=0}^{\lfloor m/2\rfloor}
\alpha_i(q^i-q^{m+1-i}).
\tag{7}
$$

The signs cancel because $(-1)^ix^{-2i}=q^i$. Thus $P_m$ is symmetric of degree $m$ (its first and last coefficients equal one), and $\alpha$ is its first-half consecutive difference sequence. For any symmetric polynomial $P$ of degree $d$, write

$$
\mathcal A(P)=([q^i](1-q)P(q))_{0\leq i\leq\lfloor d/2\rfloor}.
$$

All polynomial degrees in this notation are the actual degrees. In particular (7) says $\alpha=\mathcal A(P_m)$.

Let $F_m(t)=\det(tI-J)$; the choice of sign of the individual square roots has no effect on this characteristic polynomial. The tridiagonal determinant expansion gives

$$
F_m(t)=tF_{m-1}(t)-c_{m-1}F_{m-2}(t),\qquad F_0=1,\quad F_1=t.
$$

Here the principal initial submatrix is used at each shorter length. In particular $F_m$ has real coefficients and satisfies $F_m(-t)=(-1)^mF_m(t)$, whether or not the matrix $J$ is Hermitian. In the Laurent polynomial ring on an indeterminate $s$ with $q=s^2$, equation (6) is exactly

$$
P_m(q)=s^mF_m(s+s^{-1}).
\tag{8}
$$

This formula follows by the recurrence, so there is no choice of complex square-root branch for $q$. Nor does it require diagonalizability of $J$.

The eigenvalues of $J$, counted with algebraic multiplicity, occur in opposite and conjugate pairs. A pair $\lambda,-\lambda$ contributes to (8)

$$
s^2((s+s^{-1})^2-\lambda^2)
=1+(2-\lambda^2)q+q^2 .
\tag{9}
$$

A zero pair contributes $(1+q)^2$, and at most one zero remains unpaired, contributing $1+q$. When $\lambda^2$ is nonreal, combine (9) with its conjugate. With $a=2-\operatorname{Re}(\lambda^2)$ and $b=\operatorname{Im}(\lambda^2)$, the quartic factor is

$$
1+Aq+Bq^2+Aq^3+q^4,\qquad
A=2a,\quad B=a^2+b^2+2 .
\tag{10}
$$

If all eigenvalues have absolute value at most one, then every real $\lambda^2$ has $2-\lambda^2\geq1$. The nonreal-pair parameters satisfy

$$
1\leq a\leq3,\qquad
(a-2)^2+b^2\leq1,\qquad
A\geq2,\quad A\leq B\leq 2A-1 .
\tag{11}
$$

In fact $B-A=(a-1)^2+b^2+1>0$, and the disk inequality gives $B\leq4a-1=2A-1$.

For alternating signs, every $c_j<0$. Take the square roots as $i\sqrt{-c_j}$, where $i^2=-1$. Then $J$ is $i$ times a real symmetric matrix and every $\lambda^2$ is real and nonpositive. Thus (9) has middle coefficient at least two without imposing any spectral-radius restriction. Changing the chosen signs of the square roots leaves $F_m$ unchanged by its recurrence.

Finally, if (4) holds, every off-diagonal entry of $J$ has absolute value at most $1/2$, so the maximum row sum of entrywise absolute values is at most one. For an eigenvector with a coordinate of maximum absolute value, the eigenvalue equation at that coordinate proves $|\lambda|\leq1$. This proves the stated sufficient condition (4).

We now show that the operation $P\mapsto\mathcal A(P)$ has the required log-concavity on all products of the factors just described.

# 3. Convolution and the quadratic factor

Call a finite nonnegative sequence log-concave without gaps if its positive support is an interval and its adjacent log-concavity inequalities hold. These properties are unchanged by padding with zeros at either end. We use the classical elementary fact that convolution of two such sequences is log-concave without gaps. To recall a proof, extend each sequence by zero to all integer indices. The Toeplitz matrix with entries $u_{j-i}$ has nonnegative $2$-by-$2$ minors: writing the inequality for two rows and two columns gives a product of two middle-index entries at least the product of the two outer-index entries with the same sum; this follows by successive comparisons of ratios, and if the outer entries are both positive then the interval support contains the middle ones. For two such matrices their product has entries given by the convolution. Each $2$-by-$2$ minor of that product is a sum of products of $2$-by-$2$ minors by the elementary Cauchy–Binet identity, with only finitely many nonzero terms. Thus it is nonnegative. The convolution has interval support by adding the two intervals. This proves the claimed fact.

We shall always multiply the even-degree factors before the optional factor $1+q$. Suppose $P$ is symmetric of degree $2r$ and $\mathcal A(P)=(\alpha_0,\ldots,\alpha_r)$ is log-concave without gaps, with $\alpha_0=1$. Extend $\alpha$ by zero to all other indices. If $\delta_j=[q^j](1-q)P(q)$, symmetry gives

$$
\delta_j=\alpha_j\quad(0\leq j\leq r),\qquad
\delta_{2r+1-j}=-\alpha_j\quad(0\leq j\leq r).
\tag{12}
$$

Every $\delta_j$ outside these ranges is zero.

**Lemma 2.** Multiplication by $1+\mu q+q^2$ with $\mu\geq1$ preserves the property that $\mathcal A(P)$ is log-concave without gaps and starts at one, for $P$ symmetric of even degree.

**Proof.** Put $\beta=\mathcal A(P(1+\mu q+q^2))$. For $0\leq i\leq r$ we have

$$
\beta_i=\alpha_i+\mu\alpha_{i-1}+\alpha_{i-2}.
$$

The new final index is $r+1$, where (12) gives

$$
\beta_{r+1}=(\mu-1)\alpha_r+\alpha_{r-1}.
$$

Thus $\beta$ is the initial part of the ordinary convolution by $(1,\mu,1)$ with its final entry reduced by $\alpha_r$. That kernel is log-concave without gaps because $\mu\geq1$. The ordinary convolution is log-concave, and reducing only the last retained entry preserves every adjacent inequality (it can only decrease the right-hand side in the inequality at the preceding index). The new last entry is nonnegative, and it cannot create a gap in the positive support. The first entry stays one. This also covers $r=0$ using the zero-padding convention.

# 4. The quartic factor

**Lemma 3.** Let $P$ be as in Lemma 2. If $A\geq2$ and $A\leq B\leq2A-1$, then multiplication by

$$
R(q)=1+Aq+Bq^2+Aq^3+q^4
$$

also preserves the property that $\mathcal A(P)$ is log-concave without gaps and starts at one.

**Proof.** The sequence $(1,A,B,A,1)$ is log-concave without gaps since $A^2\geq B\geq A$. Let $\beta=\mathcal A(PR)$. Through index $r$ its coefficients coincide with the ordinary convolution of $\alpha$ by this sequence. Set

$$
x=\alpha_r,\quad y=\alpha_{r-1},\quad
z=\alpha_{r-2},\quad u=\alpha_{r-3},\quad v=\alpha_{r-4}.
$$

Here and below out-of-range indices have value zero. The last three retained coefficients from (12) are exactly

$$
\begin{aligned}
\beta_r&=x+Ay+Bz+Au+v,\\
\beta_{r+1}&=(A-1)x+By+Az+u,\\
\beta_{r+2}&=(B-A)x+(A-1)y+z .
\end{aligned} \tag{13}
$$

Both new entries are nonnegative. At index $r+1$ the ordinary convolution value was decreased by $x$, so the inequality at index $r$ (if present) remains valid. Indeed the preceding value was not changed. All earlier inequalities hold by ordinary convolution. There is no gap: whenever the old support ends before $r$, the new entries coincide with ordinary convolution where a change term vanishes, and $\beta_{r+2}>0$ requires at least one of $x,y,z$ positive, making $\beta_{r+1}>0$ because its corresponding coefficients are all strictly positive. The first entry is unchanged.

It remains to show $\beta_{r+1}^2-\beta_r\beta_{r+2}\geq0$. The assumption on $A,B$ gives two useful inequalities,

$$
A^2-A+1\geq B,\qquad A^2+A\geq2B.
\tag{14}
$$

Indeed $A^2-A+1-(2A-1)=(A-1)(A-2)\geq0$ and $A^2+A-2(2A-1)=(A-1)(A-2)\geq0$.

Expanding (13) gives the following polynomial, with terms grouped for comparison:

$$
\begin{aligned}
\beta_{r+1}^2-\beta_r\beta_{r+2}
={}&(A^2-A-B+1)x^2+(A^2+AB-A-2B+1)xy\\
&+(-A^2+A+B^2)y^2+(2A^2+AB-2A-B^2-1)xz\\
&+(AB-A+B)yz+(A^2-AB+2A-2)xu\\
&+(A^2-B)z^2+(A-B)xv+(-A^2+A+2B)yu\\
&+Azu+(1-A)yv+u^2-zv .
\end{aligned} \tag{15}
$$

We verify that each line constitutes nonnegative contributions. The first line is nonnegative by (14), and the $xy$ coefficient is $A^2-A+1+(A-2)B\geq0$.

For the second line, the $y^2$ coefficient is nonnegative since $B\geq A$. If the $xz$ coefficient is negative, use $xz\leq y^2$. The sum of the two coefficients is $A^2+AB-A-1\geq0$, so the line stays nonnegative. If neither coefficient is negative, no comparison is needed.

For the third line, the $yz$ coefficient is positive. If the $xu$ coefficient is negative, use $xu\leq yz$; the sum of the two coefficients is $A^2+A+B-2>0$. Again the line is nonnegative.

For the fourth line first use $xv\leq z^2$ with $A-B\leq0$. The remaining coefficient of $z^2$ is at least $A^2+A-2B\geq0$. If the coefficient of $yu$ is negative, use $yu\leq z^2$ as well. This leaves the coefficient $2A>0$. Thus this line is nonnegative in both cases.

For the last line, $yv\leq zu$ and $zv\leq u^2$, so its contribution is at least $zu\geq0$.

All the product comparisons used here follow from the log-concavity and interval support of the zero-padded sequence $\alpha$, by moving two indices of fixed sum towards each other. They are valid even when some of $x,y,z,u,v$ are zero. This proof includes $r=0,1$ without exception. Equation (15) therefore proves the remaining inequality. The lemma follows.

# 5. Pairing smaller spectral factors for same signs

Suppose all the $b_j$ have the same sign and $|b_j b_{j+1}|\geq2$ for all $j<m$. Every $c_j$ is in $(0,1/2]$, so take the real symmetric $J$ with positive square roots. We cannot in general assert that its spectral radius is at most one. Instead, we regroup its quadratic factors so that Lemmas 2 and 3 still apply.

The path is bipartite. In a vertex order placing the odd and even positions in separate blocks, one obtains

$$
J=\begin{pmatrix}0&T\\T^T&0\end{pmatrix},
$$

with $T$ rectangular (or square). Put $r=\lfloor m/2\rfloor$ and take the restriction $S$ of $J^2$ to a smaller parity side, of size $r$. Equivalently $S$ is $T^TT$ or $TT^T$, whichever is of size $r$. Its eigenvalues $\theta_1\leq\cdots\leq\theta_r$ are nonnegative because it is positive semidefinite. By singular value decomposition of the rectangular block, the spectrum of $J$ consists of the pairs $\pm\sqrt{\theta_i}$ with multiplicities and an extra zero if $m$ is odd. The same description includes zero $\theta_i$; for $r=0$ no pairs are needed.

The matrix $S$ is real symmetric tridiagonal, since two-step moves along the path connect only adjacent vertices in that parity side. Its diagonal consists of sums of at most two incident $c_j$, hence is at most one. Conjugate $S$ by the diagonal matrix $L$ whose entries alternate between $1$ and $-1$ along the ordered side. The off-diagonal entries reverse sign, giving

$$
S+LSL=2\operatorname{diag}(S)\preceq 2I ,
$$

where $\preceq$ is the usual positive-semidefinite ordering. The eigenvalues of $LSL$ are the same as those of $S$, while the eigenvalues of $2I-S$ in increasing order are $2-\theta_r,\ldots,2-\theta_1$. By eigenvalue monotonicity in the positive-semidefinite ordering (directly from the variational min–max characterization), $LSL\preceq2I-S$ implies

$$
0\leq\theta_i\leq2,\qquad
\theta_i+\theta_{r+1-i}\leq2.
$$

For the quadratic factors in (9) let $\mu_i=2-\theta_i\in[0,2]$. Their extreme paired sums satisfy $\mu_i+\mu_{r+1-i}\geq2$. Multiplying those two quadratic factors gives the quartic of Lemma 3, with

$$
A=\mu_i+\mu_{r+1-i}\in[2,4],\qquad
B=2+\mu_i\mu_{r+1-i}.
$$

We have $B-A=1+(\mu_i-1)(\mu_{r+1-i}-1)\geq0$, as both factors of the product belong to $[-1,1]$. Also

$$
B\leq2+\frac{A^2}{4}\leq2A-1
$$

for $2\leq A\leq4$, since the last inequality is equivalent to $(A-2)(A-6)\leq0$. Thus every such quartic satisfies Lemma 3, even though its individual quadratics need not satisfy Lemma 2. If $r$ is odd, the single middle eigenvalue $\theta_{(r+1)/2}\leq1$ leaves the quadratic of Lemma 2 with $\mu\geq1$. As before an odd $m$ leaves the possible final $1+q$ factor.

# 6. Completion of the spectral proof

The constant polynomial one is symmetric of degree zero with $\mathcal A(1)=(1)$. Equations (8)–(11) and Section 5 factor $P_m$ under the stated hypotheses as a product of the quadratics of Lemma 2 and quartics of Lemma 3, followed by at most one $1+q$ factor. Under the alternating-sign hypothesis there are only quadratics and the possible final linear factor. Apply the lemmas successively to all even factors.

Suppose the resulting polynomial $P$ has even degree $2r$ and is to be multiplied by $1+q$. The degree becomes $2r+1$, so only the indices $0,\ldots,r$ are retained. At every such index we have $\mathcal A(P(1+q))_i=\alpha_i+\alpha_{i-1}$; this is an initial part of an ordinary log-concave convolution. There is no change in the first entry or in the absence of internal zeros. If the degree is even, there is no final factor to treat.

This establishes all claims of Theorem 1 through (7). The argument is algebraic and uses the characteristic polynomial with multiplicities; no conclusion rests on a computed floating-point eigenvalue or on an assumption of simple eigenvalues.

# 7. Scope, prior results and reproducibility

Theorem 1 proves the stronger log-concavity property of the signed Fibonacci-basis coefficients in its three stated domains, and hence the corresponding cases of Conjecture 6.1. The established nonnegativity and no-internal-zero theorem in [1] is not claimed as new. Our conditions allow arbitrary length and arbitrarily large entries, and in particular alternating signs with arbitrary magnitudes, arbitrary signs with every adjacent absolute product at least four, or a constant sign with every adjacent absolute product at least two. These families include links well beyond the original finite crossing checks.

For knots the change of basis in [1, Proposition 5.2] relates the sequence here to reversed consecutive differences of the absolute Alexander coefficients, after normalization. Ordinary Alexander log-concavity, proved for two-bridge knots in Banfield [2], concerns the underlying coefficients, not these differences. Stoimenow [3] uses root and log-concavity properties of ordinary Alexander and Conway polynomials of plumbing links, while Boninger [4] studies a separate multivariate refinement associated with Fox's conjecture. We do not regard these results as resolving the Fibonacci-basis conjecture. In particular we make no separate assertion here about the ordering of convex and concave blocks in [1, Conjecture 6.2].

The attached standalone Python program independently implements the exact signed integer continuant recursion and compares the Fibonacci change of basis against the normalized symmetric-polynomial recursion on selected words. It also checks the quartic boundary expansion symbolically by polynomial arithmetic and verifies log-concavity in illustrative families by exact integer and rational calculations. The general conclusions rely on the proofs above, not on enumeration or numerical root finding.

Targeted bibliographic checks did not find a same-core resolution of these Fibonacci-basis sectors. That limited check is not a claim of exhaustive historical priority. This note and its exact verification received independent internal mathematical and source review, not external peer review.

# References

[1] P.-V. Koseleff and D. Pecker, *On Alexander–Conway polynomials of two-bridge links*, Journal of Symbolic Computation **68**, Part 2 (2015), 215–229. DOI [10.1016/j.jsc.2014.09.011](https://doi.org/10.1016/j.jsc.2014.09.011), [arXiv:1301.4937v2](https://arxiv.org/abs/1301.4937v2). Section 3 (continuants), Theorem 4.6 and equation (6), Proposition 5.2, Conjecture 6.1 (published p. 228). The Fibonacci indices used above agree with the preprint and with the conjecture and derivation in the published paper.

[2] I. M. Banfield, *Christoffel words and the strong Fox conjecture for two-bridge knots*, [arXiv:2212.04561v1](https://arxiv.org/abs/2212.04561v1), 2022. Ordinary Alexander coefficient log-concavity.

[3] A. Stoimenow, *Independence polynomials and Alexander-Conway polynomials of plumbing links*, Journal of Combinatorial Theory, Series A **183** (2021), 105487. DOI [10.1016/j.jcta.2021.105487](https://doi.org/10.1016/j.jcta.2021.105487). Ordinary coefficient and root results.

[4] J. Boninger, *An Alexander Polynomial Refinement for Alternating Links, with Trapezoidal Properties*, [arXiv:2608.28484v1](https://arxiv.org/abs/2608.28484v1), 2026. A distinct refinement of the Alexander polynomial.
