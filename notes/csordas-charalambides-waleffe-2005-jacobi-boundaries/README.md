---
title: "Consecutive Jacobi derivative polynomials interlace on two boundary segments"
date: "2 January 2027"
---

**Abstract.** Conjecture 2 of Csordas, Charalambides and Waleffe asks for consecutive even-derivative polynomials of Jacobi polynomials to have interlacing zeros. We prove strict interlacing for every degree on two boundary segments of the parameter region not covered by the earlier positive-pair and shifted-stability results: $\beta=0,\ 0<\alpha\leq1$ and $\alpha=1,\ -1<\beta\leq0$. The first proof establishes strict Hurwitz stability at the singular Jacobi parameter $\beta-1=-1$ using ordinary integrable orthogonality and an endpoint energy argument. The second uses a differential identity for generalized Bessel polynomials to bound their phase derivative and prove real-rootedness of the shifted even-derivative polynomial. Both proofs use the exact reduction of Dyachenko and van Bevern. We make no claim about the remaining open interior.

# 1. Statement and earlier results

For the Jacobi polynomials in the standard normalization, put

$$
\begin{aligned}
F_n^{(\alpha,\beta)}(z)
&=\sum_{j=0}^n (P_n^{(\alpha,\beta)})^{(j)}(1)z^j,\\
\phi_n^{(\alpha,\beta)}(t)
&=\sum_{k=0}^{\lfloor n/2\rfloor}(P_n^{(\alpha,\beta)})^{(2k)}(1)t^k .
\end{aligned}
$$

Here the superscript $(j)$ outside the parentheses denotes the $j$th derivative in the Jacobi variable. There is no division by $j!$ in either definition. For $\alpha>-1$ we use the coefficient formula

$$
\frac{(P_n^{(\alpha,\beta)})^{(j)}(1)}{P_n^{(\alpha,\beta)}(1)}
=\frac{n(n-1)\cdots(n-j+1)(n+\alpha+\beta+1)_j}{2^j(\alpha+1)_j},
\qquad P_n^{(\alpha,\beta)}(1)=\binom{n+\alpha}{n},
\tag{1}
$$

where $(a)_j=a(a+1)\cdots(a+j-1)$ and empty products are one. The formula follows by differentiating the terminating hypergeometric expression for the Jacobi polynomial. It also defines the parameter values $\beta\leq-1$ used below, without requiring their potentially singular weight functions to define orthogonal systems.

Csordas, Charalambides and Waleffe [1, Theorems 1 and 2] proved that $F_n^{(\alpha,\beta)}$ is strictly Hurwitz stable and that the zeros of $\phi_n^{(\alpha,\beta)}$ are negative and simple for $-1<\alpha\leq1,\ \beta>-1,\ n\geq2$. Conjecture 2 in their author-revised manuscript asks that the zeros of $\phi_n^{(\alpha,\beta)}$ and $\phi_{n-1}^{(\alpha,\beta)}$ interlace, for $n\geq3$.

Earlier work must be distinguished from the boundary results here. Charalambides and Waleffe [2, Theorem 3.10] established the positive-pair result for $-1<\alpha,\beta\leq0$ and for $0<\alpha,\beta\leq1$. Dyachenko and van Bevern [3, Theorem CW*] gave the consecutive interlacing result in the ranges $-1<\alpha<0,\ \beta>-1$; $0\leq\alpha<1,\ \beta>0$; and $1\leq\alpha<2,\ \beta>1$. In the original parameter region the residual rectangle after these results is $0<\alpha\leq1,\ -1<\beta\leq0$. In particular, $\alpha=0,\ \beta\leq0$ and $\alpha=1,\ \beta>0$ are not new cases in this note.

**Theorem.** For every integer $n\geq4$, the two polynomials $\phi_n^{(\alpha,\beta)}$ and $\phi_{n-1}^{(\alpha,\beta)}$ have simple negative zeros which strictly interlace in each of the following cases:

1. $\beta=0$ and $0<\alpha\leq1$;
2. $\alpha=1$ and $-1<\beta\leq0$.

This includes even and odd $n$, with the usual alternating order for degrees differing by one or equal. The $n=3$ case of the original conjecture is elementary: the normalized $\phi_2$ and $\phi_3$ are linear, and their positive coefficients of $t$ in (1) are distinct because $n(n-1)(n+\alpha+\beta+1)(n+\alpha+\beta+2)$ strictly increases from $n=2$ to $3$ in the region under discussion.

The key earlier reduction we use is Dyachenko and van Bevern [3, Lemma 2, pp. 6--7 of the preprint]. For $\alpha>-1$, $n+\alpha+\beta>0$ and $n\geq4$, strict negative consecutive interlacing is equivalent to $\phi_n^{(\alpha,\beta-1)}$ having only simple real zeros. These are the hypotheses of the lemma itself, even though its applications elsewhere in [3] discuss narrower ranges. Both boundary segments above satisfy them. In particular the shift is allowed at $\beta=0$ and at $\alpha=1$. Thus we prove simple negative zeros of the shifted polynomial in both cases. We also use the classical Hermite--Biehler theorem in the form employed in [1, Theorem 2] and [3]: if a real polynomial $F(z)=E(z^2)+z O(z^2)$ is strictly Hurwitz stable and has positive constant and leading coefficients, then in our positive-coefficient applications $E(t)$ and $tO(t)$ have simple nonpositive, strictly interlacing zeros, with the zero at $0$ belonging only to $tO(t)$.

# 2. The edge $\beta=0$: stability at a singular weight

We prove that $F_n^{(\alpha,-1)}$ is strictly Hurwitz stable for $0<\alpha\leq1$. The idea of the integral identity is the energy argument of [1, Theorem 1], but the weight with exponent $-1$ is not integrable by itself. We justify the relevant pairings directly and prove strictness at the endpoint $\alpha=1$.

Write $p(x)=P_n^{(\alpha,-1)}(x)$. By the normalized coefficient formula (1),

$$
p(x)=\frac{n+\alpha}{2n}(1+x)P_{n-1}^{(\alpha,1)}(x)=(1+x)p_0(x).
\tag{2}
$$

For example, comparing normalized derivatives at one proves (2): the $j$th normalized derivative of the right side is the sum of the $j$th normalized derivative of $P_{n-1}^{(\alpha,1)}$ and $j/2$ times its $(j-1)$st normalized derivative, which simplifies to (1) with parameters $(\alpha,-1)$. The factor at $x=1$ is fixed by the two binomial normalizations. Thus $p(-1)=0$ and $p_0$ is an ordinary Jacobi polynomial up to its nonzero scalar.

Let $\mu$ be a zero of $F_n^{(\alpha,-1)}$, and put

$$
f(x)=\sum_{j=0}^n \mu^j p^{(j)}(x).
$$

Then $\mu\ne0$ since $p(1)>0$, $f(1)=0$, and

$$
f-p=\mu f'.
\tag{3}
$$

The leading coefficient of $f$ is that of $p$. Set

$$
w(x)=(1-x)^{\alpha-1},\qquad
W(x)=\frac{(1-x)^\alpha}{1+x},\qquad
H(x)=\frac{(1+x)f(x)}{1-x}.
$$

Because $f(1)=0$, $H$ is a polynomial of degree $n$ with leading coefficient opposite to that of $p$. Hence $H+p$ has degree at most $n-1$ and is divisible by $1+x$. It follows from ordinary Jacobi orthogonality that

$$
\int_{-1}^1 p(H+p)W\,dx=0,
\qquad
\int_{-1}^1 pfw\,dx=-\int_{-1}^1 p^2W\,dx .
\tag{4}
$$

Indeed, setting $H+p=(1+x)u(x)$ reduces the first integral in (4) to $\int_{-1}^1 p_0(x)u(x)(1-x)^\alpha(1+x)\,dx$, where $\deg u\leq n-2$. Both terms of (4) are integrable separately, by (2) at $-1$ and $f(1)=0$ at $1$. This reasoning works for complex $u$ by linearity, and (4) holds with $f$ replaced by its complex conjugate as well.

Multiplying (3) by $\bar f/\mu$, adding its complex conjugate and integrating against $w$, we obtain (using (4))

$$
\left(\frac1\mu+\frac1{\bar\mu}\right)
\left(\int_{-1}^1 |f|^2w\,dx+\int_{-1}^1 p^2 W\,dx\right)
=\int_{-1}^1 (|f|^2)'w\,dx .
\tag{5}
$$

Integration by parts gives the right side as

$$
-2^{\alpha-1}|f(-1)|^2-\int_{-1}^1 |f|^2 w'\,dx .
\tag{6}
$$

The boundary term at $1$ vanishes since $f(1)=0$ and $\alpha>0$. The derivative integral is finite since $|f|^2$ is $O((1-x)^2)$ there. For $0<\alpha<1$, $w'=(1-\alpha)(1-x)^{\alpha-2}>0$ on the open interval, so (6) is strictly negative. The bracket in (5) is positive. As $1/\mu+1/\bar\mu=2\operatorname{Re}(\mu)/|\mu|^2$, strict Hurwitz stability follows for $\alpha<1$.

It remains to treat $\alpha=1$. Equations (5)--(6) imply $\operatorname{Re}\mu\leq0$, with equality only if $f(-1)=0$. Suppose equality. Equation (3) and $p(-1)=0$ also imply $f'(-1)=0$. Therefore $g=f/(1+x)$ is a nonzero polynomial of degree $n-1$ with $g(-1)=0$, and

$$
g-p_0=\mu Dg,\qquad Dg=g'+\frac{g}{1+x}.
\tag{7}
$$

Here $Dg$ is a polynomial of degree at most $n-2$. Multiply (7) by $\overline{Dg}(1-x^2)$ and integrate. Since $p_0$ is a scalar multiple of $P_{n-1}^{(1,1)}$, its inner product with $Dg$ is zero. Taking real parts gives

$$
\begin{aligned}
\operatorname{Re}\mu \int_{-1}^1 |Dg|^2(1-x^2)\,dx
&=\tfrac12\int_{-1}^1 (|g|^2)'(1-x^2)\,dx
 +\int_{-1}^1 |g|^2(1-x)\,dx\\
&=\int_{-1}^1 |g|^2\,dx>0 ,
\end{aligned}
$$

where the second equality is integration by parts with vanishing endpoint weight. This contradicts $\operatorname{Re}\mu=0$. Hence the stability on the entire edge is strict. Hermite--Biehler now proves that $\phi_n^{(\alpha,-1)}$ has only simple negative zeros, and [3, Lemma 2] gives the first assertion of the theorem.

# 3. The edge $\alpha=1$: a phase inequality

Fix $-1<B\leq0$ (we use the letter $B$ for $\beta$ in this proof) and $n\geq4$. Let

$$
Y(z)=\frac{F_n^{(0,B)}(z)}{P_n^{(0,B)}(1)}
=\sum_{j=0}^n c_j z^j,\qquad
N=n(n+B+1).
$$

Formula (1) gives $c_0=1$ and

$$
2j c_j=(n-j+1)(n+B+j)c_{j-1}\quad(1\leq j\leq n).
\tag{8}
$$

All these coefficients are positive. This is a classical generalized Bessel polynomial [4], with equation

$$
z^2Y''+[(B+2)z+2]Y'-NY=0.
\tag{9}
$$

For completeness, (9) follows by equating consecutive coefficients using (8), including the vanishing top coefficient. The remaining calculations are derived below from (9); we do not assume an interlacing theorem about these Bessel polynomials.

**Phase inequality.** For any continuously chosen argument $\theta(x)$ of $Y(ix)$ on $x>0$,

$$
\theta'(x)<\frac{2}{x^2}.
\tag{10}
$$

To prove it, let $y>0$, $g(y)=e^{iy}Y(i/y)$, and $q(y)=1-N/y^2$. The substitution in (9) gives

$$
g''-\frac B y g'+\left(q+\frac{iB}{y}\right)g=0.
\tag{11}
$$

Put $p(y)=|g(y)|^2$ and $J(y)=\operatorname{Im}(\bar g(y)g'(y))$. They are finite even Laurent polynomials in $y$:

$$
p(y)=\sum_{k=0}^n d_k y^{-2k},\qquad
J(y)=\sum_{k=0}^n e_k y^{-2k},\qquad d_0=e_0=1.
$$

In fact $p=|Y(i/y)|^2$ is even, and $J=p+\operatorname{Im}(\overline{Y(i/y)}\, (Y(i/y))')$; in the derivative term only odd sums of coefficient indices can have nonzero imaginary part, giving only even powers of $y^{-1}$ of degree at most $2n$.

Direct differentiation using (11) gives

$$
\begin{aligned}
J' &=\frac B y(J-p),\\
p'' &=2|g'|^2+\frac B y p'-2qp,\\
(|g'|^2)'&=\frac{2B}{y}|g'|^2-qp'-\frac{2B}{y}J.
\end{aligned}
\tag{12}
$$

The last identity uses $\operatorname{Re}(i g\overline{g'})=J$. Eliminating $|g'|^2$ from (12) yields

$$
p'''=\frac{3B}{y}p''+
\left[-4q-\frac{2B^2+B}{y^2}\right]p'
+\left[\frac{4Bq}{y}-2q'\right]p-\frac{4B}{y}J .
\tag{13}
$$

The first identity in (12) and $2k+B>0$ imply

$$
e_k=\frac{B}{2k+B}d_k,\qquad k\geq1 .
\tag{14}
$$

For clarity, comparing the coefficient of $y^{-2k-1}$ in (13), substituting (14), gives

$$
\frac{16k(k+B)}{2k+B}d_k
=4(2k+B-1)\bigl[N-(k-1)(k+B)\bigr]d_{k-1}.
$$

Here the terms with index $k$ on the right before rearrangement are $8k d_k+4B(d_k-e_k)$; the terms with index $k-1$, together with the left derivative, yield the displayed factor. As $N-(k-1)(k+B)=(n+B+k)(n+1-k)$, we have

$$
d_k=\frac{(2k+B)(2k+B-1)(n+B+k)(n+1-k)}
{4k(k+B)}\,d_{k-1}\quad(1\leq k\leq n).
\tag{15}
$$

All factors in this ratio are positive because $B>-1$. In particular $d_k>0$. Equations (14)--(15) show

$$
p(y)+J(y)=2+\sum_{k=1}^n
\frac{2(k+B)}{2k+B}d_k y^{-2k}>0 .
\tag{16}
$$

The polynomial $Y$ is strictly Hurwitz stable by [1, Theorem 1], applied at $\alpha=0,\ \beta=B>-1$, so $Y(ix)\ne0$ for real $x$. Hence $p(y)>0$, and differentiating the phase of $g(y)$ gives $(\arg g)'=J/p$. Since $g(1/x)=e^{i/x}Y(ix)$, the chain rule gives

$$
\theta'(x)=\frac{1}{x^2}\left(1-\frac{J(1/x)}{p(1/x)}\right)<\frac{2}{x^2},
$$

where the strict inequality is (16). This proves (10).

**From the phase to simple real zeros.** Decompose

$$
Y(z)=E(z^2)+zO(z^2),\qquad
E(t)=\sum_{2k\leq n}c_{2k}t^k,\quad
O(t)=\sum_{2k+1\leq n}c_{2k+1}t^k.
$$

Let $m=\lfloor n/2\rfloor$ and let $r_1<\cdots<r_m<0$ be the simple zeros of $E$. Their existence and the strict interlacing with $tO(t)$ follow from the strict stability of $Y$ and Hermite--Biehler. If $n=2m$, $O$ has degree $m-1$ and a zero between each consecutive pair of $E$ zeros. If $n=2m+1$, $O$ has degree $m$ and one additional zero to the left of $r_1$, since the additional rightmost zero of $tO(t)$ is $0$. Consequently, in both cases,

$$
\operatorname{sign}O(r_i)=(-1)^{m-i}.
\tag{17}
$$

We want the zeros of

$$
Q(t)=\frac{\phi_n^{(1,B-1)}(t)}{P_n^{(1,B-1)}(1)}
=\sum_{k=0}^m \frac{c_{2k}}{1+2k}t^k.
\tag{18}
$$

The last expression follows from (1), since the parameter sums in the two Jacobi derivative polynomials are equal and the rising-factorial denominators have ratio $1/(1+2k)$. By (8) there is the exact identity

$$
O(t)+\frac B2 E(t)+tE'(t)=\frac{(n+1)(n+B)}2 Q(t).
\tag{19}
$$

In detail, the coefficient of $t^k$ on the left divided by $c_{2k}$ is the sum of $(n-2k)(n+B+1+2k)/(2(1+2k))$ and $(B+2k)/2$. Adding the two produces $(n+1)(n+B)/(2(1+2k))$, including the top even case where the coefficient from $O$ is zero.

At a zero $r_i=-x_i^2$ of $E$, $x_i>0$, write $Y(ix)=E(-x^2)+ixO(-x^2)$. Differentiating its argument at $x=x_i$ gives

$$
\theta'(x_i)=\frac{2E'(r_i)}{O(r_i)} .
$$

For example this follows from $\theta'=\operatorname{Im}((Y(ix))'/Y(ix))$ with the prime here denoting the derivative in real $x$. Equation (10) now implies

$$
-\frac{r_i E'(r_i)}{O(r_i)}
=\frac{x_i^2\theta'(x_i)}2<1 .
\tag{20}
$$

Thus $O(r_i)+r_i E'(r_i)$ has the same nonzero sign as $O(r_i)$, and the positive scalar in (19) shows that $Q(r_i)$ has sign $(-1)^{m-i}$. In particular $Q$ has a real zero in every interval $(r_i,r_{i+1})$. Since $Q$ has degree $m$ and positive leading coefficient by (18), its sign for sufficiently large negative argument is $(-1)^m$, opposite to its sign at $r_1$. There is one further real zero strictly to the left of $r_1$. This accounts for $m$ distinct negative zeros of the degree-$m$ polynomial $Q$, all simple. No assertion of full Hurwitz stability of $F_n^{(1,B-1)}$ is needed. By [3, Lemma 2], the second assertion of the theorem follows.

# 4. Scope and reproducibility

The two arguments cover the entire two edges stated in the theorem, not just rational parameter samples. In particular they solve the consecutive-interlacing question at the admissible endpoint $\alpha=1$ with $\beta\leq0$. For $\beta=0$, the stronger shifted full-polynomial stability statement holds. For $0<\alpha<1,\ -1<\beta<0$, we have no proof. We do not address the separate nonconsecutive interlacing conjecture or other stability ranges.

The supplementary verifier uses only Python 3 standard-library exact rational arithmetic. Run it as `python3 verify.py`; its expected stdout is recorded in `verification.txt`. For degrees $4$ through $20$ it checks samples on both parameter edges, including their common endpoint. It verifies (2) by derivative coefficients, (14)--(15) by direct complex-coefficient convolution, and (19) by the normalized Jacobi formula. It checks simple negative shifted roots by Sturm sequences, and also checks strict consecutive interlacing directly by signed Euclidean chains, in addition to the cited implication. These are illustrations and cross-checks, not a finite cutoff substituted for the all-degree proofs.

We credit the original stability argument, older positive-pair results, shifted-polynomial equivalence and classical Bessel-polynomial structure above. A limited search of more recent claims did not locate a proof of the two stated boundary sectors; this is not a guarantee of absolute priority. This note has undergone independent internal mathematical and computational checking, not external journal peer review.

# References

[1] G. Csordas, M. Charalambides and F. Waleffe, *A new property of a class of Jacobi polynomials*, Proceedings of the American Mathematical Society 133(12) (2005), 3551--3560. DOI [10.1090/S0002-9939-05-07898-6](https://doi.org/10.1090/S0002-9939-05-07898-6). [Author-revised manuscript](https://people.math.wisc.edu/~fwaleffe/submitted/Jacobi_CCW2.pdf), Theorems 1--2 and Conjecture 2, p. 8.

[2] M. Charalambides and F. Waleffe, *Spectrum of the Jacobi Tau approximation for the second derivative operator*, SIAM Journal on Numerical Analysis 46(1) (2008), 280--294. DOI [10.1137/060665907](https://doi.org/10.1137/060665907). [arXiv:math/0607640v1](https://arxiv.org/abs/math/0607640v1), Theorem 3.10.

[3] A. Dyachenko and G. van Bevern, *On conjectures by Csordas, Charalambides and Waleffe*, Proceedings of the American Mathematical Society 144(5) (2016), 2037--2052. DOI [10.1090/proc/12861](https://doi.org/10.1090/proc/12861). [arXiv:1501.03394v2](https://arxiv.org/abs/1501.03394v2), Theorem CW*, Lemma 2.

[4] H. L. Krall and O. Frink, *A new class of orthogonal polynomials: The Bessel polynomials*, Transactions of the American Mathematical Society 65(1) (1949), 100--115. DOI [10.1090/S0002-9947-1949-0028473-1](https://doi.org/10.1090/S0002-9947-1949-0028473-1).
