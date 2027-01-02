---
title: "Four-cycles of quadratic polynomials in characteristic two"
date: "2027-01-02"
---

# 1. Statement and scope

Bellah, Garton, Tannenbaum and Walton [1, Conjecture 3.2, p. 174] ask whether for each fixed degree $d$ the mean number $\mathcal P(q,d,k)$ of cycles of length $k$ of polynomials of exact degree $d$ over $\mathbb F_q$ satisfies

$$
\mathcal P(q,d,k)=\frac{(q)_k}{kq^k}+O_d(q^{-1}).
\tag{1}
$$

Here $(q)_k=q(q-1)\cdots(q-k+1)$, the mean is over the $q^d(q-1)$ formal polynomials of degree $d$, and each directed cycle is counted once, with its least period (not its marked starting points). The displayed conjecture quantifies over prime powers $q$ with no restriction on their characteristic, with the constant depending only on $d$, not on $k$. The first term is the mean for uniformly random functions on a set of size $q$. We use the genuine quadratic case, outside the elementary degree-zero or degree-one degeneracies. In fact, (1) fails even for one fixed length greater than the degree.

**Theorem.** For every integer $m\ge 1$, put $q=2^m$ and let $\operatorname{Tr}:\mathbb F_q\to\mathbb F_2$ be the field trace. Define the integer

$$
S_q=\sum_{z\in\mathbb F_q}(-1)^{\operatorname{Tr}(z^3+z)}.
$$

Then

$$
\boxed{\displaystyle
\mathcal P(q,2,4)=\frac12+\frac{S_q-6}{4q}.}
\tag{2}
$$

Moreover, $|S_q|\le 2\sqrt q$, and $S_q=0$ whenever $m\equiv2\pmod4$. Consequently

$$
\lim_{m\to\infty}\mathcal P(2^m,2,4)=\frac12,
\qquad
\lim_{m\to\infty}\frac{(2^m)_4}{4(2^m)^4}=\frac14.
\tag{3}
$$

Thus Conjecture 3.2 as stated is false. The discrepancy does not even tend to zero along the characteristic-two fields. This refutation does not depend on the uniformity in $k$ of the proposed error.

# 2. Averaging fixed points of affine linearized maps

In this section work over $\mathbb F_q$, $q=2^m$. Every polynomial $g(x)=l x^2+b x+c$ with $l\ne0$ is conjugate, by the bijection $x\mapsto l x$, to

$$
f_{b,lc}(x)=x^2+b x+lc.
$$

For each nonzero $l$, this gives a bijective reparametrization of $(b,c)$ over all monic quadratics. Conjugacy preserves cycle counts and the number of fixed points of every iterate. Therefore the uniform mean over all exact-degree-two polynomials equals the mean over the $q^2$ monic quadratics $f_{b,c}$.

Write $A_b(x)=x^2+b x$, an $\mathbb F_2$-linear map on $\mathbb F_q$, and let $I$ denote the identity linear map. For an integer $k\ge1$ put

$$
H_k(A)=I+A+\cdots+A^{k-1}.
$$

For the affine map $f_{b,c}(x)=A_b(x)+c$, induction gives $f_{b,c}^k(x)=A_b^k(x)+H_k(A_b)c$, where the superscript means an iterate. The geometric-sum identity for the linear operator implies

$$
f_{b,c}^k(x)-x=H_k(A_b)\big((A_b-I)x+c\big).
$$

For fixed $b$ and $x$, the expression inside the parentheses ranges bijectively over $\mathbb F_q$ as $c$ ranges over the field. Hence, if $F_k(q)$ is the uniform mean number of fixed points of the $k$-th iterate of the quadratic polynomial, interchanging the finite sums over $x$ and $c$ gives

$$
F_k(q)=\frac1q\sum_{b\in\mathbb F_q}|\ker H_k(A_b)|.
\tag{4}
$$

This calculation uses linearized maps but does not assume their invertibility or the existence of a fixed point of the affine map.

Let $a=b+1$ and $C_a=A_b+I$, so $C_a(x)=x^2+a x$. In characteristic two the identities $H_2(A_b)=C_a$ and $H_4(A_b)=C_a^3$ hold; the latter follows by expanding $(I+A_b)^3$. Therefore

$$
F_2(q)=\frac1q\sum_a|\ker C_a|,\qquad
F_4(q)=\frac1q\sum_a|\ker C_a^3|.
\tag{5}
$$

Every point fixed by the fourth iterate has least period $1,2$ or $4$, regardless of the behavior of other points of the map. Removing the points fixed by the second iterate and dividing by the four starting points per directed cycle yields

$$
\mathcal P(q,2,4)=\frac{F_4(q)-F_2(q)}4.
\tag{6}
$$

# 3. Exact kernel counts

The trace is $\operatorname{Tr}(z)=\sum_{i=0}^{m-1}z^{2^i}$. It takes values in $\mathbb F_2$, is invariant under squaring and is a nonzero $\mathbb F_2$-linear functional: the displayed polynomial has degree $q/2<q$ and is nonzero, so cannot vanish on the whole field. The map $v\mapsto v^2+v$ has kernel $\{0,1\}$ and image contained in the trace-zero space. Both spaces of values have cardinality $q/2$. Thus the equation $v^2+v=w$ has exactly two solutions if $\operatorname{Tr}(w)=0$ and none otherwise.

For $a=0$, $C_0$ is the squaring automorphism; every positive power has kernel of cardinality one. For $a\ne0$ the kernel of $C_a$ is $\{0,a\}$, and

$$
C_a(a z)=a^2(z^2+z).
\tag{7}
$$

In particular,

$$
\sum_a|\ker C_a|=2q-1.
\tag{8}
$$

We count the additional points in the second and third kernels, summing over every $a$.

For $a\ne0$, a point of $\ker C_a^2\setminus\ker C_a$ is precisely a point $a z$ with $z^2+z=1/a$. Each $z\notin\{0,1\}$ determines exactly one nonzero $a=1/(z^2+z)$ and exactly one such point. The two kernels for $a=0$ are equal. Consequently

$$
\sum_a \big(|\ker C_a^2|-|\ker C_a|\big)=q-2.
\tag{9}
$$

Similarly, the points of $\ker C_a^3\setminus\ker C_a^2$ are exactly the preimages under $C_a$ of points of $\ker C_a^2\setminus\ker C_a$. For $a\ne0$, such a target is $a z$ with the same relation $1/a=z^2+z$, $z\notin\{0,1\}$. Substituting $x=a v$ in the preimage equation $C_a(x)=a z$ gives

$$
v^2+v=z/a=z^3+z^2.
$$

By trace invariance, its solvability is equivalent to $\operatorname{Tr}(z^3+z)=0$, and in that event there are exactly two preimages. Both excluded elements $z=0,1$ have trace expression zero. Since all preimages of distinct ordered pairs $(a,a z)$ are disjoint when counted with their $a$, the total increase of the kernel cardinalities is

$$
\begin{aligned}
\sum_a \big(|\ker C_a^3|-|\ker C_a^2|\big)
&=2\left(\frac{q+S_q}{2}-2\right)\\
&=q+S_q-4.
\end{aligned}
\tag{10}
$$

The formulas also hold for $q=2$ with the empty set of admissible $z$; in that case $S_2=2$.

Adding (8)--(10) yields $\sum_a|\ker C_a^3|=4q+S_q-7$. Substitution in (5)--(6) gives

$$
\mathcal P(q,2,4)
=\frac{(4q+S_q-7)-(2q-1)}{4q}
=\frac12+\frac{S_q-6}{4q},
$$

as asserted. The count is over the entire coefficient family, not just maps with a particular choice of linear coefficient or constant term.

# 4. Elementary bound for the trace sum

For completeness, the required square-root bound follows directly from an additive quadratic form. Set $Q(z)=\operatorname{Tr}(z^3+z)$ and, for $h,z\in\mathbb F_q$, use the identity

$$
\begin{aligned}
Q(z+h)+Q(z)+Q(h)
&=\operatorname{Tr}(z^2 h+z h^2)\\
&=\operatorname{Tr}\big(z(h^{q/2}+h^2)\big).
\end{aligned}
\tag{11}
$$

All additions of trace values are in $\mathbb F_2$. The second equality follows by raising the argument $z^2h$ of the trace to the $q/2$ power and using $z^q=z$. Orthogonality of the additive signs gives

$$
\sum_{z\in\mathbb F_q}(-1)^{\operatorname{Tr}(z t)}
=\begin{cases}q,&t=0,\\0,&t\ne0.\end{cases}
\tag{12}
$$

Indeed, for $t\ne0$ multiplication by $t$ is bijective and the nonzero trace functional has equally many zeros and ones. On expanding $S_q^2$ and replacing the second summation variable by $z+h$, (11)--(12) give

$$
S_q^2=q\sum_{\substack{h\in\mathbb F_q\\h^{q/2}+h^2=0}}
(-1)^{Q(h)}.
\tag{13}
$$

If $h^{q/2}+h^2=0$, squaring gives $h^4+h=0$. The degree-four polynomial has at most four roots, so the right side of (13) is at most $4q$ and $|S_q|\le2\sqrt q$.

When $m\equiv2\pmod4$, the field contains $\mathbb F_4$. Take $\omega\in\mathbb F_4\setminus\mathbb F_2$, with $\omega^2+\omega+1=0$. Since $m$ is even, $\omega^{q/2}=\omega^2$, and (11) with $h=\omega$ has zero right side. On the other hand,

$$
Q(\omega)
=\operatorname{Tr}(1+\omega)=1.
$$

The last equality follows because the trace on $\mathbb F_4$ gives $(1+\omega)+(1+\omega)^2=1$, repeated $m/2$ times, and $m/2$ is odd. Translating $z$ by $\omega$ therefore reverses each summand in $S_q$, so $S_q=0$. This gives the exact subsequence $\mathcal P(2^m,2,4)=1/2-3/(2\cdot2^m)$ for $m\equiv2\pmod4$.

From the bound on $S_q$, the error from $1/2$ in (2) is at most $1/(2\sqrt q)+3/(2q)$, which tends to zero. The random-function value $(q)_4/(4q^4)$ tends to $1/4$. Their difference tends to $1/4$; in particular it cannot be $O(q^{-1})$. This proves (3).

# 5. Verification, prior work and limits

The accompanying standard-library Python verifier constructs binary finite fields using irreducible polynomials found by exhaustive trial division. It computes the number of points of least period four by literal iteration for all monic quadratics at $q=2,4,8,16,32,64$, independent of the kernel-count argument. It separately checks both kernel increments and the trace formula through $q=512$, including the zero-sum subsequence and the elementary bound. It also enumerates the nonmonic polynomials at the smallest field sizes to check the conjugacy normalization. These finite computations illustrate the proof, not replace it.

The exact monic cycle totals for the six fields in increasing size are $0,2,12,136,400,1952$. Dividing by $q^2$ gives the corresponding means in (2). The theorem itself has no finite upper bound on $q$.

Several ingredients and related results are older. Flynn and Garton [2, Lemma 2.1 and Corollary 2.2] give the elementary interpolation count; the exact-degree averages agree with the random-function term for lengths $k\le d$, as noted in [1, Remark 2.5]. Bellah et al. [1, Section 4] computed finite evidence for quadratics up to $q=241$ and cubics up to $q=73$, with prime powers included. The present conclusion concerns an unbounded sequence and uses $k=4>d=2$.

Characteristic-two quadratic maps as linear maps have been studied before: the introduction of Wadsanthat and Panraksa [3] explicitly places their work in the setting of $x\mapsto x^2+bx$, referring to their earlier joint work with Kositwattanarerk [3, reference 12]. Their paper treats the particular linear map $x\mapsto x^2+x$. Bach and Bridy [4] study graph isomorphism types of general affine-linear transformations. These are not claims of novelty about representing quadratic maps as linearized maps, nor about additive trace sums or their standard quadratic-form bound. Our calculation uses these elementary tools for the specific average in [1]. Results on simultaneous quadratic graphs in odd characteristic, such as [5], concern a different object. Bridy and Garton [6] investigate cycle statistics for fixed integer unicritical polynomials reduced modulo primes, rather than the full quadratic coefficient average in characteristic two.

The conclusion refutes the original unrestricted Conjecture 3.2, not an amended conjecture restricted to odd characteristic; it does not determine the averages for all other cycle lengths. The related total-component estimate in [1, Question 1.1 and Theorem 3.3] is not disproved merely by failure of its sufficient heuristic. The bounded source and title searches for the precise average and conjecture did not identify an earlier explicit formula or refutation of this claim. No absolute priority or external review is asserted.

# References

[1] E. Bellah, D. Garton, E. Tannenbaum and N. Walton, *A probabilistic heuristic for counting components of functional graphs of polynomials over finite fields*, Involve 11 (2018), no. 1, 169--179. [DOI 10.2140/involve.2018.11.169](https://doi.org/10.2140/involve.2018.11.169); [journal PDF](https://msp.org/involve/2018/11-1/involve-v11-n1-p12-s.pdf); [arXiv:1609.07667v1](https://arxiv.org/abs/1609.07667v1).

[2] R. Flynn and D. Garton, *Graph components and dynamics over finite fields*, Int. J. Number Theory 10 (2014), no. 3, 779--792. [DOI 10.1142/S1793042113501224](https://doi.org/10.1142/S1793042113501224); [arXiv:1108.4132v1](https://arxiv.org/abs/1108.4132v1).

[3] A. Wadsanthat and C. Panraksa, *Distribution of cycle lengths of a quadratic map over finite fields of characteristic 2*, Fibonacci Quarterly 57 (2019), no. 1, 35--44. [Journal PDF](https://www.fq.math.ca/Papers/57-1/wadsanthat12092018.pdf). The introduction and reference 12 identify the earlier joint paper A. Wadsanthat, C. Panraksa and W. Kositwattanarerk, *Linear maps given by quadratic polynomials*, East-West J. Math.

[4] E. Bach and A. Bridy, *On the number of distinct functional graphs of affine-linear transformations over finite fields*, Linear Algebra Appl. 439 (2013), 1312--1320. [arXiv:1208.3229v2](https://arxiv.org/abs/1208.3229v2).

[5] B. Mans, M. Sha, I. E. Shparlinski and D. Sutantyo, *Functional graphs of families of quadratic polynomials*, [arXiv:2208.01885v2](https://arxiv.org/abs/2208.01885v2), 2023.

[6] A. Bridy and D. Garton, *The cycle structure of unicritical polynomials*, Int. Math. Res. Not. 2020, no. 23, 9120--9147. [DOI 10.1093/imrn/rny232](https://doi.org/10.1093/imrn/rny232).
