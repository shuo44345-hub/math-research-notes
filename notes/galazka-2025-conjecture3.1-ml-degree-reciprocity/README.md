---
title: "Negative-argument reciprocity for ML-degree polynomials"
---

# Abstract

Gałązka's Conjecture 3.1 (2025) predicts a binomial-transform relation between the maximum-likelihood degree polynomials of generic linear concentration models at positive and negative values of the matrix-size parameter. We prove the complete identity for every positive integer matrix size and polynomial index. It is a direct consequence of the Schur Q-function formula for the algebraic degree of semidefinite programming proved by Manivel, Michałek, Monin, Seynnaeve and Vodička, together with the classical odd-power-sum property of Schur Q-functions and elementary binomial inversion. We make the polynomial continuation and the endpoint in the positive matrix-size range explicit.

# 1. Statement and notation

For positive integers $n,d$, let $\phi(n,d)$ denote the ML-degree of the generic linear concentration model specified by a general linear subspace of affine dimension $d$ in the vector space of complex symmetric $n\times n$ matrices. Equivalently it is the degree of the projective reciprocal variety of that space, as in [2, Definitions 1.1--1.2]. Put

$$
N(n)=\binom{n+1}{2}.
$$

The convention of [2, Remark 2.8 and Corollary 3.6] extends $\phi(n,d)$ by zero for $d>N(n)$, while $\phi(n,N(n))=1$, since inverting the whole space again gives the whole projective space. In particular this endpoint is included. The assertion of vanishing for $d>N(n)-1$ in the introduction of [1] is an expository off-by-one; the definition above, [1, equation (2)], and the summation bound in its Conjecture 3.1 agree with [2], including $d=N(n)$.

For each fixed $d\ge1$, the polynomiality theorem of [2, Theorem 4.2] says that $\phi(n,d)$ on positive integer $n$ agrees with a polynomial in $n$. Such a polynomial is unique, and hence has well-defined values at $n\le0$. These are polynomial evaluations; no assertion that a statistical model physically has a negative-size matrix is intended.

**Theorem 1 (Gałązka's conjecture).** For all positive integers $n,d$, one has

$$
\phi(-n,d)=(-1)^{d-1}2^d
       \sum_{i=1}^{N(n)}
          \frac{\phi(n,i)}{2^i}\binom{d-1}{i-1}.
\tag{1}
$$

Binomial coefficients with a lower index larger than their nonnegative upper index are zero. This is the exact Conjecture 3.1 of [1, Section 3, p. 5 of arXiv:2212.12588v2, also retained in the published version]. The case $n=1$ was proved by Gałązka [1, Proposition 2.4], as was the separate initial-value formula $\phi(0,d)=(-1)^{d-1}$ [1, Theorem 2.11]. Both initial values had been observed in examples by Michałek, Monin and Wiśniewski [3, p. 83; arXiv p. 20]. The general missing range of (1) is $n\ge2$.

# 2. The earlier Schur Q formula and its parity

We use the notation of [2, Section 5]. If $I$ is a finite set of distinct nonnegative integers, write $s=|I|$ and $w(I)=\sum_{i\in I}i+s$. Let $\psi_I$ be the Lascoux coefficient of $I$ in the indexing convention of [2, Definition 2.5]. For nonempty $I$ set

$$
b_I(n)=Q_{I+1}(1/2,\ldots,1/2),
\tag{2}
$$

where the argument $1/2$ appears $n$ times and $Q_{I+1}$ is the Schur Q-function indexed by the strict partition obtained by increasing the elements of $I$ by one and writing them in descending order. This is [2, Definition 5.1]. The function is homogeneous of degree $w(I)$.

Recall the classical symmetric-function fact that every Schur Q-function is a polynomial over $\mathbb Q$ in the odd power sums $p_1,p_3,p_5,\ldots$, with the grading $\deg p_r=r$. See Macdonald [4, Chapter III, Section 8, equations (8.1), (8.5) and (8.8)--(8.9)]. One way to see this property is to use the generating function of the one-row coefficients

$$
\sum_{r\ge0}q_r t^r
=\prod_j\frac{1+x_jt}{1-x_jt}
=\exp\left(2\sum_{\substack{r\ge1\\ r\ \mathrm{odd}}}
                   p_r\frac{t^r}{r}\right);
$$

the standard Schur Q construction from these one-row coefficients preserves the grading. In particular every power-sum monomial in $Q_{I+1}$ has odd-index factors whose total weight is $w(I)$.

The specialization (2) sends $p_r$ to $n/2^r$. It follows immediately that $b_I(n)$ agrees with a polynomial in $n$, and we use this polynomial to define it for any integral $n$. The number of odd-index factors in each power-sum monomial is congruent to its total weight modulo $2$. Changing $n$ to $-n$ changes the sign of every factor $p_r$ evaluated in this way. Thus

$$
b_I(-n)=(-1)^{w(I)}b_I(n).
\tag{3}
$$

Since $w(I)\ge1$ for every nonempty $I$, every monomial contains at least one power sum and its specialization is divisible by $n$. In particular $b_I(0)=0$.

Let $\delta(d,n,n-s)$ be the algebraic degree of semidefinite programming in the notation and extended conventions of [2, Definition 1.4 and Remark 2.8]. We use two previously proved identities from that paper, valid for positive integer arguments. Theorem 5.2 of [2] gives, for $d,n,s\ge1$,

$$
\delta(d,n,n-s)
=\sum_{\substack{|I|=s\\w(I)\le d}}
 (-1)^{d-w(I)}\psi_I b_I(n)
 \binom{d-1}{d-w(I)}.
\tag{4}
$$

Here $I$ ranges over finite sets of nonnegative integers. The sum is empty if $s(s+1)/2>d$, because this is the minimum possible weight of a set of size $s$. Corollary 3.6 of [2] gives

$$
\phi(n,d)=\frac1n
\sum_{\substack{s\ge1\\s(s+1)/2\le d}}s\,\delta(d,n,n-s).
\tag{5}
$$

These formulas use the affine-dimension convention and include the extended rank and positive matrix-size endpoints as specified in [2]. In particular Corollary 3.6 explicitly treats $d=N(n)$ and $d>N(n)$.

Define an auxiliary polynomial for each $j\ge1$ by

$$
A_j(n)=\frac1n\sum_{\substack{I\ne\varnothing\\w(I)=j}}
                   |I|\psi_I b_I(n).
\tag{6}
$$

Only finitely many index sets of weight $j$ exist, and the numerator is divisible by $n$ by the preceding discussion. Equation (6) is therefore a polynomial definition even at $n=0$, not a division by zero. By (3),

$$
A_j(-n)=(-1)^{j-1}A_j(n).
\tag{7}
$$

For nonzero $n$ this follows by dividing $b_I(-n)=(-1)^j b_I(n)$ by $-n$; the equality at zero also follows by polynomial identity.

Substituting (4) into (5) and collecting the finite sums according to the weight $j$, we obtain

$$
\phi(n,d)=\sum_{j=1}^d(-1)^{d-j}
                   \binom{d-1}{j-1} A_j(n).
\tag{8}
$$

This has been derived for every positive integer $n$. For each fixed $d$ both sides are polynomials in $n$, using the earlier polynomiality theorem for the left side and (6) for the right. Thus (8) holds identically, including at negative integers. All the dependence on negative matrix size in the right side is now given by the simple parity (7).

# 3. Binomial inversion proves the conjecture

The signed binomial transform in (8) has the usual unsigned binomial transform as its inverse:

$$
A_j(n)=\sum_{i=1}^j\binom{j-1}{i-1}\phi(n,i).
\tag{9}
$$

For clarity, the inverse follows by multiplying the triangular matrices, since

$$
\begin{aligned}
\sum_{i=k}^j\binom{j-1}{i-1}(-1)^{i-k}\binom{i-1}{k-1}
&=\binom{j-1}{k-1}\sum_{r=0}^{j-k}(-1)^r\binom{j-k}{r}\\
&=\begin{cases}1,&j=k,\\0,&j>k.\end{cases}
\end{aligned}
$$

This confirms (9) also at any polynomial argument $n$.

For a positive integer $n$, evaluate (8) at $-n$ and use (7) followed by (9). We find

$$
\begin{aligned}
\phi(-n,d)
&=\sum_{j=1}^d(-1)^{d-j}\binom{d-1}{j-1} A_j(-n)\\
&=(-1)^{d-1}\sum_{j=1}^d\binom{d-1}{j-1} A_j(n)\\
&=(-1)^{d-1}\sum_{i=1}^d\phi(n,i)
              \sum_{j=i}^d\binom{d-1}{j-1}\binom{j-1}{i-1}.
\end{aligned}
$$

The inner sum is

$$
\begin{aligned}
\sum_{j=i}^d\binom{d-1}{j-1}\binom{j-1}{i-1}
 &=\binom{d-1}{i-1}\sum_{j=i}^d\binom{d-i}{j-i}\\
 &=2^{d-i}\binom{d-1}{i-1}.
\end{aligned}
$$

Consequently

$$
\phi(-n,d)=(-1)^{d-1}\sum_{i=1}^d
          \phi(n,i)2^{d-i}\binom{d-1}{i-1}.
\tag{10}
$$

By [2, Remark 2.8], $\phi(n,i)=0$ for $i>N(n)$. Conversely if $i>d$, the binomial term in (1) is zero by convention. Thus taking the sum up to $N(n)$ instead of $d$ and extracting the factor $2^d$ yields exactly (1). This proves Theorem 1.

# 4. Scope and prior work

This deduction uses the already available Schur Q expression for the SDP-degree from [2, Theorem 5.2], itself the resolution of the earlier Nie--Ranestad--Sturmfels conjecture, and the already proved relation (5) to the ML-degree and polynomiality. All of these, and the odd-power-sum property of Schur Q-functions, are prior mathematics. Our contribution is to apply the signed binomial transform (8) and the parity (7) to obtain the negative-size reciprocity requested in [1]. It is a direct consequence of those existing results, not a new formula for general SDP-degrees or a new symmetric-function theory. We make no claim concerning the separate search for a geometric or statistical interpretation of the negative values mentioned in [1]. The initial-value results at $-1$ and $0$ are Gałązka's earlier theorems, not new cases here. Targeted searches of relevant academic titles and public claim metadata did not identify a published or publicly claimed proof of this exact full reciprocity formula; this is a bounded priority check, not an assertion of absolute originality.

The accompanying standard-library verifier evaluates both sides independently using the Lascoux-polynomial formula [1, equation (2)] through the singleton and pair formulas of [2, Example 4.4] and Pfaffians [2, Lemmas 2.7 and 5.7]. It checks positive Lascoux-polynomial evaluations against their original complement-set definition [2, Theorem 4.3]. It also evaluates the Schur Q-functions by their classical one-row generating series and Pfaffian formula [4, equations (8.1), (8.10)--(8.11)] to check the parity and transform separately. Tests are exact rational arithmetic for $1\le n\le6$ and $1\le d\le30$, including extrapolated negative values and the positive endpoint. The proof above, rather than this finite test, establishes the full formula.

# References

[1] M. Gałązka, Initial values of ML-degree polynomials, *Advances in Applied Mathematics* 164 (2025), 102831. DOI [10.1016/j.aam.2024.102831](https://doi.org/10.1016/j.aam.2024.102831). [arXiv:2212.12588v2](https://arxiv.org/abs/2212.12588v2), [publisher full article](https://www.sciencedirect.com/science/article/pii/S0196885824001635).

[2] L. Manivel, M. Michałek, L. Monin, T. Seynnaeve and M. Vodička, Complete quadrics: Schubert calculus for Gaussian models and semidefinite programming, *Journal of the European Mathematical Society* 26 (2024), 3091--3135. DOI [10.4171/JEMS/1330](https://doi.org/10.4171/JEMS/1330). [Publisher PDF](https://ems.press/content/serial-article-files/47814), [arXiv:2011.08791](https://arxiv.org/abs/2011.08791).

[3] M. Michałek, L. Monin and J. A. Wiśniewski, Maximum likelihood degree, complete quadrics and $C^*$-action, *SIAM Journal on Applied Algebra and Geometry* 5 (2021), 60--85. DOI [10.1137/20M1335960](https://doi.org/10.1137/20M1335960). [arXiv:2004.07735](https://arxiv.org/abs/2004.07735).

[4] I. G. Macdonald, *Symmetric Functions and Hall Polynomials*, second edition, Oxford University Press, 1995, Chapter III, Section 8, pp. 251--254. [Institutional copy](https://math.berkeley.edu/~corteel/MATH249/macdonald.pdf#page=262).
