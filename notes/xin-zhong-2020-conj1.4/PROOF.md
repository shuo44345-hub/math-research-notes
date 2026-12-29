# Eventual unimodality of gcd-corrected rational q-Catalan polynomials, and the exact cases 6 and 8

## Abstract and scope

For positive integers \(m,n\), put \(g=\gcd(m,n)\) and
\[
 F_{m,n}(q)=\frac{[g]_q}{[m+n]_q}\begin{bmatrix}m+n\\m\end{bmatrix}_q,\qquad [j]_q=\frac{1-q^j}{1-q}.
\]
The polynomial is known to have nonnegative integer coefficients. Xin and Zhong's Conjecture 1.4 [XZ20] asserts parity-unimodality: the even- and odd-degree coefficient subsequences are each unimodal.

**Theorem 1.** For every fixed positive integer \(m\), there is an integer \(N_0(m)\) such that \(F_{m,n}\) is parity-unimodal for all \(n\ge N_0(m)\), without a coprimality assumption. Moreover, for fixed \(m\ge7\), ordinary unimodality holds for all sufficiently large \(n\) with \(g\ge2\). The ordinary assertion also holds for fixed \(m=6\) when \(g\) is even.

**Theorem 2 (computer-assisted).** Conjecture 1.4 holds for \(m=6\) and \(m=8\) for every positive integer \(n\).

Theorem 1 uses a mathematical asymptotic proof for each fixed \(m\ge6\); no numerical threshold or uniform result for both parameters growing is asserted. Theorem 2 uses finite Newton-basis positivity certificates covering unbounded residue/chamber regions, not a finite scan of \(n\). The coprime cases are old (Stucky), and [XZ20] proves \(m\le5\) and notes \(m\mid n\). The new exact cases are \(m=6,\ g=2,3\) and \(m=8,\ g=2,4\). The full conjecture remains unresolved here.

## 1. Coefficient reduction

By the Gaussian binomial identities,
\[
 F_{m,n}(q)=\frac{[g]_q}{[m]_q}\begin{bmatrix}m+n-1\\n\end{bmatrix}_q
 =\frac{(1-q^g)\prod_{i=1}^{m-1}(1-q^{n+i})}{\prod_{i=1}^{m}(1-q^i)}. \tag{1}
\]
The polynomial property and nonnegative integer coefficients are recorded in [XZ20, p. 2]. Reciprocity follows from (1), and the degree is
\[
 D=(m-1)n-m+g=(m-1)(n-1)+g-1.
\]
The degree is even: if both \(m,n\) are even, both terms on the right are odd; otherwise they are both even. Reciprocity therefore preserves parity, so for parity-unimodality it suffices that
\[
 b_k=[q^k](1-q^e)F_{m,n}(q)\ge0\qquad(0\le k\le D/2),\quad e=2. \tag{2}
\]
The two parity subsequences then increase toward their centers and decrease thereafter; for a parity not containing \(D/2\), the two central entries agree. The same criterion with \(e=1\) yields ordinary unimodality. Define
\[
 A(q)=\frac{(1-q^e)(1-q^g)}{\prod_{i=1}^m(1-q^i)},\quad
 a_t=[q^t]A(q)\ (t\ge0),\qquad a_t=0\ (t<0).
\]
Then exactly
\[
 b_k=\sum_{S\subseteq\{1,\ldots,m-1\}}(-1)^{|S|}
 a_{k-|S|n-\sum_{i\in S}i}. \tag{3}
\]

## 2. Fixed-parameter pole expansion

Fix \(m\ge6\) and a divisor \(g\) of \(m\). Take \(e=2\), or \(e=1\) if \(g\ge2\) and either \(m\ge7\) or \(m=6\) with \(g\) even. Set
\[
 C_0=\frac{eg}{m!},\quad C=\frac{C_0}{(m-3)!},\quad
 \beta=\frac{\sum_{i=1}^m i-e-g}{2}.
\]
Expansion at \(q=1\), using \(1-q^i=i(1-q)(1-(i-1)(1-q)/2+O((1-q)^2))\), gives
\[
 A(q)=C_0(1-q)^{-(m-2)}(1+c(1-q)+O((1-q)^2)),\quad
 c=\frac{\sum_{i=1}^m i-m-e-g+2}{2}. \tag{4}
\]
The two highest pole terms contribute
\[
 C_0\binom{t+m-3}{m-3}+C_0c\binom{t+m-4}{m-4}.
\]
Their two highest powers in \(t\) equal those of \(C(t+\beta)^{m-3}\), since \((m-2)/2+c=\beta\). Remaining terms from the pole at 1 are \(O((t+1)^{m-5})\).

At a primitive root of unity of order \(h\ge2\), the pole order is at most
\(\lfloor m/h\rfloor-\mathbf1_{h\mid e}-\mathbf1_{h\mid g}\) (a nonpositive order means no pole). For \(e=2\), this is at most \(\lfloor m/2\rfloor-1\): the \(h=2\) case loses one order, and \(\lfloor m/3\rfloor\le\lfloor m/2\rfloor-1\) for \(m\ge6\). The coefficient exponent is thus at most \(\lfloor m/2\rfloor-2\le m-5\). For \(e=1,m\ge7\) the crude pole order \(\lfloor m/2\rfloor\) suffices since \(\lfloor m/2\rfloor-1\le m-5\). For \(e=1,m=6,g\) even, the pole at \(-1\) loses one order from \(1-q^g\); the orders at all other nontrivial roots are at most two, giving coefficient exponent at most \(1=m-5\). Partial fractions justify these coefficient bounds: a pole of order \(j\) contributes a root-of-unity phase times a polynomial in \(t\) of degree \(j-1\). Hence
\[
 a_t=C(t+\beta)^{m-3}+O((t+1)^{m-5})\qquad(t\ge0). \tag{5}
\]
All constants here depend only on \(m,g,e\). For negative \(t\), the positive-part power \((t+\beta)_+^{m-3}\) is bounded by a fixed constant, where \(u_+=\max(u,0)\). Thus we can use positive-part powers in (3) with uniform error \(O((n+1)^{m-5})\) when \(k\le D/2=O(n)\). These parameters have \(\beta>0\).

## 3. Uniform convolution derivative and exact center

Put \(r=m-1,\ p=m-3,\ N=n+m/2,\ x=k+\beta\). For each size \(j\), the subset offsets \(\sum_{i\in S}i-jm/2\) sum to zero over \(|S|=j\). Taylor expansion of \(u_+^p\), twice continuously differentiable for \(p\ge3\), gives a remainder \(O((n+1)^{p-2})\) for bounded offsets at arguments of size \(O(n)\); the linear terms cancel by the zero mean. Therefore (3) and (5) imply uniformly for \(0\le k\le D/2\),
\[
 b_k=C N^{m-3}\Phi(x/N)+O((n+1)^{m-5}),\quad
 \Phi(y)=\sum_{j=0}^{r}(-1)^j\binom rj(y-j)_+^{r-2}. \tag{6}
\]
This is \((r-2)!\) times the derivative of the density of a sum of \(r\) independent \(U[0,1]\) variables: inclusion-exclusion on the upper-coordinate constraints of the simplex gives its cumulative distribution as \(r!^{-1}\sum_j(-1)^j\binom rj(y-j)_+^r\), and differentiating twice gives the identity.

For strict positivity, let \(f_j\) denote the centered density for a sum of \(j\) independent \(U[-1/2,1/2]\) variables. The triangular density \(f_2\) is even and strictly decreasing on \((0,1)\). For \(j\ge3\), convolution gives
\[
 f_j'(u)=f_{j-1}(u+1/2)-f_{j-1}(u-1/2).
\]
For \(0<u<j/2\), \(|u-1/2|<(j-1)/2\) and \(|u-1/2|<u+1/2\). By induction the previous density is even, positive inside its support, strictly decreasing for positive interior arguments and zero outside. Hence this derivative is strictly negative. Since \(r\ge5\), also \(f_r''(0)=2f_{r-1}'(1/2)<0\). It follows that \(\Phi\) is strictly positive on \((0,r/2)\) and has strictly negative derivative at \(r/2\). By compactness and the positive limit of the quotient at the center,
\[
 \Phi(y)\ge c_m(r/2-y)\quad (1/2\le y\le r/2)
\]
for some \(c_m>0\).

The exact central shift is
\[
 D/2+\beta=\frac{(m-1)(n+m/2)}2-\frac e2=\frac{rN}2-\frac e2. \tag{7}
\]
For \(n+1\le k\le D/2\), this gives \(1/2\le x/N\le r/2-e/(2N)\) for sufficiently large \(n\). The main term in (6) is at least \(Cc_meN^{m-4}/2\), dominating the error \(O((n+1)^{m-5})\). This proves positivity on that whole interval.

For \(k\le n\) equation (3) gives \(b_k=a_k\). If \(e=2,g\ne2\), the two numerator factors of \(A\) cancel distinct denominator factors, so its coefficients are nonnegative. If \(e=g=2\), \(A=(1+q)/\prod_{i=3}^m(1-q^i)\) is again nonnegative. When \(e=1,g\ge2\), the cancellations are distinct and give nonnegativity. There are finitely many gcd divisors of fixed \(m\), so take the maximum of their eventual thresholds. This proves Theorem 1 for \(m\ge6\); parity for smaller \(m\) is the old result of [XZ20]. It supplies existence of the threshold, not a calculated numerical value, and uses no computational certificate.

## 4. Exact infinite fixed-parameter certificates

Use \(e=2\). In each of the new cases,
\[
 A(q)=\frac{B(q)}{\prod_{w\in\mathcal W}(1-q^w)},\quad
 |\mathcal W|=m-2,\quad B(q)=1\text{ or }1+q.
\]
For a common multiple \(L\) of the weights let
\[
 H(q)=B(q)\prod_{w\in\mathcal W}(1+q^w+\cdots+q^{L-w}),\qquad
 A(q)=\frac{H(q)}{(1-q^L)^{m-2}}.
\]
In both cases \(\deg H<(m-2)L\). For \(t=Lz+s\ge0\), \(0\le s<L\), this gives
\[
 a_t=\sum_{j=0}^{m-3}H_{s+jL}\binom{z-j+m-3}{m-3}. \tag{8}
\]
If \(0\le z<j\le m-3\), the top argument is a nonnegative integer less than \(m-3\), so the binomial polynomial gives zero. Thus (8) agrees with a degree-at-most-\((m-3)\) polynomial in \(z\) from the very first residue value \(z=0\), not merely eventually. At \(t<0\) set the coefficient to zero. Once residues and active summands in (3) are fixed, its coefficient is therefore polynomial of total degree at most \(m-3\) in the two coordinates.

A polynomial \(P\) of total degree at most \(d\) has the Newton expression
\[
 P(x,y)=\sum_{i+j\le d}(\Delta_x^i\Delta_y^jP)(0,0)\binom xi\binom yj.
\]
This follows from the one-variable finite-difference identity successively in each variable. Nonnegative Newton coefficients prove \(P(x,y)\ge0\) at every nonnegative integer pair. The one-variable identity likewise proves positivity on a ray. The certificates check precisely such finite coefficients on a cover of the entire admissible integer domain.

### 4.1 m=6

Only \(g=2,3\) require proof. Use \(L=60\), weights \((3,4,5,6)\) and \(B=1+q\) for \(g=2\); weights \((1,4,5,6)\) and \(B=1\) for \(g=3\). The respective numerator degrees are 223 and 224 (less than 240). Polynomial degree is at most three.

The included pure-Python checker verify/m6_check.py directly checks \(6\le n<30\) through \(K=(5n-6+g)/2\). For \(n<6\) use symmetry and the old \(m\le5\) cases. For all \(n\ge30\), write uniquely \(n=n_0+120a,\ 30\le n_0<150,\ a\ge0\); \(g=\gcd(6,n_0)\). The head \(k\le n\) is nonnegative. The remaining \(n<k\le K\) is covered by the successive integer chambers
\[
 \{n+j\}\ (j=1,2,3,4),\quad [n+5,2n+2],\quad
 \{2n+j\}\ (j=3,\ldots,8),\quad [2n+9,K]. \tag{9}
\]
Single-element subsets in (3) activate at \(n+i\); pairs at \(2n+i+j\) with inner offsets 3 through 9. Subsets of size at least three never activate up through the center. The choice \(n\ge30\) ensures these chambers are ordered.

Fix \(k=s+60b,\ 0\le s<60\). Each chamber from (9) is \(\lambda a+l\le b\le\mu a+u\) for integer slopes and intercepts obtained by ceiling/floor on \(s\). If \(\mu=\lambda\), the offsets \(b-\lambda a=l,\ldots,u\) are rays with \(a\ge0\). If \(P=\mu-\lambda>0\), write uniquely \(b=\lambda a+l+Pz+\rho,\ z\ge0,\ 0\le\rho<P\). The upper condition is \(z\le a+c,\ c=\lfloor(u-l-\rho)/P\rfloor\). For \(0\le z<\max(c,0)\) take one ray in \(a\ge0\) for each \(z\). Otherwise
\[
 z=\max(c,0)+x,\qquad a=z-c+y,\qquad x,y\ge0
\]
is a quadrant. These parametrizations exhaust the integer domain and stay in the same chamber so (8) and (3) are polynomials of total degree at most three.

The checker calculates (8), tests it against an independent coefficient recurrence for 2,002 small coefficients, evaluates (3) exactly and verifies each Newton coefficient. Actual logged counts: 43,200 chamber-residue instances, 808 rays, 10,800 quadrants, 111,232 Newton coefficients with minimum zero, 530 finite center coefficients. The exhaustive region proof extends these finite checks to all \(n\).

### 4.2 m=8

Only \(g=2,4\) require proof. Use \(L=840\); weights \((3,4,5,6,7,8)\) with \(B=1+q\) for \(g=2\), \((1,3,5,6,7,8)\) with \(B=1\) for \(g=4\). The numerator has degree less than \(6L\), and the polynomial degree bound is five.

The native checker verify/m8_check.cpp uses \(n=2LN+r,\ 0\le r<2L\), \(k=LT+s,\ 0\le s<L\). The finite part is \(1\le n<3360=2L\cdot2\). For \(N\ge N_*=2\), the residues fix \(g=\gcd(8,r)\). Sets of size \(j\ge4\) do not activate in (3) before \(K=(7n-8+g)/2\). In the \(g=2\) case distribute \(1+q\) into the numerator terms, with shift \(jn+c,\ c=\sum_{i\in S}i+\eta,\ \eta=0,1\); for \(g=4\), \(\eta=0\). The partition coefficient now uses \(B=1\), and terms with the same \(j,c\) are combined by adding signed multiplicities. Each activation threshold is
\[
 T\ge2jN+\left\lceil(jr+c-s)/L\right\rceil.
\]
Include the lower boundary \(T=0\) and the first excluded upper boundary
\[
 T=7N+\left\lfloor(7r+g-8-2s)/(2L)\right\rfloor+1.
\]
Distinct lines are sorted lexicographically by slope and intercept; the checker verifies that first and last are the two domain boundaries and that every adjacent pair \(aN+b,\ cN+d\) has \(\ell=(c-a)N_*+d-b-1\ge-1\). With slopes sorted this proves weak order for every \(N\ge N_*\). The resulting chamber is \(aN+b\le T\le cN+d-1\), possibly empty at \(N=N_*\).

Its admissible offset is between zero and \(\ell+(c-a)(N-N_*)\). For \(0\le u\le\ell\), take the ray \(N=N_*+x,\ T=aN+b+u\) for \(x\ge0\). If \(P=c-a>0\), cover the remaining offsets by
\[
 N=N_*+1+x+y,\quad T=aN+b+\ell+Px+u,\quad 1\le u\le P,\quad x,y\ge0.
\]
Every such pair lies in the chamber, and dividing each extra offset above \(\ell\) by \(P\) with remainder in \(\{1,\ldots,P\}\) proves coverage, even when \(\ell=-1\). Activation patterns are constant on each region, so (8) and (3) prove the degree-at-most-five property.

The checker evaluates exact partition coefficients by the knapsack recurrence and uses (3) for its finite Newton samples. Signed 128-bit arithmetic suffices: the partition-table limit is 100,000, and each partition coefficient is bounded by \(\binom{100006}{6}\) (nonnegative six-tuples with sum at most 100,000). Absolute multiplicities sum to at most 256 in (3), and the sum of absolute multipliers of a Newton difference is at most \(2^5\). The resulting bound is less than \(2^{127}\); the checker also checks queried partition indices. Actual logs: 7,406,700 finite coefficients, 2,136,120 chambers, 9,259,950 rays, 3,704,400 quadrants, and 133,352,100 Newton coefficients, all nonnegative. By the domain and degree proofs, this verifies the two infinite gcd ranges. With Stucky and the old Gaussian cases this finishes Theorem 2.

## References and prior-work boundaries

* [XZ20] G. Xin and Y. Zhong, *On Parity Unimodality of q-Catalan Polynomials*, Electronic Journal of Combinatorics 27(1) (2020), P1.3, DOI [10.37236/8870](https://doi.org/10.37236/8870), [actual journal PDF](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v27i1p3/pdf/). Conjecture 1.4 (p. 2) is the general gcd-corrected polynomial assertion. The finite Maple checks through \(m,n\le180\) are numerical evidence, not a proof of infinite ranges. The old \(m\le5\) and divisible cases are not credited as new.
* [St21] E. N. Stucky, *Parity-unimodality and a cyclic sieving phenomenon for necklaces*, SIAM Journal on Discrete Mathematics 35 (2021), 2049--2069, DOI [10.1137/20M1370112](https://doi.org/10.1137/20M1370112), [arXiv:1812.04578v3](https://arxiv.org/pdf/1812.04578v3). Theorem 1.2 at \(k=0\) establishes coprime rational q-Catalan parity-unimodality. The public [Lean formalization](https://github.com/lefttosolve2/open-math-agents/blob/1613f1f8e84ccdb9f711de4c83c69d045eadaf17/proofs/arxiv-1912.01829.lean) (blob 5600193fb8f159f21fee4b3940177b227a39f8af) explicitly assumes coprimality in its concluding theorem. It is a formalization of the known result.
* M. Gatzweiler and C. Krattenthaler, *A positivity conjecture for a quotient of q-binomial coefficients*, Ramanujan Journal 69 (2026), 13, DOI [10.1007/s11139-025-01285-2](https://doi.org/10.1007/s11139-025-01285-2), [arXiv:2502.06032](https://arxiv.org/pdf/2502.06032). Their Theorem 9 concerns polynomiality and positivity of a distinct quotient with two denominator factors, using Stucky's coprime theorem. It is not this gcd-corrected parity/ordinary-unimodality assertion.

* V. Phan, *Analytic q-inequalities and a proof of Bergeron's conjecture*, [Hexagon 2610.00579v1](https://hexagonmath.org/pdf/2610.00579v1), Oct. 27, 2026, preprint. This prior uses Irwin--Hall densities in its Gaussian coefficient estimates (Section 5) and proves unimodality results for MacMahon and rational q-Catalan numbers with bounded aspect ratios (Section 9, especially Theorem 9.16). Those analytic tools and those bounded-aspect results are not claimed here as new; they do not state the fixed-width unbounded-n gcd-corrected theorem proved here.

Targeted public literature and GitHub searches found no proof of these specific remaining fixed-parameter infinite ranges or the fixed-parameter eventual results. This is a scoped prior-art observation, not an absolute novelty certification. Partial fractions, the uniform-convolution density, and Newton expansion are standard; their use with exact center alignment and complete residue/chamber positivity is the contribution here. The general noncoprime conjecture remains open here.
