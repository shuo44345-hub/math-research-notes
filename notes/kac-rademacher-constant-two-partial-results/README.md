---
title: "A one-sided practical bound for the Rademacher Kac constant and finite-moment non-determination"
date: "1 January 2027"
---

# Abstract

For an i.i.d. real coefficient law \(\xi\) of mean zero, variance one and a finite \(2+\eta\) moment, let \(C_\xi\) be the constant in the expected number of real zeros of the degree-\(n\) Kac polynomial:
\[
\mathbb E N_{\mathbb R}\left(\sum_{j=0}^n \xi_j x^j\right)
=\frac{2}{\pi}\log n+C_\xi+o(1).
\]
The existence of this constant is known. We give two partial answers to Question 1.7 of Lam--Nguyen (2025). First, for the symmetric Rademacher law \(B\), we show the explicit one-sided bound \(C_B>-9.9\). Second, for every prescribed finite moment order, there exist two mean-zero, variance-one, symmetric, finitely supported laws with no atom at zero, agreeing in every moment up to that order, whose constants differ by more than \(1/32\). In fact, we compute a limiting difference for a pair of small-parameter families. The first result uses sign changes and explicit Berry--Esseen bounds; the second uses moment matching and the scales of zeros that converge to the origin. We do not obtain the other side \(C_B\leq 10\), distinguish \(C_B\) itself from the Gaussian constant, or settle determination by an entire infinite moment sequence.

# 1. Context and a known constant representation

All zeros in this note are counted with multiplicity. Define
\[
P_{n,\xi}(z)=\sum_{j=0}^n \xi_j z^j,\qquad
P_{\infty,\xi}(z)=\sum_{j\geq 0}\xi_j z^j,\quad |z|<1,
\]
where the coefficients are independent copies of \(\xi\). The expectation asymptotic for the uniform law on \(\{\pm1,\ldots,\pm N\}\), including \(B\), is Theorem 1.5 of Do--Nguyen--Vu [1]. They proposed the practical bound \(\lvert C_B\rvert\leq 10\). Lam--Nguyen [2, Theorem 1.2] proved existence under the general moment hypotheses above, and their Question 1.7 asks about calculation from moments and reiterates the practical Rademacher question. Their Lemma 1.6 already proves non-universality with atoms at zero; Theorem 1.5 proves continuity under distributional convergence together with convergence of the masses at zero and uniform moment bounds. These are not new results here.

For symmetric laws with no atom at zero we can use [2, Theorem 1.2 and Corollary 1.4] in the following convenient form:
\[
 C_\xi=C_G+4\lim_{R\uparrow 1}\left(\mathbb E N_{P_{\infty,\xi}}((0,R))-\frac{\operatorname{atanh}R}{\pi}\right), \tag{1}
\]
where \(G\) denotes the standard Gaussian. Indeed, the transformation \(z\mapsto-z\) and coefficient reversal show that the four open intervals cut out by \(-1,0,1\) contribute equal constants. The endpoints \(\pm1\) do not affect these constants by [2, Theorem 1.2], which permits open or closed endpoints in the corresponding asymptotic, and a zero at the origin is impossible for the laws considered in (1). Corollary 1.4 gives the positive-interior constant with a term
\[
-\frac{\log 2}{2\pi}+
\lim_{R\uparrow1}\left(\mathbb E N_{P_{\infty,\xi}}((0,R))-\frac{\log(1/(1-R))}{2\pi}\right).
\]
Use \(\operatorname{atanh}R=\tfrac12\log((1+R)/(1-R))\) to obtain (1). Importantly, the convergence in (1) is uniform over such laws with a common bound on a \(2+\eta\) moment, for a fixed positive \(\eta\), by the uniformity statement of [2, Corollary 1.4]. This known representation, not its proof, is used below.

Our first result is the following.

**Theorem 1.** For the symmetric Rademacher law, \(C_B>-9.9\).

# 2. An explicit lower estimate from sign changes

Let \(\epsilon_j\) be independent uniform signs. Write
\[
 F(t)=\operatorname{sech}t\, P_{\infty,B}(\tanh t)
     =\sum_{j\geq 0}\epsilon_j u_j(t),\qquad
 u_j(t)=\operatorname{sech}t\,(\tanh t)^j,\quad t>0.
\]
This is a real continuous function of \(t\) on compact intervals, with
\[
 \mathbb E F(t)^2=1,\qquad \mathbb E F(t)F(s)=\operatorname{sech}(t-s).
 \tag{2}
\]
Both follow by summing geometric series. The factor \(\operatorname{sech}t\) is positive and does not change any sign.

For every \(x\in(0,1)\), \(P_{\infty,B}(x)\) is non-atomic: choose an integer \(L\) with \(x^L<1/2\), condition on all coefficients except those at indices \(Lk\), and note that two different sign sequences at these remaining indices have distinct sums. At their first differing index, the magnitude of the difference exceeds the maximum possible cancellation by the tail. Thus the conditional measure gives each fixed value probability at most \(2^{-m}\) for every positive integer \(m\), hence zero. This observation handles all deterministic mesh endpoints below.

We use two explicit central limit bounds. Shevtsova [3] gives a univariate Berry--Esseen constant less than \(0.56\) for independent, not necessarily identically distributed, centered summands and the usual sum of third absolute moments divided by the total standard deviation cubed. The multivariate theorem of Raič [4, Theorem 1.1] bounds the error on any convex measurable set in dimension \(d\), for an independent centered sum with covariance \(I_d\), by
\[
 (42d^{1/4}+16)\sum_j\mathbb E\lVert X_j\rVert^3 .
 \tag{3}
\]
The latter theorem allows countable sums. The univariate bound also applies to an infinite square-summable sum with summable third absolute moments by taking limits of finite sums; the Gaussian distribution function is continuous. We will use (3) in dimension two with \(42\,2^{1/4}+16<66\).

## 2.1. Four intervals of length two

Fix \(t\geq2\), and put \(x=\tanh t\), \(y=\tanh(t+2)\), \(\delta_x=1-x\), \(\delta_y=1-y\), and \(m=\lceil 2/\delta_x\rceil\). Decompose the two series at the same index:
\[
 P_{\infty,B}(x)=A+C,\qquad P_{\infty,B}(y)=D+E,
\]
where \(A=\sum_{j<m}\epsilon_j x^j\), \(C=\sum_{j\geq m}\epsilon_j x^j\), \(D=\sum_{j\geq m}\epsilon_j y^j\), and \(E=\sum_{j<m}\epsilon_j y^j\). In particular \(A\) and \(D\) are independent and symmetric. For a real variable \(Z\), use its ordinary sign when nonzero and an independent fair sign when zero. For these independent \(A,D\), the signs differ with probability \(1/2\).

We record why the error caused by adding a centered independent noise is small. Suppose \(U\) is symmetric with positive variance \(\sigma_U^2\), and its standardized distribution function differs from the standard normal \(\Phi\) by at most \(e_U\). Conditional on adding a positive deterministic \(v\), the mismatch of signs occurs on the interval from \(-v\) to zero, with half weight at zero, and at most full weight at \(-v\). By symmetry this probability is at most \(\Phi(v/\sigma_U)-1/2+e_U\), provided ties at \(U+v=0\) are ignored or counted with the upper bound. More explicitly, when that endpoint has no mass in the joint experiment, the conditional probability for almost every such \(v\) is \(\mathbb P(-v<U<0)+\tfrac12\mathbb P(U=0)\), bounded by the stated expression. A negative noise value is treated by reflection, and zero noise produces no mismatch if the same tie sign is used. Consequently, for independent centered noise \(V\), when \(U+V=0\) has probability zero,
\[
 \mathbb P(\operatorname{sgn}(U+V)\ne\operatorname{sgn}U)
 \leq \frac{\mathbb E|V|}{\sqrt{2\pi}\,\sigma_U}+e_U
 \leq \frac{\sigma_V}{\sqrt{2\pi}\,\sigma_U}+e_U .
 \tag{4}
\]
Here the first displayed estimate uses the normal density bounded by \(1/\sqrt{2\pi}\). Both decompositions above satisfy the non-atomic sum condition.

For a sum of weighted independent signs the third-moment ratio is at most the largest absolute weight divided by its standard deviation. Thus, writing \(\sigma_Z^2=\operatorname{Var} Z\), the univariate errors for \(A,D\) satisfy
\[
 e_A\leq\frac{0.56\,\operatorname{sech}t}{\sqrt{1-x^{2m}}},
 \qquad e_D\leq0.56\,\operatorname{sech}(t+2).
\]
The noise variance ratios are
\[
 \frac{\sigma_C}{\sigma_A}=\frac{x^m}{\sqrt{1-x^{2m}}}<0.14,\qquad
 \frac{\sigma_E}{\sigma_D}=\sqrt{y^{-2m}-1}<0.286. \tag{5}
\]
For the first one, \(x^m\leq e^{-2}\). For the second, use
\[
 -2m\log y\leq \frac{2(2+\delta_x)\delta_y}{y\delta_x}
 <0.078 ,
\]
because \(\delta_x<0.036\), \(y>0.999\), and \(\delta_y/\delta_x\leq e^{-4}(1+e^{-4})<0.019\). The logarithmic inequality used here is \(-\log y\leq(1-y)/y\), obtained by integrating \(1/s\) from \(y\) to 1.

The sum of the two contributions from the noise ratios in (4) is less than \(0.171\). Also, since \(1-x^{2m}\geq1-e^{-4}\),
\[
 e_A+e_D\leq0.56\left(
 \frac{\operatorname{sech}t}{\sqrt{1-e^{-4}}}
 +\operatorname{sech}(t+2)\right)
 <\begin{cases}0.175,&t\geq2,\\0.025,&t\geq4.\end{cases} \tag{6}
\]
The decimal constants are rational numbers; their comparisons, along with all strict numerical bounds below, are verified by the exact interval-arithmetic certificate accompanying the note.

A union bound on the two sign mismatches in (4) implies that the probability that \(F(t)\) and \(F(t+2)\) differ in sign is at least \(1/2\) minus the right sides of those two estimates. Each such sign change guarantees at least one real zero in the intervening open interval. Summing for \(t=2,4,6,8\), the mean number of zeros in \((\tanh2,\tanh10)\) is greater than
\[
 (0.5-0.171-0.175)+3(0.5-0.171-0.025)=1.066. \tag{7}
\]

## 2.2. An adaptive mesh from \(t=10\)

For \(t\geq2\) and \(0<h\leq1\), consider the whitened pair
\[
 \left(F(t),\ \frac{F(t+h)-\operatorname{sech}h\, F(t)}{\tanh h}\right).
 \tag{8}
\]
It has covariance \(I_2\) by (2). Write \(v_j(t,h)\) for the deterministic two-dimensional coefficient of \(\epsilon_j\) in this pair.

We first bound the individual coefficients uniformly in \(j\). Let \(x=\tanh t\), \(a=j(1-x^2)/x\), and \(c=x/(1+x)\). Direct differentiation gives
\[
 u_j'(t)=\operatorname{sech}t\,x^j(a-x).
\]
Since \(x^j\leq e^{-a c}\), \(x\geq0.96\), and \(c\geq0.48\), the absolute factor \(x^j|a-x|\) is at most 1. For \(a\leq x\) this is immediate. For \(a>x\) the maximum of \((a-x)e^{-ca}\) is \(e^{-1-cx}/c\leq1/(ce)<1\). Therefore \(\lvert u_j'(t)\rvert\leq\operatorname{sech}t\). As \(\operatorname{sech} t\) decreases for positive \(t\), (8) yields
\[
 \max_j\|v_j(t,h)\|\leq\operatorname{sech}t
  \sqrt{1+\left(\frac{h}{\tanh h}+\tanh(h/2)\right)^2}
 <2.1\operatorname{sech}t\leq4.2e^{-t}. \tag{9}
\]
Here \(h/\tanh h\) increases on \((0,1]\) and is bounded above by \(1/\tanh1<1.32\); \(\tanh(h/2)\leq\tanh(1/2)<0.47\). The identity \((1-\operatorname{sech}h)/\tanh h=\tanh(h/2)\) was used.

By (8), \(\sum_j\|v_j(t,h)\|^2=2\). Hence the third-moment sum in (3) is at most \(2\max_j\|v_j(t,h)\|\). In the whitened coordinates, the event of opposite signs of \(F(t)\), \(F(t+h)\) is the union of two disjoint open convex wedges. A centered standard normal vector has uniformly distributed angle, with probability \(\arccos(\operatorname{sech}h)/\pi=\arctan(\sinh h)/\pi\) of lying in these wedges; this follows by measuring the angle between the two unit linear forms. Applying (3) to each wedge and using \(2\cdot66\cdot 2\cdot4.2<1110\), we conclude
\[
 \mathbb P\big(F(t)F(t+h)<0\big)
 \geq \frac{\arctan(\sinh h)}{\pi}-1110 e^{-t}
 \geq \frac h\pi-\frac{h^3}{6\pi}-1110e^{-t}. \tag{10}
\]
The second inequality follows because the derivative of \(\arctan(\sinh h)\) is \(\operatorname{sech} h\), and \(\operatorname{sech} h\geq1-h^2/2\) by \((\operatorname{sech}h)''\geq-1\) and its value and first derivative at zero.

Choose \(t_0=10\) and \(t_{i+1}=t_i+h_i\), where \(h_i=22e^{-t_i/3}\). Each \(h_i<1\), and \(t_i\to\infty\): otherwise the positive increments would be bounded away from zero. Use (10) and sum. The loss from its last two terms over the complete mesh is bounded by
\[
\begin{split}
 \sum_{i\geq0}\left(\frac{h_i^3}{6\pi}+1110e^{-t_i}\right)
 &=\left(\frac{484}{6\pi}+\frac{1110}{22}\right)
           \sum_{i\geq0} h_i e^{-2t_i/3}\\
 &<77 e^{2/3}\int_{10}^\infty e^{-2s/3}\,ds
 =77\cdot\frac32 e^{-6}<0.287 .
\end{split} \tag{11}
\]
For the integral comparison, on every interval \([t_i,t_i+h_i]\) one has \(e^{-2t_i/3}\leq e^{2/3}e^{-2s/3}\) because \(h_i<1\). In particular (7), (10), and (11) show
\[
 \lim_{T\to\infty}\left(\mathbb E N_{P_{\infty,B}}((0,\tanh T))-\frac{T}{\pi}\right)
 \geq 1.066-\frac{10}{\pi}-0.287. \tag{12}
\]
It suffices to take \(T=t_i\) in the limit known to exist by (1). Each mesh interval yields a separate lower bound on the number of zeros in its interior; neither independence of different sign events nor simplicity of the zeros is needed.

## 2.3. A convenient certified lower bound for the Gaussian constant

We can avoid reliance on the numerical value of \(C_G\). The classical Gaussian expectation formula follows from the Kac--Rice integral in [2, Section 3] for positive roots in (0,1), extended to the full real line by fourfold symmetry:
\[
 \mathbb E N_{\mathbb R}(P_{n,G})=\frac4\pi\int_0^1
 \sqrt{\frac{1}{(1-x^2)^2}-\frac{(n+1)^2x^{2n}}{(1-x^{2n+2})^2}}\,dx.
\]
Set \(N=n+1\) and \(x=e^{-s/N}\). The expression becomes
\[
 \frac2\pi\int_0^\infty\sqrt{A(s)^2-B(s)^2}\,ds,\qquad
 A(s)=\frac{1}{N\sinh(s/N)},\quad B(s)=\frac{1}{\sinh s}.
\]
The convexity of \(\sinh s\) for \(s\geq0\) gives \(A\geq B\geq0\), so the integrand is at least \(A-B\). Integrate only on \(s\geq1\) to obtain the lower bound
\[
 \frac2\pi\left(\log\coth\frac{1}{2N}-\log\coth\frac12\right).
\]
Subtract \(2\log n/\pi\) and take the limit; this shows
\[
 C_G\geq\frac2\pi\left(\log 2-\log\coth\frac12\right)>-0.27. \tag{13}
\]
Indeed \(\coth(1/2)=(e+1)/(e-1)<3\), and \(\log(3/2)<0.42\), \(\pi>3.14\). Combining (1), (12), and (13) gives
\[
 C_B>-0.27+4\left(1.066-\frac{10}{\pi}-0.287\right)>-9.9.
\]
This proves Theorem 1.

# 3. Non-determination by any prescribed finite list of moments

**Theorem 2.** For every nonnegative integer \(K\) there exist two symmetric real laws \(\mu,\nu\) of mean zero and variance one, each finitely supported and with no atom at zero, such that
\[
 \int x^j\,d\mu(x)=\int x^j\,d\nu(x)\qquad (1\leq j\leq K),
 \qquad C_\nu-C_\mu>\frac1{32}.
 \tag{14}
\]
All moments of both laws are finite. The result concerns any *fixed finite* number of moments, not equality of the whole infinite moment sequence.

## 3.1. Exact moment matching and coupling

Fix \(K\), put \(L=\max(1,\lfloor K/2\rfloor)\), and take distinct large magnitudes \(a_i=i+1\) for \(0\leq i\leq L\), with \(w_i=1/(2(L+1))\). Let \(M=2+\sqrt2\).

For \(0<\varepsilon<1\) define two magnitude laws as follows:
- \(A_\varepsilon\): probability \(1/2\) at \(\varepsilon\), probabilities \(w_i\) at \(a_i\).
- \(D_\varepsilon\): probabilities \(1/4\) at each of \(\varepsilon\), \(\varepsilon^M\), probabilities \(w_i+\Delta_i(\varepsilon)\) at \(a_i\).

The numbers \(\Delta_i(\varepsilon)\) are the unique solution of
\[
 \sum_{i=0}^L\Delta_i(\varepsilon)a_i^{2j}
   =\frac{\varepsilon^{2j}-\varepsilon^{2Mj}}4
   \quad (0\leq j\leq L). \tag{15}
\]
This is an invertible Vandermonde system, because the \(a_i^2\) are distinct. Its right-hand side tends to zero, so \(\Delta_i(\varepsilon)\to0\). The equation for \(j=0\) says exactly that the high-magnitude mass stays \(1/2\). Thus for all sufficiently small \(\varepsilon>0\), these are probability laws with positive weights at all the indicated magnitudes.

Independently attach a uniform random sign to each magnitude. Denote by \(\widetilde\mu_\varepsilon,\widetilde\nu_\varepsilon\) the resulting symmetric signed laws. Their moments of every odd order vanish; (15) gives equality at every even order through \(2L\), and in particular equality of the strictly positive variances \(V_\varepsilon\). Obtain \(\mu_\varepsilon,\nu_\varepsilon\) by dividing both signed laws by \(\sqrt{V_\varepsilon}\). They have variance one, preserve the desired matched moments, and are symmetric and zero-free (here this means no coefficient has value zero). All their \(2+\eta\) moments are uniformly bounded for any fixed \(\eta>0\), since the unscaled supports are bounded and \(V_\varepsilon\to\sum_i w_i a_i^2>0\).

The normalization does not affect zero counts, so for studying zeros we use the unscaled laws. Couple their coefficients with independent identically distributed uniforms \(U_j\) on \([0,1)\) and independent uniform signs \(\sigma_j\). In both laws \(U_j<1/2\) represents a low magnitude. In \(D_\varepsilon\), call the coefficient deep when \(U_j<1/4\) (magnitude \(\varepsilon^M\)), and medium when \(1/4\leq U_j<1/2\) (magnitude \(\varepsilon\)). In \(A_\varepsilon\) all these low magnitudes are \(\varepsilon\). On \(U_j\geq1/2\), use the consecutive intervals of lengths \(w_i\) or \(w_i+\Delta_i(\varepsilon)\) for the high magnitudes. Almost surely, for each fixed index its high label is eventually independent of \(\varepsilon\) and agrees between the two models, because it is not on a limiting threshold. Couple the signs using the same \(\sigma_j\).

Let \(m=\min\{j:U_j\geq1/2\}\), the first high index. This is finite almost surely, with \(\mathbb P(m=k)=2^{-k-1}\), and has finite expectation. The two unscaled infinite power series, denoted \(f_\varepsilon\) for the first law and \(g_\varepsilon\) for the second, converge locally uniformly in the open unit disk almost surely to the same base function \(H\), by boundedness of the coefficients and termwise convergence. The base function has zero of order \(m\) at the origin (if \(m=0\), it is nonzero there). Away from the origin we will use the old simplicity theorem of Michelen--Yakir [5, Theorem 1.3], also stated by Lam--Nguyen [2, Lemma 4.4]: almost surely an i.i.d. random Taylor series with \(\mathbb E\log(1+|\xi|)<\infty\) has no double zero in the open unit disk except possibly at the origin. Our base is i.i.d., has bounded coefficient magnitudes and has positive probability of a nonzero value, so the theorem applies. By [2, Lemma 4.5], for every fixed \(R\in(0,1)\), almost surely \(H(R)\ne0\); that lemma can be applied to the base after normalizing its positive variance. The same non-atomic endpoint statement applies to the two approximants. Simplicity and locally uniform convergence imply stability of the away-from-zero real counts as in [2, Lemma 4.3].

## 3.2. Which zeros approach the origin?

We analyze the zeros converging to zero for a fixed outcome with finite \(m\), eventually constant high label at \(m\), and the convergence properties just stated. If \(m=0\), there are no such zeros. Suppose \(m\geq1\).

Write \(e_i\) for the exponent of \(\varepsilon\) of the \(i\)-th coefficient, for \(0\leq i\leq m\). Thus \(e_m=0\), the high coefficient has absolute value \(a_{\ell}\) for some high label \(\ell\), and each earlier exponent is either 1 or \(M\). The first model has \(e_i=1\) for all \(i<m\). In discussing the second model, denote by \(l\) the first medium index, if there is one before \(m\).

Consider the lower convex hull of the points \((i,e_i)\), from the point at \(i=0\) to the point \((m,0)\). In the first model this is always just the edge joining those endpoints. In the second, if the initial point is medium, or there is no medium point before \(m\), there is again one edge. Otherwise the initial point is deep and \(0<l<m\). In that case \((l,1)\) is the only possible intermediate lower hull vertex: subsequent points at height 1 or \(M\) lie above the segment from the first medium point to \((m,0)\), and prior deep points lie above the initial descending segment. The middle point lies strictly below the chord from \((0,M)\) to \((m,0)\) exactly when
\[
 M>\frac{m}{m-l}. \tag{16}
\]
The irrationality of \(M\) prevents equality. Thus the lower hull consists of two descending edges exactly on the event \(\mathcal E\) that the initial point is deep, the earliest medium index satisfies \(0<l<m\), and (16) holds. On every other outcome with \(m\geq1\) it consists of one descending edge. There are no intermediate points on any of the actual lower hull edges: within either level the slopes of a descending edge are nonzero, and (16) excludes the remaining collinearity.

Here is a direct zero-count justification using each lower edge. Let its endpoints have indices \(i<j\), and put \(\tau=(e_i-e_j)/(j-i)>0\), \(b=e_i+i\tau\). For either series \(q_\varepsilon\), the scaled analytic function
\[
 \varepsilon^{-b}q_\varepsilon(\varepsilon^\tau w)
\]
converges uniformly on compact \(w\)-disks to \(c_i w^i+c_j w^j\), where \(c_i,c_j\) are the two nonzero signed limiting magnitudes after removing their powers of \(\varepsilon\). For the coefficients up to \(m\), this follows from the defining supporting-line property \(e_k+k\tau\geq b\), with equality precisely at \(i,j\). For the infinite tail after \(m\), \(b\leq m\tau\) and the coefficients of the original series are bounded in absolute value by \(a_L\); on \(|w|\leq T\), the absolute contribution of the scaled tail is bounded by
\[
 a_L\varepsilon^{m\tau-b}T^m
      \sum_{k\geq1}(\varepsilon^\tau T)^k,
\]
which tends to zero for each fixed finite \(T>0\).

The limiting binomial has exactly \(j-i\) simple nonzero complex roots, the solutions of \(w^{j-i}=-c_i/c_j\). It has one positive root if the two signs are opposite and none otherwise. By Rouché's theorem on sufficiently small disjoint disks around its nonzero roots, the scaled functions have exactly one zero near each such root for small \(\varepsilon\). Because coefficients are real, the zeros near real limiting roots must themselves be real (by complex conjugation and uniqueness); nonreal limiting roots have disks away from the real axis. Hence the scaled roots give \(j-i\) zeros tending to zero, with one positive precisely in the opposite-sign case. If there are two edges, their different slopes give distinct exponents \(\tau\), so the nonzero roots at the two scales have disjoint neighborhoods for small \(\varepsilon\).

The sum of \(j-i\) over the edges is \(m\). Choose a sufficiently small positive disk radius, less than a prescribed \(R\in(0,1)\), such that the base \(H\) has no other zeros in the closed disk. By locally uniform convergence and Rouché's theorem, both approximants have exactly \(m\) zeros counted with multiplicity in that disk for all sufficiently small \(\varepsilon\). None is zero itself. Thus the preceding scaled roots account for all origin-converging zeros, including all positive ones.

Conditional on the magnitude categories and their high label at \(m\), the signs at the endpoints of each edge are independent uniform signs. The expected positive root contribution of each lower edge is therefore \(1/2\). This reasoning applies to the asymptotic count just described; edge events need not be independent of one another. Conditional on the magnitude categories, the difference (second model minus first) in expected positive near-zero counts is \(1/2\) on \(\mathcal E\) and zero otherwise, including when \(m=0\). The event \(\mathcal E\) has probability at least \(1/32\), by considering the first three categories deep, medium, high. On this event \(m=2\), \(l=1\), and \(M>2\), and the probability is \((1/4)(1/4)(1/2)=1/32\).

## 3.3. A uniform integrable zero-count bound

We justify exchanging the above count limits and expectations, including possible changes near zero. Fix \(R\in(0,1)\) and let \(\rho=(1-R)/4\). For either unscaled approximant \(q_\varepsilon\), the \(m\)-th coefficient has absolute value at least one. Cauchy's coefficient estimate gives
\[
 \max_{|z|=\rho}|q_\varepsilon(z)|\geq \rho^m.
\]
Choose \(z_0\) on that circle attaining the maximum. The disk centered at \(z_0\) of radius \(R+\rho\) contains the closed disk \(|z|\leq R\). The larger radius \(1-2\rho\) exceeds \(R+\rho\) by precisely \(\rho>0\), and its closed disk centered at \(z_0\) lies in \(|z|\leq1-\rho<1\). On it, \(|q_\varepsilon(z)|\leq a_L/\rho\) by summing the geometric bound on its coefficients. Jensen's formula (or the elementary Jensen count bound, as recalled in [2, equation (12)]) then yields
\[
 N_{q_\varepsilon}(\{|z|\leq R\})\leq
 \frac{\log(a_L/\rho)+m\log(1/\rho)}
      {\log((1-2\rho)/(R+\rho))}. \tag{17}
\]
For fixed \(R,L\), the right-hand side is integrable since \(m\) is geometric and is common to both series. For Jensen's inequality one can use the stated larger radius or radii approaching it from below if a boundary contains zeros.

For each sample path as above, choose the small origin disk with no other base zeros and no zeros on its boundary. Outside this disk, the positive real root count up to \(R\) is eventually unchanged between the two approximants: all the base real roots there are simple, the endpoints are nonzeros, and locally uniform convergence preserves those roots and excludes extraneous ones on compact real intervals. The near-zero difference is exactly the difference of the separate edge sign counts in Section 3.2. Applying dominated convergence using (17) and taking conditional sign expectations, we obtain, for every fixed \(R\in(0,1)\),
\[
 \lim_{\varepsilon\downarrow0}\left[
 \mathbb E N_{g_\varepsilon}((0,R))-\mathbb E N_{f_\varepsilon}((0,R))\right]
 =\frac12\mathbb P(\mathcal E). \tag{18}
\]

## 3.4. Passing to the constants

Return to the variance-one laws \(\mu_\varepsilon,\nu_\varepsilon\). Their zero counts equal those of the unscaled models, and they have a common bound on a \(2+\eta\) moment. By the uniform convergence in the known formula (1), there is a function \(\omega(R)\to0\) as \(R\uparrow1\) (for this common bound) such that
\[
 \left|C_{\nu_\varepsilon}-C_{\mu_\varepsilon}
       -4\left(\mathbb E N_{g_\varepsilon}((0,R))-
                \mathbb E N_{f_\varepsilon}((0,R))\right)\right|
 \leq 8\omega(R) . \tag{19}
\]
This holds for all sufficiently small positive \(\varepsilon\). Given an arbitrarily small tolerance, first fix \(R\) close enough to 1 to make the error in (19) small, then take \(\varepsilon\downarrow0\) and use (18). It follows that
\[
 \lim_{\varepsilon\downarrow0}
       (C_{\nu_\varepsilon}-C_{\mu_\varepsilon})
   =2\mathbb P(\mathcal E)\geq\frac1{16}. \tag{20}
\]
In particular the difference is greater than \(1/32\) for all sufficiently small positive \(\varepsilon\); each such choice of the common parameter gives the required same-moment pair. This proves Theorem 2.

The comparison is between two laws neither of which has an atom at zero. Their common limiting base has an atom at zero, but its constant is not used: the limiting contribution comes from counted zeros which move toward the origin at different scales. In particular the discontinuity issue addressed in [2, Theorem 1.5] (convergence of zero masses) is not being bypassed. The uniform *near-one* comparison in the already established [2, Corollary 1.4] and the direct origin analysis are the separate needed steps.

# 4. Scope and computational checks

Theorem 1 is only a strict lower estimate on the constant of the Rademacher law. The complementary practical upper estimate and the separation of that particular constant from the Gaussian value remain open in this note. Theorem 2 proves non-determination by any finite initial segment of the moment sequence among zero-free coefficient laws. It does not address distributions agreeing in all infinitely many moments. We make no absolute priority claim.

The accompanying `verify.py` uses rational arithmetic to check the numerical inequalities in the proof of Theorem 1, using positive Taylor tails for exponentials and alternating arctangent bounds for \(\pi\). It additionally performs exact rational Vandermonde regressions on example pairs of small magnitudes, and exact quadratic-field sign comparisons for finite examples of the lower-hull classification. These checks support but do not replace the mathematical arguments above, particularly the analytic count and limit arguments for infinitely many indices. The file `verification.txt` records its output.

# References

[1] Y. Do, H. Nguyen, and V. Vu, *Real roots of random polynomials: expectation and repulsion*, Proceedings of the London Mathematical Society 111(6) (2015), 1231--1260. DOI: [10.1112/plms/pdv055](https://doi.org/10.1112/plms/pdv055); [arXiv:1409.4128](https://arxiv.org/abs/1409.4128). Theorem 1.5 and the following paragraph.

[2] P. Lam and O. Nguyen, *On the First Non-Universal Term in Random Polynomial Real Zeros*, [arXiv:2509.12170v1](https://arxiv.org/abs/2509.12170v1), 15 September 2025. Theorem 1.2, Corollary 1.4, Theorem 1.5, Lemma 1.6, Question 1.7, Section 3, Lemmas 4.3--4.5, and equation (12).

[3] I. G. Shevtsova, *On the absolute constants in the Berry--Esseen inequality and its structural and nonuniform improvements* (in Russian), Informatika i ee Primeneniya 7(1) (2013), 124--125. [MathNet record](https://www.mathnet.ru/eng/ia252). General-case constant at most \(0.5583\).

[4] M. Raič, *A multivariate Berry--Esseen theorem with explicit constants*, Bernoulli 25(4A) (2019), 2824--2853. DOI: [10.3150/18-BEJ1072](https://doi.org/10.3150/18-BEJ1072); [arXiv:1802.06475v4](https://arxiv.org/abs/1802.06475v4). Theorem 1.1.

[5] M. Michelen and O. Yakir, *Limit law for root separation in random polynomials*, [arXiv:2505.02723v1](https://arxiv.org/abs/2505.02723v1), 5 May 2025. Theorem 1.3.
