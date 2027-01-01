---
title: "An exponential lower bound refuting the Bernardini--Torres growth prediction"
date: "2027-01-01"
---

**Scope.** We disprove the proposed asymptotic relation in Section 5, (D), of Bernardini and Torres [2] for the Bras-Amorós sequence \(f_\gamma\). An explicit subclass has generating function \(1/(1-2z-2z^2)\), giving an exponential lower bound with base \(1+\sqrt3\), strictly greater than the proposed base \(\varphi^2\). The argument uses established facts on numerical semigroups and their normalized ideals, whose contributions are credited. It does not resolve the separate conjectures on monotonicity of \(f_\gamma\) or ordinarization numbers, nor determine the actual exponential growth rate.

This is AI-assisted mathematical research with independent internal checks, not external peer review or a claim of absolute priority.

# 1. The sequence and the prediction

A numerical semigroup is a subset \(S\) of the nonnegative integers \(\mathbb N_0\), containing zero, closed under addition, with finite complement. Its genus \(g(S)\) is the number of gaps (positive integers not in \(S\)), and its multiplicity \(m(S)\) is its smallest positive element. Write \(F(S)\) for its largest gap, with \(F(\mathbb N_0)=-1\).

For a numerical semigroup \(S\), call a finite nonempty subset \(B\subseteq\mathbb N_0\) *\(S\)-closed* if for every \(b\in B\) and \(s\in S\), either \(b+s\in B\) or \(b+s>\max B\). Let \(C(S,j)\) denote the \(S\)-closed sets of cardinality \(j\) containing zero. Bras-Amorós [1, Theorem 13 and the following discussion] introduced the sequence

\[
f_\gamma=\sum_{g(S)=\gamma}|C(S,\gamma+1)|,\qquad \gamma\geq0. \tag{1}
\]

The number \(n_g\) of numerical semigroups of genus \(g\) is a different sequence. Bernardini and Torres [2, Theorem 4.4] proved \(f_\gamma=N_\gamma(3\gamma)\), where \(N_\gamma(g)\) counts numerical semigroups of genus \(g\) with exactly \(\gamma\) even gaps.

Set

\[
\varphi=\frac{1+\sqrt5}{2}.
\]

In Section 5 of [2], the authors propose the asymptotic relation

\[
f_\gamma\sim\varphi^{2\gamma}. \tag{D}
\]

The statement is explicitly labeled (D) and is also mentioned in the abstract. In Proposition 5.1(1)--(2), the authors relate (D) to the asymptotic of \(n_{2\gamma}\) and to the prediction \(f_{\gamma+1}/f_\gamma\to\varphi^2\). The proof of that proposition uses asymptotic proportionality with a positive limiting constant. Our result contradicts both this proportionality interpretation and the convention in which \(\sim\) requires the limiting constant to be exactly one.

**Theorem.** Put

\[
\lambda=1+\sqrt3,\qquad \mu=1-\sqrt3.
\]

For every integer \(\gamma\geq0\),

\[
\boxed{\displaystyle
 f_\gamma\ \geq\ a_\gamma
 :=\frac{\lambda^{\gamma+1}-\mu^{\gamma+1}}{2\sqrt3}.} \tag{2}
\]

Consequently,

\[
\liminf_{\gamma\to\infty} f_\gamma^{1/\gamma}
\geq\lambda>\varphi^2,\qquad
\lim_{\gamma\to\infty}\frac{f_\gamma}{\varphi^{2\gamma}}=+\infty. \tag{3}
\]

Also \(f_\gamma/n_{2\gamma}\to+\infty\), and the adjacent ratio \(f_{\gamma+1}/f_\gamma\) cannot converge to \(\varphi^2\).

# 2. Equivalence with normalized ideals

A normalized ideal of \(S\) is a subset \(I\subseteq\mathbb N_0\) containing zero and satisfying \(I+S\subseteq I\). In particular \(S\subseteq I\), so \(I\) is cofinite. Write \(\mathscr I_0(S)\) for the finite collection of these ideals. This is the established ideal-class-monoid setting; see [3, Section 3].

For completeness, we give the exact normalization that connects these ideals to the sets in (1). Let \(g(S)=\gamma\). Given \(B\in C(S,\gamma+1)\), define

\[
I=B\cup\{j\in\mathbb N_0:j>\max B\}. \tag{4}
\]

This contains zero. For \(b\in B\) and \(s\in S\), the \(S\)-closed condition puts \(b+s\) in \(I\). For \(i\in I\) above \(\max B\), any addition of a nonnegative \(s\) stays above \(\max B\). Thus \(I\) is a normalized ideal.

Conversely, let \(I\in\mathscr I_0(S)\), and take \(B\) to be its first \(\gamma+1\) elements in increasing order. Clearly zero is in \(B\), and \(B\) is \(S\)-closed by \(I+S\subseteq I\). If \(I\ne\mathbb N_0\), let \(q\) be the largest missing integer of \(I\). For every \(i\in I\cap[0,q]\), the nonnegative integer \(q-i\) is not in \(S\), for otherwise \(q=i+(q-i)\in I\). The map \(i\mapsto q-i\) is injective into the gap set of \(S\), which has cardinality \(\gamma\). Therefore

\[
|I\cap[0,q]|\leq\gamma.
\]

In particular \(\max B>q\). The set \(I\) contains the entire tail above \(\max B\). If \(I=\mathbb N_0\), the same tail property holds directly. This proves that (4) and taking the first \(\gamma+1\) ideal elements are mutually inverse. Thus

\[
 f_\gamma=\sum_{g(S)=\gamma}|\mathscr I_0(S)|. \tag{5}
\]

No choice of generators, additional period, or quotient by further translations is imposed on \(I\).

# 3. The counted subclass

Fix an integer \(m\geq1\) and independently choose a set

\[
H\subseteq\{m+1,\ldots,2m-1\}.
\]

The set

\[
S_{m,H}=\{0\}\cup\big(\{m,m+1,\ldots\}\setminus H\big) \tag{6}
\]

is a numerical semigroup of multiplicity \(m\). Indeed, two positive members sum to at least \(2m\), so their sum lies in \(S_{m,H}\). Its genus is

\[
g(S_{m,H})=m-1+|H|. \tag{7}
\]

Conversely, all numerical semigroups with multiplicity \(m\) and Frobenius number less than \(2m\) have this description. This is the familiar enumeration of depth-at-most-two numerical semigroups, given in Zhao [4, Proposition 2.1 and Corollary 2.2]. Here the case \(m=1\) has \(H=\varnothing\), semigroup \(\mathbb N_0\) and genus zero.

For each \(H\) in (6), take an arbitrary subset \(K\subseteq\{1,\ldots,m-1\}\) and put

\[
I_{m,K}=\{0\}\cup K\cup\{m,m+1,\ldots\}. \tag{8}
\]

For every positive \(s\in S_{m,H}\) and every \(i\in I_{m,K}\), we have \(i+s\geq m\), so \(i+s\in I_{m,K}\). Addition of zero also preserves \(I_{m,K}\). Thus (8) is a normalized ideal of (6). These \(2^{m-1}\) choices are distinct. The bound of \(2^{m-1}\) normalized ideals for arbitrary semigroups of multiplicity \(m\) is not new: the stronger bound \(2^{m-1}+g(S)-m+1\) appears in Casabella, D'Anna and García-Sánchez [3, Proposition 3.7], using the gap-poset antichains of their Proposition 3.4. Formula (8) gives a self-contained realization of the smaller bound adequate here.

In (6)--(8), each distinct triple \((m,H,K)\) gives a distinct pair \((S,I)\): the semigroup recovers \(m\) and \(H\), and the ideal recovers \(K\). There are exactly

\[
a_\gamma=\sum_{m\geq1}2^{m-1}\binom{m-1}{\gamma-m+1} \tag{9}
\]

such pairs of genus \(\gamma\), where a binomial coefficient is zero if its lower index is outside the range from zero to the upper index. In particular the sum is finite, and (5) implies \(f_\gamma\geq a_\gamma\). This is a lower bound, not a formula for all \(f_\gamma\).

Set \(k=m-1\). Each of the \(k\) possible high gaps contributes a choice of absence or presence in \(H\), of weights zero or one additional unit of genus, respectively; the \(k\) lower positions each contribute one unit of genus and a free binary \(K\)-choice. Algebraically, the ordinary generating function of (9), as a formal power series, is

\[
\begin{aligned}
\sum_{\gamma\geq0}a_\gamma z^\gamma
&=\sum_{k\geq0}2^k z^k(1+z)^k\\
&=\frac{1}{1-2z-2z^2}. \tag{10}
\end{aligned}
\]

The coefficient of each fixed degree in the sum on the first line receives contributions from only finitely many \(k\), so there is no convergence assumption involved. Equivalently \(a_0=1\), \(a_1=2\), and \(a_\gamma=2a_{\gamma-1}+2a_{\gamma-2}\) for \(\gamma\geq2\). The characteristic equation has roots \(\lambda,\mu\) as in the theorem. Solving the two initial conditions gives exactly (2).

# 4. Consequences for the prediction

Since \(|\mu|<\lambda\) and \(\lambda>0\), equation (2) yields

\[
a_\gamma\sim \frac{\lambda}{2\sqrt3}\lambda^\gamma
\]

in the usual ratio-one asymptotic notation. The strict separation from the proposed base can be certified without numerical approximation:

\[
\varphi^2=\frac{3+\sqrt5}{2}<\frac83<1+\sqrt3.
\]

The inequalities follow from \(\sqrt5<7/3\) and \(\sqrt3>5/3\), respectively, verified by squaring the positive quantities. It now follows from \(f_\gamma\geq a_\gamma\) that both assertions of (3) hold.

By Zhai's theorem [5, Theorem 1] there is a positive finite constant \(c\) with \(n_g/\varphi^g\to c\). Therefore \(n_{2\gamma}/\varphi^{2\gamma}\to c\) and (3) implies \(f_\gamma/n_{2\gamma}\to+\infty\). This addresses also the proportionality formulation involving \(n_{2\gamma}\) in [2, Proposition 5.1].

To rule out the proposed adjacent-ratio limit, observe that \(f_\gamma>0\) by (2). Suppose that \(f_{\gamma+1}/f_\gamma\to\varphi^2\). For positive integers \(\gamma\),

\[
\frac{\log f_\gamma}{\gamma}
=\frac{\log f_0}{\gamma}
+\frac1\gamma\sum_{j=0}^{\gamma-1}\log\frac{f_{j+1}}{f_j}.
\]

The Cesàro mean on the right converges to \(\log\varphi^2\), contradicting the lower bound on the liminf of the exponential rate in (3). This does not assert that the adjacent ratio has a limit, nor give a pointwise lower bound for every adjacent ratio.

The theorem disproves (D) and the associated proposed rate, regardless of which asymptotic proportionality convention is used. It does not depend on an asymptotic estimate for the ordinary genus counts to disprove (D); Zhai's result is used only for the comparison with \(n_{2\gamma}\).

# 5. Relation to previous results and finite verification

The earlier estimates in [2, Corollaries 4.8, 4.10, 4.16 and 4.18] include upper and lower bounds on \(f_\gamma\) and \(f_\gamma/2^\gamma\to+\infty\). The weighted sum (9), obtained by combining the classical multiplicity enumeration with the existing idea of free small-gap ideal choices, is the stronger lower bound used to contradict the proposed exponential rate. We expressly credit the original depth-two enumeration [4] and the stronger per-semigroup lower bound [3]. The contribution here is the deduction about the sequence \(f_\gamma\), not a new enumeration of individual ideals or of the unweighted depth-two semigroups.

Bras-Amorós's Conjecture 7 in [1] is a separate monotonicity statement: for each fixed ordinarization number \(r\), the number \(n_{g,r}\) of genus-\(g\) semigroups at that depth does not decrease when \(g\) increases. The theorem in [1] relates its high-depth region \((g+2)/3\leq r\leq\lfloor g/2\rfloor\) to \(f_{\lfloor g/2\rfloor-r}\). The results in the present note do **not** prove the stronger assertion \(f_{\gamma+1}\geq f_\gamma\) for all \(\gamma\), and hence do not settle that high-depth monotonicity problem or the original conjecture. The later quasi-ordinarization transform [6] and the fixed-depth ordinarization results [7] concern different assertions.

The accompanying standalone Python script exactly enumerates small numerical-semigroup gap sets and their normalized ideals, independently checks truncation and closed-set recovery, verifies the counted subclass and recurrence on finite ranges, and checks the quadratic-root coefficient identity with integer arithmetic. The old tabulated \(f_\gamma\) values are used only for finite regression comparisons, not as evidence of a limiting rate. The proof in Sections 2--4 holds for all \(\gamma\), without a computational assumption.

A bounded prior check of actual scholarly sources and the one GitHub-first query for the original ordinarization problem found the above related results but no explicit prior refutation of (D) by this growth bound. The GitHub matches were bibliographic files at fixed commit 35e0aeed3f1a2211c9ed270eed4cb122d292df08 of ManuelAFDelgado/NumericalS-bib, not a proof. The per-semigroup bound is explicitly known, and the short argument is a deduction from known ingredients. No claim of absolute priority is made.

# References

[1] M. Bras-Amorós, *The ordinarization transform of a numerical semigroup and semigroups with a large number of intervals*, Journal of Pure and Applied Algebra 216 (2012), 2507--2518, Conjecture 7, Theorem 13 and its following discussion. DOI: <https://doi.org/10.1016/j.jpaa.2012.03.011>; <https://arxiv.org/abs/1203.5000>.

[2] M. Bernardini and F. Torres, *Counting numerical semigroups by genus and even gaps*, Discrete Mathematics 340 (2017), 2853--2863. DOI: <https://doi.org/10.1016/j.disc.2017.08.001>; <https://arxiv.org/abs/1612.01212v2>. In particular Theorem 4.4, Corollaries 4.8, 4.10, 4.16 and 4.18, and Section 5, (D), Proposition 5.1.

[3] L. Casabella, M. D'Anna and P. A. García-Sánchez, *Apéry sets and the ideal class monoid of a numerical semigroup*, Mediterranean Journal of Mathematics 21 (2024), article 7 (first published 21 November 2023). DOI: <https://doi.org/10.1007/s00009-023-02550-8>; Propositions 3.4 and 3.7.

[4] Y. Zhao, *Constructing numerical semigroups of a given genus*, Semigroup Forum 80 (2010), 242--254, Proposition 2.1, Corollary 2.2, Proposition 2.3. DOI: <https://doi.org/10.1007/s00233-009-9190-9>; <https://arxiv.org/abs/0910.2075>.

[5] A. Zhai, *Fibonacci-like growth of numerical semigroups of a given genus*, Semigroup Forum 86 (2013), 634--662, Theorem 1. DOI: <https://doi.org/10.1007/s00233-012-9456-5>; <https://arxiv.org/abs/1111.3142>.

[6] M. Bras-Amorós, H. Pérez-Rosés and J. M. Serradilla-Merinero, *Quasi-ordinarization transform of a numerical semigroup*, Symmetry 13(6) (2021), 1084, Section 4. DOI: <https://doi.org/10.3390/sym13061084>.

[7] S. Cyrusian and N. Kaplan, *Ordinarization numbers of numerical semigroups*, Communications in Algebra (2026), DOI: <https://doi.org/10.1080/00927872.2026.2615092>; <https://arxiv.org/abs/2506.10222v2>, Proposition 1.4, Conjecture 1.5, Corollary 3.6 and Theorem 3.4.
