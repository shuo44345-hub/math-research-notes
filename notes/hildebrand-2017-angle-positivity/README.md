# An angle criterion for positive coefficients of a unit-circle polynomial

## Abstract

We prove Conjecture 7.13 of Roland Hildebrand, posed in *Linear Algebra and its Applications* 514 (2017), 1–46. Under the prescribed alternating fractional-part conditions on an increasing list of root angles, all coefficients of the associated reciprocal polynomial are strictly positive exactly when every angle lies in its conjectured interval. The proof works for all orders, both parities, and includes the permitted terminal angle equal to $\pi$. Sufficiency follows from real interlacing, a convex decomposition, and an elementary discrete sine inequality. Necessity uses the signed discrete Fourier transform, an endpoint moment, and averaging over modular inverses to obtain a concave-envelope obstruction. The result is the coefficient conjecture, not a classification of the entire copositive cone.

## 1. Statement and relation to earlier results

Let $n\geq5$ be an integer, $m=\lceil n/2\rceil-2$, and let $0<\zeta_1<\cdots<\zeta_m\leq\pi$. Suppose that the fractional part of $n\zeta_j/(4\pi)$ belongs to $(0,1/2)$ for odd $j$ and $(1/2,1)$ for even $j$. Define

$$q(x)=\prod_{j=1}^m(x^2-2x\cos\zeta_j+1),\qquad
p(x)=\begin{cases}q(x)&n\text{ odd},\\ (x+1)q(x)&n\text{ even}.\end{cases}$$

In either case, $p$ is real, monic and reciprocal of degree $n-3$.

**Theorem (Hildebrand's Conjecture 7.13).** Under these hypotheses all coefficients of $p$ are strictly positive if and only if

$$\frac{(2j+2)\pi}{n}<\zeta_j<\frac{(2j+4)\pi}{n}\qquad(1\leq j\leq m).\qquad (1)$$

This is the precise coefficient assertion of [1, Conjecture 7.13, journal p. 32; arXiv v2 p. 22 of the PDF]. Hildebrand verified it through $n=8$. Earlier equally spaced angle families follow from [2, Theorem 2], cited as [1, Lemma 7.10]. In particular the standard examples in [1] include regularly spaced roots. The smallest-argument conjugate-pair replacement in [1, Lemma 7.12] is [3, Corollary 1.1], and permits the indicated perturbation when the other angles retain regular spacing. The sector-removal result of [3, Theorem 1.1] is also recorded as [2, Theorem 4] and [4, Theorem 6.4]. For the geometric sum polynomial, [2, Theorem 5] gives strict unimodality after removal of a nonempty initial sector of roots. The proof below includes these geometric-sum positivity facts only as ingredients, and allows arbitrary independent angles in every interval of (1). It also proves the converse under the alternating fractional-part hypothesis.

## 2. A discrete sine inequality

Write $a=\pi/n$. For integers $1\leq k,i\leq n-1$, we use the inequality

$$\left|\frac{\sin(kia)}{\sin(ia)}\right|\leq\frac{\sin(ka)}{\sin a}.\qquad (2)$$

Here is an elementary matrix proof, included for completeness. Let $B$ be the adjacency matrix of the path with vertices $1,\ldots,n-1$, and let $U_j$ denote the Chebyshev polynomials of the second kind, defined by $U_0=1$, $U_1(t)=2t$ and $U_{j+1}(t)=2tU_j(t)-U_{j-1}(t)$. Set $M_k=U_{k-1}(B/2)$. The vectors with entries $\sin(ria)$, indexed by $r=1,\ldots,n-1$, are eigenvectors of $B$ with distinct eigenvalues $2\cos(ia)$; this follows from the sine addition formula and the zero boundary values at $r=0,n$. Thus the eigenvalues of $M_k$ are $\sin(kia)/\sin(ia)$.

We verify that $M_k$ is entrywise nonnegative for $1\leq k\leq n-1$. With $e_r$ the $r$th coordinate vector, the path recurrence gives $M_r e_1=e_r$ in that range. The elementary Chebyshev product formula, obtained by induction from the recurrence (or the sine product identity), is

$$U_{k-1}(t)U_{r-1}(t)
=\sum_{s=|k-r|+1,\,|k-r|+3,\ldots,k+r-1}U_{s-1}(t).$$

At the eigenvalues of $B/2$, the term $U_{n-1}$ vanishes and $U_{s-1}=-U_{2n-s-1}$ for $n<s\leq2n-3$. The latter identity follows from $\sin(sia)=-\sin((2n-s)ia)$. Each reflected index $2n-s$ has the same parity as $s$ and is in the original summation range below $n$ because $k,r\leq n-1$. It cancels one of the lower terms. Therefore $M_k e_r$ is a sum of distinct standard coordinate vectors with nonnegative coefficients. This proves the asserted entrywise nonnegativity.

The vector $v_r=\sin(ra)$ is strictly positive and satisfies $M_kv=(\sin(ka)/\sin a)v$. For a nonnegative matrix, any eigenvalue has modulus at most the eigenvalue corresponding to a strictly positive eigenvector: conjugation by the diagonal matrix of that vector produces a nonnegative matrix of constant row sum, so the maximum row-sum norm is the claimed bound. Applying this to the displayed eigenvalues proves (2). For $i=2$ and $2\leq k\leq n-2$, (2) is strict, as

$$\frac{\sin(2ka)}{\sin(2a)}
=\frac{\sin(ka)}{\sin a}\frac{\cos(ka)}{\cos a},\qquad |\cos(ka)|<\cos a.$$

The weak inequality also holds for $k=0,n$ by vanishing of both numerators. This proof uses only the path recurrence and finite-dimensional matrix algebra.

## 3. Sufficiency by interlacing

For each $1\leq i\leq m+1$ put

$$Q_i(x)=x^2-2x\cos(2ia)+1,\qquad
P_i(x)=\frac{1+x+\cdots+x^{n-1}}{Q_i(x)}.$$

These are polynomials because the conjugate roots of $Q_i$ are distinct nonreal $n$th roots of unity. Here $m+1=\lfloor(n-1)/2\rfloor<n/2$. In particular $P_1$ has degree $n-3$. Direct expansion of the geometric series and of $1/Q_i$ gives, for $0\leq j<n$,

$$[x^j]P_i(x)=\frac{\sin((j+1)ia)\sin((j+2)ia)}{\sin(ia)\sin(2ia)}.\qquad (3)$$

To check (3), note that $[x^k](1/Q_i)=\sin(2(k+1)ia)/\sin(2ia)$, as follows from the quadratic recurrence, and sum this sine progression for $k=0,\ldots,j$. The factor $1-x^n$ in the numerator of the geometric sum has no effect at these indices. The denominator is nonzero since $0<ia<\pi/2$. Formula (3) is positive for $i=1$ and $0\leq j\leq n-3$; the two sine arguments by then lie strictly between $0$ and $\pi$.

We also need the polynomials

$$F_i(x)=(x+1)^2 P_1(x)/Q_i(x)\qquad(2\leq i\leq m+1).$$

They are polynomials of degree $n-3$, since $Q_i$ divides $P_1$. Define $D_{i,j}=[x^j](x+1)^2P_i(x)$. Combining three adjacent coefficients in (3) gives

$$D_{i,j}=\frac{\sin^2((j+1)ia)+\sin^2(jia)}{\sin^2(ia)}\qquad(1\leq j\leq n-2).\qquad (4)$$

Indeed, writing the numerator of (3) as half a difference of cosines, the sum of the three terms with weights $1,2,1$ simplifies to $(1-\cos(ia)\cos((2j+1)ia))/\sin^2(ia)$, which equals (4). The needed coefficient at $j-2=-1$ when $j=1$ is zero, consistent with the sine product formula.

By (2), $D_{1,j}\geq D_{i,j}$ at every index of (4). Moreover $D_{1,j}>D_{2,j}$: at least one of $j,j+1$ is between $2$ and $n-2$, so at least one of the two squared inequalities is strict. Since

$$Q_i-Q_1=2(\cos(2a)-\cos(2ia))x,$$

the partial-fraction identity

$$F_i(x)=\frac{(x+1)^2(P_1(x)-P_i(x))}{2(\cos(2a)-\cos(2ia))x}$$

shows that all coefficients of every $F_i$ are nonnegative, and every coefficient of $F_2$ is strictly positive. The denominator constant is positive for $2\leq i\leq m+1$.

Assume now (1). Use the real variable $y=x+x^{-1}$ and define

$$R(y)=\prod_{j=1}^m(y-2\cos\zeta_j),\qquad
S(y)=(y+2)\prod_{i=2}^{m+1}(y-2\cos(2ia)).$$

The $m+1$ roots of $S$ are distinct. Ordered from largest to smallest, they are $s_2,\ldots,s_{m+1},-2$, where $s_i=2\cos(2ia)$. The $m$ roots of $R$ are between consecutive roots of $S$ by (1) and monotonicity of cosine on $[0,\pi]$. Every such location is strictly interior except possibly the last root of $R$ coinciding with $-2$ when $n$ is odd and $\zeta_m=\pi$. Specifically, when $n$ is even the last interval in (1) ends at $\pi$; when $n$ is odd it extends past $\pi$, and the original allowed endpoint is $\pi$.

By partial fractions,

$$R(y)=\sum_{s:S(s)=0}\lambda_s\frac{S(y)}{y-s},
\qquad \lambda_s=\frac{R(s)}{S'(s)}.$$

The interlacing sign pattern yields $\lambda_s>0$ for every nonterminal $s$, and $\lambda_{-2}\geq0$; the only possible zero is the terminal term just described. Since both $R$ and $S$ are monic and their degrees differ by one, $\sum_s\lambda_s=1$.

Multiplying by $x^m$ and, for even $n$, by $x+1$, converts the terminal quotient $S(y)/(y+2)$ to $P_1$, and every other quotient $S(y)/(y-s_i)$ to $F_i$. To see this, $x(y-s_i)=Q_i(x)$ and $x(y+2)=(x+1)^2$. Also

$$1+x+\cdots+x^{n-1}=
\begin{cases}
\prod_{i=1}^{m+1}Q_i(x)&n\text{ odd},\\
(x+1)\prod_{i=1}^{m+1}Q_i(x)&n\text{ even}.
\end{cases}$$

Hence the same partial fractions give

$$p(x)=\lambda_{-2}P_1(x)+\sum_{i=2}^{m+1}\lambda_{s_i}F_i(x).\qquad (5)$$

Every summand has nonnegative coefficients, and $\lambda_{s_2}>0$ while $F_2$ has strictly positive coefficients. This proves strict positivity even when $\lambda_{-2}=0$. In particular the odd terminal case $\zeta_m=\pi$ has not been discarded.

## 4. The allowable angle patterns

We turn to necessity. Normalize $\eta_j=n\zeta_j/(2\pi)$. The alternating fractional-part condition is exactly that $\eta_j$ is not an integer and that its integer part $a_j=\lfloor\eta_j\rfloor$ satisfies $a_j\equiv j-1\pmod 2$. Because the angles are increasing and consecutive integer parts have different parity, $a_{j+1}\geq a_j+1$. Thus $a_j-(j-1)$ is a nondecreasing sequence of nonnegative even integers. On the other hand $\eta_m\leq n/2$ and the parity requirement imply $a_m\leq m+1$ for either parity of $n$. Therefore every difference $a_j-(j-1)$ is either $0$ or $2$.

It follows that there is a unique integer $r\in\{0,\ldots,m\}$ such that

$$a_j=j-1\quad(1\leq j\leq r),\qquad
a_j=j+1\quad(r<j\leq m).\qquad (6)$$

The desired intervals (1) correspond precisely to $r=0$. We will show that $r\geq1$ is incompatible with strict positivity. Informally the angles occupy all successive open root cells in the permitted interval except two adjacent cells; the position of this gap pair is encoded by $r$.

## 5. Fourier coefficients and an endpoint moment

Put $K=\lfloor(n-1)/2\rfloor=m+1$, $t_k=\pi k/n$, $\omega=e^{2\pi i/n}$, and define the signed real samples

$$b_k=e^{3it_k}p(\omega^k)\quad(0\leq k<n).$$

As $\deg p=n-3$, direct evaluation of each quadratic factor gives

$$b_k=(-1)^k\prod_{j=1}^m(2\cos(2t_k)-2\cos\zeta_j)
\begin{cases}1&n\text{ odd},\\ 2\cos t_k&n\text{ even}.\end{cases}$$

In particular $b_0=p(1)>0$. For $1\leq k\leq K$, the sign of the product before the factor $(-1)^k$ is determined by the number of angles strictly below $2t_k$. No angle equals such a grid point. By (6), the signs are

$$b_\kappa<0,\qquad b_k>0\quad(0\leq k\leq K,\ k\ne\kappa),
\qquad \kappa=r+1.\qquad (7)$$

Indeed for $k\leq r$ the count is $k$, at $k=r+1$ it is $r$, and for $k\geq r+2$ it is $k-2$. This remains true at the last grid point if an odd terminal angle equals $\pi$. We have $b_{n-k}=-b_k$ for $1\leq k<n$, using reciprocity and reality, or the defining expression and complex conjugation. In even order the midpoint satisfies $p(-1)=0$ and $b_{n/2}=0$.

For the following identities put $w_0=b_0$, $w_k=2b_k\cos t_k$ for $1\leq k\leq K$, and $z_k=\sec^2t_k$. In particular the weights have exactly the signs of (7), as $0\leq t_k<\pi/2$. Write $p_j=[x^j]p$, with $p_{n-2}=p_{n-1}=0$ by its degree. Discrete Fourier inversion gives

$$n p_j=\sum_{k=0}^K w_k\frac{\cos((2j+3)t_k)}{\cos t_k}
\qquad(0\leq j<n).\qquad (8)$$

Indeed, before pairing conjugate samples the formula is $n p_j=\sum_{k=0}^{n-1}b_k e^{-i(2j+3)t_k}$. For odd $2j+3$ the paired terms from $k,n-k$ are twice $b_k\cos((2j+3)t_k)$. The missing coefficient $p_{n-1}=0$, corresponding to $2j+3=2n+1$, yields

$$\sum_{k=0}^K w_k=0.\qquad (9)$$

We next prove the critical endpoint inequality

$$\sum_{k=0}^K w_kz_k\leq0.\qquad (10)$$

For odd $n$, sum Fourier inversion against $(-1)^j$ over $j=0,\ldots,n-1$. The geometric sum is $2/(1+\omega^{-k})$, since $(-\omega^{-k})^n=-1$. Substituting $p(\omega^k)=e^{-3it_k}b_k$ and pairing gives

$$n p(-1)=\sum_{k=0}^K w_k\frac{\cos(2t_k)}{\cos^2t_k}
=\sum_{k=0}^K w_k(2-z_k)=-\sum_{k=0}^K w_kz_k.$$

As $p(-1)=q(-1)=\prod_j(2+2\cos\zeta_j)\geq0$, this proves (10), including equality at a terminal angle of $\pi$.

For even $n$, instead differentiate the Fourier-inverted coefficient expansion at $-1$. For $k\ne n/2$, let $v=-\omega^{-k}$; then $v^n=1$ and $v\ne1$. Differentiating the finite geometric sum at such a $v$ gives $\sum_{j=0}^{n-1}jv^{j-1}=-nv^{n-1}/(1-v)$. The omitted midpoint contributes zero because its sample is $p(-1)=0$. Hence

$$p'(-1)=\sum_{k\ne n/2}\frac{p(\omega^k)}{1+\omega^{-k}}
=\frac12\sum_{k=0}^K w_k\frac{\cos(2t_k)}{\cos^2t_k}
=-\frac12\sum_{k=0}^K w_kz_k.$$

Here the term $k=0$ in the middle expression is $b_0/2$. Since $p=(x+1)q$ implies $p'(-1)=q(-1)\geq0$, (10) follows in this case as well.

Under the desired strict positivity assumption, (8) implies in particular that

$$\sum_{k=0}^K w_k h_L(k)\geq0,qquad
h_L(k)=\frac{\cos(Lt_k)}{\cos t_k},\qquad L\text{ odd}.\qquad (11)$$

The assertion holds for every odd $L$ modulo $2n$: all odd residues other than $1,2n-1$ correspond to coefficients of $p$, and these two exceptional residues correspond to the missing zero coefficients. Thus any average of the expressions in (11) is nonnegative.

## 6. A concave-envelope obstruction

We use an elementary observation. Suppose $w_k$ satisfy (7), (9) and (10) with $\kappa\geq2$. If $g(k)$ is an average of functions $h_L(k)$ and has an envelope

$$g(k)\leq H(z_k),\qquad g(\kappa)=H(z_\kappa),$$

where $H$ is increasing and strictly concave on $[1,\infty)$, then (11) is impossible. In fact, let $T(z)=H(z_\kappa)+H'(z_\kappa)(z-z_\kappa)$ be its tangent line. For $k\ne\kappa$ the positive weights multiply $g(k)\leq H(z_k)\leq T(z_k)$; equality holds at the negative weight, and strict inequality holds at $k=0$ because $z_0=1<z_\kappa$. Therefore

$$\sum_k w_k g(k)<\sum_k w_kT(z_k)
=H'(z_\kappa)\sum_k w_kz_k\leq0,$$

contradicting (11). A constant envelope $H=1$ yields the same contradiction if there is any strict inequality at a positive weight, without needing strict concavity.

First, if $n$ is odd and $\kappa$ is even, take $L=n$, an allowed odd residue. Then $h_n(k)=(-1)^k\sec t_k\leq\sqrt{z_k}$, with equality at $\kappa$. The envelope $H(z)=\sqrt z$ has the required concavity and monotonicity, so this entire case is impossible. We can thus restrict to $n$ even or $\kappa$ odd.

For all remaining cases we will use envelopes

$$H_\alpha(z)=\sqrt z\cos\big(\alpha\arccos(1/\sqrt z)\big),\qquad 0<\alpha\leq1.\qquad (12)$$

For $\alpha=1$ this is the constant $1$. For $0<\alpha<1$ it is increasing and strictly concave on $[1,\infty)$. To prove this last statement, set $x=1/\sqrt z=\cos t$, and $C(x)=\cos(\alpha\arccos x)$. Direct differentiation gives

$$H_\alpha'(z)=\frac{x}{2}(C-xC'),\qquad
H_\alpha''(z)=-\frac{x^3}{4(1-x^2)}
\left[(1-(1-\alpha^2)x^2)C-xC'\right].$$

For the second formula one can use $(1-x^2)C''-xC'+\alpha^2C=0$, which follows by differentiating the cosine definition. Now $C>0$, and

$$\frac{xC'}{C}=\alpha\cot t\tan(\alpha t)\leq\alpha^2,$$

because tangent is convex on $[0,\pi/2)$, so $\tan(\alpha t)\leq\alpha\tan t$. The first derivative is therefore strictly positive, while the square bracket in the second derivative is at least $(1-\alpha^2)(1-x^2)C>0$ for $0<x<1$. Continuity at $z=1$ proves the asserted strict tangent comparison also there.

## 7. Modular averaging supplies the envelope

Assume $\kappa\geq2$ and retain the case not yet excluded, that $n$ is even or $\kappa$ is odd. Let

$$d=\gcd(\kappa,2n),\qquad M=2n/d,\qquad c=\kappa/d,$$

so $\gcd(c,M)=1$ and $c<M/4$, since $\kappa\leq K<n/2$. Choose a residue $L_0$ with $cL_0\equiv1\pmod M$; if $M$ is even it is odd, and if $M$ is odd choose its representative to be odd. Let $\mathcal L$ be the set of all odd residues modulo $2n$ satisfying this congruence. We will prove

$$g(k)=\frac1{|\mathcal L|}\sum_{L\in\mathcal L}h_L(k)
\leq\frac{\cos(t_k/c)}{\cos t_k}=H_{1/c}(z_k),\qquad
g(\kappa)=H_{1/c}(z_\kappa).\qquad (13)$$

**Case A: $M$ even.** The set $\mathcal L$ consists of the $d$ residues $L_0+M j$ for $0\leq j<d$. The average of the exponentials $e^{i L t_k}$ vanishes unless $d\mid k$ by the finite geometric progression, and equals $e^{iL_0t_k}$ when $d\mid k$. When the average vanishes the inequality in (13) is immediate, as its right side is positive. Otherwise write $k=d h$. Thus $t_k=2\pi h/M$ and $0\leq h<M/4$. Take an integer representative $u$ of $L_0h$ modulo $M$ with least absolute value, $|u|\leq M/2$. We have $cu\equiv h\pmod M$; because $h<M/4$, necessarily $c|u|\geq h$. Therefore by monotonicity of cosine on $[0,\pi]$,

$$\cos(L_0t_k)=\cos(2\pi u/M)\leq\cos(2\pi h/(cM))=\cos(t_k/c).$$

At $k=\kappa$, we have $h=c$ and the least absolute residue is $u=1$ because $cL_0\equiv1$. This gives equality in (13).

**Case B: $M$ odd.** Then $d$ is even and $\mathcal L$ consists of the $d/2$ residues $L_0+2Mj$ for $0\leq j<d/2$. The average vanishes unless $d/2\mid k$, in which case the same geometric sum is constant. For a retained index write $k=(d/2)h$, so $t_k=\pi h/M$ and $0\leq h<M/2$. Take an integer representative $u$ of $L_0h$ modulo $2M$ with $|u|\leq M$. Again $cu\equiv h\pmod M$ and therefore $c|u|\geq h$. It follows that

$$\cos(L_0t_k)=\cos(\pi u/M)\leq\cos(\pi h/(cM))=\cos(t_k/c).$$

At $k=\kappa$, now $h=2c$, and $L_0(2c)\equiv2\pmod {2M}$, giving the least absolute residue $u=2$ and equality. This proves (13) in both cases, with no coprimality restriction on $\kappa$ and $n$.

If $c>1$, the envelope (12) with $\alpha=1/c$ is increasing and strictly concave, so Section 6 contradicts the nonnegative average in (11). If $c=1$, the envelope is $1$, and there is a strict inequality at the positive weight $w_1$: in Case A, $d=\kappa\geq2$ and $d\nmid1$, so $g(1)=0$; in Case B, $M$ odd forces $d$ even and the retained case forces $n$ even, so $d$ is divisible by $4$ and $d/2\nmid1$. Thus $g(1)=0$ here too. Since $\kappa\geq2$, (7) ensures $w_1>0$. The constant-envelope version of Section 6 gives the contradiction. The case of odd $n$ and even $\kappa$, in particular $\kappa=2$, was handled directly before (12).

We conclude that $\kappa=1$, equivalently $r=0$ in (6). This is exactly the interval condition (1), proving necessity and completing the theorem.

## 8. Exact finite illustrations and scope

The supplied standalone Python verifier checks the integer path-Chebyshev nonnegativity recurrence and the modular lifting, filtering, residue bound and equality calculations over finite ranges. It also verifies selected polynomials with rational root cosines certified to lie in their specified open angular cells via rational trigonometric bounds, including the allowed odd terminal endpoint. These examples are illustrative; there is no finite cutoff or numerical assumption in the proof. The theorem settles the stated strict-positivity conjecture at every order $n\geq5$, not a broader conjecture about all positive-coefficient unit-circle polynomials without the alternating hypotheses, nor a claim about all extremal copositive matrices. Targeted scholarly title and statement searches did not locate another complete resolution of the coefficient conjecture; this is not an assertion of absolute priority or external peer review.

## References

[1] R. Hildebrand, Copositive matrices with circulant zero support set, *Linear Algebra and its Applications* 514 (2017), 1–46. DOI: [10.1016/j.laa.2016.10.026](https://doi.org/10.1016/j.laa.2016.10.026); [arXiv:1603.05111v2](https://arxiv.org/abs/1603.05111v2).

[2] R. Evans and J. Greene, Polynomials with nonnegative coefficients whose zeros have modulus one, *SIAM Journal on Mathematical Analysis* 22(4) (1991), 1173–1182. DOI: [10.1137/0522076](https://doi.org/10.1137/0522076).

[3] R. W. Barnard, W. Dayawansa, K. Pearce and D. Weinberg, Polynomials with nonnegative coefficients, *Proceedings of the American Mathematical Society* 113(1) (1991), 77–85. DOI: [10.1090/S0002-9939-1991-1072329-2](https://doi.org/10.1090/S0002-9939-1991-1072329-2).

[4] R. Loewy, M. A. Perles and B. S. Tam, Maximal exponents of polyhedral cones (III), *Transactions of the American Mathematical Society* 365(7) (2013), 3535–3573. DOI: [10.1090/S0002-9947-2013-05879-5](https://doi.org/10.1090/S0002-9947-2013-05879-5).
