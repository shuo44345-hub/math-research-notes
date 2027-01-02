---
title: "Reentrant real-rootedness in partial sums of orthogonal polynomials, and the Hermite threshold"
date: "2 January 2027"
---

# Abstract

Conjecture 3.4 of Koelink, Román and Zudilin [1] proposes a single positive real-rootedness threshold for partial sums of generating functions of orthogonal polynomials. We disprove the unrestricted statement in degree three, even using monic Chebyshev polynomials with positive normalization coefficients, and also give a different monic orthogonal polynomial sequence for which all normalization coefficients are one. In both cases the partial sum has three simple real roots, loses two of them as the positive parameter increases, and subsequently has three simple real roots again; the certificates are rational discriminant evaluations. By contrast, for the canonical Hermite normalization investigated numerically in [1, Section 4.1], the proposed threshold exists in every degree at least two. We characterize all multiple-root events by a scalar integral equation at each alternating zero of the corresponding Hermite polynomial, prove that every event is an exactly double collision with two real roots on its large-parameter side, and determine the asymptotic threshold \(t_{\mathrm{crit}}(N)/\sqrt{N}\to1/\sqrt{2}\). The last limit answers the asymptotic question in [1] for its principal example. The analysis credits the derivative identities and collision-location restriction of [1] and the classical backward heat real-root preservation theorem.

# 1. Statement and scope

Let \(p_n\) be real orthogonal polynomials of degree \(n\) for a positive measure on the real line with infinite support and all moments finite; \(p_0=1\). The recurrence and partial sums in [1, equations (2.1)--(2.2)] are

\[
 \begin{aligned}
 xp_n(x)&=a_np_{n+1}(x)+b_np_n(x)+c_np_{n-1}(x),\\
 q_N(x;t)&=\sum_{n=0}^N\alpha_nt^np_n(x),
 \qquad t>0,\qquad \alpha_0=1,\quad \alpha_n\in\mathbb R\setminus\{0\}.
 \end{aligned} \tag{1}
\]

The positive-orthogonality condition on the recurrence is \(a_{n-1}c_n>0\) for \(n\ge1\), with \(p_{-1}=0\). In the monic case we take \(a_n=1\) and rewrite the recurrence as

\[
 p_{n+1}(x)=(x-b_n)p_n(x)-c_np_{n-1}(x),\qquad c_n>0\ (n\ge1). \tag{2}
\]

Koelink, Román and Zudilin [1, Conjecture 3.4] propose that for each \(N>0\) there is \(t_{\mathrm{crit}}(N)>0\) such that \(q_N(\,\cdot\,;t)\) has \(N\) simple real roots for \(t>t_{\mathrm{crit}}(N)\), and has a nonreal conjugate pair for \(0<t<t_{\mathrm{crit}}(N)\). For \(N=1\) the preceding discussion in [1] already notes the single real root for every positive \(t\). We do not use this degenerate case as a counterexample. Our counterexamples are in degree three and have genuinely disconnected simple-real-rootedness regions in the positive parameter.

The old large-parameter result [1, Proposition 3.1 and Corollaries 3.2--3.3] proves simple real roots, with interlacing of successive degrees, for all sufficiently large \(t\). This is also a direct consequence, for a single fixed degree, of the convergence of \(q_N/(\alpha_Nt^N)\) to \(p_N\). It is not a new part of our result. The issue is whether real-rootedness can be lost as \(t\) increases.

**Theorem 1 (counterexamples in degree three).** The proposed threshold does not exist in general, even under either of the following restrictions separately:

- the \(p_n\) are the monic Chebyshev polynomials of the first kind and every \(\alpha_n\) is positive;
- the \(p_n\) are monic for a probability measure of bounded infinite support and \(\alpha_n=1\) for every \(n\).

Both assertions are established by four ordered, positive rational samples at which the discriminant signs are negative, positive, negative, positive, respectively. Consequently the counterexamples persist under small changes of the relevant positive coefficients and recurrence parameters. No assertion about arbitrary normalizations of other classical families is necessary.

For the Hermite result let \(H_n\) be the physicists' Hermite polynomials, with generating function

\[
 \sum_{n\ge0}H_n(x)\frac{t^n}{n!}=\exp(2xt-t^2).
\]

As in [1, equation (4.2)] write

\[
 Q_N(x,t)=\sum_{n=0}^N H_n(x)\frac{t^n}{n!}. \tag{3}
\]

Let the roots of \(H_N\) be ordered

\[
 r_{N,1}<\cdots<r_{N,N},
\]

and denote by \(R_N\) the subset on which \(H_{N-1}\) is negative. The Hermite interlacing and the derivative \(H'_N=2NH_{N-1}\) give \(R_N=\{r_{N,j}:N-j\text{ is odd}\}\). Thus \(R_N\) consists of every other root, starting with the second largest, and has \(\lfloor N/2\rfloor\) elements.

**Theorem 2 (canonical Hermite threshold and all collisions).** For \(N\ge2\) and each \(r\in R_N\), let \(T_N(r)\) be the unique positive solution of

\[
 \frac{2|H_{N-1}(r)|}{(N-1)!}
 \int_0^{T_N(r)}s^N\exp(s^2-2rs)\,ds=1. \tag{4}
\]

The set of all multiple-root events of \(Q_N(\,\cdot\,,t)\) for \(t>0\) consists exactly of \((r,T_N(r))\) with \(r\in R_N\), and every one is exactly double. Different locations are allowed to have the same collision time. As \(t\) increases through such a time, the local pair of roots changes from nonreal conjugates to simple real roots. At a time that is not a collision, the number of real roots is

\[
 N-2|\{r\in R_N:T_N(r)>t\}|. \tag{5}
\]

In particular the threshold is

\[
 t_{\mathrm{crit}}(N)=\max_{r\in R_N}T_N(r)>0, \tag{6}
\]

and satisfies the two strict-regime conclusions of Conjecture 3.4. Finally,

\[
 \boxed{\displaystyle\lim_{N\to\infty}
 \frac{t_{\mathrm{crit}}(N)}{\sqrt N}=\frac{1}{\sqrt2}.} \tag{7}
\]

The asymptotic in (7) refers to the unscaled parameter in (3), or equivalently the limit of the critical parameter for \(Q_N(\sqrt N x,\sqrt N t)\) as in [1, equation (4.3)]. It does not presume that the largest collision time is always at the second-largest root of \(H_N\) in every finite degree.

# 2. Exact counterexamples

Recall that the discriminant of a monic real cubic \(y^3+ay^2+by+c\) is

\[
 \mathcal D=a^2b^2-4b^3-4a^3c-27c^2+18abc. \tag{8}
\]

It is positive exactly when the cubic has three distinct real roots, and negative exactly when one root is real and the others form a nonreal conjugate pair. A positive scaling of the variable preserves the real and simple root counts. We use \(y=tx\).

## 2.1. Monic Chebyshev polynomials with positive normalization

Take \(p_0=1\), and \(p_n=2^{1-n}T_n\) for \(n\ge1\), where \(T_n\) are the Chebyshev polynomials of the first kind. These are monic, orthogonal for the arcsine probability measure on \([-1,1]\). In particular

\[
 p_1=x,\qquad p_2=x^2-\tfrac12,\qquad
 p_3=x^3-\tfrac34x.
\]

Choose

\[
 \alpha_0=1,\quad \alpha_1=\tfrac{297}{100},\quad
 \alpha_2=3,\quad \alpha_n=1\ (n\ge3).
\]

All normalization factors are positive, as required for this stronger restriction. The polynomial in the rescaled variable is

\[
 q_3(y/t;t)=y^3+3y^2+(\tfrac{297}{100}-\tfrac34t^2)y
                 +1-\tfrac32t^2. \tag{9}
\]

The translation \(y=z-1\) makes this a depressed cubic \(z^3+Pz+Q\) with

\[
 P=-\tfrac{3}{100}-\tfrac34t^2,\qquad
 Q=\tfrac{3}{100}-\tfrac34t^2.
\]

Hence the discriminant is

\[
 \mathcal D(t)=4(\tfrac{3}{100}+\tfrac34t^2)^3
                 -27(\tfrac{3}{100}-\tfrac34t^2)^2. \tag{10}
\]

The following are exact evaluations, presented in increasing order of \(t\):

\[
 \begin{array}{c|r}
 t&\mathcal D(t)\\ \hline
 1/10&-8613/640000\\
 1/5&27/31250\\
 2/5&-513/2500\\
 4&48365397/15625
 \end{array} \tag{11}
\]

The first positive value and later negative value are already incompatible with any single proposed threshold. Indeed the earlier all-simple-real-root time cannot be strictly below a threshold, and every strictly later time would then have to give all simple real roots. No issue about the unspecified polynomial behavior *at* the threshold affects this contradiction.

In this example (10) is a cubic polynomial in the variable \(t^2\). The four strict alternating signs show that it has a root in each of the three disjoint intervening positive intervals in that variable. Its degree is three, so these are all its roots and are simple. Consequently the all-real-rooted parameter set is the union of a bounded closed interval and an unbounded closed interval in \((0,\infty)\); their interiors are simple-real-rooted.

## 2.2. Monic recurrence with all normalization factors one

For a second example put

\[
 b_0=0,\quad b_n=-2\ (n\ge1),\qquad
 c_1=2,\quad c_n=1\ (n\ge2),\qquad \alpha_n=1\ (n\ge0)
\]

in (2). These data specify an infinite monic orthogonal polynomial sequence. By Favard's theorem, positivity of all the \(c_n\) guarantees orthogonality for a positive measure [2]. Here one can see bounded infinite support directly: the real symmetric Jacobi matrix has diagonal entries \(b_n\) and off-diagonal entries \(\sqrt{c_n}\). It is a bounded self-adjoint operator on the square-summable sequences, with norm at most \(2+2\sqrt2\) by the row-sum bound. Its spectral measure at the first basis vector is a probability measure supported on a bounded real interval, and the first vector is cyclic because every off-diagonal entry is positive. It has infinite support: otherwise the cyclic subspace would be finite dimensional. The standard monic polynomials defined by its principal recurrence satisfy (2).

The first three polynomials are

\[
 p_1=x,\quad p_2=x^2+2x-2,\quad
 p_3=x^3+4x^2+x-4.
\]

The scaled partial sum is therefore

\[
 q_3(y/t;t)=y^3+(1+4t)y^2+(1+2t+t^2)y+1-2t^2-4t^3. \tag{12}
\]

Applying (8) gives

\[
 \begin{array}{c|r}
 t&\mathcal D(t)\\ \hline
 1/4&-3701/1024\\
 2/5&1264/15625\\
 3/5&-3751/15625\\
 2/3&1264/729
 \end{array} \tag{13}
\]

Again the intermediate loss of real roots precludes the proposed threshold. These computations complete the two examples in Theorem 1. The discriminant samples are strict, and the coefficients of (9) and (12) are continuous functions of the initial monic recurrence data and normalization factors at each fixed positive sample time. Thus the exhibited sign alternation is an open condition in the finite-dimensional space of those data. Small perturbations keeping all \(c_n>0\) and normalization factors positive extend to genuine orthogonal polynomial sequences, for example by retaining the bounded tails of the original recurrence. In the first example the Chebyshev recurrence can be held fixed while varying the positive normalization factors. In the second the normalization can be held at one while perturbing the recurrence. The failures are not artifacts of singular or zero coefficients.

# 3. Exact collisions for the Hermite family

The following derivative identities are in [1, Proposition 4.1]:

\[
 \begin{aligned}
 Q_{N,x}(x,t)&=2tQ_{N-1}(x,t),\\
 Q_{N,t}(x,t)&=2xQ_{N-1}(x,t)-2tQ_{N-2}(x,t),\\
 tQ_{N,t}(x,t)&=xQ_{N,x}(x,t)-\tfrac12Q_{N,xx}(x,t).
 \end{aligned} \tag{14}
\]

Here the last two identities are used for \(N\ge2\). We also use \(Q_N(x,0)=1\), with \(Q_0=1\). These identities follow from the stated Hermite generating function, or its familiar recurrence and derivative

\[
 H_{n+1}=2xH_n-2nH_{n-1},\qquad H'_n=2nH_{n-1}.
\]

The restriction of multiple roots to zeros of \(H_N\) is [1, Proposition 4.2]. In the form needed here it holds even if one initially allows a complex multiple root: \(Q_N(x,t)=Q_{N,x}(x,t)=0\) implies \(Q_{N-1}(x,t)=0\), and the difference

\[
 Q_N(x,t)-Q_{N-1}(x,t)=\frac{t^N}{N!}H_N(x)
\]

then forces \(H_N(x)=0\). Since Hermite polynomials are orthogonal for a positive measure, their roots are all real and simple. Thus every multiple root at positive real \(t\) is real. The cited proposition gives the necessary location restriction; we will show exactly which locations occur, and the time and direction of each event.

Fix a root \(r\) of \(H_N\). Set \(g(t)=Q_N(r,t)\). Equation (14) and the two highest summands of (3) give

\[
 \begin{aligned}
 Q_{N-1}(r,t)&=g(t),\\
 Q_{N-2}(r,t)&=g(t)-\frac{t^{N-1}}{(N-1)!}H_{N-1}(r),\\
 g'(t)&=2(r-t)g(t)+\frac{2H_{N-1}(r)}{(N-1)!}t^N.
 \end{aligned}
\]

Solve the linear scalar differential equation with \(g(0)=1\) by an integrating factor:

\[
 g(t)=e^{2rt-t^2}
 \left[1+\frac{2H_{N-1}(r)}{(N-1)!}
              \int_0^t s^N e^{s^2-2rs}\,ds\right]. \tag{15}
\]

This equation gives the entire collision condition at \(r\). The integral is strictly increasing in positive \(t\), starts at zero, and diverges as \(t\to\infty\). Hermite interlacing makes \(H_{N-1}(r)\ne0\). Thus (15) vanishes once and only once at positive \(t\) when \(H_{N-1}(r)<0\), and never when it is positive. Conversely at a zero of (15) we have \(Q_N(r,t)=Q_{N-1}(r,t)=0\), so \(r\) is a multiple root of \(Q_N\). The alternating sign assertion for \(H_{N-1}(r)\) follows since \(H_N\) has positive leading coefficient and

\[
 \operatorname{sgn} H_N'(r_{N,j})=(-1)^{N-j},
 \qquad H'_N=2NH_{N-1}.
\]

This proves the exact list (4), including the number of collision sites.

At an event \(t=T=T_N(r)\), the value \(Q_{N-2}(r,T)=-T^{N-1}H_{N-1}(r)/(N-1)!\) is nonzero, so

\[
 Q_{N,xx}(r,T)=4T^2Q_{N-2}(r,T)\ne0,\qquad
 Q_{N,t}(r,T)=-2TQ_{N-2}(r,T)
             =-\frac{1}{2T}Q_{N,xx}(r,T). \tag{16}
\]

In particular \(Q_N(\,\cdot\,,T)\) has precisely a double root at \(r\), and \(Q_{N,t}(r,T)\ne0\). The real analytic implicit function theorem applied in the \(t\)-direction writes the nearby real zero set as \(t=t(x)\) with \(t(r)=T\). From (16),

\[
 t'(r)=0,\qquad t''(r)=-Q_{N,xx}(r,T)/Q_{N,t}(r,T)=2T>0. \tag{17}
\]

Continuity of the second derivative makes this a strict local minimum and gives two distinct nearby real zeros for \(t>T\) close to \(T\), and no nearby real zero for \(t<T\) close to \(T\). A small complex disk around \(r\) contains exactly two roots counted with multiplicity for all real \(t\) sufficiently close to \(T\), by continuity of polynomial roots or Rouché's theorem, since the root at \(T\) is exactly double. Hence the two near roots below \(T\) form a nonreal conjugate pair. Above \(T\) they are simple, as seen also from the nonvanishing derivative of the local curve away from its minimum. Distinct sites at the same time have disjoint sufficiently small disks, and the same local argument applies at each of them.

There are finitely many events and there are no other multiple roots for \(t>0\). Between events the number of real roots is constant, since a simple real root persists under a small real parameter change and a nonreal pair cannot reach the real axis without becoming multiple. At sufficiently large \(t\) all \(N\) roots are real and simple by [1, Proposition 3.1]. Counting downwards through the finitely many events, each site removes two real roots, proving (5). This also gives \(N\bmod2\) real roots at sufficiently small positive times. For the threshold in (6), all roots above it are simple and real, since there are no events at those times. Below it one of the sites remains in the future, giving at least one nonreal pair even at other event times: in the local event disks the colliding pair is real at the event and the root count at that event, with multiplicities, equals the count immediately above it. Thus for every \(0<t<t_{\mathrm{crit}}(N)\) there is at least one nonreal pair. At the maximum itself the polynomial is real-rooted, with one or more distinct double roots.

This exact description is related to the older backward heat flow. In fact [1, Section 4.4] writes \(Q_N(x,t)\) as

\[
 \sum_{k=0}^{\lfloor N/2\rfloor}
 \frac{(-1)^kt^{2k}}{k!} S_{N-2k}(2xt),
 \qquad S_n(y)=\sum_{j=0}^n y^j/j!.
\]

Equivalently,

\[
 Q_N(y/(2t),t)=\exp(-t^2\partial_y^2)S_N(y), \tag{18}
\]

where the operator series terminates for polynomials. Backward heat preserves real-rootedness by the classical Pólya--Benz theorem (see [3, Section 1.1]); this already explains monotone real-rootedness once achieved. We do not claim this preservation theorem as new. Equations (15)--(17) strengthen the statement for these specific initial polynomials: they determine every collision site, give its unique defining time, and count real roots in every intervening interval. Next we use the defining integral to evaluate the large-degree threshold.

# 4. Uniform asymptotic estimates for the Hermite collisions

Throughout this section logarithms are natural. We prove (7) without assuming the location of the last collision in finite degree.

## 4.1. A uniform estimate at every Hermite root

Set

\[
 h_N(x)=\frac{H_N(x)e^{-x^2/2}}{\sqrt{2^NN!\sqrt\pi}},
 \qquad V_N(x)=2N+1-x^2.
\]

The Hermite differential equation, obtained from the generating function or recurrence, is \(H_N''-2xH_N'+2NH_N=0\). Hence

\[
 h_N''(x)+V_N(x)h_N(x)=0.
\]

The monic Hermite sequence \(2^{-n}H_n\) obeys (2) with \(b_n=0\) and \(c_n=n/2\). Its \(N\)-by-\(N\) symmetric tridiagonal Jacobi matrix \(J_N\) has zero diagonal and off-diagonal entries \(\sqrt{k/2}\), \(1\le k<N\). Its characteristic polynomial is \(2^{-N}H_N\), by expansion of the tridiagonal determinant. The row-sum bound on the eigenvalues gives \(|r|\le\sqrt{2N}\) at every root \(r\) of \(H_N\). In this range \(V_N\ge1\).

Consider the nonnegative oscillator energy

\[
 E_N(x)=h_N'(x)^2+V_N(x)h_N(x)^2.
\]

Direct differentiation yields

\[
 E_N'(x)=-2xh_N(x)^2=V_N'(x)h_N(x)^2.
\]

The energy is strictly positive on \(|x|\le\sqrt{2N}\): otherwise \(h_N,h_N'\) would both vanish, impossible for a nonzero solution of the differential equation. For \(0\le x\le\sqrt{2N}\),

\[
 \frac{V_N'(x)}{V_N(x)}
 \ \le\ \frac{E_N'(x)}{E_N(x)}\ \le\ 0,
\]

because \(0\le V_N h_N^2\le E_N\) and \(V_N'\le0\) there. Integration from zero gives

\[
 E_N(0)\,\frac{V_N(x)}{2N+1}
    \le E_N(x)\le E_N(0). \tag{19}
\]

The energy is even by the parity of \(H_N\); the same bounds therefore apply at negative roots. At any root \(r\), \(E_N(r)=h_N'(r)^2\).

The generating function at zero gives

\[
 H_{2m}(0)=(-1)^m\frac{(2m)!}{m!},\qquad H_{2m+1}(0)=0.
\]

Using this and the derivative identity, the center energy in both parities is explicitly

\[
 \begin{aligned}
 E_{2m}(0)&=(4m+1)\frac{(2m)!}{2^{2m}(m!)^2\sqrt\pi},\\
 E_{2m+1}(0)&=2(2m+1)\frac{(2m)!}{2^{2m}(m!)^2\sqrt\pi}.
 \end{aligned} \tag{20}
\]

Stirling's formula implies \(E_N(0)\) is of order \(\sqrt N\) as \(N\to\infty\). In (19) the ratio \(V_N(r)/(2N+1)\) is between \(1/(2N+1)\) and one. Thus \(\log |h_N'(r)|=O(\log N)\) uniformly over all roots, with both an upper and a lower bound of this order. Rewriting the normalized derivative at \(r\), where the \(H_N(r)\)-term vanishes, yields

\[
 \log |H_N'(r)|=
 \tfrac12\left(N\log 2+\log(N!)+\log\sqrt\pi\right)
 +\tfrac12r^2+O(\log N). \tag{21}
\]

The constants are independent of which root \(r\) is chosen. This elementary bound avoids needing a separately uniform asymptotic formula for Hermite polynomial values in the turning-point regime.

## 4.2. Exponential scale of the defining integral

For a root \(r\in R_N\), abbreviate the left hand side of (4), with upper limit \(t\), by

\[
 L_N(r,t)=\frac{|H_N'(r)|}{N!}
                 \int_0^t s^N e^{s^2-2rs}\,ds. \tag{22}
\]

The prefactor equals the one in (4), since \(H_N'=2NH_{N-1}\). This function is positive, continuous and strictly increasing from zero to infinity in positive \(t\). Its value at \(t=T_N(r)\) is one.

Write \(u=r/\sqrt N\) and \(v=t/\sqrt N\). Then \(|u|\le\sqrt2\). By (21) and Stirling's formula, uniformly in such roots,

\[
 \log\frac{|H_N'(r)|}{N!}
 =-\tfrac N2\log N+\tfrac N2(1+\log2+u^2)+O(\log N). \tag{23}
\]

The scaled integral in (22) is

\[
 \int_0^{\sqrt N v}s^N e^{s^2-2rs}\,ds
 =N^{(N+1)/2}
   \int_0^v \exp\bigl(N f_u(z)\bigr)\,dz,
 \qquad f_u(z)=\log z+z^2-2uz. \tag{24}
\]

For every \(z>0\),

\[
 f_u'(z)=1/z+2z-2u\ge2\sqrt2-2u\ge0,
\]

by the arithmetic-geometric mean inequality. This derivative can vanish only at \(u=\sqrt2,z=1/\sqrt2\); in particular \(f_u\) is strictly increasing. Let \(v\) range over a fixed compact interval of positive numbers. The integral on the right hand side of (24) is no larger than \(v e^{Nf_u(v)}\), and no smaller than the integral over \([v-1/N,v]\) for sufficiently large \(N\). On this last interval \(f_u'\) is bounded above uniformly in both \(u\) and \(v\). Thus it is at least \(e^{Nf_u(v)-C}/N\) with a fixed constant \(C\). We have proved, uniformly for these \(u,v\),

\[
 \log\int_0^v e^{Nf_u(z)}\,dz=N f_u(v)+O(\log N). \tag{25}
\]

In particular this estimate does not require a strictly positive lower bound on the endpoint derivative, which would fail at the limiting critical point.

Combining (23)--(25), the terms of order \(N\log N\) cancel exactly. The collision product obeys

\[
 \frac1N\log L_N(r,\sqrt N v)
   =\Phi(u,v)+O\left(\frac{\log N}{N}\right), \tag{26}
\]

where

\[
 \Phi(u,v)=\tfrac12(1+\log2)+\tfrac12u^2+\log v+v^2-2uv.
 \tag{27}
\]

All error estimates are uniform in the root and for \(v\) in any compact positive interval. At fixed \(u\) in \([-\sqrt2,\sqrt2]\), \(\Phi(u,v)\) is strictly increasing in \(v>0\) for the same reason as \(f_u\).

## 4.3. The threshold limit

Let \(v_*=1/\sqrt2\). An exact calculation gives

\[
 \Phi(u,v_*)=\tfrac12(u-\sqrt2)^2\ge0. \tag{28}
\]

For every fixed \(\varepsilon>0\) the strictly increasing dependence on \(v\) gives \(\Phi(u,v_*+\varepsilon)>0\) for every \(u\in[-\sqrt2,\sqrt2]\). Compactness and continuity make its minimum over that interval strictly positive. For all sufficiently large \(N\), (26) then implies

\[
 L_N(r,\sqrt N(v_*+\varepsilon))>1
 \quad\text{for all }r\in R_N.
\]

By monotonicity and (6), this yields the upper bound

\[
 \frac{t_{\mathrm{crit}}(N)}{\sqrt N}<v_*+\varepsilon. \tag{29}
\]

For the matching lower bound we need a sequence of roots in \(R_N\) with \(r/\sqrt N\to\sqrt2\). We supply the elementary eigenvalue argument. Let \(r_N^{(2)}=r_{N,N-1}\), the second-largest root of \(H_N\). It belongs to \(R_N\), by the alternating signs above.

Set \(M_N=\lfloor\sqrt N\rfloor\) and, for large \(N\), select two consecutive-index blocks of length \(M_N\) among the last \(2M_N+1\) coordinate indices of \(J_N\), leaving exactly one unused index between them. For each block take a vector supported just on that block with entries \(\sin(\pi j/(M_N+1))\), \(j=1,\dots,M_N\), in block order. These entries are positive. The off-diagonal entries of \(J_N\) internal to the selected blocks are at least

\[
 a_N=\sqrt{(N-2M_N-2)/2},
\]

for sufficiently large \(N\). Therefore the Rayleigh quotient of either vector is at least \(2a_N\cos(\pi/(M_N+1))\). This follows by comparison with the path matrix of constant off-diagonal coefficient \(a_N\), for which the displayed sine vector is the top eigenvector. The two vectors have disjoint support, and their Jacobi cross term is zero because of the separating index. Hence every nonzero vector in their two-dimensional span has Rayleigh quotient at least that lower bound. By the min-max characterization of the second-largest eigenvalue,

\[
 r_N^{(2)}\ge 2a_N\cos(\pi/(M_N+1)).
\]

Dividing by \(\sqrt N\), using the previously proved row-sum upper bound, and letting \(N\to\infty\), gives

\[
 r_N^{(2)}/\sqrt N\ \longrightarrow\ \sqrt2. \tag{30}
\]

Now take \(0<\varepsilon<v_*\). Strict monotonicity and (28) imply \(\Phi(\sqrt2,v_*-\varepsilon)<0\). By (30), continuity in \(u\), and the uniform error in (26),

\[
 L_N(r_N^{(2)},\sqrt N(v_*-\varepsilon))<1
\]

for all sufficiently large \(N\). Equation (4) thus gives \(T_N(r_N^{(2)})>\sqrt N(v_*-\varepsilon)\), and the maximum in (6) is at least that large. Together with (29), this proves (7). This argument needs only one sequence of eligible roots approaching the limiting edge of the Hermite spectrum; it does not establish, or need, the exact ordering of all the collision times.

# 5. What the results establish

The cubic examples settle negatively the general threshold claim of [1, Conjecture 3.4] under the explicit normalization and orthogonality hypotheses of that work, without relying on the trivial degree-one exception. The strict reentry is compatible with the old large-parameter theorem, and orthogonality of the original polynomials remains intact. In contrast the principal Hermite example in [1, Section 4.1] satisfies the conjectured threshold behavior for every \(N\ge2\). The authors give numerical examples and Table 1 of critical parameters, empirically describe collision locations at alternating Hermite zeros, and ask about the behavior of the threshold with increasing degree. Equations (4)--(7) give exact results on all those sites and the limiting rescaled threshold. The use of the old derivative and heat properties is explicit; the integral characterization and its uniform asymptotic evaluation are the additional steps. We make no claim for canonical Charlier, Lommel, or general orthogonal polynomial families beyond the two counterexamples.

The classical heat preservation result [3] already yields real-rootedness preservation under the polynomial operator in (18), but is not by itself the collision formula and the limit (7). Related work of Durán [4] studies real zeros of combinations and iterated backward shifts of orthogonal polynomials; its limiting iteration is different from the one-parameter partial sums considered here. A bounded check of original and recent exact claim titles and publicly indexed code was made before developing these arguments; no matching specific counterexample or Hermite collision/asymptotic result was located. This does not assert absolute priority or external peer review.

# 6. Reproducibility

The attached standard-library Python verifier uses exact rational arithmetic. It independently computes the two monic recurrence sequences through degree three, substitutes the rescaled variable \(y=tx\), checks every cubic coefficient, and evaluates all eight discriminants by both the original and depressed cubic formulas. For the Chebyshev example it additionally verifies the cubic expression in \(t^2\). For the Hermite family it constructs \(H_N\) by its recurrence and the partial sums by exact bivariate coefficient arithmetic, and verifies the derivative, differential equation and difference identities in Section 3 for degrees 2 through 16. It also uses an exact Sturm sequence to count real roots at small and large rational times in degrees 2 through 12. Those samples illustrate the general theorem, but do not constitute a proof of the unbounded-degree statement or the asymptotic limit. They require neither numerical roots nor a floating-point discriminant. The accompanying verification text records the deterministic output. The proofs of the two counterexamples and the uniform Hermite assertions are given in Sections 2--4.

# References

[1] E. Koelink, P. Román and W. Zudilin, *A partial-sum deformation for a family of orthogonal polynomials*, Indagationes Mathematicae **36** (2025), 1745--1761. [DOI 10.1016/j.indag.2025.04.007](https://doi.org/10.1016/j.indag.2025.04.007); [arXiv:2409.00261v2](https://arxiv.org/abs/2409.00261v2), equations (2.1)--(2.2), Proposition 3.1, Conjecture 3.4, equations (4.2)--(4.3), Propositions 4.1--4.2, Table 1 and Section 4.4.

[2] T. S. Chihara, *An Introduction to Orthogonal Polynomials*, Mathematics and Its Applications, Gordon and Breach, 1978. Standard monic three-term recurrence and Favard/Jacobi spectral correspondence.

[3] B. C. Hall and C.-W. Ho, *The heat flow conjecture for polynomials and random matrices*, Letters in Mathematical Physics **115** (2025), article 60. [DOI 10.1007/s11005-025-01946-9](https://doi.org/10.1007/s11005-025-01946-9), Section 1.1, recalling the classical Pólya--Benz backward heat real-root preservation theorem.

[4] A. J. Durán, *Zeros of linear combinations of orthogonal polynomials*, Mediterranean Journal of Mathematics (2026). [DOI 10.1007/s00009-026-03145-9](https://doi.org/10.1007/s00009-026-03145-9).
