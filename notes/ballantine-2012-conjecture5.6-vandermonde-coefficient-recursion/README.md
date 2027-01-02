---
title: "A Jack scalar-product proof of Ballantine's Vandermonde coefficient recursion"
---

# Abstract

Cristina Ballantine's Conjecture 5.6 (2012), previously Conjecture 4.8 in her 2011 FPSAC paper, predicts an exact signed recurrence for certain Schur coefficients of the square of a Vandermonde determinant when the number of variables increases by one. We prove the full recurrence, including the interior values of the transfer parameter. Ballantine reduced the assertion to a family of local coefficient-sum identities involving cubes of Vandermonde determinants. Symmetrizing the coefficient extractions converts those identities to a comparison of two classical finite-variable Jack scalar products at parameter $1/2$. The required ratio follows from stable Jack orthogonality, Dyson's constant term, and an elementary degree-one moment computation. We give the details of the original reduction and the norm comparison.

# 1. Statement of the conjecture

For $N\ge1$ define the staircase $\delta_N=(N-1,N-2,\ldots,0)$ and the alternant

$$
V_N(x)=a_{\delta_N}(x)=\prod_{1\le i<j\le N}(x_i-x_j).
$$

In the $N$ variables the square of $V_N$ is a symmetric homogeneous polynomial. Let $c_N(\lambda)$ denote its coefficient of the Schur polynomial $s_\lambda$, where $\lambda$ is a partition of $N(N-1)$ with at most $N$ parts, padded by zeros. The basic alternant formula for Schur polynomials implies

$$
c_N(\lambda)=[x^{\lambda+\delta_N}]V_N(x)^3.
\tag{1}
$$

Indeed, multiplying the Schur expansion by $a_{\delta_N}$ gives an expansion in alternants $a_{\eta+\delta_N}$. The exponent vector $\lambda+\delta_N$ is strictly decreasing, so only the alternant with $\eta=\lambda$ contains this monomial, with sign $+1$. This is Ballantine's coefficient-extraction identity [1, equation (5)].

**Theorem 1 (Ballantine's conjecture).** Suppose $1\le m\le n$, $\lambda\vdash n(n-1)$, $n-1\le\ell(\lambda)\le n$, and

$$
\lambda_1=\cdots=\lambda_m=2n-m-2.
$$

Define

$$
\mu=(2n-m,\underbrace{2n-m-1,\ldots,2n-m-1}_{m\ \mathrm{parts}},
            \lambda_{m+1},\ldots,\lambda_n).
$$

Then $\mu$ is a partition of $n(n+1)$ and

$$
c_{n+1}(\mu)=(-1)^m(m+1)c_n(\lambda).
\tag{2}
$$

This is precisely [1, Conjecture 5.6, equation (31), p. 11 of the arXiv version]. The earlier version is [2, Conjecture 4.8, equation (17), p. 93], where $m\le n-1$. The condition $m=n$ is vacuous by the required degree: the proposed top $n$ parts would each equal $n-2$, giving total size $n(n-2)\ne n(n-1)$. The cases $m=1$ and $m=n-1$ were proved in [1, Propositions 5.7 and 5.8]; the latter case forces $\lambda=(n-1)^n$. The paper also reports computational confirmation for $n\le6$. Our proof includes the remaining range $2\le m\le n-2$ without a finite-size restriction.

# 2. The local identity and why it suffices

Let $\rho$ be any partition of $m$ padded to $m$ entries, and let $\rho^*=(\rho,0)$ be its padding to $m+1$ entries. Write $\mathcal P(\rho)$ for the set of **distinct** vectors obtained by permuting the padded entries; each vector appears once. For convenience put

$$
b=(m-2)^m+\delta_m,\qquad
b'=(m,(m-1)^m)+\delta_{m+1},
$$

with $(m-2)^m$ here denoting the vector all of whose $m$ entries equal $m-2$. Define the coefficient sums

$$
A_\rho=\sum_{u\in\mathcal P(\rho)}[x^{b+u}]V_m^3,\qquad
B_\rho=\sum_{v\in\mathcal P(\rho^*)}[x^{b'+v}]V_{m+1}^3.
\tag{3}
$$

Any coefficient with a negative exponent is understood to be zero. The required local identity is

$$
B_\rho=(-1)^m(m+1)A_\rho
\qquad(\rho\vdash m).
\tag{4}
$$

This is exactly the sufficient identity in [1, equations (32)--(34), pp. 12--13]. We use the distinct-vector version specified there, rather than the earlier notation in [2, equation (20)] which sums over permutation groups.

We first justify the implication from (4) to (2), including why the coefficient weights in the two decompositions agree. Write $t=n-m$, let $X=(x_1,\ldots,x_m)$, and let $Y=(y_1,\ldots,y_t)$ be the remaining variables in their original order. For every $k\ge1$ put

$$
Q_k(X,Y)=\prod_{i=1}^k\prod_{j=1}^t(x_i-y_j)^3,
$$

where here $X$ is the list of $k$ leading variables. We have

$$
V_n(X,Y)^3=V_m(X)^3Q_m(X,Y)V_t(Y)^3.
$$

For the tail use the unchanged exponent vector

$$
\gamma=(\lambda_{m+1}+t-1,\lambda_{m+2}+t-2,\ldots,\lambda_n).
$$

The leading exponent target in (1) is $b+(3t)^m$. Each leading variable in the cross factor $Q_m$ has degree at most $3t$. Hence any leading-block monomial contributing to this extraction from $V_m^3$ has exponent vector $b+u$ with $u_i\ge0$. Its total degree forces $\sum_i u_i=m$, since $\deg V_m^3=3m(m-1)/2$ and $\sum_i b_i=3m(m-1)/2-m$.

Consequently, grouping these possible $u$ by their decreasing rearrangement $\rho$, and using the symmetry of $Q_m$ in the leading variables, gives

$$
c_n(\lambda)=\sum_{\rho\vdash m}d_\rho A_\rho,\qquad
d_\rho=[X^{(3t)^m-u}Y^\gamma]Q_m(X,Y)V_t(Y)^3,
\tag{5}
$$

where $u$ is any element of $\mathcal P(\rho)$. The value of $d_\rho$ does not depend on this choice.

For the enlarged leading block of size $m+1$, the corresponding target for $V_{n+1}^3$ is $b'+(3t)^{m+1}$, and the bottom exponent remains $\gamma$. The same degree calculation gives $\sum_i v_i=m$ for its excess vector $v$, with all entries nonnegative. At least one entry of $v$ is zero. If we delete a zero entry, the remaining vector has length $m$ and decreasing rearrangement $\rho$. The cross-factor coefficient at the deleted variable is forced to have exponent $3t$. In every factor $(x_i-y_j)^3$ involving that variable this forces the term $x_i^3$, of coefficient $1$. Thus deleting that variable gives exactly the cross coefficient $d_\rho$ in (5), without any dependence on which zero entry was chosen. Consequently

$$
c_{n+1}(\mu)=\sum_{\rho\vdash m}d_\rho B_\rho.
\tag{6}
$$

This proves the stated sufficient implication. It uses the original block-factorization method of [1], not a new relation between the two global coefficients.

# 3. Symmetrizing the local coefficient sums

Write $\operatorname{CT}$ for the constant-term functional on Laurent polynomials and define, for $N$ variables,

$$
u_N(x)=x_1x_2\cdots x_N,\qquad
R_N(x)=\prod_{i\ne j}(1-x_i/x_j),\qquad
D_N(x)=R_N(x)^2.
$$

The two elementary identities

$$
V_N(x)^2=(-1)^{\binom N2}u_N(x)^{N-1}R_N(x),
\qquad
V_N(x)V_N(x^{-1})=R_N(x)
\tag{7}
$$

follow by pairing the factors indexed by $(i,j)$ and $(j,i)$. Here $x^{-1}=(x_1^{-1},\ldots,x_N^{-1})$.

Let $m_\rho$ denote the monomial symmetric function, whose finite-variable specialization is the sum of the distinct monomials of shape $\rho$. We write $\operatorname{Sym}_N$ for averaging a Laurent polynomial over the $N!$ variable permutations. Because $V_N$ is alternating,

$$
\operatorname{Sym}_N(V_N(x)x^{-\delta_N})
=\frac{1}{N!}V_N(x)V_N(x^{-1}).
\tag{8}
$$

Indeed, the alternating sum of the permuted copies of $x^{-\delta_N}$ is the staircase alternant $V_N(x^{-1})$. Likewise, with $\epsilon_1=(1,0,\ldots,0)$,

$$
\operatorname{Sym}_N(V_N(x)x^{-\delta_N-\epsilon_1})
=\frac{1}{N!}V_N(x)V_N(x^{-1})e_1(x^{-1}),
\tag{9}
$$

because the alternating sum is now the alternant for $\delta_N+\epsilon_1$, which equals $V_N(x^{-1})s_{(1)}(x^{-1})$. Here $e_j$ denotes the elementary symmetric polynomial of degree $j$ in the indicated variables.

For $N=m$, the first sum in (3) equals

$$
\begin{aligned}
A_\rho
 &=\operatorname{CT}\bigl(V_N^3 x^{-\delta_N}u_N^{-(N-2)}
           m_\rho(x^{-1})\bigr)\\
 &=(-1)^{\binom N2}
   \operatorname{CT}\bigl(V_N x^{-\delta_N}u_N R_N
           m_\rho(x^{-1})\bigr).
\end{aligned}
$$

The factors other than $V_Nx^{-\delta_N}$ in the last line are symmetric. The constant term is invariant under variable permutations, so we may replace that factor by (8). Since $u_N=e_N$, the result is

$$
A_\rho=\frac{(-1)^{\binom m2}}{m!}
          \operatorname{CT}\bigl(D_m e_m(x)m_\rho(x^{-1})\bigr).
\tag{10}
$$

For the second sum of (3) take $N=m+1$. Its exponent vector before adding $v$ is

$$
b'=(N-2)^N+\epsilon_1+\delta_N,
$$

so the same calculation as above now uses (9) instead of (8). Since $u_N e_1(x^{-1})=e_{N-1}(x)=e_m(x)$, we get

$$
B_\rho=\frac{(-1)^{\binom{m+1}2}}{(m+1)!}
          \operatorname{CT}\bigl(D_{m+1} e_m(x)m_\rho(x^{-1})\bigr).
\tag{11}
$$

In particular both sides become scalar products involving the *same* symmetric functions of degree $m$ in two different numbers of variables.

# 4. Stable Jack projection and the norm ratio

We use the following classical finite-variable Jack scalar product [3, Chapter VI, Section 10, equations (10.34)--(10.36)] at Jack parameter $1/2$:

$$
(f,g)'_N=\frac{1}{N!}\operatorname{CT}
          \bigl(D_N(x)f(x)g(x^{-1})\bigr).
\tag{12}
$$

For the real-coefficient symmetric polynomials here it is the torus integral scalar product in [3], since the variables on the unit circle have conjugates equal to their inverses. The constant term equals the torus integral for each Laurent polynomial.

The monic Jack symmetric functions $P^{(1/2)}_\eta$ form a basis of the symmetric functions, triangular in the monomial symmetric functions [3, equations (10.13)--(10.14)]. Their specializations to $N$ variables, for $\ell(\eta)\le N$, form an orthogonal basis for (12). The one-column Jack symmetric function is the elementary symmetric function: $P^{(1/2)}_{(1^m)}=e_m$, also immediate from triangularity because $(1^m)$ is the least partition of $m$ in dominance order.

Fix $\rho\vdash m$ and expand in the stable (infinitely many variables) symmetric-function ring:

$$
m_\rho=\sum_{\eta\vdash m}a_{\rho,\eta}P^{(1/2)}_\eta.
$$

Every index has length at most $m$. When $N=m$ or $m+1$, the entire expansion survives evaluation in $N$ variables, with exactly the same coefficients. Finite-variable orthogonality thus gives

$$
(e_m,m_\rho)'_N=a_{\rho,(1^m)}(e_m,e_m)'_N
\qquad(N=m,m+1).
\tag{13}
$$

This remains true when the coefficient on the right vanishes; there will be no division by it. In view of (10)--(11), to prove (4) we only need to show

$$
(e_m,e_m)'_{m+1}=(m+1)(e_m,e_m)'_m.
\tag{14}
$$

Recall Dyson's classical constant-term identity (proved by Gunson and Wilson and with a short proof by Good [4]) in the equal-parameter case:

$$
Z_N:=\operatorname{CT}D_N=\frac{(2N)!}{2^N}.
\tag{15}
$$

For $N=m$, the product $e_m(x)e_m(x^{-1})$ equals $1$, so $(e_m,e_m)'_m=Z_m/m!$. For $N=m+1$, the product is instead $p(x)q(x)$, where

$$
p(x)=\sum_{i=1}^N x_i,\qquad
q(x)=\sum_{i=1}^N x_i^{-1}.
$$

This follows from $e_m(x)=u_N(x)q(x)$ and $e_m(x^{-1})=u_N(x)^{-1}p(x)$.

For completeness, this degree-one moment of the Dyson weight has a direct elementary evaluation. Write $L_i=x_i\partial/\partial x_i$. The constant term of $L_i H$ is zero for any Laurent polynomial $H$. Logarithmic differentiation, or direct differentiation of the paired factors of $D_N$, gives

$$
L_iD_N=2D_N\sum_{j\ne i}\frac{x_i+x_j}{x_i-x_j}.
\tag{16}
$$

The displayed rational expression after multiplication by $D_N$ is a Laurent polynomial. Summing the constant terms of $L_i(D_N x_i q)$ yields zero. The sum of the contributions from the derivative of $x_i q$ is $D_N(pq-N)$. The contributions from the derivative of the weight can be paired because

$$
\sum_i x_i\sum_{j\ne i}\frac{x_i+x_j}{x_i-x_j}
=\sum_{i<j}(x_i+x_j)=(N-1)p.
$$

Hence

$$
0=\operatorname{CT}\bigl(D_N((2N-1)pq-N)\bigr),
\qquad
\operatorname{CT}(D_Npq)=\frac{N}{2N-1}Z_N.
\tag{17}
$$

Equivalently, (17) is the equal-parameter specialization of Sills' earlier first-layer Dyson coefficient formula [7, Theorem 1.1, equation (1.3)]: the coefficient of $x_r/x_s$ for $r\ne s$ in $D_N$ is $-2Z_N/(2N-1)$. We have included the direct derivative calculation for completeness.

Putting $N=m+1$, equations (15) and (17) now imply

$$
\begin{aligned}
(e_m,e_m)'_{m+1}
 &=\frac{Z_{m+1}}{(m+1)!}\frac{m+1}{2m+1}\\
 &=\frac{(2m+2)!}{2^{m+1}(m+1)!}\frac{m+1}{2m+1}\\
 &=(m+1)\frac{(2m)!}{2^m m!}
  =(m+1)(e_m,e_m)'_m.
\end{aligned}
$$

This proves (14). Finally the signs of (10) and (11) differ by $(-1)^m$, because $\binom{m+1}{2}-\binom m2=m$. Combining (10)--(14) proves (4) for every partition $\rho\vdash m$ and all $m\ge1$. The implication (5)--(6) gives (2), completing the proof of Theorem 1.

# 5. Scope and prior work

The recurrence and the reduction to a local partition-indexed coefficient identity are due to Ballantine [1,2]. Her 2012 version makes explicit that the local sums are over distinct permuted vectors, as used here. The two endpoint cases and small-order verification cited in Section 1 are also old. Our contribution is a proof of the entire remaining local identity, hence the whole stated conjecture, using symmetrization and the ratio of two finite-variable scalar products. The Jack basis, its finite-variable scalar product and orthogonality, and Dyson's constant-term identity are classical [3,4]. Neither the Jack projection nor the degree-one norm is claimed as a new standalone identity.

There are earlier connections between Jack functions and coefficients of even Vandermonde powers, including the rectangular-function and coefficient methods in Cai and Jing [5, Section 3.2, Corollary 3.7]. A recent related application of the finite-variable Jack scalar product is Le and Weber [6, Lemma 2.1 and Section 5], concerning vanishing monomial coefficients of powers of the Vandermonde determinant in their Newton polytopes. The latter addresses the conjecture of Monical, Tokcan and Yong on saturated Newton polytopes, not the cross-variable Schur coefficient recursion addressed here. We do not claim results about the general support of Vandermonde powers or the general computation of their Schur coefficients. Targeted searches of relevant academic titles and public claim metadata did not identify a prior proof of this exact recurrence; this is a bounded priority check, not a claim of absolute originality.

The included standard-library verifier computes coefficients of powers of Vandermonde determinants by expanding the factors involving the last variable, using alternation or symmetry to cache canonical exponent vectors. It tests the recursion against explicit polynomial expansions at small dimensions, the local identity for every partition of $m$ up to $7$, and the original conjecture directly for every admissible pair up to $n=8$. It also checks the norm calculation at small dimensions using quartic Vandermonde coefficients. All tests use exact integers. These finite computations illustrate the proof; they do not substitute for it.

# References

[1] C. Ballantine, Powers of the Vandermonde determinant, Schur functions and recursive formulas, *Journal of Physics A: Mathematical and Theoretical* 45 (2012), 315201. DOI [10.1088/1751-8113/45/31/315201](https://doi.org/10.1088/1751-8113/45/31/315201). [arXiv:1201.4572v1](https://arxiv.org/abs/1201.4572v1); numbering above refers to this version.

[2] C. Ballantine, Powers of the Vandermonde determinant, Schur functions, and the dimension game, *Discrete Mathematics & Theoretical Computer Science*, Proceedings AO, FPSAC 2011, 87--98. DOI [10.46298/dmtcs.2893](https://doi.org/10.46298/dmtcs.2893). [Conference PDF](https://combinatorics.cis.strath.ac.uk/fpsac2011/proceedings/dmAO0109.pdf).

[3] I. G. Macdonald, *Symmetric Functions and Hall Polynomials*, second edition, Oxford University Press, 1995, Chapter VI, Section 10, especially pp. 379--380 and 383 (see [institutional copy](https://math.berkeley.edu/~corteel/MATH249/macdonald.pdf#page=394)).

[4] I. J. Good, Short proof of a conjecture by Dyson, *Journal of Mathematical Physics* 11 (1970), 1884. DOI [10.1063/1.1665339](https://doi.org/10.1063/1.1665339).

[5] W. Cai and N. Jing, Jack vertex operators and realization of Jack functions, *Journal of Algebraic Combinatorics* 39 (2014), 53--74. DOI [10.1007/s10801-013-0438-9](https://doi.org/10.1007/s10801-013-0438-9). [arXiv:1108.2007v2](https://arxiv.org/abs/1108.2007v2).

[6] T. Le and M. Weber, Powers of the Vandermonde determinant are eventually non-SNP, [arXiv:2607.23828v1](https://arxiv.org/abs/2607.23828v1), July 2026.

[7] A. V. Sills, Disturbing the Dyson conjecture, in a generally GOOD way, *Journal of Combinatorial Theory, Series A* 113 (2006), 1368--1380. DOI [10.1016/j.jcta.2005.12.005](https://doi.org/10.1016/j.jcta.2005.12.005). [arXiv:1812.05557v1](https://arxiv.org/abs/1812.05557v1).
