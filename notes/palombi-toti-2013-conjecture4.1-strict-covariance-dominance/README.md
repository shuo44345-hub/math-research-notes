---
title: "Strict diagonal dominance for squared Gaussian coordinates conditioned to a ball"
date: "2027-01-02"
---

# 1. Statement

Palombi and Toti [1, Conjecture 4.1, p. 363, Eq. (56); preprint Eq. (4.16)] consider a centered Gaussian vector

$$
X\sim\mathcal N_\nu(0,\Lambda),\qquad
\Lambda=\operatorname{diag}(\lambda_1,\ldots,\lambda_\nu),
$$

where $\nu\ge1$, all $\lambda_i>0$, and the conditioning event is the centered Euclidean ball

$$
E=\left\{X_1^2+\cdots+X_\nu^2<\rho\right\},\qquad \rho>0.
$$

In particular, $\rho$ is the square of the radius. Their conjecture is the weak diagonal dominance of the covariance matrix of the squared coordinates under this conditioning, not merely the nonpositivity of an individual off-diagonal entry.

**Theorem.** For every such choice of $\nu,\lambda,\rho$, the matrix

$$
C_{ij}=\operatorname{Cov}(X_i^2,X_j^2\mid E)
$$

is strictly diagonally dominant:

$$
\boxed{\displaystyle
C_{ii}>\sum_{j\ne i}|C_{ij}|\quad(1\le i\le\nu).}
\tag{1}
$$

Consequently, the full Conjecture 4.1 holds, in its strict form. This is an explicit deduction from already established log-concavity and covariance-sign results; it does not introduce a new log-concavity theorem.

# 2. The two earlier ingredients

Mukerjee and Ong [2, Eq. (1.2), Section 3] proved that in this Gaussian ball setting,

$$
\operatorname{Cov}(X_i^2,X_j^2\mid E)\le0 \qquad (i\ne j).
\tag{2}
$$

They also proved the earlier variance upper inequality from [1], which is distinct from (1). A second result of theirs [2, Theorem 1 in Section 4] asserts that the cumulative distribution function of a positive linear combination of independent chi-square variables is log-concave on the positive half-line. We will use the latter result for the sum of the squares of all coordinates except one.

A related classical consequence of a log-concave cumulative distribution function is the nondecreasing mean inactivity time, sometimes called mean advantage over inferiors; see Bagnoli and Bergstrom [3, Theorem 5]. The short argument below uses the same principle and explicitly verifies the strictness needed here. These are the key prior results and the new conclusion is their application to the row sums in [1, Conjecture 4.1].

# 3. A strictly increasing truncated deficit

Let $W$ be a nonnegative random variable with an absolutely continuous distribution, such that its cumulative distribution function $F(t)=\mathbb P(W<t)$ vanishes for $t\le0$, is positive for $t>0$, and is log-concave on $(0,\infty)$. For $t>0$ define

$$
D(t)=\mathbb E[t-W\mid W<t].
$$

By integrating the tail of the nonnegative random variable $t-W$ under this condition, one obtains

$$
D(t)=\int_0^t\frac{F(t-u)}{F(t)}\,du.
\tag{3}
$$

For fixed $u>0$, the function of $t>u$ given by $F(t-u)/F(t)$ is nondecreasing. Indeed, if $L(t)=\log F(t)$, the increment $L(t)-L(t-u)$ over the fixed length $u$ is nonincreasing in $t$ by concavity. Negating that increment and exponentiating proves the assertion. The same ratio is zero when $0<t\le u$ by the support hypothesis.

Now let $0<t_1<t_2$. Over $0<u<t_1$ the integrand in (3) at $t_2$ is at least its value at $t_1$. Over the additional interval $t_1<u<t_2$, it is strictly positive at $t_2$, while the earlier integral has no contribution there. Therefore

$$
D(t_2)>D(t_1).
\tag{4}
$$

In particular, the strict inequality follows even if only nonstrict log-concavity of $F$ is assumed, provided that $F$ is positive at every positive argument and vanishes on the nonpositive half-line. No assertion about strict log-concavity of the density is needed.

# 4. Applying the deficit to one conditional coordinate

Put $Y_j=X_j^2$ and $T=\sum_{j=1}^{\nu}Y_j$. Since the Gaussian is centered and its covariance is diagonal, the variables $Y_j$ are independent with distributions $\lambda_j\chi_1^2$. Fix an index $i$.

If $\nu=1$, then $C_{11}=\operatorname{Var}(Y_1\mid Y_1<\rho)>0$, since the conditional distribution has positive density throughout $(0,\rho)$. This proves (1) for the empty off-diagonal sum.

For $\nu\ge2$, set

$$
W_i=\sum_{j\ne i}Y_j,\qquad T=Y_i+W_i.
$$

The random variable $W_i$ is independent of $Y_i$ before conditioning, is absolutely continuous, and has positive probability of being less than each positive $t$. The last assertion follows, for example, by restricting every summand to $(0,t/(\nu-1))$. Its cumulative distribution function $F_i(t)$ is zero for $t\le0$ and is log-concave for positive $t$ by [2, Theorem 1]. Hence the deficit $D_i$ from (3), formed with $F_i$, is strictly increasing.

Under the conditional law given $E=\{T<\rho\}$, the conditional density of $Y_i$ is proportional to

$$
p_i(y)F_i(\rho-y),\qquad 0<y<\rho,
$$

where $p_i$ is the unconditional density of $Y_i$. In particular it is positive on the entire indicated interval, since the scaled chi-square density is positive. For almost every such $y$, the conditional law of $W_i$ given $Y_i=y$ and $E$ is its original distribution restricted to $W_i<\rho-y$. This follows directly by factoring the joint density, using independence. Thus

$$
\begin{aligned}
g_i(y)
&=\mathbb E[T\mid Y_i=y,E]\\
&=y+\mathbb E[W_i\mid W_i<\rho-y]\\
&=\rho-D_i(\rho-y).
\end{aligned}
\tag{5}
$$

Equation (4) shows that this representative of $g_i$ is strictly increasing in $y$ on $(0,\rho)$.

All variables below are bounded under the conditioning. From the defining property of conditional expectation,

$$
\operatorname{Cov}(Y_i,T\mid E)=\operatorname{Cov}(Y_i,g_i(Y_i)\mid E).
\tag{6}
$$

For a real random variable $U$ and an independent copy $U'$ with the same distribution, expansion of the product gives the identity

$$
\operatorname{Cov}(U,g(U))=
\frac12\mathbb E[(U-U')(g(U)-g(U'))].
\tag{7}
$$

Apply it to $U$ distributed as $Y_i$ under $E$, and $g=g_i$. The product is always nonnegative and is strictly positive whenever $U\ne U'$, by (5) and strict monotonicity. The conditional distribution is continuous and nondegenerate, so the latter event has probability one. Therefore (6)--(7) give

$$
\operatorname{Cov}(Y_i,T\mid E)>0.
\tag{8}
$$

By covariance linearity, the quantity on the left of (8) is the sum of the entries in row $i$ of $C$. For $j\ne i$, (2) implies $C_{ij}=-|C_{ij}|$. Accordingly

$$
0<\operatorname{Cov}(Y_i,T\mid E)
=C_{ii}+\sum_{j\ne i} C_{ij}
=C_{ii}-\sum_{j\ne i}|C_{ij}|.
$$

Since $i$ was arbitrary, this proves the theorem in every dimension.

# 5. Checks and scope

The proof above uses the previously established covariance-sign and cumulative log-concavity theorems [2], and the classical inactivity-time monotonicity principle [3] with a direct strictness argument. The original variance upper inequality and pairwise negative covariance are not being claimed as new. Our conclusion supplies the different, unweighted row-sum inequality that is the additional requirement of the numbered conjecture [1]. The statement is for positive variances, a centered Gaussian with diagonal covariance in the coordinates being squared, and a centered ball with finite positive squared radius. We do not extrapolate it to correlated squared coordinates in arbitrary axes or to a noncentered truncation.

The accompanying standard-library Python program computes direct numerical midpoint-grid approximations to the conditional covariance matrix in dimensions one through four, using the scaled positive orthant of the unit ball. It checks the signs and diagonal-dominance margins at two mesh resolutions in representative isotropic and anisotropic examples, and also verifies the independent-copy covariance identity for the corresponding finite-grid measures. The computation is a numerical sanity check, not error-certified quadrature and not a substitute for the proof. The original authors also report numerical support for their conjecture.

Bounded searches of the exact conjecture and its terminology, including the connection to truncated deficits, did not identify an earlier explicit statement of this deduction. Nonetheless it rests on the old theorems cited here and should be understood as an explicit ordinary mathematical consequence, not a claim of a new underlying inequality method, absolute priority, or external review.

# References

[1] F. Palombi and S. Toti, *A note on the variance of the square components of a normal multivariate within a Euclidean ball*, Journal of Multivariate Analysis 122 (2013), 355--376. [DOI 10.1016/j.jmva.2013.08.011](https://doi.org/10.1016/j.jmva.2013.08.011); [arXiv:1211.1614v2](https://arxiv.org/pdf/1211.1614v2#page=11), Conjecture 4.1, p. 11, Eq. (4.16).

[2] R. Mukerjee and S. H. Ong, *Variance and covariance inequalities for truncated joint normal distribution via monotone likelihood ratio and log-concavity*, Journal of Multivariate Analysis 139 (2015), 1--6. [DOI 10.1016/j.jmva.2015.02.010](https://doi.org/10.1016/j.jmva.2015.02.010); [arXiv:1311.6018](https://arxiv.org/abs/1311.6018), Eq. (1.2) and Theorem 1.

[3] M. Bagnoli and T. C. Bergstrom, *Log-concave probability and its applications*, Economic Theory 26 (2005), 445--469. [DOI 10.1007/s00199-004-0514-4](https://doi.org/10.1007/s00199-004-0514-4); [author manuscript, Theorem 5](https://escholarship.org/content/qt0xt8k6sd/qt0xt8k6sd_noSplash_d3b995fc634e40551bbd3dc90a1b0e43.pdf#page=7).
